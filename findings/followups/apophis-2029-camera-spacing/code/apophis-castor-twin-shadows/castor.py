"""Recalculate the relative Castor AB occultation geometry, no site solution."""

import json, hashlib, csv
from pathlib import Path
from urllib.parse import urlencode
import numpy as np
import erfa

root = Path(__file__).resolve().parent
JD = 2462239.5
AU = 149597870700.0
AS = 206264.80624709636
rad = np.radians
sin, cos = np.sin, np.cos
# Torres et al. 2022, outer pair. Years, arcseconds and degrees.
elts = np.array([459.1, 6.722, 0.3382, 115.107, 251.84, 41.304, 1959.59])
err = np.array([2.3, 0.021, 0.0023, 0.060, 0.38, 0.085, 0.21])


def ab(year, args=elts):
    P, a, e, i, w, o, T = args
    i, w, o = rad(i), rad(w), rad(o)
    M = 2 * np.pi * (year - T) / P
    E = M
    for _ in range(10):
        E = E - (E - e * sin(E) - M) / (1 - e * cos(E))
    x, y = a * (cos(E) - e), a * sin(E) * np.sqrt(1 - e * e)
    p, q = x * cos(w) - y * sin(w), (x * sin(w) + y * cos(w)) * cos(i)
    return np.array([p * sin(o) + q * cos(o), p * cos(o) - q * sin(o)])


def unit(r, d):
    r, d = rad([r, d])
    return np.array([cos(r) * cos(d), sin(r) * cos(d), sin(d)])


def basis(s):
    east = np.cross([0.0, 0.0, 1.0], s)
    east /= np.linalg.norm(east)
    return np.stack([east, np.cross(s, east)])


def stars(t):
    year = 2000.0 + (JD + t / 86400 - 2451545.0) / 365.25
    # HIP 36850 A at J1991.25, plus systemic motion, minus A's reflex shift
    # and annual parallax. Neglect inner orbits, perspective acceleration.
    u0 = unit(113.65001898, 31.88863645)
    d = ab(year)
    bary = np.array([-0.17588, -0.09928]) * (year - 1991.25) - 0.7891 / 1.7891 * (
        d - ab(1991.25)
    )
    pos = erfa.epv00(JD, t / 86400)[1][0]

    def position(offset):
        u = u0 + (basis(u0).T @ (bary + offset) - 0.066356 * pos) / AS
        return u / np.linalg.norm(u)

    return position(np.zeros(2)), position(d), d


def project(s, site, t):
    """Local linear map from geodetic east/north metres to sky metres."""
    l, b = rad(site)
    R = erfa.c2t06a(JD, (t + 69.184) / 86400, JD, t / 86400, 0.0, 0.0)
    return basis(s) @ R.T @ basis(unit(*site)).T


def shift(site, metres):
    l, b = rad(site)
    x = erfa.gd2gc(1, l, b, 0.0)
    return np.degrees(erfa.gc2gd(1, x + basis(unit(*site)).T @ metres)[:2])


def horizons(k, site, t, log, directory):
    import requests, time

    path = directory / (k + ".json")
    params = dict(
        format="json",
        COMMAND="'99942;'",
        OBJ_DATA="'NO'",
        MAKE_EPHEM="'YES'",
        EPHEM_TYPE="'OBSERVER'",
        CENTER="'coord@399'",
        COORD_TYPE="'GEODETIC'",
        SITE_COORD="'%.8f,%.8f,0'" % (site[0] % 360, site[1]),
        TLIST='"'
        + ",".join("%.11f" % (JD + (t + x) / 86400) for x in (-0.5, 0, 0.5))
        + '"',
        QUANTITIES="'1,4,9,20,36,37'",
        TIME_DIGITS="'FRACSEC'",
        CSV_FORMAT="'YES'",
        ANG_FORMAT="'DEG'",
        EXTRA_PREC="'YES'",
    )
    url = "https://ssd.jpl.nasa.gov/api/horizons.api?" + urlencode(params)
    if not path.exists():
        for trial in range(4):
            r = requests.get(url, timeout=45)
            if r.ok and b"$$SOE" in r.content:
                break
            time.sleep(2 + trial)
        else:
            raise RuntimeError(r.text[:500])
        path.write_bytes(r.content)
        time.sleep(0.45)
    rr = path.read_bytes()
    meta = json.loads(rr)["result"]
    payload = meta.split("$$SOE")[1].split("$$EOE")[0].strip().splitlines()
    log[k] = dict(
        url=url,
        sha256=hashlib.sha256(rr).hexdigest(),
        source=meta.split("Target body name:")[1].splitlines()[0],
        rows=payload,
    )
    return unpack(log[k])


def unpack(entry):
    return np.array(
        [
            [float(x.split(",")[q]) for q in (3, 4, 6, 7, 9, 13, 14, 15)]
            for x in entry["rows"]
        ]
    )


def point(z, s):
    return np.stack([basis(s) @ (unit(*r[:2]) - s) * r[4] * AU for r in z])


def refresh(directory):
    log = {}
    directory = Path(directory)
    directory.mkdir(exist_ok=True)
    for seed in csv.DictReader((root / "seeds.csv").open()):
        t = int(float(seed["t"]))
        site = np.array([float(seed["lon"]), float(seed["lat"])])
        A, B, _ = stars(t)
        z = horizons(str(t) + "ref", site, t, log, directory)
        for key, s in [("A", A), ("B", B)]:
            displacement = np.linalg.solve(project(s, site, t), point(z, s)[1])
            new = shift(site, displacement)
            newz = horizons(str(t) + key, new, t, log, directory)
            loc = shift(new, np.linalg.solve(project(s, new, t), point(newz, s)[1]))
            second = horizons(str(t) + key + "2", loc, t, log, directory)
            print(
                t, key, displacement.round(1), point(second, s)[1].round(3), flush=True
            )
        (directory / "horizons.json").write_text(json.dumps(log, indent=2) + "\n")


def tangent(z, s):
    z0 = point(z, s)
    v = z0[2] - z0[0]  # one-second symmetric baseline
    speed = np.linalg.norm(v)
    tvec = v / speed
    n = np.array([-tvec[1], tvec[0]])
    scale = z[1, 4] * AU / AS
    theta = rad(z[1, 7])
    e1 = np.array([cos(theta), sin(theta)])
    e2 = np.array([-e1[1], e1[0]])
    sigma = scale * np.linalg.norm([e1 @ n * z[1, 5], e2 @ n * z[1, 6]]) / 3
    return scale, speed / 1000, tvec, n, sigma


def decomp(key, A, B, d, site0, t, jpl):
    zs = [unpack(jpl[f"{t}{tag}"]) for tag in ("ref", "A", "B")]
    positions = []
    for s, z in zip([A, B], zs[1:]):
        loc = shift(site0, np.linalg.solve(project(s, site0, t), point(zs[0], s)[1]))

        loc = shift(loc, np.linalg.solve(project(s, loc, t), point(z, s)[1]))
        positions.append(loc)
    za, zb = [unpack(jpl[f"{t}{tag}2"]) for tag in ("A", "B")]
    res = [np.linalg.norm(point(z, s)[1]) for z, s in zip([za, zb], [A, B])]
    pos = positions[0]
    scale, speed, along, n, sig = tangent(za, A)
    neg = -scale * d
    cross = n @ neg
    dt = -(along @ neg) / speed
    J = project(A, pos, t)
    xyz = [erfa.gd2gc(1, *rad(l), 0.0) for l in positions]
    displacement = basis(unit(*pos)) @ (xyz[1] - xyz[0])
    # Shortest surface distance between the parallel tangents to the two tracks.
    fac = np.linalg.norm(n @ J)
    ground = abs(n @ J @ displacement) / fac
    # Flux ratios from WDS pair magnitudes, used as V approximations.
    mag = za[1, 3]
    a, b, h = 10 ** (-0.4 * np.array([1.93, 2.97, mag]))

    def drop(v):
        return -2.5 * np.log10(1 - v / (a + b + h))

    return dict(
        utc=f"{t//3600:02d}:{t//60%60:02d}:{t%60:02d}",
        region=key,
        alt_deg=za[1, 2],
        apophis_V=mag,
        km=scale * AS / 1000,
        m_per_as=scale,
        speed_kms=speed,
        PA_deg=np.degrees(np.arctan2(*along)) % 360,
        central_ms=340 / speed,
        sigma_m=sig,
        plane_m=cross,
        ground_m=ground,
        B_minus_A_ms=dt,
        unres_A_mag=drop(a),
        unres_B_mag=drop(b),
        single_mag=drop(a + b),
        pointing_residual_m=max(res),
        projection_test_m=abs(ground * fac - abs(cross)),
        Fresnel_m=np.sqrt(0.55e-6 * scale * AS / 2),
    )


def orbit_checks():
    u = unit(113.65001898, 31.88863645)
    for y, (pa, sep) in enumerate(
        zip([49.8, 49.3, 48.9, 48.5, 48.1], [5.660, 5.717, 5.772, 5.827, 5.880]), 2025
    ):
        rot = erfa.pmat06(2451545.0, (y - 2000) * 365.25)
        deg = np.degrees(np.arctan2(*(basis(rot @ u) @ rot @ basis(u).T @ ab(y))))
        assert abs(deg - pa) < 0.05 and abs(np.linalg.norm(ab(y)) - sep) < 0.00051
    for row in csv.DictReader((root / "ubad.csv").open()):
        yr = float(row["epoch"])
        A = stars((2451545.0 + (yr - 2000) * 365.25 - JD) * 86400)[0]
        obs = unit(float(row["ra_deg"]), float(row["dec_deg"]))
        resid = basis(A) @ (obs - A) * AS * 1000
        yield dict(
            epoch=yr,
            east_mas=resid[0],
            north_mas=resid[1],
            norm_mas=np.linalg.norm(resid),
        )


def sample():
    log = json.loads((root / "horizons.json").read_text())
    for seed in csv.DictReader((root / "seeds.csv").open()):
        t = int(float(seed["t"]))
        site = np.array([float(seed["lon"]), float(seed["lat"])])
        A, B, d = stars(t)
        yield decomp(seed["region"], A, B, d, site, t, log)


def layout(p, d, style):
    if style == "midpoint10":
        return np.arange(-4.5, 5) * p
    if style == "split":
        return np.r_[np.arange(-1.5, 2) * p - d / 2, np.arange(-2, 3) * p + d / 2]
    return np.arange(-4, 5) * p + (0 if style == "midpoint" else -d / 2)


def chances(z, p, style="split", diam=340, minimum=30, unc=1.0, delta=0.0):
    from scipy.special import ndtr

    D = z["plane_m"]
    cameras = layout(p, D, style)
    half = np.sqrt(max(0.0, (diam / 2) ** 2 - (minimum * z["speed_kms"] / 2) ** 2))
    centers = cameras[None, :] - np.array([[-D / 2], [D / 2 + delta]])
    cuts = np.sort(np.r_[(centers - half).ravel(), (centers + half).ravel()])
    middle = (cuts[1:] + cuts[:-1]) / 2
    inside = abs(middle[:, None, None] - centers) < half
    counts = inside.sum(axis=2)
    span = np.where(inside, cameras, -np.inf).max(axis=2) - np.where(
        inside, cameras, np.inf
    ).min(axis=2)
    wide = ((span >= diam / 2 - 1e-7) & (counts >= 3)).all(axis=1)
    prob = np.diff(ndtr(cuts / (z["sigma_m"] * unc)))
    a, b = counts.T
    return np.array(
        [
            prob[m].sum()
            for m in [
                (a + b) >= 1,
                a >= 3,
                b >= 3,
                (a + b) >= 3,
                (a + b) >= 6,
                (a >= 1) & (b >= 1),
                (a >= 2) & (b >= 2),
                (a >= 3) & (b >= 3),
                wide,
            ]
        ]
    )


labels = "any_1 A_3 B_3 total_3 total_6 both_1 both_2 both_3 both_wide".split()


def pitches(geometry):
    for style in ["center_A", "midpoint", "midpoint10", "split"]:
        for p in range(10, 321, 5):
            if style == "split" and p >= min(z["plane_m"] for z in geometry) / 4:
                continue
            scores = [chances(z, p, style) for z in geometry]
            yield dict(
                layout=style, pitch_m=p, **dict(zip(labels, np.median(scores, axis=0)))
            )


def check_widths(z):
    from itertools import product

    t = np.dot([3600.0, 60.0, 1.0], list(map(int, z["utc"].split(":"))))
    year = 2000.0 + (JD + t / 86400 - 2451545.0) / 365.25
    pa = rad(z["PA_deg"])
    n = np.array([-cos(pa), sin(pa)])
    candidates = (elts + 3 * err * np.array(list(product([-1, 1], repeat=7)))).T
    gaps = -z["m_per_as"] * n @ ab(year, candidates)
    inner = z["m_per_as"] * (8.002 * 1.48769 + 3.4442) / 1000.0
    h = np.sqrt(340**2 - (30 * z["speed_kms"]) ** 2) / 2
    D = z["plane_m"]
    return dict(
        utc=z["utc"],
        rho_arcsec=np.linalg.norm(ab(year)),
        PA_ICRS=np.degrees(np.arctan2(*ab(year))),
        min_gap_m=min(gaps),
        max_gap_m=max(gaps),
        inner_m=inner,
        h_m=h,
        max_for_9_m=6 * h,
        critical_diam_m=np.hypot(D / 3, 30 * z["speed_kms"]),
        max_duration_ms=np.sqrt(340**2 - (D / 3) ** 2) / z["speed_kms"],
        n_min=int(3 + np.ceil(D / h)),
    )


def exposure(z):
    for fps in (25, 30, 50, 60, 100, 200):
        T = 1000 / fps
        f = min(1.0, 30 / (2 * T))

        def depth(m):
            return -2.5 * np.log10(1 - f * (1 - 10 ** (-0.4 * m)))

        yield dict(
            utc=z["utc"],
            fps=fps,
            exposure_ms=T,
            worst_fraction=f,
            full_frames_min=max(0, int(30 * fps / 1000) - 1),
            peak_A_min_mag=depth(z["unres_A_mag"]),
            peak_B_min_mag=depth(z["unres_B_mag"]),
        )


def stress(geometry):
    from itertools import product

    for diameter, ms, unc, offset in product(
        [250, 340, 430], [20, 30], [0.5, 1.0, 2.0], [-50, 0, 50]
    ):
        out = {
            "diam_m": diameter,
            "threshold_ms": ms,
            "sigma_factor": unc,
            "B_shift_m": offset,
        }
        for style, p in [
            ("split", 85),
            ("midpoint", 85),
            ("midpoint", 140),
            ("midpoint10", 120),
        ]:
            probs = np.array(
                [chances(z, p, style, diameter, ms, unc, offset) for z in geometry]
            )
            out[f"{style}_{p}_both3"] = np.median(probs[:, -2])
            out[f"{style}_{p}_both1"] = np.median(probs[:, 5])
        yield out


def gaia_check():
    import pandas as pd

    frame = pd.read_csv(root / "gaia.csv")
    u0 = unit(113.65001898, 31.88863645)
    data = []
    offset = np.median(
        [[a["east_mas"], a["north_mas"]] for a in orbit_checks()], axis=0
    )
    for k in frame.itertuples():
        elapsed = k.epoch - 1991.25
        bary = np.array([-0.17588, -0.09928]) * elapsed - 0.7891 / 1.7891 * (
            ab(k.epoch) - ab(1991.25)
        )
        predicted = u0 + basis(u0).T @ bary / AS
        ref = unit(k.ra0, k.dec0)
        direction = np.array([sin(rad(k.angle)), cos(rad(k.angle))])
        y = direction @ basis(ref) @ (predicted - ref) * (1000 * AS) + 66.356 * k.pf
        data.append(
            dict(
                transit=k.transit,
                epoch=k.epoch,
                resid_mas=k.along_mas - y,
                adjusted_mas=k.along_mas - y - direction @ offset,
            )
        )
    return (
        pd.DataFrame(data)
        .groupby("transit", as_index=False)
        .agg(
            epoch=("epoch", "median"),
            n_ccd=("epoch", "count"),
            resid_mas=("resid_mas", "median"),
            adjusted_mas=("adjusted_mas", "median"),
        )
        .to_dict("records")
    )


def duration_replay(models):
    """Direct time-above-threshold count, independent of exact CDF interval method."""
    from scipy.special import ndtri

    n = 32768
    quantiles = ndtri((np.arange(n) + 0.5) / n)
    errors = []
    for z in models:
        distance = z["plane_m"]
        shifts = quantiles * z["sigma_m"]
        for style in ("midpoint", "split"):
            cams = layout(85, distance, style)
            hit = []
            for center in (-distance / 2, distance / 2):
                b = cams[:, None] - center - shifts
                duration = np.sqrt(np.maximum(340**2 - 4 * b**2, 0)) / z["speed_kms"]
                hit.append((duration >= 30).sum(axis=0))
            a, b = hit
            replay = np.array(
                [
                    np.mean((a + b) >= 3),
                    np.mean((a >= 1) & (b >= 1)),
                    np.mean((a >= 3) & (b >= 3)),
                ]
            )
            model = chances(z, 85, style)[[3, 5, 7]]
            errors.extend(abs(replay - model))
    print(
        "Maximum absolute probability discrepancy in direct duration check", max(errors)
    )
    assert max(errors) < 0.0002


def main(directory=None):
    import pandas as pd

    models = list(sample())
    duration_replay(models)
    tables = dict(
        geometry=models,
        limits=list(map(check_widths, models)),
        ubad_check=list(orbit_checks()),
        gaia_check=gaia_check(),
        layouts=list(pitches(models)),
        exposures=[r for z in models for r in exposure(z)],
        stress=list(stress(models)),
    )
    gaia = pd.DataFrame(tables["gaia_check"])
    print(
        "RMS before and after shifted origin (mas)",
        np.sqrt((gaia[["resid_mas", "adjusted_mas"]] ** 2).mean()).to_dict(),
    )
    grid = pd.DataFrame(tables["layouts"])
    plot = grid[grid.layout.eq("split") & (grid.pitch_m <= 140)][
        ["pitch_m", "both_3", "both_wide"]
    ].copy()
    plot["uniform_9"] = grid[
        grid.layout.eq("midpoint") & (grid.pitch_m <= 140)
    ].both_3.to_numpy()
    for col in ["both_3", "both_wide", "uniform_9"]:
        plot[col] *= 100
    tables["plot"] = plot.reset_index(drop=True)
    for k, l in tables.items():
        df = pd.DataFrame(l)
        if directory:
            Path(directory).mkdir(exist_ok=True)
            df.to_csv(Path(directory) / (k + ".csv"), index=False, float_format="%.8f")
        else:
            expected = pd.read_csv(root / (k + ".csv"))
            pd.testing.assert_frame_equal(
                expected, df, check_dtype=False, atol=2e-6, rtol=2e-8
            )
        print(k, len(df), "rows")
    x = pd.DataFrame(tables["layouts"])
    l = pd.DataFrame(tables["limits"])
    g = pd.DataFrame(tables["geometry"])
    assert (l.min_gap_m - l.inner_m > l.max_for_9_m).all()
    assert g.projection_test_m.max() < 0.1 and g.pointing_residual_m.max() < 0.01
    sel = x[x.pitch_m.eq(85) & x.layout.ne("midpoint10")]
    print("Reference 85 m rows, median probabilities for 340 m and 30 ms")
    print(
        sel[["layout", "both_1", "both_3", "both_wide", "total_3"]]
        .round(5)
        .to_string(index=False)
    )
    print("Shadow separation across the track (m)", g.plane_m.min(), g.plane_m.max())
    print(
        "At 30 ms an equal-pitch row of nine can cover a gap of at most (m)",
        l.max_for_9_m.max(),
    )
    print(
        "Smallest sampled perturbed gap minus inner allowance (m)",
        (l.min_gap_m - l.inner_m).min(),
    )
    print("Minimum uniform camera count under nominal geometry", l.n_min.tolist())
    print("Unresolved A and B falls in magnitudes")
    print(g[["unres_A_mag", "unres_B_mag"]].agg(["min", "max"]).round(4).to_string())


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--write",
        help="Produce result tables under this directory. Default verifies supplied tables.",
    )
    parser.add_argument(
        "--refresh",
        help="Request fresh Horizons data into a new cache directory, then stop.",
    )
    args = parser.parse_args()
    if args.refresh:
        refresh(args.refresh)
    else:
        main(args.write)
