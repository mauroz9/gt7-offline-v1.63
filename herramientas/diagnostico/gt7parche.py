#!/usr/bin/env python3
"""
gt7parche.py - Aplica o quita parches de GT7 1.63 EN CALIENTE (con el juego abierto), sin reiniciar.
Los cambios se pierden al cerrar el juego; para que sean permanentes siguen haciendo falta en el XML de GoldHEN.

Uso:
  python3 gt7parche.py IP_DE_LA_PS4 lista              -> muestra cada parche y si esta aplicado
  python3 gt7parche.py IP_DE_LA_PS4 aplicar NOMBRE     -> lo aplica (comprueba antes los bytes originales)
  python3 gt7parche.py IP_DE_LA_PS4 quitar NOMBRE      -> restaura los bytes originales
  (NOMBRE puede ser "todos")
Requisitos: GoldHEN activo, ps4debug-NG cargado (puerto 744) y GT7 abierto.
"""
import socket, struct, sys, os

PACKET_MAGIC = 0xFFAABBCC
CMD_SUCCESS = 0x80000000
CMD_PROC_LIST = 0xBDAA0001
CMD_PROC_READ = 0xBDAA0002
CMD_PROC_MAPS = 0xBDAA0004

# Tamano del segmento de codigo del eboot 1.63 (para reconocer la base del modulo)
TEXT_SIZE = 0x4AAABF8

CMD_PROC_WRITE = 0xBDAA0003
BASE_ESTATICA = 0x400000

# nombre: (direccion, bytes nuevos, bytes originales, descripcion)
PARCHES = {
    'exp1_isoffline':   (0x38667f0, '31c0c3', '554889', 'Gestor de partida: IsOffline -> falso'),
    'exp1_localdata':   (0x3866870, 'b001c3', '554889', 'Gestor de partida: IsUseLocalData -> verdadero'),
    'exp1_serverdata':  (0x3866890, '31c0c3', '554889', 'Gestor de partida: IsUseServerData -> falso'),
    'exp3_bm_online':   (0x3866950, 'b001c3', '554889', 'Gestor de partida: IsOnline -> verdadero'),
    'exp2_player':      (0x3b96430, 'b001c3', '554889', 'PlayerStatus IsOnline (antiguo) -> verdadero'),
    'exp4_login':       (0x2f771d0, 'b001c3', '554889', 'MLoginUser::isOnline -> verdadero (quita la espera de inicio de sesion)'),
    'exp5_usados_local':(0x395b1e7, '31c0909090', 'e8a494f8ff', 'Concesionario de usados: lista local en vez de servidor'),
    'exp6_ruta_a':      (0x4692290, '2f4150505f444154412f25735f31393730303130312e6a736f6e00', '63617273686f702f25732f31393730303130312e6a736f6e000000', 'Lista local generica -> /APP_DATA/<tienda>_19700101.json'),
    'exp8_usados_local2':(0x3953e29, '31c0909090', 'e86208f9ff', 'Concesionario (peticion multiple GetCarItemListsAsync): lista local'),
    'exp9_prueba_a':    (0x4692290, '2f4150505f444154412f4361636865496e666f2e6a736f6e00', '2f4150505f444154412f25732e6a736f6e0000000000000000', 'PRUEBA: lista generica -> /APP_DATA/CacheInfo.json (archivo que ya existe)'),
    'exp9_prueba_b':    (0x46922b0, '2f4150505f444154412f4361636865496e666f2e6a736f6e00', '2f4150505f444154412f25732e6a736f6e0000000000000000', 'PRUEBA: lista con nombre -> /APP_DATA/CacheInfo.json (archivo que ya existe)'),
    'exp10_shopinfo_local':(0x3954573, 'b201', '31d2', 'Concesionario: shop_info local (/APP_DATA/shop_info.json) en vez de servidor'),
    'exp11_ruta_c':     (0x46922d0, '2f4150505f444154412f25732e6a736f6e000000', '25732f25346425303264253032642e6a736f6e00', 'Ruta con fecha (shop_info) -> /APP_DATA/<nombre>.json'),
    'exp12_registro_a': (0x1a572e6, '9090', '7406', 'Guardado: crear registro de cambios aunque +0x11 (conectado) sea 0'),
    'exp12_registro_b': (0x1a576d9, '9090', '7473', 'Guardado: segunda comprobacion de registro sin exigir conectado'),
    'ciclo_fecha_fix':  (0x4eab060, '89f82d1a89250005c071000031d2b9b0050000f7f18dba1a892500e9106b5cfe', '89f82d8e4b000005c071000031d2b9b0050000f7f18dba8e4b0000e9106b5cfe', 'Rotacion perpetua: corrige la cueva del ciclo (dias julianos)'),
    'exp7_ruta_a':      (0x4692290, '2f4150505f444154412f25732e6a736f6e0000000000000000', '63617273686f702f25732f31393730303130312e6a736f6e00', 'Lista local generica -> /APP_DATA/<tienda>.json (un solo archivo)'),
    'exp7_ruta_b':      (0x46922b0, '2f4150505f444154412f25732e6a736f6e0000', '63617273686f702f25732f25732e6a736f6e00', 'Lista local con nombre -> /APP_DATA/<tienda>.json (un solo archivo)'),
    'exp6_ruta_b':      (0x46922b0, '2f4150505f444154412f25735f25732e6a736f6e00', '63617273686f702f25732f25732e6a736f6e000000', 'Lista local con nombre -> /APP_DATA/<tienda>_<nombre>.json'),
}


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
    check_status(s, 'PROC_WRITE datos 0x%x' % addr)


def main():
    if len(sys.argv) < 3 or sys.argv[2] not in ('lista', 'aplicar', 'quitar'):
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
        print('No encuentro GT7 en marcha.')
        return
    if accion == 'lista':
        nombres = list(PARCHES)
    else:
        if len(sys.argv) < 4:
            print('Falta el NOMBRE del parche. Usa "lista" para verlos.')
            return
        nombres = list(PARCHES) if sys.argv[3] == 'todos' else [sys.argv[3]]
    for n in nombres:
        if n not in PARCHES:
            print('No conozco el parche "%s". Usa "lista" para verlos.' % n)
            continue
        addr, nuevo, orig, desc = PARCHES[n]
        nuevo, orig = bytes.fromhex(nuevo), bytes.fromhex(orig)
        real = base + addr - BASE_ESTATICA
        actual = proc_read(s, pid, real, len(nuevo))
        estado = 'APLICADO' if actual == nuevo else ('original' if actual == orig else 'DESCONOCIDO (%s)' % actual.hex())
        if accion == 'lista':
            print('%-18s %-12s %s' % (n, estado, desc))
            continue
        objetivo, esperado = (nuevo, orig) if accion == 'aplicar' else (orig, nuevo)
        if actual == objetivo:
            print('%-18s ya estaba %s' % (n, 'aplicado' if accion == 'aplicar' else 'quitado'))
            continue
        if actual != esperado:
            print('%-18s NO lo toco: los bytes no son los esperados (%s)' % (n, actual.hex()))
            continue
        proc_write(s, pid, real, objetivo)
        ok = proc_read(s, pid, real, len(objetivo)) == objetivo
        print('%-18s %s' % (n, ('aplicado' if accion == 'aplicar' else 'quitado') if ok else 'FALLO al escribir'))
    s.close()


if __name__ == '__main__':
    main()
