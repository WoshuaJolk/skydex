"""Where will the twin red dwarfs 2MASS J19380270-5137167 pass the Sun? Needs numpy. Run: python3 reproduce.py

A and B are the two stars (Gaia DR4 6645929245896087296 and 6645929250192901760).
visits.csv holds Gaia's position of each star at each visit, reduced from the raw DR4 epoch astrometry by fetch.py.
"""
import csv
import os
import numpy as np
from galaxy import encounter

HERE = os.path.dirname(os.path.abspath(__file__))
RA, DEC = 294.51130, -51.62134
# Gaia DR4 table nss_resolved_pair: value and error
PLX, PM_A, PM_DIFF = (15.3226, 0.0246), ((-2.3367, 0.0259), (5.8896, 0.0358)), ((2.1783, 0.0337), (-15.0153, 0.0438))
PM_BARY = (-1.1879, -2.0296)          # Gaia's own motion of the centre of mass, for its mass share of 0.527
RV = (-51.8, 3.0)                     # Gaia: A -54.49 +- 1.40, B -49.12 +- 1.81; GALAH DR4 (both together) -51.96 +- 0.36
SPM4 = ((-2.77, 1.74), (-1.74, 1.84))  # photographic and CCD positions 1969-2007, both stars as one dot
UCAC4 = ((-2.5, 2.4), (-2.1, 2.4))     # not fully independent of SPM4
rng = np.random.default_rng(3)
N = 20000


def fit(M, y, e, floor):
    w, keep = 1 / np.hypot(e, floor), np.ones(len(y), bool)
    for _ in range(8):
        x = np.linalg.lstsq(M[keep] * w[keep, None], y[keep] * w[keep], rcond=None)[0]
        z = (y - M @ x) * w
        s = max(1, np.median(np.abs(z[keep])) / .6745)
        keep = np.abs(z) < 4 * s
    W = M[keep] * w[keep, None]
    return x, np.sqrt(np.diag(np.linalg.inv(W.T @ W))) * s, z, keep


def show(name, d, t):
    lo, mid, hi = np.percentile(d, [2.5, 50, 97.5])
    print(f"  {name:58s} {mid:.2f} pc ({lo:.2f}-{hi:.2f}) = {mid*3.2616:.1f} light-years, in {np.median(t):.2f} Myr, inside 1 pc: {np.mean(d < 1):.3f}")
    return mid


def passes(share, share_err, pm_a=PM_A, pm_diff=PM_DIFF, rv=RV, model="A"):
    g = lambda q: rng.normal(q[0], q[1], N)
    f = rng.normal(share, share_err, N)
    d, t, _ = encounter(RA, DEC, g(PLX), g(pm_a[0]) + f * g(pm_diff[0]), g(pm_a[1]) + f * g(pm_diff[1]), g(rv), model)
    return d, t


rows = list(csv.DictReader(open(os.path.join(HERE, "visits.csv"))))
col = lambda k: np.array([float(r[k]) for r in rows])
isB = np.array([r["star"] == "B" for r in rows]).astype(float)
t, ang, pf, y, e, sep, apart = col("year") - 2017.5, np.radians(col("scan_angle_deg")), col("parallax_factor"), col("position_mas"), col("error_mas"), col("star_separation_along_scan_mas"), col("seen_apart") > 0
S, C = np.sin(ang), np.cos(ang)
base = np.stack([S, C, S * t, C * t, pf], 1)
rel = np.stack([S, C, S * t, C * t, S * t * t / 2, C * t * t / 2], 1)

print("1. MOTION OF THE PAIR (mas/yr east, north; star B has half the mass)")
print(f"  Gaia DR4 pair table        {PM_A[0][0]+.5*PM_DIFF[0][0]:.3f}, {PM_A[1][0]+.5*PM_DIFF[1][0]:.3f}")
x, s, z, k = fit(np.hstack([base, rel * (isB - .5)[:, None]])[apart], y[apart], e[apart], .12)
print(f"  my refit, stars seen apart {x[2]:.3f} +- {s[2]:.3f}, {x[3]:.3f} +- {s[3]:.3f}  ({apart.sum()} visits, {np.sum(~k)} dropped, scatter {np.std(z[k]):.2f} sigma)")
b = ~apart & (np.abs(sep) < 75) & (isB == 0)
xb, sb, _, _ = fit(base[b], y[b], e[b], .2)
print(f"  my refit, stars as one dot {xb[2]:.2f} +- {sb[2]:.2f}, {xb[3]:.2f} +- {sb[3]:.2f}  ({b.sum()} visits, not used above)")
q = ~apart & (np.abs(sep) > 20) & (np.abs(sep) < 75)
ratio = (y - base @ x[:5])[q] / (rel @ x[5:])[q]
print(f"  star B gives {.5+np.median(ratio):.3f} +- {1.25*np.std(ratio)/np.sqrt(q.sum()):.3f} of the light")

print("\n2. SAME QUESTION, OLDER PICTURES (chi-square; about 2 is a good match, above 14 is ruled out at 99.9%)")
for name, old in (("SPM4, 1969-2007", SPM4), ("UCAC4", UCAC4)):
    c = lambda m: sum(((o[0] - v) / o[1])**2 for o, v in zip(old, m))
    print(f"  {name:16s} pair {c((x[2], x[3])):5.1f}   star A alone {c((PM_A[0][0], PM_A[1][0])):5.1f}   star B alone {c((PM_A[0][0]+PM_DIFF[0][0], PM_A[1][0]+PM_DIFF[1][0])):5.1f}")

print("\n3. CLOSEST PASS (range holds 95% of draws)")
show("star A taken alone, as in the catalogue", *passes(0, 0))
show("star B taken alone", *passes(1, 0))
show("PAIR, equal masses to 4% (main result)", *passes(.5, .02))
show("pair, other model of the Galaxy", *passes(.5, .02, model="B"))
show("pair, mass share uncertain by 10%", *passes(.5, .05))
show("pair, line-of-sight speed uncertain by 8 km/s", *passes(.5, .02, rv=(-51.8, 8.)))
zero = ((0, 0), (0, 0))
show("pair, my refit of the raw visits", *passes(.5, .02, pm_a=((x[2] - .5 * x[7], s[2]), (x[3] - .5 * x[8], s[3])), pm_diff=((x[7], s[7]), (x[8], s[8]))))
d, tt, _ = encounter(RA, DEC, PLX[0], PM_BARY[0], PM_BARY[1], RV[0])
print(f"  Gaia's own centre-of-mass motion (star B 0.527 of the mass)    {d[0]:.2f} pc in {tt[0]:.2f} Myr")
f = np.linspace(0, 1, 401)
d, _, _ = encounter(RA, DEC, PLX[0], PM_A[0][0] + f * PM_DIFF[0][0], PM_A[1][0] + f * PM_DIFF[1][0], RV[0])
print(f"  the pass stays inside 1 pc for any mass share of star B from {f[d < 1].min():.2f} to {f[d < 1].max():.2f}; the smallest possible is {d.min():.2f} pc")

print("\n4. OTHER NUMBERS")
d0 = 1000 / PLX[0]
print(f"  distance today {d0:.1f} pc = {d0*3.2616:.0f} light-years; separation 286 mas = {.286*d0:.1f} au; brightness V 14.5 now, {14.47-5*np.log10(d0/.85):.1f} at the pass")
