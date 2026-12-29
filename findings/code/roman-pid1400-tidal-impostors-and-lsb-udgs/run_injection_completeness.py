#!/usr/bin/env python3
"""
Real-sky synthetic Sersic UDG injection-recovery completeness test
for our frozen Stage-1 wavelet detector (sweep_optical_wavelet.py).

Injects 240 synthetic UDGs (n=0.7, q=0.75, g-r=0.60, random PA) across:
  - Re in [5.0", 8.0", 12.0"]
  - mu_0,g in [25.5, 26.2, 26.8, 27.4]
  - 10 injections per (Re, mu_0,g) cell into real Track 1B (HSC-DR3) tiles (120 total)
  - 10 injections per (Re, mu_0,g) cell into real Track 1A (LS-DR10) tiles (120 total)
Runs the EXACT frozen build_mask_and_bg + inpaint + detect_on_inpainted pipeline!
"""
from __future__ import annotations

import io
import json
import math
import sys
import time
from pathlib import Path

import numpy as np
import requests
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sweep_optical_wavelet as sw

OUT = Path(__file__).resolve().parent / "out"


def fetch_tile_arrays(ra: float, dec: float, layer: str):
    url = (
        f"https://www.legacysurvey.org/viewer/fits-cutout?"
        f"ra={ra:.6f}&dec={dec:.6f}&layer={layer}&size={sw.TILE_SIZE}&pixscale={sw.PIXSCALE}"
    )
    for att in range(4):
        time.sleep(0.4 * (att + 1))
        r = requests.get(url, timeout=60)
        if r.ok and len(r.content) > 10000:
            with fits.open(io.BytesIO(r.content)) as h:
                arr = np.asarray(h[0].data, dtype=np.float32)
                wcs = WCS(h[0].header).celestial
            return arr, wcs
    raise RuntimeError(f"Failed to fetch {layer} ({ra}, {dec})")


def add_synthetic_udg(
    g_img: np.ndarray,
    r_img: np.ndarray,
    x0: float,
    y0: float,
    re_as: float,
    mu0_g: float,
    gr_col: float,
    n: float,
    q: float,
    pa_rad: float,
    zp_sb: float,
    psf_fwhm_as: float,
):
    ny, nx = g_img.shape
    rad = int(math.ceil(4.5 * re_as / sw.PIXSCALE)) + 5
    x1, x2 = max(0, int(x0) - rad), min(nx, int(x0) + rad + 1)
    y1, y2 = max(0, int(y0) - rad), min(ny, int(y0) + rad + 1)
    yy, xx = np.mgrid[y1:y2, x1:x2]
    dx = (xx - x0) * sw.PIXSCALE
    dy = (yy - y0) * sw.PIXSCALE
    cp, sp = math.cos(pa_rad), math.sin(pa_rad)
    r_ell = np.hypot(dx * cp + dy * sp, (-dx * sp + dy * cp) / q)
    bn = 1.9992 * n - 0.3271
    I0_g = 10.0 ** ((zp_sb - mu0_g) / 2.5)
    I0_r = 10.0 ** ((zp_sb - (mu0_g - gr_col)) / 2.5)
    prof = np.exp(-bn * np.power(np.maximum(r_ell, 1e-4) / re_as, 1.0 / n)).astype(np.float32)
    sig_psf = (psf_fwhm_as / 2.355) / sw.PIXSCALE
    if sig_psf > 0.3:
        prof = gaussian_filter(prof, sigma=sig_psf)
    g_img[y1:y2, x1:x2] += I0_g * prof
    r_img[y1:y2, x1:x2] += I0_r * prof


def run_track_injections(track: str, layer: str, sample_tiles: list[tuple[float, float]], psf_as: float, seed: int):
    rng = np.random.default_rng(seed)
    scs = sw.load_footprint(track)
    zp_sb = sw.LAYER_ZP_SB[layer]

    # Pre-fetch the real sky tiles
    tiles_data = []
    for ra, dec in sample_tiles:
        arr, wcs = fetch_tile_arrays(ra, dec, layer)
        tiles_data.append((ra, dec, arr, wcs))
    print(f"[{track}] Loaded {len(tiles_data)} real {layer} tiles for injection-recovery", flush=True)

    re_grid = [5.0, 8.0, 12.0]
    mu_grid = [25.5, 26.2, 26.8, 27.4]
    n_per_cell = 10
    rows = []

    for re_as in re_grid:
        for mu0_g in mu_grid:
            n_rec = 0
            d_mus = []
            # Inject 2 objects per tile across 5 tiles (= 10 injections per cell) with >= 120" separation!
            for k in range(n_per_cell // 2):
                _, _, arr0, wcs = tiles_data[k % len(tiles_data)]
                g_mod = arr0[0].copy()
                r_mod = arr0[1].copy()
                inj_coords = []
                # Pick 2 well-separated interior positions inside valid Roman skycells
                for _ in range(2):
                    for _try in range(40):
                        tx = float(rng.uniform(110, sw.TILE_SIZE - 110))
                        ty = float(rng.uniform(110, sw.TILE_SIZE - 110))
                        if any(math.hypot(tx - ix, ty - iy) < 160 for ix, iy, _, _ in inj_coords):
                            continue
                        tra, tdec = wcs.pixel_to_world_values(tx, ty)
                        if sw.find_skycells(float(tra), float(tdec), scs):
                            pa = float(rng.uniform(0, math.pi))
                            add_synthetic_udg(g_mod, r_mod, tx, ty, re_as, mu0_g, 0.60, 0.7, 0.75, pa, zp_sb, psf_as)
                            inj_coords.append((tx, ty, float(tra), float(tdec)))
                            break

                gr_mod = 0.5 * (g_mod + r_mod)
                mres = sw.build_mask_and_bg(gr_mod, zp_sb=zp_sb, pixscale=sw.PIXSCALE)
                mg = sw.build_mask_and_bg(g_mod, zp_sb=zp_sb, pixscale=sw.PIXSCALE)
                mr = sw.build_mask_and_bg(r_mod, zp_sb=zp_sb, pixscale=sw.PIXSCALE)
                if mres is None or mg is None or mr is None:
                    continue
                mask_all = mres[1] | mg[1] | mr[1]
                excl_all = mres[2] | mg[2] | mr[2]
                inp_gr = sw.inpaint(mres[0], mask_all, pixscale=sw.PIXSCALE)
                inp_g = sw.inpaint(mg[0], mask_all, pixscale=sw.PIXSCALE)
                inp_r = sw.inpaint(mr[0], mask_all, pixscale=sw.PIXSCALE)
                dets = sw.detect_on_inpainted(inp_gr, inp_g, inp_r, mask_all, excl_all, wcs, scs, zp_sb=zp_sb, invert=False)

                for _, _, ira, idec in inj_coords:
                    match = None
                    for det in dets:
                        sep = math.hypot((det["ra"] - ira) * math.cos(math.radians(idec)), det["dec"] - idec) * 3600.0
                        if sep <= 10.0:
                            match = det
                            break
                    if match is not None:
                        n_rec += 1
                        d_mus.append(match["mu_g_core"] - mu0_g)

            comp = n_rec / n_per_cell
            dmu_med = round(float(np.median(d_mus)), 2) if d_mus else None
            rows.append({
                "track": track, "re_arcsec": re_as, "mu0_g": mu0_g,
                "n_inj": n_per_cell, "n_rec": n_rec, "completeness": round(comp, 2),
                "median_dmu_g": dmu_med,
            })
            print(f"  [{track}] Re={re_as:4.1f}\" mu0_g={mu0_g:.1f} -> {n_rec:2d}/{n_per_cell} ({comp*100:5.1f}%) dmu={dmu_med}", flush=True)
    return rows


def main():
    t0 = time.time()
    # 5 representative interior tiles from Track 1B (XMM-LSS) & 5 from Track 1A (NGC 1052)
    xmm_tiles = [(34.4, -3.5), (35.2, -4.5), (36.1, -5.2), (36.8, -4.1), (34.8, -6.0)]
    n1052_tiles = [(38.1, -7.8), (38.8, -8.5), (39.4, -7.6), (39.2, -9.1), (37.9, -8.9)]

    rows_1b = run_track_injections("track1b_xmmlss", "hsc-dr3", xmm_tiles, psf_as=0.85, seed=20261229)
    rows_1a = run_track_injections("track1a_ngc1052", "ls-dr10", n1052_tiles, psf_as=1.20, seed=20261230)

    out = {
        "n_total_injections": len(rows_1b) * 10 + len(rows_1a) * 10,
        "elapsed_s": round(time.time() - t0, 1),
        "track1b_xmmlss": rows_1b,
        "track1a_ngc1052": rows_1a,
    }
    (OUT / "injection_completeness.json").write_text(json.dumps(out, indent=2))
    print(f"Saved injection_completeness.json in {time.time()-t0:.1f}s")


if __name__ == "__main__":
    main()
