#!/usr/bin/env python3
"""
gt7dns.py - Mini servidor DNS que REENVIA todas las consultas a tu DNS de siempre
y apunta cada una (hora, quien pregunta, dominio, respuesta y lo que tardo) en ~/tmp/gt7_dns.log.
No bloquea nada: la PS4 funciona igual que siempre.

Uso:  sudo python3 gt7dns.py [DNS_REENVIO]     (por defecto 1.1.1.1; Ctrl+C para parar)
Luego pon la IP de tu ordenador como DNS de la PS4.
"""
import socket, struct, time, os, threading

ESCUCHA = ('0.0.0.0', 53)
import sys
DESTINO = (sys.argv[1] if len(sys.argv) > 1 else '1.1.1.1', 53)
LOG = os.path.expanduser('~%s/tmp/gt7_dns.log' % os.environ.get('SUDO_USER', ''))


def nombre(pkt, i=12):
    partes = []
    while i < len(pkt):
        n = pkt[i]
        if n == 0:
            i += 1
            break
        if n & 0xC0:
            i += 2
            break
        partes.append(pkt[i + 1:i + 1 + n].decode('latin1'))
        i += 1 + n
    tipo = struct.unpack('>H', pkt[i:i + 2])[0] if i + 2 <= len(pkt) else 0
    return '.'.join(partes), tipo


def ips(resp):
    # extrae las direcciones A de la respuesta (simple)
    out = []
    try:
        qd, an = struct.unpack('>HH', resp[4:8])
        i = 12
        for _ in range(qd):
            while resp[i] != 0:
                if resp[i] & 0xC0:
                    i += 1
                    break
                i += 1 + resp[i]
            i += 5
        for _ in range(an):
            if resp[i] & 0xC0:
                i += 2
            else:
                while resp[i] != 0:
                    i += 1 + resp[i]
                i += 1
            t, c, ttl, l = struct.unpack('>HHIH', resp[i:i + 10])
            i += 10
            if t == 1 and l == 4:
                out.append(socket.inet_ntoa(resp[i:i + 4]))
            i += l
    except Exception:
        pass
    return ','.join(out) or '-'


def atender(srv, datos, cliente, log, cerrojo):
    t0 = time.time()
    dom, tipo = nombre(datos)
    up = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    up.settimeout(5)
    try:
        up.sendto(datos, DESTINO)
        resp, _ = up.recvfrom(4096)
        srv.sendto(resp, cliente)
        res = ips(resp)
    except socket.timeout:
        res = 'SIN RESPUESTA'
    finally:
        up.close()
    linea = '%s %-15s %-55s tipo=%-3d -> %s (%d ms)\n' % (
        time.strftime('%H:%M:%S', time.localtime(t0)) + ('.%03d' % int((t0 % 1) * 1000)),
        cliente[0], dom, tipo, res, (time.time() - t0) * 1000)
    with cerrojo:
        log.write(linea)
        log.flush()
        print(linea, end='')


def main():
    srv = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind(ESCUCHA)
    cerrojo = threading.Lock()
    log = open(LOG, 'a')
    print('DNS de registro escuchando en el puerto 53; reenvia a %s. Ctrl+C para parar.' % DESTINO[0])
    try:
        while True:
            datos, cliente = srv.recvfrom(4096)
            threading.Thread(target=atender, args=(srv, datos, cliente, log, cerrojo), daemon=True).start()
    except KeyboardInterrupt:
        print('\nParado. Registro en %s' % LOG)


if __name__ == '__main__':
    main()
