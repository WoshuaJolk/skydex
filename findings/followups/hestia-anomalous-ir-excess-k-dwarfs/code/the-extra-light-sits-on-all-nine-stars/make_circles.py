"""make_circles.py [N] : counts infrared sources and stars in circles of 1 degree and writes circles.csv (to stop after the first N circles, give N; then it only prints).

40 circles by lot, farther than 21 degrees from the Milky Way's plane, and the nine circles around the stars as a check.
infrared_sources: all AllWISE sources down to magnitude 9.6 at 12 micrometers. red: W1-W3 above 1.5, redder than any plain star.
hot_group, cool_group: red ones at least as bright at 12 micrometers as the faintest extra light of the group and with its color (W3-W4 of the extra light, widened by 0.3). Whatever they are, they count.
stars: main-sequence stars at 100 to 300 parsecs down to G = 15.5 in Gaia's third release, whether WISE saw them or not, because a bright galaxy lifts any star into such a list.
Sources: AllWISE at VizieR (mirror at Harvard), Gaia's third release at MAST, at least 3 seconds apart; stops if a server refuses. Needs numpy and astropy."""
import csv, os, sys, time, urllib.parse, urllib.request
import numpy as np
from astropy.coordinates import SkyCoord
HERE = os.path.dirname(os.path.abspath(__file__))
def ask(url): time.sleep(3); return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'catalog-check/1.0'}), timeout=100).read().decode()     # an error (403, 429) ends the program
def without_star(w1, w): return -2.5 * np.log10(10 ** (-.4 * w) - 10 ** (-.4 * (w1 - .05)))      # magnitude of the extra light; plain stars are 0.05 brighter there than at 3.4 micrometers
def sources(ra, dec):
    t = ask('https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?' + urllib.parse.urlencode({'-source': 'II/328/allwise', '-c': f'{ra:.6f} {dec:+.6f}', '-c.rd': '1.0', 'W3mag': '<9.6', '-out': 'AllWISE,RAJ2000,DEJ2000,W1mag,W3mag,W4mag', '-out.max': '20000'}))
    L = [l.split('\t') for l in t.split('\n') if l and l[0] != '#']; h = [i for i, l in enumerate(L) if l[0].strip() == 'AllWISE']
    if not h: sys.exit('VizieR gave no table (its database may be down); try again later')
    return [[float(v) if v.strip() else None for v in l[1:]] for l in L[h[0] + 3:] if len(l) == len(L[h[0]])]
def stars(ra, dec):
    t = ask('https://mast.stsci.edu/vo-tap/api/v0.1/gaiadr3/sync?' + urllib.parse.urlencode(dict(REQUEST='doQuery', LANG='ADQL', RESPONSEFORMAT='csv', QUERY=
        f"SELECT phot_g_mean_mag,bp_rp,parallax FROM dbo.gaia_source WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra:.6f},{dec:.6f},1.0))=1 AND parallax BETWEEN 3.33333 AND 10 AND phot_g_mean_mag<15.5")))
    return sum(float(r['phot_g_mean_mag']) + 5 * np.log10(float(r['parallax'])) - 10 > 3.5 or float(r['bp_rp']) < .9 for r in csv.DictReader(t.split('\n')) if r['bp_rp'])       # giants out

N = []
for r in csv.DictReader(open(os.path.join(HERE, 'stars-list.csv'))): w1, w3, w4 = (float(r[k]) for k in ('w1', 'w3', 'w4')); e = without_star(w1, w3); N.append((float(r['ra']), float(r['dec']), e, e - without_star(w1, w4)))
G = {k: (max(n[2] for n in Q), min(n[3] for n in Q) - .3, max(n[3] for n in Q) + .3) for k, Q in (('hot', [n for n in N if n[3] < 1.8]), ('cool', [n for n in N if n[3] >= 1.8]))}
lot, circles = np.random.default_rng(29122026), []
while len(circles) < 40:
    ra, dec = lot.uniform(0, 360), np.degrees(np.arcsin(lot.uniform(-1, 1)))
    if abs(SkyCoord(ra, dec, unit='deg').galactic.b.deg) > 21: circles.append(('lot%02d' % len(circles), ra, dec))
circles += [('nine%d' % i, n[0], n[1]) for i, n in enumerate(N)]; out = []
for name, ra, dec in circles[:int(sys.argv[1]) if len(sys.argv) > 1 else None]:
    L = sources(ra, dec); itself = lambda s: name.startswith('nine') and np.hypot((s[0] - ra) * np.cos(np.radians(dec)), s[1] - dec) * 3600 < 6
    red = [s for s in L if s[2] is not None and s[2] - s[3] > 1.5 and not itself(s)]                   # the star itself doesn't count in its own circle
    out.append([name, round(ra, 4), round(dec, 4), stars(ra, dec), len(L), len(red)] + [sum(s[4] is not None and s[3] <= m and a <= s[3] - s[4] <= b for s in red) for m, a, b in G.values()]); print(*out[-1], flush=True)
if len(sys.argv) == 1: w = csv.writer(open(os.path.join(HERE, 'circles.csv'), 'w', newline=''), lineterminator='\n'); w.writerow('circle,ra,dec,stars,infrared_sources,red,hot_group,cool_group'.split(',')); w.writerows(out)
