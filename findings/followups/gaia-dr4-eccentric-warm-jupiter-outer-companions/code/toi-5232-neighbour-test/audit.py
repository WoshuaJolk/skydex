#!/usr/bin/env python3
"""TOI-5232: does the 1.42" neighbour explain the Gaia DR4 acceleration? Needs numpy.
Run: python3 audit.py   (reads transits.csv beside this file; prints the numbers in the follow-up, writes cuts.csv with --write)"""
import csv, sys
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parent
R = list(csv.DictReader(open(H / 'transits.csv')))
t, psi, plxf, w, e, fov = (np.array([float(r[k]) for r in R]) for k in ('years_from_2017p5', 'scan_angle_rad', 'parallax_factor', 'position_mas', 'error_mas', 'telescope'))
DE, DN = 0.0253, -1.4217          # neighbour minus star, arcsec (Gaia DR4 2048174971818972928)
PLX, MSTAR = 1.6076, 1.389        # mas (DR4 acceleration solution), solar masses (Schulte et al. 2024)
S, C = np.sin(psi), np.cos(psi)
BASE = np.column_stack([S, C, plxf, t * S, t * C]); ACC = np.column_stack([t * t / 2 * S, t * t / 2 * C])
JIT = np.r_[0, np.geomspace(.01, 3, 28)]


def fit(A, y, s):
    best = None
    for j in JIT:                 # free extra noise term
        v = s * s + j * j; L = A / np.sqrt(v)[:, None]; z = y / np.sqrt(v); x = np.linalg.lstsq(L, z, rcond=None)[0]
        l = -.5 * ((z - L @ x)**2).sum() - .5 * np.log(v).sum()
        if best is None or l > best[0]: best = (l, x, L)
    return best[0], best[1], np.linalg.pinv(best[2].T @ best[2])


def accel(k, extra=None):
    B = BASE if extra is None else np.column_stack([BASE, extra]); l0 = fit(B[k], w[k], e[k])[0]
    l, x, c = fit(np.column_stack([B, ACC])[k], w[k], e[k]); i = B.shape[1]
    return dict(n=int(k.sum()), gain=2 * (l - l0) - 2 * np.log(k.sum()), east=x[i], north=x[i + 1], e_east=c[i, i]**.5, e_north=c[i + 1, i + 1]**.5)


show = lambda name, r: print(f"{name:44s} N={r['n']:3d} gain={r['gain']:5.1f} east={r['east']:+.4f}+-{r['e_east']:.4f} north={r['north']:+.4f}+-{r['e_north']:.4f} mas/yr2")
every = np.ones(len(t), bool); sep = abs(DE * S + DN * C); show('all passages', accel(every)); rows = []
for cut in (0, .3, .5, .8, 1.0, 1.2):
    r = accel(sep > cut) if cut else accel(every); show(f'neighbour more than {cut}" away along the scan', r); rows.append([cut, r['n'], round(r['north'], 5), round(r['e_north'], 5), round(r['gain'], 2)])
show('with scan-angle terms 2 to 6 psi', accel(every, np.column_stack([f(k * psi) for k in range(2, 7) for f in (np.sin, np.cos)])))
h = (t > (2458455.5 - 2457936.875) / 365.25) * 1.; show('with a 2018-12-03 refocus jump', accel(every, np.column_stack([h * S, h * C])))
print('lowest gain leaving one passage out: %.1f' % min(accel(np.arange(len(t)) != i)['gain'] for i in range(len(t))))
a = accel(every); g = np.hypot(a['east'], a['north']); au = DN and np.hypot(DE, DN) / PLX * 1000; pull = 39.478 * .7 / au**2 * PLX
print(f'neighbour is {au:.0f} au away in projection; a 0.7 Msun star there pulls at most {pull:.1e} mas/yr2, measured {g:.4f} ({g / pull:.0f} times more)')
# lightest companion over orbital period, eccentricity and phase
l0, j = None, 0
v = np.sqrt(e * e); Q = np.linalg.qr(BASE / v[:, None])[0]; r = w / v; r = r - Q @ (Q.T @ r); Z = []
for P in (2, 2.5, 3, 3.5, 4, 4.5, 5, 6, 7, 8, 10, 12, 15, 20, 30):
    for ec in (0, .2, .4, .6, .8):
        for f in np.linspace(0, 1, 40, endpoint=False):
            m = 2 * np.pi * (t / P - f); m = (m + np.pi) % (2 * np.pi) - np.pi; E = m + ec * np.sin(m)
            for _ in range(40): E = E - (E - ec * np.sin(E) - m) / (1 - ec * np.cos(E))
            X = np.cos(E) - ec; Y = np.sqrt(1 - ec * ec) * np.sin(E); D = np.column_stack([X * C, Y * C, X * S, Y * S]) / v[:, None]; D = D - Q @ (Q.T @ D)
            x = np.linalg.lstsq(D, r, rcond=1e-7)[0]; A, F, B, G = x; u = (x @ x) / 2; k = A * G - B * F; a0 = np.sqrt(u + np.sqrt(max(u * u - k * k, 0)))
            q = a0 / PLX / (MSTAR * P * P)**(1 / 3); M2 = q * MSTAR
            for _ in range(20): M2 = q * (MSTAR + M2)**(2 / 3) * MSTAR**(1 / 3)
            Z.append((((r - D @ x)**2).sum(), M2 * 1047.6, P, ec))
Z = np.array(Z); b = Z[:, 0].min(); circ = Z[Z[:, 3] == 0]
for d in (4, 9):
    k = Z[Z[:, 0] < b + d]; i = k[:, 1].argmin(); print(f'lightest dark companion within chi2+{d}: {k[i, 1]:.1f} MJup (P={k[i, 2]:g} yr, e={k[i, 3]:g})')
k = circ[circ[:, 0] < circ[:, 0].min() + 4]; i = k[:, 1].argmin(); print(f'circular orbits: lightest {k[i, 1]:.1f} MJup at P={k[i, 2]:g} yr; shortest allowed period {k[:, 2].min():g} yr')
if '--write' in sys.argv:
    csv.writer(open(H / 'cuts.csv', 'w', newline='')).writerows([['cut_arcsec', 'passages', 'north_mas_yr2', 'error', 'gain']] + rows)
