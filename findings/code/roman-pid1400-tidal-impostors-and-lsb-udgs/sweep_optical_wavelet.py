#!/usr/bin/env python3
"""
Frozen Stage-1 Optical Multiscale Wavelet LSB/UDG Sweep over NASA Roman PID 1400 Footprints.

Tracks:
  - track1a_ngc1052 : 1,252 F158 skycells (7.30 deg^2), LS-DR10 (g,r,i,z)
  - track1b_xmmlss  : 2,336 5-band skycells (13.62 deg^2), HSC-DR3 (g,r,z)

For every tile (768x768 at 0.786"/px = 10.06' x 10.06', step 9.0'), runs:
  1) Symmetric compact-source & flux-calibrated bright-star masking + Gaussian inpainting
  2) B3-spline a-trous wavelet detection on +inpainted (science) and -inpainted (inverted null)
  3) Identical frozen physical LSB cuts on both +inpainted and -inpainted
  4) Exact Roman skycell footprint matching from data-cache/roman-pid1400/manifest_all_dec23_28.json
"""
from __future__ import annotations

import argparse
import io
import json
import math
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import numpy as np
import requests
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import binary_dilation, convolve1d, gaussian_filter, maximum_filter, median_filter

ROOT = Path(__file__).resolve().parents[3]
MANIFEST_PATH = ROOT / "data-cache" / "roman-pid1400" / "manifest_all_dec23_28.json"
OUT_DIR = Path(__file__).resolve().parent / "out"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# Exact surface-brightness zeropoints for legacysurvey.org/viewer/fits-cutout
# (returns native-pixel flux density regardless of requested pixscale:
#  ls-dr10: ZP=22.5, native 0.262"/px; hsc-dr3: ZP=27.0, native 0.168"/px)
LAYER_ZP_SB = {
    "ls-dr10": 22.5 + 5.0 * math.log10(0.262),
    "hsc-dr3": 27.0 + 5.0 * math.log10(0.168),
}
PIXSCALE = 0.786        # arcsec/px
TILE_SIZE = 768         # 10.06' x 10.06'
STEP_ARCMIN = 9.0       # 1.06' overlap on every edge
Z_WAVE_MIN = 7.0        # combined k=2,3,4 wavelet z-score threshold
Z3_MIN = 3.0            # 12.6" scale coherence minimum
Z2_OR_Z4_MIN = 2.8      # 6.3" OR 25.2" scale coherence minimum
MU_G_MIN = 23.4         # mag/arcsec^2 (keeps DF4 ~23.7 as blind positive control; rejects high-SB)
MU_G_MAX = 28.2         # mag/arcsec^2
GR_MIN = -0.20          # physical (g-r) lower bound
GR_MAX = 1.35           # physical (g-r) upper bound
MAX_MASK_FRAC_8AS = 0.72  # max masked pixel fraction inside r <= 8"
EDGE_ARCSEC = 24.0      # ignore border strip (covered by overlap)
DEDUP_ARCSEC = 15.0     # cross-tile dedup radius


def load_footprint(track: str) -> dict[str, dict]:
    with open(MANIFEST_PATH) as f:
        m = json.load(f)
    if track == "track1a_ngc1052":
        return {
            k: v for k, v in m.items()
            if v["proj"] in ("038m09", "038m06", "042m09", "042m06") and "F158" in v["bands"]
        }
    if track == "track1b_xmmlss":
        return {k: v for k, v in m.items() if v["n_bands"] == 5}
    raise ValueError(f"Unknown track: {track}")


def build_tile_grid(scs: dict[str, dict]) -> list[tuple[float, float]]:
    ras = [v["ra"] for v in scs.values()]
    decs = [v["dec"] for v in scs.values()]
    d_step = STEP_ARCMIN / 60.0
    tiles: list[tuple[float, float]] = []
    dec = min(decs) + 0.45 * d_step
    while dec <= max(decs) + 0.35 * d_step:
        r_step = d_step / math.cos(math.radians(dec))
        ra = min(ras) + 0.45 * r_step
        while ra <= max(ras) + 0.35 * r_step:
            hit = False
            for v in scs.values():
                if abs(v["dec"] - dec) <= 0.62 * d_step and abs(v["ra"] - ra) <= 0.62 * r_step:
                    hit = True
                    break
            if hit:
                tiles.append((round(ra, 5), round(dec, 5)))
            ra += r_step
        dec += d_step
    return tiles


def find_skycells(ra: float, dec: float, scs: dict[str, dict]) -> list[str]:
    hits = []
    for sc, v in scs.items():
        b = v["bbox"]
        if b[0] <= ra <= b[1] and b[2] <= dec <= b[3]:
            hits.append(sc)
    return sorted(hits)


def atrous_b3(img: np.ndarray, n_scales: int = 5) -> list[np.ndarray]:
    """2D separable B3-spline a-trous wavelet transform.
    At 0.786\"/px: k=2 ~ 6.3\", k=3 ~ 12.6\", k=4 ~ 25.2\".
    """
    h0 = np.array([1.0, 4.0, 6.0, 4.0, 1.0], dtype=np.float32) / 16.0
    c = img.astype(np.float32, copy=True)
    planes = []
    for k in range(n_scales):
        step = 1 << k
        kern = np.zeros(4 * step + 1, dtype=np.float32)
        kern[::step] = h0
        c_next = convolve1d(c, kern, axis=1, mode="reflect")
        c_next = convolve1d(c_next, kern, axis=0, mode="reflect")
        planes.append(c - c_next)
        c = c_next
    return planes


def build_mask_and_bg(img: np.ndarray, zp_sb: float, pixscale: float = PIXSCALE):
    valid = np.isfinite(img) & (img != 0)
    if valid.sum() < 5000:
        return None
    ny, nx = img.shape
    b = 16
    bh, bw = ny // b, nx // b
    sub = np.where(valid[:bh*b, :bw*b], img[:bh*b, :bw*b], np.nan).reshape(bh, b, bw, b)
    coarse = np.nanmedian(sub, axis=(1, 3))
    glob_med = float(np.nanmedian(coarse))
    coarse = np.where(np.isfinite(coarse), coarse, glob_med)
    bg_small = median_filter(coarse, size=9)  # 9*16*0.786 = 113"
    bg = np.repeat(np.repeat(bg_small, b, axis=0), b, axis=1)
    if bg.shape != img.shape:
        bg_full = np.full_like(img, glob_med)
        bg_full[:bh*b, :bw*b] = bg
        bg = bg_full

    sub_img = np.where(valid, img - bg, 0.0)
    med = float(np.median(sub_img[valid]))
    sub_img -= med

    # High-pass to isolate compact sources (< 3.5" scale)
    smooth_c = gaussian_filter(sub_img, sigma=3.5 / pixscale)
    hi = sub_img - smooth_c
    hi_mad = float(1.4826 * np.median(np.abs(hi[valid])))
    if hi_mad <= 0:
        return None

    compact = (np.abs(hi) > 3.5 * hi_mad) & valid
    compact = binary_dilation(compact, iterations=1)

    # Flux-calibrated bright-star / high-SB masks using exact layer surface-brightness ZP
    f_bright = 10.0 ** ((zp_sb - 20.0) / 2.5)
    f_extreme = 10.0 ** ((zp_sb - 17.5) / 2.5)
    halo_mask = binary_dilation((sub_img > f_bright) & valid, iterations=max(2, int(round(5.0 / pixscale))))
    extreme_mask = binary_dilation((sub_img > f_extreme) & valid, iterations=max(4, int(round(18.0 / pixscale))))

    mask = compact | halo_mask | extreme_mask | (~valid)
    return sub_img, mask, extreme_mask, valid


def inpaint(sub_img: np.ndarray, mask: np.ndarray, pixscale: float = PIXSCALE) -> np.ndarray:
    unmasked = (~mask).astype(np.float32)
    clean = np.where(mask, 0.0, sub_img).astype(np.float32)
    sig = max(2.2, 2.4 / pixscale)
    num = gaussian_filter(clean, sigma=sig)
    den = gaussian_filter(unmasked, sigma=sig)
    return np.where(mask, np.where(den > 1e-4, num / np.maximum(den, 1e-4), 0.0), sub_img)


def detect_on_inpainted(
    inp_gr: np.ndarray,
    inp_g: np.ndarray,
    inp_r: np.ndarray,
    mask: np.ndarray,
    excl_mask: np.ndarray,
    wcs_2d: WCS,
    scs: dict[str, dict],
    zp_sb: float,
    invert: bool = False,
) -> list[dict]:
    sgn = -1.0 if invert else 1.0
    w_gr = sgn * inp_gr
    w_g = sgn * inp_g
    w_r = sgn * inp_r

    planes = atrous_b3(w_gr, n_scales=5)
    z_list = {}
    w_sum = np.zeros_like(w_gr)
    for k in (2, 3, 4):
        pk = planes[k]
        mk = float(np.median(pk))
        sk = float(1.4826 * np.median(np.abs(pk - mk)))
        if sk <= 0:
            return []
        zk = (pk - mk) / sk
        z_list[k] = zk
        w_sum += zk
    w_sum /= math.sqrt(3.0)
    wm = float(np.median(w_sum))
    ws = float(1.4826 * np.median(np.abs(w_sum - wm)))
    zmap = (w_sum - wm) / max(ws, 1e-9)

    coherent = (z_list[3] >= Z3_MIN) & ((z_list[2] >= Z2_OR_Z4_MIN) | (z_list[4] >= Z2_OR_Z4_MIN))
    sep_px = max(13, int(round(16.0 / PIXSCALE)) | 1)
    edge_px = int(round(EDGE_ARCSEC / PIXSCALE))

    is_max = (zmap == maximum_filter(zmap, size=sep_px)) & (zmap >= Z_WAVE_MIN) & coherent & (~excl_mask)
    is_max[:edge_px, :] = False
    is_max[-edge_px:, :] = False
    is_max[:, :edge_px] = False
    is_max[:, -edge_px:] = False

    ys, xs = np.where(is_max)
    if len(ys) == 0:
        return []
    order = np.argsort(zmap[ys, xs])[::-1]

    ny, nx = w_gr.shape
    rad_px = int(round(25.0 / PIXSCALE))
    out = []

    for idx in order[:40]:
        y, x = int(ys[idx]), int(xs[idx])
        if x < rad_px or x >= nx - rad_px or y < rad_px or y >= ny - rad_px:
            continue
        yy, xx = np.mgrid[y - rad_px:y + rad_px + 1, x - rad_px:x + rad_px + 1]
        rr = np.hypot(xx - x, yy - y) * PIXSCALE

        m_sub = mask[y - rad_px:y + rad_px + 1, x - rad_px:x + rad_px + 1]
        mask_frac_8 = float(m_sub[rr <= 8.0].mean())
        if mask_frac_8 > MAX_MASK_FRAC_8AS:
            continue

        gr_sub = w_gr[y - rad_px:y + rad_px + 1, x - rad_px:x + rad_px + 1]
        g_sub = w_g[y - rad_px:y + rad_px + 1, x - rad_px:x + rad_px + 1]
        r_sub = w_r[y - rad_px:y + rad_px + 1, x - rad_px:x + rad_px + 1]

        c_m = rr <= 4.0
        m_m = (rr > 4.0) & (rr <= 10.0)
        o_m = (rr >= 16.0) & (rr <= 24.0)

        f_gr_c = float(np.median(gr_sub[c_m]))
        f_gr_m = float(np.median(gr_sub[m_m]))
        f_gr_o = float(np.median(gr_sub[o_m]))
        if not (f_gr_c > f_gr_m and f_gr_m > f_gr_o and (f_gr_c - f_gr_o) > 0):
            continue

        f_g_c = float(np.median(g_sub[c_m])) - float(np.median(g_sub[o_m]))
        f_r_c = float(np.median(r_sub[c_m])) - float(np.median(r_sub[o_m]))
        if f_g_c <= 0 or f_r_c <= 0:
            continue

        mu_g = zp_sb - 2.5 * math.log10(f_g_c)
        mu_r = zp_sb - 2.5 * math.log10(f_r_c)
        gr_col = mu_g - mu_r
        if not (MU_G_MIN <= mu_g <= MU_G_MAX and GR_MIN <= gr_col <= GR_MAX):
            continue

        # Also check annulus-subtracted total flux S/N in r<=10" on unmasked pixels
        sky_mad = float(1.4826 * np.median(np.abs(gr_sub[o_m] - f_gr_o)))
        ap10 = (rr <= 10.0) & (~m_sub)
        if ap10.sum() < 30 or sky_mad <= 0:
            continue
        ap_flux = float(np.sum(gr_sub[ap10] - f_gr_o))
        ap_snr = ap_flux / (sky_mad * math.sqrt(float(ap10.sum())))
        if ap_snr < 6.0:
            continue

        ra_v, dec_v = wcs_2d.pixel_to_world_values(float(x), float(y))
        ra_f, dec_f = float(ra_v), float(dec_v)
        sc_hits = find_skycells(ra_f, dec_f, scs)
        if not sc_hits:
            continue

        out.append({
            "ra": round(ra_f, 6),
            "dec": round(dec_f, 6),
            "skycells": sc_hits,
            "z_wave": round(float(zmap[y, x]), 2),
            "z2": round(float(z_list[2][y, x]), 2),
            "z3": round(float(z_list[3][y, x]), 2),
            "z4": round(float(z_list[4][y, x]), 2),
            "mu_g_core": round(mu_g, 2),
            "mu_r_core": round(mu_r, 2),
            "g_minus_r": round(gr_col, 2),
            "ap10_snr": round(ap_snr, 2),
            "mask_frac_8": round(mask_frac_8, 3),
            "core_to_mid": round((f_gr_c - f_gr_o) / max(f_gr_m - f_gr_o, 1e-9), 2),
        })
    return out


def process_tile(idx: int, ra: float, dec: float, layer: str, scs: dict[str, dict]):
    zp_sb = LAYER_ZP_SB[layer]
    url = (
        f"https://www.legacysurvey.org/viewer/fits-cutout?"
        f"ra={ra:.6f}&dec={dec:.6f}&layer={layer}&size={TILE_SIZE}&pixscale={PIXSCALE}"
    )
    last_err = None
    content = None
    for attempt in range(3):
        try:
            r = requests.get(url, timeout=60)
            r.raise_for_status()
            content = r.content
            break
        except Exception as e:
            last_err = str(e)
            time.sleep(2 * (attempt + 1))
    if content is None:
        return {"idx": idx, "ra": ra, "dec": dec, "ok": False, "err": last_err, "pos": [], "neg": []}

    try:
        with fits.open(io.BytesIO(content)) as hdul:
            arr = np.asarray(hdul[0].data, dtype=np.float32)
            hdr = hdul[0].header
            wcs_2d = WCS(hdr).celestial
        if arr.ndim != 3 or arr.shape[0] < 2:
            return {"idx": idx, "ra": ra, "dec": dec, "ok": False, "err": f"bad shape {arr.shape}", "pos": [], "neg": []}
        g_img = arr[0]
        r_img = arr[1]
        gr_img = 0.5 * (g_img + r_img)

        mres = build_mask_and_bg(gr_img, zp_sb=zp_sb, pixscale=PIXSCALE)
        if mres is None:
            return {"idx": idx, "ra": ra, "dec": dec, "ok": True, "empty": True, "pos": [], "neg": []}
        sub_gr, mask, excl_mask, valid = mres
        mg = build_mask_and_bg(g_img, zp_sb=zp_sb, pixscale=PIXSCALE)
        mr = build_mask_and_bg(r_img, zp_sb=zp_sb, pixscale=PIXSCALE)
        if mg is None or mr is None:
            return {"idx": idx, "ra": ra, "dec": dec, "ok": True, "empty": True, "pos": [], "neg": []}
        mask_all = mask | mg[1] | mr[1]
        excl_all = excl_mask | mg[2] | mr[2]

        inp_gr = inpaint(sub_gr, mask_all, pixscale=PIXSCALE)
        inp_g = inpaint(mg[0], mask_all, pixscale=PIXSCALE)
        inp_r = inpaint(mr[0], mask_all, pixscale=PIXSCALE)

        pos = detect_on_inpainted(inp_gr, inp_g, inp_r, mask_all, excl_all, wcs_2d, scs, zp_sb=zp_sb, invert=False)
        neg = detect_on_inpainted(inp_gr, inp_g, inp_r, mask_all, excl_all, wcs_2d, scs, zp_sb=zp_sb, invert=True)
        return {"idx": idx, "ra": ra, "dec": dec, "ok": True, "empty": False, "pos": pos, "neg": neg}
    except Exception as e:
        return {"idx": idx, "ra": ra, "dec": dec, "ok": False, "err": str(e), "pos": [], "neg": []}


def dedup_candidates(cands: list[dict], radius_arcsec: float = DEDUP_ARCSEC) -> list[dict]:
    # Sort strongest z_wave first
    cands_sorted = sorted(cands, key=lambda c: c["z_wave"], reverse=True)
    kept: list[dict] = []
    for c in cands_sorted:
        dup = False
        for k in kept:
            d = math.hypot((c["ra"] - k["ra"]) * math.cos(math.radians(k["dec"])), c["dec"] - k["dec"]) * 3600.0
            if d <= radius_arcsec:
                dup = True
                break
        if not dup:
            kept.append(c)
    return kept


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--track", required=True, choices=["track1a_ngc1052", "track1b_xmmlss"])
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--limit", type=int, default=0, help="Optional tile cap for smoke test (0=all)")
    args = ap.parse_args()

    layer = "ls-dr10" if args.track == "track1a_ngc1052" else "hsc-dr3"
    scs = load_footprint(args.track)
    tiles = build_tile_grid(scs)
    if args.limit > 0:
        tiles = tiles[:args.limit]
    print(f"[{args.track}] layer={layer}, skycells={len(scs)}, tiles={len(tiles)}, workers={args.workers}", flush=True)

    t0 = time.time()
    all_pos, all_neg, failed = [], [], []
    n_ok, n_empty = 0, 0
    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = {ex.submit(process_tile, i, ra, dec, layer, scs): i for i, (ra, dec) in enumerate(tiles)}
        done = 0
        for fut in as_completed(futs):
            res = fut.result()
            done += 1
            if not res["ok"]:
                failed.append({"idx": res["idx"], "ra": res["ra"], "dec": res["dec"], "err": res["err"]})
            else:
                n_ok += 1
                if res.get("empty"):
                    n_empty += 1
                all_pos.extend(res["pos"])
                all_neg.extend(res["neg"])
            if done % 50 == 0 or done == len(tiles):
                print(
                    f"  [{done}/{len(tiles)}] elapsed={time.time()-t0:.1f}s "
                    f"pos_raw={len(all_pos)} neg_raw={len(all_neg)} failed={len(failed)}",
                    flush=True,
                )

    pos_dedup = dedup_candidates(all_pos)
    neg_dedup = dedup_candidates(all_neg)
    summary = {
        "track": args.track,
        "layer": layer,
        "n_skycells": len(scs),
        "n_tiles_requested": len(tiles),
        "n_tiles_ok": n_ok,
        "n_tiles_empty": n_empty,
        "n_tiles_failed": len(failed),
        "elapsed_s": round(time.time() - t0, 1),
        "n_pos_dedup": len(pos_dedup),
        "n_neg_dedup": len(neg_dedup),
        "failed_tiles": failed,
        "candidates": pos_dedup,
        "inverted_nulls": neg_dedup,
    }
    out_path = OUT_DIR / f"{args.track}_stage1.json"
    out_path.write_text(json.dumps(summary, indent=2))
    print(f"DONE -> {out_path} | pos_dedup={len(pos_dedup)}, neg_dedup={len(neg_dedup)}, failed={len(failed)}")


if __name__ == "__main__":
    main()
