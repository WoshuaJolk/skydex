"""Optional pointing sensitivity test for CRM in Sector 87. The camera-1 delta
quaternions provide a proxy for image motion, including measurement noise.
We validate the sign and relative lag against a comparison-star centroid.
This is a first-order perturbation experiment, not a recovered 2-s light curve.
"""

import argparse
from pathlib import Path
import numpy as np
from astropy.io import fits
from astropy.time import Time
from crm import check_clock, CA, packet, simulate, write, SEED, GROUP, INT, KEPT, trim

FILE = "engineering/tess2025014101257_sector87-quat.fits"
INDEX = 1833


def guide_series(folder, stamp, fetch=False):
    hpath = packet(folder / "quat-header.bin", FILE, 0, 14400, fetch)
    with hpath.open("rb") as f:
        p, h = fits.Header.fromfile(f), fits.Header.fromfile(f)
        assert p["SECTOR"] == 87 and h["EXTNAME"] == "CAMERA1"
        assert [h[f"TTYPE{i}"] for i in range(5, 8)] == ["C1_Q1", "C1_Q2", "C1_Q3"]
        assert h["NAXIS1"] == 96 and h["TFIELDS"] == 12
        start = f.tell() + 157500 * h["NAXIS1"]
    path = packet(folder / "quat-local.bin", FILE, start, 52000 * h["NAXIS1"], fetch)
    q = np.fromfile(path, dtype=">f8").reshape(-1, 12)
    assert np.all(np.abs(np.diff(q[:, 0]) * 86400 - 2) < 0.001)
    assert np.all(q[:, 1] == 224) and np.min(q[:, 2]) >= 196
    offsets = np.arange(-250, 251)
    with fits.open(stamp) as f:
        d = f[1].data[INDEX - 250 : INDEX + 251]
        assert np.all(d["QUALITY"] == 0) and d["FLUX"].shape == (501, 35, 35)
        image = d["FLUX"].astype(float)
        ts = d["TIME"] - d["TIMECORR"].astype(float) - 99.98995 / 86400
    qi = np.rint((ts - q[0, 0]) * 43200).astype(int)
    phase = (q[qi, 0] - ts) * 86400
    assert np.max(np.abs(phase + 0.071)) < 0.001
    print("Closest guide time to each FFI start (s):", phase.min(), phase.max())
    # Small-angle approximation ignoring field distortion and roll. Test the
    # detector convention delta x ~ 2 q2, delta y ~ -2 q1 at 21 arcsec/pixel.
    pix = q[:, [5, 4]] * np.array([1, -1]) * 2 * np.degrees(1.0) * 3600 / 21.0
    # Independent 5x5 centroid at (25,5), zero based, camera 1 CCD 3.
    x, y = np.meshgrid(np.arange(-2, 3), np.arange(-2, 3))
    sky = np.median(image, axis=(1, 2))
    counts = image[:, y + 5, x + 25] - sky[:, None, None]
    pos = np.einsum("tij,ija->ta", counts, np.stack([x, y], axis=-1)) / counts.sum((1, 2))[:, None]
    # Fit mean positions to binned guide offsets + linear time drift. Alternate
    # blocks of 25 FFIs in two folds. Event region excluded from lag selection.
    keep = np.abs(offsets) > 40
    fold = (offsets // 25) % 2
    table = []
    for lag in range(-5, 6):
        obs = pix[qi[:, None] + np.arange(100) + lag]
        design = np.column_stack((np.ones(len(qi)), offsets / 250, obs.mean(1)))
        pred = np.zeros_like(pos)
        for i in (0, 1):
            train = keep & (fold == i)
            beta = np.linalg.lstsq(design[train], pos[train], rcond=None)[0]
            pred[fold != i] = design[fold != i] @ beta
        rms = np.sqrt(np.mean((pred[keep] - pos[keep]) ** 2, axis=0))
        beta = np.linalg.lstsq(design[keep], pos[keep], rcond=None)[0]
        table.append(
            dict(
                lag=lag,
                rms_x=rms[0],
                rms_y=rms[1],
                rms=np.linalg.norm(rms),
                slope_xx=beta[2, 0],
                slope_xy=beta[3, 0],
                slope_yx=beta[2, 1],
                slope_yy=beta[3, 1],
            )
        )
    best = min(table, key=lambda row: row["rms"])
    print("Comparison-star holdout, n =", keep.sum(), "best lag", best)
    assert best["lag"] == 1
    series = {}
    for offset in (-1, 0, 1):
        obs = pix[qi[:, None] + np.arange(100) + best["lag"] + offset]
        series[offset] = obs - obs.mean(1, keepdims=True)
    j = np.sqrt(np.mean(np.sum(series[0] ** 2, axis=2), axis=1))
    print("Guide jitter proxy, pixels (x,y), event FFI", series[0][250].std(0))
    print(
        "Quadrature jitter proxy, median/95th",
        np.quantile(j[keep], [0.5, 0.95]),
        "event",
        j[250],
        "rank fraction <= event",
        np.mean(j[keep] <= j[250]),
    )
    return series, table


def jittered(scene, delta):
    # Linearized, frame-specific electron rates using fitted PRF gradients.
    result = {
        k: np.maximum(0.0, scene[k] + np.einsum("ta,aij->tij", delta, scene[k + "_dxy"]))
        for k in ("target", "total")
    }
    result["target"] = np.minimum(result["target"], result["total"])
    return result


def baseline(scene, series):
    # First-order no-occultation response to the same total scene and each
    # measured pointing pattern. This diagnostic isolates trim nonlinearity
    # in a noiseless model. Constant detector frame offsets already removed.
    w = scene["weights"]
    keep = w != 0
    dxdy = scene["total_dxy"][:, keep]
    f = np.einsum("nta,ap->ntp", series, dxdy) * INT
    blocks = f.reshape(len(f), -1, GROUP, keep.sum())
    bias = -(trim(blocks).sum(1) @ w[keep]) / (INT * KEPT)
    print(
        "No-occultation pure jitter+trim bias (percent), median/5th/95th:",
        np.quantile(bias * 100, [0.5, 0.05, 0.95]),
        "event",
        bias[250] * 100,
    )
    return bias


# Fixed MAST+GR, DR4, unshifted-parallax rows of geometry.csv.
# Each pair is ingress and egress, in UTC seconds after 18:41:00.
CONTACTS = {
    "sphere": (15.179385, 19.780450),
    "5820_volume": (14.707601, 19.719462),
    "5820_area": (14.851577, 19.600857),
    "5821_volume": (14.953231, 19.769275),
    "5821_area": (15.079410, 19.641038),
}


def run(scene, series, center, epoch, draws=4000):
    configs = [
        ("photon_read", None),
        ("guide", series[0][250]),
        ("guide_early", series[-1][250]),
        ("guide_late", series[1][250]),
        ("guide_x0.75", 0.75 * series[0][250]),
        ("guide_x1.25", 1.25 * series[0][250]),
    ]
    events = [
        ("grid", center, t) for t in (3.8, 3.95, 4.0, 4.05, 4.2, 4.4, 4.6287, 4.65, 4.85, 5.0)
    ]
    events.extend((label, epoch + (a + b) / 2, b - a) for label, (a, b) in CONTACTS.items())
    rows = []
    for k, (label, delta) in enumerate(configs):
        jitter = None if delta is None else jittered(scene, delta)
        for j, (chord, mid, duration) in enumerate(events):
            row = simulate(
                scene, mid, duration, draws, seed=SEED + 123 + k * 100 + j, jitter=jitter
            )
            rows.append(dict(model=label, chord=chord, **row))
            if chord == "sphere" or (chord == "grid" and duration == 4.0):
                print(label, chord, "duration", duration, "mean (%)", row["mean"] * 100)
    return rows


def propagate(scene, series, epoch, path):
    """One paired noise draw per sampled chord. Keep data noise separate."""
    source = np.load(path)
    jitter = jittered(scene, series[0][250])
    summary = []
    arrays = {}
    for i, label in enumerate(CONTACTS):
        contacts = np.asarray(source[label], dtype=float) + epoch
        assert contacts.ndim == 2 and contacts.shape[1] == 2
        for j, (mode, guide) in enumerate([("photon_read", None), ("guide", jitter)]):
            draws = simulate(
                scene, None, None, seed=SEED + 4444 + 2 * i + j, jitter=guide, contacts=contacts
            )
            q16, q50, q84 = np.quantile(draws, [0.16, 0.5, 0.84])
            print(label, mode, "q16 / q50 / q84 (%)", 100 * np.array([q16, q50, q84]))
            summary.append(dict(chord=label, model=mode, n=len(draws), q16=q16, q50=q50, q84=q84))
            arrays[mode + "_" + label] = draws
    write(summary, "guide_marginal.csv")
    np.savez("guide_draws.npz", **arrays)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--fetch", action="store_true")
    p.add_argument("--folder", type=Path, default=Path("."))
    p.add_argument("--stamp", type=Path, required=True)
    p.add_argument("--scene", type=Path, default=Path("scene.npz"))
    p.add_argument("--ca", default=CA)
    p.add_argument("--contacts", type=Path, help="Optional geometry_contacts.npz")
    p.add_argument("--draws", type=int, default=4000)
    args = p.parse_args()
    data = dict(np.load(args.scene))
    series, table = guide_series(args.folder, args.stamp, args.fetch)
    write(table, "guide_lags.csv")
    baseline(data, series[0])
    start = check_clock(args.folder, args.fetch, args.stamp)
    center = (Time(args.ca, format="isot", scale="utc") - start).sec
    epoch = (Time("2024-12-22T18:41:00", format="isot", scale="utc") - start).sec
    rows = run(data, series, center, epoch, args.draws)
    write(rows, "guide_models.csv")
    if args.contacts is not None:
        propagate(data, series, epoch, args.contacts)
