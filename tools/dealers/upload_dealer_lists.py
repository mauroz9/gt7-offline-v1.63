#!/usr/bin/env python3
"""
upload_dealer_lists.py - Uploads every dealership list over FTP (GoldHEN, port 2121) to GT7's data folder.

Usage (with GT7 open, so its /mnt/sandbox/CUSA24767_000 folder exists):
  python3 upload_dealer_lists.py PS4_IP dealer_lists.zip      (or a folder containing the .json files)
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
            print('  %d / %d uploaded' % (i, len(lista)))
    ftp.quit()
    print('Done: %d files in %s' % (len(lista), DESTINO))


if __name__ == '__main__':
    main()
