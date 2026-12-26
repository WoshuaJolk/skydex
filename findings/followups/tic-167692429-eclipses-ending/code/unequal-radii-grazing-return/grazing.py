"""Out-of-sample check with near-grazing QLP secondary eclipses in 2024–25."""

import argparse
import io
import hashlib
from pathlib import Path
import urllib.request
import numpy as np
from astropy.io import fits
from aperture import SOURCE
from analyse import PARAM_NAMES, HERE
from eclipses import TIC, rows, write, predict, impact, model

HASH = {
    87: "a8f0b4fb0336c715b162feb5edf964d2981abb46039c26dce36d36dedfba5515",
    88: "1e717b71920eb311014ba49940398684634013bca9d0aaef422964075900f03e",
    89: "2f9683e54814c993361ff632a972ea442c4d8a1191bbedac585132597d276f46",
    90: "76d6d7a8567b7528f610eb5162dffa53a63cfaddd2d09b90c4078619b8559154",
    93: "dd8362392f523fec4fc3c5b6af7ceb4291b83c8d6d4c35d2ea84837ededc1c52",
    94: "810ebe6494307ee37fda2483503f98bfc98509910d4135e19f31f5b04dc75e9f",
    95: "c93874691189b1eafa2d17d14aba4b5b9d1c1313eab5fb84fb06dfe5c7ecced1",
    96: "6b8a1037fa4790c4b7baafc54c3f91d3cc7a8076aae5f46a891a79b893e983aa",
    97: "5d6a041c813a5b940ecf7fae3baa71b552b5825fb4d7ccedf713b37667404115",
    98: "f5635f05df0677bea265c422d164b0d3b06fd821d2702bbebdb7571cfcc6e4da",
}


def qlp(sector, local):
    if local is None:
        with urllib.request.urlopen(SOURCE.format(sector), timeout=90) as r:
            buf = r.read()
    else:
        buf = (local / f"qlp{sector}.fits").read_bytes()
    if hashlib.sha256(buf).hexdigest() != HASH[sector]:
        raise RuntimeError(f"Sector {sector} input product changed")
    with fits.open(io.BytesIO(buf)) as hdul:
        assert hdul[0].header["TICID"] == TIC
        rec = hdul[1].data
        t = rec["TIME"] + 56999.5
        a = rec["SAP_FLUX"].astype(float)
        k = rec["DET_FLUX"].astype(float)
        keep = (
            (rec["QUALITY"] == 0)
            & np.isfinite(a)
            & np.isfinite(k)
            & (a > 0.8)
            & (k > 0.8)
        )
        return t[keep], a[keep], k[keep]


def sample(t, a, k, t0):
    h = (t - t0) * 24
    center = abs(h) < 0.5
    before = (h >= -5) & (h < -2)
    after = (h > 2) & (h <= 5)
    # 200 s FFI samples, require roughly 2/3 of the 1 h core and each side.
    if center.sum() < 12 or min(before.sum(), after.sum()) < 36:
        return None

    def dip(flux):
        left, right = np.median(flux[before]), np.median(flux[after])
        mid = np.median(h[before]), np.median(h[after])
        baseline = np.interp(h[center], mid, [left, right])
        return -2500 * np.log10(np.mean(flux[center] / baseline))

    return h[center], dip(a), dip(k)


def measure(folder, output, local=None):
    solution = next(r for r in rows(folder, "solutions.csv") if r["name"] == "test")
    y = np.array([float(solution[col]) for col in PARAM_NAMES])
    p = predict(y, 60664.192 + np.arange(40) * 10.2621, exact=True)
    assert np.all(p[:, 3] > 0)
    epochs = []
    controls = []
    for sector in HASH:
        t, a, k = qlp(sector, local)
        for i, ti in enumerate(p[:, 0]):
            if not t[0] < ti < t[-1]:
                continue
            event = sample(t, a, k, ti)
            if event is None:
                continue
            h, da, dk = event
            loss = model(p, p[:, 3] > 0, np.full(len(h), i), h, y, 200 / 60, 3)
            expected = -2500 * np.log10(np.mean(1 - loss))
            offsets = []
            for shift in list(range(-48, -9, 2)) + list(range(10, 49, 2)):
                control = sample(t, a, k, ti + shift / 24)
                if control is None:
                    continue
                _, ca, ck = control
                offsets.append(ca)
                controls.append(
                    dict(
                        sector=sector,
                        mjd_bary=ti,
                        offset_h=shift,
                        sap_mmag=ca,
                        detrended_mmag=ck,
                    )
                )
            epochs.append(
                dict(
                    sector=sector,
                    mjd_bary=ti,
                    b=impact(p, y)[i],
                    n_core=len(h),
                    predicted_mmag=expected,
                    sap_mmag=da,
                    detrended_mmag=dk,
                    n_control=len(offsets),
                    control_p95=np.quantile(offsets, 0.95),
                )
            )
    write(output, "grazing.csv", epochs)
    write(output, "offsets.csv", controls)
    for row in epochs:
        print(*(round(float(v), 4) for v in row.values()))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--solutions", type=Path, default=HERE)
    parser.add_argument(
        "--output", type=Path, default=Path("tic167692429-reproduction")
    )
    parser.add_argument("--local", type=Path)
    args = parser.parse_args()
    args.output.mkdir(exist_ok=True, parents=True)
    measure(args.solutions, args.output, args.local)
