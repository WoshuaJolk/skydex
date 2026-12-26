"""Could something else than a tug of the moon make the shift? Tests on the attached tables: uv run --with numpy,scipy python other_causes.py
Every fit includes the 6 numbers of Makemake's own orbit round the Sun. 'Share' is the size of the shift in units of the distance to the moon."""
import contextlib, csv, io, numpy as np
with contextlib.redirect_stdout(io.StringIO()): from check_moon import G, J, al, axes, gaia, moon, p
r, v, mk, t = G['al_residual_mas'], G['al_error_mas']**2, G['mas_per_km'], G['t_tdb']; psi, ph = np.radians(G['scan_angle_deg']), np.radians(G['phase_angle_deg']); view = np.where(G['field_of_view'] == 0, 1., -1.); one = np.ones(len(t))
g = gaia(p); noise, noise0 = g[3], g[4]; d = (moon(p, t)*al).sum(1)*mk          # d: place of the moon along the scan, mas
def fit(X, j, y=r):
    s = np.sqrt(v + j*j); A = np.column_stack([J] + ([] if X is None else [X]))/s[:, None]; c = np.linalg.norm(A, axis=0); b = np.linalg.lstsq(A/c, y/s, rcond=1e-12)[0]; C = np.linalg.pinv((A/c).T @ (A/c), rcond=1e-13)
    return b[6:]/c[6:], np.sqrt(np.diag(C))[6:]/c[6:], ((y/s - A/c @ b)**2).sum(), C[6:, 6:]/np.outer(c[6:], c[6:])
def own(X):
    lo, hi = 0., 5.
    for _ in range(40): m = (lo + hi)/2; lo, hi = (m, hi) if fit(X, m)[2] > len(t) - 6 - X.shape[1] else (lo, m)
    return hi
none = fit(None, noise0)[2]; print(f'the moon alone, 1 free number: chi-squared falls by {none - fit(-d, noise0)[2]:.1f}; share {g[1]:.5f} +- {g[2]:.5f}')
print('\n1. Gaia\'s scan. Fall of chi-squared with these terms instead of the moon, then the share with both in the fit')
turn = lambda *k: [h(q*psi) for q in k for h in (np.cos, np.sin)]; EN = (np.sin(psi), np.cos(psi)); wave = lambda P: [h(2*np.pi*t/P)*q for h in (np.cos, np.sin) for q in EN]
for lab, X in (('scan angle, 1 to 3 turns', [one] + turn(1, 2, 3)), ('scan angle, 1 and 2 turns, each view apart', [w*q for w in (one, view) for q in [one] + turn(1, 2)]), ('season', wave(365.25)), ('63-day turn of Gaia\'s axis', wave(62.97))):
    X = np.column_stack(X); Y = np.column_stack([-d, X]); q = fit(Y, own(Y)); print(f'   {lab} ({X.shape[1]} numbers): {none - fit(X, noise0)[2]:.1f}; {q[0][0]:.5f} +- {q[1][0]:.5f}')
print('\n2. Light of the moon in Gaia\'s window. It pulls towards the moon, by f d exp(-d^2/4s^2) for an image of half-width s')
for f in (.000934, 10**(-.4*7.80)): print(f'   moon {1/f:.0f} times fainter:', ', '.join(f's {s} mas: share {fit(-d, noise, r - f*d*np.exp(-d**2/4/s**2))[0][0]:.5f}' for s in (45, 60, 80)))
print('\n3. A light centre that turns with Makemake\'s spin (4 free numbers), every period from 3 to 60 hours')
s = np.sqrt(v + noise0**2); Q = np.linalg.qr(J/s[:, None]/np.linalg.norm(J/s[:, None], axis=0))[0]; clean = lambda X: X - Q @ (Q.T @ X); y = clean(r/s); D = clean((-d/s)[:, None])[:, 0]; fr = np.arange(.4, 8, 1/8400)
def spin(q): w = 2*np.pi*q*t; B = np.linalg.qr(clean(np.stack([h(w)*e*mk/s for h in (np.cos, np.sin) for e in EN], 1)))[0]; z = B.T @ y; D2 = D - B @ (B.T @ D); return z @ z, D2 @ y/(D2 @ D2)
S = np.array([spin(q) for q in fr]); k = S[:, 0].argmax(); print(f'   largest fall {S[k, 0]:.1f} at {24/fr[k]:.2f} h, against {spin(1/p[1])[0]:.1f} at the moon\'s period; share with a spin term in the fit: {S[:, 1].min():.5f} to {S[:, 1].max():.5f}')
print('\n4. Bright and dark ground that keeps step with the moon')
w = 2*np.pi*t/p[1]; X = np.stack([h(w)*e*mk for h in (np.cos, np.sin) for e in EN], 1); c, _, _, C = fit(X, own(X)); ell = lambda c: np.linalg.svd(np.array([[c[0], c[2]], [c[1], c[3]]]))[1]; E = np.array([ell(q) for q in np.random.default_rng(2).multivariate_normal(c, C, 4000)])
print(f'   path of the light centre at 18.043 d, free ellipse: half axes {ell(c)[0]:.0f} +- {E[:, 0].std():.0f} km and {ell(c)[1]:.1f} km (95 per cent: under {np.percentile(E[:, 1], 95):.0f} km): a line, so such ground would have to be seen from its equator')
m = np.isfinite(G['g_mag_reduced']); odd = np.abs(t - 2457152.4) < .5
for lab, k in (('all', m), ('without 2015-05-10', m & ~odd)):
    mag, tm = G['g_mag_reduced'][k], t[k]; A = np.column_stack([np.ones(k.sum()), G['phase_angle_deg'][k], (tm - tm.mean())/1e3, np.cos(w[k]), np.sin(w[k])]); b = np.linalg.lstsq(A, mag, rcond=None)[0]; sd = np.sqrt(((mag - A @ b)**2).sum()/(k.sum() - 5)); C = np.linalg.inv(A.T @ A)*sd**2
    lim = np.percentile(np.hypot(*np.random.default_rng(1).multivariate_normal(b[3:], C[3:, 3:], 20000).T), 95); print(f'   Gaia brightness, {lab}: {k.sum()} passes, scatter {sd:.3f} mag; wave at 18.043 d {np.hypot(*b[3:]):.4f} mag to each side, under {lim:.3f} at 95 per cent')
i = np.where(odd)[0][0]; med = lambda c: np.nanmedian(G[c]); print(f'   the odd pass of 2015-05-10: G {G["g_mag_reduced"][i] - med("g_mag_reduced"):+.2f}, BP {G["bp_mag"][i] - med("bp_mag"):+.2f}, RP {G["rp_mag"][i] - med("rp_mag"):+.2f} mag against the median (plus = fainter)')
u = np.linspace(-1, 1, 801); X_, Y_ = np.meshgrid(u, u); q = X_**2 + Y_**2 < 1; x_, mu = X_[q], np.sqrt(1 - X_[q]**2 - Y_[q]**2)
for lab, I in (('evenly bright disc', np.ones(q.sum())), ('disc darker at the edge (Lambert)', mu)): e = g[1]*p[0]/715/((I*x_**2).sum()/I.sum()); print(f'   needed for {g[1]*p[0]:.0f} km if one side is brighter, {lab}: {1.0857*e*(I*mu).sum()/I.sum():.2f} mag to each side')
print('\n5. Chance')
vis = G['visit'].astype(int); z0 = r/s - Q @ (Q.T @ (r/s)); uv = np.unique(vis); mv = np.array([(z0*s)[vis == k].mean() for k in uv]); rng = np.random.default_rng(3); Dn = D/np.linalg.norm(D); real = Dn @ y; top = []
for _ in range(20000):
    k = rng.permutation(len(uv)); f = rng.choice([-1, 1], len(uv)); top.append(Dn @ clean((z0*s - mv[vis] + (mv[k]*f)[vis])/s))
print(f'   visits trading places, 20000 times: largest {np.abs(top).max():.1f} sigma, the real order gives {real:.1f} (with the larger noise left in)')
o = [q for q in csv.DictReader(open('other_bodies.csv'))]; f = sorted((abs(float(q['largest_shift_over_error'])), q['name']) for q in o if q['moon_known_or_claimed'] == 'no'); me = [q for q in o if q['moon_known_or_claimed'] == 'itself'][0]
print(f'   the same fit on {len(f)} other distant bodies, 24 phases each: largest {f[-1][0]:.1f} sigma ({f[-1][1]}), next {f[-2][0]:.1f} ({f[-2][1]}); Makemake {me["largest_shift_over_error"]}')
