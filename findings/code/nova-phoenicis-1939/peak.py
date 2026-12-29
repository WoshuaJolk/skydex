#!/usr/bin/env python3
"""Brightness of the nova near its peak, from the DASCH DR7 light curves of the nova and of about 45 brighter stars.

    python3 peak.py       needs numpy and requests; writes peak_comparison_stars.csv and peak.csv

The small cutouts used by measure.py hold no stars as bright as the nova was in 1939. Here the pipeline magnitude
of the nova on each plate is corrected by the median error (pipeline minus Gaia B) of the 8 comparison stars
nearest to it in pipeline magnitude on the same plate. B = Gaia BP + 0.3 (BP-RP), as in measure.py.
For these plates use peak.csv: any magnitude in plates.csv is too faint, because the image is saturated.
"""
import csv, io, math, os
from concurrent.futures import ThreadPoolExecutor
import numpy as np, requests
API = 'https://api.starglass.cfa.harvard.edu/public/dasch/dr7/'
GAIA = ('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=I/355/gaiadr3&-c=15.79621-56.53678&-c.rm=80&-out.max=300'
        '&-out=RA_ICRS,DE_ICRS,BPmag,BP-RP,Source&BPmag=7.5..13')
RA, DEC, FIRST, LAST = 15.79621, -56.53678, '1939-11', '1940-02'
here = os.path.dirname(os.path.abspath(__file__))


def call(end, **body):
    for t in range(4):
        r = requests.post(API + end, json=body, timeout=90)
        if r.ok: return list(csv.DictReader(io.StringIO('\n'.join(r.json()))))
    r.raise_for_status()


def curve(ra, dec):
    s = min(call('querycat', refcat='atlas', ra_deg=ra, dec_deg=dec, radius_arcsec=8), key=lambda s: math.hypot(float(s['dra_asec']), float(s['ddec_asec'])))
    out = {}
    for l in call('lightcurve', refcat='atlas', gsc_bin_index=int(s['gsc_bin_index']), ref_number=int(s['ref_number'])):
        day = np.datetime64('1858-11-17') + np.timedelta64(int((float(l['date_jd'] or 0) - 2400000.5) * 1440), 'm')
        if l['magcal_magdep'] and float(l['magcal_magdep']) < 90 and FIRST <= str(day)[:7] < LAST and float(l['reject_flag'] or 0) < 1:
            off = math.hypot((float(l['ra_deg']) - ra) * math.cos(math.radians(dec)), float(l['dec_deg']) - dec) * 3600
            out[l['series'] + l['plate_number'].zfill(5)] = (str(day)[:16], float(l['magcal_magdep']), off)
    return out


if __name__ == '__main__':
    G = []
    for line in requests.get(GAIA, timeout=90).text.splitlines():
        v = line.split('\t')
        try: G.append((v[4].strip(), float(v[0]), float(v[1]), float(v[2]) + .3 * float(v[3]), float(v[3])))
        except (ValueError, IndexError): pass
    G = sorted((g for g in G if g[4] < 1.3), key=lambda g: g[3]); G = G[:20] + G[20::max(1, (len(G) - 20) // 25)]
    nova, rows = curve(RA, DEC), []
    def one(g):
        try: return g, curve(g[1], g[2])
        except (ValueError, requests.RequestException): return g, {}
    with ThreadPoolExecutor(8) as t:
        for g, c in t.map(one, G): rows += [(p, g[0], round(g[3], 2), round(c[p][1], 2)) for p in nova if p in c]
    with open(os.path.join(here, 'peak_comparison_stars.csv'), 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['plate', 'gaia_dr3', 'gaia_B', 'pipeline_mag']); w.writerows(sorted(rows))
    with open(os.path.join(here, 'peak.csv'), 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['plate', 'date', 'pipeline_mag', 'offset_arcsec', 'comparison_stars', 'correction', 'B', 'error'])
        for p, (day, m, off) in sorted(nova.items(), key=lambda x: x[1][0]):
            z = sorted((abs(r[3] - m), r[3] - r[2]) for r in rows if r[0] == p and abs(r[3] - m) < 1.2)[:8]
            if len(z) < 4: continue
            e = np.array([a[1] for a in z]); c = np.median(e); s = max(1.48 * np.median(abs(e - c)), .1)
            w.writerow([p, day, round(m, 2), round(off, 1), len(z), round(c, 2), round(m - c, 2), round(s, 2)])
