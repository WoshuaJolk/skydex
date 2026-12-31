#!/usr/bin/env python3
"""Old outbursts of dwarf novae on Harvard plates (DASCH DR7): makes plates.csv.

    python3 measure.py      needs requests; keeps answers in ./cache

stars.csv lists the stars and the plates that count. We looked at the image of every plate in it.
B is the DASCH magnitude on the APASS B scale. It is taken from any catalogue entry within 30 arcsec whose image lies within
14 arcsec of the star, because DASCH often files the light of a star in outburst under a neighbour.
chart.csv holds the measured points of six well-covered outbursts, for the chart.
"""
import csv, io, json, math, os, random, time, requests
from concurrent.futures import ThreadPoolExecutor
API = 'https://api.starglass.cfa.harvard.edu/public/dasch/dr7/'
num = lambda x: float(x) if x not in ('', None) else math.nan
os.makedirs('cache', exist_ok=True)

def call(ep, key, **kw):
    f = f'cache/{key}.json'
    if os.path.exists(f): return json.load(open(f))
    for _ in range(60):
        try:
            r = requests.post(API + ep, json=kw, timeout=60)
            if r.ok: d = list(csv.DictReader(io.StringIO('\n'.join(r.json())))); json.dump(d, open(f, 'w')); return d
        except requests.RequestException: pass
        time.sleep(random.uniform(.5, 3))
    raise SystemExit('no answer ' + key)

def star(s):
    ra, de = float(s['ra_deg']), float(s['dec_deg']); P = {}
    for c in call('querycat', 'cat_' + s['star'].replace(' ', '_'), refcat='apass', ra_deg=ra, dec_deg=de, radius_arcsec=30):
        if int(c['num_matches'] or 0) < 1: continue
        for l in call('lightcurve', 'lc_' + c['ref_number'], refcat='apass', gsc_bin_index=int(c['gsc_bin_index']), ref_number=int(c['ref_number'])):
            p = l['series'] + l['plate_number'].zfill(5); m, L = num(l['magcal_magdep']), num(l['limiting_mag_local'])
            d = math.hypot((num(l['ra_deg']) - ra) * math.cos(math.radians(de)), num(l['dec_deg']) - de) * 3600 if l['ra_deg'] else 999
            q = P.setdefault(p, [num(l['date_jd']), L, None, None])
            if q[1] != q[1]: q[1] = L
            if m < 90 and d < 14 and L - m > .2 and (q[2] is None or m < q[2]): q[2:] = [m, max(num(l['magcal_local_rms']), .1)]
    return P

def utc(jd):
    z = int(jd + .5); f = jd + .5 - z; a = int((z - 1867216.25) / 36524.25); a = z + 1 + a - a // 4; b = a + 1524; c = int((b - 122.1) / 365.25)
    d = int(365.25 * c); e = int((b - d) / 30.6001); mo = e - 1 if e < 14 else e - 13; m = int(f * 1440)
    return f'{c - 4716 if mo > 2 else c - 4715}-{mo:02d}-{b - d - int(30.6001 * e):02d} {m // 60:02d}:{m % 60:02d}'

if __name__ == '__main__':
    S = list(csv.DictReader(open('stars.csv'))); one = {s['star']: s for s in S}
    with ThreadPoolExecutor(8) as E: D = dict(zip(one, E.map(star, one.values())))
    f = open('plates.csv', 'w', newline=''); w = csv.writer(f); w.writerow('star outburst plate utc days B error limit state'.split())
    for s in S:
        P = D[s['star']]; bright = {p: P[p][0] for p in s['seen'].split() + s['seen_unmeasured'].split()}; t0 = min(bright.values())
        for p in sorted(s['absent'].split() + list(bright), key=lambda p: P[p][0]):
            t, L, m, r = P[p]; on = p in s['seen'].split()
            if on and m is None: raise SystemExit('no magnitude ' + p)
            w.writerow([s['star'], s['outburst'], p, utc(t), round(t - t0, 2), round(m, 2) if on else '', round(r, 2) if on else '', '' if p in bright else round(L, 1),
                        'in outburst' if on else 'in outburst, not measured' if p in bright else 'not in outburst'])
    f.close()
    pick = {('1RXS J203242.4+104937', '1947'), ('ASASSN-20pv', '1939'), ('PNV J05580574-0011155', '1946'), ('TCP J01565167+4230076', '1950'), ('SDSS J101421.55+063857.7', '1940'), ('Gaia DR4 6019383509892755456', '1941')}
    w = None; rows = [r for r in csv.DictReader(open('plates.csv')) if r['B'] and (r['star'], r['outburst']) in pick]
    with open('chart.csv', 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['outburst', 'days', 'B', 'error']); w.writerows([r['star'].split('+')[0].split('-0')[0] + ', ' + r['outburst'], r['days'], r['B'], r['error']] for r in rows)
