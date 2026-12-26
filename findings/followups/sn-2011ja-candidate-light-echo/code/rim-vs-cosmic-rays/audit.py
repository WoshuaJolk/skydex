"""Run from a writable directory: python3 path/to/audit.py

Python 3.12, NumPy, SciPy, Astropy, Requests and Matplotlib.
First run needs network access to MAST and about 0.8 GB of disk space.
"""

import csv

import numpy as np
from scipy import ndimage as nd
from astropy.wcs import WCS
from astropy.io import fits
from archive import fetch, SPLIT, DATA, OUT
from measure import (
    S,
    KNOT,
    CENTER,
    LO,
    N,
    aligned,
    aperture,
    clean,
    detector,
    diff,
    distances,
    estimate_center,
    fit,
    local,
    mad,
    match,
    openimg,
    prepare,
    shift_proxy,
)


def write_csv(name, rows):
    with (OUT / name).open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def quant(x):
    return np.round(np.percentile(x, [2.5, 16, 50, 84, 97.5]), 5).tolist()


def inspect_detectors(st):
    bundles = []
    rows = []
    for lab, sufs in SPLIT.items():
        dets = [detector(lab, s, st) for s in sufs]
        for d in dets:
            r = np.hypot(d["gx"] - KNOT[0], d["gy"] - KNOT[1])
            good = d["dq"] == 0
            flagged = (d["dq"] & 4096) > 0
            sky = np.median(d["data"][good & (r >= 3) & (r < 5)])
            selected = (r < 2) & good
            close = r < 4
            row = {
                "exposure": d["root"],
                "seconds": d["exptime"],
                "SCI_extver": d["ext"],
                "pixels_r4": close.sum(),
                "cosmic_r4": (close & flagged).sum(),
                "peak_e_r4": round(float(d["data"][close].max()), 2),
                "pixels_r2": int((r < 2).sum()),
                "clean_r2": int(selected.sum()),
                "median_e_clean_r2": round(float(np.median(d["data"][selected])), 2),
                "median_e_clean_r3_to_5": round(float(sky), 2),
            }
            print(row)
            rows.append(row)
        b = local(lab, st, dets)
        b["dist"] = [distances(d) for d in dets]
        bundles.append(b)
    write_csv("detector.csv", rows)
    return bundles


def pad_psf(psf, center):
    y, x = np.mgrid[0 : 2 * N, 0 : 2 * N]
    coords = [y - center[1] + psf.shape[0] // 2, x - center[0] + psf.shape[1] // 2]
    z = np.maximum(nd.map_coordinates(psf, coords, order=3), 0.0)
    return z / z.sum()


def mask_tests(st, early, late):
    p = KNOT - LO
    grid = []
    images = {}
    for label, only, how in [
        ("knot", True, "raw"),
        ("all", False, "raw"),
        ("filled", False, "interp"),
    ]:
        for r in [0.0, 1.0, 1.5, 2.0, 2.5, 3.0]:
            a, ma = clean(early, r, only, how)
            b, mb = clean(late, r, only, how)
            result = match(a, b, st)
            amp, q, s = shift_proxy(*result)
            grid.append(
                {
                    "region": label,
                    "padding_pix": r,
                    "knot_dflux_uJy": round(aperture(result[2], p), 6),
                    "model_nJy_pix": round(amp * 1e3, 5),
                    "derivative_coeff": round(q * 1e3, 5),
                    "equivalent_mas": round(s, 3),
                    "both_bad_2022": ma.sum(),
                    "both_bad_2023": mb.sum(),
                }
            )
            if only:
                images[r] = result
    write_csv("mask_test.csv", grid)
    print(
        "Knot-only mask",
        [
            (r["padding_pix"], r["knot_dflux_uJy"], r["equivalent_mas"])
            for r in grid[:6]
        ],
    )
    # Can a point on the second exposure survive replacement of the first?
    # Add to 2022 'ag' alone, leaving both mosaics untouched. Test the
    # response after inserting only the pixels falling inside the enlarged mask.
    delta = 0.25 * pad_psf(st["V22psf"], p)
    modified = dict(early, single=[early["single"][0], early["single"][1] + delta])
    modified_a, _ = clean(modified, 1.5, True)
    old_a, _ = clean(early, 1.5, True)
    old_b, _ = clean(late, 1.5, True)
    recovered = aperture(match(modified_a, old_b, st)[2], p) - aperture(
        images[1.5][2], p
    )
    full = aperture(match(old_a + delta, old_b, st)[2], p) - aperture(images[1.5][2], p)
    print(
        "Point injection into ag only, recovered and full, ratio",
        recovered,
        full,
        recovered / full,
    )
    for r, bg in [
        (1.5, (3.0, 5.0)),
        (2.0, (3.0, 5.0)),
        (2.5, (3.0, 5.0)),
        (2.0, (3.5, 5.5)),
    ]:
        print(
            "Aperture",
            r,
            bg,
            np.round([aperture(images[padd][2], p, r, bg) for padd in [0.0, 1.5]], 5),
        )
    # Test dependence on two DQ 32 pixels near the centre of the good
    # exposure. Fill their immediate drizzle footprints with a neighbour
    # median. This is a stress test, not an alternative flux estimate.
    hot = distances(early["det"][1], flags=16 | 32)
    for radius in [0.75, 1.25]:
        ag = early["single"][1].copy()
        ag[hot < radius] = nd.median_filter(ag, size=3)[hot < radius]
        trial = dict(early, single=[early["single"][0], ag])
        trial_a, _ = clean(trial, 1.5, True)
        print(
            "Hot or unstable pixel stress test",
            radius,
            aperture(match(trial_a, old_b, st)[2], p),
        )
    return images


def robustness(st, images):
    a, b, d = images[1.5]
    # Displace centre, change width, remove sectors. These are sensitivities,
    # not extra independent observations.
    angle = np.arange(216) * 360 / 216
    for name, tests in [
        (
            "integer centre (+/-1 px)",
            [dict(center=CENTER - LO + [x, y]) for x in [-1, 0, 1] for y in [-1, 0, 1]],
        ),
        ("width", [dict(sig=s) for s in [1.75, 2.0, 2.25, 2.5, 2.75]]),
        ("radius", [dict(rc=r) for r in [17.75, 18.0, 18.25, 18.5, 18.75]]),
        ("aggregation", [dict(method=m) for m in ["median", "trim", "mean"]]),
        (
            "drop 60 degree sectors",
            [
                dict(keep=((angle - start) % 360 >= 60))
                for start in np.arange(-30, 330, 60)
            ],
        ),
        (
            "drop half ring",
            [
                dict(keep=((angle - start) % 360 >= 180))
                for start in np.arange(0, 360, 45)
            ],
        ),
    ]:
        print(name, np.round([shift_proxy(a, b, d, **t)[-1] for t in tests], 2))
    print("F814W centre", estimate_center(aligned("I22", st)))


def control_centres(st):
    # Use non-overlapping local 59-pixel squares on a grid; require finite
    # data around them in both V epochs and the UV, no bright-source veto.
    area = np.logical_and.reduce(
        [np.isfinite(openimg(b)[0]) for b in ["V22", "V23", "U23"]]
    )
    out = []
    for y in range(50, 951, 60):
        for x in range(50, 951, 60):
            if np.hypot(x - 500, y - 500) < 65:
                continue
            if area[y - 39 : y + 40, x - 39 : x + 40].all():
                out.append([x, y])
    return np.array(out)


def control_runs(st, images):
    rng = np.random.default_rng(2011)
    f, g, d = diff(st)
    u = aligned("U23", st)
    amp, q, s = shift_proxy(*images[1.5])
    ctrl = control_centres(st)
    yy, xx = np.mgrid[-29:30, -29:30]
    r = np.hypot(xx, yy)
    theta = np.arctan2(-xx, yy)
    centre = [29, 29]
    results = []
    for x, y in ctrl:
        sl = np.s_[y - 29 : y + 30, x - 29 : x + 30]
        d0 = d[sl]
        # Two visits share a corrugated radius, with angular brightness
        # changes. Profiles already represent the matched PSF.
        shape = 18.25 + 0.6 * np.cos(2 * theta + rng.uniform(0, 2 * np.pi))
        shape += 0.3 * np.cos(3 * theta + rng.uniform(0, 2 * np.pi))
        base = amp * (1 + 0.45 * np.cos(2 * theta + rng.uniform(0, 2 * np.pi)))
        blue = base * (1 + 0.35 * np.cos(3 * theta + rng.uniform(0, 2 * np.pi)))
        red = base * (1 + 0.35 * np.cos(3 * theta + rng.uniform(0, 2 * np.pi)))

        def gauss(delta):
            return np.exp(-0.5 * ((r - shape - delta) / 2.25) ** 2)

        def simulated(delta):
            z = d0 + red * gauss(0.5 * delta / S) - blue * gauss(-0.5 * delta / S)
            return fit(z, centre)[1] * S / amp

        # UV check for a smooth ring (sigma 2 px). Test response via injection.
        unit = np.exp(-0.5 * ((r - 18.8) / 2.0) ** 2)
        unit /= unit.sum()

        def uv(z):
            return fit(z, centre, rc=18.8, sig=2.0)[0] * 1e3

        results.append(
            [
                x,
                y,
                aperture(d, [x + 0.2, y - 0.4]),
                fit(d0, centre)[1] * S / amp,
                simulated(0.0),
                simulated(30.0),
                uv(u[sl]),
                uv(u[sl] + unit),
            ]
        )
    rows = np.array(results)
    np.savetxt(
        OUT / "controls.csv",
        rows,
        delimiter=",",
        fmt="%.7g",
        header="x,y,knot_uJy,blank_mas,static_mas,growing_mas,UV_nJy_pix,UV_plus_1uJy_nJy_pix",
        comments="",
    )
    print("N controls", len(rows))
    for ix, label in enumerate(["knot", "blank", "static", "growing", "UV", "UV+1"], 2):
        print(label, quant(rows[:, ix]), "robust sigma", round(mad(rows[:, ix]), 5))
    print(
        "Static controls > observed",
        int((rows[:, 4] >= s).sum()),
        "positive shift detected in growing",
        int((rows[:, 5] > 0.0).sum()),
    )
    print("UV ring amplitude nJy/pix", fit(u, CENTER, rc=18.8, sig=2.0)[0] * 1e3)
    print(
        "UV 1uJy injections above control 95th",
        int((rows[:, 7] > np.percentile(rows[:, 6], 95)).sum()),
    )
    return rows


def run():
    fetch()
    st = prepare()
    h = fits.getheader(DATA / "V22.fits")
    print("Knot RA Dec, deg", WCS(h).all_pix2world([KNOT], 0)[0])
    print(
        "V22 full image FITS one-based pixel coordinates",
        KNOT + [h["X0"] + 1, h["Y0"] + 1],
    )
    bundles = inspect_detectors(st)
    images = mask_tests(st, *bundles)
    robustness(st, images)
    rows = control_runs(st, images)
    import chart

    chart.draw(st, bundles, images, rows)
    return st, bundles, images, rows


if __name__ == "__main__":
    run()
