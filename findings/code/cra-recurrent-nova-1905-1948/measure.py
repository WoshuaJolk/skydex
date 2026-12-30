#!/usr/bin/env python3
"""Eruptions of 1905 and 1948 of Gaia DR4 4035419673531494272 (Corona Australis) on Harvard plates (DASCH DR7).

    python3 measure.py      needs numpy, astropy, requests; writes plates.csv and comparison_stars.csv (keeps answers in ./cache)

Three brightest plates: the size of the image is compared with the images of about 50 Tycho-2 stars around it on the same plate. A parabola
of Tycho B against log image flux gives B and its scatter. Other plates: DASCH magnitudes on the APASS B scale, taken from every catalogue
entry within 30 arcsec whose image lies within 7 arcsec of the star (14 arcsec on the small-scale am plates), April 1905 and February 1948 to 1949.
tycho.csv: id, ra_mdeg, de_mdeg, bt_mag, vt_mag of Tycho-2 stars around the place (Gaia archive, public.tycho2).
"""
import csv, io, json, math, os, random, time, numpy as np, requests
from concurrent.futures import ThreadPoolExecutor
from astropy.time import Time
API = 'https://api.starglass.cfa.harvard.edu/public/dasch/dr7/'; RA, DEC = 270.886085, -40.324252
BRIGHT = 'am03434 am03436 bi04084'.split()
LOOKED = 'am03405 b35685 am03496 am03537 mf36775 bi04131'.split()   # images inspected by eye: no clear star at the place
WHEN = ((2416938, 2416950), (2432589, 2433200))
os.makedirs('cache', exist_ok=True); num = lambda x: float(x) if x not in ('', None) else math.nan

def call(ep, key, **kw):
    f = f'cache/{key}.json'
    if os.path.exists(f): return json.load(open(f))
    for k in range(60):
        try:
            r = requests.post(API + ep, json=kw, timeout=120)
            if r.ok: d = list(csv.DictReader(io.StringIO('\n'.join(r.json())))); json.dump(d, open(f, 'w')); return d
        except requests.RequestException: pass
        time.sleep(random.uniform(1, 4))
    raise SystemExit('no answer: ' + key)

def biggest(plate, ra, dec):
    """brightest image within 60 arcsec (small-scale plates are up to 50 arcsec off)"""
    d = call('platephot', f'{plate}_{ra:.4f}_{dec:.4f}', plate_id=plate, solution_number=0, refcat='apass', center_ra_deg=ra, center_dec_deg=dec)
    d = [x for x in d if math.hypot((num(x['ra_deg']) - ra) * math.cos(math.radians(dec)), num(x['dec_deg']) - dec) * 3600 < 60]
    return max(d, key=lambda x: num(x['flux_iso'])) if d else None

T = []
for t in csv.DictReader(open('tycho.csv')):
    a, d, b, v = (float(t[k]) for k in ('ra_mdeg', 'de_mdeg', 'bt_mag', 'vt_mag')); r = math.hypot((a - RA) * math.cos(math.radians(DEC)), d - DEC)
    if r < 2.6: T.append((b - .24 * (b - v), r, a, d, t['id']))
S = [t for lo in np.arange(6, 10.8, .5) for t in sorted((t for t in T if lo <= t[0] < lo + .5), key=lambda t: t[1])[:6]]
rows, comp = [], []
with ThreadPoolExecutor(8) as E: list(E.map(lambda a: biggest(*a), [(p, a, d) for p in BRIGHT for *_, a, d in [(0, RA, DEC)] + [(s[2], s[3]) for s in S]]))
for p in BRIGHT:
    q = [(s, biggest(p, s[2], s[3])) for s in S]; q = [(s, -2.5 * math.log10(num(x['flux_iso']))) for s, x in q if x]
    n = biggest(p, RA, DEC); x = -2.5 * math.log10(num(n['flux_iso'])); B = np.array([s[0] for s, _ in q]); m = np.array([i for _, i in q]); k = np.ones(len(B), bool)
    for _ in range(4): c = np.polyfit(m[k], B[k], 2); r = B - np.polyval(c, m); k = np.abs(r) < 2.5 * max(.15, 1.48 * np.median(np.abs(r[k])))
    rows.append([p, num(n['date_jd']), round(float(np.polyval(c, x)), 2), round(max(float(r[k].std()), .1), 2), '', 'image size against %d Tycho stars' % k.sum() + (', beyond the brightest' if x < m[k].min() else '')])
    comp += [[p, s[4], round(s[0], 2), round(i, 2), int(u)] for (s, i), u in zip(q, k)] + [[p, 'nova', '', round(x, 2), '']]
seen = {r[0] for r in rows}; lim = {}
for s in call('querycat', 'cat', refcat='apass', ra_deg=RA, dec_deg=DEC, radius_arcsec=30):
    if int(s['num_matches'] or 0) < 1: continue
    for l in call('lightcurve', 'lc_' + s['ref_number'], refcat='apass', gsc_bin_index=int(s['gsc_bin_index']), ref_number=int(s['ref_number'])):
        p = l['series'] + l['plate_number'].zfill(5); t, L, m = num(l['date_jd']), num(l['limiting_mag_local']), num(l['magcal_magdep']); lim[p] = (t, L)
        if p in seen or not m < 90 or not L - m > .3 or False: continue
        if math.hypot((num(l['ra_deg']) - RA) * math.cos(math.radians(DEC)), num(l['dec_deg']) - DEC) * 3600 < (14 if p[:2] == 'am' else 7) and any(a < t < b for a, b in WHEN) and p not in LOOKED: seen.add(p); rows.append([p, t, round(m, 2), round(max(num(l['magcal_local_rms']), .1), 2), '', 'DASCH, APASS B'])
for p in LOOKED: rows.append([p, lim[p][0], '', '', round(lim[p][1], 1), 'not seen, image inspected'])
rows.sort(key=lambda r: r[1]); w = csv.writer(open('plates.csv', 'w', newline='')); w.writerow(['plate', 'utc', 'year', 'B', 'error', 'limit', 'how'])
w.writerows([p, Time(t, format='jd').iso[:16], round(1900 + (t - 2415020.5) / 365.25, 3), b, e, L, h] for p, t, b, e, L, h in rows)
w = csv.writer(open('comparison_stars.csv', 'w', newline='')); w.writerow(['plate', 'star', 'tycho_B', 'image_mag', 'used']); w.writerows(comp); print(len(rows), 'plates')
