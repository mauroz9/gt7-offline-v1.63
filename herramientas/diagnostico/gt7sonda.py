#!/usr/bin/env python3
"""
gt7sonda.py - Pone "sondas" (contadores) en funciones de GT7 1.63 en caliente para saber por donde pasa el juego.
No cambia el comportamiento: cada sonda suma 1 a un contador y sigue con el codigo original.
Los contadores viven en memoria libre al final de los datos del juego.

Uso:
  python3 gt7sonda.py IP_DE_LA_PS4 poner  [GRUPO]  -> instala las sondas (y pone los contadores a 0)
  python3 gt7sonda.py IP_DE_LA_PS4 leer   [GRUPO]  -> muestra los contadores
  python3 gt7sonda.py IP_DE_LA_PS4 quitar [GRUPO]  -> restaura el codigo original
  GRUPO: tienda (por defecto) o guardado
Requisitos: GoldHEN activo, ps4debug-NG cargado (puerto 744) y GT7 abierto.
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

CUEVA = 0x4EAAC00        # hueco libre al final del codigo (relleno de la ultima pagina)
CONT = 0x6BABE00         # hueco libre al final de los datos (relleno de la ultima pagina)
PROLOGO = bytes.fromhex('554889e54157')   # push rbp; mov rbp,rsp; push r15

GRUPOS = {}
SONDAS = [  # grupo "tienda": (nombre, direccion)
    ('peticion_tienda 0x3c241c0', 0x3c241c0),
    ('lista_multiple 0x3953e00', 0x3953e00),
    ('lista_simple 0x395af60', 0x395af60),
    ('pide_local_multiple 0x39547a0', 0x39547a0),
    ('respuesta_local_multiple 0x3954dd0', 0x3954dd0),
    ('leer_json 0xf9d4a0', 0xf9d4a0),
    ('parser_tienda 0x3967890', 0x3967890),
    ('respuesta_simple 0x395c700', 0x395c700),
]
GRUPOS['tienda'] = (0x4EAAC00, 0x6BABE00, SONDAS)
GRUPOS['guardado'] = (0x4EAAE00, 0x6BABF40, [
    ('EnterBatch 0x3865720', 0x3865720),
    ('LeaveBatch 0x3866630', 0x3866630),
    ('mete_en_cola 0x1a573b0', 0x1a573b0),
    ('encola 0x1a574c0', 0x1a574c0),
    ('aplica_registro 0x1a5be70', 0x1a5be70),
    ('guarda_partida 0x1a6b090', 0x1a6b090),
    ('escribe_disco 0x1a69fb0', 0x1a69fb0),
])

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



def rel32(desde_fin, destino):
    return struct.pack('<i', destino - desde_fin)


def construir(base, grupo='tienda'):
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
        if i == 0 and grupo == 'tienda':
            # mov [rip+X], edi ; mov [rip+X], edx  (tienda pedida y si es local)
            c += b'\x89\x3d' + rel32(ini + len(c) + 6, cont + 0x20)
            c += b'\x89\x15' + rel32(ini + len(c) + 6, cont + 0x24)
        if nombre.startswith('leer_json'):
            # copia 96 bytes de la ruta (rdi) a CONT+0x40
            c += bytes.fromhex('56 57 51')                      # push rsi; push rdi; push rcx
            c += bytes.fromhex('48 85 ff 74 11')                # test rdi,rdi; jz (saltar la copia)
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
    if len(sys.argv) < 3 or sys.argv[2] not in ('poner', 'leer', 'quitar'):
        print(__doc__)
        return
    s = socket.create_connection((sys.argv[1], 744), timeout=15)
    pid = base = None
    for nombre_p, p in [q for q in proc_list(s) if q[0].lower().startswith('eboot')]:
        for m in proc_maps(s, p):
            if TEXT_SIZE - 0x10000 <= (m[1] - m[0]) <= TEXT_SIZE + 0x100000:
                pid, base = p, m[0]
    if pid is None:
        print('No encuentro GT7 en marcha.')
        return
    grupo = sys.argv[3] if len(sys.argv) > 3 else 'tienda'
    if grupo not in GRUPOS:
        print('Grupo desconocido: %s (usa tienda o guardado)' % grupo)
        return
    cueva, cont, codigo, saltos = construir(base, grupo)
    accion = sys.argv[2]
    if accion == 'poner':
        actual_cueva = proc_read(s, pid, cueva, len(codigo))
        if actual_cueva not in (bytes(len(codigo)), codigo):
            if any(proc_read(s, pid, d, 6) != PROLOGO for _, d, _ in saltos):
                print('Hay sondas de una version anterior puestas: ejecuta primero "quitar %s".' % grupo)
                return
        for nombre, d, salto in saltos:
            actual = proc_read(s, pid, d, 6)
            if actual not in (PROLOGO, salto):
                print('%s: bytes inesperados (%s); no toco nada.' % (nombre, actual.hex()))
                return
        proc_write(s, pid, cont, bytes(0xa0 if grupo == 'tienda' else 4 * len(saltos)))
        proc_write(s, pid, cueva, codigo)
        for nombre, d, salto in saltos:
            if proc_read(s, pid, d, 6) == PROLOGO:
                proc_write(s, pid, d, salto)
        print('Sondas puestas (%d). Contadores a cero.' % len(saltos))
    elif accion == 'quitar':
        n = 0
        # tambien direcciones de versiones anteriores del script (por si quedaron puestas)
        extra = [0x1a5e460 + base - BASE_ESTATICA] if grupo == 'guardado' else []
        for d in [x[1] for x in saltos] + extra:
            actual = proc_read(s, pid, d, 6)
            if actual[0] == 0xe9 and actual[5] == 0x90:
                proc_write(s, pid, d, PROLOGO)
                n += 1
        print('Sondas quitadas: %d.' % n)
    else:
        datos = proc_read(s, pid, cont, 0xa0 if grupo == 'tienda' else 4 * len(saltos))
        for i, (nombre, d, salto) in enumerate(saltos):
            puesta = proc_read(s, pid, d, 6) == salto
            print('%-38s %6d %s' % (nombre, struct.unpack_from('<I', datos, 4 * i)[0], '' if puesta else '(sonda NO puesta)'))
        if grupo == 'tienda':
            print('ultima tienda pedida: %d   modo local: %d' % struct.unpack_from('<ii', datos, 0x20))
            ruta = datos[0x40:0xa0].split(b'\0')[0]
            print('ultima ruta leida por leer_json: %s' % ruta.decode('latin1', 'replace'))
    s.close()


if __name__ == '__main__':
    main()
