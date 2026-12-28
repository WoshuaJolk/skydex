"""Offline numerical audit of measured motions, individual spectra and model comparisons.
Run with Python 3.10+ from any directory. The other scripts evaluate full likelihoods.
"""

import csv
import hashlib
import itertools
import json
import math
from pathlib import Path
import statistics as st

ROOT = Path(__file__).resolve().parent


def tables(name):
    path = ROOT / (name + ".csv")
    if path.exists():
        with path.open(encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))
    rows = json.loads((ROOT / "auxiliary.json").read_text())[name]
    return list(csv.DictReader(rows))


def numbers(row, names):
    return tuple(float(row[name]) for name in names.split())


def close(a, b, tol=1.0e-5):
    if abs(a - b) > tol or not math.isfinite(a + b):
        raise AssertionError((a, b, tol))


def check_files():
    manifest = json.loads((ROOT / "receipts.json").read_text())
    for name, digest in manifest.items():
        if hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != digest:
            raise ValueError("Check file " + name)
    print("Verified", len(manifest), "analysis files")


def dot(a, b):
    return math.fsum(i * j for i, j in zip(a, b))


def cross(a, b):
    return [
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    ]


def unit(ra, dec):
    a, b = map(math.radians, (ra, dec))
    return (math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b))


def sightline(row):
    return unit(*numbers(row, "ra dec"))


def tangent(row, cols="pmra pmdec"):
    a, b = numbers(row, "ra dec")
    u, v = numbers(row, cols)
    return [u * i + v * j for i, j in zip(unit(a + 90, 0), unit(a, b + 90))]


def separation(s, t):
    n, m = sightline(s), sightline(t)
    return (
        math.degrees(math.atan2(math.sqrt(dot(cross(n, m), cross(n, m))), dot(n, m)))
        * 60
    )


def position_angle(c, a, cols):
    n, m = sightline(c), sightline(a)
    w, v = tangent(c, cols), tangent(a, cols)
    # Parallel transport from a to c along their short great circle.
    p = [i - dot(v, n) * (j + k) / (1 + dot(n, m)) for i, j, k in zip(v, n, m)]
    return math.degrees(math.atan2(dot(cross(p, w), n), dot(w, p)))


def angle_variance(s):
    u, v, r, t, rho = numbers(s, "pmra pmdec pmra_error pmdec_error pmra_pmdec_corr")
    return (u * u * t * t + v * v * r * r - 2 * u * v * r * t * rho) / (
        u * u + v * v
    ) ** 2


def quantile(x, p):
    q = sorted(x)
    k = p * (len(q) - 1)
    i = int(k)
    return q[i] + (k - i) * (q[min(len(q) - 1, i + 1)] - q[i])


def spectroscopic_checks():
    star = {z["tag"]: z for z in tables("stars")}
    old = tables("legacy")
    census = {row["source_id"]: row for row in tables("census")}
    for row in old:
        c = census[row["source_id"]]
        assert c["nearest_dr3"] == row["dr3_id"] and float(c["arcsec"]) < 1
        close(float(c["Vr"]), float(row["rv3"]), 1.0e-5)
        close(float(c["Vr_err"]), float(row["e3"]), 1.0e-5)
    other = [float(item["arcsec"]) for item in census.values() if not item["Vr"]]
    assert len(other) == 5 and min(other) > 130
    print(
        f"Shared historical values in stream compilation {len(old)}, minimum separation of five other tests {min(other):.1f} arcsec"
    )
    s, t = star["original_C"], star["original_A"]
    sep = separation(s, t)
    eq = min(itertools.combinations(old, 2), key=lambda pair: separation(*pair))
    assert {a["source_id"] for a in eq} == {a["source_id"] for a in (s, t)}
    angle = position_angle(s, t, "pmra pmdec")
    error = math.degrees(math.sqrt(sum(angle_variance(z) for z in (s, t))))
    print(
        f"Closest pair among {len(old)} historical velocities, {sep:.3f} arcmin apart"
    )
    print(
        f'Direction difference {angle:.3f} ± {error:.3f} deg (DR4), {position_angle(s,t,"a3 d3"):.2f} deg (DR3)'
    )
    close(sep, 2.968, 0.001)
    close(angle, 5.761, 0.001)
    for group in ["original", "extra"]:
        c, a = star[group + "_C"], star[group + "_A"]
        measured = float(c["rv"]) - float(a["rv"])
        sigma = math.hypot(float(c["erv"]), float(a["erv"]))
        predicted = float(c["prediction"]) - float(a["prediction"])
        print(
            f"{group.capitalize()} C−A, predicted {predicted:+.2f}, measured {measured:+.2f} ± {sigma:.2f} km/s"
        )
        close(predicted, 37.5084 if group == "original" else 53.5651, 0.001)
        close(measured, 42.59 if group == "original" else 71.85, 0.001)
        if group == "original":
            print(
                f"Common velocity would require ≥{abs(measured)/(2*math.sin(math.radians(sep/60)/2)):,.0f} km/s for this radial difference"
            )
    sdss = tables("sdss")
    ctrl = [r for r in sdss if r["known"] == "False" and r["new"] == "False"]
    assert len(sdss) == 69 and len(ctrl) == 65
    for z in ("extra_C", "extra_A"):
        r = star[z]
        c = next(x for x in sdss if x["source_id"] == r["source_id"])
        close(float(r["rv"]), float(c["radVel"]), 0.005)
        assert max(numbers(r, "w0 w1 w2")) > 0.7
        close(min(numbers(c, "q0 q1 q2")), float(c["qmin"]))
        p = float(r["prediction"])
        n = sum(abs(float(u["radVel"]) - p) < 50 for u in ctrl)
        print(
            f"{z}  SDSS {int(float(c['plate']))}–{int(float(c['mjd']))}–{int(float(c['fiber']))}, [Fe/H] {float(c['FeH']):.2f}, {n}/65 controls within 50 km/s of forecast"
        )
    q = next(
        r
        for r in tables("wings_test")
        if r["survey"] == "sspp" and r["candidate"] == "True"
    )
    x, p, v, e = numbers(q, "x fit_pred rv err")
    print(
        f"Northern miss at x={x:.2f} deg, predicted {p:+.2f}, measured {v:+.2f} ± {e:.2f} km/s"
    )
    close(v - p, -114.45, 0.01)
    # Joint membership weights and proper-motion-only assignments are different tests.
    for z in ["original_C", "original_A", "nearby_C", "extra_C", "extra_A"]:
        row = star[z]
        close(float(row["pred" + row["branch"]]), float(row["prediction"]))
    extra = star["extra_A"]
    print(
        "Alternative nearest-motion-only velocity for extra A",
        round(float(extra["pred1"]), 2),
    )
    b = tables("block_boot")
    assert len(b) == 240
    for key in ["delta1", "delta2"]:
        w = [float(s[key]) for s in b]
        print(
            key,
            "omitting legacy and survey counterparts, sky bootstrap 2.5%, median, 97.5%",
            [round(quantile(w, p), 2) for p in [0.025, 0.5, 0.975]],
        )
    cf = sum(float(q["wc"]) > 0.70 and float(q["wa"]) > 0.70 for q in b)
    print("Both extra targets above 0.7 in", cf, "of", len(b), "refits")


def bins(rows, offset=0):
    subset = [w for w in rows if abs(float(w["wperp"]) - offset) < 0.22]
    return [
        sum(abs(float(r["wpar"]) - c) < 0.2 for r in subset)
        for c in [-0.5, 0.0, 0.5, 1.0, 1.5]
    ]


def poisson_tail(a, v, c, delta):
    # P[min(A,C)−V >= delta] at fixed independent Poisson rates.
    def masses(lam):
        q = [math.exp(-lam)]
        for k in range(1, 180):
            q.append(q[-1] * lam / k)
        return q

    l, m, r = map(masses, (a, v, c))
    return math.fsum(
        p * math.fsum(l[i + delta :]) * math.fsum(r[i + delta :])
        for i, p in enumerate(m)
    )


def aperture_checks():
    q = tables("aperture")
    x = [
        r
        for r in q
        if abs(float(r["wpar"]) - 0.5) < 1.5 and abs(float(r["wperp"])) < 1.0
    ]
    assert len(q) == 1109 and len(x) == 133
    # Recompute the horizontal and transverse coordinates using the outside-aperture fit.
    models = json.loads((ROOT / "models.json").read_text())

    def project(p, x, y):
        dy = y - dot(p[3:6], (1, x, x * x))
        return (
            dot(p[7:10], (1, x, x * x)) + p[13] * dy,
            dot(p[10:13], (1, x, x * x)) + p[14] * dy,
        )

    for r in q:
        l, b, u, v = numbers(r, "x y dx dy")
        a, d = project(models["axes"][0], l / 10, b)
        c, e = project(models["axes"][2], l / 10, b)
        h = math.hypot(c - a, e - d)
        close(((u - a) * (c - a) + (v - d) * (e - d)) / (h * h), float(r["wpar"]))
        close(((v - d) * (c - a) - (u - a) * (e - d)) / h, float(r["wperp"]))
    z = bins(q)
    print(
        f'Aperture count sequence {z}, excluding SDSS {bins([w for w in q if w["sdss"]=="0"])}'
    )
    assert z == [2, 20, 4, 17, 4]
    _, a, v, c, _ = z
    delta = min(a, c) - v
    controls = [bins(q, k * 0.45)[1:4] for k in range(-4, 5) if k]
    for row in tables("local_poisson"):
        if row["foreground"] != "sideband":
            continue
        rates = numbers(row, "A V C")
        tail = poisson_tail(*rates, delta)
        close(tail, float(row["tail"]), 1.0e-10)
        signal = numbers(row, "sig_A sig_V sig_C")
        emp = st.mean(
            poisson_tail(*[s + v for s, v in zip(signal, fg)], delta) for fg in controls
        )
        print(
            row["k"],
            row["model"],
            "expected A, middle, C",
            [round(v, 2) for v in rates],
            f"fixed tail {tail:.3g}, shifted {emp:.3g}",
        )


def paired(data, col, xkey="x", ykey="y"):
    cells = {}
    long = {}
    for row in data:
        x, y = numbers(row, xkey + " " + ykey)
        i = int((x + 10) / 2)
        j = int((y + 3.5) / 1.75)
        v = float(row[col])
        cells[i, j] = cells.get((i, j), 0) + v
        long[i] = long.get(i, 0) + v

    def se(d):
        return math.sqrt(len(d)) * st.stdev(d.values())

    return math.fsum(long.values()), se(cells), se(long)


def validation():
    odd = {r["source_id"]: r for r in tables("odd") if abs(float(r["dy"])) < 1.6}
    even = [r for r in tables("even") if abs(float(r["dy"])) < 1.6]
    assert (len(even), len(odd)) == (1783, 1730)
    metrics = tables("scores")
    assert set(odd) == {r["source_id"] for r in metrics}
    for row in metrics:
        row.update(odd[row["source_id"]])
    for item in tables("predictive"):
        key = item["alternative"] + "_" + item["reference"]
        vals = paired(metrics, key)
        for a, b in zip(vals, numbers(item, "log_gain sky_se longitude_se")):
            close(a, b, 0.00002)
        if key in ("free_orbit", "3_smooth", "3_step"):
            print(
                key,
                "odd-star log gain, cell SE, longitude SE",
                [round(t, 3) for t in vals],
            )
    h = tables("reserve_scores3")
    for r in h:
        r["gain"] = float(r["three"]) - float(r["two"])
    print(
        "Faint extension",
        len(h),
        "stars, 3 vs 2 components",
        [round(k, 3) for k in paired(h, "gain")],
    )
    g = tables("rvs_members")

    def contrast(key):
        return st.median(
            float(v[key]) for v in g if abs(float(v["x"])) <= 4.5 and v["label"] == "L"
        ) - st.median(
            float(v[key]) for v in g if abs(float(v["x"])) <= 4.5 and v["label"] == "U"
        )

    print(
        "Gaia positional test, lower minus upper, expected and measured km/s",
        round(contrast("pred_resid"), 2),
        round(contrast("obs_resid"), 2),
    )


def bright():
    d = tables("bright_rvs")
    n = tables("lum_candidates")
    assert len(n) == 35 and len(d) == 323

    def use(r):
        if not r["rv_single_outlier_probability"]:
            return False
        snr, p, transits, e = numbers(
            r, "rv_expected_sig_to_noise rv_single_outlier_probability rv_nb_transits e"
        )
        return (
            snr > 3
            and p < 0.2
            and r["rv_assumed_sb2"] == "False"
            and transits >= 3
            and 0 < e < 10
        )

    def passes(r):
        q, s, p = numbers(r, "bestq bests bestdist")
        return q < 3.25 and abs(s) < 2.5 and p < 0.46

    def new(r):
        return all(r[k] == "False" for k in ["known", "sspp", "used", "tagged"])

    for row in d:
        assert (row["q"] == "True") == use(row)
        assert (row["keep"] == "True") == passes(row)
        assert (row["new"] == "True") == new(row)
    pre = {r["source_id"]: r for r in n if r["matched"] == "True"}
    ok = [r for r in d if use(r)]
    sub = [r for r in d if new(r) and passes(r)]
    assert {r["source_id"] for r in sub} == set(pre)
    quality = [r for r in sub if use(r)]
    assert len(ok) == 186 and len(sub) == 2 and len(quality) == 1
    g = quality[0]
    assert g["source_id"] == "3545978983024102528"
    print(
        "Extended Gaia RVS check,",
        len(ok),
        "quality,",
        sum(new(r) for r in ok),
        "after exclusions",
    )
    for r in sub:
        f = pre[r["source_id"]]
        p, v, e = numbers(r, "pred rv e")
        close(p, float(f["pred"]), 0.0001)
        print(
            f"Gaia DR4 {r['source_id']}, passes quality {use(r)}, predicted {p:+.2f}, measured {v:+.2f} ± {e:.2f} km/s"
        )
    close(float(g["rv"]), max(float(r["rv"]) for r in ok))
    e = next(x for x in tables("luminous_measured") if x["source_id"] == g["source_id"])
    offset, track, velocity = numbers(e, "psi track rv")
    print(
        f"Offset from Ylgr at this longitude {offset:+.3f} deg and {velocity-track:+.2f} km/s"
    )
    close(offset, -2.669, 0.001)
    v = next(
        x
        for x in tables("omit")
        if x["region"] == "giant" and float(x["radius"]) == 2.0
    )
    print(
        "After omitting historical and SDSS targets and a two-degree disk,",
        round(float(v["vgiant"]), 2),
        "km/s",
    )
    a = [
        r
        for r in tables("bridge")
        if r["scope"] == "all"
        and r["test"] == "omit"
        and r["first"] == "3"
        and r["second"] == "step"
    ]
    print(
        "Omitted longitude band, log score gains over step under three choices of limits",
        [round(float(r["gain"]), 2) for r in a],
    )
    for m in tables("six_models"):
        if m["j"] != "22":
            continue
        rows = [
            r
            for r in tables("six_stars")
            if r["j"] == m["j"] and r["phase"] == m["phase"]
        ]
        q = [numbers(x, "X0 Y0 Z0 VX0 VY0 VZ0") for x in rows]
        center = [st.mean(c) for c in zip(*q)]
        r = max(math.dist(p[:3], center[:3]) for p in q)
        v = max(math.dist(p[3:], center[3:]) for p in q)
        close(r, float(m["maxr"]))
        close(v, float(m["maxv"]))
        print(
            f"Six-star model 22, {m['phase']} fit, max radii {r*1000:.1f} pc and {v:.2f} km/s"
        )

    far = tables("outer_rvs")
    pre = {r["source_id"]: r for r in tables("far_rvs")}
    assert len(far) == 129 and sum(use(r) for r in far) == 73
    sel = [r for r in far if passes(r)]
    assert len(sel) == 1 and not use(sel[0])
    h = sel[0]
    x = pre[h["source_id"]]
    p, v, e = numbers(h, "pred rv e")
    close(p, float(x["pred"]))
    close(v - p, 17.81194, 0.001)
    print(
        f"Exterior low S/N candidate {h['source_id']}, {p:+.2f} predicted and {v:+.2f} ± {e:.2f} km/s, fails quality"
    )


def orbit_tilt():
    """Independent scalar calculation using ICRS coordinates and case 0."""
    model = json.loads((ROOT / "models.json").read_text())
    icrs = model["frame_icrs"]
    gal = model["frame_galactic"]
    case = next(x for x in tables("release_check") if x["j"] == "0")
    origin = [-float(case["R0"]), 0.0, 0.021]
    sun = [11.1, float(case["Vsun"]), 7.25]

    def rotate(vec):
        local = [dot(row, vec) for row in icrs]
        return [dot(col, local) for col in zip(*gal)]

    def coefficients(x):
        n = rotate(sightline(x))
        t = [4.74047046 * i for i in rotate(tangent(x))]
        v = [float(x["rv"]) * a + b for a, b in zip(n, sun)]
        b = [i + j for i, j in zip(cross(origin, t), cross(n, v))]
        return list(zip(cross(origin, v), b, cross(n, t)))

    def poles(q, d):
        return [x + d * (y + d * z) for x, y, z in q]

    stars = {r["tag"]: r for r in tables("stars")}
    c = coefficients(stars["original_C"])
    a = coefficients(stars["original_A"])
    result = []
    for i in range(1601):
        dc = 5.0 + 0.005 * i
        pc = poles(c, dc)
        w, u, v = a[2]
        da = (math.sqrt(u * u - 4 * v * (w - pc[2])) - u) / (2 * v)
        if not 5.0 <= da <= 13.0:
            continue
        pa = poles(a, da)
        close(pc[2], pa[2])
        k = cross(pc, pa)
        result.append(math.degrees(math.atan2(math.sqrt(dot(k, k)), dot(pc, pa))))
    print(
        f"Minimum pole angle on the 5–13 kpc grid with equal axial angular momentum, {min(result):.2f} deg"
    )
    close(min(result), 10.01, 0.012)


def packets():
    for check in tables("release_check"):
        j = check["j"]
        z = [
            numbers(x, "X0 Y0 Z0 VX0 VY0 VZ0")
            for x in tables("release_states")
            if x["j"] == j
        ]
        center = [st.mean(c) for c in zip(*z)]
        r = max(math.dist(p[:3], center[:3]) for p in z)
        v = max(math.dist(p[3:], center[3:]) for p in z)
        close(r, float(check["drmax"]))
        close(v, float(check["dvmax"]))
        print(
            f"Model {j}, maximum fitted initial separation from centroid {r*1000:.1f} pc and {v:.2f} km/s"
        )
    row = next(
        x
        for x in tables("forward_counts")
        if x["j"] == "22" and x["shape"] == "gaussian"
    )
    z = numbers(row, "fracA fracV fracC")
    print(
        "Model 22 forward Gaussian release among the three bins",
        [round(v / sum(z), 3) for v in z],
        "observed",
        [round(v / 41, 3) for v in (20, 4, 17)],
    )


def gravities():
    d = tables("gravity")
    m = [r for r in d if r["tag"] == "M3"]
    assert len(m) == 56
    intervals = [(-4, 1.5), (1.5, 3.5), (3.5, 6.0)]
    v = []
    for lo, hi in intervals:
        z = [
            float(q["logg"]) - float(q["logg_fit"])
            for q in m
            if lo < float(q["Mr"]) <= hi
        ]
        v.append(round(st.median(z), 3))
    assert v == [-0.217, -0.206, -0.805]
    print("Sloan minus model log g, M3 medians in dex", v)


def encounters():
    g = {z["name"]: z for z in tables("clusters")}
    runs = tables("passages")
    assert len(g) == 147 and len(runs) == 1752
    real = []
    controls = []
    for p in runs:
        b, v, k = numbers(p, "b v imp")
        if k:
            z = g[p["gc"]]
            mv, angle, d = numbers(z, "Mv r_h D")
            mass = 2.0 * 10 ** ((4.83 - mv) / 2.5)
            if p["trial"] == "0":
                a = d * math.radians(angle / 60)
                close(k, 2 * 4.30091727e-6 * mass * b / ((b * b + a * a) * v), 1.0e-6)
        (real if p["angle_index"] == "0" else controls).append(k)
    assert len(real) == 219 and len(controls) == 1533
    print(
        f"Direct cluster kick maxima in km/s, median {st.median(real):.3f}, largest {max(real):.3f}, rotated maximum {max(controls):.3f}"
    )
    close(max(real), 0.839, 0.001)
    close(max(controls), 0.965, 0.001)


def sloan_profiles():
    # Pixel-based model summaries. The 0 row is the fit to all exposures.
    records = tables("sloan_pixels")
    fits = {(r["star"], r["model"], r["method"], int(r["mjd"])): r for r in records}
    assert len(fits) == len(records)

    def pair(model="profiles", part="All", mjd=0):
        a, c = [fits[tag, model, part, mjd] for tag in ("A", "C")]
        assert a["n"] == c["n"]
        return float(c["v"]) - float(a["v"]), math.hypot(float(c["e"]), float(a["e"]))

    for model, reference in [("profiles", 43.3), ("templates", 47.2)]:
        v, e = pair(model)
        close(v, reference, 0.06)
        nightly = [pair(model, "All", d) for d in (54565, 54568, 54569)]
        assert all(d > 0 for d, ee in nightly)
        print(
            "C minus A from Sloan",
            model,
            "all %.1f +/- %.1f, by night" % (v, e),
            [tuple(round(x, 1) for x in t) for t in nightly],
        )
        controls = [
            float(d["v"]) - float(d["v_e"])
            for d in records
            if d["model"] == model
            and d["method"] == "All"
            and d["mjd"] == "0"
            and d["star"].isdigit()
        ]
        assert len(controls) == 24
        print(
            "Control offsets to ELODIE + 7.3 (median and sample SD)",
            round(st.median(controls), 2),
            round(st.stdev(controls), 2),
        )
    for name in ("H", "Blue", "Red"):
        print("Sloan", name, "contrast %.1f +/- %.1f" % pair(part=name))
    assert (
        fits["A", "profiles", "All", 0]["n"],
        fits["C", "profiles", "All", 0]["n"],
    ) == ("6", "6")


def measured_gaia():
    ap = {r["source_id"]: r for r in tables("gaia_parameters")}
    assert len(ap) == 85
    u = ap["3545978983024102528"]
    t, g, h, d, v, e, n = numbers(
        u,
        "teff logg mh distance_gspphot radial_velocity_dr3 radial_velocity_error_dr3 rv_nb_transits_dr3",
    )
    assert g < 2.8 and h < -1 and n == 20
    close(d / 1000, 8.957, 0.0005)
    close(v, 356.409, 0.001)
    print(
        "Bright source",
        round(t),
        "K, log g %.2f, [M/H] %.2f, GSP-Phot %.3f kpc" % (g, h, d / 1000.0),
    )
    print(
        "Earlier Gaia DR3 velocity %.2f +/- %.2f from %d overlapping transits"
        % (v, e, n)
    )


def desi_surveys():
    desi = {r["source_id"]: r for r in tables("desi")}
    assert len(desi) == 977 and len({r["targetid"] for r in desi.values()}) == 977
    lock = {
        r["source_id"]: r for r in tables("wing_candidates") if r["survey"] == "desi"
    }
    tests = tables("desi_tests")
    assert len(tests) == 1958 and set(desi) == {r["source_id"] for r in tests}
    assert len({(r["source_id"], r["offset"], r["angle_index"]) for r in tests}) == len(
        tests
    )
    orig = {k: [] for k in ("first", "historical")}
    controls = {k: {} for k in ("eligible", "loose")}
    for r in tests:
        sid = r["source_id"]
        s = desi[sid]
        assert s["zcat_primary"] == "t" and s["success"] == "1" and s["rvs_warn"] == "0"
        pred, ref, arm, q, eta, res, g = numbers(
            r, "fit_pred fit_ref arm fit_q fit_eta fit_r offset"
        )
        x, v, err, z, ez, sn = numbers(s, "x vrad vrad_err feh feh_err sn_r")
        pass_quality = sn >= 5 and 0 < err < 20
        a, b = abs(v - pred), abs(v - ref)
        hit = a < 35 and z < -1.2
        if sid in lock:
            w = lock[sid]
            close(float(w["fit_pred"]), pred)
            close(float(w["fit_ref"]), ref)
            assert float(w["prob"]) > 0.7 and float(w["arm"]) == arm
            assert r["sample"] == ("historical" if w["legacy"] == "True" else "first")
            orig[r["sample"]].append(
                (pass_quality, a, b, hit, int(arm), sn >= 3 and 0 < err < 10)
            )
            continue
        assert r["sample"] in ("second", "control") and pass_quality
        correction = (
            -45
            if arm == 1
            else -25 if arm == 2 and x <= -11 else -16 if arm == 0 and x < -14 else 0
        )
        c = abs(v - pred - correction)
        ok = c < 35 and z < -1.2
        tighter = c < 25 and ez < 0.45 and (z < -2.2 if arm == 1 else -2.4 < z < -1.2)
        gap = float(r["gap"])
        trial = (g, int(r["angle_index"]))
        for label, keep in [
            ("eligible", q < 3 and res < 0.35 and abs(eta) < 2.5),
            ("loose", q < 4 and res < 0.60 and abs(eta) < 3 and gap > 2),
        ]:
            assert keep == (r[label] == "True")
            if keep:
                controls[label].setdefault(trial, []).append(
                    (hit, ok, tighter, int(arm), a, b)
                )
    for label, rows in orig.items():
        t = [r for r in rows if r[0]]
        a = st.median(r[1] for r in t)
        b = st.median(r[2] for r in t)
        w = sum(r[1] < r[2] for r in t)
        h = sum(r[3] for r in t)
        assert (len(rows), len(t), h, w) == (
            (19, 17, 7, 7) if label == "first" else (10, 10, 10, 6)
        )
        print(
            "DESI",
            label,
            "matched %d of %d passing quality, model and old median absolute residuals %.2f %.2f, wins %d"
            % (h, len(t), a, b, w),
        )
        loose = [r for r in rows if r[-1]]
        print(
            "Original error and S/N cuts match %d of %d"
            % (sum(r[3] for r in loose), len(loose))
        )
    for label, trials in controls.items():
        group = trials.pop((0.0, 0))
        assert len(trials) == 36

        def count(g):
            return [len(g)] + [sum(i[j] for i in g) for j in range(3)]

        n = count(group)
        shift = [count(q) for q in trials.values()]
        assert n == ([25, 1, 6, 3] if label == "eligible" else [45, 5, 11, 6])
        if label == "eligible":
            assert all(r[3] == 1 for r in group if r[2])
        high = [sum(r[j] >= k for r in shift) for j, k in enumerate(n)]
        maxima = list(map(max, zip(*shift)))
        print(
            "DESI",
            label,
            "[available, direct, adjusted, tighter]",
            n,
            "control maxima",
            maxima,
            "as high",
            high,
        )
        print(
            "Model and historical median absolute residuals",
            round(st.median(r[4] for r in group), 2),
            round(st.median(r[5] for r in group), 2),
        )


def northern():
    rows = tables("northern")
    seeds = [r for r in rows if r["sample"] == "seed"]
    assert len(seeds) == 8 and sum(float(a["y"]) > 0 for a in seeds) == 6
    outside = []
    for line in rows:
        if line["sample"] == "seed" or not line["vrad"]:
            continue
        q, w, v, feh, efeh, r = numbers(line, "q wp vrad feh feh_err r")
        assert q < 2.5
        line["tight"] = abs(v - w) < 25 and feh < -2.2 and efeh < 0.5
        line["broad"] = abs(v - w) < 35 and feh < -1.2
        if r == 0 and float(line["x"]) < -24.5:
            outside.append(line)
    ids = {r["source_id"] for r in outside}
    assert len(ids) == 9 and not any(r["tight"] for r in outside)
    print(
        "Northern field, distinct stars with spectra",
        len(ids),
        "strict chemistry and velocity matches 0",
    )
    sloan = [r for r in outside if r["sample"] == "sloan"]
    assert len(sloan) == 3 and sum(s["broad"] for s in sloan) == 2
    repeated = [s for s in outside if s["source_id"] == "3981950388705761920"]
    assert len(repeated) == 2 and sum(s["broad"] for s in repeated) == 1
    for r in repeated:
        v, w, e = numbers(r, "vrad wp vrad_err")
        print(
            "DR4",
            r["source_id"],
            r["sample"],
            "velocity %.2f +/- %.2f, residual %+.2f" % (v, e, v - w),
        )
    print(
        "No direct overlap with seed sample",
        not bool(ids & {r["source_id"] for r in seeds}),
    )
    assert ids.isdisjoint(r["source_id"] for r in tables("desi"))
    controls = [
        s
        for s in rows
        if s["sample"] == "sloan" and s["model"] == "U" and float(s["r"]) > 0
    ]
    assert len(controls) == 90 and sum(r["broad"] for r in controls) == 10
    assert len({s["source_id"] for s in rows if s["sample"] == "tile"}) == 155
    assert (
        len({s["source_id"] for s in rows if s["sample"] == "tile" and s["vrad"]}) == 4
    )


if __name__ == "__main__":
    check_files()
    validation()
    spectroscopic_checks()
    orbit_tilt()
    bright()
    aperture_checks()
    packets()
    encounters()
    gravities()
    sloan_profiles()
    measured_gaia()
    desi_surveys()
    northern()
