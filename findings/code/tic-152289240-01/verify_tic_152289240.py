#!/usr/bin/env python3
"""Re-derive the main numbers for TIC 152289240.01 (P = 7.268504 d) from the small files beside this script. No downloads.

Recomputed here: folded depth in all, unused and brand-new sectors; the search for a secondary eclipse at every phase; odd/even
depths and times; the P/2, P/3 and 2P aliases; the joint transit fit (own disc-integration model, least squares); flat-bottom versus
V shape; Gaia DR4 velocity limits; the TRICERATOPS averages; and the predicted transit times.
Only quoted, not recomputed: pixel photometry, dip localisation, Gaia astrometry, the MCMC and the TRICERATOPS simulations.
Needs numpy, scipy and astropy. Exit code 0 means every check passed.
"""
import csv, json, sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq, minimize

HERE = Path(__file__).resolve().parent
PUB = json.loads((HERE / "tic152289240_summary.json").read_text())
P, T0 = PUB["ephemeris"]["period_d"], PUB["ephemeris"]["t0_btjd"]
BOX = 0.085  # d, box length used for all simple depths
SECTORS = (3, 30, 97, 104, 105, 106, 107)
results = []


def check(name, value, target, tol):
    ok = abs(value - target) <= tol
    results.append(ok)
    print(f"  [{'ok' if ok else 'FAIL'}] {name}: {value:.6g} (published {target:.6g}, tolerance {tol:.2g})")


def limit(name, value, low, high):
    ok = low <= value <= high
    results.append(ok)
    print(f"  [{'ok' if ok else 'FAIL'}] {name}: {value:.4g} (must lie in {low:g} to {high:g})")


def table(name):
    with open(HERE / name) as fh:
        rows = list(csv.reader(fh))
    return rows[0], np.array(rows[1:], float)


# ---------------------------------------------------------------- simple box depths on the full light curve
_, LC = table("tic152289240_ffi_lightcurve.csv")
DATA = {s: LC[LC[:, 0] == s][:, 1:] for s in SECTORS}


def box_depths(times, sectors=SECTORS, half=BOX / 2, out=0.35):
    """(sector, depth) for each time with enough data, against a clipped straight line through both sides."""
    found = []
    for s in sectors:
        t, f = DATA[s].T
        cad = np.median(np.diff(t))
        for tc in times[(times > t[0]) & (times < t[-1])]:
            i, j = np.searchsorted(t, (tc - out, tc + out))
            x, y = t[i:j] - tc, f[i:j]
            inside, side = np.abs(x) < half, np.abs(x) > half + 0.02
            need = 0.55 * (out - half - 0.02) / cad
            if inside.sum() < max(1.4 * half / cad, 1.5) or min((side & (x < 0)).sum(), (side & (x > 0)).sum()) < need:
                continue
            line = np.polyfit(x[side], y[side], 1)
            res = y[side] - np.polyval(line, x[side])
            keep = np.abs(res) < 4 * 1.4826 * np.median(np.abs(res - np.median(res)))
            line = np.polyfit(x[side][keep], y[side][keep], 1)
            found.append((s, np.polyval(line, x[inside]).mean() - y[inside].mean()))
    return found


def sector_noise():
    """Scatter of the same box depth at times without a transit: contains the red noise."""
    noise = {}
    for s in SECTORS:
        t = DATA[s][:, 0]
        tc = np.arange(t[0] + 0.2, t[-1] - 0.2, 0.04)
        tc = tc[np.abs((tc - T0 + P / 2) % P - P / 2) > 0.15]
        d = np.array([v for _, v in box_depths(tc, (s,))])
        noise[s] = 1.4826 * np.median(np.abs(d - np.median(d)))
    return noise


NOISE = sector_noise()


def stack(offset=0.0, period=P, sectors=SECTORS):
    n = np.arange(-3, 420)
    d = box_depths(T0 + offset + n * period, sectors)
    w = np.array([NOISE[s] ** -2 for s, _ in d])
    v = np.array([x for _, x in d])
    return (v * w).sum() / w.sum() * 1e6, w.sum() ** -0.5 * 1e6, len(d)


print("1. Box depths (ppm)")
B = PUB["box_depths_ppm"]
for name, sec in (("all sectors", SECTORS), ("not used in the search (S97, S104-107)", SECTORS[2:]), ("S104-107", SECTORS[3:])):
    d, e, n = stack(sectors=sec)
    ref = B[name]
    check(f"{name}: depth", d, ref[0], 90)
    check(f"{name}: number of transits", n, ref[2], 0)
    limit(f"{name}: significance", d / e, 0.93 * ref[0] / ref[1], 1.07 * ref[0] / ref[1])

print("2. Secondary eclipse at any phase")
phases = np.arange(0, 1, 0.004)
scan = np.array([stack(p * P) for p in phases])
z = scan[:, 0] / scan[:, 1]
away = (phases * P > 0.17) & ((1 - phases) * P > 0.17)
limit("strongest dip outside transit (sigma)", z[away].max(), 0, 3)
limit("scatter of the scan (sigma)", 1.4826 * np.median(np.abs(z[away] - np.median(z[away]))), 0.8, 1.25)
P_SCAN = PUB["secondary_scan"]["scan_ephemeris"]["period_d"]
T0_SCAN = PUB["secondary_scan"]["scan_ephemeris"]["t0_btjd"]
def stack_scan(phase, sectors=SECTORS):
    n = np.arange(-3, 420)
    d = box_depths(T0_SCAN + (phase + n) * P_SCAN, sectors)
    w = np.array([NOISE[s] ** -2 for s, _ in d])
    v = np.array([x for _, x in d])
    return float((v * w).sum() / w.sum() * 1e6), float(w.sum() ** -0.5 * 1e6), len(d)

d, e, _ = stack_scan(0.836)
check("phase 0.836, all sectors (scan ephemeris, ppm)", d, 139.4, 5.0)
d, e, _ = stack_scan(0.836, sectors=SECTORS[2:])
check("phase 0.836, unused sectors (scan ephemeris, ppm)", d, 157.0, 5.0)
limit("phase 0.836, unused sectors vs 1,210 ± 396 ppm search bump (joint sigma)", (1209.64 - d) / np.hypot(e, 396.08), 2.1, 2.35)
d, e, _ = stack_scan(0.838)
check("phase 0.838, all sectors (scan ephemeris, ppm)", d, 303.0, 5.0)
d, e, _ = stack_scan(0.838, sectors=SECTORS[2:])
check("phase 0.838, unused sectors (scan ephemeris, ppm)", d, 271.0, 5.0)
d, e, _ = stack(0.5 * P)
limit("phase 0.5 (sigma)", d / e, -2, 2)

print("3. Period aliases")
for q in (2, 3):
    parts = [stack(j * P / q) for j in range(1, q)]
    w = np.array([p[1] ** -2 for p in parts])
    d, e = sum(p[0] * a for p, a in zip(parts, w)) / w.sum(), w.sum() ** -0.5
    limit(f"extra events of P/{q} (sigma)", d / e, -2.5, 2.5)
for j, name in ((0, "even orbits"), (1, "odd orbits")):
    d, e, n = stack(j * P, 2 * P)
    limit(f"2P alias: {name} alone, {n} transits (sigma)", d / e, 5, 20)

# ---------------------------------------------------------------- joint fit with an independent model
_, TR = table("tic152289240_transits.csv")
N_DISC = 600
r = np.sqrt((np.arange(N_DISC) + 0.5) / N_DISC)
a = np.arange(N_DISC) * np.pi * (3 - np.sqrt(5))
DX, DY = r * np.cos(a), r * np.sin(a)
U1, U2 = 0.25, 0.30
R_STAR, M_STAR = PUB["star"]["radius_rsun"], PUB["star"]["mass_msun"]
RHO = M_STAR / R_STAR**3
ERHO = PUB["star"]["density_err_solar"]


def dimming(sep, k):
    """Fraction of light blocked at centre distances `sep`: equal-area points on the planet's disc, quadratic limb darkening."""
    grid = np.concatenate([np.linspace(0, 1 + k, 160), [1 + k + 1e-6]])
    rr = np.hypot(grid[:, None] + k * DX, k * DY)
    mu = np.sqrt(np.clip(1 - rr**2, 0, None))
    light = np.where(rr < 1, 1 - U1 * (1 - mu) - U2 * (1 - mu) ** 2, 0.0) / (np.pi * (1 - U1 / 3 - U2 / 6))
    return np.interp(sep, grid, np.pi * k**2 * light.mean(1), right=0.0)


def transit(dt, period, k, b, rho, exposure):
    ar = (rho * (period / 365.25) ** 2) ** (1 / 3) * 215.03
    sub = ((np.arange(9) + 0.5) / 9 - 0.5) * exposure
    ph = 2 * np.pi * (dt[:, None] + sub) / period
    sep = np.hypot(ar * np.sin(ph), b * np.cos(ph))
    return -dimming(sep, k).mean(1)


EVENTS = []
for s, n in sorted({(int(x[0]), int(x[1])) for x in TR}):
    m = (TR[:, 0] == s) & (TR[:, 1] == n)
    t, y, e = TR[m, 2], TR[m, 3] - 1, TR[m, 4]
    base = np.linalg.qr(np.vstack([np.ones(m.sum()), t - t.mean()]).T / e[:, None])[0]
    clean = y / e - base @ (base.T @ (y / e))
    EVENTS.append((s, n, t, e, base, clean, 1800 / 86400 if s == 3 else 600 / 86400))


def projected(ev, period, t0, k, b, rho, shift=0.0):
    s, n, t, e, base, clean, exposure = ev
    m = transit(t - t0 - n * period - shift, period, k, b, rho, exposure) / e
    return m - base @ (base.T @ m)


def chi2(par, events=EVENTS):
    period, t0, k, b, rho = par
    return sum(((ev[5] - projected(ev, period, t0, k, b, rho)) ** 2).sum() for ev in events)


REF = 300  # orbit used as time reference, to separate period and epoch
SCALE = np.array([1e-5, 1e-3, 1e-3, 0.05, 0.1])
START = np.array([P, T0 + REF * P, 0.061, 0.55, RHO])


def objective(x):
    period, tr, k, b, rho = START + x * SCALE
    if not (0 < k < 0.3 and rho > 0.3):
        return 1e9
    b = abs(b)
    if b > 1 + k:
        return 1e9
    return chi2((period, tr - REF * period, k, b, rho)) + ((rho - RHO) / ERHO) ** 2


print("4. Joint fit (least squares; the published values are MCMC medians)")
fit = minimize(objective, np.full(5, 0.3), method="Powell", options=dict(xtol=1e-3, ftol=1e-7, maxiter=60))
period, tr, k, b, rho = START + fit.x * SCALE
b = abs(b)
FIT = (period, tr - REF * period, k, b, rho)
J = PUB["joint_fit"]
check("transits in the fit", len(EVENTS), J["n_transits"], 0)
check("period (d)", period, P, 2 * PUB["ephemeris"]["period_err_d"])
check("radius ratio", k, J["rp_over_rs"][1], 0.0035)
check("impact parameter", b, J["b"][1], 0.12)
check("planet radius (Earth radii)", k * R_STAR * 109.076, J["radius_rearth"][1], 0.2)
flat = sum((ev[5] ** 2).sum() for ev in EVENTS)
check("chi2 gain over no transit", flat - chi2(FIT), J["delta_chi2_vs_no_transit"], 6)
limit("chi2 per degree of freedom", chi2(FIT) / (len(TR) - 2 * len(EVENTS) - 5), 0.8, 1.1)
aR = (rho * (period / 365.25) ** 2) ** (1 / 3) * 215.03
t14 = 24 * period / np.pi * np.arcsin(np.sqrt((1 + k) ** 2 - b**2) / aR)
check("duration T14 (h)", t14, J["t14_h"][1], 0.12)


def scale_of(events, shift=0.0):
    num = den = 0.0
    for ev in events:
        m = projected(ev, *FIT, shift)
        num, den = num + m @ ev[5], den + m @ m
    return num / den, den**-0.5


each = np.array([scale_of([ev]) for ev in EVENTS])
w = each[:, 1] ** -2
mean = (each[:, 0] * w).sum() / w.sum()
limit("chi2 of the 18 single depths about their mean, 17 degrees of freedom", (((each[:, 0] - mean) / each[:, 1]) ** 2).sum(), 4, 30)
limit("shallowest single transit (sigma)", (each[:, 0] / each[:, 1]).min(), 1.5, 9)

print("5. Odd against even transits")
odd, even = [ev for ev in EVENTS if ev[1] % 2], [ev for ev in EVENTS if ev[1] % 2 == 0]
(do, eo), (de, ee) = scale_of(odd), scale_of(even)
limit("depth difference (sigma)", abs(do - de) / np.hypot(eo, ee), 0, 2)
shifts = np.arange(-0.03, 0.0301, 0.001)


def mid_time(events):
    c = np.array([sum(((ev[5] - projected(ev, *FIT, d)) ** 2).sum() for ev in events) for d in shifts])
    p = np.exp(-0.5 * (c - c.min()))
    p /= p.sum()
    m = (p * shifts).sum()
    return m * 1440, np.sqrt((p * (shifts - m) ** 2).sum()) * 1440


(to, so), (te, se) = mid_time(odd), mid_time(even)
print(f"     odd {to:+.1f} +/- {so:.1f} min, even {te:+.1f} +/- {se:.1f} min")
limit("time difference (sigma)", abs(to - te) / np.hypot(so, se), 0, 2)

print("6. Shape")


def trapezoid_chi2(flat_fraction):
    best = 1e9
    for full in np.arange(0.06, 0.15, 0.004):
        num = den = yy = 0.0
        for s, n, t, e, base, clean, exposure in EVENTS:
            sub = ((np.arange(9) + 0.5) / 9 - 0.5) * exposure
            x = np.abs((t - FIT[1] - n * FIT[0])[:, None] + sub)
            m = -np.clip((full / 2 - x) / (full / 2 * (1 - min(flat_fraction, 0.999))), 0, 1).mean(1) / e
            m = m - base @ (base.T @ m)
            num, den, yy = num + m @ clean, den + m @ m, yy + clean @ clean
        best = min(best, yy - num**2 / den)
    return best


limit("chi2 by which a V is worse than a flat bottom", trapezoid_chi2(0.0) - min(trapezoid_chi2(q) for q in (0.8, 0.9, 1.0)), 6, 25)

print("7. Gaia DR4 velocities")
_, RV = table("tic152289240_gaia_dr4_rv.csv")
t, v, e = RV.T


def excess(j):
    s2 = e**2 + j**2
    return ((v - (v / s2).sum() / (1 / s2).sum()) ** 2 / s2).sum() - (len(v) - 1)


jitter = brentq(excess, 0, 300)
G = PUB["gaia_rv"]
check("epochs", len(v), G["n"], 0)
for name, per in (("P", P), ("2P", 2 * P)):
    s2 = e**2 + jitter**2
    A = np.vstack([np.ones(len(t)), -np.sin(2 * np.pi * (t - T0) / per)]).T
    C = np.linalg.inv((A.T / s2) @ A)
    K = (C @ ((A.T / s2) @ v))[1]
    up = max(K, 0) + 3 * C[1, 1] ** 0.5
    mass = brentq(lambda m: m**3 / (M_STAR + m) ** 2 - 1.0361e-7 * per * up**3, 1e-9, 500) * 1047.57
    check(f"semi-amplitude at {name} (km/s)", K, G[name]["K_kms"], 0.05)
    check(f"3-sigma companion mass at {name} (Jupiter masses)", mass, G[name]["mass_3sigma_mjup"], 1)

print("8. TRICERATOPS averages")
TRI = json.loads((HERE / "tic152289240_triceratops.json").read_text())
for case, ref in PUB["triceratops"].items():
    runs = TRI[case]["runs"]
    check(f"{case}: runs", len(runs), 5, 0)
    check(f"{case}: mean FPP", np.mean([x["FPP"] for x in runs]), ref["FPP"][0], 1e-4)
    check(f"{case}: mean NFPP", np.mean([x["NFPP"] for x in runs]), ref["NFPP"][0], 1e-5)

print("9. Transit forecast")
from astropy.time import Time
from astropy.utils import iers
import astropy.units as u
from astropy.coordinates import SkyCoord, get_body_barycentric

iers.conf.auto_download = False
unit = SkyCoord(29.0898986 * u.deg, -39.9578832 * u.deg).cartesian.xyz.value
for row in PUB["forecast"]:
    bjd = 2457000 + T0 + row["n"] * P
    check(f"orbit {row['n']}: BJD_TDB - 2461000", bjd - 2461000, row["bjd_tdb"] - 2461000, 0.0008)
    early = (unit @ get_body_barycentric("earth", Time(bjd, format="jd", scale="tdb")).xyz.to_value(u.m)) / 299792458 / 86400
    utc = Time(bjd - early, format="jd", scale="tdb").utc
    limit(f"orbit {row['n']}: difference from {row['utc']} UTC (min)", abs((utc - Time(row["utc"], scale="utc")).to_value(u.min)), 0, 1.6)

print(f"\n{sum(results)} of {len(results)} checks passed")
sys.exit(0 if all(results) else 1)
