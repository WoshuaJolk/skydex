#!/usr/bin/env python3
"""Light curve of Hen 3-40 on Harvard plates (DASCH DR7), corrected plate by plate with nearby stars.

    python3 measure.py      needs numpy, astropy, requests; writes plates.csv and comparison_stars.csv

Magnitudes are on the g scale of ATLAS-REFCAT2. On each plate the DASCH magnitude of the star is corrected by the median offset of the
8 comparison stars nearest to it in brightness (g 7.8 to 12.2, within 25 arcmin) from their own long-term medians.
Plates with fewer than 4 such stars are left out. For 1916 to 1922, plates that do not show the star are kept with their limit.
"""
import csv, io, time, numpy as np, requests
from concurrent.futures import ThreadPoolExecutor
from astropy.time import Time
API = 'https://api.starglass.cfa.harvard.edu/public/dasch/dr7/'; RA, DEC = 112.9196567, -41.5890924

def call(ep, **kw):
    for k in range(7):
        r = requests.post(API + ep, json=kw, timeout=120)
        if r.ok: return list(csv.DictReader(io.StringIO('\n'.join(r.json()))))
        time.sleep(2 ** k)
    r.raise_for_status()

def curve(s):
    out = {}
    for l in call('lightcurve', refcat='atlas', gsc_bin_index=int(s['gsc_bin_index']), ref_number=int(s['ref_number'])):
        try: t, lim = float(l['date_jd']), float(l['limiting_mag_local'])
        except ValueError: continue
        m = float(l['magcal_magdep'] or 99); out[l['series'] + l['plate_number'].zfill(5)] = (t, m if m < 90 else None, lim)
    return out

year = lambda t: 1900 + (t - 2415020.5) / 365.25
S = [s for s in call('querycat', refcat='atlas', ra_deg=RA, dec_deg=DEC, radius_arcsec=1500) if s['stdmag'] and int(s['num_matches'] or 0) > 100]
r = lambda s: np.hypot(float(s['dra_asec']), float(s['ddec_asec'])); me = min(S, key=r)
C = sorted([s for s in S if s is not me and int(s['num_matches']) > 200 and 7.8 < float(s['stdmag']) < 12.2], key=lambda s: float(s['stdmag']))[:26]
with ThreadPoolExecutor(2) as E: star, *D = E.map(curve, [me] + C)
med = [np.median([v[1] for v in d.values() if v[1]]) for d in D]; rows = []; comp = []
for p, (t, m, lim) in sorted(star.items(), key=lambda x: x[1][0]):
    base = [p, Time(t, format='jd').iso[:10], round(year(t), 3)]
    if m and lim - m > .3:
        o = [d[p][1] - k for d, k in sorted(((d, k) for d, k in zip(D, med) if p in d and d[p][1] and abs(d[p][1] - k) < 1.5), key=lambda z: abs(z[1] - m))[:8]]
        if len(o) >= 4: rows.append(base + [round(m - np.median(o), 2), round(max(1.48 * np.median(abs(np.array(o) - np.median(o))), .05), 2), '', round(m, 2), len(o)])
    elif not m and 1916 <= year(t) < 1923 and lim > 11.4: rows.append(base + ['', '', round(lim, 2), '', ''])
for s, d, k in zip(C, D, med):
    a, b = ([v[1] for v in d.values() if v[1] and x <= year(v[0]) < y] for x, y in ((1910, 1918.9), (1919, 1919.5)))
    if len(a) > 4 and len(b) > 4: comp.append([round(float(r(s))), s['stdmag'], round(float(k), 2), len(a), f'{np.median(a):.2f}', len(b), f'{np.median(b):.2f}'])
w = csv.writer(open('plates.csv', 'w', newline='')); w.writerow(['plate', 'date', 'year', 'g', 'error', 'limit', 'g_uncorrected', 'comparison_stars']); w.writerows(rows)
w = csv.writer(open('comparison_stars.csv', 'w', newline='')); w.writerow(['distance_arcsec', 'catalogue_g', 'median_all', 'plates_1910_1918', 'median_1910_1918', 'plates_1919', 'median_1919']); w.writerows(comp)
print(sum(1 for x in rows if x[3] != ''), 'plates show it,', sum(1 for x in rows if x[3] == ''), 'limits,', len(comp), 'comparison stars')
