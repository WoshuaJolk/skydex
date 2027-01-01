#!/usr/bin/env python3
"""Recompute every number in the entry from listed.csv and control.csv (numpy only, under a minute)."""
import csv, pathlib
import numpy as np

HERE = pathlib.Path(__file__).parent
K = 4.74047
T = np.array([[-0.0548755604, -0.8734370902, -0.4838350155], [0.4941094279, -0.4448296300, 0.7469822445],
              [-0.8676661490, -0.1980763734, 0.4559837762]])          # equatorial to galactic
SUN = np.array([10.0, 5.25, 7.17])                                    # solar motion, km/s


def load(name):
    return list(csv.DictReader(open(HERE / name)))


def frame(ra, dec):
    a, d = np.radians(ra), np.radians(dec)
    return (T @ np.array([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)]),
            T @ np.array([-np.sin(a), np.cos(a), 0]),
            T @ np.array([-np.sin(d) * np.cos(a), -np.sin(d) * np.sin(a), np.cos(d)]))


def speed(ra, dec, pmra, pmdec, dist, rv=None):
    """Speed in the plane relative to (U, V) = (0, -35), and U, V. Without rv the W = 0 assumption sets it."""
    r, ea, ed = frame(ra, dec)
    vt = K * dist / 1000 * (pmra * ea + pmdec * ed)
    if rv is None:
        rv = -(vt[2] + SUN[2]) / r[2]
    v = vt + rv * r + SUN
    return np.hypot(v[0], v[1] + 35), v[0], v[1]


def dr4(row):
    return speed(*(float(row[c]) for c in ("ra", "dec", "pmra", "pmdec")), 1000 / float(row["parallax"]))


L, C = load("listed.csv"), load("control.csv")
old, new, ratio, every, slow = [], [], [], [], []
for r in L:
    mu, pa, d = float(r["mu_arcsec_yr"]), np.radians(float(r["pa_deg"])), float(r["dist2001_pc"])
    old.append(speed(float(r["ra2001"]), float(r["dec2001"]), mu * np.sin(pa) * 1000, mu * np.cos(pa) * 1000, d)[0])
    q, u, v = dr4(r)
    new.append(q)
    ratio.append(1000 / float(r["parallax"]) / d)
    if q > 94:
        p = [float(r[c]) for c in ("ra", "dec", "pmra", "pmdec")]
        lo = min(speed(*p, 1000 / float(r["parallax"]), rv)[0] for rv in np.arange(-300, 301, 1.0))
        every.append(lo > 94)
    else:
        slow.append(r["name"])
new, old = np.array(new), np.array(old)
err = np.array([float(r["parallax_error"]) / float(r["parallax"]) for r in L])
print(f"listed {len(L)}; above 94 km/s with the 2001 numbers {(old > 94).sum()}; with DR4 {(new > 94).sum()}")
print(f"with DR4: above 150 km/s {(new > 150).sum()}, above 200 km/s {(new > 200).sum()}")
print(f"above 94 for every radial velocity from -300 to +300 km/s: {sum(every)} of {len(every)}")
print("below 94 km/s:", ", ".join(slow))
print(f"DR4 distance over 2001 distance: median {np.median(ratio):.2f}, 16th to 84th percentile "
      f"{np.percentile(ratio, 16):.2f} to {np.percentile(ratio, 84):.2f}; median parallax error {np.median(err):.1%}")
print(f"RUWE above 1.4 among the 38: {sum(float(r['ruwe']) > 1.4 for r in L)}")
cq = np.array([dr4(r)[0] for r in C])
print(f"comparison stars (not listed, same motion cut) {len(C)}; above 94 km/s {(cq > 94).sum()} ({(cq > 94).mean():.0%}); "
      f"above 200 km/s {(cq > 200).sum()}")

# Added after the match: what a pure thick-disc population would give under the same motion cut and W = 0 method,
# before and after the 2001 selection (speed above 94 km/s with distances that scatter by 20 or 30 per cent)
rng = np.random.default_rng(1)
g = np.array([float(r["phot_g_mean_mag"]) for r in L])
absg = g - 5 * np.log10(100 / np.array([float(r["parallax"]) for r in L]))
dmax = np.minimum(10 ** ((20.3 - absg + 5) / 5), 500.0)
weight = 1 / dmax ** 3
weight /= weight.sum()
fr = [frame(float(r["ra"]), float(r["dec"])) for r in L]
RH, EA, ED = (np.array([x[i] for x in fr]) for i in range(3))
N = 1_000_000
for name, sig, lag in (("thin disc", (35, 25, 20), -15), ("thick disc, Bensby 2003", (67, 38, 35), -46),
                       ("thick disc, Soubiran 2003", (63, 39, 39), -51), ("thick disc, rounder", (46, 50, 35), -40)):
    k = rng.choice(len(L), N, p=weight)
    d = dmax[k] * rng.random(N) ** (1 / 3)
    s = rng.integers(0, len(L), N)
    v = rng.normal(0, 1, (N, 3)) * np.array(sig)
    v[:, 1] += lag
    v -= SUN
    mra, mde = (v * EA[s]).sum(1) / (K * d), (v * ED[s]).sum(1) / (K * d)
    sel = np.hypot(mra, mde) >= 0.33
    rh = RH[s][sel]
    vt = K * d[sel, None] * (mra[sel, None] * EA[s][sel] + mde[sel, None] * ED[s][sel])
    u = vt + (-(vt[:, 2] + SUN[2]) / rh[:, 2])[:, None] * rh + SUN
    q = np.hypot(u[:, 0], u[:, 1] + 35)
    print(f"{name}, no speed selection: of 38 stars expect {38 * (q > 94).mean():.1f} above 94 km/s, {38 * (q > 150).mean():.1f} above 150, "
          f"{38 * (q > 200).mean():.2f} above 200")
    for scatter in (0.2, 0.3):
        f = np.exp(rng.normal(0.05, scatter, len(q)))[:, None] * vt      # motion with the photometric distance
        u = f + (-(f[:, 2] + SUN[2]) / rh[:, 2])[:, None] * rh + SUN
        z = q[np.hypot(u[:, 0], u[:, 1] + 35) > 94]
        print(f"   selected as in 2001, distance scatter {scatter:.0%}: {38 * (z > 94).mean():.1f} above 94, "
              f"{38 * (z > 150).mean():.1f} above 150, {38 * (z > 200).mean():.2f} above 200")

# Two earlier measurements of part of the list: 13 radial velocities (Salim et al. 2004) and 10 parallaxes (Ducourant et al. 2007)
import re
norm = lambda n: re.sub(r"c$", "", n.replace(" ", "").replace("\u2212", "-")).upper()
byname = {norm(r["name"]): r for r in L}
rv_rows = load("rv_salim2004.csv")
for shift in (0, 30):      # 30 km/s: a nominal gravitational redshift taken off the measured velocity
    pairs = []
    for s in rv_rows:
        r = byname[norm(s["name"])]
        p = [float(r[c]) for c in ("ra", "dec", "pmra", "pmdec")]
        q = speed(*p, 1000 / float(r["parallax"]), float(s["rv_kms"]) - shift)[0]
        pairs.append((dr4(r)[0] > 94, q > 94))
    print(f"13 stars with a radial velocity (minus {shift} km/s): above 94 km/s {sum(b for a, b in pairs)}, "
          f"with W = 0 instead {sum(a for a, b in pairs)}, outcome changes for {sum(a != b for a, b in pairs)}")
dc = [(float(s["parallax_mas"]), float(s["error_mas"]), byname[norm(s["name"])]) for s in load("parallax_ducourant2007.csv")]
diff = [(p - float(r["parallax"])) / e for p, e, r in dc]
print(f"{len(dc)} ground-based parallaxes: median difference from DR4 {np.median(diff):+.1f} of their errors, "
      f"{sum(abs(x) < 3 for x in diff)} within 3")

with open(HERE / "chart.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["speed_2001", "speed_dr4", "limit"])
    for a, b in sorted(zip(old, new)):
        w.writerow([round(float(a), 1), round(float(b), 1), 94])
