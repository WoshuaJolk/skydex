"""TIC 219605936: temperature of the white dwarf from the Gaia DR3 mean low-resolution spectrum = hydrogen white dwarf model + scaled spectrum of a real nearby M dwarf, at the Gaia distance.
Usage: fit_spectrum.py <folder>             the fit of the star and of single white dwarfs of known temperature
       fit_spectrum.py <folder> mixtures    known white dwarfs with the light of a real red dwarf added; the star with the temperature held at fixed values
It needs raw data that are not in this package:
  target.csv, wdcontrols/*.csv, mdwarfs/*.csv   Gaia DR3 sampled mean spectra (VizieR I/355/xpsample): wavelength nm, flux, error; each folder with a list.csv (name, source_id, parallax, ...)
  koester/daTTTTT_G.GG.npy                      hydrogen white dwarf models of Koester (2010), SVO theory server: wavelength in Angstrom, flux
Controls: single white dwarfs of known temperature go through the same fit. Two approximations: the resolution of the spectra is taken as a Gaussian (see fwhm), and the
mass-radius relation is a rounded table (see radius). It writes spectrum.csv, the curves drawn in the figure."""
import csv, glob, os, sys, numpy as np
R = sys.argv[1] + '/'; H = os.path.dirname(os.path.abspath(__file__)); K = R + 'koester/'; LAM = np.arange(336, 1021, 2.0); PC = 3.0857e18; RS = 6.957e10; G0 = 6.674e-8; MS = 1.989e33
def fwhm(l): return np.where(l < 645, np.interp(l, [330, 400, 500, 640], [8, 11, 18, 28]), np.interp(l, [640, 800, 1000], [8, 12, 18]))
S = fwhm(LAM) / 2.355
def smooth(w, f):
    g = np.arange(320, 1048, 0.5); fi = np.interp(g, w, f); k = np.exp(-0.5 * ((LAM[:, None] - g) / S[:, None]) ** 2); return k @ fi / k.sum(1)
TT = [9000, 9500, 10000, 10500, 11000, 11500, 12000, 12500, 13000, 13500, 14000, 15000, 16000, 17000, 18000, 19000, 20000, 22000, 24000]; GG = [7.0, 7.5, 8.0, 8.5, 9.0]
def grid():
    c = R + 'koester_xp.npz'
    if os.path.exists(c): z = np.load(c); return z['T'], z['M']
    T = [t for t in TT if all(os.path.exists(f'{K}da{t:05d}_{g:.2f}.npy') for g in GG)]; M = np.array([[smooth(*(lambda a: (a[:, 0] / 10 * 1.00028, a[:, 1]))(np.load(f'{K}da{t:05d}_{g:.2f}.npy'))) for g in GG] for t in T]); np.savez(c, T=T, M=M); return np.array(T), M
T, M = grid(); LM = np.log(M); TF = np.arange(T[0], T[-1] + 1, 100.); GF = np.arange(7, 9.01, 0.05)
def model(t, g):
    i = min(np.searchsorted(T, t, 'right') - 1, len(T) - 2); j = min(int((g - 7) / 0.5), 3); a = (t - T[i]) / (T[i + 1] - T[i]); b = (g - GG[j]) / 0.5; return np.exp((1 - a) * (1 - b) * LM[i, j] + a * (1 - b) * LM[i + 1, j] + (1 - a) * b * LM[i, j + 1] + a * b * LM[i + 1, j + 1])
def radius(g): m = np.interp(g, [7.0, 7.5, 8.0, 8.5, 9.0], [0.22, 0.36, 0.60, 0.92, 1.20]); return np.sqrt(G0 * m * MS / 10 ** g) / RS, m   # mass-radius: carbon-oxygen, thick hydrogen, about 12,000 K (rounded)
def read(f): a = np.genfromtxt(f, delimiter=',', skip_header=1); assert np.allclose(a[:, 0], LAM); return a[:, 1] * 100, a[:, 2] * 100
FR = (LAM >= 380) & (LAM <= 1000); SYS = 0.03
GRID = [(t, g, model(t, g)) for t in TF for g in GF]
LG = np.array([g[2] for g in GRID]); WR = np.array([radius(g[1])[0] for g in GRID])
def fit(f, e, d, mds, free_r):
    """best chi2 over T, log g and M dwarf template; free_r: white dwarf radius free (only the shape is used), else tied to log g and the distance"""
    s = np.sqrt(e ** 2 + (SYS * f) ** 2)[FR]; y = f[FR] / s; out = []; W = LG[:, FR] * ((WR * RS / (d * PC)) ** 2)[:, None] / s; ww = (W * W).sum(1); wy = W @ y; yy = y @ y
    for name, md in mds:
        if md is None: c = np.column_stack([wy / ww]) if free_r else np.zeros((len(W), 0)); c2 = yy - wy ** 2 / ww if free_r else yy - 2 * wy + ww
        else:
            m = md[FR] / s; mm = m @ m; my = m @ y; wm = W @ m
            if free_r: D = ww * mm - wm ** 2; c = np.column_stack([(wy * mm - my * wm) / D, (my * ww - wy * wm) / D]); c2 = yy - c[:, 0] * wy - c[:, 1] * my
            else: c = ((my - wm) / mm)[:, None]; c2 = yy - 2 * wy + ww - c[:, 0] ** 2 * mm
        out += [(c2[i], GRID[i][0], GRID[i][1], name, c[i]) for i in range(len(W)) if not (c.shape[1] and c[i].min() < 0)]
    out.sort(key=lambda x: x[0]); return out
def show(tag, o, free_r):
    c0 = o[0]; n = FR.sum(); red = c0[0] / n; near = [x for x in o if x[0] < c0[0] * (1 + 9 / 40)]   # about 40 independent points in a BP/RP spectrum
    print(f"{tag} [{'radius free' if free_r else 'radius from log g'}]: Teff {c0[1]:.0f} K, log g {c0[2]:.2f}, template {c0[3]}, scales {np.round(c0[4], 3)}, chi2/n {red:.2f}; within the 3-sigma-like range Teff {min(x[1] for x in near):.0f}-{max(x[1] for x in near):.0f}, log g {min(x[2] for x in near):.2f}-{max(x[2] for x in near):.2f}", flush=True)
if __name__ == '__main__' and sys.argv[2:3] != ['mixtures']:
    print('check of model units: integral of a 12,000 K model 330-1050 nm / sigma T^4 =', (np.load(K + 'da12000_8.00.npy')[:, 1] * np.gradient(np.load(K + 'da12000_8.00.npy')[:, 0])).sum() / (5.67e-5 * 12000 ** 4))
    for r in csv.DictReader(open(R + 'wdcontrols/list.csv')):
        p = f"{R}wdcontrols/{r['source_id']}.csv"
        if sum(1 for _ in open(p)) < 340: continue
        f, e = read(p); d = 1000 / float(r['plx'])
        for fr in (True, False): show(f"CONTROL {r['name']} (literature {r['Teff_lit']} K)", fit(f, e, d, [('none', None)], fr), fr)
    d = 1000 / 14.2847; f, e = read(R + 'target.csv')
    mds = []
    for r in csv.DictReader(open(R + 'mdwarfs/list.csv')): mf, me = read(f"{R}mdwarfs/{r['source_id']}.csv"); mds.append((f"{r['name']} M={r['M']} {r['SpT']}", mf * (1000 / float(r['plx']) / d) ** 2))
    print(len(mds), 'templates')
    for fr in (True, False):
        o = fit(f, e, d, mds, fr); show('TARGET', o, fr); seen = set()
        for x in o:
            if x[3] in seen: continue
            seen.add(x[3]); print(f'     {x[3]}: chi2/n {x[0]/FR.sum():.2f} Teff {x[1]:.0f} log g {x[2]:.2f} scales {np.round(x[4],3)}')
            if len(seen) == 6: break
    b = o[0]; wd = model(b[1], b[2]) * (radius(b[2])[0] * RS / (d * PC)) ** 2; md = dict(mds)[b[3]] * b[4][0]   # last fit: radius from log g
    open(H + '/spectrum.csv', 'w').write(f'# white dwarf model {b[1]:.0f} K, log g {b[2]:.2f}; red dwarf {b[3]} times {b[4][0]:.3f}; flux in 1e-15 erg/s/cm2/Angstrom\nwavelength_nm,flux,error,white_dwarf,red_dwarf\n' + ''.join(f'{l:.0f},{1e15*p:.3f},{1e15*q:.3f},{1e15*r:.3f},{1e15*u:.3f}\n' for l, p, q, r, u in zip(LAM, f, e, wd, md)))
elif __name__ == '__main__':
    d = 1000 / 14.2847; f, e = read(R + 'target.csv'); mds = [(r['name'] or r['source_id'], read(f"{R}mdwarfs/{r['source_id']}.csv")[0] * (1000 / float(r['plx']) / d) ** 2) for r in csv.DictReader(open(R + 'mdwarfs/list.csv'))]; n = FR.sum()
    for t in (9250, 10000, 11000, 12000, 13000, 14000, 15000, 16000):   # the star with one temperature
        GRID[:] = [(t, g, model(t, g)) for g in ([7.09] if t == 9250 else GF)]; LG = np.array([g[2] for g in GRID]); WR = np.array([radius(g[1])[0] for g in GRID]); o = [fit(f, e, d, mds, fr)[0] for fr in (True, False)]
        print(f'STAR held at {t} K: chi2/n {o[0][0]/n:.2f} (radius free, log g {o[0][2]:.2f}), {o[1][0]/n:.2f} (radius from log g, {o[1][2]:.2f})', flush=True)
    GRID[:] = [(t, g, model(t, g)) for t in TF for g in GF]; LG = np.array([g[2] for g in GRID]); WR = np.array([radius(g[1])[0] for g in GRID])
    b = fit(f, e, d, mds, False)[0]; B = (LAM > 440) & (LAM < 520); ratio = (dict(mds)[b[3]][B].sum() * b[4][0]) / (model(b[1], b[2])[B].sum() * (radius(b[2])[0] * RS / (d * PC)) ** 2); rng = np.random.default_rng(8); print(f'red dwarf / white dwarf at 440 to 520 nm in the star: {ratio:.3f}')
    for r in sorted(csv.DictReader(open(R + 'wdcontrols/list.csv')), key=lambda r: float(r['Teff_lit'])):
        p = f"{R}wdcontrols/{r['source_id']}.csv"
        if sum(1 for _ in open(p)) < 340: continue
        cf, ce = read(p); cf = cf * (1000 / float(r['plx']) / d) ** 2; ce = ce * (1000 / float(r['plx']) / d) ** 2; out = []
        for k in (None, 3, 12):   # alone, with PM I23431+3632, with PM I08526+2818; the red dwarf that was added is not offered to the fit
            if k is None: q, qe, use = cf, ce, [('none', None)]
            else: m = mds[k][1]; q = cf + m * ratio * cf[B].sum() / m[B].sum(); qe = q * e / f; q = q + rng.normal(size=len(q)) * qe; use = [x for i, x in enumerate(mds) if i != k]
            for fr in (True, False): o = fit(q, qe, d, use, fr); near = [x[1] for x in o if x[0] < o[0][0] * (1 + 9 / 40)]; out.append(f'{o[0][1]:.0f} ({min(near):.0f}-{max(near):.0f}; {o[0][0]/n:.2f})')
        print(f"{r['name']:9s} known {float(r['Teff_lit']):.0f} K | alone {out[0]}, {out[1]} | + red dwarf 1 {out[2]}, {out[3]} | + red dwarf 2 {out[4]}, {out[5]}", flush=True)
