#!/usr/bin/env python3
"""Light curve of Swift J0623.9-0939 on Harvard plates (DASCH DR7), corrected plate by plate with nearby stars.

    python3 measure.py      needs numpy, astropy, requests; writes plates.csv and comparison_stars.csv

Magnitudes are on the g scale of ATLAS-REFCAT2. The DASCH magnitude of the star on each plate is corrected by the median offset of nearby stars (g 11.6 to 14.9, within 15 arcmin)
from their own long-term medians on the same plate. Plates with fewer than 5 such stars are left out.
"""
import csv, io, re, time, numpy as np, requests
from astropy.time import Time
API = 'https://api.starglass.cfa.harvard.edu/public/dasch/dr7/'; RA, DEC = 96.02579, -9.64781

def call(ep, **kw):
    for k in range(6):
        r = requests.post(API + ep, json=kw, timeout=120)
        if r.ok: return list(csv.DictReader(io.StringIO('\n'.join(r.json()))))
        time.sleep(2 ** k)
    r.raise_for_status()

def curve(s):
    out = {}
    for l in call('lightcurve', refcat='atlas', gsc_bin_index=int(s['gsc_bin_index']), ref_number=int(s['ref_number'])):
        try: t, m, lim = float(l['date_jd']), float(l['magcal_magdep']), float(l['limiting_mag_local'])
        except ValueError: continue
        if m < 90 and lim - m > .3: out[l['series'] + l['plate_number'].zfill(5)] = (t, m)
    return out

S = [s for s in call('querycat', refcat='atlas', ra_deg=RA, dec_deg=DEC, radius_arcsec=900)
     if s['stdmag'] and 11.6 < float(s['stdmag']) < 14.9 and int(s['num_matches'] or 0) > 150]
S.sort(key=lambda s: float(s['dra_asec']) ** 2 + float(s['ddec_asec']) ** 2)
star = curve(S[0]); C = [(s, c) for s in S[1:24] if len(c := curve(s)) > 200]
med = [np.median([v[1] for v in c.values()]) for _, c in C]; rows = []; comp = []
for p, (t, m) in sorted(star.items(), key=lambda x: x[1]):
    o = np.array([c[p][1] - k for (_, c), k in zip(C, med) if p in c and abs(c[p][1] - k) < 1])
    if len(o) < 5: continue
    sc = 1.48 * np.median(abs(o - np.median(o)))
    rows.append([p, Time(t, format='jd').iso[:10], round(1900 + (t - 2415020.5) / 365.25, 3), round(m - np.median(o), 2), round(max(sc, .05), 2), round(m, 2), len(o)])
for j, (s, c) in enumerate(C):
    y = {p: 1900 + (v[0] - 2415020.5) / 365.25 for p, v in c.items()}
    q = [np.median(z) if (z := [c[p][1] for p in c if a < y[p] < b]) else np.nan for a, b in ((1910, 1939.5), (1939.6, 1940.3), (1940.6, 1941.4), (1942, 1955))]
    comp.append([round(float(np.hypot(float(s['dra_asec']), float(s['ddec_asec'])))), s['stdmag'], len(c), *[f'{x:.2f}' for x in q]])
w = csv.writer(open('plates.csv', 'w', newline='')); w.writerow(['plate', 'date', 'year', 'g', 'error', 'g_uncorrected', 'comparison_stars']); w.writerows(rows)
w = csv.writer(open('comparison_stars.csv', 'w', newline='')); w.writerow(['distance_arcsec', 'catalogue_mag', 'plates', 'median_1910_1939', 'median_1939_1940', 'median_1940_1941', 'median_1942_1954']); w.writerows(comp)
print(len(rows), 'plates,', len(comp), 'comparison stars')
