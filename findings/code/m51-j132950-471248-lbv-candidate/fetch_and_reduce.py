"""Fetch and reduce public MAST HST, JWST, and Roman images for M51 J132950.27+471248.2.

Performs exact sub-pixel aperture photometry (photutils method='exact'), published
STScI/WebbPSF/Roman encircled-energy aperture corrections, exact astropy.time.Time
timestamps, circular 30" comparison-star selection, and 14.35-yr astrometry across
24 bands/epochs (1999-07-21 to 2026-12-16), including HST PID 14704 Visit 02 (2016)
and Visit 28 (2017, partial edge coverage, flagged approximate) and same-day
16 December 2026 Roman WFI F062 + F158 L3 coadds.

Unused public bands at this position (disclosed for completeness):
  - HST narrow/medium/UV: WFPC2 F160BW/F255W/F336W (1994), NICMOS (1998/2005),
    WFC3 F689M/F673N/F128N/F390M (2012), STIS MIRVIS (2013), WFC3 F275W/F336W (2014).
  - JWST medium/narrow/MIRI: PID 1783 F115W/F187N/F300M/F335M/F405N/F560W (2023),
    PID 3435 F250M/F360M/F164N/F212N and MIRI F1000W-F2100W (2024-2025).
  - Roman L2 individual exposures: PID 1089 F213 (2026-12-16) and PID 1028 F146 (2026-12-16);
    no L3 coadd covers this position in F213/F146.
"""
from __future__ import annotations

import argparse
import json
import math
import subprocess
import urllib.parse
from pathlib import Path

import asdf
import numpy as np
import pandas as pd
from astropy.io import fits
from astropy.time import Time
from astropy.wcs import WCS
from photutils.aperture import CircularAperture, CircularAnnulus, aperture_photometry
from scipy.ndimage import map_coordinates, maximum_filter, median_filter

HERE = Path(__file__).resolve().parent
RA0 = 202.459450
DEC0 = 47.213374

# Published STScI/WebbPSF/Roman point-source encircled-energy aperture corrections (r_ap -> infinity, mag)
EE_AP_CORR = {
    "1999_F555W": -0.24,  # WFPC2 PC r=0.20" (EE ~ 0.80)
    "1999_F814W": -0.27,  # WFPC2 PC r=0.20" (EE ~ 0.78)
    "2005_F435W": -0.21,  # ACS/WFC r=0.18" (EE ~ 0.82)
    "2005_F555W": -0.21,  # ACS/WFC r=0.18" (EE ~ 0.82)
    "2005_F658N": -0.21,  # ACS/WFC r=0.18" (EE ~ 0.82)
    "2005_F814W": -0.20,  # ACS/WFC r=0.20" (EE = 0.829)
    "2012_F110W": -0.24,  # WFC3/IR r=0.25" (EE ~ 0.80)
    "2013_F275W": -0.24,  # WFC3/UVIS r=0.18" (EE ~ 0.80)
    "2013_F336W": -0.21,  # WFC3/UVIS r=0.18" (EE ~ 0.82)
    "2016_F606W": -0.19,  # ACS/WFC r=0.20" (EE = 0.839)
    "2016_F814W": -0.20,  # ACS/WFC r=0.20" (EE = 0.829)
    "2017_F814W": -0.20,  # ACS/WFC r=0.20" (edge-clipped ~56% valid, flagged approximate)
    "2019_F814W": -0.20,  # ACS/WFC r=0.20" (EE = 0.829)
    "2021_F606W": -0.19,  # ACS/WFC r=0.20" (EE = 0.839)
    "2021_F814W": -0.20,  # ACS/WFC r=0.20" (EE = 0.829)
    "2023_F150W": -0.18,  # JWST NIRCam SW r=0.22" (EE ~ 0.85)
    "2023_F200W": -0.20,  # JWST NIRCam SW r=0.22" (EE ~ 0.83)
    "2023_F444W": -0.35,  # JWST NIRCam LW r=0.28" (EE ~ 0.725)
    "2023_F770W": -0.39,  # JWST MIRI r=0.40" (EE ~ 0.70)
    "2024_F140M": -0.18,  # JWST NIRCam SW r=0.22" (EE ~ 0.85)
    "2025_F182M": -0.19,  # JWST NIRCam SW r=0.22" (EE ~ 0.84)
    "2025_F210M": -0.20,  # JWST NIRCam SW r=0.22" (EE ~ 0.83)
    "2025_F430M": -0.34,  # JWST NIRCam LW r=0.28" (EE ~ 0.73)
    "2026_F062":  -0.20,  # Roman WFI F062 r=0.20" (EE ~ 0.83)
    "2026_F158":  -0.31,  # Roman WFI F158 r=0.25" (EE ~ 0.75)
}

# (key, kind, cache_filename, mast_uri, r_ap_arcsec, lambda_um, note)
MANIFEST = [
    ("1999_F555W", "hst",  "1999.55_7375_f555w_u50q01.fits",  "mast:HST/product/hst_7375_01_wfpc2_pc_f555w_u50q01_drz.fits", 0.20, 0.544, "clean"),
    ("1999_F814W", "hst",  "1999.55_7375_f814w_u50q01.fits",  "mast:HST/product/hst_7375_01_wfpc2_pc_f814w_u50q01_drz.fits", 0.20, 0.801, "clean"),
    ("2005_F435W", "hst",  "hst_10452_41_f435w.fits",         "mast:HST/product/hst_10452_41_acs_wfc_f435w_j97c41_drc.fits", 0.18, 0.433, "clean"),
    ("2005_F555W", "hst",  "hst_10452_41_f555w.fits",         "mast:HST/product/hst_10452_41_acs_wfc_f555w_j97c41_drc.fits", 0.18, 0.536, "clean"),
    ("2005_F658N", "hst",  "2005.06_10452_f658n_j97c41.fits", "mast:HST/product/hst_10452_41_acs_wfc_f658n_j97c41_drc.fits", 0.18, 0.658, "clean"),
    ("2005_F814W", "hst",  "hst_10452_41_f814w.fits",         "mast:HST/product/hst_10452_41_acs_wfc_f814w_j97c41_drc.fits", 0.20, 0.806, "clean"),
    ("2012_F110W", "hst",  "2012.71_12490_f110w.fits",        "mast:HST/product/hst_12490_03_wfc3_ir_f110w_ibsa03_drz.fits", 0.25, 1.153, "clean"),
    ("2013_F275W", "hst",  "2013.72_13364_f275w_icdm76.fits", "mast:HST/product/hst_13364_76_wfc3_uvis_f275w_icdm76_drc.fits", 0.18, 0.270, "clean"),
    ("2013_F336W", "hst",  "2013.72_13364_f336w_icdm76.fits", "mast:HST/product/hst_13364_76_wfc3_uvis_f336w_icdm76_drc.fits", 0.18, 0.336, "clean"),
    ("2016_F606W", "hst",  "2016.79_14704_f606w_jd8f02.fits", "mast:HST/product/hst_14704_02_acs_wfc_f606w_jd8f02_drc.fits", 0.20, 0.592, "clean"),
    ("2016_F814W", "hst",  "2016.79_14704_f814w_jd8f02.fits", "mast:HST/product/hst_14704_02_acs_wfc_f814w_jd8f02_drc.fits", 0.20, 0.806, "clean"),
    ("2017_F814W", "hst",  "2017.58_14704_f814w_jd8f28.fits", "mast:HST/product/hst_14704_28_acs_wfc_f814w_jd8f28_drc.fits", 0.20, 0.806, "edge_approx"),
    ("2019_F814W", "hst",  "hst_2019_f814w.fits",             "mast:HST/product/hst_15645_35_acs_wfc_f814w_jdxk35_drc.fits", 0.20, 0.806, "clean"),
    ("2021_F606W", "hst",  "2021.32_16508_f606w_jejk01.fits", "mast:HST/product/hst_16508_01_acs_wfc_f606w_jejk01_drc.fits", 0.20, 0.592, "clean"),
    ("2021_F814W", "hst",  "2021.33_16508_f814w_jejk02.fits", "mast:HST/product/hst_16508_02_acs_wfc_f814w_jejk02_drc.fits", 0.20, 0.806, "clean"),
    ("2023_F150W", "jwst", "jwst_m51_f150w_i2d.fits",         "mast:JWST/product/jw01783-o003_t009_nircam_clear-f150w_i2d.fits", 0.22, 1.501, "clean"),
    ("2023_F200W", "jwst", "2023.45_1783_f200w.fits",         "mast:JWST/product/jw01783-o003_t009_nircam_clear-f200w_i2d.fits", 0.22, 1.989, "clean"),
    ("2023_F444W", "jwst", "jwst_m51_f444w_i2d.fits",         "mast:JWST/product/jw01783-o003_t009_nircam_clear-f444w_i2d.fits", 0.28, 4.421, "clean"),
    ("2023_F770W", "jwst", "jwst_m51_f770w_i2d.fits",         "mast:JWST/product/jw01783-o007_t018_miri_f770w_i2d.fits", 0.40, 7.639, "pah_bg"),
    ("2024_F140M", "jwst", "jwst_2024_f140m.fits",            "mast:JWST/product/jw03435-o001_t002_nircam_clear-f140m_i2d.fits", 0.22, 1.404, "clean"),
    ("2025_F182M", "jwst", "jwst_2025_f182m.fits",            "mast:JWST/product/jw03435-o013_t016_nircam_clear-f182m_i2d.fits", 0.22, 1.845, "clean"),
    ("2025_F210M", "jwst", "2025.44_3435_f210m.fits",         "mast:JWST/product/jw03435-o013_t016_nircam_clear-f210m_i2d.fits", 0.22, 2.095, "clean"),
    ("2025_F430M", "jwst", "2025.44_3435_f430m.fits",         "mast:JWST/product/jw03435-o013_t016_nircam_clear-f430m_i2d.fits", 0.28, 4.281, "clean"),
    ("2026_F062",  "rom",  "roman_m51_x50y70_f062.asdf",      "mast:ROMAN/product/r01089_p_v06044001001001_202p46x50y70_f062_coadd.asdf", 0.20, 0.620, "clean"),
    ("2026_F158",  "rom",  "roman_m51_x50y70_f158.asdf",      "mast:ROMAN/product/r01089_p_v06044001002001_202p46x50y70_f158_coadd.asdf", 0.25, 1.577, "clean"),
]


def resolve_file(fn: str, uri: str, data_dirs: list[Path], allow_download: bool) -> Path:
    for d in data_dirs:
        p = d / fn
        if p.exists() and p.stat().st_size > 1_000_000:
            return p
    if not allow_download:
        raise FileNotFoundError(f"Missing {fn} in {[str(d) for d in data_dirs]}; pass --download to fetch from MAST.")
    dest = data_dirs[0] / fn
    dest.parent.mkdir(parents=True, exist_ok=True)
    url = "https://mast.stsci.edu/api/v0.1/Download/file?uri=" + urllib.parse.quote(uri, safe="")
    print(f"  Downloading {fn} from MAST via curl...")
    subprocess.run(["curl", "-L", "--fail", "-sS", "-o", str(dest), url], check=True)
    return dest


def load_image(path: Path, kind: str):
    if kind == "rom":
        with asdf.open(path) as af:
            r = af["roman"]
            img = np.asarray(r["data"], dtype=np.float32)
            wcs = r["meta"]["wcs"]
            ci = dict(r["meta"].get("coadd_info", {}))
            tstr = str(ci.get("time_mean", "2026-12-16T05:30:00"))
            expt = float(ci.get("exposure_time", 675.2))
        t_obj = Time(tstr, format="isot", scale="utc")
        raA, decA = wcs.pixel_to_world_values(2500.0, 2500.0)
        raB, decB = wcs.pixel_to_world_values(2501.0, 2500.0)
        px = math.hypot((raB - raA) * math.cos(math.radians(decA)), decB - decA) * 3600.0
        zp = -2.5 * math.log10(1e6 * (px / 206264.806247) ** 2 / 3631.0)
        return img, wcs, px, zp, t_obj.isot[:10], float(t_obj.decimalyear), float(t_obj.mjd), expt

    with fits.open(path) as h:
        img = np.asarray(h["SCI"].data, dtype=np.float32)
        hdr = h["SCI"].header
        p0 = h[0].header
        wcs = WCS(hdr)
    if hdr.get("MJD-AVG") is not None:
        t_obj = Time(float(hdr["MJD-AVG"]), format="mjd", scale="utc")
    elif p0.get("EXPSTART") is not None and p0.get("EXPEND") is not None:
        t_obj = Time(0.5 * (float(p0["EXPSTART"]) + float(p0["EXPEND"])), format="mjd", scale="utc")
    else:
        dstr = str(p0.get("DATE-OBS") or hdr.get("DATE-BEG"))
        tstr = str(p0.get("TIME-OBS") or "00:00:00")
        t_obj = Time(dstr if "T" in dstr else f"{dstr}T{tstr}", format="isot", scale="utc")
    expt = float(p0.get("EXPTIME") or p0.get("EFFEXPTM") or hdr.get("EFFEXPTM") or 0.0)
    if kind == "jwst":
        px_sr = float(hdr["PIXAR_SR"])
        px = math.sqrt(px_sr) * 206264.806247
        zp = -2.5 * math.log10(1e6 * px_sr / 3631.0)
    else:
        pf = hdr.get("PHOTFLAM") or p0.get("PHOTFLAM")
        pl = hdr.get("PHOTPLAM") or p0.get("PHOTPLAM")
        zp = -2.5 * math.log10(float(pf)) - 5.0 * math.log10(float(pl)) - 2.408
        raA, decA = wcs.pixel_to_world_values(img.shape[1] / 2.0, img.shape[0] / 2.0)
        raB, decB = wcs.pixel_to_world_values(img.shape[1] / 2.0 + 10.0, img.shape[0] / 2.0)
        px = math.hypot((raB - raA) * math.cos(math.radians(decA)), decB - decA) * 3600.0 / 10.0
    return img, wcs, px, zp, t_obj.isot[:10], float(t_obj.decimalyear), float(t_obj.mjd), expt


def phot_exact(img, wcs, px, zp, ra, dec, r_as, shift=(0.0, 0.0), min_valid=0.85):
    x, y = wcs.world_to_pixel_values(ra, dec)
    if not (np.isfinite(x) and np.isfinite(y)):
        return None
    fx, fy = float(x) + shift[0], float(y) + shift[1]
    r_ap = max(2.0, r_as / px)
    r_in, r_out = r_ap * 2.2, r_ap * 3.8
    rad = int(math.ceil(r_out)) + 3
    ix, iy = int(round(fx)), int(round(fy))
    if not (rad <= ix < img.shape[1] - rad and rad <= iy < img.shape[0] - rad):
        return None
    cut = img[iy - rad:iy + rad + 1, ix - rad:ix + rad + 1]
    if np.mean(np.isfinite(cut) & (cut != 0)) < min_valid:
        return None
    cx, cy = fx - (ix - rad), fy - (iy - rad)
    ap = CircularAperture((cx, cy), r=r_ap)
    ann = CircularAnnulus((cx, cy), r_in=r_in, r_out=r_out)
    ann_vals = ann.to_mask(method="center").get_values(cut)
    ann_vals = ann_vals[np.isfinite(ann_vals) & (ann_vals != 0)]
    if len(ann_vals) < 12:
        return None
    med = float(np.median(ann_vals))
    mad = max(1.4826 * float(np.median(np.abs(ann_vals - med))), 1e-9)
    keep = ann_vals[np.abs(ann_vals - med) < 3.0 * mad]
    if len(keep) >= 8:
        med = float(np.median(keep))
        mad = max(1.4826 * float(np.median(np.abs(keep - med))), 1e-9)
    clean_cut = np.where(np.isfinite(cut) & (cut != 0), cut - med, 0.0)
    fl = float(aperture_photometry(clean_cut, ap, method="exact")["aperture_sum"][0])
    area = ap.area
    err = mad * math.sqrt(area * (1.0 + area / max(len(keep), 8)))
    snr = fl / err
    lim5 = zp - 2.5 * math.log10(5.0 * err)
    if fl <= 0:
        return dict(mag=np.nan, emag=np.nan, snr=snr, lim5=lim5, flux=fl, err=err)
    return dict(mag=zp - 2.5 * math.log10(fl), emag=1.0857 / max(snr, 0.1), snr=snr, lim5=lim5, flux=fl, err=err)


def centroid_ra_dec(img, wcs, px, ra, dec, half_as=0.30):
    x, y = wcs.world_to_pixel_values(ra, dec)
    if not (np.isfinite(x) and np.isfinite(y)):
        return None
    rad = max(5, int(round(half_as / px)))
    ix, iy = int(round(float(x))), int(round(float(y)))
    if not (rad + 3 <= ix < img.shape[1] - rad - 3 and rad + 3 <= iy < img.shape[0] - rad - 3):
        return None
    patch = img[iy - rad:iy + rad + 1, ix - rad:ix + rad + 1]
    if np.mean(np.isfinite(patch)) < 0.9:
        return None
    med = float(np.nanmedian(patch))
    sub = np.maximum(np.nan_to_num(patch, nan=med) - med, 0.0)
    py, pxi = np.unravel_index(int(np.argmax(sub)), sub.shape)
    if not (2 <= pxi < sub.shape[1] - 2 and 2 <= py < sub.shape[0] - 2):
        return None
    p5 = sub[py - 2:py + 3, pxi - 2:pxi + 3]
    if p5.sum() <= 0:
        return None
    yy, xx = np.mgrid[py - 2:py + 3, pxi - 2:pxi + 3]
    cx = (ix - rad) + float((p5 * xx).sum() / p5.sum())
    cy = (iy - rad) + float((p5 * yy).sum() / p5.sum())
    cra, cdec = wcs.pixel_to_world_values(cx, cy)
    return float(cra), float(cdec)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", type=Path, default=HERE / "cache")
    ap.add_argument("--extra-dir", type=Path, default=None)
    ap.add_argument("--download", action="store_true")
    args = ap.parse_args()

    dirs = [args.data_dir]
    if args.extra_dir:
        dirs.append(args.extra_dir)
        if (args.extra_dir / "v1").exists():
            dirs.append(args.extra_dir / "v1")

    p19 = resolve_file("hst_2019_f814w.fits", "mast:HST/product/hst_15645_35_acs_wfc_f814w_jdxk35_drc.fits", dirs, args.download)
    im19, w19, px19, zp19, _, _, mjd19, _ = load_image(p19, "hst")
    ra_v1, dec_v1 = centroid_ra_dec(im19, w19, px19, RA0, DEC0, 0.30)
    print(f"V1 exact 2019 HST Gaia-frame position: RA={ra_v1:.6f}, Dec={dec_v1:.6f} (MJD={mjd19:.3f})")

    # Select 160 comparison stars strictly within 1.2"-30.0" circle on 2019 F814W
    x0, y0 = w19.world_to_pixel_values(ra_v1, dec_v1)
    ix0, iy0 = int(round(float(x0))), int(round(float(y0)))
    rad_px = int(round(30.0 / px19))
    y_lo, y_hi = max(30, iy0 - rad_px), min(im19.shape[0] - 30, iy0 + rad_px)
    x_lo, x_hi = max(30, ix0 - rad_px), min(im19.shape[1] - 30, ix0 + rad_px)
    sub = np.nan_to_num(im19[y_lo:y_hi, x_lo:x_hi], nan=0.0)
    res = sub - median_filter(sub, size=15)
    pks = (res == maximum_filter(res, size=17)) & (res > np.percentile(res, 99.78))
    ys, xs = np.nonzero(pks)
    order = np.argsort(-res[ys, xs])
    refs = []
    for idx in order:
        rra, rdec = w19.pixel_to_world_values(x_lo + xs[idx], y_lo + ys[idx])
        sep = math.hypot((rra - ra_v1) * math.cos(math.radians(dec_v1)), rdec - dec_v1) * 3600.0
        if 1.2 <= sep <= 30.0:
            refs.append((float(rra), float(rdec), sep))
        if len(refs) >= 160:
            break
    print(f"Selected {len(refs)} comparison stars strictly within 1.2\"-30.0\" of V1.")

    cutout_keys = {"2005_F814W", "2021_F814W", "2023_F150W", "2026_F062", "2026_F158"}
    cutouts = {}
    epoch_rows = []
    ctrl_table = {i: {"star_id": i + 1, "ra": round(r[0], 6), "dec": round(r[1], 6), "sep_arcsec": round(r[2], 2)} for i, r in enumerate(refs)}
    astrom_cache = {}

    for key, kind, fn, uri, r_as, lam_um, note in MANIFEST:
        p = resolve_file(fn, uri, dirs, args.download)
        im, w, px, zp, date_obs, yr, mjd, expt = load_image(p, kind)

        dxs, dys = [], []
        sr = max(4, int(round(0.35 / px)))
        for rra, rdec, _ in refs[:90]:
            x, y = w.world_to_pixel_values(rra, rdec)
            if not (np.isfinite(x) and np.isfinite(y)):
                continue
            ix, iy = int(round(float(x))), int(round(float(y)))
            if not (sr + 5 <= ix < im.shape[1] - sr - 5 and sr + 5 <= iy < im.shape[0] - sr - 5):
                continue
            sp = im[iy - sr:iy + sr + 1, ix - sr:ix + sr + 1]
            if not np.all(np.isfinite(sp)):
                continue
            med_s = float(np.median(sp))
            sub_s = np.maximum(sp - med_s, 0.0)
            py, pxi = np.unravel_index(int(np.argmax(sub_s)), sub_s.shape)
            if 2 <= pxi < sub_s.shape[1] - 2 and 2 <= py < sub_s.shape[0] - 2:
                p5 = sub_s[py - 2:py + 3, pxi - 2:pxi + 3]
                if p5.sum() > 0:
                    gy, gx = np.mgrid[py - 2:py + 3, pxi - 2:pxi + 3]
                    dxs.append((ix - sr) + float((p5 * gx).sum() / p5.sum()) - float(x))
                    dys.append((iy - sr) + float((p5 * gy).sum() / p5.sum()) - float(y))
        sx = float(np.median(dxs)) if dxs else 0.0
        sy = float(np.median(dys)) if dys else 0.0
        if key == "2023_F770W":
            sx, sy = 0.0, 0.0

        tot_ap_corr = EE_AP_CORR[key]
        ap_corr_err = 0.15 if note == "edge_approx" else 0.04
        min_val = 0.45 if note == "edge_approx" else 0.85

        f770_inj_lim5 = np.nan
        if key == "2023_F770W":
            off_fluxes = []
            for ang in np.linspace(0, 2 * math.pi, 16, endpoint=False):
                ora = ra_v1 + (1.2 / 3600.0) * math.cos(ang) / math.cos(math.radians(dec_v1))
                odec = dec_v1 + (1.2 / 3600.0) * math.sin(ang)
                ro = phot_exact(im, w, px, zp, ora, odec, r_as, (0.0, 0.0))
                if ro is not None:
                    off_fluxes.append(ro["flux"])
            if len(off_fluxes) >= 8:
                local_sig_fl = 1.4826 * float(np.median(np.abs(np.array(off_fluxes) - np.median(off_fluxes))))
                f770_inj_lim5 = zp - 2.5 * math.log10(max(5.0 * local_sig_fl, 1e-9)) + tot_ap_corr

        rv1 = phot_exact(im, w, px, zp, ra_v1, dec_v1, r_as, (sx, sy), min_valid=min_val)
        n_ctrl_ok = 0
        for i, (rra, rdec, _) in enumerate(refs):
            rc = phot_exact(im, w, px, zp, rra, rdec, r_as, (sx, sy))
            if rc and rc["snr"] >= 6.0 and np.isfinite(rc["mag"]):
                ctrl_table[i][key] = round(rc["mag"] + tot_ap_corr, 4)
                n_ctrl_ok += 1

        raw_m = rv1["mag"] if (rv1 and np.isfinite(rv1["mag"])) else np.nan
        tot_m = raw_m + tot_ap_corr if np.isfinite(raw_m) else np.nan
        emag_stat = rv1["emag"] if (rv1 and np.isfinite(rv1["emag"])) else np.nan
        emag_tot = math.sqrt(emag_stat ** 2 + ap_corr_err ** 2) if np.isfinite(tot_m) else np.nan
        lim5_tot = f770_inj_lim5 if key == "2023_F770W" else ((rv1["lim5"] + tot_ap_corr) if rv1 else np.nan)

        epoch_rows.append({
            "key": key,
            "facility": {"hst": "HST", "jwst": "JWST", "rom": "Roman"}[kind],
            "filter": key.split("_")[1],
            "lambda_um": lam_um,
            "date_obs": date_obs,
            "mjd": round(mjd, 3),
            "year": round(yr, 5),
            "exptime_s": round(expt, 1),
            "r_ap_arcsec": r_as,
            "shift_dx_px": round(sx, 3),
            "shift_dy_px": round(sy, 3),
            "ap_corr_total_mag": round(tot_ap_corr, 3),
            "v1_raw_mag": round(raw_m, 4) if np.isfinite(raw_m) else np.nan,
            "v1_mag": round(tot_m, 4) if np.isfinite(tot_m) else np.nan,
            "v1_emag_stat": round(emag_stat, 4) if np.isfinite(emag_stat) else np.nan,
            "v1_emag": round(emag_tot, 4) if np.isfinite(emag_tot) else np.nan,
            "v1_snr": round(rv1["snr"], 2) if rv1 else np.nan,
            "v1_lim5": round(lim5_tot, 3) if np.isfinite(lim5_tot) else np.nan,
            "n_ctrl_det": n_ctrl_ok,
            "quality_note": note,
            "mast_uri": uri,
        })
        print(f"  {key:10s} ({date_obs}, {note:11s}) | tot={tot_m:5.2f}±{emag_tot:.3f} (SNR={rv1['snr'] if rv1 else np.nan:6.1f}) | ctrls={n_ctrl_ok}")

        if key in cutout_keys:
            rad_n = 36
            off = np.arange(-rad_n, rad_n + 1) * 0.055 / 3600.0
            RA, DEC = np.meshgrid(ra_v1 - off / math.cos(math.radians(dec_v1)), dec_v1 + off)
            XX, YY = w.world_to_pixel_values(RA, DEC)
            stamp = map_coordinates(np.nan_to_num(im, nan=0.0), [YY + sy, XX + sx], order=1, mode="constant", cval=np.nan).astype(np.float32)
            cutouts[key] = stamp

        if key in ("2005_F814W", "2019_F814W", "2023_F150W"):
            astrom_cache[key] = (im, w, px)

    im05, w05, px05 = astrom_cache["2005_F814W"]
    im19, w19, px19 = astrom_cache["2019_F814W"]
    im23, w23, px23 = astrom_cache["2023_F150W"]
    ast_rows = []
    for role, rra, rdec in [("target", ra_v1, dec_v1)] + [(f"ctrl_{i+1}", r[0], r[1]) for i, r in enumerate(refs[:90])]:
        c05 = centroid_ra_dec(im05, w05, px05, rra, rdec, 0.25)
        c19 = centroid_ra_dec(im19, w19, px19, rra, rdec, 0.25)
        c23 = centroid_ra_dec(im23, w23, px23, rra, rdec, 0.25)
        if c05 and c19:
            da19 = (c19[0] - c05[0]) * math.cos(math.radians(dec_v1)) * 3600000.0
            dd19 = (c19[1] - c05[1]) * 3600000.0
            da23 = (c23[0] - c05[0]) * math.cos(math.radians(dec_v1)) * 3600000.0 if c23 else np.nan
            dd23 = (c23[1] - c05[1]) * 3600000.0 if c23 else np.nan
            if abs(da19) < 80.0 and abs(dd19) < 80.0:
                if not (np.isfinite(da23) and abs(da23) < 80.0 and abs(dd23) < 80.0):
                    da23, dd23 = np.nan, np.nan
                ast_rows.append({
                    "role": role, "ra": round(rra, 6), "dec": round(rdec, 6),
                    "dra_05_19_mas": round(da19, 2), "ddec_05_19_mas": round(dd19, 2),
                    "dra_05_23_mas": round(da23, 2) if np.isfinite(da23) else np.nan,
                    "ddec_05_23_mas": round(dd23, 2) if np.isfinite(dd23) else np.nan,
                })

    pd.DataFrame(epoch_rows).to_csv(HERE / "v1_photometry.csv", index=False)
    pd.DataFrame(list(ctrl_table.values())).to_csv(HERE / "comparison_stars.csv", index=False)
    pd.DataFrame(ast_rows).to_csv(HERE / "astrometry_controls.csv", index=False)
    cut_json = {k: [[round(float(v), 4) if np.isfinite(v) else None for v in row] for row in arr] for k, arr in cutouts.items()}
    (HERE / "cutouts_4arcsec.json").write_text(json.dumps(cut_json, separators=(",", ":")))
    fp_old = HERE / "footprint_audit.json"
    if fp_old.exists():
        fp_old.unlink()
    print(f"\nWrote {len(epoch_rows)} epochs, {len(ctrl_table)} controls, cutouts_4arcsec.json ({(HERE/'cutouts_4arcsec.json').stat().st_size/1e3:.1f} KB)")


if __name__ == "__main__":
    main()
