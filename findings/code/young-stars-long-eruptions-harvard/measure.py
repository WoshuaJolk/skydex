#!/usr/bin/env python3
"""Light curves of four young stars on Harvard plates (DASCH DR7): makes plates.csv, chart.csv and comparison_stars.csv.

    python3 measure.py      needs requests

g is the DASCH magnitude on the ATLAS-REFCAT2 g scale. A measurement counts if its image lies within 6 arcsec of the star, is at most
60 arcsec wide, and is on a plate that reaches g 12.5. Plates that reach limit_from (stars.csv) and give the star no magnitude are
kept as limits. On plates with wide images its light may have been given to a neighbour, so those limits are weaker.
Left out: series dny, dnr, dsy, dsr (yellow and red plates) and mf plates of 1950.5 to 1955, which look red-sensitive.
chart.csv has the measurements with images under 40 arcsec wide and an error of at most 0.6 mag.
"""
import csv, io, math, random, time, requests
from concurrent.futures import ThreadPoolExecutor
from statistics import median
API = 'https://api.starglass.cfa.harvard.edu/public/dasch/dr7/'; num = lambda x: float(x) if x not in ('', None) else math.nan
year = lambda t: 1900 + (t - 2415020.5) / 365.25

def call(ep, **kw):
    for _ in range(60):
        try:
            r = requests.post(API + ep, json=kw, timeout=90)
            if r.ok: return list(csv.DictReader(io.StringIO('\n'.join(r.json()))))
        except requests.RequestException: pass
        time.sleep(random.uniform(.5, 3))
    raise SystemExit('no answer')

curve = lambda c: call('lightcurve', refcat='atlas', gsc_bin_index=int(c['gsc_bin_index']), ref_number=int(c['ref_number']))

def day(jd):
    z = int(jd + .5); a = int((z - 1867216.25) / 36524.25); a = z + 1 + a - a // 4; b = a + 1524; c = int((b - 122.1) / 365.25)
    d = int(365.25 * c); e = int((b - d) / 30.6001); mo = e - 1 if e < 14 else e - 13
    return f'{c - 4716 if mo > 2 else c - 4715}-{mo:02d}-{b - d - int(30.6001 * e):02d}'

rows, comp = [], []
for s in csv.DictReader(open('stars.csv')):
    ra, de = float(s['ra_deg']), float(s['dec_deg']); off = lambda c: math.hypot(num(c['dra_asec']), num(c['ddec_asec']))
    F = call('querycat', refcat='atlas', ra_deg=ra, dec_deg=de, radius_arcsec=900); me = min(F, key=off); seen = {}
    for l in curve(me):
        t, L, m, w = num(l['date_jd']), num(l['limiting_mag_local']), num(l['magcal_magdep']), num(l['fwhm_deg']) * 3600; y = year(t)
        if l['series'] in ('dny', 'dnr', 'dsy', 'dsr') or (l['series'] == 'mf' and 1950.5 < y < 1955): continue
        p = l['series'] + l['plate_number'].zfill(5); base = [s['star'], p, day(t), round(y, 3)]
        if m < 90:
            d = math.hypot((num(l['ra_deg']) - ra) * math.cos(math.radians(de)), num(l['dec_deg']) - de) * 3600
            if d <= 6 and w <= 60 and L >= 12.5 and m < L + .3: seen[p] = base + [round(m, 2), round(max(num(l['magcal_local_rms']) or .1, .1), 2), round(L, 2), round(d, 1), round(w)]
            else: seen.setdefault(p, None)
        elif L >= float(s['limit_from']): seen.setdefault(p, base + ['', '', round(L, 2), '', ''])
    rows += sorted((r for r in seen.values() if r), key=lambda r: r[3])
    A, B = ([float(x) for x in s[k].split('-')] for k in ('compare_quiet', 'compare_bright'))
    C = sorted((c for c in F if c['stdmag'] and 12.4 < num(c['stdmag']) < 14.2 and off(c) > 60), key=lambda c: -num(c['num_matches'] or 0))[:14]
    with ThreadPoolExecutor(4) as E: K = list(E.map(curve, C))
    for c, k in zip(C, K):
        k = [(year(num(l['date_jd'])), num(l['magcal_magdep'])) for l in k if num(l['magcal_magdep']) < 90 and l['series'] not in ('dny', 'dnr', 'dsy', 'dsr')]
        a, b = ([m for y, m in k if u <= y < v] for u, v in (A, B))
        if len(a) > 4 and len(b) > 4: comp.append([s['star'], c['ref_number'], round(off(c)), c['stdmag'], len(a), round(median(a), 2), len(b), round(median(b), 2), round(median(b) - median(a), 2)])
def save(f, head, R):
    with open(f, 'w', newline='') as o: w = csv.writer(o, lineterminator='\n'); w.writerow(head.split()); w.writerows(R)
save('plates.csv', 'star plate date year g error limit offset_arcsec image_width_arcsec', rows)
save('chart.csv', 'star year g error', [[r[0], r[3], r[4], r[5]] for r in rows if r[4] != '' and r[8] < 40 and r[5] <= .6])
save('comparison_stars.csv', 'star atlas_ref_number distance_arcsec catalogue_g plates_quiet g_quiet plates_bright g_bright change', comp)
