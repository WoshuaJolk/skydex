#!/usr/bin/env python3
"""Gaia distances and paths of the three proposed M2 escapees (Zhang et al. 2026).

Python standard library only; reads the CSV files next to it. About 10 s.
1. Parallax offset measured on M2's own bright stars (known distance).
2. How far each star's parallax is from the distance at which its path meets M2,
   with random errors only and with SKY added for offsets that vary over the sky.
3. Share of random draws whose straight-line path passes within the tidal radius.
4. The same distance test with Gaia DR3, with and without the Gaia team's correction.
"""
import csv, math, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
K = 4.740470446          # km/s per (mas/yr * kpc)
KMS_TO_KPC_MYR = 1.0227121650e-3
# M2, Baumgardt & Hilker (2018) values as used by Zhang et al. (2026)
M2 = dict(ra=323.36258, dec=-0.82325, d=11.69, ed=0.11, pmra=3.445, pmdec=-2.177, epm=0.025, rv=-3.78, erv=0.30)
R_TIDAL = 0.1108         # kpc
DRAWS = 100000
SKY = 0.008              # mas, size of sky-dependent parallax errors in DR4 (documentation, Table 4.9)


def rows(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def axes(ra, dec):
    a, d = math.radians(ra), math.radians(dec)
    return ((math.cos(d) * math.cos(a), math.cos(d) * math.sin(a), math.sin(d)),
            (-math.sin(a), math.cos(a), 0.0),
            (-math.sin(d) * math.cos(a), -math.sin(d) * math.sin(a), math.cos(d)))


def closest(ax, d, pa, pd, rv, bx, D, Pa, Pd, RV):
    """Closest past separation (kpc) and time (Myr) for straight-line motion, last 100 Myr."""
    x2 = v2 = xv = 0.0
    for i in range(3):
        x = d * ax[0][i] - D * bx[0][i]
        v = (rv * ax[0][i] + K * d * (pa * ax[1][i] + pd * ax[2][i])
             - RV * bx[0][i] - K * D * (Pa * bx[1][i] + Pd * bx[2][i])) * KMS_TO_KPC_MYR
        x2 += x * x; v2 += v * v; xv += x * v
    t = min(max(xv / v2, 0.0), 100.0)
    return math.sqrt(max(x2 - 2 * t * xv + t * t * v2, 0.0)), t


def cholesky3(c):
    a = math.sqrt(c[0][0]); b = c[1][0] / a; d = c[2][0] / a
    e = math.sqrt(c[1][1] - b * b); f = (c[2][1] - d * b) / e
    return a, b, e, d, f, math.sqrt(c[2][2] - d * d - f * f)


def main():
    rng = random.Random(7089)
    stars = rows("m2_member_parallaxes.csv")
    w = [1 / (float(s["parallax_error"]) ** 2 + 0.01 ** 2) for s in stars]
    mean = sum(a * float(s["parallax"]) for a, s in zip(w, stars)) / sum(w)
    offset, eoff = mean - 1 / M2["d"], math.hypot(sum(w) ** -0.5, M2["ed"] / M2["d"] ** 2)
    table = sum(float(s["tentative_parallax_bias"]) for s in stars) / len(stars)
    print(f"M2 stars: {len(stars)}; parallax offset {offset:+.4f} +/- {eoff:.4f} mas (Gaia table: {table:+.4f})")
    bx = axes(M2["ra"], M2["dec"])
    summary = []
    for s in rows("three_stars_dr4.csv"):
        v = {k: float(x) for k, x in s.items() if k not in ("name", "source_id")}
        ax = axes(v["ra"], v["dec"])
        true = v["parallax"] - offset
        err = math.hypot(v["parallax_error"], eoff)
        scan = min((closest(ax, d / 1000, v["pmra"], v["pmdec"], v["radial_velocity"],
                            bx, M2["d"], M2["pmra"], M2["pmdec"], M2["rv"])[0], d / 1000) for d in range(5000, 16001, 5))
        need = 1 / v["published_distance_kpc"]
        e = [v["parallax_error"], v["pmra_error"], v["pmdec_error"]]
        r = [[1, 0, 0], [v["parallax_pmra_corr"], 1, 0], [v["parallax_pmdec_corr"], v["pmra_pmdec_corr"], 1]]
        a, b, c, d_, f, g = cholesky3([[r[i][j] * e[i] * e[j] for j in range(3)] for i in range(3)])
        for label, off in (("no correction", 0.0), ("Gaia table", v["tentative_parallax_bias"]), ("M2 stars", offset)):
            hit = 0; best = 1e9; n = 0; misses = []
            for _ in range(DRAWS):
                z1, z2, z3 = rng.gauss(0, 1), rng.gauss(0, 1), rng.gauss(0, 1)
                p = v["parallax"] - off + a * z1
                if p < 0.02:
                    continue
                n += 1
                m, _t = closest(ax, 1 / p, v["pmra"] + b * z1 + c * z2, v["pmdec"] + d_ * z1 + f * z2 + g * z3,
                                rng.gauss(v["radial_velocity"], v["radial_velocity_error"]), bx,
                                rng.gauss(M2["d"], M2["ed"]), rng.gauss(M2["pmra"], M2["epm"]),
                                rng.gauss(M2["pmdec"], M2["epm"]), rng.gauss(M2["rv"], M2["erv"]))
                hit += m < R_TIDAL; best = min(best, m); misses.append(m)
            print(f"  {s['name']:6s} {label:14s} within tidal radius: {100 * hit / n:7.3f}%  closest draw {1000 * best:6.0f} pc, median miss {sorted(misses)[n // 2]:.2f} kpc")
        summary.append((s["name"], true, err, 1 / scan[1], v))
        print(f"  {s['name']:6s} distance {1 / true:.2f} kpc ({1 / (true + err):.1f} to {1 / (true - err):.1f}); path passes nearest M2 ({1000 * scan[0]:.0f} pc) if at {scan[1]:.2f} kpc: "
              f"{(true - 1 / scan[1]) / err:+.1f} sigma; at the published {v['published_distance_kpc']:.2f} kpc: {(true - need) / err:+.1f} sigma")
    print(f"\nSigma from the needed distance (positive = too near); 'sky' adds {SKY} mas to the error")
    dr3 = {r["name"]: {k: float(r[k]) for k in ("parallax", "parallax_error", "zero_point")} for r in rows("three_stars_dr3.csv")}
    for name, true, err, need, v in summary:
        o = dr3[name]
        print(f"  {name:6s} DR4 {(true - need) / err:+.1f}, with sky {(true - need) / math.hypot(err, SKY):+.1f}; "
              f"DR4 uncorrected {(v['parallax'] - need) / v['parallax_error']:+.1f}; "
              f"DR3 uncorrected {(o['parallax'] - need) / o['parallax_error']:+.1f}, "
              f"DR3 corrected {(o['parallax'] - o['zero_point'] - need) / o['parallax_error']:+.1f}; "              + (f"offset that would bring it within 2 sigma: {v['parallax'] - need - 2 * v['parallax_error']:+.3f} mas" if name != "B" else "agrees"))
    fields = 20; matches = 3
    print(f"Chance of at least one match as good as star B in one field: {100 * (1 - math.exp(-matches / fields)):.0f}%")


if __name__ == "__main__":
    main()
