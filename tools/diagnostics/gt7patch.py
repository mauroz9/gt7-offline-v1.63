#!/usr/bin/env python3
"""
gt7patch.py - Applies or removes GT7 1.63 patches LIVE (with the game running), without rebooting.
Changes are lost when the game closes; to make them permanent they must be in the GoldHEN XML.

Usage:
  python3 gt7patch.py PS4_IP list              -> shows every patch and whether it is applied
  python3 gt7patch.py PS4_IP apply NAME        -> applies it (checks the original bytes first)
  python3 gt7patch.py PS4_IP remove NAME       -> restores the original bytes
  (NAME can be "all")
Requirements: GoldHEN running, ps4debug-NG loaded (port 744) and GT7 open.
"""
import socket, struct, sys, os

PACKET_MAGIC = 0xFFAABBCC
CMD_SUCCESS = 0x80000000
CMD_PROC_LIST = 0xBDAA0001
CMD_PROC_READ = 0xBDAA0002
CMD_PROC_MAPS = 0xBDAA0004

# Size of the 1.63 eboot text segment (used to recognise the module base)
TEXT_SIZE = 0x4AAABF8

CMD_PROC_WRITE = 0xBDAA0003
BASE_ESTATICA = 0x400000

# name: (address, new bytes, original bytes, description)
PARCHES = {
    'exp1_isoffline':   (0x38667f0, '31c0c3', '554889', 'Save manager: IsOffline -> false'),
    'exp1_localdata':   (0x3866870, 'b001c3', '554889', 'Save manager: IsUseLocalData -> true'),
    'exp1_serverdata':  (0x3866890, '31c0c3', '554889', 'Save manager: IsUseServerData -> false'),
    'exp3_bm_online':   (0x3866950, 'b001c3', '554889', 'Save manager: IsOnline -> true'),
    'exp2_player':      (0x3b96430, 'b001c3', '554889', 'PlayerStatus IsOnline (antiguo) -> verdadero'),
    'exp4_login':       (0x2f771d0, 'b001c3', '554889', 'MLoginUser::isOnline -> true (removes the sign-in wait)'),
    'exp5_usados_local':(0x395b1e7, '31c0909090', 'e8a494f8ff', 'Used car dealer: local list instead of server'),
    'exp6_ruta_a':      (0x4692290, '2f4150505f444154412f25735f31393730303130312e6a736f6e00', '63617273686f702f25732f31393730303130312e6a736f6e000000', 'Generic local list -> /APP_DATA/<shop>_19700101.json'),
    'exp8_usados_local2':(0x3953e29, '31c0909090', 'e86208f9ff', 'Dealer (multi request GetCarItemListsAsync): local list'),
    'exp9_prueba_a':    (0x4692290, '2f4150505f444154412f4361636865496e666f2e6a736f6e00', '2f4150505f444154412f25732e6a736f6e0000000000000000', 'TEST: generic list -> /APP_DATA/CacheInfo.json (a file that already exists)'),
    'exp9_prueba_b':    (0x46922b0, '2f4150505f444154412f4361636865496e666f2e6a736f6e00', '2f4150505f444154412f25732e6a736f6e0000000000000000', 'TEST: named list -> /APP_DATA/CacheInfo.json (a file that already exists)'),
    'exp10_shopinfo_local':(0x3954573, 'b201', '31d2', 'Dealer: local shop_info (/APP_DATA/shop_info.json) instead of server'),
    'exp11_ruta_c':     (0x46922d0, '2f4150505f444154412f25732e6a736f6e000000', '25732f25346425303264253032642e6a736f6e00', 'Dated path (shop_info) -> /APP_DATA/<name>.json'),
    'exp12_registro_a': (0x1a572e6, '9090', '7406', 'Save: create change record even if +0x11 (online) is 0'),
    'exp12_registro_b': (0x1a576d9, '9090', '7473', 'Save: second record check without requiring online'),
    'ciclo_fecha_fix':  (0x4eab060, '89f82d1a89250005c071000031d2b9b0050000f7f18dba1a892500e9106b5cfe', '89f82d8e4b000005c071000031d2b9b0050000f7f18dba8e4b0000e9106b5cfe', 'Perpetual rotation: fixes the cycle cave (Julian days)'),
    'exp7_ruta_a':      (0x4692290, '2f4150505f444154412f25732e6a736f6e0000000000000000', '63617273686f702f25732f31393730303130312e6a736f6e00', 'Generic local list -> /APP_DATA/<shop>.json (single file)'),
    'exp7_ruta_b':      (0x46922b0, '2f4150505f444154412f25732e6a736f6e0000', '63617273686f702f25732f25732e6a736f6e00', 'Named local list -> /APP_DATA/<shop>.json (single file)'),
    'exp6_ruta_b':      (0x46922b0, '2f4150505f444154412f25735f25732e6a736f6e00', '63617273686f702f25732f25732e6a736f6e000000', 'Named local list -> /APP_DATA/<shop>_<name>.json'),
}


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


def main():
    if len(sys.argv) < 3 or sys.argv[2] not in ('list', 'apply', 'remove'):
        print(__doc__)
        return
    accion = sys.argv[2]
    s = socket.create_connection((sys.argv[1], 744), timeout=15)
    pid = base = None
    for nombre_p, p in [q for q in proc_list(s) if q[0].lower().startswith('eboot')]:
        for m in proc_maps(s, p):
            if TEXT_SIZE - 0x10000 <= (m[1] - m[0]) <= TEXT_SIZE + 0x100000:
                pid, base = p, m[0]
    if pid is None:
        print('GT7 is not running.')
        return
    if accion == 'list':
        nombres = list(PARCHES)
    else:
        if len(sys.argv) < 4:
            print('Missing patch NAME. Use "list" to see them.')
            return
        nombres = list(PARCHES) if sys.argv[3] == 'all' else [sys.argv[3]]
    for n in nombres:
        if n not in PARCHES:
            print('Unknown patch "%s". Use "list" to see them.' % n)
            continue
        addr, nuevo, orig, desc = PARCHES[n]
        nuevo, orig = bytes.fromhex(nuevo), bytes.fromhex(orig)
        real = base + addr - BASE_ESTATICA
        actual = proc_read(s, pid, real, len(nuevo))
        estado = 'APPLIED' if actual == nuevo else ('original' if actual == orig else 'UNKNOWN (%s)' % actual.hex())
        if accion == 'list':
            print('%-18s %-12s %s' % (n, estado, desc))
            continue
        objetivo, esperado = (nuevo, orig) if accion == 'apply' else (orig, nuevo)
        if actual == objetivo:
            print('%-18s already %s' % (n, 'applied' if accion == 'apply' else 'removed'))
            continue
        if actual != esperado:
            print('%-18s NOT touched: unexpected bytes (%s)' % (n, actual.hex()))
            continue
        proc_write(s, pid, real, objetivo)
        ok = proc_read(s, pid, real, len(objetivo)) == objetivo
        print('%-18s %s' % (n, ('applied' if accion == 'apply' else 'removed') if ok else 'WRITE FAILED'))
    s.close()


if __name__ == '__main__':
    main()
