#!/usr/bin/env python3
"""
build_dealer_lists.py - Builds the dealership lists for offline GT7 1.63 from GT7 Info
(https://github.com/ddm999/gt7info, branch web-new) and the code -> internal name table (data/car_codes.csv).

Usage:
  git clone --depth 1 -b web-new https://github.com/ddm999/gt7info.git
  python3 build_dealer_lists.py gt7info ../../data/car_codes.csv dealer_lists
  (optional) zip -qrj dealer_lists.zip dealer_lists

Creates:
  used_car_dealer_YYYYMMDD.json and shop_info_YYYYMMDD.json  for every day of the 1456-day (208-week) cycle
      ending at END (default 2026-12-10). shop_info carries Legend Cars (of that day) and Brand Central.
  used_car_dealer_BeforeMB601.json, used_car_dealer_CC_10..CC_19.json   fixed lists per Cafe menu (0-9)
  used_car_dealer_19700101.json, shop_info.json, legend/brand_central_19700101.json   fallbacks

IMPORTANT: the cycle (start and length) is also hard-coded in the patch (cave at 0x4eab060).
If you change END or CYCLE here, that cave must be regenerated (see docs/TECHNICAL.md).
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
    print('Cycle %s .. %s (%d days). Brand Central: %s. Files in %s' % (inicio, FIN, CICLO, bc_csv, out))


if __name__ == '__main__':
    main()
