#!/usr/bin/env python3
"""
subir_tienda.py - Sube por FTP (GoldHEN, puerto 2121) todas las listas de concesionarios a la carpeta de datos de GT7.

Uso (con GT7 abierto, para que exista su carpeta /mnt/sandbox/CUSA24767_000):
  python3 subir_tienda.py IP_DE_LA_PS4 tienda_diaria.zip      (o una carpeta con los .json)
"""
import ftplib, os, sys, zipfile

DESTINO = '/mnt/sandbox/CUSA24767_000/download0/APP_DATA'


def archivos(origen):
    if os.path.isdir(origen):
        for n in sorted(os.listdir(origen)):
            if n.endswith('.json'):
                yield n, open(os.path.join(origen, n), 'rb')
    else:
        z = zipfile.ZipFile(origen)
        for n in z.namelist():
            if n.endswith('.json'):
                yield os.path.basename(n), z.open(n)


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        return
    lista = list(archivos(sys.argv[2]))
    ftp = ftplib.FTP()
    ftp.connect(sys.argv[1], 2121, timeout=30)
    ftp.login()
    ftp.cwd(DESTINO)
    for i, (n, f) in enumerate(lista, 1):
        ftp.storbinary('STOR ' + n, f)
        if i % 100 == 0 or i == len(lista):
            print('  %d / %d subidos' % (i, len(lista)))
    ftp.quit()
    print('Listo: %d archivos en %s' % (len(lista), DESTINO))


if __name__ == '__main__':
    main()
