"""How slowly would a body turning about one fixed axis have to turn? Uses brightness.csv only; writes turning_test.csv (one to three minutes).
Run: uv run --with numpy,pandas python turning_test.py
Model: ellipsoid seen straight on. The square of its brightness is then linear in four numbers for a given axis and period, so every axis (400 directions) and period is tried and solved exactly.
Shapes are not forced to be possible ones, so the misfits of all periods are, if anything, too small. Tumbling is not tried here."""
import numpy as np, pandas as pd
d = pd.read_csv('brightness.csv'); d = d[(d.mag_err < .3) & ~d.survey.str.contains('Spacewatch|SST|703 V|G96 V|Pan-STARRS r')].copy()
def curve(p, G=.07): t = np.tan(np.radians(np.abs(p)) / 2); return -2.5 * np.log10((1 - G) * np.exp(-3.33 * t**.63) + G * np.exp(-1.87 * t**1.22))
d['H'] = d.mag - 5 * np.log10(d.sun_au * d.earth_au) - curve(d.phase_deg); d['e'] = np.hypot(d.mag_err, .05); d['t'] = d.jd_utc - d.earth_au * .0057755; d['s'] = d.survey.str.replace(r' \((alerts|our photometry)\)', '', regex=True)
# zero points between surveys, from 20-day windows seen by several of them
d['bin'] = (d.t // 20).astype(int); names = sorted(d.s.unique()); bins = {b: i for i, b in enumerate(sorted(d.bin.unique()))}; n = len(bins); M = np.zeros((len(d) + 1, n + len(names)))
M[np.arange(len(d)), d.bin.map(bins)] = 1; M[np.arange(len(d)), n + d.s.map({s: i for i, s in enumerate(names)})] = 1; M[-1, n + names.index('ZTF r')] = 1e3; w = np.r_[1 / d.e, 1]; y = np.r_[d.H, 0]; ok = np.ones(len(w), bool)
for _ in range(5): p = np.linalg.lstsq(M[ok] * w[ok, None], y[ok] * w[ok], rcond=None)[0]; ok = np.abs((y - M @ p) * w) < 3.5; ok[-1] = True
d['h'] = d.H - d.s.map(dict(zip(names, p[n:]))); d = d[ok[:-1]].copy(); lo, la = np.radians(d.view_lon), np.radians(d.view_lat); d['x'], d['y'], d['z'] = np.cos(la) * np.cos(lo), np.cos(la) * np.sin(lo), np.sin(la)
B = []
for _, q in d.groupby('bin'): v = 1 / q.e**2; B.append({k: (q[k] * v).sum() / v.sum() for k in ('t', 'h', 'x', 'y', 'z', 'year')} | {'e': np.hypot(v.sum()**-.5, .03)})
B = pd.DataFrame(B).sort_values('t').reset_index(drop=True); B['season'] = (B.t.diff() > 90).cumsum(); mid, t0 = B.h.median(), B.t.mean()
i = np.arange(400) + .5; a = np.arccos(1 - i / 200); th = np.pi * (1 + 5**.5) * i; AXES = np.c_[np.cos(th) * np.sin(a), np.sin(th) * np.sin(a), np.cos(a)]
def design(q, period, z): u = np.cross([0, 0, 1.], z); u /= np.linalg.norm(u); v = np.cross(z, u); b = q[['x', 'y', 'z']].values; c, X, Y = b @ z, b @ u, b @ v; f = 4 * np.pi * (q.t.values - t0) / period; C, S = X * X - Y * Y, 2 * X * Y; return np.c_[c * c, 1 - c * c, C * np.cos(f) + S * np.sin(f), S * np.cos(f) - C * np.sin(f)]
def scan(q, periods):
    L = 10**(-.8 * (q.h.values - mid)); w = 1 / (L * .8 * np.log(10) * q.e.values); T = q.t.values - t0; b = q[['x', 'y', 'z']].values; best = np.full(len(periods), np.inf); arg = np.zeros(len(periods), int); f = 4 * np.pi * T[None] / periods[:, None]; cf, sf = np.cos(f), np.sin(f)
    for k, z in enumerate(AXES):
        u = np.cross([0, 0, 1.], z); u /= np.linalg.norm(u); v = np.cross(z, u); c, X, Y = b @ z, b @ u, b @ v; C, S = X * X - Y * Y, 2 * X * Y; A = np.stack([np.broadcast_to(c * c, cf.shape), np.broadcast_to(1 - c * c, cf.shape), C * cf + S * sf, S * cf - C * sf], 2) * w[None, :, None]
        G = np.einsum('pij,pik->pjk', A, A) + 1e-9 * np.eye(4); h = np.einsum('pij,i->pj', A, L * w); chi = ((L * w)**2).sum() - (h * np.linalg.solve(G, h[..., None])[..., 0]).sum(1); k_ = chi < best; best[k_] = chi[k_]; arg[k_] = k
    U = b[:, [0, 1, 2, 0, 0, 1]] * b[:, [0, 1, 2, 1, 2, 2]] * w[:, None]; return best, arg, ((U @ np.linalg.lstsq(U, L * w, rcond=None)[0] - L * w)**2).sum()
P = 1 / np.arange(1 / 12000, 1 / 55, 1 / (5100 * 20)); m, k, flat = scan(B, P); R = [('all data', len(B), 'not turning', '', round(flat), '')]
for l, u in ((55, 100), (100, 200), (200, 400), (400, 800), (800, 1600), (1600, 2500), (2500, 5000), (5000, 12000)): j = np.flatnonzero((P >= l) & (P < u)); j = j[np.argmin(m[j])]; R.append(('all data', len(B), f'{l} to {u} days', round(P[j]), round(m[j]), ''))
# leave whole seasons out: does the best fit to the rest predict them?
P = 1 / np.arange(1 / 9000, 1 / 420, 1 / (5100 * 12))
for s, q in B.groupby('season'):
    if len(q) < 2: continue
    r = B[B.season != s]; m, k, _ = scan(r, P); j = int(np.argmin(m)); L = 10**(-.8 * (r.h.values - mid)); w = 1 / (L * .8 * np.log(10) * r.e.values); A = design(r, P[j], AXES[k[j]]); c = np.linalg.lstsq(A * w[:, None], L * w, rcond=None)[0]
    miss = q.h.values - (mid - 1.25 * np.log10(np.clip(design(q, P[j], AXES[k[j]]) @ c, 1e-3, None))); R.append((f'without {q.year.min():.1f} to {q.year.max():.1f}', len(r), '420 to 9000 days', round(P[j]), round(m[j]), round(float(np.median(miss)), 2)))
R = pd.DataFrame(R, columns='data windows_of_20_days periods_tried best_period_d misfit median_miss_of_the_season_left_out_mag'.split()); R.to_csv('turning_test.csv', index=False); print(R.to_string(index=False))
