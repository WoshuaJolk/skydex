#!/usr/bin/env python3
"""Brightness of the nova on each Harvard plate (DASCH DR7). Reads plates_used.csv, writes plates.csv.

    python3 measure.py      needs requests; keeps answers in ./cache

g is the DASCH magnitude (ATLAS g scale) of the image within the matching radius of the nova, plus the median error of up to
nine catalogue stars of like brightness on the same plate (how = neighbours). Where fewer than five such stars exist, or they
disagree by more than 0.6 mag, the DASCH value is kept as it is (how = archive, error set to 0.5). Where the DASCH list has no
usable entry although the nova is plain on the plate, plates_used.csv gives a value read from the low-resolution scan or from the
nearest list entry (how = scan, error set to 0.5).
"""
import csv, io, json, math, os, random, statistics as st, time, requests
from concurrent.futures import ThreadPoolExecutor
API = 'https://api.starglass.cfa.harvard.edu/public/dasch/dr7/'
num = lambda x: float(x) if x not in ('', None) else math.nan
os.makedirs('cache', exist_ok=True)

def call(ep, key, **kw):
    f = f'cache/{key}.json'
    if os.path.exists(f): return json.load(open(f))
    for _ in range(30):
        try:
            r = requests.post(API + ep, json=kw, timeout=60)
            if r.ok: d = list(csv.DictReader(io.StringIO('\n'.join(r.json())))); json.dump(d, open(f, 'w')); return d
        except requests.RequestException: pass
        time.sleep(random.uniform(.5, 3))
    raise SystemExit('no answer ' + key)

def utc(jd):
    z = int(jd + .5); f = jd + .5 - z; a = int((z - 1867216.25) / 36524.25); a = z + 1 + a - a // 4; b = a + 1524; c = int((b - 122.1) / 365.25)
    d = int(365.25 * c); e = int((b - d) / 30.6001); mo = e - 1 if e < 14 else e - 13
    return f'{c - 4716 if mo > 2 else c - 4715}-{mo:02d}-{b - d - int(30.6001 * e):02d}'

def one(u, s, C):
    ra, de = float(s['ra_deg']), float(s['dec_deg']); c = math.cos(math.radians(de)); R = float(u['radius_arcsec'])
    if u['scan_g']: return float(u['scan_g']), .5, 'scan'
    if u['state'] != 'seen': return None
    P = []
    for l in call('platephot', u['plate'] + '_' + s['nova'], plate_id=u['plate'], solution_number=0, refcat='atlas', center_ra_deg=ra, center_dec_deg=de):
        m = num(l['magcal_magdep'])
        if l['ra_deg'] and m < 40: P.append(((num(l['ra_deg']) - ra) * c * 3600, (num(l['dec_deg']) - de) * 3600, m))
    me = [p[2] for p in P if math.hypot(p[0], p[1]) < R]
    if not me: raise SystemExit('nothing at the place on ' + u['plate'])
    m = min(me); D = []
    for p in P:
        if math.hypot(p[0], p[1]) < R + 15: continue
        n = [q[2] for q in C if math.hypot(q[0] - p[0], q[1] - p[1]) < R]
        if n and abs(p[2] - m) < 1.2: D.append((abs(p[2] - m), -2.5 * math.log10(sum(10 ** (-.4 * x) for x in n)) - p[2]))
    D = [d for _, d in sorted(D)[:9]]
    if len(D) >= 5:
        o = st.median(D); sd = 1.48 * st.median(abs(d - o) for d in D)
        if sd <= .6: return m + o, max(.1, sd), 'neighbours'
    return m, .5, 'archive'

if __name__ == '__main__':
    S = {s['nova']: s for s in csv.DictReader(open('stars.csv'))}; U = list(csv.DictReader(open('plates_used.csv'))); C = {}
    for n, s in S.items():
        ra, de = float(s['ra_deg']), float(s['dec_deg'])
        C[n] = [((num(q['ra_deg']) - ra) * math.cos(math.radians(de)) * 3600, (num(q['dec_deg']) - de) * 3600, num(q['stdmag'])) for q in call('querycat', 'cat_' + n, refcat='atlas', ra_deg=ra, dec_deg=de, radius_arcsec=600) if num(q['stdmag']) < 16.5]
    with ThreadPoolExecutor(8) as E: V = list(E.map(lambda u: one(u, S[u['nova']], C[u['nova']]), U))
    t0 = {}
    for u in U:
        if u['state'] == 'seen': t0[u['nova']] = min(t0.get(u['nova'], 1e9), float(u['jd_mid']))
    with open('plates.csv', 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow('nova plate date days g error how limit state'.split())
        for u, v in sorted(zip(U, V), key=lambda a: (a[0]['nova'], float(a[0]['jd_mid']))):
            w.writerow([u['nova'], u['plate'], utc(float(u['jd_mid'])), round(float(u['jd_mid']) - t0[u['nova']], 2)] + ([round(v[0], 2), round(v[1], 2), v[2]] if v else ['', '', '']) + [u['limit'], u['state']])
