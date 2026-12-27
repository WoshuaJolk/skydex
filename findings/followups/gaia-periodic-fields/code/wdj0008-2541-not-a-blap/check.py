"""Recomputes every number on the page from brightness.csv and colours.csv. numpy only; about five minutes on one processor.
Writes numbers.json next to itself. Star: Gaia DR4 2335510753509244032 = WDJ000844.56-254142.62."""
import csv, json, os, numpy as np
H = os.path.dirname(os.path.abspath(__file__)) + '/'; OUT = {}; rng = np.random.default_rng(20261227); T0 = 2458000.5
def say(key, value, text): OUT[key] = value; print(text, flush=True)

# ---------------------------------------------------------------- 1. brightness
R = list(csv.DictReader(open(H + 'brightness.csv'))); D = {}
for s in sorted({(r['survey'], r['band']) for r in R}):
    a = np.array([[float(r[k]) for k in ('bjd_tdb', 'mag', 'err')] for r in R if (r['survey'], r['band']) == s]); D[s] = [a[:, 0] - T0, a[:, 1], a[:, 2]]
def group(*surveys): return [k for k in D if k[0] in surveys]
def pack(keys): return [np.concatenate([D[k][j] for k in keys]) for j in range(3)] + [np.concatenate([np.full(len(D[k][0]), i) for i, k in enumerate(keys)])]
def center(a, w, b):                                          # takes out one free level per survey and filter
    for i in range(b.max() + 1): j = b == i; a[..., j] -= ((a[..., j] @ w[j]) / w[j].sum())[..., None]
    return a
def wave(keys, f, phase=None):
    """one cosine of frequency f (cycles a day), one size for all filters. phase None: free. Returns gain in chi2, half-size (mag), its error, phase of maximum light, its error"""
    t, m, e, b = pack(keys); w = 1 / e**2; x = 2 * np.pi * ((np.atleast_1d(f)[:, None] * t) % 1); m = center(m.copy(), w, b)
    if phase is not None:
        u = center(-np.cos(x - 2 * np.pi * np.atleast_1d(phase)[:, None]), w, b); q = (u * u) @ w; n = u @ (w * m); return n * n / q * np.sign(n), n / q, q**-.5
    c, s = center(np.cos(x), w, b), center(np.sin(x), w, b); cc, ss, cs, cm, sm = (c * c) @ w, (s * s) @ w, (c * s) @ w, c @ (w * m), s @ (w * m); d = cc * ss - cs**2
    p, q = (ss * cm - cs * sm) / d, (cc * sm - cs * cm) / d; A = np.hypot(p, q); e_ = np.sqrt((cc + ss) / d / 2); return p * cm + q * sm, A, e_, (np.arctan2(-q, -p) / 2 / np.pi) % 1, e_ / A / 2 / np.pi
def search(keys, lo, hi, n=2000):
    t = pack(keys)[0]; F = np.arange(lo, hi, 1 / (t.max() - t.min()) / 7); G = np.concatenate([wave(keys, F[i:i + n])[0] for i in range(0, len(F), n)]); return F, G
f0 = 39.49628; RAW = {k: v[2] for k, v in D.items()}         # RAW: the errors as published
for k, (t, m, e) in D.items():                                # extra scatter so that each filter with 7 or more points fits with chi2 per point of 1
    if len(t) >= 7:
        for s in np.arange(0, .12, .001):
            D[k][2] = np.hypot(e, s); w = 1 / D[k][2]**2
            if ((m - np.average(m, weights=w))**2 * w).sum() - wave([k], f0)[0][0] <= len(t) - 3: break
print('points:', {f'{a} {b}': len(v[0]) for (a, b), v in D.items()}, 'total', len(R))
GA, ZT, PS, SM, DE = [group(x) for x in ('gaia', 'ztf', 'ps1', 'skymapper', 'decam')]; GROUND = ZT + PS + SM + DE
F, G = search(GA, 2, 400); i = G.argmax(); other = G[abs(F - F[i]) > .01].max()
say('gaia_search', [F[i], G[i], other], f'\n1. Gaia alone, 2 to 400 cycles a day ({len(F):,} trials): best {F[i]:.5f} a day = {1440 / F[i]:.4f} min, gain {G[i]:.0f}; next best elsewhere {other:.0f}')
F, G = search(GROUND, 2, 200); i = G.argmax(); other = G[abs(F - F[i]) > .02]; near = abs(F - f0) < .01
say('ground_search', [F[i], G[i], other.max(), int(len(F))], f'   ground surveys together, Gaia not used, 2 to 200 a day ({len(F):,} trials): best {F[i]:.5f} a day = {1440 / F[i]:.4f} min, gain {G[i]:.1f}; best elsewhere {other.max():.1f}')
keep = {k: D[k][2] for k in GROUND}                           # once more with errors widened to the plain scatter of each filter, so that nothing from Gaia enters
for k in GROUND:
    m = D[k][1]
    for s in np.arange(0, .3, .001) if len(m) >= 7 else [.04]:
        D[k][2] = np.hypot(RAW[k], s); w = 1 / D[k][2]**2
        if ((m - np.average(m, weights=w))**2 * w).sum() <= len(m) - 1: break
F, G = search(GROUND, 2, 200); i = G.argmax(); o = G[abs(F - F[i]) > .02].max(); say('ground_search plain errors', [F[i], G[i], o], f'   the same with errors from the plain scatter: best {F[i]:.5f} a day = {1440 / F[i]:.4f} min, gain {G[i]:.1f}; best elsewhere {o:.1f}')
for k in GROUND: D[k][2] = keep[k]
F, G = search(ZT, 2, 200); g = G[abs(F - f0) < 1e-3].max(); pk = (G[1:-1] > G[:-2]) & (G[1:-1] > G[2:]) & (G[1:-1] > g); say('ztf_rank', int(pk.sum()), f'   ZTF alone: {pk.sum()} other peaks are higher than the one at the Gaia period (gain {g:.1f}, highest {G.max():.1f})')
x = np.arange(f0 - 2e-4, f0 + 2e-4, 2e-7)
for name, keys in (('Gaia', GA), ('Gaia + ZTF', GA + ZT), ('Gaia + ZTF + SkyMapper', GA + ZT + SM), ('all', GA + GROUND)):
    y = np.concatenate([wave(keys, x[i:i + 500])[0] for i in range(0, len(x), 500)]); j = y.argmax(); k = x[y > y[j] - 1]; e = (k[-1] - k[0]) / 2; r = wave(keys, x[j])
    say('period ' + name, [86400 / x[j], 86400 / x[j]**2 * e], f'2. period from {name}: {86400 / x[j]:.5f} +- {86400 / x[j]**2 * e:.5f} s = {1440 / x[j]:.6f} min; half-size {r[1][0]:.4f} +- {r[2][0]:.4f} mag; phase of maximum {r[3][0]:.3f} +- {r[4][0]:.3f}')
    if name == 'Gaia': fg, pg, sg, eg = x[j], r[3][0], e, r[4][0]
say('maximum', T0 + pg / fg, f'   maximum light at BJD(TDB) {T0 + pg / fg:.5f}')
def far(n): q = rng.uniform(5, 300, 4 * n); return q[abs(q - fg) > .05][:n]
print('3. each ground survey against the Gaia clock (chance: other random periods, and random phases, in the same survey)')
for name, keys in (('ZTF', ZT), ('Pan-STARRS', PS), ('SkyMapper', SM), ('DECam 2014', DE), ('all ground', GROUND)):
    N = 20000; gz, a, ea = [v[0] for v in wave(keys, fg, pg)]; q = far(N); null = np.concatenate([wave(keys, q[i:i + 2000], rng.uniform(size=2000))[0] for i in range(0, N, 2000)]); ch = np.mean(null >= gz)
    r = [v[0] for v in wave(keys, fg)]; free = np.concatenate([wave(keys, q[i:i + 2000])[0] for i in range(0, N, 2000)]); cf = np.mean(free >= r[0]); t, _, e, _ = pack(keys); clock = abs(np.average(t, weights=1 / e**2) - np.average(D[GA[0]][0], weights=1 / D[GA[0]][2]**2)) * sg; dp = (r[3] - pg + .5) % 1 - .5
    say('survey ' + name, [a, ea, ch, r[1], r[2], dp, float(np.hypot(r[4], clock)), cf], f'   {name:11s} n {len(t):3d}  phase from Gaia: half-size {a:.3f} +- {ea:.3f}, chance {ch:.5f} | phase free: {r[1]:.3f} +- {r[2]:.3f}, chance {cf:.5f}, arrives {dp:+.3f} +- {np.hypot(r[4], clock):.3f} cycle ({dp * 86400 / fg / 60:+.1f} min) from the Gaia clock')
full = {k: [v.copy() for v in D[k]] for k in ZT}               # the same for ZTF without the points more than 0.3 mag from the median of their filter
for k in ZT: j = abs(D[k][1] - np.median(D[k][1])) < .3; D[k] = [v[j] for v in D[k]]
N = 20000; gz, a, ea = [v[0] for v in wave(ZT, fg, pg)]; q = far(N); ch = np.mean(np.concatenate([wave(ZT, q[i:i + 2000], rng.uniform(size=2000))[0] for i in range(0, N, 2000)]) >= gz); say('ZTF clipped', [a, ea, ch], f'   ZTF without {sum(len(v[0]) for v in full.values()) - sum(len(D[k][0]) for k in ZT)} outlying points: half-size {a:.3f} +- {ea:.3f}, chance {ch:.5f}')
F, G = search(GROUND, 2, 200); i = G.argmax(); say('ground_search clipped', [F[i], G[i], G[abs(F - F[i]) > .02].max()], f'   ground surveys together without them: best {1440 / F[i]:.4f} min, gain {G[i]:.1f}, best elsewhere {G[abs(F - F[i]) > .02].max():.1f}'); D.update(full)
print('4. other waves in Gaia, fitted together with the main one')
t, m, e = D[GA[0]]
for name, h in (('twice the period', .5), ('half the period', 2.), ('2/3 of the period', 1.5)):
    X = np.column_stack([np.ones(len(t))] + [g(2 * np.pi * v * t) for v in (fg, h * fg) for g in (np.cos, np.sin)]); C = np.linalg.inv((X / e[:, None]**2).T @ X); p = C @ (X.T @ (m / e**2)); a = np.hypot(*p[3:]); s = np.sqrt((C[3, 3] + C[4, 4]) / 2)
    g = np.arange(0, .05, 1e-4); like = np.array([np.exp(-((v * np.cos(2 * np.pi * np.arange(72) / 72) - p[3])**2 / C[3, 3] + (v * np.sin(2 * np.pi * np.arange(72) / 72) - p[4])**2 / C[4, 4]) / 2).mean() for v in g]); up = g[np.searchsorted(np.cumsum(like) / like.sum(), .95)]
    say('extra ' + name, [a, s, up], f'   {name}: half-size {a:.4f} +- {s:.4f} mag, 95% upper limit {up:.4f}')

# ---------------------------------------------------------------- 2. colours and size
C = list(csv.DictReader(open(H + 'colours.csv'))); names = [k for k in C[0] if '_' in k and k not in ('wavelength_A', 'mag_ab', 'dust_per_ebv')]
obs, err, dust = [np.array([float(r[k]) for r in C]) for k in ('mag_ab', 'err', 'dust_per_ebv')]; uv = np.array(['GALEX' in r['band'] for r in C]); KPC, RS = 3.0856776e21, 6.957e10
e = np.hypot(err, np.where(uv, .07, .03))                     # GALEX is one short look at an unknown point of the cycle; the others are averages: allow for the wave and for calibration
def fit(name, ebv=.0174, use=slice(None), extra=0.):
    d = obs - ebv * dust - np.array([float(r[name]) for r in C]); w = 1 / (e**2 + extra**2); z = np.average(d[use], weights=w[use]); return (((d - z)**2 * w)[use]).sum(), 10**(-.2 * z) * KPC / RS   # chi2 (one fewer than the number of filters), radius in Suns per kpc
print('\n5. temperature from ten brightnesses, far ultraviolet to z: chi2 (9 degrees of freedom)  |  without GALEX (7)  |  radius per kpc (Suns)'); sed = {}
for fam in ('tmap6', 'tmap7', 'tmap8', 'blackbody', 'montrealDA', 'montrealDB'):
    q = sorted([n for n in names if n.startswith(fam + '_')], key=lambda n: float(n.split('_')[1])); sed[fam] = {float(n.split('_')[1]): (*fit(n), fit(n, use=~uv)[0]) for n in q}
    print(f'   {fam:11s}', '  '.join(f'{T:g}kK {v[0]:.0f}|{v[2]:.0f}|{v[1]:.4f}' for T, v in sed[fam].items() if T in (20, 25, 30, 35, 40, 50, 60, 70, 80, 100, 120, 150)))
OUT['sed'] = sed
for eb in (0., .0174):
    for x in (0., .05):
        o = []
        for fam in ('tmap7', 'blackbody', 'montrealDA', 'montrealDB'):
            q = sorted([n for n in names if n.startswith(fam + '_')], key=lambda n: float(n.split('_')[1])); T = np.array([float(n.split('_')[1]) for n in q]); c = np.array([fit(n, eb, extra=x)[0] for n in q]); g = np.arange(T[0], T[-1], .5); c = np.interp(g, T, c); o.append((fam, g[c.argmin()], g[c < c.min() + 9].min()))
        say(f'temperature E(B-V) {eb} extra {x}', o, f'   dust E(B-V) {eb}, {x} mag more error in every filter: ' + '; '.join(f'{a} best {b:.0f} kK, 3 sigma above {c:.0f} kK' for a, b, c in o))
F_, r_ = 0, 7; dr = lambda n: float(C[F_][n]) - float(C[r_][n]); o = obs - .0174 * dust
say('fuv_minus_r', [o[F_] - o[r_], dr('tmap7_35'), dr('tmap7_80'), dr('tmap7_150')], f'   far ultraviolet minus red: star {o[F_] - o[r_]:.2f}, 35,000 K {dr("tmap7_35"):.2f}, 80,000 K {dr("tmap7_80"):.2f}, 150,000 K {dr("tmap7_150"):.2f} mag')

# ---------------------------------------------------------------- 3. distance and speed (Gaia DR4 proper motion)
ra, de = np.radians([2.185664, -25.695222]); pmra, pmde = -.5116, -10.4657; k = 4.740470
Q = np.array([[-.0548755604, -.8734370902, -.4838350155], [.4941094279, -.4448296300, .7469822445], [-.8676661490, -.1980763734, .4559837762]])   # equatorial to Galactic
los, E, N = Q @ [np.cos(de) * np.cos(ra), np.cos(de) * np.sin(ra), np.sin(de)], Q @ [-np.sin(ra), np.cos(ra), 0], Q @ [-np.sin(de) * np.cos(ra), -np.sin(de) * np.sin(ra), np.cos(de)]
def speed(d, pm=1.): v = k * d * pm * (pmra * E + pmde * N) + [11.1, 245.3, 7.3]; return np.linalg.norm(v - (v @ los) * los)      # km/s in the Galaxy's frame, least value for any speed along the line of sight
def escape(d, M200, c=10.):                                   # bulge 1e10, disc 6e10, NFW halo of M200 (Suns); to three virial radii
    x = np.array([-8.2, 0, .02]) + d * los; R, z = np.hypot(x[0], x[1]), x[2]; r = np.hypot(R, z); g = 4.30091e-6; r200 = 235 * (M200 / 1.3e12)**(1 / 3); a = r200 / c; h = lambda s: g * M200 / (np.log(1 + c) - c / (1 + c)) * np.log(1 + s / a) / s
    return np.sqrt(2 * (g * 1e10 / (r + .6) + g * 6e10 / np.hypot(R, 3 + np.hypot(z, .28)) + h(r) - h(3 * r200) ))
G_ = np.arange(.5, 80, .05); print('\n6. farthest place where the star is still bound to the Galaxy (any line-of-sight speed)'); lim = []
for M in (8e11, 1.04e12, 1.3e12, 1.95e12):
    d = [max(x for x in G_ if speed(x, p) < escape(x, M)) for p in (1., 1 - 2 * .107 / 10.47)]; lim.append(d); say(f'bound {M:.2g}', d, f'   halo {M:.2g} Suns (escape speed here {escape(.001, M):.0f} km/s): {d[0]:.1f} kpc, {d[1]:.1f} with the proper motion 2 sigma smaller')
dmax = np.max(lim); T7 = sed['tmap7']
say('radius limits', {T: [T7[T][1] * np.min(lim), T7[T][1] * dmax] for T in (60, 80, 100, 150)}, '   so its radius is below: ' + ', '.join(f'{T7[T][1] * np.min(lim):.3f} to {T7[T][1] * dmax:.3f} Suns at {T},000 K' for T in (60, 80, 100, 150)))
print('7. a radial pulsator of this period (period x square root of mean density = 0.033 to 0.045 days), at the smallest distance any of the model families allows'); P = 1 / fg; o = []
for M in (.25, .35, .5, 1.):
    for K in (.033, .045):
        r = (M * (P / K)**2)**(1 / 3); row = [M, K, r]
        for T in (20, 30, 35, 80): d = r / max(v[T][1] for v in sed.values() if T in v); row += [T, d, speed(d), escape(d, 1.95e12)]
        o.append(row); print(f'   {M} Suns, {K}: radius {r:.2f}; ' + '; '.join(f'{row[i]},000 K: {row[i + 1]:.0f} kpc, {row[i + 2]:.0f} km/s or more (escape at most {row[i + 3]:.0f})' for i in (3, 7, 11, 15)))
say('radial', o, f'   smallest radius {min(x[2] for x in o):.2f} Suns; a star of 0.25 Suns and radius {T7[60][1] * dmax:.2f} would pulse radially in {.045 * np.sqrt((T7[60][1] * dmax)**3 / .25) * 1440:.1f} min or less')
print('8. a star pulled out of shape by a companion (orbit of two periods, 72.92 min): half-size of the wave is at most 1.05 (4 pi^2 R^3 / G M orbit^2), whatever the companion')
o = {T: 1.05 * 4 * np.pi**2 * (T7[T][1] * dmax * RS)**3 / (1.32712e26 * (2 * 86400 * P)**2 * (.0582 / 1.0857)) for T in (60, 80, 100)}; say('tidal greatest mass', o, '   so the star would have to be lighter than ' + ', '.join(f'{v:.2f} Suns at {k_},000 K' for k_, v in o.items()))
json.dump(OUT, open(H + 'numbers.json', 'w'), indent=1, default=float)
