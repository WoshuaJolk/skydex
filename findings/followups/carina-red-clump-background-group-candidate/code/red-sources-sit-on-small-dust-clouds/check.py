"""Prints the numbers of the page from the tables and maps in this folder (about one minute).   uv run --with numpy,pandas,scipy python check.py"""
import os, warnings
import numpy as np, pandas as pd
from scipy.ndimage import map_coordinates, convolve, median_filter, gaussian_filter
from scipy.spatial import cKDTree
warnings.filterwarnings('ignore'); os.chdir(os.path.dirname(os.path.abspath(__file__))); rng = np.random.default_rng(20261228)
C0 = (159.214, -59.129)                                                                  # centre of the entry's sky cell 158m61x38y74 (file header)
def xy(ra, de, c=C0): return np.c_[(np.asarray(ra) - c[0]) * np.cos(np.radians(np.asarray(de))) * 3600, (np.asarray(de) - c[1]) * 3600]
rd = pd.read_csv; near = rd('stars_rebuilt_circle_and_knot.csv'); red = rd('red_stars_8arcmin.csv'); mem = rd('members_27.csv'); prt = rd('stars_printed_place.csv'); ref = rd('red_stars_thick_clouds.csv'); K = rd('knots.csv')

print('1. PLACE'); hi = (159.2025, -59.19806)                                              # HIZOA J1036-59, 10 36 48.6 -59 11 53 (Staveley-Smith et al. 2016)
print('  printed place to HIZOA J1036-59: %.1f arcmin (the entry says 3.8)' % (np.hypot(*xy(159.29, -58.68, hi)[0]) / 60))
dy = np.sqrt(3.8 ** 2 - (xy(159.29, -59.15, hi)[0][0] / 60) ** 2) / 60; print('  printed RA and 3.8 arcmin give Dec %.3f or %.3f; the sky cell spans Dec -59.168 to -59.090' % (hi[1] + dy, hi[1] - dy))
c = (159.29, -59.153); s = np.hypot(*xy(near.ra, near.dec, c).T) < 90; circ = near[s]
for cut in (.5, .55, .6): f = lambda t: ((t.x146 > cut) & (t.ext146 != 1)).sum(); print(f'  F146-F213 excess over {cut}, point-like in both: printed place {f(prt)} of {len(prt)}, near Dec -59.153 {f(circ)} of {len(circ)}')

h = np.arange(-840, 841, 6.); GX, GY = np.meshgrid(h, h); q = np.arange(-14, 15) * 6.; r = np.hypot(*np.meshgrid(q, q)); I = (r < 18) * 1.; ring = (r >= 45) & (r < 80); M = {}; T = {}
for b in ('500_a', '500_b', '250_a', '250_b', '70_a'):                                      # contrast = mean brightness inside 18" minus median of the ring 45 to 80"
    A = rd(f'herschel_{b}.csv', index_col=0); e = A.index.values.astype(float); y, x = (GY - e[0]) / (e[1] - e[0]), (GX - e[0]) / (e[1] - e[0])
    m = map_coordinates(A.values, [y, x], order=1, mode='nearest'); M[b] = m; T[b] = convolve(m, I / I.sum(), mode='nearest') - median_filter(m, footprint=ring, mode='nearest')
def con(b, P): j = np.clip(np.round((P + 840) / 6).astype(int), 0, len(h) - 1); return T[b][j[..., 1], j[..., 0]]
def moved(P, n):                                                                          # the same pattern turned, mirrored and shifted by up to 4 arcmin
    a = rng.uniform(0, 2 * np.pi, n); f = rng.choice([-1, 1], n); d = rng.uniform(0, 2 * np.pi, n); s = rng.uniform(0, 240, n); c = P.mean(0); u = (P - c)[None] * np.stack([f, np.ones(n)], 1)[:, None]
    return np.stack([u[..., 0] * np.cos(a)[:, None] - u[..., 1] * np.sin(a)[:, None] + c[0] + (s * np.cos(d))[:, None], u[..., 0] * np.sin(a)[:, None] + u[..., 1] * np.cos(a)[:, None] + c[1] + (s * np.sin(d))[:, None]], -1)
def test(name, P, bands=tuple(T), n=20000):
    Q = moved(P, n)
    for b in bands: v = con(b, P).mean(); z = np.concatenate([con(b, Q[i:i + 1000]).mean(1) for i in range(0, n, 1000)]); print(f'  {name} ({len(P)}), {b[:-2]} um scan {b[-1]}: {v:.1f} MJy/sr; moved {z.mean():.1f} +- {z.std():.1f}; as high {(z >= v).mean():.5f}')
print('2. DUST UNDER THE RED SOURCES OF THE REBUILT LIST'); ordi = circ[abs(circ.x158) < .2]
print(f'  list: {len(mem)} sources, median excess {mem.x146.median():.2f} mag; redder than their neighbours in F158-F213 too: {(mem.x158 > .15).sum()} (catalogue), {(mem.x158_pixels > .15).sum()} (own pixel photometry)')
for b in ('500_a', '500_b'): print(f'  {len(ordi)} ordinary stars in the same circle, {b}: {con(b, xy(ordi.ra, ordi.dec)).mean():.1f}')
test('rebuilt list', xy(mem.ra, mem.dec), ('500_a', '500_b'))
for cut in (.5, .6, .7): z = circ[(circ.x146 > cut) & (circ.ext146 != 1)]; print(f'  cut {cut}: {len(z)} sources,', ', '.join(f'{b} {con(b, xy(z.ra, z.dec)).mean():.1f}' for b in ('500_a', '500_b')))
print('3. DUST UNDER THE KNOTS'); kx = xy(K.ra, K.dec); test('knots', kx); R = xy(red.ra, red.dec); d = cKDTree(kx).query(R)[0]
print(f'  red sources within 8 arcmin {len(R)}: within 25 arcsec of a knot {(d < 25).sum()}, beyond 40 arcsec {(d > 40).sum()}'); test('red sources beyond 40 arcsec', R[d > 40], ('500_a', '500_b'), 2000)
print('4. THE OTHER WAY ROUND: bright spots from Herschel alone, then red sources within 25 arcsec'); m = (M['250_a'] + M['250_b']) / 2; g = np.where(np.hypot(GX, GY) < 480, gaussian_filter(m, 1.5) - gaussian_filter(m, 8), -1e9); B = []; tr = cKDTree(R)
for _ in range(40): j, i = np.unravel_index(g.argmax(), g.shape); B.append((h[i], h[j])); g[np.hypot(GX - h[i], GY - h[j]) < 50] = -1e9
B = np.array(B)
for n in (12, 25, 40): v = tr.query_ball_point(B[:n], 25, return_length=True).sum(); z = tr.query_ball_point(moved(B[:n], 10000), 25, return_length=True).sum(1); print(f'  {n} brightest spots at 250 um: {v} red sources; moved {z.mean():.0f} +- {z.std():.0f}; as high {(z >= v).mean():.4f}')
print('5. SHIFTS IN THE KNOT OF J103706.5-590743'); k0 = K.iloc[(K.ra - 159.2745).abs().argmin()]; s = np.hypot(*xy(near.ra, near.dec, (k0.ra, k0.dec)).T); v = near.x158[s < 18].dropna(); w = near.x158[(s > 60) & (s < 120)].dropna()
print(f'  within 18 arcsec: {len(v)} sources measured;', '; '.join(f'over {t} mag {(v > t).sum()} (field {(w > t).mean() * len(v):.1f})' for t in (.2, .5)), '; per 0.1 mag from 0:', np.histogram(v, np.arange(0, 1.01, .1))[0], '; beyond 1:', v[v > 1].round(2).tolist())
x = near.iloc[np.hypot(*xy(near.ra, near.dec, (159.27708, -59.12861)).T).argmin()]; n9 = near[(np.hypot(*xy(near.ra, near.dec, (x.ra, x.dec)).T) < 9)].x146.dropna().sort_values(); print(f'  J103706.5-590743: F213 {x.f213:.2f}, F146-F213 excess {x.x146:.2f}, F158-F213 excess {x.x158:.2f}; largest among its neighbours within 9 arcsec {n9.iloc[-2]:.2f}; {np.hypot(*xy(x.ra, x.dec, (k0.ra, k0.dec))[0]):.0f} arcsec from the knot centre')
print('6. COLOURS: shift in each filter divided by the F158 shift (red sources with an F158-F213 excess of 0.5 to 1.2)'); u = red[(d < 25) & (red.x158 < 1.2)]; ref = ref[ref.x158 < 1.2]
for b in ('x184', 'x146', 'x129', 'x106'): f = lambda t: (t[b] / t.x158).median(); print(f'  F{b[1:]}: knots {f(u):.2f} (n {len(u)}), stars behind the thick clouds near the printed place {f(ref):.2f} (n {len(ref)})')
print('7. TEMPERATURE AND AMOUNT (all maps at 36 arcsec; dust opacity 0.1 cm2 per gram of gas at 1 THz, rising as frequency squared)'); L = np.array([160, 250, 350, 500.]); nu = 2.99792e14 / L
def model(t): return .1 * (nu / 1e12) ** 2 * 2.8 * 1.6735e-24 * 1e21 * 2 * 6.62607e-27 * nu ** 3 / 2.99792e10 ** 2 / (np.exp(6.62607e-27 * nu / 1.380649e-16 / t) - 1) / 1e-17   # MJy/sr for 1e21 H2 per cm2
def fit(y): e = .15 * y; o = [(((y - (n := (model(t) * y / e ** 2).sum() / (model(t) ** 2 / e ** 2).sum()) * model(t)) ** 2 / e ** 2).sum(), t, n) for t in np.arange(8, 40, .1)]; return min(o)
y = K[['c160', 'c250', 'c350', 'c500']].mean().values; x2, t, n = fit(y); print('  mean extra brightness at the knots, 160 250 350 500 um:', y.round(1), f'-> {t:.1f} K, {n:.2f}e21 H2 per cm2'); bs = [fit(K[['c160', 'c250', 'c350', 'c500']].values[rng.integers(0, len(K), len(K))].mean(0))[1] for _ in range(300)]; print('  temperature, middle 68 percent of resampled knot lists:', np.percentile(bs, [16, 84]).round(1), 'K')
x2, t0, n0 = fit(k0[['c160', 'c250', 'c350', 'c500']].values.astype(float)); e = v[(v > .2) & (v < 1.5)].mean(); av = e / .069; print(f'  knot of J103706.5-590743: {t0:.1f} K, {n0:.2f}e21; its shifted stars (over 0.2 mag) average {e:.2f} mag in F158-F213, about {av:.1f} mag in visible light or {av * .94:.1f}e21: {av * .94 / n0:.1f} times more')
f5 = K.c500 * np.pi * 18 ** 2 * 2.3504e-11 * 1e6; area = np.pi * (8 / 60) ** 2; print(f'8. GLOWING GALAXIES? knots with over 0.1 Jy at 500 um inside 18 arcsec: {(f5 > .1).sum()} of {len(K)} in {area:.3f} square degrees; Wardlow et al. 2013 found 0.14 per square degree, so {area * .14:.3f} expected')
print('9. HOW MUCH DUST IS MISSING, AND THE F146 COLOURS OF THE 27')
a = v.clip(upper=1).mean() - w.clip(upper=1).mean(); g = mem.x158[mem.x158 > .15].median(); s5 = np.mean([con(b, xy(mem.ra, mem.dec)).mean() for b in ('500_a', '500_b')]) / model(t)[3]
print(f'  knot of J103706.5-590743, shift averaged over all its stars: {a:.2f} mag, {a / .069 * .94 / n0:.1f} times more than Herschel sees; the 27 sources: {g:.2f} mag, needs {g / .069 * .94:.1f}e21, Herschel {s5:.2f}e21 at {t:.1f} K, {g / .069 * .94 / s5:.0f} times more')
p = mem[mem.x158 > .5]; q = ref[(ref.x146 > .55) & (ref.x146 < 1.05)]; print(f'  F146 shift divided by F158 shift, both lists cut at 0.55 and 0.5 mag: {(p.x146 / p.x158).median():.2f} (n {len(p)}), stars behind thick clouds {(q.x146 / q.x158).median():.2f} (n {len(q)})')
