"""Prints the measured numbers of the page from the tables in this folder. Needs numpy. Run: python check.py"""
import csv, datetime, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
Z = 0.1548                                  # redshift (GAMA, DESI, SDSS)
C = 299792.458
rows = lambda name: list(csv.DictReader(open(os.path.join(HERE, name))))
num = lambda s: float(s) if s not in ('', None) else np.nan
date = lambda m: (datetime.datetime(1858, 11, 17) + datetime.timedelta(days=float(m))).strftime('%d %b %Y')
spread = lambda q: 1.4826 * np.median(abs(q - np.median(q)))
quiet = lambda m: (m < 57390) | (m > 58600)          # before 2016 and after April 2019


def distance(h0, om=0.31):                  # luminosity distance, Mpc
    x = np.linspace(0, Z, 2001); y = 1 / np.sqrt(om * (1 + x)**3 + 1 - om)
    return C / h0 * (1 + Z) * ((y[1:] + y[:-1]) / 2 * np.diff(x)).sum()


DL = distance(67.7); KPC = DL * 1000 / (1 + Z)**2 / 206265
print(f'== distance {DL:.0f} Mpc (H0 67.7; {distance(73):.0f} for H0 73); 1 arcsec = {KPC:.2f} kpc')

print('\n== 1. Gaia G, small window around the nucleus')
P = [r for r in rows('gaia_passes.csv') if r['good_G'] == '1']
col = lambda s, k: np.array([num(r[k]) for r in P if r['source'] == s])
t, g, e, psi = (col('nucleus', k) for k in ('mjd_tcb', 'G_uJy', 'G_err', 'scan_angle_deg'))
q0 = np.median(g[quiet(t)]); s0 = spread(g[quiet(t)])
vega = lambda f: 25.6273 - 2.5 * np.log10(f / 10**(-.4 * (25.7189 - 23.9)))
print(f'quiet level {q0:.1f} uJy (G {vega(q0):.2f}), scatter {s0:.1f} uJy, {quiet(t).sum()} passes')
d180 = lambda a, b: abs((a - b + 90) % 180 - 90)
v = np.cumsum(np.r_[0, np.diff(t) > 2]); high = np.zeros(len(t), bool); same = 0
for i in range(len(t)):
    k = quiet(t) & (d180(psi, psi[i]) < 20) & (v != v[i]) if np.isfinite(psi[i]) else np.zeros(len(t), bool)
    ex = g[i] - (np.median(g[k]) if k.any() else q0); high[i] = ex / np.hypot(e[i], s0) > 8; same += high[i] and k.any()
print(f'passes more than 8 times the quiet scatter up: {high.sum()} in {len(set(v[high]))} visits, {date(t[high][0])} to {date(t[high][-1])}; {same} of them compared with quiet passes within 20 degrees of the same scan angle')
VT = np.array([(t[v == j].mean(), g[v == j].mean()) for j in range(v[-1] + 1)])
for m, f in VT: print(f'   {date(m)}  G {vega(f):.2f}  extra light {f - q0:6.1f} uJy')
j = VT[:, 1].argmax(); X = VT[j, 1] - q0; mab = 23.9 - 2.5 * np.log10(X)
print(f'highest visit {date(VT[j, 0])}: {VT[j, 1]:.0f} uJy (G {vega(VT[j, 1]):.2f}), {VT[j, 1] / q0:.1f} times quiet; extra {X:.0f} uJy = AB {mab:.2f}, absolute {mab - 5 * np.log10(DL * 1e5):.1f} without further corrections')
print(f'after {date(58600)}: {np.median(g[t > 58600]) / q0:.2f} times quiet')
ts, gs = col('star', 'mjd_tcb'), col('star', 'G_uJy'); up = (ts > t[high][0] - 1) & (ts < t[high][-1] + 1)
print(f'star next door: {np.median(gs):.0f} uJy, scatter {100 * spread(gs) / np.median(gs):.1f}%, during the flare {np.median(gs[up]) / np.median(gs[quiet(ts)]):.3f} times its quiet level')
for b in ('BP', 'RP'): x = col('nucleus', b + '_uJy'); print(f'{b}: {np.nanmedian(x[quiet(t)]):.0f} uJy quiet, {np.nanmedian(x[(t > 57650) & (t < 57720)]):.0f} in September to November 2016')

print('\n== 2. Place of the extra light, from Gaia positions along the scan')
R = np.array([[num(r[k]) for k in ('mjd_tcb', 'scan_angle_deg', 'place_along_scan_mas', 'err_mas', 'G_uJy')] for r in rows('gaia_positions.csv')])
share = np.maximum(0, 1 - q0 / R[:, 4]); a = np.radians(R[:, 1]); T = (R[:, 0] - 57953) / 365.25; sn, cs = np.sin(a), np.cos(a); rng = np.random.default_rng(1)


def place(extra, idx=slice(None)):
    A = np.stack([sn, cs] + extra + [share * sn, share * cs], 1)[idx]; w = 1 / np.hypot(R[idx, 3], .3); x = np.linalg.lstsq(A * w[:, None], R[idx, 2] * w, rcond=None)[0]; return np.hypot(*x[-2:])


for name, ex in (('plain', []), ('with own motion', [T * sn, T * cs]), ('with shape terms', [np.sin(2 * a), np.cos(2 * a)]), ('with both', [T * sn, T * cs, np.sin(2 * a), np.cos(2 * a)])):
    B = [place(ex, rng.integers(0, len(R), len(R))) for _ in range(1000)]; print(f'{name:18s} {place(ex):4.1f} mas; 95% of redrawn samples below {np.percentile(B, 95):.0f} mas = {np.percentile(B, 95) * KPC:.0f} pc')

print('\n== 3. Images (images.csv, made by images.py)')
I = rows('images.csv')
for p in dict.fromkeys(r['pair'] for r in I):
    f = {o: np.array([(num(r['flux_uJy']), num(r['change_uJy'])) for r in I if r['pair'] == p and r['object'] == o]) for o in ('nucleus', 'star', 'field')}; k = (f['field'][:, 0] > 60) & (f['field'][:, 0] < 700); c = f['field'][k, 1] / f['field'][k, 0]
    print(f"{p}: nucleus {f['nucleus'][0, 1]:+.0f} uJy within 2 arcsec, a rise by {100 * f['nucleus'][0, 1] / (f['nucleus'][0, 0] - ('DECam' in p) * f['nucleus'][0, 1]):.0f}%; star {f['star'][0, 1]:+.0f} of {f['star'][0, 0]:.0f}; {k.sum()} field objects change by {100 * spread(c):.1f}%, at most {100 * abs(c).max():.1f}%")

print('\n== 4. Infrared: nucleus with the star next door split off (unTimely), and the sum of both (NEOWISE)')
W = rows('wise.csv'); U, N, day = {}, {}, np.arange(57400., 59400.)
excess = np.interp(day, np.r_[57448, VT[VT[:, 0] > 57500, 0], 59400], np.r_[0, np.maximum(0, VT[VT[:, 0] > 57500, 1] - q0), 0]); excess[day > 58640] = 0; mid = lambda x, y: (x * y).sum() / y.sum(); cg = mid(day, excess); print(f'middle of the visible light {date(cg)}')
for b in ('W1', 'W2'):
    u = np.array([(num(r['mjd']), num(r['flux']), num(r['star_flux'])) for r in W if r['data'] == 'unTimely' and r['band'] == b]); n = np.array([(num(r['mjd']), num(r['flux'])) for r in W if r['data'] == 'NEOWISE sum' and r['band'] == b]); U[b], N[b] = u, n
    pre = u[:, 0] < 57520; near = pre & (u[:, 0] > 56000); j = u[:, 1].argmax(); s = u[:, 2]
    print(f"{b}: highest visit {date(u[j, 0])} ({u[j, 0] - VT[VT[:, 1].argmax(), 0]:.0f} days after Gaia's), {u[j, 1] / u[pre, 1].mean():.1f} to {u[j, 1] / u[near, 1].mean():.1f} times quiet; star scatter {100 * s.std() / s.mean():.0f}%, during flare {s[(u[:, 0] > 57520) & (u[:, 0] < 58300)].mean() / s[pre].mean():.2f} times before; sum of both {n[:, 1].max() / n[n[:, 0] < 57520, 1].mean():.1f} times")
    lag = []
    for x, y0s in ((u, (u[pre, 1].mean(), u[near, 1].mean())), (n, (n[n[:, 0] < 57520, 1].mean(), n[n[:, 0] > 60000, 1].mean()))):
        for y0 in y0s:
            for end in (59170, 59900):
                k = (x[:, 0] > 57500) & (x[:, 0] < end); yy = np.maximum(0, np.interp(np.arange(57504., end), np.r_[57504, x[k, 0]], np.r_[0, np.maximum(0, x[k, 1] - y0)], right=0)); lag.append((mid(np.arange(57504., end), yy) - cg) / (1 + Z))
    # other way: visible light smeared by an exponential delay
    y, er = u[u[:, 0] > 56000, 1], np.hypot(.03 * u[u[:, 0] > 56000, 1], s.std()); tt = u[u[:, 0] > 56000, 0]; grid = np.arange(56700., 59300.); o = np.interp(grid, day, excess, left=0, right=0); fit = []
    for w in range(40, 1500, 10):
        k = np.exp(-np.arange(0, 6000) / w); m = np.interp(tt, grid, np.convolve(o, k / k.sum())[:len(grid)]); A = np.c_[m, np.ones(len(m))] / er[:, None]; c = np.linalg.lstsq(A, y / er, rcond=None)[0]; fit.append((((A @ c - y / er)**2).sum(), w))
    print(f'    delay in the frame of the galaxy: middle of the light {min(lag):.0f} to {max(lag):.0f} days; exponential delay {min(fit)[1] / (1 + Z):.0f} days (chi2 {min(fit)[0]:.0f} for {len(y) - 3})')
nu = 299792458 / np.array([3.3526e-6, 4.6028e-6]) * (1 + Z); hk = 4.79924e-11
ratio = lambda T, beta=0: (nu[1] / nu[0])**(3 + beta) * np.expm1(hk * nu[0] / T) / np.expm1(hk * nu[1] / T); grid = np.arange(200., 4000.)
temp = lambda f1, f2, beta=0: np.interp(-(f2 * 171.787) / (f1 * 309.54), -ratio(grid, beta), grid) if f1 > 0 else np.nan
print('black-body colour temperature of the extra infrared light: split / sum with the level before the flare / sum with the level of 2023-24')
for m in U['W1'][U['W1'][:, 0] > 57520, 0]:
    out = []
    for D, sel in ((U, lambda x: x < 57520), (N, lambda x: x < 57520), (N, lambda x: x > 60000)):
        f = [D[b][abs(D[b][:, 0] - m).argmin(), 1] - D[b][sel(D[b][:, 0]), 1].mean() for b in ('W1', 'W2')]; out.append(temp(*f))
    print(f'   {date(m)}  ' + ' / '.join(f'{x:.0f}' for x in out) + ' K')
u1, u2 = (U[b][U[b][:, 0] < 57520, 1].mean() for b in ('W1', 'W2')); print(f'W1-W2 of the nucleus before the flare {2.5 * np.log10(u2 / u1):.2f}')

print('\n== 5. Emission line in the red Gaia spectra (counts, mean spectrum of the same source from 2014-15 subtracted)')
L = rows('gaia_red_spectra.csv'); S = rows('gaia_red_scale.csv'); si, wl = np.array([num(r['sample']) for r in S]), np.array([num(r['wavelength_nm']) for r in S]); ha = np.interp(656.46 * (1 + Z), wl, si); G = np.arange(18., 39.)
print(f'H-alpha should fall at {656.46 * (1 + Z):.1f} nm, sample {ha:.2f}')


def fit(y, er, c, width=1.35):
    A = np.c_[np.exp(-.5 * ((G - c) / width)**2), np.ones(len(G)), G - c] / er[:, None]; V = np.linalg.inv(A.T @ A); p = V @ A.T @ (y / er); area = width * 2.5066; return p[0] * area, V[0, 0]**.5 * area, ((A @ p - y / er)**2).sum() / (len(G) - 3)


def spectra(source):
    out = []
    for m in dict.fromkeys(r['mjd'] for r in L if r['source'] == source):
        x = np.array([[num(r[k]) for k in ('sample', 'counts', 'error')] for r in L if r['source'] == source and r['mjd'] == m]); x = x[x[:, 0].argsort()]; out.append((num(m), np.interp(G, x[:, 0], x[:, 1]), np.interp(G, x[:, 0], x[:, 2])))
    typical = np.median([o[1] for o in out if quiet(o[0])], 0); usual = np.median([np.median(o[2]) for o in out])
    keep = lambda o: np.median(o[2]) < 2.5 * usual and (not quiet(o[0]) or (((o[1] - typical) / o[2])**2).mean() < 6)     # drop passes spoiled by cosmic rays
    return [o for o in out if keep(o)], len(out)


mean = lambda q: (sum(o[1] / o[2]**2 for o in q) / sum(o[2]**-2 for o in q), sum(o[2]**-2 for o in q)**-.5)
GROUPS = (('June 2016', 57540, 57570), ('Sep-Nov 2016', 57650, 57720), ('Mar-May 2017', 57830, 57900), ('Oct 2017-May 2018', 58030, 58270), ('Oct-Dec 2018', 58400, 58470), ('June-Dec 2019', 58600, 58900))
for source in ('nucleus', 'star'):
    q, n = spectra(source); y0, e0 = mean([o for o in q if o[0] < 57390]); print(f'{source}: {len(q)} of {n} passes used'); res = {}
    for name, lo, hi in GROUPS:
        k = [o for o in q if lo < o[0] < hi]; y, er = mean(k); f = fit(y - y0, np.hypot(er, e0), ha); res[name] = f
        light = np.mean([x[1] - q0 for x in VT if lo < x[0] < hi]) / X if source == 'nucleus' else np.nan; print(f'   {name:22s} {len(k)} passes: line {f[0]:6.1f} +- {f[1]:.1f} counts ({f[0] / f[1]:.1f} sigma, misfit {f[2]:.1f})' + (f', extra G light {100 * light:.0f}% of its highest' if source == 'nucleus' else ''))
    if source == 'nucleus':
        top = (res['Sep-Nov 2016'][0] + res['Mar-May 2017'][0]) / 2; o, oe = res['Oct-Dec 2018'][:2]; print(f'   line in Oct-Dec 2018: {100 * o / top:.0f} +- {100 * oe / top:.0f}% of its strength of Sep 2016 to May 2017')
    y, er = mean([o for o in q if 57650 < o[0] < 57900]); er = np.hypot(er, e0); scan = [(c, *fit(y - y0, er, c)[:2]) for c in np.arange(22, 35.01, .1)]; best = max(scan, key=lambda x: x[1] / x[2]); other = max((x for x in scan if abs(x[0] - best[0]) > 5), key=lambda x: x[1] / x[2])
    print(f'   Sep 2016 to May 2017, strongest bump at {np.interp(best[0], si, wl):.1f} nm ({best[1] / best[2]:.0f} sigma), next one elsewhere {other[1] / other[2]:.1f} sigma')

print('\n== 6. Other galaxies of the same field, same Gaia rule')
O = rows('other_galaxies.csv'); big = [r for r in O if int(r['high_visits']) >= 3 and num(r['highest_over_quiet']) >= 3.46]; many = [r for r in O if int(r['high_visits']) >= 3]
print(f"{len(O)} galaxies; at least half as strong a rise in 3 or more visits: {len(big)} ({', '.join(r['galaxy'] + ', quiet visits in between: ' + r['quiet_visits_in_between'] for r in big)}); 3 or more high visits at all: {len(many)}, each with at least {min(int(r['quiet_visits_in_between']) for r in many)} quiet visits in between; J0905-0156: 0")

print('\n== 7. X-rays in October 2010 (5XMM J090514.9-015605)')
f = (2.6576 + 4.91891 + 7.1072) * 1e-14; full = 2.62318e-13; print(f'0.2-2 keV {f:.2e}, 0.2-12 keV {full:.2e} erg/s/cm2 = {4 * np.pi * (DL * 3.0857e24)**2 * full:.1e} erg/s')
