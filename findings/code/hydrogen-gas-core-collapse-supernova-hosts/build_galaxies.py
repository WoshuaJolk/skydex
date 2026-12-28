"""Builds galaxies.csv (22,420 galaxies) from the public ALFALFA-SDSS tables J/AJ/160/271 on a VizieR mirror.
Usage: python build_galaxies.py [fashi_dr2.csv]   The optional file (https://zcp521.github.io/fashi) adds gas masses from FAST."""
import csv, hashlib, math, os, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
D = os.path.dirname(os.path.abspath(__file__)); SHA = 'cb35a80daf768081d8bee989766ecc1222d5b7502ba9924d0fa850be2ef7d1aa'      # of the file without the FAST column
URL = 'https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/AJ/160/271/{}&-out.max=unlimited&-out.all'
def table(name):
    t = urllib.request.urlopen(URL.format(name), timeout=300).read().decode('utf-8'); L = [z.split('\t') for z in t.split('\n') if z.strip() and z[0] != '#']
    return {r[L[0].index('AGC')].strip(): dict(zip(L[0], (q.strip() for q in r))) for r in L[3:] if len(r) == len(L[0])}
def num(s):
    try: return float(s)
    except ValueError: return math.nan
def text(x): return '' if math.isnan(x) else f'{x:.2f}'.rstrip('0').rstrip('.')
def write(rows):
    b = ('agc,dist,ba,logmstar,logsfr_ir,logsfr_uv,gi,logmhi,logmhi_fast\n'+''.join(','.join(r)+'\n' for r in rows)).encode(); open(os.path.join(D, 'galaxies.csv'), 'wb').write(b); return hashlib.sha256(b).hexdigest()
with ThreadPoolExecutor(2) as ex: A, B = ex.map(table, ('table1', 'table2'))
if 'logMHI' in next(iter(A.values())): A, B = B, A
rows, pos = [], []
for k, a in A.items():
    b = B.get(k)
    if not b: continue
    v, dist, ba = (num(a[c]) for c in ('RVel', 'Dist', 'b/a')); ms, ir, uv, gi, hi = (num(b[c]) for c in ('logMsT', 'logSFR22', 'logSFRN', 'g-i', 'logMHI'))
    if 1000 < v < 17000 and 7 < ms < 11.7 and abs(gi) < 2 and -3 < ir < 1.8 and not math.isnan(ba+hi):
        rows.append([str(int(k)), *map(text, (dist, ba, ms, ir, uv if -3 < uv < 1.8 else math.nan, gi, hi)), '']); pos.append((num(a['RAJ2000']), num(a['DEJ2000']), v, dist))
h = write(rows); print(len(rows), 'galaxies; checksum', 'agrees' if h == SHA else 'differs: '+h)
if len(sys.argv) > 1:                       # unique FASHI source within 2 arcmin and 150 km/s
    cell = {}
    for r in csv.DictReader(open(sys.argv[1], encoding='utf-8')):
        if num(r['ra']) == num(r['ra']): cell.setdefault((int(float(r['ra'])*4), int(float(r['dec'])*4//1)), []).append(tuple(float(r[c]) for c in ('ra', 'dec', 'v_opt', 'S_bf')))
    for r, (ra, de, v, dist) in zip(rows, pos):
        i, j = int(ra*4), int(de*4//1); c = math.cos(math.radians(de))
        L = [s for p in (-1, 0, 1) for q in (-1, 0, 1) for s in cell.get(((i+p) % 1440, j+q), ()) if math.hypot(((s[0]-ra+180) % 360-180)*c, s[1]-de) < 2/60 and abs(s[2]-v) < 150]
        if len(L) == 1 and L[0][3] > 0: r[-1] = text(math.log10(2.356e5*dist**2*L[0][3]/1000))
    write(rows); print(sum(bool(r[-1]) for r in rows), 'with gas mass from FAST')
