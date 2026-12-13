#!/usr/bin/env python3
"""
gt7mem.py - Lee (solo lectura) la memoria de Gran Turismo 7 en marcha a traves de ps4debug-NG
y vuelca la zona de "simbolos" de metodos que el juego rellena al arrancar.

Uso:  python3 gt7mem.py IP_DE_LA_PS4
Requisitos: GoldHEN activo, ps4debug-NG cargado (puerto 744) y GT7 abierto en el menu principal.
No escribe nada en la consola.
"""
import socket, struct, sys, os

PACKET_MAGIC = 0xFFAABBCC
CMD_SUCCESS = 0x80000000
CMD_PROC_LIST = 0xBDAA0001
CMD_PROC_READ = 0xBDAA0002
CMD_PROC_MAPS = 0xBDAA0004

# Tamano del segmento de codigo del eboot 1.63 (para reconocer la base del modulo)
TEXT_SIZE = 0x4AAABF8
# Zona .bss con los simbolos de metodos (direcciones relativas al modulo, base 0)
BSS_LO, BSS_HI = 0x5570000, 0x5578000

# Tabla de metodos de GTGameSystem::UserData::MBatchManagerBehavior (simbolo -> nombre)
METODOS = [(89599856, 'ClearBuffer'), (89599936, 'CreateInitialUserData'), (89600032, 'EnterBatch'),
           (89600112, 'Finalize'), (89600192, 'GetBatchDataTypes'), (89600288, 'GetEventStatus'),
           (89600368, 'GetStatusStr'), (89600448, 'Initialize'), (89600544, 'IsBatchEntered'),
           (89600624, 'IsBusy'), (89600704, 'IsDebugSettingEnable'), (89600784, 'IsDifferentServerData'),
           (89600864, 'IsFinished'), (89600944, 'IsInitialized'), (89601024, 'IsNewData'),
           (89601104, 'IsNoServerHistoryData'), (89601184, 'IsOffline'), (89601264, 'IsOnline'),
           (89601344, 'IsUseLocalData'), (89601424, 'IsUseServerData'), (89601520, 'LeaveBatch'),
           (89601776, 'operator='), (89601856, '__typeIdx'), (89601632, 'MBatchManagerBehavior'),
           (89599776, '~MBatchManagerBehavior')]

SALIDA = os.path.expanduser('~/tmp')


def recv_exact(s, n):
    buf = b''
    while len(buf) < n:
        chunk = s.recv(n - len(buf))
        if not chunk:
            raise ConnectionError('conexion cerrada por la PS4')
        buf += chunk
    return buf


def send_cmd(s, cmd, body=b''):
    s.sendall(struct.pack('<III', PACKET_MAGIC, cmd, len(body)) + body)


def check_status(s, what):
    st = struct.unpack('<I', recv_exact(s, 4))[0]
    if st != CMD_SUCCESS:
        raise RuntimeError('%s fallo con estado 0x%08x' % (what, st))


def proc_list(s):
    send_cmd(s, CMD_PROC_LIST)
    check_status(s, 'PROC_LIST')
    n = struct.unpack('<I', recv_exact(s, 4))[0]
    out = []
    for _ in range(n):
        e = recv_exact(s, 36)
        name = e[:32].split(b'\0')[0].decode(errors='replace')
        pid = struct.unpack('<i', e[32:36])[0]
        out.append((name, pid))
    return out


def proc_maps(s, pid):
    send_cmd(s, CMD_PROC_MAPS, struct.pack('<I', pid))
    check_status(s, 'PROC_MAPS')
    n = struct.unpack('<I', recv_exact(s, 4))[0]
    out = []
    for _ in range(n):
        # struct proc_vm_map_entry (packed, 58 bytes): char name[32]; u64 start, end, offset; u16 prot
        e = recv_exact(s, 58)
        name = e[:32].split(b'\0')[0].decode(errors='replace')
        start, end, off, prot = struct.unpack('<QQQH', e[32:58])
        out.append((start, end, off, prot, name))
    return out


def proc_read(s, pid, addr, length):
    send_cmd(s, CMD_PROC_READ, struct.pack('<IQI', pid, addr, length))
    check_status(s, 'PROC_READ 0x%x' % addr)
    return recv_exact(s, length)


def main():
    if len(sys.argv) < 2:
        print('Uso: python3 gt7mem.py IP_DE_LA_PS4')
        return
    ip = sys.argv[1]
    os.makedirs(SALIDA, exist_ok=True)
    s = socket.create_connection((ip, 744), timeout=15)

    procs = proc_list(s)
    juego = [p for p in procs if p[0].lower().startswith('eboot')]
    print('Procesos con eboot:', juego)
    if not juego:
        print('No encuentro el proceso del juego. Abre Gran Turismo 7 y vuelve a lanzar el script.')
        print('Procesos vistos:', [p[0] for p in procs])
        return
    pid = None
    base = None
    with open(os.path.join(SALIDA, 'gt7_maps.txt'), 'w') as f:
        for nombre_p, p in juego:
            maps = proc_maps(s, p)
            f.write('=== pid %d (%s)\n' % (p, nombre_p))
            for st, en, off, prot, name in maps:
                f.write('%016x %016x %08x prot=%x %s\n' % (st, en, off, prot, name))
            # el codigo de GT7 mide unos 74,7 MB: el proceso que lo tenga es el juego
            cands = [m for m in maps if (m[1] - m[0]) >= TEXT_SIZE - 0x10000 and (m[1] - m[0]) <= TEXT_SIZE + 0x100000]
            print('pid %d: %d regiones, candidatos de codigo: %s' % (
                p, len(maps), ['0x%x-0x%x prot=%x %s' % (c[0], c[1], c[3], c[4]) for c in cands]))
            if cands and pid is None:
                pid, base = p, cands[0][0]
    if pid is None:
        print('No encuentro el segmento de codigo de GT7; revisa ~/tmp/gt7_maps.txt')
        return
    print('Proceso del juego: pid %d, base del modulo: 0x%x' % (pid, base))

    bss = proc_read(s, pid, base + BSS_LO, BSS_HI - BSS_LO)
    with open(os.path.join(SALIDA, 'gt7_bss_dump.bin'), 'wb') as f:
        f.write(bss)

    lineas = ['base 0x%x' % base]
    print('\nSimbolos de MBatchManagerBehavior (contenido en memoria):')
    for sym, nombre in METODOS:
        o = sym - BSS_LO
        raw = bss[o:o + 0x50]
        qw = struct.unpack('<10Q', raw)
        rel = []
        for q in qw:
            if base <= q < base + TEXT_SIZE:
                rel.append('CODE+0x%x' % (q - base + 0x400000))
            elif q:
                rel.append('0x%x' % q)
            else:
                rel.append('0')
        txt = '%-24s %s' % (nombre, ' '.join(rel))
        print(txt)
        lineas.append(txt)
    with open(os.path.join(SALIDA, 'gt7_simbolos.txt'), 'w') as f:
        f.write('\n'.join(lineas) + '\n')
    print('\nGuardado en ~/tmp: gt7_maps.txt, gt7_bss_dump.bin, gt7_simbolos.txt')
    s.close()


if __name__ == '__main__':
    main()
