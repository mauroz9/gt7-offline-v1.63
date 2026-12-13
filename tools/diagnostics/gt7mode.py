#!/usr/bin/env python3
"""
gt7mode.py - EXPERIMENT: changes the mode of GT7 1.63's save-data manager in memory (ps4debug-NG).
The change only lives in the game's memory: it is gone when GT7 closes.

Usage:  python3 gt7mode.py PS4_IP MODE
        (MODE: 0 = offline, 4 = local data)
Requirements: GoldHEN running, ps4debug-NG loaded (port 744) and GT7 open at the main menu.
Writes 4 bytes into the game process memory; touches no files.
"""
import socket, struct, sys, os

PACKET_MAGIC = 0xFFAABBCC
CMD_SUCCESS = 0x80000000
CMD_PROC_LIST = 0xBDAA0001
CMD_PROC_READ = 0xBDAA0002
CMD_PROC_MAPS = 0xBDAA0004

# Size of the 1.63 eboot text segment (used to recognise the module base)
TEXT_SIZE = 0x4AAABF8
# .bss area holding the method symbols (module-relative addresses, base 0)
BSS_LO, BSS_HI = 0x5570000, 0x5578000

# Method table of GTGameSystem::UserData::MBatchManagerBehavior (symbol -> name)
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


CMD_PROC_WRITE = 0xBDAA0003
SINGLETON_PTR = 0x6b828a8


def proc_write(s, pid, addr, data):
    send_cmd(s, CMD_PROC_WRITE, struct.pack('<IQI', pid, addr, len(data)))
    check_status(s, 'PROC_WRITE (setup)')
    s.sendall(data)
    check_status(s, 'PROC_WRITE 0x%x' % addr)


def nombre_modo(m):
    return {0: 'OFFLINE', 4: 'LOCAL DATA'}.get(m, 'SERVER' if m >= 5 else 'intermediate (1-3)' if m > 0 else 'unknown')


def main():
    if len(sys.argv) < 3:
        print('Usage: python3 gt7mode.py PS4_IP MODE [ONLINE 0/1]')
        return
    nuevo = int(sys.argv[2])
    s = socket.create_connection((sys.argv[1], 744), timeout=15)
    pid = None
    for nombre_p, p in [q for q in proc_list(s) if q[0].lower().startswith('eboot')]:
        maps = proc_maps(s, p)
        if any(m[0] == 0x400000 and (m[1] - m[0]) >= TEXT_SIZE - 0x10000 for m in maps):
            pid = p
    if pid is None:
        print('GT7 is not running.')
        return
    obj = struct.unpack('<Q', proc_read(s, pid, SINGLETON_PTR, 8))[0]
    raw = proc_read(s, pid, obj, 0x20)
    # safety check: the object is constructed with (100, 16000)
    if struct.unpack('<QQ', raw[:16]) != (100, 16000):
        print('The object does not look as expected; writing nothing.')
        return
    antes = struct.unpack('<i', raw[0x14:0x18])[0]
    print('Current mode: %d (%s)' % (antes, nombre_modo(antes)))
    if len(sys.argv) > 3:
        print('Online (+0x11) before: %d' % raw[0x11])
        proc_write(s, pid, obj + 0x11, bytes([int(sys.argv[3])]))
        print('Online (+0x11) now: %d' % proc_read(s, pid, obj + 0x11, 1)[0])
    proc_write(s, pid, obj + 0x14, struct.pack('<i', nuevo))
    despues = struct.unpack('<i', proc_read(s, pid, obj + 0x14, 4))[0]
    print('Mode now:     %d (%s)' % (despues, nombre_modo(despues)))
    print('To undo: python3 gt7mode.py %s %d %d  (or close the game)' % (sys.argv[1], antes, raw[0x11]))
    s.close()


if __name__ == '__main__':
    main()
