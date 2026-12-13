#!/usr/bin/env python3
"""
gt7estado.py - Lee (solo lectura) el modo del gestor de la partida de GT7 1.63 a traves de ps4debug-NG.

Uso:  python3 gt7estado.py IP_DE_LA_PS4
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


SINGLETON_PTR = 0x6b828a8   # direccion (con base 0x400000) donde el juego guarda el puntero al gestor de la partida


def estado():
    if len(sys.argv) < 2:
        print('Uso: python3 gt7estado.py IP_DE_LA_PS4')
        return
    s = socket.create_connection((sys.argv[1], 744), timeout=15)
    pid = None
    for nombre_p, p in [q for q in proc_list(s) if q[0].lower().startswith('eboot')]:
        maps = proc_maps(s, p)
        if any(m[0] == 0x400000 and (m[1] - m[0]) >= TEXT_SIZE - 0x10000 for m in maps):
            pid = p
    if pid is None:
        print('No encuentro GT7 en marcha.')
        return
    obj = struct.unpack('<Q', proc_read(s, pid, SINGLETON_PTR, 8))[0]
    print('pid %d, gestor de la partida en 0x%x' % (pid, obj))
    if not obj:
        print('El gestor aun no existe (abre el juego hasta el menu principal).')
        return
    raw = proc_read(s, pid, obj, 0x60)
    print('+0x10 (byte):  %d' % raw[0x10])
    print('+0x11 (byte, conectado?):  %d' % raw[0x11])
    print('+0x12 (byte):  %d' % raw[0x12])
    modo = struct.unpack('<i', raw[0x14:0x18])[0]
    nombres = {0: 'SIN CONEXION', 4: 'DATOS LOCALES'}
    txt = nombres.get(modo, 'SERVIDOR' if modo >= 5 else 'intermedio (1-3)' if modo > 0 else 'desconocido')
    print('+0x14 (modo):  %d  -> %s' % (modo, txt))
    with open(os.path.join(SALIDA, 'gt7_estado.txt'), 'w') as f:
        f.write('obj 0x%x\n%s\n' % (obj, raw.hex()))
    print('Guardado en ~/tmp/gt7_estado.txt')
    s.close()


if __name__ == '__main__':
    estado()
