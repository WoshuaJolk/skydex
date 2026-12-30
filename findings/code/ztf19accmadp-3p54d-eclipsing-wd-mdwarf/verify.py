"""Re-measure ZTF19accmadp from the bundled files (standard library only, a few seconds).

1. ZTF: points inside and outside the 49.7-minute eclipse window, and the depth at the flat bottom.
2. ATLAS: difference flux inside and outside eclipse.
3. Gaia DR4 BP/RP mean spectrum: chi-square of the best single M dwarf, of a white dwarf + M4-5 dwarf, and of an
   F-K star + M4-5 dwarf. In the two pairs the second star gives 0.447 +/- 0.03 of the ZTF r light, the share lost in eclipse.
4. The same test on stars of known kind.

Run from the repository root:  python3 -I -B findings/code/<id>/verify.py
"""
import csv
import math
import pathlib
import statistics

T0 = 2459464.7846       # BJD_TDB, mid-eclipse
P = 3.538417            # days
HALF = 24.85            # minutes, half the time from first to last contact
SHARE, SHARE_ERR = 0.447, 0.03
HERE = pathlib.Path(__file__).resolve().parent


def table(name):
    with open(HERE / name, newline="") as f:
        return list(csv.DictReader(f))


def dt_minutes(bjd, phase=0.0):
    x = (bjd - T0) / P - phase
    return (x - round(x)) * P * 1440.0


def weighted(points):
    w = [1 / e ** 2 for _, e in points]
    return sum(v * q for (v, _), q in zip(points, w)) / sum(w), 1 / math.sqrt(sum(w))


def ztf():
    rows = table("ztf_photometry.csv")
    for r in rows:
        r["t"], r["m"], r["e"] = float(r["bjd_tdb"]), float(r["mag"]), float(r["mag_err"])
        r["dt"] = dt_minutes(r["t"])
    normal = {s: statistics.median(r["m"] for r in rows if r["source_id"] == s and abs(r["dt"]) > 60)
              for s in {r["source_id"] for r in rows}}
    for r in rows:
        r["d"] = r["m"] - normal[r["source_id"]]
    inside = [r for r in rows if abs(r["dt"]) <= HALF]
    outside = [r for r in rows if abs(r["dt"]) > HALF]
    print(f"ZTF: {len(rows)} points; {len(inside)} inside the window, on {len({int(r['t'] - 0.2) for r in inside})} nights; "
          f"fainter than normal: {sum(r['d'] > 0 for r in inside)} of {len(inside)}")
    faint = [r for r in outside if r["d"] > 4 * r["e"]]
    near = [min((abs(q["t"] - r["t"]) * 1440, q["d"] / q["e"]) for q in rows if q is not r) for r in faint]
    print(f"     outside: {len(faint)} of {len(outside)} points more than 4 sigma faint; nearest other exposure of each:",
          ", ".join(f"{a:.1f} min away at {b:+.1f} sigma" for a, b in near))
    for band in ("ZTF_r", "ZTF_i", "ZTF_g"):
        flat = [(r["d"], r["e"]) for r in rows if r["band"] == band and abs(r["dt"]) <= 18]
        half = [(r["d"], r["e"]) for r in rows if r["band"] == band and abs(dt_minutes(r["t"], 0.5)) <= 18]
        d, e = weighted(flat)
        s = f"; at phase 0.5: {weighted(half)[0]:+.3f} +/- {weighted(half)[1]:.3f} ({len(half)})" if len(half) > 2 else ""
        n = "  (a lower limit: detections only)" if band == "ZTF_g" else ""
        print(f"     {band} flat-bottom depth {d:.3f} +/- {e:.3f} mag ({len(flat)} points){n}{s}")


def atlas():
    rows = [r for r in table("atlas_photometry.csv") if r["flux_ujy"]]
    for band in sorted({r["band"] for r in rows}):
        v = [(dt_minutes(float(r["bjd_tdb"])), float(r["flux_ujy"]) - float(r["baseline_ujy"])) for r in rows if r["band"] == band]
        a, b = [f for t, f in v if abs(t) <= 15], [f for t, f in v if abs(t) > 60]
        print(f"ATLAS {band}: median difference flux {statistics.median(a) - statistics.median(b):+.1f} uJy in eclipse ({len(a)} points, {len(b)} outside)")


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def spectrum():
    kind = {}
    for r in csv.reader(open(HERE / "gaia_xp_inputs.csv", newline="")):
        kind.setdefault(r[0], []).append(r[1:3] + [float(v) for v in r[3:]] if r[0] != "kind" else r)
    vec = {k: [r[2:] for r in v] for k, v in kind.items() if k != "kind"}
    x, n = vec["spectrum"][0], len(vec["spectrum"][0])
    rp, r_flux = dot(x, vec["map_rp_flux"][0]), dot(x, vec["map_ztf_r_flux"][0])
    # covariance = measured errors + star-to-star scatter of real M dwarfs, scaled to this star's RP flux; Cholesky factor
    v = [[vec["covariance"][i][j] + rp * rp * vec["m_dwarf_scatter"][i][j] for j in range(n)] for i in range(n)]
    low = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1):
            s = v[i][j] - dot(low[i][:j], low[j][:j])
            low[i][j] = math.sqrt(s) if i == j else s / low[j][j]

    def white(a):
        y = []
        for i in range(n):
            y.append((a[i] - dot(low[i][:i], y)) / low[i][i])
        return y

    y = white(x)
    dwarfs = [(float(r[1]), white(r[2:])) for r in kind["m_dwarf"]]
    single = min((dot(y, y) - max(dot(m, y), 0) ** 2 / dot(m, m), c) for c, m in dwarfs)
    print(f"Gaia BP/RP, {n} coefficients: best single M dwarf chi2 {single[0]:.0f} (BP-RP {single[1]:.2f})")
    s2 = (SHARE_ERR * r_flux) ** 2
    for name, label in (("white_dwarf", "white dwarf + M dwarf"), ("fgk_star", "F-K star + M dwarf")):
        best = None
        for r in kind[name]:
            w = white(r[2:])
            for c, m in dwarfs:
                if not 2.645 <= c <= 3.455:
                    continue
                # two amplitudes a (second star) and b (M dwarf), with the share a / (a + b) held near SHARE
                g11 = dot(w, w) + (1 - SHARE) ** 2 / s2
                g22 = dot(m, m) + SHARE ** 2 / s2
                g12 = dot(w, m) - SHARE * (1 - SHARE) / s2
                q1, q2 = dot(w, y), dot(m, y)
                det = g11 * g22 - g12 ** 2
                a, b = (g22 * q1 - g12 * q2) / det, (g11 * q2 - g12 * q1) / det
                if a > 0 and b > 0:
                    chi2 = dot(y, y) - a * q1 - b * q2
                    if best is None or chi2 < best[0]:
                        best = (chi2, a / (a + b), c)
        print(f"     {label}: chi2 {best[0]:.0f} (share of r light {best[1]:.2f}, M dwarf BP-RP {best[2]:.2f})")


def controls():
    rows = table("gaia_xp_controls.csv")
    for k in ("known eclipsing pair", "fake pair, cool white dwarf", "single M dwarf"):
        v = [float(r["chi2_single_m"]) - float(r["chi2_pair"]) for r in rows if r["kind"] == k]
        print(f"Control stars, {k}: the pair fits better for {sum(d > 0 for d in v)} of {len(v)}")
    fit = sorted(float(r["chi2_pair"]) for r in rows if r["kind"] == "fake pair, cool white dwarf")
    fg = sorted(float(r["chi2_fgk_pair"]) - float(r["chi2_pair"]) for r in rows if r["kind"] == "fake pair, F-G star")
    print(f"     fake white dwarf pairs: median chi2 {statistics.median(fit):.0f}, 95th percentile {fit[int(.95 * len(fit))]:.0f}; "
          f"fake F-G star pairs: F-K star minus white dwarf chi2, 99th percentile {fg[int(.99 * len(fg))]:.1f}")


if __name__ == "__main__":
    ztf()
    atlas()
    spectrum()
    controls()
