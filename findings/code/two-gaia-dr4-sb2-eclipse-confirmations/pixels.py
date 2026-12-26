#!/usr/bin/env python3
"""Difference images from TESScut: where the light goes in each eclipse.

Usage: pixels.py DATA_DIR. Reads stars.json, results.json and coords.json; writes pixels.json.
"""

import io
import json
import sys
import urllib.request
import zipfile
from pathlib import Path

import numpy as np
from astropy.io import fits
from astropy.wcs import WCS

HERE = Path(__file__).resolve().parent
TESSCUT = "https://mast.stsci.edu/tesscut/api/v0.1/astrocut"


def cutout(tic: int, sector: int, ra: float, dec: float, data: Path) -> Path:
    path = data / f"cut-{tic}-{sector}.fits"
    if not path.exists():
        url = f"{TESSCUT}?ra={ra}&dec={dec}&y=11&x=11&sector={sector}"
        with urllib.request.urlopen(url, timeout=600) as resp:
            with zipfile.ZipFile(io.BytesIO(resp.read())) as z:
                path.write_bytes(z.read(z.namelist()[0]))
    return path


def frames_in_eclipse(path: Path, per: float, mid: float, width: float) -> int:
    with fits.open(path) as hdul:
        d = hdul[1].data
        t = d["TIME"].astype(float)
        good = (d["QUALITY"] == 0) & np.isfinite(t)
    return int((good & (np.abs((t - mid + per / 2) % per - per / 2) < 0.25 * width)).sum())


def difference(path: Path, ra: float, dec: float, per: float, mid: float, width: float) -> dict:
    with fits.open(path) as hdul:
        d = hdul[1].data
        t, cube = d["TIME"].astype(float), d["FLUX"].astype(float)
        good = (d["QUALITY"] == 0) & np.isfinite(t)
        x, y = WCS(hdul[2].header).all_world2pix(ra, dec, 0)
    # The sky background changes from frame to frame: remove it from each frame first.
    cube = cube - np.nanpercentile(cube, 20, axis=(1, 2), keepdims=True)
    dt = np.abs((t - mid + per / 2) % per - per / 2)
    core = good & (dt < 0.25 * width)
    side = good & (dt > 0.8 * width) & (dt < 2.5 * width)
    diff = np.nanmedian(cube[side], axis=0) - np.nanmedian(cube[core], axis=0)
    yy, xx = np.mgrid[0:11, 0:11]
    iy, ix = np.unravel_index(np.nanargmax(diff), diff.shape)
    w = np.where((abs(yy - iy) <= 1) & (abs(xx - ix) <= 1), np.clip(diff, 0, None), 0)
    cx, cy = (w * xx).sum() / w.sum(), (w * yy).sum() / w.sum()
    ref = np.nanmedian(cube[side], axis=0)
    ap = (abs(yy - round(float(y))) <= 1) & (abs(xx - round(float(x))) <= 1)
    depth = np.nansum(diff[ap]) / np.nansum(ref[ap])
    # A real eclipse removes net flux where it happens. Pointing jitter on a bright star only
    # moves flux between pixels, so its net sum has no stable sign from one eclipse to the next.
    by, bx = np.unravel_index(np.nanargmax(ref), ref.shape)
    bright = (abs(yy - by) <= 1) & (abs(xx - bx) <= 1)
    return {
        "net_flux_target": round(float(np.nansum(diff[ap]))),
        "net_flux_brightest_star": round(float(np.nansum(diff[bright]))),
        "depth_3x3_on_target": round(float(depth), 4),
        "frames_in_eclipse": int(core.sum()),
        "offset_from_target_px": round(float(np.hypot(cx - x, cy - y)), 2),
    }


def main(data: Path) -> None:
    coords = json.loads((HERE / "coords.json").read_text())
    res = {r["tic"]: r for r in json.loads((HERE / "results.json").read_text())}
    out = []
    for star in json.loads((HERE / "stars.json").read_text()):
        tic, r = star["tic"], res[star["tic"]]
        ra, dec = coords[str(tic)]
        for sector in star.get("pixel_sectors", star["sectors"]):
            path = cutout(tic, sector, ra, dec, data)
            mids = (r["t_first_btjd"], r["t_first_btjd"] + r["second_phase"] * r["period_d"])
            for label, mid, hours in zip(("first", "second"), mids, r["durations_h"], strict=True):
                row = {"tic": tic, "sector": sector, "eclipse": label}
                if not frames_in_eclipse(path, r["period_d"], mid, hours / 24):
                    continue
                row |= difference(path, ra, dec, r["period_d"], mid, hours / 24)
                print(json.dumps(row), flush=True)
                out.append(row)
    (HERE / "pixels.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
