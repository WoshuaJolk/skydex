"""ATLAS, 2022 to 2026: is there a second rise like that of 2019 in Gaia DR4 5279415444251353344?
Usage: uv run --with numpy,pandas python check_atlas.py                 (seconds; reads atlas_nightly.csv)
       uv run --with numpy,pandas python check_atlas.py FILE            (first makes atlas_nightly.csv from the ATLAS server's difference-image table)"""
import os, sys, numpy as np, pandas as pd
D = os.path.dirname(os.path.abspath(__file__)) + '/'
if len(sys.argv) > 1:
    r = pd.read_csv(sys.argv[1], sep=r'\s+'); r.columns = [c.strip('#') for c in r.columns]; n0 = len(r)
    r = r[(r['err'] == 0) & (r.duJy < 60) & (r['chi/N'] < 3)]                                 # flagged, very noisy or badly fitted exposures
    r['telescope'] = r.Obs.str[:2].map({'03': 'South Africa', '04': 'Chile'}); r['night'] = np.floor(r.MJD - .5); rows = []      # noon UT to noon UT
    for (tel, band, night), k in r.groupby(['telescope', 'F', 'night']):
        k = k[(k.uJy - k.uJy.median()).abs() < 4*k.duJy]                                       # single wild exposures (trails, cosmic rays)
        if len(k): w = 1/k.duJy**2; rows.append((band, tel, (w*k.MJD).sum()/w.sum(), (w*k.uJy).sum()/w.sum(), w.sum()**-.5, len(k)))
    a = pd.DataFrame(rows, columns=['band', 'telescope', 'mjd', 'flux_uJy', 'err_uJy', 'exposures']).sort_values('mjd')
    a.round({'mjd': 4, 'flux_uJy': 1, 'err_uJy': 1}).to_csv(D + 'atlas_nightly.csv', index=False); print(f'{n0} exposures, {a.exposures.sum()} used, {len(a)} rows written')
a = pd.read_csv(D + 'atlas_nightly.csv'); year = lambda m: 2010 + (np.asarray(m) - 55197)/365.25; day = lambda m: (pd.Timestamp('1858-11-17') + pd.Timedelta(days=float(m))).strftime('%Y-%m-%d')

g, r, i = 19.31, 18.70, 18.38                                                                 # DECam magnitudes of the star (decam_stars.csv); ATLAS c is about g + r, o about r + i
usual = {b: 3631e6*10**(-.4*m) for b, m in (('c', (g + r)/2), ('o', (r + i)/2))}               # usual light of the star in ATLAS's two bands, microjansky
HEIGHT = 10**(.4*.171) - 1                                                                    # rise of 2019 as a share of the usual light (check_star.py: 0.171 mag)
magnify = lambda u: (u*u + 2)/(u*np.sqrt(u*u + 4))
SHAPES = {'simplest lens (71 days)': lambda t: (magnify(np.hypot(1.36, t/71)) - 1)/(magnify(1.36) - 1),       # both fitted to Gaia and DECam in check_star.py
          'pointed bump (94 days up, 99 down)': lambda t: np.exp(-np.abs(t)/np.where(t < 0, 94, 99))}
t, f, e = a.mjd.values, a.flux_uJy.values, a.err_uJy.values; size = a.band.map(usual).values*HEIGHT
groups = [((a.band == b) & (a.telescope == s)).values for b in 'co' for s in ('South Africa', 'Chile')]; BASE = np.array(groups, float).T     # one free zero level per band and telescope
def solve(A):
    W = 1/e**2; V = np.linalg.inv((A*W[:, None]).T @ A); c = V @ (A*W[:, None]).T @ f; return c, V, (((f - A @ c)/e)**2).sum()
_, _, chi = solve(BASE); scale = max(1, (chi/(len(f) - 4))**.5)
print(f'{len(np.unique(np.floor(t - .5)))} nights, {day(t.min())} to {day(t.max())}, {a.exposures.sum()} exposures; usual light c {usual["c"]:.0f}, o {usual["o"]:.0f} microjansky; the rise of 2019 would add {usual["c"]*HEIGHT:.0f} and {usual["o"]*HEIGHT:.0f}')
print(f'steady star: chi-square {chi:.0f} for {len(f)} rows and 4 zero levels; all errors are multiplied by {scale:.2f}')
b = np.floor((t - t.min())/60); R = f - BASE @ solve(BASE)[0]
for band in 'co':
    k = [((R[m]/e[m]**2).sum()/(1/e[m]**2).sum(), (1/e[m]**2).sum()**-.5*scale) for m in ((b == x) & (a.band == band).values for x in np.unique(b)) if m.sum() >= 6]
    v = np.array(k); print(f'  {band}: {len(v)} averages over 60 days, scatter {v[:, 0].std():.1f}, usual error {np.median(v[:, 1]):.1f}, highest {v[:, 0].max():+.1f}, lowest {v[:, 0].min():+.1f} microjansky')
for name, shape in SHAPES.items():
    out = []
    for t0 in np.arange(np.ceil(t.min()), t.max(), 10):                                      # peak date tried every 10 days where 6 or more nights lie within 60 days, as for EROS-2
        if len(np.unique(np.floor(t[np.abs(t - t0) < 60]))) < 6: continue
        c, V, _ = solve(np.c_[BASE, size*shape(t - t0)]); out.append((t0, c[4], V[4, 4]**.5*scale))
    out = np.array(out); T, A, E = out.T; j = np.argmax(A); q = np.argmax(A + 3*E); z = (1 - A)/E
    print(f'{name}: {len(T)} peak dates, {day(T[0])} to {day(T[-1])}, longest step {np.diff(T).max():.0f} days; height 1 = the rise of 2019 ({HEIGHT:.3f} of the light)')
    print(f'  best height between {A.min():+.2f} and {A.max():+.2f} (scatter {A.std():.2f}, usual error {np.median(E):.2f}); most positive {A[j]:+.2f} +- {E[j]:.2f} on {day(T[j])}')
    print(f'  a rise as high as in 2019 is excluded at 5 sigma on {(z > 5).sum()} of {len(T)} dates; weakest {z.min():.1f} sigma on {day(T[z.argmin()])}, usual {np.median(z):.0f}')
    print(f'  highest rise allowed at 3 sigma: {2.5*np.log10(1 + (A + 3*E)[q]*HEIGHT):.3f} mag on the worst date ({day(T[q])}), usually {2.5*np.log10(1 + np.median(A + 3*E)*HEIGHT):.3f}')
    for lo in (60, 90): m = (T > t.min() + lo) & (T < t.max() - lo); print(f'  the same, peaks at least {lo} days inside the data: weakest {z[m].min():.1f} sigma, worst limit {2.5*np.log10(1 + (A + 3*E)[m].max()*HEIGHT):.3f} mag')
