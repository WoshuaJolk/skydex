#!/usr/bin/env python3
# Astrometric microlensing test: does the star move the way the light curve predicts? Needs numpy.
import csv, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); R = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
RA, DE = np.radians(211.28948), np.radians(-47.8597)
# light curve solutions: t0, tE, u0, parallax north and east, extra scatter in mas
SOL = {"u0 > 0": (2457299.6137, 133.79, 0.03791, 0.32956, -0.17509, 0.11), "u0 < 0": (2457299.6078, 133.665, -0.03796, 0.29969, -0.19257, 0.11)}
def sun(jd):
    # position of the Sun seen from Gaia in au, low precision almanac formula
    n = jd - 2451545.; g = np.radians(357.528 + .9856003 * n); L = np.radians(280.460 + .9856474 * n + 1.915 * np.sin(g) + .02 * np.sin(2 * g)); e = np.radians(23.4393)
    r = 1.01 * (1.00014 - .01671 * np.cos(g) - .00014 * np.cos(2 * g)); return np.c_[r * np.cos(L), r * np.sin(L) * np.cos(e), r * np.sin(L) * np.sin(e)]
def offsets(jd, ref):
    p = lambda x: np.c_[sun(x) @ [-np.sin(DE) * np.cos(RA), -np.sin(DE) * np.sin(RA), np.cos(DE)], sun(x) @ [-np.sin(RA), np.cos(RA), 0]]
    v = (p(np.array([ref + 1.])) - p(np.array([ref - 1.]))) / 2; return (p(jd) - p(np.array([ref])) - v * (jd - ref)[:, None]).T
P = R("gaia_photometry.csv"); t = np.array([float(r["jd"]) for r in P]); g = np.array([float(r["g_mag"]) for r in P]); base = np.median(g[t > 2457700]); ref = t[g.argmin()]
col = np.array([float(r["bp_mag"]) - float(r["rp_mag"]) if r["bp_mag"] and r["rp_mag"] else np.nan for r in P]); hi = g < base - 2
print(f"{len(t)} brightness points, baseline G {base:.2f}, brightest {g.min():.2f} ({10 ** (.4 * (base - g.min())):.0f} times brighter), color {np.nanmedian(col[hi]):.2f} at peak and {np.nanmedian(col[t > 2457700]):.2f} later")
A = R("gaia_astrometry.csv"); T, ps, pf, y, er = (np.array([float(r[k]) for r in A]) for k in ("jd", "scan_angle_rad", "parallax_factor_al", "centroid_al_mas", "err_mas"))
yr = (T - ref) / 365.25; M0 = np.c_[np.sin(ps), np.cos(ps), yr * np.sin(ps), yr * np.cos(ps), pf]; N, E = offsets(T, ref)
for name, (t0, tE, u0, pn, pe, jit) in SOL.items():
    ta = (T - t0) / tE + pn * N + pe * E; be = u0 - pn * E + pe * N; q = np.hypot(pn, pe); u2 = ta ** 2 + be ** 2; w = 1 / np.hypot(er, jit)
    dn, de = -(ta * pn + be * pe) / q / (u2 + 2), -(ta * pe - be * pn) / q / (u2 + 2)
    def fit(M): x = np.linalg.lstsq(M * w[:, None], y * w, rcond=None)[0]; return x, (((y - M @ x) * w) ** 2).sum(), np.linalg.inv((M * w[:, None]).T @ (M * w[:, None]))
    def lens(rot): a = np.radians(rot); return np.c_[M0, (dn * np.sin(a) + de * np.cos(a)) * np.sin(ps) + (dn * np.cos(a) - de * np.sin(a)) * np.cos(ps)]
    x0, c0, _ = fit(M0); x, c, V = fit(lens(0)); th, s = x[5], V[5, 5] ** .5
    print(f"{name}: {len(y)} transits, chi2 without lens {c0:.0f}, with lens {c:.0f}; Einstein radius {th:.2f} +- {s:.2f} mas; lens mass {th / 8.144 / q:.2f} solar masses; lens distance about {1 / (th * q + x[4]):.2f} kpc")
    print("  chi2 gain if the predicted direction is turned: " + ", ".join(f"{r} deg {c0 - f[1]:.0f}" for r in (0, 30, 60, 90) for f in [fit(lens(r))]) + f"; sign at 0 deg {'as predicted' if th > 0 else 'reversed'}")
