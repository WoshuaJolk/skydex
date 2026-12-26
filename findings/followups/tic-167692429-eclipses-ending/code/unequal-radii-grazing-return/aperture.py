"""Independently fit 10-minute QLP aperture samples, one event at a time."""

import argparse
import hashlib
import io
import math
from pathlib import Path
import urllib.request

import numpy as np
from numba import njit
from scipy.optimize import least_squares

from eclipses import TIC, block, rows, write

SOURCE = "https://archive.stsci.edu/hlsps/qlp/s{0:04d}/0000/0001/6769/2429/hlsp_qlp_tess_ffi_s{0:04d}-0000000167692429_tess_v01_llc.fits"
FITS_HASH = {
    36: "275e5df39de9691b103ed4c86eb8f6d4cbf19229e0071d72a4b64abc3bb4ae82",
    37: "1830d600770d3d3da3762823522711083eb17510cd4f48ae6f306a7e7cd2c019",
    38: "f1f99122b3d437bd8949a9e9b142c6109274931edec215727299b29f789557df",
    39: "37346a49051d922d197c5d6813643d5cd9db2779fe2f5670125859ab03f1ac64",
}


def extract(folder, output, local=None):
    from astropy.io import fits

    data = []
    log = []
    table = rows(folder, "tess_eclipses.csv")
    for sector, checksum in FITS_HASH.items():
        if local is None:
            with urllib.request.urlopen(SOURCE.format(sector), timeout=90) as r:
                buf = r.read()
        else:
            buf = (local / f"qlp{sector}.fits").read_bytes()
        if hashlib.sha256(buf).hexdigest() != checksum:
            raise RuntimeError(f"Input product for sector {sector} changed")
        with fits.open(io.BytesIO(buf)) as hdul:
            assert hdul[0].header["TICID"] == TIC
            rec = hdul[1].data
            t = rec["TIME"] + 56999.5
            flux = rec["SAP_FLUX"].astype(float)
            good = (rec["QUALITY"] == 0) & np.isfinite(flux)
            for row in table:
                if int(row["sector"]) != sector:
                    continue
                t0 = float(row["mjd_bary"])
                keep = good & (abs(t - t0) < 0.4)
                info = dict(sector=sector, eclipse=row["eclipse"], mjd_mid=t0)
                log.append(dict(**info, n_good=keep.sum(), fit=int(keep.sum() >= 100)))
                if keep.sum() < 100:
                    continue
                data.extend(
                    dict(**info, mjd_bary=tt, sap_flux=ff)
                    for tt, ff in zip(t[keep], flux[keep])
                )
    write(output, "qlp.csv", data)
    write(output, "coverage.csv", log)


@njit
def curve(x, h, second):
    k, b, w, t0, amplitude, u, b0, b1 = x
    back = k / (1 + k) if second else 1 / (1 + k)
    front = 1 - back
    out = np.empty(len(h))
    # Approximate projected accelerations (1/hour) near apastron/periastron.
    g = 0.021 if second else 0.033
    for i, z in enumerate(h):
        s = 0.0
        for n in (-1, 0, 1):
            dt = z - t0 + n / 18
            d = math.sqrt(b * b + (w / g * math.sin(g * dt)) ** 2)
            s += block(d, back, front, u, 0.2)
        out[i] = b0 + b1 * z - amplitude * s / 3
    return out


def fit_event(h, y, second, fixed=None):
    best = None
    for k in [0.775, 1.29] if fixed is None else [fixed]:
        x0 = np.array(
            [
                k,
                0.06,
                0.165 if second else 0.23,
                0.0,
                0.55 if (k > 1) == second else 0.34,
                0.32,
                1.0,
                0.0,
            ]
        )
        lower = [0.5, 0.0, 0.08, -0.08, 0.12, 0.0, 0.96, -0.004]
        upper = [2.0, 0.65, 0.35, 0.08, 1.0, 0.8, 1.04, 0.004]
        if fixed is not None:
            lower[0] = fixed - 1e-7
            upper[0] = fixed + 1e-7
        fit = least_squares(
            lambda x: curve(x, h, second) - y,
            x0,
            bounds=(lower, upper),
            x_scale="jac",
            max_nfev=200,
        )
        if fit.success and (best is None or fit.cost < best.cost):
            best = fit
    if best is None:
        raise RuntimeError("No converged solutions")
    return best.x, float(np.mean(best.fun**2) ** 0.5 * 1e3)


def summarize(folder, output):
    events = {}
    for r in rows(folder, "qlp.csv"):
        key = int(r["sector"]), r["eclipse"], float(r["mjd_mid"])
        events.setdefault(key, []).append(
            ((float(r["mjd_bary"]) - key[-1]) * 24, float(r["sap_flux"]))
        )
    records = []
    for (n, e, t), pairs in sorted(events.items(), key=lambda item: item[0][-1]):
        h, f = np.array(pairs).T
        x, rms = fit_event(h, f, e == "second")
        z, rms0 = fit_event(h, f, e == "second", 1.0)
        record = dict(
            sector=n, eclipse=e, mjd_mid=t, n=len(h), rms_ppt=rms, twin_rms_ppt=rms0
        )
        for label, v in [("", x), ("twin_", z)]:
            for name, val in zip(
                [
                    "ratio",
                    "b",
                    "speed",
                    "dt_h",
                    "amplitude",
                    "limb",
                    "baseline",
                    "slope",
                ],
                v,
            ):
                record[label + name] = val
        records.append(record)
    write(output, "radii.csv", records)
    print(len(records), "events,", sum(r["n"] for r in records), "cadences")
    for key in ["ratio", "rms_ppt", "twin_rms_ppt"]:
        print(
            key, "min/median/max", np.quantile([r[key] for r in records], [0, 0.5, 1])
        )


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("parent", type=Path, help="parent finding data folder")
    ap.add_argument("output", type=Path)
    ap.add_argument(
        "--local",
        type=Path,
        help="read qlp36.fits to qlp39.fits locally instead of retrieving from MAST",
    )
    args = ap.parse_args()
    args.output.mkdir(exist_ok=True, parents=True)
    extract(args.parent, args.output, args.local)
    summarize(args.output, args.output)
