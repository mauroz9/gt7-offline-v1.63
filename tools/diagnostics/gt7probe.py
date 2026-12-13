#!/usr/bin/env python3
"""
gt7probe.py - Installs "probes" (hit counters) on GT7 1.63 functions live, to see which code paths the game takes.
It does not change behaviour: each probe adds 1 to a counter and continues with the original code.
The counters live in free memory at the end of the game's data segment.

Usage:
  python3 gt7probe.py PS4_IP add    [GROUP]  -> installs the probes (and zeroes the counters)
  python3 gt7probe.py PS4_IP read   [GROUP]  -> shows the counters
  python3 gt7probe.py PS4_IP remove [GROUP]  -> restores the original code
  GROUP: dealer (default) or save
Requirements: GoldHEN running, ps4debug-NG loaded (port 744) and GT7 open.
"""
import socket, struct, sys, os

PACKET_MAGIC = 0xFFAABBCC
CMD_SUCCESS = 0x80000000
CMD_PROC_LIST = 0xBDAA0001
CMD_PROC_READ = 0xBDAA0002
CMD_PROC_WRITE = 0xBDAA0003
CMD_PROC_MAPS = 0xBDAA0004
TEXT_SIZE = 0x4AAABF8
BASE_ESTATICA = 0x400000

CUEVA = 0x4EAAC00        # free gap at the end of the code (last page padding)
CONT = 0x6BABE00         # free gap at the end of the data (last page padding)
PROLOGO = bytes.fromhex('554889e54157')   # push rbp; mov rbp,rsp; push r15

GRUPOS = {}
SONDAS = [  # group "dealer": (name, address)
    ('shop_request 0x3c241c0', 0x3c241c0),
    ('list_multi 0x3953e00', 0x3953e00),
    ('list_single 0x395af60', 0x395af60),
    ('local_request_multi 0x39547a0', 0x39547a0),
    ('local_response_multi 0x3954dd0', 0x3954dd0),
    ('read_json 0xf9d4a0', 0xf9d4a0),
    ('shop_parser 0x3967890', 0x3967890),
    ('response_single 0x395c700', 0x395c700),
]
GRUPOS['dealer'] = (0x4EAAC00, 0x6BABE00, SONDAS)
GRUPOS['save'] = (0x4EAAE00, 0x6BABF40, [
    ('EnterBatch 0x3865720', 0x3865720),
    ('LeaveBatch 0x3866630', 0x3866630),
    ('push_queue 0x1a573b0', 0x1a573b0),
    ('enqueue 0x1a574c0', 0x1a574c0),
    ('apply_record 0x1a5be70', 0x1a5be70),
    ('save_game 0x1a6b090', 0x1a6b090),
    ('write_disk 0x1a69fb0', 0x1a69fb0),
])

def recv_exact(s, n):
    buf = b''
    while len(buf) < n:
        chunk = s.recv(n - len(buf))
        if not chunk:
            raise ConnectionError('connection closed by the PS4')
        buf += chunk
    return buf


def send_cmd(s, cmd, body=b''):
    s.sendall(struct.pack('<III', PACKET_MAGIC, cmd, len(body)) + body)


def check_status(s, what):
    st = struct.unpack('<I', recv_exact(s, 4))[0]
    if st != CMD_SUCCESS:
        raise RuntimeError('%s failed with status 0x%08x' % (what, st))


def proc_list(s):
    send_cmd(s, CMD_PROC_LIST)
    check_status(s, 'PROC_LIST')
    n = struct.unpack('<I', recv_exact(s, 4))[0]
    out = []
    for _ in range(n):
        e = recv_exact(s, 36)
        out.append((e[:32].split(b'\0')[0].decode(errors='replace'), struct.unpack('<i', e[32:36])[0]))
    return out


def proc_maps(s, pid):
    send_cmd(s, CMD_PROC_MAPS, struct.pack('<I', pid))
    check_status(s, 'PROC_MAPS')
    n = struct.unpack('<I', recv_exact(s, 4))[0]
    out = []
    for _ in range(n):
        e = recv_exact(s, 58)
        start, end, off, prot = struct.unpack('<QQQH', e[32:58])
        out.append((start, end, off, prot, e[:32].split(b'\0')[0].decode(errors='replace')))
    return out


def proc_read(s, pid, addr, length):
    send_cmd(s, CMD_PROC_READ, struct.pack('<IQI', pid, addr, length))
    check_status(s, 'PROC_READ 0x%x' % addr)
    return recv_exact(s, length)


def proc_write(s, pid, addr, data):
    send_cmd(s, CMD_PROC_WRITE, struct.pack('<IQI', pid, addr, len(data)))
    check_status(s, 'PROC_WRITE 0x%x' % addr)
    s.sendall(data)
    check_status(s, 'PROC_WRITE data 0x%x' % addr)



def rel32(desde_fin, destino):
    return struct.pack('<i', destino - desde_fin)


def construir(base, grupo='dealer'):
    CUEVA, CONT, SONDAS = GRUPOS[grupo]
    off = base - BASE_ESTATICA
    cueva = CUEVA + off
    cont = CONT + off
    codigo = bytearray()
    saltos = []
    for i, (nombre, a) in enumerate(SONDAS):
        dir_ = a + off
        ini = cueva + len(codigo)
        c = bytearray()
        # inc dword [rip+X]
        c += b'\xff\x05' + rel32(ini + len(c) + 6, cont + 4 * i)
        if i == 0 and grupo == 'dealer':
            # mov [rip+X], edi ; mov [rip+X], edx  (requested shop and local flag)
            c += b'\x89\x3d' + rel32(ini + len(c) + 6, cont + 0x20)
            c += b'\x89\x15' + rel32(ini + len(c) + 6, cont + 0x24)
        if nombre.startswith('read_json'):
            # copy 96 bytes of the path (rdi) to CONT+0x40
            c += bytes.fromhex('56 57 51')                      # push rsi; push rdi; push rcx
            c += bytes.fromhex('48 85 ff 74 11')                # test rdi,rdi; jz (skip the copy)
            c += bytes.fromhex('48 89 fe')                      # mov rsi, rdi
            c += b'\x48\x8d\x3d' + rel32(ini + len(c) + 7, cont + 0x40)   # lea rdi,[rip+X]
            c += bytes.fromhex('b9 60 00 00 00')                # mov ecx, 0x60
            c += bytes.fromhex('f3 a4')                         # rep movsb
            c += bytes.fromhex('59 5f 5e')                      # pop rcx; pop rdi; pop rsi
        c += PROLOGO
        c += b'\xe9' + rel32(ini + len(c) + 5, dir_ + len(PROLOGO))
        codigo += c
        while len(codigo) % 16:
            codigo += b'\xcc'
        salto = b'\xe9' + rel32(dir_ + 5, ini) + b'\x90'
        saltos.append((nombre, dir_, salto))
    return cueva, cont, bytes(codigo), saltos


def main():
    if len(sys.argv) < 3 or sys.argv[2] not in ('add', 'read', 'remove'):
        print(__doc__)
        return
    s = socket.create_connection((sys.argv[1], 744), timeout=15)
    pid = base = None
    for nombre_p, p in [q for q in proc_list(s) if q[0].lower().startswith('eboot')]:
        for m in proc_maps(s, p):
            if TEXT_SIZE - 0x10000 <= (m[1] - m[0]) <= TEXT_SIZE + 0x100000:
                pid, base = p, m[0]
    if pid is None:
        print('GT7 is not running.')
        return
    grupo = sys.argv[3] if len(sys.argv) > 3 else 'dealer'
    if grupo not in GRUPOS:
        print('Unknown group: %s (use dealer or save)' % grupo)
        return
    cueva, cont, codigo, saltos = construir(base, grupo)
    accion = sys.argv[2]
    if accion == 'add':
        actual_cueva = proc_read(s, pid, cueva, len(codigo))
        if actual_cueva not in (bytes(len(codigo)), codigo):
            if any(proc_read(s, pid, d, 6) != PROLOGO for _, d, _ in saltos):
                print('Probes from an older version are installed: run "remove %s" first.' % grupo)
                return
        for nombre, d, salto in saltos:
            actual = proc_read(s, pid, d, 6)
            if actual not in (PROLOGO, salto):
                print('%s: unexpected bytes (%s); touching nothing.' % (nombre, actual.hex()))
                return
        proc_write(s, pid, cont, bytes(0xa0 if grupo == 'dealer' else 4 * len(saltos)))
        proc_write(s, pid, cueva, codigo)
        for nombre, d, salto in saltos:
            if proc_read(s, pid, d, 6) == PROLOGO:
                proc_write(s, pid, d, salto)
        print('Probes installed (%d). Counters zeroed.' % len(saltos))
    elif accion == 'remove':
        n = 0
        # also addresses from older versions of the script (in case they are still installed)
        extra = [0x1a5e460 + base - BASE_ESTATICA] if grupo == 'save' else []
        for d in [x[1] for x in saltos] + extra:
            actual = proc_read(s, pid, d, 6)
            if actual[0] == 0xe9 and actual[5] == 0x90:
                proc_write(s, pid, d, PROLOGO)
                n += 1
        print('Probes removed: %d.' % n)
    else:
        datos = proc_read(s, pid, cont, 0xa0 if grupo == 'dealer' else 4 * len(saltos))
        for i, (nombre, d, salto) in enumerate(saltos):
            puesta = proc_read(s, pid, d, 6) == salto
            print('%-38s %6d %s' % (nombre, struct.unpack_from('<I', datos, 4 * i)[0], '' if puesta else '(probe NOT installed)'))
        if grupo == 'dealer':
            print('last shop requested: %d   local mode: %d' % struct.unpack_from('<ii', datos, 0x20))
            ruta = datos[0x40:0xa0].split(b'\0')[0]
            print('last path read by read_json: %s' % ruta.decode('latin1', 'replace'))
    s.close()


if __name__ == '__main__':
    main()
