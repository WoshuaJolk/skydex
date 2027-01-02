#!/usr/bin/env python3
"""Fits the three light curves. Orbit and comparison-star values below are external inputs.
Needs numpy, scipy, astropy. Run: python3 analyze.py"""
import csv, json, os
import numpy as np
from astropy.timeseries import BoxLeastSquares
from scipy.optimize import least_squares
HERE = os.path.dirname(os.path.abspath(__file__))
rng = np.random.default_rng(20270101)

def load(name):
    with open(os.path.join(HERE, name)) as fh:
        rows = list(csv.DictReader(fh))
    return {k: np.array([r[k] for r in rows]) for k in rows[0]}

Z, G, T = load("ztf.csv"), load("gaia_g.csv"), load("tess_s91.csv")
tz, fz, ez, band = Z["bjd_tdb"].astype(float), Z["rel_flux"].astype(float), Z["rel_err"].astype(float), Z["band"]
tg, fg, eg = (G[k].astype(float) for k in ("bjd_tdb", "rel_flux", "rel_err"))
tt, ft = T["bjd_tdb"].astype(float), T["rel_flux"].astype(float)
st = 1.4826 * np.median(abs(ft - np.median(ft)))
R = {"n_points": {"ztf_g": int((band == "zg").sum()), "ztf_r": int((band == "zr").sum()), "gaia_g": len(tg), "tess": len(tt)}}

def near(t, P, T0): return t - T0 - P * np.round((t - T0) / P)
def trap(dt, dep, w, q): return dep * np.clip((1 - abs(dt) / (w / 2)) / (1 - q), 0, 1)
def bls(t, f, e, per, dur, over=4): return BoxLeastSquares(t, f, e).power(per, dur, objective="snr", oversample=over)

# 1. Blind searches, each telescope alone
span = np.ptp(tz)
per = 1 / np.arange(1 / 12, 1 / 0.2, 0.02 / span)
r = bls(tz, fz, ez, per, [0.02, 0.03]); k = np.argmax(r.power)
R["ztf_only"] = {"period_d": r.period[k], "snr": r.power[k]}
Pz, Tz = r.period[k], r.transit_time[k]
pt = np.exp(np.linspace(np.log(0.15), np.log(8), 40000))
r = bls(tt, ft, np.full(len(ft), st), pt, [0.02, 0.03]); k = np.argmax(r.power)
R["tess_only"] = {"period_d": r.period[k], "snr": r.power[k]}

# 2. Gaia was not used above: where do its dips fall on the ZTF-only ephemeris?
dip = fg < 0.90
R["gaia_dips_phase_on_ztf_ephemeris"] = [round(float(x), 3) for x in near(tg[dip], Pz, Tz) / Pz]

# 3. Controls that cannot hold a real period
coarse = 1 / np.arange(1 / 12, 1 / 0.2, 0.04 / span)
obs = bls(tz, fz, ez, coarse, [0.025], 2).power.max(); top = []
for _ in range(200):
    f2, e2 = fz.copy(), ez.copy()
    for b in np.unique(band):
        m = np.where(band == b)[0]; p = rng.permutation(m); f2[m], e2[m] = fz[p], ez[p]
    top.append(bls(tz, f2, e2, coarse, [0.025], 2).power.max())
R["ztf_shuffle"] = {"observed": obs, "max_of_200": max(top), "n_exceeding": int((np.array(top) >= obs).sum())}
obs = bls(tt, ft, np.full(len(ft), st), pt[::4], [0.025], 2).power.max(); top = []
for _ in range(100):
    blocks = np.array_split(np.arange(len(ft)), len(ft) // 25)
    f2 = ft[np.concatenate([blocks[i] for i in rng.permutation(len(blocks))])]
    top.append(bls(tt, f2, np.full(len(ft), st), pt[::4], [0.025], 2).power.max())
R["tess_block_shuffle"] = {"observed": obs, "max_of_100": max(top), "n_exceeding": int((np.array(top) >= obs).sum())}

# 4. Joint ephemeris, trapezoid eclipse, one depth per band, conservative error floors
# Period and epoch are fitted as small offsets: with raw Julian dates the optimiser stops at once.
ezf = np.maximum(ez, np.where(band == "zg", 0.05, 0.02)); egf = np.maximum(eg, 0.015); TR = 2460775.3
def unpack(x): return [0.84 + x[0] * 1e-6, TR + x[1] / 1440, x[2] / 1440, *x[3:8]]
def resid(x, shift=None):
    P, T0, w, q, dg, dr, dG, dT = unpack(x); s = (lambda t: x[8] / 1440 * shift(t)) if shift else (lambda t: 0.0)
    return np.concatenate([(fz - 1 + trap(near(tz - s(tz), P, T0), np.where(band == "zg", dg, dr), w, q)) / ezf,
                           (fg - 1 + trap(near(tg - s(tg), P, T0), dG, w, q)) / egf,
                           (ft - 1 + trap(near(tt - s(tt), P, T0), dT, w, q)) / st])
def joint(starts, shift=None, amps=(0,)):
    best = None
    for p0 in starts:
        for a0 in amps:
            x0 = [p0, 20, 62, .14, .31, .30, .25, .215] + ([a0] if shift else [])
            s = least_squares(resid, x0, args=(shift,), loss="soft_l1", f_scale=2, diff_step=1e-4,
                              x_scale=[.3, .5, 2, .1, .05, .03, .03, .01] + ([1] if shift else []),
                              bounds=([0, -60, 20, 0, 0, 0, 0, 0] + ([-40] if shift else []), [40, 120, 110, .9, 1, 1, 1, 1] + ([40] if shift else [])))
            if best is None or s.cost < best.cost: best = s
    return best
s = joint([12, 15, 17, 19, 22]); P, T0, w, q, dg, dr, dG, dT = unpack(s.x)
err = np.sqrt(np.diag(np.linalg.pinv(s.jac.T @ s.jac)))
R["joint"] = {"spacing_d": P, "spacing_err_d": err[0] * 1e-6, "T0_bjd_tdb": T0, "T0_err_d": err[1] / 1440, "duration_min": w * 1440, "duration_err_min": err[2],
              "depth": {"ztf_g": [dg, err[4]], "ztf_r": [dr, err[5]], "gaia_g": [dG, err[6]], "tess": [dT, err[7]]}}

# 4b. Do the eclipses run early and late along Gaia's wide orbit? Control: 40 orbits with random phase and orientation
Porb, ecc, Tperi, omega = 1152.5336, 0.67315, 2457936.875 + 456.05325, 279.78345   # gaiadr4.nss_two_body_orbit
def wide(t, dt=0.0, om=omega):
    M = 2 * np.pi * (t - Tperi - dt) / Porb; E = M + ecc * np.sin(M)
    for _ in range(60): E = E - (E - ecc * np.sin(E) - M) / (1 - ecc * np.cos(E))
    nu = 2 * np.arctan2(np.sqrt(1 + ecc) * np.sin(E / 2), np.sqrt(1 - ecc) * np.cos(E / 2))
    return (1 - ecc ** 2) / (1 + ecc * np.cos(nu)) * np.sin(nu + np.radians(om))
l = joint([15, 17, 19], wide, (-4, 4)); el = np.sqrt(np.diag(np.linalg.pinv(l.jac.T @ l.jac)))
gain = 2 * (s.cost - l.cost); ctrl = []
for _ in range(40):
    d, o = rng.uniform(0, Porb), rng.uniform(0, 360)
    ctrl.append(2 * (s.cost - joint([15, 17, 19], lambda t: wide(t, d, o), (-4, 4)).cost))
R["timing_along_wide_orbit"] = {"amplitude_min": l.x[8], "formal_err_min": el[8], "chi2_gain": gain, "random_orbits_as_good": int((np.array(ctrl) >= gain).sum()), "of": 40}

# 5. Same eclipse every time? Any second eclipse halfway? Steady through the sector?
def depth(mask, T00):
    d = near(tt, P, T00); m = mask & (abs(d) < 0.06)
    A = np.c_[np.ones(m.sum()), -trap(d[m], 1, w, q)]
    c = np.linalg.lstsq(A, ft[m], rcond=None)[0]; cov = np.linalg.inv(A.T @ A) * st ** 2
    return [float(c[1]), float(np.sqrt(cov[1, 1]))]
n = np.round((tt - T0) / P).astype(int); al = np.ones(len(tt), bool); mid = np.median(tt)
R["tess_depth"] = {"even": depth(n % 2 == 0, T0), "odd": depth(n % 2 != 0, T0), "halfway": depth(al, T0 + P / 2),
                   "first_half": depth(tt < mid, T0), "second_half": depth(tt >= mid, T0)}
R["tess_eclipses_covered"] = int(len(np.unique(n[abs(near(tt, P, T0)) < w / 4])))

# 6. Brightness against ordinary stars of the same colour (Gaia DR4, constants from the query in fetch.py)
MG = 16.732983 + 5 * np.log10(9.423486 / 100); ref = 13.04
R["luminosity"] = {"M_G": MG, "median_M_G_same_colour": ref, "times_brighter": 10 ** (0.4 * (ref - MG))}

# 7. Wide orbit, Gaia DR4 nss_two_body_orbit: size of the motion of the light
a0, ea0, plx, Po = 1.362611, 0.227410, 9.423486, 1152.5336 / 365.25
a = a0 / plx; R["wide_orbit"] = {"a0_au": a, "a0_err_au": ea0 / plx, "astrometric_mass_function_msun": a ** 3 / Po ** 2}

R = json.loads(json.dumps(R, default=float))
with open(os.path.join(HERE, "results.json"), "w") as fh: json.dump(R, fh, indent=1)
print(json.dumps(R, indent=1))

# Chart table
edges = np.arange(-0.25, 0.7501, 0.005); rows = []
fold = lambda t: ((t - T0) / P + 0.25) % 1 - 0.25
pt_ = fold(tt)
for lo, hi in zip(edges[:-1], edges[1:]):
    m = (pt_ >= lo) & (pt_ < hi)
    if m.sum() > 4: rows.append([round(float((lo + hi) / 2), 4), round(float(ft[m].mean()), 4), "", ""])
for x, y in zip(fold(tz)[band == "zr"], fz[band == "zr"]): rows.append([round(float(x), 4), "", round(float(y), 4), ""])
for x, y in zip(fold(tg), fg): rows.append([round(float(x), 4), "", "", round(float(y), 4)])
with open(os.path.join(HERE, "folded.csv"), "w", newline="") as fh:
    c = csv.writer(fh, lineterminator="\n"); c.writerow(["phase", "tess", "ztf_red", "gaia"]); c.writerows(sorted(rows, key=lambda r: float(r[0])))
