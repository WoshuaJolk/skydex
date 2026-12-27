#!/usr/bin/env python3
"""Re-derive the main numbers for TIC 163618403.01 (P = 2.5664917 d) from the small files beside this script. No downloads.

Recomputed here: folded depth in all, search and unused sectors; the search for a secondary eclipse at every phase; the P/2, P/3 and
2P aliases; the joint transit fit (own disc-integration model, least squares); odd/even depths and times; flat bottom versus V;
Gaia DR4 epoch photometry of the three stars inside the TESS pixel at the transit times; Gaia velocity limits; the TRICERATOPS
averages; and the predicted transit times.
Only quoted, not recomputed: pixel photometry, light shares, dip localisation, the MCMC and the TRICERATOPS simulations.
Needs numpy, scipy and astropy. Exit code 0 means every check passed.
"""
import csv, json, sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq, minimize

HERE = Path(__file__).resolve().parent
PUB = json.loads((HERE / "tic163618403_summary.json").read_text())
P, T0 = PUB["ephemeris"]["period_d"], PUB["ephemeris"]["t0_btjd"]
BOX = 0.055  # d, box length used for all simple depths
SECTORS = (15, 55, 56, 82, 83)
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
_, LC = table("tic163618403_ffi_lightcurve.csv")
DATA = {s: LC[LC[:, 0] == s][:, 1:] for s in SECTORS}


def box_depths(times, sectors=SECTORS, half=BOX / 2, out=0.25):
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
        tc = tc[np.abs((tc - T0 + P / 2) % P - P / 2) > 0.09]
        d = np.array([v for _, v in box_depths(tc, (s,))])
        noise[s] = 1.4826 * np.median(np.abs(d - np.median(d)))
    return noise


NOISE = sector_noise()


def stack(offset=0.0, period=P, sectors=SECTORS):
    n = np.arange(-3, 740)
    d = box_depths(T0 + offset + n * period, sectors)
    w = np.array([NOISE[s] ** -2 for s, _ in d])
    v = np.array([x for _, x in d])
    return (v * w).sum() / w.sum() * 1e6, w.sum() ** -0.5 * 1e6, len(d)


print("1. Box depths (ppm of the light in the aperture, not yet corrected for neighbours)")
B = PUB["box_depths_aperture_ppm"]
for name, sec in (("all sectors", SECTORS), ("search sectors S15+S55", SECTORS[:2]), ("not used in the search (S56, S82, S83)", SECTORS[2:])):
    d, e, n = stack(sectors=sec)
    ref = B[name]
    check(f"{name}: depth", d, ref[0], 90)
    check(f"{name}: number of transits", n, ref[2], 1)
    limit(f"{name}: significance", d / e, 0.92 * ref[0] / ref[1], 1.08 * ref[0] / ref[1])

print("2. Secondary eclipse at any phase")
SCAN = PUB["scan_ephemeris"]
phases = np.arange(0, 1, 0.005)
scan = np.array([stack(T0_OFF + p * SCAN["period_d"], SCAN["period_d"]) for T0_OFF in (SCAN["t0_btjd"] - T0,) for p in phases])
z = scan[:, 0] / scan[:, 1]
away = (phases * P > 0.11) & ((1 - phases) * P > 0.11)
top = np.flatnonzero(away)[np.argmax(z[away])]
check("strongest dip outside transit (sigma)", z[top], PUB["secondary_scan"]["best"]["z"], 0.15)
check("its phase", phases[top], PUB["secondary_scan"]["best"]["phase"], 0.006)
check("depth at phase 0.5 (ppm)", scan[100, 0], PUB["secondary_scan"]["phase_05"][0], 40)
limit("scatter of the scan (sigma)", 1.4826 * np.median(np.abs(z[away] - np.median(z[away]))), 0.8, 1.25)

print("3. Period aliases")
for q in (2, 3):
    parts = [stack(j * P / q) for j in range(1, q)]
    w = np.array([p[1] ** -2 for p in parts])
    d, e = sum(p[0] * a for p, a in zip(parts, w)) / w.sum(), w.sum() ** -0.5
    limit(f"extra events of P/{q} (sigma)", d / e, -2.5, 2.5)
for j, name in ((0, "even orbits"), (1, "odd orbits")):
    d, e, n = stack(j * P, 2 * P)
    limit(f"2P alias: {name} alone, {n} transits (sigma)", d / e, 9, 20)

# ---------------------------------------------------------------- joint fit with an independent model
_, TR = table("tic163618403_transits.csv")
N_DISC = 600
r = np.sqrt((np.arange(N_DISC) + 0.5) / N_DISC)
a = np.arange(N_DISC) * np.pi * (3 - np.sqrt(5))
DX, DY = r * np.cos(a), r * np.sin(a)
U1, U2 = 0.25, 0.30
R_STAR, M_STAR = PUB["star_A"]["radius_rsun"][0], PUB["star_A"]["mass_msun"][0]
RHO, ERHO = PUB["star_A"]["density_solar"]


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
    EVENTS.append((s, n, t, e, base, clean, 1800 / 86400 if s == 15 else 600 / 86400))


def projected(ev, period, t0, k, b, rho, shift=0.0):
    s, n, t, e, base, clean, exposure = ev
    m = transit(t - t0 - n * period - shift, period, k, b, rho, exposure) / e
    return m - base @ (base.T @ m)


def chi2(par, events=EVENTS):
    period, t0, k, b, rho = par
    return sum(((ev[5] - projected(ev, period, t0, k, b, rho)) ** 2).sum() for ev in events)


REF = 440  # orbit used as time reference, to separate period and epoch
SCALE = np.array([1e-5, 1e-3, 1e-3, 0.05, 0.1])
START = np.array([P, T0 + REF * P, 0.068, 0.15, RHO])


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
check("radius ratio", k, J["rp_over_rs"][1], 0.004)
check("impact parameter", b, J["b"][1], 0.3)
check("planet radius (Earth radii)", k * R_STAR * 109.076, J["radius_rearth"][1], 0.2)
flat = sum((ev[5] ** 2).sum() for ev in EVENTS)
check("chi2 gain over no transit", flat - chi2(FIT), J["delta_chi2_vs_no_transit"], 12)
limit("chi2 per degree of freedom", chi2(FIT) / (len(TR) - 2 * len(EVENTS) - 5), 0.7, 1.1)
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
limit("chi2 of the 44 single depths about their mean, 43 degrees of freedom", (((each[:, 0] - mean) / each[:, 1]) ** 2).sum(), 25, 68)
limit("shallowest single transit (sigma)", (each[:, 0] / each[:, 1]).min(), 0.3, 9)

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
    for full in np.arange(0.044, 0.09, 0.002):
        num = den = yy = 0.0
        for s, n, t, e, base, clean, exposure in EVENTS:
            sub = ((np.arange(9) + 0.5) / 9 - 0.5) * exposure
            x = np.abs((t - FIT[1] - n * FIT[0])[:, None] + sub)
            m = -np.clip((full / 2 - x) / (full / 2 * (1 - min(flat_fraction, 0.999))), 0, 1).mean(1) / e
            m = m - base @ (base.T @ m)
            num, den, yy = num + m @ clean, den + m @ m, yy + clean @ clean
        best = min(best, yy - num**2 / den)
    return best


limit("chi2 by which a V is worse than a flat bottom", trapezoid_chi2(0.0) - min(trapezoid_chi2(q) for q in (0.6, 0.7, 0.8, 0.9)), 9, 25)

print("7. Which star? Gaia DR4 epoch photometry at the transit times")
GP = PUB["gaia_epoch_photometry"]
flux = {}
with open(HERE / "tic163618403_gaia_dr4_epoch_photometry.csv") as fh:
    for row in csv.DictReader(fh):
        flux.setdefault(row["star"], []).append((float(row["btjd"]), float(row["g_flux"])))
for star in "ABC":
    t, f = np.array(flux[star]).T
    ph = np.abs((t - T0 + P / 2) % P - P / 2)
    rel = f / np.median(f[ph > 0.05])
    core = ph < 0.4 * J["t14_h"][1] / 24
    check(f"star {star}: Gaia visits near mid-transit", core.sum(), GP[star]["n_in_transit"], 0)
    check(f"star {star}: mean relative flux in them", rel[core].mean(), GP[star]["mean_rel_flux"], 0.001)
    if star == "C":
        limit("star C: faintest of its in-transit visits (would be below 0.5 if C were the eclipsing binary)", rel[core].min(), 0.95, 1.02)
        need = J["depth_mid_ppm"][1] * 1e-6 / PUB["star_C"]["tess_flux_ratio_C_over_A"]
        limit("star C: eclipse depth it would need", need, 0.7, 1.1)
    if star == "B":
        host = GP["B_host_test"]
        draws = np.random.default_rng(1).choice(rel[ph > 0.05], (200000, core.sum())).mean(1)
        limit("star B: chance that random visits are as bright as its undimmed flux would have to be", (draws >= rel[core].mean() / (1 - host["depth_needed"])).mean(), 0, 5e-4)
SH = PUB["shape_test"]
for star, k_ in (("star_A", 0.065), ("star_B", 0.14)):
    r_ = (PUB[star]["density_solar"][0] * (P / 365.25) ** 2) ** (1 / 3) * 215.03
    check(f"{star}: longest circular transit (h)", 24 * P / np.pi * np.arcsin((1 + k_) / r_), SH["t14_max_h_on_" + star[-1]], 0.01)
L = PUB["localisation"]
limit("pixels: preference for A over B, beyond every dip injected on B", L["A_over_B"] - L["injected_on_B_max_A_over_B"], 0, 50)
limit("pixels: preference for A over C, beyond every dip injected on C", L["A_over_C"] - L["injected_on_C_max_A_over_C"], 0, 100)
E = PUB["contaminating_binary"]
check("0.547 d signal / Gaia period of the binary 43 arcsec away", E["our_period_d"] / E["gaia_period_d"], 1.5, 1e-4)

print("8. Gaia DR4 velocities of star A")
_, RV = table("tic163618403_gaia_dr4_rv.csv")
t, v, e = RV.T
G = PUB["gaia_rv_star_A"]
check("valid epochs", len(v), G["n_valid"], 0)
keep = np.abs(v - np.median(v)) < 4 * 1.4826 * np.median(np.abs(v - np.median(v)))
t, v, e = t[keep], v[keep], e[keep]
check("epochs after removing outliers", len(v), G["n_after_clipping"], 0)
s2 = e**2 + max(0, v.std(ddof=1) ** 2 - np.median(e) ** 2)
ph = 2 * np.pi * (t - T0) / P
A = np.vstack([np.ones(len(t)), -np.sin(ph), np.cos(ph)]).T
C = np.linalg.inv((A.T / s2) @ A)
K, eK = (C @ ((A.T / s2) @ v))[1], C[1, 1] ** 0.5
up = max(K, 0) + 3 * eK
mass = brentq(lambda m: m**3 / (0.3773 + m) ** 2 - 1.0361e-7 * P * up**3, 1e-9, 500) * 1047.57
check("semi-amplitude at P (km/s)", K, G["K_kms"], 0.1)
check("3-sigma companion mass at P (Jupiter masses)", mass, G["mass_3sigma_mjup"], 1.5)

print("9. TRICERATOPS averages")
TRI = json.loads((HERE / "tic163618403_triceratops.json").read_text())
for case, ref in PUB["triceratops"].items():
    runs = TRI[case]["runs"]
    check(f"{case}: runs", len(runs), 5, 0)
    check(f"{case}: mean FPP", np.mean([x["FPP"] for x in runs]), ref["FPP"][0], 1e-4)
    check(f"{case}: mean NFPP", np.mean([x["NFPP"] for x in runs]), ref["NFPP"][0], 1e-4)
    check(f"{case}: planet on B", np.mean([x["scen"]["2002425918|NTP"] for x in runs]), ref["planet_on_B"], 1e-4)

print("10. Transit forecast")
from astropy.time import Time
from astropy.utils import iers
import astropy.units as u
from astropy.coordinates import SkyCoord, get_body_barycentric

iers.conf.auto_download = False
unit = SkyCoord(320.6192 * u.deg, 33.18437 * u.deg).cartesian.xyz.value
for row in PUB["forecast"]:
    bjd = 2457000 + T0 + row["n"] * P
    check(f"orbit {row['n']}: BJD_TDB - 2461000", bjd - 2461000, row["bjd_tdb"] - 2461000, 0.0008)
    early = (unit @ get_body_barycentric("earth", Time(bjd, format="jd", scale="tdb")).xyz.to_value(u.m)) / 299792458 / 86400
    utc = Time(bjd - early, format="jd", scale="tdb").utc
    limit(f"orbit {row['n']}: difference from {row['utc']} UTC (min)", abs((utc - Time(row["utc"], scale="utc")).to_value(u.min)), 0, 1.6)

print(f"\n{sum(results)} of {len(results)} checks passed")
sys.exit(0 if all(results) else 1)
