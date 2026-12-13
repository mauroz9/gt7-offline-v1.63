#!/usr/bin/env python3
"""
generar_tienda.py - Genera las listas de concesionarios para GT7 1.63 offline a partir de GT7 Info
(https://github.com/ddm999/gt7info, rama web-new) y de la tabla codigo -> nombre interno (datos/codigo_label.csv).

Uso:
  git clone --depth 1 -b web-new https://github.com/ddm999/gt7info.git
  python3 generar_tienda.py gt7info ../../datos/codigo_label.csv tienda_diaria
  (opcional) zip -qr tienda_diaria.zip tienda_diaria

Genera:
  used_car_dealer_AAAAMMDD.json y shop_info_AAAAMMDD.json  para cada dia del ciclo de 1456 dias (208 semanas)
      que termina en FIN (por defecto 2026-12-10). shop_info lleva Leyendas (del dia) y Brand Central.
  used_car_dealer_BeforeMB601.json, used_car_dealer_CC_10..CC_19.json   listas fijas por menu del cafe (0-9)
  used_car_dealer_19700101.json, shop_info.json, legend/brand_central_19700101.json   reservas

IMPORTANTE: el ciclo (inicio y longitud) esta tambien escrito en el parche (cueva 0x4eab060).
Si cambias FIN o CICLO aqui, hay que regenerar esa cueva (ver docs/TECNICO.md).
"""
import csv, datetime, json, os, sys

CICLO = 1456
FIN = datetime.date(2026, 12, 10)


def main():
    if len(sys.argv) < 4:
        print(__doc__)
        return
    g, tabla, out = sys.argv[1] + '/_data/', sys.argv[2], sys.argv[3]
    os.makedirs(out, exist_ok=True)
    lab = {int(r['code']): r['label'] for r in csv.DictReader(open(tabla))}
    rd = lambda p: list(csv.DictReader(open(p)))

    def lista(filas):
        coches = []
        for r in filas:
            cid = int(r['id'])
            if cid in lab and r.get('state', 'normal') != 'soldout':
                coches.append({'id': len(coches) + 1, 'is_new': False, 'is_hot': False, 'is_pick': False,
                               'fluctuations': 0, 'price': int(r['cr']), 'rarity': 0, 'discount_price': 0,
                               'car_parameter': {'car_label': lab[cid], 'basic_info': {'variation': 0}}})
        return {'online_car_shop': {'cars': coches}}

    def fuente(carpeta, d):
        while not os.path.exists(g + carpeta + '/' + d.strftime('%y-%m-%d') + '.csv'):
            d -= datetime.timedelta(days=1)
        return g + carpeta + '/' + d.strftime('%y-%m-%d') + '.csv'

    def w(nombre, obj):
        json.dump(obj, open(os.path.join(out, nombre), 'w'), separators=(',', ':'))

    vacio = {'online_car_shop': {'cars': []}}
    bc_csv = sorted(f for f in os.listdir(g + 'brandcentral') if f.endswith('.csv'))[-1]
    bc = lista(rd(g + 'brandcentral/' + bc_csv))
    inicio = FIN + datetime.timedelta(days=1) - datetime.timedelta(days=CICLO)
    d = inicio
    while d <= FIN:
        t = d.strftime('%Y%m%d')
        w('used_car_dealer_%s.json' % t, lista(rd(fuente('used', d))))
        w('shop_info_%s.json' % t, {'used_car_dealer': vacio, 'legend_car_dealer': lista(rd(fuente('legend', d))),
                                     'brand_central_dealer': bc})
        d += datetime.timedelta(days=1)
    ult_u, ult_l = rd(fuente('used', FIN)), rd(fuente('legend', FIN))
    si = {'used_car_dealer': vacio, 'legend_car_dealer': lista(ult_l), 'brand_central_dealer': bc}
    w('used_car_dealer_19700101.json', lista(ult_u))
    w('shop_info.json', si)
    w('legend_car_dealer_19700101.json', lista(ult_l))
    w('brand_central_dealer_19700101.json', bc)
    menu = rd(g + 'used/menubook.csv')
    por_menu = lambda m: lista([r for r in menu if int(r['start']) <= m < int(r['end'])])
    w('used_car_dealer_BeforeMB601.json', por_menu(0))
    for m in range(10):
        w('used_car_dealer_CC_%d.json' % (10 + m), por_menu(m))
    print('Ciclo %s .. %s (%d dias). Brand Central: %s. Archivos en %s' % (inicio, FIN, CICLO, bc_csv, out))


if __name__ == '__main__':
    main()
