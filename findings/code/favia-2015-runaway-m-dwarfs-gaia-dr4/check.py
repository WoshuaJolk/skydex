#!/usr/bin/env python3
"""Recompute every number in the entry from listed.csv, control.csv and random.csv (numpy only, under a minute)."""
import csv, pathlib
import numpy as np

HERE = pathlib.Path(__file__).parent
T = np.array([[-0.0548755604, -0.8734370902, -0.4838350155], [0.4941094279, -0.4448296300, 0.7469822445],
              [-0.8676661490, -0.1980763734, 0.4559837762]])          # equatorial to galactic
SUN = (11.1, 12.24 + 250.0, 7.25)          # solar motion plus 250 km/s of rotation, as in the 2015 paper
LIMIT = 400.0


def speed(ra, dec, dist, pmra, pmdec, rv):
    """Speed in the frame of the Galaxy, km/s. dist in pc, proper motions in mas/yr."""
    dist, pmra, pmdec, rv = np.broadcast_arrays(*[np.asarray(x, float) for x in (dist, pmra, pmdec, rv)])
    a, d = np.radians(float(ra)), np.radians(float(dec))
    r = np.array([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)])
    ea = np.array([-np.sin(a), np.cos(a), 0.0])
    ed = np.array([-np.sin(d) * np.cos(a), -np.sin(d) * np.sin(a), np.cos(d)])
    k = 4.74047e-3
    v = rv[..., None] * r + (k * pmra * dist)[..., None] * ea + (k * pmdec * dist)[..., None] * ed
    u = v @ T.T
    return np.sqrt((u[..., 0] + SUN[0]) ** 2 + (u[..., 1] + SUN[1]) ** 2 + (u[..., 2] + SUN[2]) ** 2)


def load(name):
    return list(csv.DictReader(open(HERE / name)))


def dr4(r, rng, n=20000):
    """Speed from Gaia DR4 and its error from random draws of parallax, motion and radial velocity."""
    p, ep = float(r["parallax"]), float(r["parallax_error"])
    best = float(speed(r["ra"], r["dec"], 1000 / p, r["pmra"], r["pmdec"], r["rv_kms"]))
    pp = rng.normal(p, ep, n)
    ok = pp > 0
    v = speed(r["ra"], r["dec"], 1000 / pp[ok], rng.normal(float(r["pmra"]), float(r["pmra_error"]), n)[ok],
              rng.normal(float(r["pmdec"]), float(r["pmdec_error"]), n)[ok],
              rng.normal(float(r["rv_kms"]), float(r.get("e_rv_kms") or 10), n)[ok])
    return best, float(np.std(v))


def usable(r):
    return bool(r["parallax"]) and float(r["ruwe"] or 9) <= 1.4 and float(r["parallax"]) / float(r["parallax_error"]) >= 5


rng = np.random.default_rng(1)
L, C = load("listed.csv"), load("control.csv")
old = [float(speed(r["ra"], r["dec"], r["dist_2015_pc"], r["pmra_2015"], r["pmdec_2015"], r["rv_kms"])) for r in L]
diff = [abs(o / float(r["speed_2015"]) - 1) for o, r in zip(old, L)]
print(f"listed {len(L)}; above 400 km/s with the 2015 numbers {sum(o > LIMIT for o in old)}; "
      f"median difference from the printed speed {np.median(diff):.2%}")
res = [dr4(r, rng) for r in L]
assert all(usable(r) for r in L)
print(f"with DR4: above 400 km/s {sum(b > LIMIT for b, e in res)}, above by 2 errors {sum(b - 2 * e > LIMIT for b, e in res)}, "
      f"below by 2 errors {sum(b + 2 * e < LIMIT for b, e in res)}")
dist_only, pm_only, ratio = [], [], []
for r, (b, e) in zip(L, res):
    d = 1000 / float(r["parallax"])
    ratio.append(d / float(r["dist_2015_pc"]))
    nd = float(speed(r["ra"], r["dec"], d, r["pmra_2015"], r["pmdec_2015"], r["rv_kms"]))
    np_ = float(speed(r["ra"], r["dec"], r["dist_2015_pc"], r["pmra"], r["pmdec"], r["rv_kms"]))
    if b < LIMIT:
        (dist_only if nd < LIMIT else pm_only).append(r["rdm"])
    else:
        print(f"  still above: RdM {r['rdm']} at {b:.0f} +- {e:.0f} km/s")
    print(f"  RdM {r['rdm']:>2} 2015 {float(r['speed_2015']):4.0f}  DR4 {b:4.0f} +- {e:2.0f}  new distance only {nd:4.0f}  new motion only {np_:4.0f}  distance {d:4.0f} pc")
print(f"fell below: {len(dist_only)} from the distance alone, {len(pm_only)} only with the new proper motion (RdM {', '.join(pm_only)})")
print(f"Gaia distance over 2015 distance: median {np.median(ratio):.2f}, range {min(ratio):.2f} to {max(ratio):.2f}")
print(f"DR4 speeds: median {np.median([b for b, e in res]):.0f}, highest {max(b for b, e in res):.0f} km/s; "
      f"largest RUWE {max(float(r['ruwe']) for r in L):.2f}")
d3 = [float(speed(r["ra"], r["dec"], 1000 / float(r["dr3_parallax"]), r["dr3_pmra"], r["dr3_pmdec"], r["rv_kms"])) for r in L]
print(f"with DR3: above 400 km/s {sum(v > LIMIT for v in d3)}")
cres = [dr4(r, rng, 5000) for r in C if usable(r)]
cold = [float(speed(r["ra"], r["dec"], r["dist_2011_pc"], r["pmra_2011"], r["pmdec_2011"], r["rv_kms"])) for r in C]
print(f"comparison stars (same numerical cut, not listed) {len(C)}, all above 400 with catalogue numbers: {all(v > LIMIT for v in cold)}; "
      f"usable in DR4 {len(cres)}; above 400 {sum(b > LIMIT for b, e in cres)}, above by 2 errors {sum(b - 2 * e > LIMIT for b, e in cres)}")
# added by the second test: how well the catalogue distances do for stars not chosen by speed
q = [r for r in load("random.csv") if usable(r)]
g = np.array([1000 / float(r["parallax"]) for r in q])
rat = g / np.array([float(r["dist_2011_pc"]) for r in q])
lo, mid, hi = np.percentile(np.log(rat), [16, 50, 84])
print(f"random M dwarfs, same quality cut, not chosen by speed {len(load('random.csv'))}; usable {len(q)}; "
      f"Gaia over catalogue distance: median {np.exp(mid):.2f}, scatter {(hi - lo) / 2:.0%}")
# model: give each random star its DR4 speed, redraw the distance with 26 per cent scatter and no bias, pick above 400 km/s
near = [(r, d) for r, d in zip(q, g) if float(r["zeta"]) > 0.825]
kept, true = [], []
for r, d in near:
    k = np.exp(rng.normal(0, 0.26, 4000))
    v = speed(r["ra"], r["dec"], d * k, r["pmra"], r["pmdec"], r["rv_kms"])
    pick = (v > LIMIT) & (d * k < 1000)
    kept += list(1 / k[pick]); true += [float(speed(r["ra"], r["dec"], d, r["pmra"], r["pmdec"], r["rv_kms"]))] * int(pick.sum())
print(f"model of the selection ({len(near)} random stars of normal metallicity): picked stars have a true distance of {np.median(kept):.2f} of the estimate (median); "
      f"{np.mean(np.array(true) < LIMIT):.0%} of them are below 400")
print("listed speed minus its own error below 400 km/s: %d of 20" % sum(float(r["speed_2015"]) - float(r["e_speed_2015"]) < LIMIT for r in L))
with open(HERE / "chart.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["speed_2015", "speed_dr4", "limit"])
    for r, (b, e) in sorted(zip(L, res), key=lambda x: float(x[0]["speed_2015"])):
        w.writerow([r["speed_2015"], f"{b:.1f}", 400])
