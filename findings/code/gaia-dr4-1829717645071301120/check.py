"""Recomputes every number of the entry from the tables in this folder and writes numbers.json.
Run in this folder: uv run --with numpy,scipy,pandas python check.py   (about two minutes)"""
import json
import numpy as np, pandas as pd
from scipy.optimize import least_squares
from scipy.interpolate import RegularGridInterpolator
out = {}
def note(key, value, text):
    out[key] = value; print(text)

# ---------------------------------------------------------------- 1. Gaia: does the position follow the brightness?
V = pd.read_csv('gaia_visits.csv'); star = V[V.source == 'star'].sort_values('mjd').reset_index(drop=True)
FLOOR = 20.24                                                    # Gaia level taken as pure floor light
def basis(v):
    s, c = np.sin(np.radians(v.scan_deg.values)), np.cos(np.radians(v.scan_deg.values)); t = v['year_minus_2017.5'].values
    return np.c_[s, c, v.parallax_factor.values, s * t, c * t], s, c
def linear(A, y, e, clip=5):
    """weighted straight fit; an extra scatter j is added so that chi2 per degree of freedom is 1; points beyond 5 sigma are left out"""
    use = np.ones(len(y), bool)
    for _ in range(20):
        lo, hi = 0., 60.
        for _ in range(45):
            j = (lo + hi) / 2; w = 1 / np.hypot(e, j); p = np.linalg.lstsq(A[use] * w[use, None], y[use] * w[use], rcond=None)[0]
            r = (y - A @ p) * w; lo, hi = (j, hi) if (r[use]**2).sum() / (use.sum() - A.shape[1]) > 1 else (lo, j)
        new = abs(r) < clip
        if (new == use).all(): break
        use = new
    return p, np.sqrt(np.diag(np.linalg.inv((A[use] * w[use, None]).T @ (A[use] * w[use, None])))), j
rng = np.random.default_rng(7)
for name in ('star', 'n36', 'n41'):
    v = V[V.source == name].sort_values('mjd').reset_index(drop=True)
    if name == 'star': g = v.G.values
    else:                                                        # neighbours: same visits, brightness of the star
        i = np.array([(star.mjd - m).abs().idxmin() for m in v.mjd]); near = abs(star.mjd.values[i] - v.mjd.values) < .02
        v = v[near].reset_index(drop=True); g = star.G.values[i][near]
    A, s, c = basis(v); y, e = v.al_mas.values, v.err_mas.values; x = np.clip(10**(-.4 * (FLOOR - g)), 0, 1)
    X = np.c_[A, s * x, c * x]; p, se, j = linear(X, y, e); sig = np.hypot(p[5] / se[5], p[6] / se[6]); p1, se1, j1 = linear(A, y, e)
    note(f'shift_{name}', dict(sigma=round(sig, 1), scatter_one=round(j1, 2), scatter_shift=round(j, 2), visits=len(y)), f'{name}: {len(y)} visits, position against brightness {sig:.1f} sigma; leftover scatter {j1:.2f} mas without the shift, {j:.2f} with it')
    if name == 'star':
        sh = []
        for _ in range(300):
            q = rng.permutation(x); a, b, _j = linear(np.c_[A, s * q, c * q], y, e); sh.append(np.hypot(a[5] / b[5], a[6] / b[6]))
        note('shift_shuffled_max', round(max(sh), 1), f'   brightness order shuffled 300 times: at most {max(sh):.1f} sigma')
        edge = [17, 18.3, 19.0, 19.4, 19.8, 20.1, 20.4]; M = [(g >= a) & (g < b) for a, b in zip(edge, edge[1:])]
        p, se, j = linear(np.hstack([A] + [np.c_[s * m, c * m] for m in M[1:]]), y, e); L = [(edge[0], edge[1], int(M[0].sum()), float(np.median(g[M[0]])), 0, 0, 0, 0)]
        for k, m in enumerate(M[1:]): L.append((edge[k + 1], edge[k + 2], int(m.sum()), float(np.median(g[m])), *(round(float(z), 1) for z in (p[5 + 2 * k], se[5 + 2 * k], p[6 + 2 * k], se[6 + 2 * k]))))
        T = pd.DataFrame(L, columns='G_from G_to visits G_median east_mas east_err north_mas north_err'.split()); T['size_mas'] = np.hypot(T.east_mas, T.north_mas).round(1); T['direction_deg'] = (np.degrees(np.arctan2(T.east_mas, T.north_mas)) % 360).round(0)
        T.to_csv('shift_by_brightness.csv', index=False); print(T.to_string(index=False)); out['shift_at_floor'] = T.iloc[-1].to_dict()
        k = g > 20.1; note('floor_visits', dict(n=int(k.sum()), first=round(2000 + (star.mjd[k].min() - 51544.5) / 365.25, 2), last=round(2000 + (star.mjd[k].max() - 51544.5) / 365.25, 2), scan_angles=sorted(np.round(star.scan_deg[k] % 180).astype(int).tolist())), f'   visits fainter than G 20.1: {k.sum()}, scan directions (mod 180) {sorted(np.round(star.scan_deg[k] % 180).astype(int).tolist())}')
note('gaia_range', [float(star.G.min()), float(star.G.max())], f'Gaia G from {star.G.min():.2f} to {star.G.max():.2f}')

# ---------------------------------------------------------------- 2. two sources, with a simulated Gaia response
A, s, c = basis(star); y, e, g = star.al_mas.values, star.err_mas.values, star.G.values; pf = star.parallax_factor.values; t = star['year_minus_2017.5'].values
PIX = 58.94; ax = np.arange(-1200, 1201.)
def profile(lo, hi, blur):
    """along-scan image: 1.45 m aperture, wavelengths lo-hi nm, one pixel wide, Gaussian blur in mas"""
    P = sum(np.sinc(1.45 * (ax / 206264806.) / (l * 1e-9))**2 for l in np.linspace(lo, hi, 7)); P = np.convolve(P, np.ones(59) / 59, 'same'); q = np.exp(-.5 * (np.arange(-200, 201) / blur)**2)
    P = np.convolve(P, q / q.sum(), 'same'); return P / P.sum() * PIX
U, F = np.arange(0, 221, 10.), np.linspace(0, 1, 21)
def response(blur, G=19.):
    """shift and brightness that a one-star fit returns for a red source plus a share f of blue light at distance u"""
    R, B = profile(600, 900, blur), profile(430, 680, blur); bg = 30 / (10**(-.4 * (G - 25.69)) * 4.42); D = np.arange(-40, 261, 2.); Z = np.zeros((len(U), len(F))); Q = Z.copy(); ph = (-1/3, 0, 1/3)
    pix = [(np.arange(12) - 5.5 + a) * PIX for a in ph]; M = [np.array([np.interp(q - d, ax, R) for d in D]) for q in pix]
    for i, u in enumerate(U):
        for j, f in enumerate(F):
            for q, m in zip(pix, M):
                E = (1 - f) * np.interp(q, ax, R) + f * np.interp(q - u, ax, B); w = 1 / (E + bg); a = (m * E * w).sum(1) / (m * m * w).sum(1); chi = ((E - a[:, None] * m)**2 * w).sum(1); k = min(max(np.argmin(chi), 1), len(D) - 2)
                Z[i, j] += (D[k] + (chi[k - 1] - chi[k + 1]) / (chi[k - 1] - 2 * chi[k] + chi[k + 1])) / 3; Q[i, j] += a[k] / 3
    Z -= Z[:, :1]; Q /= Q[:, :1].mean(); return RegularGridInterpolator((U, F), Z), RegularGridInterpolator((U, F), Q)
def model(p, T, fixed, loss):
    drift = p[2] * pf + (p[3] * s + p[4] * c) * t; u = p[5] * s + p[6] * c - (drift if fixed else 0); a = np.minimum(abs(u), 219); F0 = 10**(-.4 * (g - 20)); Fb = 10**(-.4 * (p[7] - 20)); Ft = np.maximum(F0, Fb)
    for _ in range(20 if loss else 0): Ft = np.maximum(.5 * Ft + .5 * F0 / T[1](np.c_[a, np.clip(Fb / Ft, 0, 1)]), Fb)
    return p[0] * s + p[1] * c + drift + np.sign(u) * T[0](np.c_[a, np.clip(Fb / Ft, 0, 1)])
one = least_squares(lambda p: (y - A @ p) / np.hypot(e, .5), np.zeros(5), loss='soft_l1', f_scale=3); note('one_source_chi2', round(float((((y - A @ one.x) / np.hypot(e, .5))**2).sum())), f'one source: chi2 {(((y - A @ one.x) / np.hypot(e, .5))**2).sum():.0f} for {len(y)} visits (0.5 mas added to the errors)')
rows = []
for blur in (10, 20, 30, 45):
    T = response(blur)
    for fixed in (0, 1):
        for loss in (0, 1):
            best = min((least_squares(lambda p: (y - model(p, T, fixed, loss)) / np.hypot(e, .5), [14.6, 22.2, .5, -2.4, -7.4, -44 * k, -65 * k, 20.6], loss='soft_l1', f_scale=3, x_scale=[1, 1, 1, 1, 1, 10, 10, .1], diff_step=1e-4) for k in (.9, 1.5)), key=lambda o: o.cost)
            p = best.x; er = np.sqrt(np.diag(np.linalg.pinv(best.jac.T @ best.jac)))
            rows.append((blur, 'fixed on the sky' if fixed else 'moves with the red star', loss, round((best.fun**2).sum()), np.hypot(p[5], p[6]).round(1), (np.degrees(np.arctan2(p[5], p[6])) % 360).round(1), p[7].round(2), (10**(-.4 * (p[7] - FLOOR))).round(2), p[2].round(2), er[2].round(2)))
W = pd.DataFrame(rows, columns='blur_mas blue_source flux_loss chi2 separation_mas direction_deg blue_G share_of_floor red_parallax_mas error'.split()); W.to_csv('two_source_fits.csv', index=False); print(W.to_string(index=False))
note('two_source', {k: [float(W[k].min()), float(W[k].max())] for k in ('chi2', 'separation_mas', 'direction_deg', 'blue_G', 'share_of_floor', 'red_parallax_mas', 'error')}, 'ranges over the 16 fits written to numbers.json')

# ---------------------------------------------------------------- 3. ZTF: the floor and the colour
N = pd.read_csv('ztf_nights.csv'); N['season'] = np.floor((N.mjd - 58179) / 365.25).astype(int) + 2018; mag = lambda f: 23.9 - 2.5 * np.log10(f)
S = N[N.source == 'star']; J = S[S.band == 'r'].merge(S[S.band == 'g'], on=['night', 'season'], suffixes=('_r', '_g')); low = J[J.flux_uJy_r < 34]; high = J[J.flux_uJy_r > 200]
note('floor', dict(nights=len(low), r=round(mag(low.flux_uJy_r.median()), 2), g=round(mag(low.flux_uJy_g.median()), 2), g_r=round(float(np.median(mag(low.flux_uJy_g) - mag(low.flux_uJy_r))), 2)), f'ZTF: {len(J)} nights with g and r; {len(low)} nights with r below 34 microjansky: r {mag(low.flux_uJy_r.median()):.2f}, g {mag(low.flux_uJy_g.median()):.2f}, g-r {np.median(mag(low.flux_uJy_g) - mag(low.flux_uJy_r)):.2f}')
note('bright_colour', round(float(np.median(mag(high.flux_uJy_g) - mag(high.flux_uJy_r))), 2), f'   {len(high)} nights with r above 200: g-r {np.median(mag(high.flux_uJy_g) - mag(high.flux_uJy_r)):.2f}; brightest r {mag(S[S.band == "r"].flux_uJy.max()):.2f}')
fl = {}
for k, q in low.groupby('season'): w = 1 / q.err_uJy_g**2; fl[int(k)] = [len(q), round((w * q.flux_uJy_g).sum() / w.sum(), 1), round(w.sum()**-.5, 1)]
note('floor_g_by_season', fl, f'   g (microjansky) on those nights, by season [nights, mean, error]: {fl}')
nb = {f'{n}_{b}': mag(N[(N.source == n) & (N.band == b)].groupby('season').flux_uJy.median()).round(2).tolist() for n in ('n36', 'n41') for b in 'gr'}; note('neighbours', nb, f'   neighbours, season medians: {nb}')

# ---------------------------------------------------------------- 4. ZTF: the rhythm
def power(t, z, f):
    """share of the scatter explained by a sine with free offset"""
    z = z - z.mean(); P = np.empty(len(f)); n = len(t)
    for i in range(0, len(f), 2000):
        a = 2 * np.pi * np.outer(f[i:i + 2000], t); C, D = np.cos(a), np.sin(a); cz, sz, c1, s1 = C @ z, D @ z, C.sum(1), D.sum(1); cc, ss, cs = (C * C).sum(1) - c1**2 / n, (D * D).sum(1) - s1**2 / n, (C * D).sum(1) - c1 * s1 / n
        P[i:i + 2000] = (ss * cz**2 + cc * sz**2 - 2 * cs * cz * sz) / (cc * ss - cs**2)
    return P / (z**2).sum()
def flat(t, m): return m - np.array([np.median(m[abs(t - x) <= 30]) for x in t])          # takes out changes slower than about a month
slow, wide = np.arange(.01, .5, 1 / 13500), np.arange(.01, 2.2, 1 / 13500); phase = []
for b in 'gr':
    q = S[(S.band == b) & (S.flux_uJy > 33)].sort_values('mjd'); t_, m_ = q.mjd.values, -2.5 * np.log10(q.flux_uJy.values - 28); z = flat(t_, m_); P = power(t_, z, wide); i = P.argmax(); fine = np.arange(1 / 8.65, 1 / 8.4, 1e-6); per = 1 / fine[power(t_, z, fine).argmax()]
    boot = []
    for _ in range(200): k = rng.integers(0, len(t_), len(t_)); boot.append(1 / fine[::4][power(t_[k], z[k], fine[::4]).argmax()])
    al = {f'{1 / a:.2f}': round(float(P[abs(wide - a) < .003].max()), 3) for a in abs(1 / per + np.array([-2, -1, 1, 2]) * 1.0027379)}; sh = []
    for _ in range(100):
        w = m_.copy()
        for k in q.season.unique(): idx = np.where(q.season.values == k)[0]; w[idx] = w[rng.permutation(idx)]
        sh.append(power(t_, flat(t_, w), slow).max())
    a = 2 * np.pi * t_ / 8.52; X = np.c_[np.cos(a), np.sin(a), np.ones(len(a))]; amp = np.hypot(*np.linalg.lstsq(X, z, rcond=None)[0][:2]); half = [round(float(1 / slow[power(t_[k], z[k], slow).argmax()]), 2) for k in (t_ < 59600, t_ >= 59600)]
    note(f'period_{b}', dict(nights=len(t_), best=round(per, 4), error=round(1.4826 * np.median(abs(np.array(boot) - np.median(boot))), 4), power=round(float(P[i]), 3), best_anywhere=round(1 / wide[i], 3), aliases=al, shuffled_max=round(max(sh), 3), halves=half, amplitude=round(amp, 2)),
         f'{b}: {len(t_)} nights, best period from 0.45 to 100 d {1 / wide[i]:.3f} d, refined {per:.4f}, power {P[i]:.3f}; one-day aliases {al}; 100 shuffles inside seasons at most {max(sh):.3f}; halves {half}; half-amplitude {amp:.2f} mag')
    phase.append(pd.DataFrame(dict(band=b, mjd=t_, red_star_mag_minus_trend=z.round(3))))
    
pd.concat(phase).to_csv('rhythm.csv', index=False)
for n in ('n36', 'n41'):
    for b in 'gr': q = N[(N.source == n) & (N.band == b)].sort_values('mjd'); f8 = np.arange(1 / 8.56, 1 / 8.48, 1e-5); v = power(q.mjd.values, flat(q.mjd.values, -2.5 * np.log10(q.flux_uJy.values)), f8).max(); note(f'neighbour_power_{n}_{b}', round(float(v), 3), f'   {n} {b}: power at 8.52 d {v:.3f}')

# ---------------------------------------------------------------- 5. WISE: the infrared
I = pd.read_csv('wise.csv'); q = I.dropna(subset=['ztf_r']); r = np.corrcoef(q.W2, q.ztf_r)[0, 1]; sh = [np.corrcoef(np.roll(q.W2.values, k), q.ztf_r)[0, 1] for k in range(1, len(q))]; fa, br = q[q.ztf_r > 19.4], q[q.ztf_r < 18.6]
note('infrared', dict(half_years=len(q), correlation=round(r, 2), strongest_circular_shift=round(min(sh), 2), W2_faint=round(fa.W2.median(), 2), n_faint=len(fa), W2_bright=round(br.W2.median(), 2), n_bright=len(br)), f'W2 against ZTF r: {len(q)} half-years, correlation {r:.2f} (circular shifts reach {min(sh):.2f}); W2 {fa.W2.median():.2f} in the {len(fa)} half-years with r fainter than 19.4, {br.W2.median():.2f} in the {len(br)} with r brighter than 18.6')

# ---------------------------------------------------------------- 6. SDSS: is the blue light the red star's own light, scattered by dust?
D = pd.read_csv('spectra.csv'); w = D.wavelength_A.values; brk = lambda f: ((f * w**2)[(w > 4050) & (w < 4250)].mean()) / ((f * w**2)[(w > 3750) & (w < 3950)].mean())
for n in ('60551', '60557'):
    f, er = D['flux_' + n].values, D['error_' + n].values; b = [brk(f + er * rng.normal(size=len(f))) for _ in range(400)]; note('break_' + n, [round(brk(f), 2), round(np.std(b), 2)], f'SDSS night {n}: step at 4000 angstrom {brk(f):.2f} +- {np.std(b):.2f}')
note('break_scattered', [round(brk(D[k].values * (w / 5000.)**-4), 2) for k in ('model_4500K', 'model_4800K', 'model_5100K')], f'   light of a 4500, 4800, 5100 K star scattered by the smallest dust: {[round(brk(D[k].values * (w / 5000.)**-4), 2) for k in ("model_4500K", "model_4800K", "model_5100K")]}')
H = pd.read_csv('halpha.csv'); r = []
for n, q in H.groupby('night'):                                  # H-alpha absorption within 8 A of 6564.6, against the light 15 to 80 A away
    x = q.wavelength_A.values - 6564.6; m, k = abs(x) < 8, (abs(x) > 15) & (abs(x) < 80); f, er = q.flux.values, q.error.values; C = np.polyval(np.polyfit(x[k], f[k], 1, w=1 / er[k]), x); dw = np.gradient(x)
    r.append((((1 - f / C) * dw)[m].sum(), max(1, np.std(((f - C) / er)[k])) * np.sqrt(((dw * er / C)**2)[m].sum() * (1 + m.sum() / k.sum()))))
r = np.array(r); w_ = r[:, 1]**-2; ha = [round(float((w_ * r[:, 0]).sum() / w_.sum()), 2), round(float(w_.sum()**-.5), 2)]; note('halpha_absorption_A', ha, f'   H-alpha absorption, both nights: {ha[0]} +- {ha[1]} angstrom')
from scipy.optimize import brentq                              # temperature of a black body with the colour UVM2 (2246 A) minus g (4770 A), no dust in between; Swift value from the UVOT catalogue
bb = lambda T: -2.5 * np.log10((4770 / 2246)**3 * np.expm1(1.43878e8 / 4770 / T) / np.expm1(1.43878e8 / 2246 / T)) - (20.704 - out['floor']['g']); Tb = brentq(bb, 5000, 100000); note('blackbody_no_dust_K', round(Tb, -2), f'   ultraviolet minus green at the floor {20.704 - out["floor"]["g"]:.2f}: black body of {Tb:.0f} K without dust, hotter with dust')
json.dump(out, open('numbers.json', 'w'), indent=1, default=float)
