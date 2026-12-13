#!/usr/bin/env python3
"""
gt7simbolos.py - Lee (solo lectura) los nombres de simbolos de scripts de GT7 cuyas direcciones vienen en un archivo

Uso:  python3 gt7simbolos.py IP_DE_LA_PS4 ARCHIVO_DIRECCIONES
Resultado: ~/tmp/gt7_simbolos.txt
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
    if len(sys.argv) < 3:
        print('Uso: python3 gt7simbolos.py IP ARCHIVO_DE_DIRECCIONES')
        return
    dirs = [int(x, 16) for x in open(os.path.expanduser(sys.argv[2])).read().split()]
    s = socket.create_connection((sys.argv[1], 744), timeout=30)
    pid = None
    for nombre_p, p in [q for q in proc_list(s) if q[0].lower().startswith('eboot')]:
        if any((m[1] - m[0]) >= TEXT_SIZE - 0x10000 and (m[1] - m[0]) <= TEXT_SIZE + 0x100000 for m in proc_maps(s, p)):
            pid = p
    if pid is None:
        print('No encuentro GT7 en marcha.')
        return
    ok = 0
    with open(os.path.join(SALIDA, 'gt7_simbolos.txt'), 'w') as f:
        for a in dirs:
            try:
                d = proc_read(s, pid, a + 8, 0x20)
                tam, cap = struct.unpack_from('<QQ', d, 0x10)
                if cap == 15 and tam < 16:
                    nombre = d[:tam]
                elif tam < 400:
                    nombre = proc_read(s, pid, struct.unpack_from('<Q', d, 0)[0], tam)
                else:
                    nombre = b'?'
                f.write('%x %s\n' % (a, nombre.decode('latin1')))
                ok += 1
            except Exception as e:
                f.write('%x ?\n' % a)
    print('Leidos %d de %d simbolos -> ~/tmp/gt7_simbolos.txt' % (ok, len(dirs)))
    s.close()


if __name__ == '__main__':
    main()
