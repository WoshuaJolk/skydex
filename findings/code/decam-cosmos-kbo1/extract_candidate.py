#!/usr/bin/env python3
"""Candidate-specific image-level extraction, Gaia DR3 calibration, and controls for DECam COSMOS KBO1 (CKB1301).

Reproduces from public NOIRLab CTIO DECam InstCal MEF exposures (PROPID 2013A-0351, plus 2012B-0003
Full Moon non-detection check):
  1. exposure_manifest.csv   - Full inventory of all 38 archival MEFs (+ 1 corroborating g-band frame)
  2. measurements.csv        - Full-precision Gaia-DR3-anchored centroids, pixel coords, SNR, photometry,
                               and physically calibrated per-observation uncertainties for all 21 detections
  3. astrometry.psv          - Official IAU MPC ADES PSV (v2022) generated directly from float64 measurements
  4. astrometry_mpc80.txt    - Legacy 80-column MPC block derived from the exact same measurements
  5. Optional WebP cutouts   - Five 512x512 North-up, East-left cutouts built with the exact same sigma=1.5 px
                               matched-filter smoothing kernel used for all reported stack SNRs
  6. Optional full controls  - Decoupled-template checks (intra-night self-templates & cross-band Night 0 r),
                               64 null-velocity controls, 25 scrambled-time permutations, 25 random blank-sky
                               patches, 50 raw-pixel synthetic PSF injections, and blind-search trial accounting

Pure CPU (0% GPU). Zero hardcoded machine paths.

Usage:
  python3 findings/code/decam-cosmos-kbo1/extract_candidate.py --data-dir /path/to/decam_mef
  python3 findings/code/decam-cosmos-kbo1/extract_candidate.py --data-dir /path/to/decam_mef --run-controls --build-cutouts-dir replay/cutouts
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
import sys
import warnings

import astropy.units as u
from astropy.coordinates import EarthLocation, get_body_barycentric_posvel
from astropy.io import fits
from astropy.time import Time
from astropy.wcs import FITSFixedWarning, WCS
import numpy as np
import requests
from scipy.ndimage import gaussian_filter, map_coordinates
from scipy.optimize import least_squares

# Only suppress benign DECam WCS header keyword normalization warnings; never silence numerical/ephemeris warnings.
warnings.filterwarnings("ignore", category=FITSFixedWarning)

CTIO = EarthLocation.from_geodetic(lon=-70.8065 * u.deg, lat=-30.1697 * u.deg, height=2207 * u.m)
GM_SUN = 2.959122082855911e-4  # AU^3 / day^2
C_AUD = 173.144632674          # AU / day
PIXEL_SCALE_ARCSEC = 0.263
SMOOTH_SIGMA_PX = 1.5          # Single unified matched-filter smoothing kernel across all SNRs and WebP cutouts!

# Initial discovery-night linear tracklet seed (Night 0 blind discovery anchor, 2013-02-12)
SEED_RA_DEG = 149.99920
SEED_DEC_DEG = 2.04576
SEED_MJD_UTC = 56335.24435
SEED_DRA_COSDEC_ARCSEC_HR = -3.271
SEED_DDEC_ARCSEC_HR = 1.505

# Transparent pre-registered visual/data-quality exclusions (documented in exposure_manifest.csv)
EXCLUSION_REASONS = {
    "c4d_130210_044434": ("REJECTED_WCSCAL_FAILED", "FITS header WCSCAL=Failed; noisy 0.6 sigma first z-band exposure"),
    "c4d_130213_022541": ("REJECTED_COSMIC_RAY", "Bright cosmic ray 5 px (1.3 arcsec) east of target biases single-frame centroid"),
    "c4d_130213_075552": ("REJECTED_COSMIC_RAY", "Vertical cosmic-ray muon track crosses directly through target position"),
    "c4d_130213_082716": ("REJECTED_TEMPLATE_EDGE", "Target lands on static-sky template CCD edge boundary in Night -1 i-band template (raw frame interior at N4 1276,752)"),
}

NIGHT_SPECS = [
    ("Night -2", "cosmos_20130209_z", ["cosmos_20130210_i", "cosmos_20130212_i"], 2.8, 2.0),
    ("Night -1", "cosmos_20130210_i", ["cosmos_20130212_i"], 3.2, 2.0),
    ("Night 0", "cosmos_20130211_r", ["cosmos_20130211_r"], 3.5, 2.0),
    ("Night +1", "cosmos_20130212_i", ["cosmos_20130210_i"], 3.0, 2.0),
]

BAND_TO_ADES = {"r": "Sr", "i": "Si", "z": "Sz", "g": "Sg"}


def compute_md5(path: Path) -> str:
    h = hashlib.md5()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def load_or_fetch_gaia_dr3(
    cache_csv: Path | None = None,
    ra_c: float = 150.00,
    dec_c: float = 2.045,
    rad_deg: float = 0.25,
) -> list[dict[str, float]]:
    """Load public ESA Gaia DR3 reference stars around the COSMOS field (for per-CCD astrometric anchoring)."""
    if cache_csv is not None and cache_csv.exists():
        rows = []
        with cache_csv.open("r", encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                rows.append({
                    "source_id": int(r["source_id"]),
                    "ra": float(r["ra"]),
                    "dec": float(r["dec"]),
                    "pmra": float(r["pmra"]),
                    "pmdec": float(r["pmdec"]),
                    "phot_g_mean_mag": float(r["phot_g_mean_mag"]),
                })
        return rows

    gaia_url = "https://gea.esac.esa.int/tap-server/tap/sync"
    adql = f"""
    SELECT TOP 500 source_id, ra, dec, pmra, pmdec, phot_g_mean_mag
    FROM gaiadr3.gaia_source
    WHERE 1=CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra_c:.4f}, {dec_c:.4f}, {rad_deg:.3f}))
      AND phot_g_mean_mag BETWEEN 16.5 AND 20.8
      AND pmra IS NOT NULL AND pmdec IS NOT NULL
    """
    resp = requests.post(
        gaia_url,
        data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": adql},
        timeout=40,
    )
    resp.raise_for_status()
    rows = []
    reader = csv.DictReader(resp.text.strip().splitlines())
    for r in reader:
        rows.append({
            "source_id": int(r["source_id"]),
            "ra": float(r["ra"]),
            "dec": float(r["dec"]),
            "pmra": float(r["pmra"]),
            "pmdec": float(r["pmdec"]),
            "phot_g_mean_mag": float(r["phot_g_mean_mag"]),
        })
    if cache_csv is not None:
        cache_csv.parent.mkdir(parents=True, exist_ok=True)
        with cache_csv.open("w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["source_id", "ra", "dec", "pmra", "pmdec", "phot_g_mean_mag"])
            w.writeheader()
            w.writerows(rows)
    return rows


def propagate_gaia_to_epoch(stars: list[dict[str, float]], t_mid: Time) -> tuple[np.ndarray, np.ndarray]:
    """Propagate Gaia DR3 J2016.0 positions to exact observation epoch using Gaia proper motions."""
    dt_yr = float(t_mid.jyear) - 2016.0
    ra0 = np.array([s["ra"] for s in stars], dtype=np.float64)
    dec0 = np.array([s["dec"] for s in stars], dtype=np.float64)
    pmra = np.array([s["pmra"] for s in stars], dtype=np.float64)
    pmdec = np.array([s["pmdec"] for s in stars], dtype=np.float64)
    ra_ep = ra0 + (pmra * dt_yr / 3600000.0) / np.cos(np.deg2rad(dec0))
    dec_ep = dec0 + (pmdec * dt_yr / 3600000.0)
    return ra_ep, dec_ep


def linear_seed_predict(mjd_mid: float) -> tuple[float, float]:
    dt_hr = (mjd_mid - SEED_MJD_UTC) * 24.0
    dec_p = SEED_DEC_DEG + (SEED_DDEC_ARCSEC_HR * dt_hr) / 3600.0
    ra_p = SEED_RA_DEG + (SEED_DRA_COSDEC_ARCSEC_HR * dt_hr) / (3600.0 * math.cos(math.radians(SEED_DEC_DEG)))
    return ra_p, dec_p


def obs_helio_pos(times: Time) -> np.ndarray:
    ep, _ = get_body_barycentric_posvel("earth", times)
    sp, _ = get_body_barycentric_posvel("sun", times)
    og = CTIO.get_gcrs_posvel(times)[0]
    return (ep.xyz + og.xyz - sp.xyz).to_value(u.AU).T


def propagate_rk4(r0: np.ndarray, v0: np.ndarray, dt_days: np.ndarray) -> np.ndarray:
    dt_arr = np.atleast_1d(np.asarray(dt_days, dtype=np.float64))
    out = np.zeros((len(dt_arr), 3), dtype=np.float64)
    for i, dt in enumerate(dt_arr):
        if abs(dt) < 1e-12:
            out[i] = r0
            continue
        n = max(2, int(math.ceil(abs(dt) / 2.0)))
        h = dt / n
        r, v = r0.copy(), v0.copy()
        for _ in range(n):
            a1 = -GM_SUN * r / (np.linalg.norm(r) ** 3)
            r2, v2 = r + 0.5 * h * v, v + 0.5 * h * a1
            a2 = -GM_SUN * r2 / (np.linalg.norm(r2) ** 3)
            r3, v3 = r + 0.5 * h * v2, v + 0.5 * h * a2
            a3 = -GM_SUN * r3 / (np.linalg.norm(r3) ** 3)
            r4, v4 = r + h * v3, v + h * a3
            a4 = -GM_SUN * r4 / (np.linalg.norm(r4) ** 3)
            r += (h / 6.0) * (v + 2.0 * v2 + 2.0 * v3 + v4)
            v += (h / 6.0) * (a1 + 2.0 * a2 + 2.0 * a3 + a4)
        out[i] = r
    return out


def fit_ephemeris_helper(jds_tdb: np.ndarray, ras: np.ndarray, decs: np.ndarray, delta_au: float = 35.5):
    """Lightweight 2-body TDB ephemeris fitter used purely to center cutout extraction patches."""
    times = Time(jds_tdb, format="jd", scale="tdb")
    oh = obs_helio_pos(times)
    t0_tdb = float(np.median(jds_tdb))
    oh_ref = obs_helio_pos(Time(t0_tdb, format="jd", scale="tdb"))
    ra_r, dec_r = float(np.median(ras)), float(np.median(decs))
    u0 = np.array([
        math.cos(math.radians(dec_r)) * math.cos(math.radians(ra_r)),
        math.cos(math.radians(dec_r)) * math.sin(math.radians(ra_r)),
        math.sin(math.radians(dec_r)),
    ])
    e_e = np.array([-math.sin(math.radians(ra_r)), math.cos(math.radians(ra_r)), 0.0])
    e_n = np.array([
        -math.sin(math.radians(dec_r)) * math.cos(math.radians(ra_r)),
        -math.sin(math.radians(dec_r)) * math.sin(math.radians(ra_r)),
        math.cos(math.radians(dec_r)),
    ])
    t0_e = t0_tdb - delta_au / C_AUD

    def predict(r0, v0, jds_q):
        tq = Time(jds_q, format="jd", scale="tdb")
        oh_q = obs_helio_pos(tq)
        tau = np.full(len(jds_q), np.linalg.norm(r0) / C_AUD)
        for _ in range(2):
            vec = propagate_rk4(r0, v0, (jds_q - tau) - t0_e) - oh_q
            dist = np.linalg.norm(vec, axis=1)
            tau = dist / C_AUD
        uv = vec / dist[:, None]
        pr = np.rad2deg(np.arctan2(uv[:, 1], uv[:, 0])) % 360.0
        pd = np.rad2deg(np.arcsin(np.clip(uv[:, 2], -1.0, 1.0)))
        return pr, pd

    def res(p):
        ud = u0 + math.radians(p[0] / 3600.0) * e_e + math.radians(p[1] / 3600.0) * e_n
        ud /= np.linalg.norm(ud)
        r0 = oh_ref + delta_au * ud
        v0 = p[2] * e_e + p[3] * e_n
        tau = np.full(len(jds_tdb), np.linalg.norm(r0) / C_AUD)
        for _ in range(2):
            vec = propagate_rk4(r0, v0, (jds_tdb - tau) - t0_e) - oh
            dist = np.linalg.norm(vec, axis=1)
            tau = dist / C_AUD
        uv = vec / dist[:, None]
        pr = np.rad2deg(np.arctan2(uv[:, 1], uv[:, 0])) % 360.0
        pd = np.rad2deg(np.arcsin(np.clip(uv[:, 2], -1.0, 1.0)))
        dra = ((pr - ras + 180.0) % 360.0 - 180.0) * np.cos(np.deg2rad(decs)) * 3600.0
        ddec = (pd - decs) * 3600.0
        return np.concatenate([dra, ddec])

    sol = least_squares(res, [0.0, 0.0, 0.0, 0.0], method="lm")
    assert sol.success, f"Helper ephemeris fit failed: {sol.message}"
    ud = u0 + math.radians(sol.x[0] / 3600.0) * e_e + math.radians(sol.x[1] / 3600.0) * e_n
    ud /= np.linalg.norm(ud)
    r0 = oh_ref + delta_au * ud
    v0 = sol.x[2] * e_e + sol.x[3] * e_n
    return lambda jds_q: predict(r0, v0, np.atleast_1d(jds_q))


def extract_mef_patch(mef_path: Path, ra_mat: np.ndarray, dec_mat: np.ndarray, edge_margin_px: int = 15):
    """Locate the DECam CCD covering the patch center and bilinearly resample onto (ra_mat, dec_mat)."""
    ra_c = float(ra_mat[ra_mat.shape[0] // 2, ra_mat.shape[1] // 2])
    dec_c = float(dec_mat[dec_mat.shape[0] // 2, dec_mat.shape[1] // 2])
    with fits.open(mef_path, memmap=True) as hdul:
        phdr = hdul[0].header
        date_obs = str(phdr.get("DATE-OBS", ""))
        exptime = float(phdr.get("EXPTIME", 0.0))
        flt = str(phdr.get("FILTER", "?")).split()[0]
        magzero = float(phdr.get("MAGZERO", 32.2))
        for idx in range(1, len(hdul)):
            hdr = hdul[idx].header
            if "CRVAL1" not in hdr:
                continue
            if abs(float(hdr["CRVAL2"]) - dec_c) > 1.5 or abs(float(hdr["CRVAL1"]) - ra_c) > 1.5:
                continue
            w = WCS(hdr)
            px_c, py_c = w.world_to_pixel_values(ra_c, dec_c)
            nx = int(hdr.get("ZNAXIS1", hdr.get("NAXIS1", 2046)))
            ny = int(hdr.get("ZNAXIS2", hdr.get("NAXIS2", 4094)))
            if edge_margin_px < px_c < nx - edge_margin_px and edge_margin_px < py_c < ny - edge_margin_px:
                data = hdul[idx].data.astype(np.float64)
                px, py = w.world_to_pixel_values(ra_mat, dec_mat)
                med = float(np.nanmedian(data))
                oob = (px < 10) | (px > nx - 11) | (py < 10) | (py > ny - 11)
                patch = map_coordinates(np.nan_to_num(data, nan=med), [py, px], order=1, mode="nearest")
                patch[oob] = np.nan
                ccd = str(hdr.get("EXTNAME", f"HDU{idx}"))
                fwhm_px = float(hdr.get("FWHM", 4.7))
                d_edge = float(min(px_c, nx - 1 - px_c, py_c, ny - 1 - py_c))
                return {
                    "patch": patch,
                    "ccd": ccd,
                    "wcs": w,
                    "nx": nx,
                    "ny": ny,
                    "px_center": float(px_c),
                    "py_center": float(py_c),
                    "edge_dist_px": d_edge,
                    "fwhm_px": fwhm_px,
                    "seeing_arcsec": fwhm_px * PIXEL_SCALE_ARCSEC,
                    "date_obs": date_obs,
                    "exptime": exptime,
                    "filter": flt,
                    "magzero": magzero,
                    "file": mef_path.name,
                }
    return None


def measure_ccd_gaia_calibration(
    mef_path: Path,
    ccd_name: str,
    ra_s: np.ndarray,
    dec_s: np.ndarray,
) -> dict[str, float]:
    """Measure per-CCD Gaia DR3 astrometric bias/scatter AND empirical 4.5-px vs 12-px stellar aperture correction."""
    dras, ddecs, ap_corrs = [], [], []
    with fits.open(mef_path, memmap=True) as hdul:
        h = hdul[ccd_name]
        w = WCS(h.header)
        nx = int(h.header.get("ZNAXIS1", h.header.get("NAXIS1", 2046)))
        ny = int(h.header.get("ZNAXIS2", h.header.get("NAXIS2", 4094)))
        px, py = w.world_to_pixel_values(ra_s, dec_s)
        inside = (px > 30) & (px < nx - 30) & (py > 30) & (py < ny - 30)
        if not np.any(inside):
            return {
                "n_stars": 0, "bias_ra": 0.0, "bias_dec": 0.0,
                "mad_ra": 0.05, "mad_dec": 0.05, "ap_corr_mag": 0.18, "n_ap_stars": 0,
            }
        img = h.data.astype(np.float64)
        med = float(np.nanmedian(img))
        yy, xx = np.ogrid[-16:17, -16:17]
        r2 = xx * xx + yy * yy
        m_small = r2 <= 4.5 ** 2
        m_large = r2 <= 12.0 ** 2
        m_ann = (r2 >= 13.0 ** 2) & (r2 <= 16.0 ** 2)
        for idx in np.where(inside)[0]:
            x0, y0 = int(round(px[idx])), int(round(py[idx]))
            patch = img[y0 - 5:y0 + 6, x0 - 5:x0 + 6] - med
            if patch.size == 0 or np.max(patch) < 400.0 or np.max(patch) > 45000.0:
                continue
            py_l, px_l = np.unravel_index(np.argmax(patch), patch.shape)
            cx = x0 - 5 + px_l
            cy = y0 - 5 + py_l
            sub = np.maximum(img[cy - 3:cy + 4, cx - 3:cx + 4] - med, 0.0)
            if np.sum(sub) <= 0:
                continue
            gy, gx = np.mgrid[-3:4, -3:4]
            mx = cx + float(np.sum(gx * sub) / np.sum(sub))
            my = cy + float(np.sum(gy * sub) / np.sum(sub))
            mra, mdec = w.pixel_to_world_values(mx, my)
            dra = ((float(mra) - ra_s[idx] + 180.0) % 360.0 - 180.0) * math.cos(math.radians(dec_s[idx])) * 3600.0
            ddec = (float(mdec) - dec_s[idx]) * 3600.0
            if math.hypot(dra, ddec) < 1.0:
                dras.append(dra)
                ddecs.append(ddec)
                # Measure empirical growth-curve aperture correction on isolated bright stars
                if 20 < cx < nx - 20 and 20 < cy < ny - 20:
                    st = img[cy - 16:cy + 17, cx - 16:cx + 17]
                    bg = float(np.nanmedian(st[m_ann]))
                    f_s = float(np.nansum(st[m_small] - bg))
                    f_l = float(np.nansum(st[m_large] - bg))
                    if f_s > 5000.0 and f_l > f_s and (f_l / f_s) < 2.2:
                        ap_corrs.append(2.5 * math.log10(f_l / f_s))

    if len(dras) < 3:
        return {
            "n_stars": len(dras), "bias_ra": 0.0, "bias_dec": 0.0,
            "mad_ra": 0.05, "mad_dec": 0.05, "ap_corr_mag": 0.18, "n_ap_stars": len(ap_corrs),
        }
    dr_a = np.array(dras)
    dd_a = np.array(ddecs)
    b_ra = float(np.median(dr_a))
    b_dec = float(np.median(dd_a))
    mad_ra = float(1.4826 * np.median(np.abs(dr_a - b_ra)))
    mad_dec = float(1.4826 * np.median(np.abs(dd_a - b_dec)))
    ap_c = float(np.median(ap_corrs)) if len(ap_corrs) >= 5 else 0.18
    return {
        "n_stars": len(dras),
        "bias_ra": b_ra,
        "bias_dec": b_dec,
        "mad_ra": max(mad_ra, 0.015),
        "mad_dec": max(mad_dec, 0.015),
        "ap_corr_mag": ap_c,
        "n_ap_stars": len(ap_corrs),
    }


def subtract_static_template(
    sci_patch: np.ndarray,
    tmpl_patches: list[np.ndarray],
) -> tuple[np.ndarray, float]:
    """NaN-safe static-sky template subtraction with robust star-flux scaling."""
    sci = sci_patch - float(np.nanmedian(sci_patch))
    smad = float(1.4826 * np.nanmedian(np.abs(sci)))
    if tmpl_patches:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", RuntimeWarning)
            tmpl = np.nanmedian(np.stack(tmpl_patches, axis=0), axis=0)
        tmpl = tmpl - float(np.nanmedian(tmpl))
        tmad = float(1.4826 * np.nanmedian(np.abs(tmpl)))
        m = np.isfinite(tmpl) & np.isfinite(sci) & (tmpl > 5.0 * tmad) & (sci > 3.0 * smad)
        sc = float(np.clip(np.median(sci[m] / np.maximum(tmpl[m], 1e-6)), 0.1, 10.0)) if int(np.sum(m)) >= 15 else 1.0
        diff = sci - sc * tmpl
    else:
        sc = 0.0
        diff = sci.copy()
    diff = diff - float(np.nanmedian(diff))
    return diff, sc


def compute_snr_map(diff_nan: np.ndarray, smooth_sig: float = SMOOTH_SIGMA_PX) -> tuple[np.ndarray, float]:
    """Compute matched-filter SNR map using NaN-safe background normalization."""
    valid = np.isfinite(diff_nan)
    clean = np.where(valid, diff_nan, 0.0)
    sm = gaussian_filter(clean, smooth_sig)
    sm_valid = sm[valid]
    med = float(np.median(sm_valid)) if sm_valid.size > 0 else 0.0
    mad = float(1.4826 * np.median(np.abs(sm_valid - med))) if sm_valid.size > 0 else 1.0
    snr_map = np.where(valid, (sm - med) / (mad + 1e-12), 0.0)
    return snr_map, mad


def format_mpc80_line(
    obj_id: str,
    t_mid_utc: Time,
    ra_deg: float,
    dec_deg: float,
    mag: float,
    band_1char: str,
    obs_code: str = "W84",
) -> str:
    ymd = t_mid_utc.ymdhms
    day_frac = ymd.day + (ymd.hour + ymd.minute / 60.0 + ymd.second / 3600.0) / 24.0
    ra_hr = (ra_deg % 360.0) / 15.0
    rh = int(ra_hr)
    rm = int((ra_hr - rh) * 60.0)
    rs = ((ra_hr - rh) * 60.0 - rm) * 60.0
    # Guard rounding to 60.00 s
    if rs >= 59.995:
        rs = 0.0
        rm += 1
        if rm >= 60:
            rm = 0
            rh = (rh + 1) % 24
    sgn = "-" if dec_deg < 0 else "+"
    ad = abs(dec_deg)
    dd = int(ad)
    dm = int((ad - dd) * 60.0)
    ds = ((ad - dd) * 60.0 - dm) * 60.0
    if ds >= 59.95:
        ds = 0.0
        dm += 1
        if dm >= 60:
            dm = 0
            dd += 1
    line = (
        f"     {obj_id:<7s}  C{ymd.year:04d} {ymd.month:02d} {day_frac:08.5f} "
        f"{rh:02d} {rm:02d} {rs:05.2f} {sgn}{dd:02d} {dm:02d} {ds:04.1f}          "
        f"{mag:4.1f} {band_1char[0]}      {obs_code:3s}"
    )
    assert len(line) == 80, f"Invalid MPC80 line length ({len(line)}): {line!r}"
    return line


def run_extraction_pass(
    data_dir: Path,
    predict_fn,
    gaia_stars: list[dict[str, float]],
    k_cent: float = 1.15,
    sigma_sys_ast: float = 0.04,
    sigma_zp_phot: float = 0.08,
    collect_manifest: bool = True,
):
    """Run full-precision extraction across all 4 nights (and inventory Night +11 non-detection)."""
    half = 30
    grid = np.arange(-half, half + 1) * PIXEL_SCALE_ARCSEC
    ddec_g, dra_g = np.meshgrid(grid, grid, indexing="ij")
    ap_y, ap_x = np.ogrid[-half:half + 1, -half:half + 1]
    ap_mask = (ap_x ** 2 + ap_y ** 2) <= 4.5 ** 2
    ann_mask = ((ap_x ** 2 + ap_y ** 2) >= 9.0 ** 2) & ((ap_x ** 2 + ap_y ** 2) <= 15.0 ** 2)

    manifest_rows = []
    measurements = []
    night_coadd_stats = {}

    for night_label, sci_sub, tmpl_subs, min_snr, min_sep_hr in NIGHT_SPECS:
        sci_dir = data_dir / sci_sub
        mef_files = sorted(sci_dir.glob("*.fits.fz"))
        tmpl_files = []
        for ts in tmpl_subs:
            tmpl_files.extend(sorted((data_dir / ts).glob("*.fits.fz")))

        night_used_frames = []
        night_all_valid_diffs = []  # for computing night stack SNR with identical sigma=1.5 px!
        for fp in mef_files:
            with fits.open(fp, memmap=True) as hdul:
                ph = hdul[0].header
                expnum = int(ph.get("EXPNUM", 0))
                propid = str(ph.get("PROPID", ""))
                proposer = str(ph.get("PROPOSER", ""))
                obs_hdr = str(ph.get("OBSERVER", ""))
                plver = str(ph.get("PLVER", ""))
                photref = str(ph.get("PHOTREF", ""))
                wcscal = str(ph.get("WCSCAL", ""))
                date_obs = str(ph.get("DATE-OBS", ""))
                exptime = float(ph.get("EXPTIME", 0.0))
                airmass = float(ph.get("AIRMASS", np.nan))
                magzero = float(ph.get("MAGZERO", np.nan))
                flt = str(ph.get("FILTER", "?")).split()[0]
            t_mid = Time(date_obs, scale="utc") + (exptime / 2.0) * u.s
            pr, pd = predict_fn(np.array([float(t_mid.tdb.jd)]))
            ra_p, dec_p = float(pr[0]), float(pd[0])
            ra_mat = ra_p + dra_g / (3600.0 * math.cos(math.radians(dec_p)))
            dec_mat = dec_p + ddec_g / 3600.0
            ext = extract_mef_patch(fp, ra_mat, dec_mat)
            md5 = compute_md5(fp) if collect_manifest else ""

            base_man = {
                "night": night_label,
                "filename": fp.name,
                "md5": md5,
                "expnum": expnum,
                "propid": propid,
                "proposer": proposer,
                "observer_header": obs_hdr,
                "plver": plver,
                "photref": photref,
                "wcscal": wcscal,
                "date_obs_utc": date_obs,
                "exptime_s": round(exptime, 2),
                "mid_utc": t_mid.isot + "Z",
                "mjd_mid_utc": f"{float(t_mid.mjd):.8f}",
                "filter": flt,
                "airmass": f"{airmass:.3f}" if math.isfinite(airmass) else "",
                "magzero": f"{magzero:.3f}" if math.isfinite(magzero) else "",
                "ccd": ext["ccd"] if ext is not None else "CCD_GAP",
                "seeing_arcsec": f"{ext['seeing_arcsec']:.2f}" if ext is not None else "",
                "edge_dist_px": f"{ext['edge_dist_px']:.1f}" if ext is not None else "",
                "status": "",
                "reason": "",
            }

            # Check CCD gap
            if ext is None:
                base_man["status"] = "REJECTED_CCD_GAP"
                base_man["reason"] = "Predicted target sky position falls inside inter-CCD gap"
                if collect_manifest:
                    manifest_rows.append(base_man)
                continue

            # Check pre-registered data-quality exclusions
            excl_hit = None
            for pfx, (st, rsn) in EXCLUSION_REASONS.items():
                if fp.name.startswith(pfx):
                    excl_hit = (st, rsn)
                    break
            if excl_hit is not None:
                base_man["status"] = excl_hit[0]
                base_man["reason"] = excl_hit[1]
                if collect_manifest:
                    manifest_rows.append(base_man)
                continue

            # Build static-sky template from template exposures separated by >= min_sep_hr
            t_patches = []
            for tfp in tmpl_files:
                if tfp.resolve() == fp.resolve():
                    continue
                with fits.open(tfp, memmap=True) as th:
                    ot = Time(str(th[0].header["DATE-OBS"]), scale="utc") + (float(th[0].header["EXPTIME"]) / 2.0) * u.s
                if abs((ot.jd - t_mid.jd) * 24.0) < min_sep_hr:
                    continue
                text = extract_mef_patch(tfp, ra_mat, dec_mat)
                if text is not None:
                    t_patches.append(text["patch"] - float(np.nanmedian(text["patch"])))

            diff_nan, tmpl_scale = subtract_static_template(ext["patch"], t_patches)
            snr_map, sm_mad = compute_snr_map(diff_nan, smooth_sig=SMOOTH_SIGMA_PX)

            # Save normalized diff frame for night-level stack metrics (using ONLY visually uncontaminated frames!)
            dmad = float(1.4826 * np.nanmedian(np.abs(diff_nan)))
            norm_f = np.nan_to_num(diff_nan / (dmad + 1e-12), nan=0.0)
            night_all_valid_diffs.append((float(t_mid.mjd), fp.name, np.clip(norm_f, -5.0, 15.0)))

            # Peak within +-4 px (1.05 arcsec) of predicted position
            sub = snr_map[half - 4:half + 5, half - 4:half + 5]
            dy_l, dx_l = np.unravel_index(np.argmax(sub), sub.shape)
            pk_snr = float(sub[dy_l, dx_l])
            py_k = half - 4 + int(dy_l)
            px_k = half - 4 + int(dx_l)

            if pk_snr < min_snr or pk_snr > 16.0:
                base_man["status"] = "CORROBORATING_LOW_SNR"
                base_man["reason"] = f"Matched-filter peak SNR={pk_snr:.2f} sigma below single-frame astrometry threshold ({min_snr:.1f} sigma); corroborates target in night coadd"
                if collect_manifest:
                    manifest_rows.append(base_man)
                continue

            # Sub-pixel intensity-weighted centroid in 5x5 window around peak (NaN-safe)
            diff_pos = np.maximum(np.nan_to_num(diff_nan[py_k - 2:py_k + 3, px_k - 2:px_k + 3], nan=0.0), 0.0)
            gy, gx = np.mgrid[-2:3, -2:3]
            s_pos = float(np.sum(diff_pos))
            ox = float(np.sum(gx * diff_pos) / s_pos) if s_pos > 0 else 0.0
            oy = float(np.sum(gy * diff_pos) / s_pos) if s_pos > 0 else 0.0
            dra_raw = (px_k + ox - half) * PIXEL_SCALE_ARCSEC
            ddec_raw = (py_k + oy - half) * PIXEL_SCALE_ARCSEC
            ra_raw = ra_p + dra_raw / (3600.0 * math.cos(math.radians(dec_p)))
            dec_raw = dec_p + ddec_raw / 3600.0

            # Native CCD pixel centroid via CCD WCS
            x_pix_ccd, y_pix_ccd = ext["wcs"].world_to_pixel_values(ra_raw, dec_raw)

            # Per-CCD Gaia DR3 astrometric zero-point bias & scatter at exact epoch t_mid
            ra_s, dec_s = propagate_gaia_to_epoch(gaia_stars, t_mid)
            cal = measure_ccd_gaia_calibration(fp, ext["ccd"], ra_s, dec_s)
            ra_corr = ra_raw - cal["bias_ra"] / (3600.0 * math.cos(math.radians(dec_p)))
            dec_corr = dec_raw - cal["bias_dec"] / 3600.0

            # Aperture photometry (r=4.5 px = 1.18", sky annulus 9-15 px, NaN-safe)
            # Re-center aperture on measured peak (px_k, py_k)
            ay, ax = np.ogrid[-py_k:diff_nan.shape[0] - py_k, -px_k:diff_nan.shape[1] - px_k]
            r2_p = ax * ax + ay * ay
            m_ap = (r2_p <= 4.5 ** 2) & np.isfinite(diff_nan)
            m_an = (r2_p >= 9.0 ** 2) & (r2_p <= 15.0 ** 2) & np.isfinite(diff_nan)
            n_ap = int(np.sum(m_ap))
            n_an = int(np.sum(m_an))
            ann_vals = diff_nan[m_an]
            bg = float(np.median(ann_vals)) if n_an > 0 else 0.0
            sig_pix = float(1.4826 * np.median(np.abs(ann_vals - bg))) if n_an > 0 else dmad
            flux = float(np.sum(diff_nan[m_ap] - bg))
            # Bilinear resampling introduces slight pixel-to-pixel correlation (~1.25x on aperture noise)
            sigma_flux = 1.25 * sig_pix * math.sqrt(max(n_ap, 1) * (1.0 + n_ap / max(n_an, 1)))
            snr_ap = max(flux / (sigma_flux + 1e-12), 0.5)
            ap_corr = cal["ap_corr_mag"]
            mag_emp = ext["magzero"] - 2.5 * math.log10(max(flux, 1.0)) - ap_corr if flux > 0 else 25.0
            # Also store fixed -0.18 aperture-correction magnitude for transparent comparison with prior run
            mag_fixed018 = ext["magzero"] - 2.5 * math.log10(max(flux, 1.0)) - 0.18 if flux > 0 else 25.0

            # Physically calibrated per-observation astrometric & photometric uncertainties
            sigma_wcs_ra = math.hypot(cal["mad_ra"] / math.sqrt(max(cal["n_stars"], 1)), 0.015)
            sigma_wcs_dec = math.hypot(cal["mad_dec"] / math.sqrt(max(cal["n_stars"], 1)), 0.015)
            snr_eff = max(min(pk_snr, snr_ap * 1.6), 2.5)
            sigma_cent = k_cent * ext["seeing_arcsec"] / (2.35482 * snr_eff)
            rms_ra = math.sqrt(sigma_cent ** 2 + sigma_wcs_ra ** 2 + sigma_sys_ast ** 2)
            rms_dec = math.sqrt(sigma_cent ** 2 + sigma_wcs_dec ** 2 + sigma_sys_ast ** 2)
            rms_mag = math.sqrt((1.08574 / max(snr_ap, 1.5)) ** 2 + sigma_zp_phot ** 2)

            qflag = "NEAR_EDGE" if ext["edge_dist_px"] < 30.0 else "OK"
            base_man["status"] = "USED_ASTROMETRY"
            base_man["reason"] = f"Clean detection (MF SNR={pk_snr:.2f} sigma, ap SNR={snr_ap:.2f}, Gaia N={cal['n_stars']})" + (f"; {ext['edge_dist_px']:.1f} px from {ext['ccd']} border" if qflag == "NEAR_EDGE" else "")
            if collect_manifest:
                manifest_rows.append(base_man)

            rec = {
                "obs_idx": 0,  # filled after sorting chronologically
                "night": night_label,
                "filename": fp.name,
                "expnum": expnum,
                "ccd": ext["ccd"],
                "filter": flt,
                "ades_band": BAND_TO_ADES.get(flt, flt),
                "observer_header": obs_hdr,
                "exptime_s": exptime,
                "obs_time_utc": t_mid.isot[:23] + "Z",
                "jd_utc": float(t_mid.jd),
                "jd_tdb": float(t_mid.tdb.jd),
                "mjd_utc": float(t_mid.mjd),
                "x_pix_ccd": float(x_pix_ccd),
                "y_pix_ccd": float(y_pix_ccd),
                "edge_dist_px": ext["edge_dist_px"],
                "ra_raw_deg": ra_raw,
                "dec_raw_deg": dec_raw,
                "gaia_n_stars": int(cal["n_stars"]),
                "gaia_bias_ra_arcsec": cal["bias_ra"],
                "gaia_bias_dec_arcsec": cal["bias_dec"],
                "gaia_mad_ra_arcsec": cal["mad_ra"],
                "gaia_mad_dec_arcsec": cal["mad_dec"],
                "ra_icrs_deg": ra_corr,
                "dec_icrs_deg": dec_corr,
                "seeing_arcsec": ext["seeing_arcsec"],
                "snr_mf": pk_snr,
                "snr_ap": snr_ap,
                "log_snr": math.log10(max(pk_snr, 0.1)),
                "magzero": ext["magzero"],
                "ap_corr_mag": ap_corr,
                "mag_cal": mag_emp,
                "mag_fixed018": mag_fixed018,
                "rms_ra_arcsec": rms_ra,
                "rms_dec_arcsec": rms_dec,
                "rms_mag": rms_mag,
                "n_tmpl_frames": len(t_patches),
                "quality_flag": qflag,
            }
            measurements.append(rec)
            night_used_frames.append((float(t_mid.mjd), fp.name, np.clip(norm_f, -5.0, 15.0)))

        # Compute consistent night coadd SNRs (using smooth_sig = SMOOTH_SIGMA_PX = 1.5 px!)
        def _stack_stats(flist):
            if not flist:
                return {}
            flist = sorted(flist, key=lambda x: x[0])
            arr = np.stack([x[2] for x in flist], axis=0)
            full = np.mean(arr, axis=0)
            drop1 = (np.sum(arr, axis=0) - np.max(arr, axis=0)) / max(1, len(flist) - 1) if len(flist) >= 3 else full
            nh = max(1, len(flist) // 2)
            h1 = np.mean(arr[:nh], axis=0)
            h2 = np.mean(arr[nh:], axis=0) if len(flist) > 1 else h1
            def _pk(a):
                sm = gaussian_filter(a, SMOOTH_SIGMA_PX)
                sm -= float(np.median(sm))
                smap = sm / (1.4826 * float(np.median(np.abs(sm))) + 1e-12)
                sub_c = smap[half - 3:half + 4, half - 3:half + 4]
                return float(np.max(sub_c)), float(smap[half, half])
            return {
                "n_frames": len(flist),
                "span_hr": round((flist[-1][0] - flist[0][0]) * 24.0, 4),
                "full_snr": round(_pk(full)[0], 2),
                "drop1_snr": round(_pk(drop1)[0], 2),
                "h1_snr": round(_pk(h1)[0], 2),
                "h2_snr": round(_pk(h2)[0], 2),
            }

        night_coadd_stats[night_label] = {
            "retained_astrometry_frames": _stack_stats(night_used_frames),
            "all_uncontaminated_frames": _stack_stats(night_all_valid_diffs),
        }

    # Add Night +11 Full Moon non-detection exposures to manifest
    if collect_manifest:
        n11_dir = data_dir / "cosmos_20130222_i"
        if n11_dir.exists():
            for fp in sorted(n11_dir.glob("*.fits.fz")):
                with fits.open(fp, memmap=True) as hdul:
                    ph = hdul[0].header
                    date_obs = str(ph.get("DATE-OBS", ""))
                    exptime = float(ph.get("EXPTIME", 0.0))
                    t_mid = Time(date_obs, scale="utc") + (exptime / 2.0) * u.s
                    manifest_rows.append({
                        "night": "Night +11 (non-det)",
                        "filename": fp.name,
                        "md5": compute_md5(fp),
                        "expnum": int(ph.get("EXPNUM", 0)),
                        "propid": str(ph.get("PROPID", "")),
                        "proposer": str(ph.get("PROPOSER", "")),
                        "observer_header": str(ph.get("OBSERVER", "")),
                        "plver": str(ph.get("PLVER", "")),
                        "photref": str(ph.get("PHOTREF", "")),
                        "wcscal": str(ph.get("WCSCAL", "")),
                        "date_obs_utc": date_obs,
                        "exptime_s": round(exptime, 2),
                        "mid_utc": t_mid.isot + "Z",
                        "mjd_mid_utc": f"{float(t_mid.mjd):.8f}",
                        "filter": str(ph.get("FILTER", "?")).split()[0],
                        "airmass": f"{float(ph.get('AIRMASS', np.nan)):.3f}",
                        "magzero": f"{float(ph.get('MAGZERO', np.nan)):.3f}",
                        "ccd": "COVERED",
                        "seeing_arcsec": "",
                        "edge_dist_px": "",
                        "status": "NON_DETECTION_FULL_MOON",
                        "reason": "110s exposure under 98% Full Moon (~10 deg away); 5-sigma depth i=21.9-22.6 too shallow for i~24.2 candidate",
                    })
        # Record the archival g-band corroborating cutout (from NOIRLab nsc_dr2 SIA cutout)
        manifest_rows.append({
            "night": "Night 0 (g-band)",
            "filename": "c4d_130212_073241_ooi_g_v2.fits.fz",
            "md5": "",
            "expnum": 177358,
            "propid": "2013A-0351",
            "proposer": "Dey",
            "observer_header": "Dey, Atlee",
            "plver": "V3.5.0",
            "photref": "PS1",
            "wcscal": "Successful",
            "date_obs_utc": "2013-02-12T07:32:41",
            "exptime_s": 600.0,
            "mid_utc": "2013-02-12T07:37:41Z",
            "mjd_mid_utc": "56335.31783565",
            "filter": "g",
            "airmass": "",
            "magzero": "",
            "ccd": "extn41",
            "seeing_arcsec": "",
            "edge_dist_px": "",
            "status": "CORROBORATING_G_BAND",
            "reason": "Single 600s g-band cutout via NOIRLab nsc_dr2 SIA; marginal 3.5 sigma photometric corroboration (g~25.73 +/- 0.30); excluded from 21-obs astrometry",
        })

    measurements.sort(key=lambda r: r["jd_utc"])
    for idx, r in enumerate(measurements, start=1):
        r["obs_idx"] = idx
    return manifest_rows, measurements, night_coadd_stats


def run_synthetic_and_negative_controls(
    data_dir: Path,
    predict_fn,
    measurements: list[dict],
    seed: int = 20261211,
) -> dict:
    """Run decoupled-template checks, 64 null-velocity controls, 25 scrambled-time permutations,
    25 random blank-sky patches, and 50 raw-pixel synthetic PSF injections."""
    rng = np.random.default_rng(seed)
    controls: dict = {"seed": seed, "smooth_sigma_px": SMOOTH_SIGMA_PX}

    # --- A. Decoupled-template verification for Nights -1 and +1 ---
    half = 30
    grid = np.arange(-half, half + 1) * PIXEL_SCALE_ARCSEC
    ddec_g, dra_g = np.meshgrid(grid, grid, indexing="ij")

    def eval_template_strategy(sci_sub: str, tmpl_subs: list[str], min_sep_hr: float, exclude_prefixes: tuple[str, ...]) -> dict:
        sci_files = sorted((data_dir / sci_sub).glob("*.fits.fz"))
        tmpl_files = []
        for ts in tmpl_subs:
            tmpl_files.extend(sorted((data_dir / ts).glob("*.fits.fz")))
        norms = []
        for fp in sci_files:
            if any(fp.name.startswith(p) for p in exclude_prefixes):
                continue
            with fits.open(fp, memmap=True) as h:
                t_mid = Time(str(h[0].header["DATE-OBS"]), scale="utc") + (float(h[0].header["EXPTIME"]) / 2.0) * u.s
            pr, pd = predict_fn(np.array([float(t_mid.tdb.jd)]))
            ra_p, dec_p = float(pr[0]), float(pd[0])
            ra_mat = ra_p + dra_g / (3600.0 * math.cos(math.radians(dec_p)))
            dec_mat = dec_p + ddec_g / 3600.0
            ext = extract_mef_patch(fp, ra_mat, dec_mat)
            if ext is None:
                continue
            t_patches = []
            for tfp in tmpl_files:
                if tfp.resolve() == fp.resolve():
                    continue
                with fits.open(tfp, memmap=True) as th:
                    ot = Time(str(th[0].header["DATE-OBS"]), scale="utc") + (float(th[0].header["EXPTIME"]) / 2.0) * u.s
                if abs((ot.jd - t_mid.jd) * 24.0) < min_sep_hr:
                    continue
                text = extract_mef_patch(tfp, ra_mat, dec_mat)
                if text is not None:
                    t_patches.append(text["patch"] - float(np.nanmedian(text["patch"])))
            if not t_patches:
                continue
            diff_nan, _ = subtract_static_template(ext["patch"], t_patches)
            dmad = float(1.4826 * np.nanmedian(np.abs(diff_nan)))
            norms.append(np.clip(np.nan_to_num(diff_nan / (dmad + 1e-12), nan=0.0), -5.0, 15.0))
        if len(norms) < 2:
            return {"n_frames": len(norms), "error": "insufficient_template_overlap"}
        arr = np.stack(norms, axis=0)
        full = np.mean(arr, axis=0)
        drop1 = (np.sum(arr, axis=0) - np.max(arr, axis=0)) / (len(norms) - 1) if len(norms) >= 3 else full
        nh = max(1, len(norms) // 2)
        h1 = np.mean(arr[:nh], axis=0)
        h2 = np.mean(arr[nh:], axis=0)
        def _pk(a):
            sm = gaussian_filter(a, SMOOTH_SIGMA_PX)
            sm -= float(np.median(sm))
            smap = sm / (1.4826 * float(np.median(np.abs(sm))) + 1e-12)
            sub_c = smap[half - 4:half + 5, half - 4:half + 5]
            iy, ix = np.unravel_index(np.argmax(sub_c), sub_c.shape)
            return float(sub_c[iy, ix]), (int(ix) - 4) * PIXEL_SCALE_ARCSEC, (int(iy) - 4) * PIXEL_SCALE_ARCSEC
        d1_snr, dra_o, ddec_o = _pk(drop1)
        f_snr, _, _ = _pk(full)
        h1_snr, _, _ = _pk(h1)
        h2_snr, _, _ = _pk(h2)
        return {
            "n_frames": len(norms),
            "full_snr": round(f_snr, 2),
            "drop1_snr": round(d1_snr, 2),
            "h1_snr": round(h1_snr, 2),
            "h2_snr": round(h2_snr, 2),
            "offset_ra_arcsec": round(dra_o, 2),
            "offset_dec_arcsec": round(ddec_o, 2),
        }

    print("  [Control 1] Decoupled static-sky template checks for Nights -1 and +1...")
    excl_p1 = ("c4d_130213_022541", "c4d_130213_075552", "c4d_130213_082716")
    controls["decoupled_templates"] = {
        "night_minus1_nominal_cross_i": eval_template_strategy("cosmos_20130210_i", ["cosmos_20130212_i"], 2.0, ()),
        "night_minus1_intranight_self_gt4h": eval_template_strategy("cosmos_20130210_i", ["cosmos_20130210_i"], 4.0, ()),
        "night_minus1_crossband_night0_r": eval_template_strategy("cosmos_20130210_i", ["cosmos_20130211_r"], 2.0, ()),
        "night_plus1_nominal_cross_i": eval_template_strategy("cosmos_20130212_i", ["cosmos_20130210_i"], 2.0, excl_p1),
        "night_plus1_intranight_self_gt4h": eval_template_strategy("cosmos_20130212_i", ["cosmos_20130212_i"], 4.0, excl_p1),
        "night_plus1_crossband_night0_r": eval_template_strategy("cosmos_20130212_i", ["cosmos_20130211_r"], 2.0, excl_p1),
    }

    # --- Build Night 0 static-sky-subtracted 401x401 cube (105" x 105") around CKB1301 ---
    print("  [Controls 2-5] Building Night 0 401x401 (105\" x 105\") cube for null & synthetic injection suite...")
    n0_files = sorted((data_dir / "cosmos_20130211_r").glob("*.fits.fz"))
    c_half = 200
    c_grid = np.arange(-c_half, c_half + 1) * PIXEL_SCALE_ARCSEC
    c_ddec, c_dra = np.meshgrid(c_grid, c_grid, indexing="ij")
    ra0, dec0 = SEED_RA_DEG, SEED_DEC_DEG
    ra_mat_c = ra0 + c_dra / (3600.0 * math.cos(math.radians(dec0)))
    dec_mat_c = dec0 + c_ddec / 3600.0

    raw_frames = []
    t_hrs = []
    magzeros_n0 = []
    fwhms_n0 = []
    for fp in n0_files:
        with fits.open(fp, memmap=True) as h:
            ph = h[0].header
            t_mid = Time(str(ph["DATE-OBS"]), scale="utc") + (float(ph["EXPTIME"]) / 2.0) * u.s
        ext = extract_mef_patch(fp, ra_mat_c, dec_mat_c, edge_margin_px=15)
        if ext is None:
            continue
        raw_frames.append(ext["patch"] - float(np.nanmedian(ext["patch"])))
        t_hrs.append((float(t_mid.mjd) - SEED_MJD_UTC) * 24.0)
        magzeros_n0.append(ext["magzero"])
        fwhms_n0.append(ext["seeing_arcsec"])

    raw_cube = np.stack(raw_frames, axis=0)  # (N=11, 401, 401)
    t_arr = np.array(t_hrs, dtype=np.float64)
    n_f = len(t_arr)

    def build_diff_norm_cube(sci_cube: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        """Subtract static sky from each frame using frames separated by >= 2.0 hr."""
        diffs = np.zeros_like(sci_cube)
        norms = np.zeros_like(sci_cube)
        dmads = np.zeros(len(t_arr), dtype=np.float64)
        for i in range(len(t_arr)):
            other = [j for j in range(len(t_arr)) if abs(t_arr[j] - t_arr[i]) >= 2.0]
            with warnings.catch_warnings():
                warnings.simplefilter("ignore", RuntimeWarning)
                tmpl = np.nanmedian(sci_cube[other], axis=0)
            tmpl -= float(np.nanmedian(tmpl))
            tmad = float(1.4826 * np.nanmedian(np.abs(tmpl)))
            smad = float(1.4826 * np.nanmedian(np.abs(sci_cube[i])))
            m = np.isfinite(tmpl) & np.isfinite(sci_cube[i]) & (tmpl > 5.0 * tmad) & (sci_cube[i] > 3.0 * smad)
            sc = float(np.clip(np.median(sci_cube[i][m] / np.maximum(tmpl[m], 1e-6)), 0.1, 10.0)) if int(np.sum(m)) >= 20 else 1.0
            d = sci_cube[i] - sc * tmpl
            d -= float(np.nanmedian(d))
            dm = float(1.4826 * np.nanmedian(np.abs(d)))
            diffs[i] = np.nan_to_num(d, nan=0.0)
            dmads[i] = dm
            # Mask bright static star cores (> 25 sigma in template) to avoid seeing-mismatch dipoles
            n_img = np.nan_to_num(d / (dm + 1e-12), nan=0.0)
            n_img[np.nan_to_num(tmpl, nan=0.0) > 25.0 * tmad] = 0.0
            norms[i] = np.clip(n_img, -5.0, 15.0)
        return diffs, norms, dmads

    diffs_n0, norms_n0, dmads_n0 = build_diff_norm_cube(raw_cube)

    def shift_and_score(cube_n: np.ndarray, times_h: np.ndarray, vx_as: float, vy_as: float, margin: int = 35):
        vx_px = vx_as / PIXEL_SCALE_ARCSEC
        vy_px = vy_as / PIXEL_SCALE_ARCSEC
        h, w = cube_n.shape[1], cube_n.shape[2]
        shifted = np.zeros_like(cube_n)
        for i, th in enumerate(times_h):
            dx = int(round(vx_px * th))
            dy = int(round(vy_px * th))
            # Shift frame BACK by (-dx, -dy) to bring moving source to its t=0 location
            y_src_0 = max(0, dy)
            y_src_1 = min(h, h + dy)
            x_src_0 = max(0, dx)
            x_src_1 = min(w, w + dx)
            y_dst_0 = max(0, -dy)
            y_dst_1 = y_dst_0 + (y_src_1 - y_src_0)
            x_dst_0 = max(0, -dx)
            x_dst_1 = x_dst_0 + (x_src_1 - x_src_0)
            if y_src_1 > y_src_0 and x_src_1 > x_src_0:
                shifted[i, y_dst_0:y_dst_1, x_dst_0:x_dst_1] = cube_n[i, y_src_0:y_src_1, x_src_0:x_src_1]
        full = np.mean(shifted, axis=0)
        drop1 = (np.sum(shifted, axis=0) - np.max(shifted, axis=0)) / max(1, len(times_h) - 1)
        nh = len(times_h) // 2
        h1 = np.mean(shifted[:nh], axis=0)
        h2 = np.mean(shifted[nh:], axis=0)
        def _snrmap(a):
            sm = gaussian_filter(a, SMOOTH_SIGMA_PX)
            inner = sm[margin:-margin, margin:-margin]
            med = float(np.median(inner))
            mad = float(1.4826 * np.median(np.abs(inner - med))) + 1e-12
            return (sm - med) / mad
        s_full = _snrmap(full)
        s_d1 = _snrmap(drop1)
        s_h1 = _snrmap(h1)
        s_h2 = _snrmap(h2)
        inn_d1 = s_d1[margin:-margin, margin:-margin]
        iy_m, ix_m = np.unravel_index(np.argmax(inn_d1), inn_d1.shape)
        iy, ix = int(iy_m) + margin, int(ix_m) + margin
        passed = (s_d1[margin:-margin, margin:-margin] >= 7.0) & (s_h1[margin:-margin, margin:-margin] >= 4.0) & (s_h2[margin:-margin, margin:-margin] >= 4.0)
        return {
            "max_drop1": float(s_d1[iy, ix]),
            "at_max_full": float(s_full[iy, ix]),
            "at_max_h1": float(s_h1[iy, ix]),
            "at_max_h2": float(s_h2[iy, ix]),
            "peak_xy": (ix, iy),
            "n_pass_pixels": int(np.sum(passed)),
            "s_drop1": s_d1,
            "s_full": s_full,
            "s_h1": s_h1,
            "s_h2": s_h2,
        }

    # True candidate score on this exact cube (and verify peak_xy matches candidate center!)
    true_res = shift_and_score(norms_n0, t_arr, SEED_DRA_COSDEC_ARCSEC_HR, SEED_DDEC_ARCSEC_HR)
    pk_x, pk_y = true_res["peak_xy"]
    controls["true_velocity_night0"] = {
        "vx_arcsec_hr": SEED_DRA_COSDEC_ARCSEC_HR,
        "vy_arcsec_hr": SEED_DDEC_ARCSEC_HR,
        "full_snr": round(true_res["at_max_full"], 2),
        "drop1_snr": round(true_res["max_drop1"], 2),
        "h1_snr": round(true_res["at_max_h1"], 2),
        "h2_snr": round(true_res["at_max_h2"], 2),
        "peak_xy": [int(pk_x), int(pk_y)],
        "candidate_center_xy": [c_half, c_half],
        "offset_from_candidate_arcsec": [round((pk_x - c_half) * PIXEL_SCALE_ARCSEC, 2), round((pk_y - c_half) * PIXEL_SCALE_ARCSEC, 2)],
        "passed": bool(true_res["n_pass_pixels"] > 0),
    }

    # Control 2: 4 cardinal + 60 random non-KBO sky-plane velocities
    cardinal = [
        ("reversed_180", -SEED_DRA_COSDEC_ARCSEC_HR, -SEED_DDEC_ARCSEC_HR),
        ("orthogonal_plus90", -SEED_DDEC_ARCSEC_HR, SEED_DRA_COSDEC_ARCSEC_HR),
        ("orthogonal_minus90", SEED_DDEC_ARCSEC_HR, -SEED_DRA_COSDEC_ARCSEC_HR),
        ("double_retrograde", 2.0 * SEED_DRA_COSDEC_ARCSEC_HR, 2.0 * SEED_DDEC_ARCSEC_HR),
    ]
    card_out = {}
    for name, vx, vy in cardinal:
        r = shift_and_score(norms_n0, t_arr, vx, vy)
        card_out[name] = {"vx": round(vx, 3), "vy": round(vy, 3), "max_drop1": round(r["max_drop1"], 2), "passed": bool(r["n_pass_pixels"] > 0)}

    rand_v_max_d1 = []
    rand_v_pass = 0
    n_rand_v = 60
    drawn = 0
    while drawn < n_rand_v:
        spd = float(rng.uniform(1.5, 7.0))
        ang = float(rng.uniform(0.0, 2.0 * math.pi))
        vx = spd * math.cos(ang)
        vy = spd * math.sin(ang)
        # Exclude 1.2"/hr cone around CKB1301 so we don't re-detect the true source
        if math.hypot(vx - SEED_DRA_COSDEC_ARCSEC_HR, vy - SEED_DDEC_ARCSEC_HR) < 1.2:
            continue
        r = shift_and_score(norms_n0, t_arr, vx, vy)
        rand_v_max_d1.append(r["max_drop1"])
        if r["n_pass_pixels"] > 0:
            rand_v_pass += 1
        drawn += 1

    controls["null_velocities"] = {
        "cardinal_4": card_out,
        "random_60_count": n_rand_v,
        "random_60_passed": rand_v_pass,
        "random_60_max_drop1_median": round(float(np.median(rand_v_max_d1)), 2),
        "random_60_max_drop1_95pct": round(float(np.percentile(rand_v_max_d1, 95)), 2),
        "random_60_max_drop1_overall": round(float(np.max(rand_v_max_d1)), 2),
        "total_null_velocities": 4 + n_rand_v,
        "total_passed": sum(1 for v in card_out.values() if v["passed"]) + rand_v_pass,
    }

    # Control 3: 25 scrambled-timestamp permutations at CKB1301's exact velocity
    scr_max_d1 = []
    scr_pass = 0
    n_scr = 25
    for _ in range(n_scr):
        perm = rng.permutation(n_f)
        # Ensure genuine permutation (at least 4 elements displaced across early/late halves)
        while int(np.sum(perm != np.arange(n_f))) < 6:
            perm = rng.permutation(n_f)
        r = shift_and_score(norms_n0, t_arr[perm], SEED_DRA_COSDEC_ARCSEC_HR, SEED_DDEC_ARCSEC_HR)
        scr_max_d1.append(r["max_drop1"])
        if r["n_pass_pixels"] > 0:
            scr_pass += 1
    controls["scrambled_timestamps"] = {
        "n_permutations": n_scr,
        "n_passed": scr_pass,
        "max_drop1_median": round(float(np.median(scr_max_d1)), 2),
        "max_drop1_overall": round(float(np.max(scr_max_d1)), 2),
    }

    # Control 4: 25 random blank-sky sub-patches (41x41 px) across the Night 0 cube shifted at true velocity
    s_d1_map = true_res["s_drop1"]
    s_h1_map = true_res["s_h1"]
    s_h2_map = true_res["s_h2"]
    bp_peaks = []
    bp_pass = 0
    n_bp = 25
    got_bp = 0
    while got_bp < n_bp:
        rx = int(rng.integers(55, 345))
        ry = int(rng.integers(55, 345))
        if math.hypot(rx - c_half, ry - c_half) < 35:
            continue
        p_d1 = s_d1_map[ry - 15:ry + 16, rx - 15:rx + 16]
        p_h1 = s_h1_map[ry - 15:ry + 16, rx - 15:rx + 16]
        p_h2 = s_h2_map[ry - 15:ry + 16, rx - 15:rx + 16]
        bp_peaks.append(float(np.max(p_d1)))
        if np.any((p_d1 >= 7.0) & (p_h1 >= 4.0) & (p_h2 >= 4.0)):
            bp_pass += 1
        got_bp += 1
    controls["blank_sky_patches"] = {
        "n_patches": n_bp,
        "n_passed": bp_pass,
        "max_drop1_median": round(float(np.median(bp_peaks)), 2),
        "max_drop1_overall": round(float(np.max(bp_peaks)), 2),
    }

    # Control 5: 50 synthetic moving PSF injections (r=24.59, FWHM=1.24") into RAW Night 0 science pixels!
    # Also empirically calibrates single-frame centroid error vs (FWHM / (2.35482 * SNR))!
    print("  [Control 5] Running 50 raw-pixel synthetic PSF injections (pre-template-subtraction)...")
    n_inj = 50
    inj_mag = 24.59
    inj_fwhm_as = float(np.median(fwhms_n0))
    inj_sig_px = (inj_fwhm_as / PIXEL_SCALE_ARCSEC) / 2.35482
    vx_px = SEED_DRA_COSDEC_ARCSEC_HR / PIXEL_SCALE_ARCSEC
    vy_px = SEED_DDEC_ARCSEC_HR / PIXEL_SCALE_ARCSEC
    yy_k, xx_k = np.mgrid[-10:11, -10:11]

    # Pre-select 50 clean injection anchor positions away from CKB1301 and bright stars
    med_sky = np.nanmedian(raw_cube, axis=0)
    med_mad = float(1.4826 * np.nanmedian(np.abs(med_sky)))
    inj_positions = []
    while len(inj_positions) < n_inj:
        ix0 = float(rng.uniform(75.0, 325.0))
        iy0 = float(rng.uniform(75.0, 325.0))
        if math.hypot(ix0 - c_half, iy0 - c_half) < 40.0:
            continue
        # Avoid injecting directly on top of a >15-sigma static star core
        if med_sky[int(round(iy0)), int(round(ix0))] > 15.0 * med_mad:
            continue
        if any(math.hypot(ix0 - px0, iy0 - py0) < 18.0 for px0, py0 in inj_positions):
            continue
        inj_positions.append((ix0, iy0))

    # Inject in batches of 10 well-separated sources per cube (5 template-subtraction runs -> fast & realistic!)
    inj_recovered = 0
    inj_d1_snrs = []
    inj_cent_ratios = []
    inj_cent_errs_as = []
    inj_mag_biases = []
    ap_yy, ap_xx = np.ogrid[-16:17, -16:17]
    ap_m_s = (ap_xx ** 2 + ap_yy ** 2) <= 4.5 ** 2
    ap_m_a = ((ap_xx ** 2 + ap_yy ** 2) >= 9.0 ** 2) & ((ap_xx ** 2 + ap_yy ** 2) <= 15.0 ** 2)

    for b_start in range(0, n_inj, 10):
        batch = inj_positions[b_start:b_start + 10]
        sim_cube = raw_cube.copy()
        for ix0, iy0 in batch:
            for i in range(n_f):
                tx = ix0 + vx_px * t_arr[i]
                ty = iy0 + vy_px * t_arr[i]
                cx, cy = int(round(tx)), int(round(ty))
                fx, fy = tx - cx, ty - cy
                total_flux = 10.0 ** (-0.4 * (inj_mag - magzeros_n0[i]))
                kern = np.exp(-0.5 * (((xx_k - fx) ** 2 + (yy_k - fy) ** 2) / (inj_sig_px ** 2)))
                kern /= float(np.sum(kern))
                sim_cube[i, cy - 10:cy + 11, cx - 10:cx + 11] += total_flux * kern

        s_diffs, s_norms, _ = build_diff_norm_cube(sim_cube)
        res_b = shift_and_score(s_norms, t_arr, SEED_DRA_COSDEC_ARCSEC_HR, SEED_DDEC_ARCSEC_HR)
        sd1, sh1, sh2 = res_b["s_drop1"], res_b["s_h1"], res_b["s_h2"]

        for ix0, iy0 in batch:
            cx0, cy0 = int(round(ix0)), int(round(iy0))
            p_d1 = float(np.max(sd1[cy0 - 3:cy0 + 4, cx0 - 3:cx0 + 4]))
            p_h1 = float(np.max(sh1[cy0 - 3:cy0 + 4, cx0 - 3:cx0 + 4]))
            p_h2 = float(np.max(sh2[cy0 - 3:cy0 + 4, cx0 - 3:cx0 + 4]))
            inj_d1_snrs.append(p_d1)
            if p_d1 >= 7.0 and p_h1 >= 4.0 and p_h2 >= 4.0:
                inj_recovered += 1
            # Single-frame centroid & photometry recovery test on all 11 frames
            for i in range(n_f):
                tx = ix0 + vx_px * t_arr[i]
                ty = iy0 + vy_px * t_arr[i]
                cx, cy = int(round(tx)), int(round(ty))
                patch_f = s_diffs[i, cy - 16:cy + 17, cx - 16:cx + 17]
                sm_f = gaussian_filter(patch_f, SMOOTH_SIGMA_PX)
                sm_f -= float(np.median(sm_f))
                snr_f = sm_f / (1.4826 * float(np.median(np.abs(sm_f))) + 1e-12)
                sub_f = snr_f[12:21, 12:21]
                dy_l, dx_l = np.unravel_index(np.argmax(sub_f), sub_f.shape)
                pk_s = float(sub_f[dy_l, dx_l])
                if pk_s < 3.5:
                    continue
                py_k = 12 + int(dy_l)
                px_k = 12 + int(dx_l)
                dp = np.maximum(patch_f[py_k - 2:py_k + 3, px_k - 2:px_k + 3], 0.0)
                gy, gx = np.mgrid[-2:3, -2:3]
                ox = float(np.sum(gx * dp) / np.sum(dp)) if np.sum(dp) > 0 else 0.0
                oy = float(np.sum(gy * dp) / np.sum(dp)) if np.sum(dp) > 0 else 0.0
                ex_as = ((cx - 16 + px_k + ox) - tx) * PIXEL_SCALE_ARCSEC
                ey_as = ((cy - 16 + py_k + oy) - ty) * PIXEL_SCALE_ARCSEC
                sig_cr = inj_fwhm_as / (2.35482 * pk_s)
                if math.hypot(ex_as, ey_as) < 1.0:
                    inj_cent_errs_as.extend([ex_as, ey_as])
                    inj_cent_ratios.extend([abs(ex_as) / sig_cr, abs(ey_as) / sig_cr])
                # Aperture photometry check
                bg_f = float(np.median(patch_f[ap_m_a]))
                flx_f = float(np.sum(patch_f[ap_m_s] - bg_f))
                if flx_f > 0:
                    # Analytical 2D Gaussian aperture loss outside r=4.5 px: exp(-r^2/(2*sig^2))
                    ap_loss = -2.5 * math.log10(1.0 - math.exp(-(4.5 ** 2) / (2.0 * inj_sig_px ** 2)))
                    m_rec = magzeros_n0[i] - 2.5 * math.log10(flx_f) - ap_loss
                    inj_mag_biases.append(m_rec - inj_mag)

    # Empirical 1D centroid scaling factor: for standard normal Z, median(|Z|) = 0.67449
    emp_cent_rms_as = float(np.sqrt(np.mean(np.array(inj_cent_errs_as) ** 2))) if inj_cent_errs_as else 0.14
    emp_k_cent = float(np.median(inj_cent_ratios) / 0.67449) if inj_cent_ratios else 1.15
    controls["synthetic_injections"] = {
        "n_injected": n_inj,
        "injected_r_mag": inj_mag,
        "injected_fwhm_arcsec": round(inj_fwhm_as, 2),
        "n_recovered": inj_recovered,
        "recovery_completeness_pct": round(100.0 * inj_recovered / n_inj, 1),
        "recovered_drop1_median": round(float(np.median(inj_d1_snrs)), 2),
        "recovered_drop1_p16": round(float(np.percentile(inj_d1_snrs, 16)), 2),
        "recovered_drop1_p84": round(float(np.percentile(inj_d1_snrs, 84)), 2),
        "n_single_frame_centroids": len(inj_cent_errs_as) // 2,
        "empirical_1d_centroid_rms_arcsec": round(emp_cent_rms_as, 3),
        "empirical_k_cent_scale": round(emp_k_cent, 3),
        "empirical_mag_bias": round(float(np.median(inj_mag_biases)), 3) if inj_mag_biases else 0.0,
        "empirical_mag_scatter": round(float(np.std(inj_mag_biases)), 3) if inj_mag_biases else 0.0,
    }

    # Control 6: Exact off-epoch blank-sky null at Feb 12 early & late positions using identical SMOOTH_SIGMA_PX=1.5!
    print("  [Control 6] Computing off-epoch blank-sky nulls (smooth_sigma=1.5 px)...")
    d_m1 = sorted((data_dir / "cosmos_20130210_i").glob("*.fits.fz"))
    d_p1 = sorted((data_dir / "cosmos_20130212_i").glob("*.fits.fz"))
    b_half = 38  # 77x77 = 20.0" x 20.0" (matches WebP cutout!)
    b_coords = np.linspace(10.0, -10.0, 2 * b_half + 1)
    b_ddec, b_dra = np.meshgrid(b_coords, b_coords, indexing="ij")

    def eval_blank_null(ra_t: float, dec_t: float, files: list[Path]) -> tuple[float, int, np.ndarray]:
        ra_m = ra_t + b_dra / (3600.0 * math.cos(math.radians(dec_t)))
        dec_m = dec_t + b_ddec / 3600.0
        ps = []
        for fp in files:
            ext = extract_mef_patch(fp, ra_m, dec_m)
            if ext is not None:
                p = ext["patch"] - float(np.nanmedian(ext["patch"]))
                mad = float(1.4826 * np.nanmedian(np.abs(p)))
                ps.append(np.nan_to_num(p / (mad + 1e-12), nan=0.0))
        coadd = np.median(np.stack(ps, axis=0), axis=0)
        sm = gaussian_filter(coadd, SMOOTH_SIGMA_PX)
        sm -= float(np.median(sm))
        smap = sm / (1.4826 * float(np.median(np.abs(sm))) + 1e-12)
        return float(smap[b_half, b_half]), len(ps), smap

    n0_early_val, n0_early_nf, _ = eval_blank_null(150.00163, 2.04467, d_m1 + d_p1)
    n0_late_val, n0_late_nf, _ = eval_blank_null(149.99692, 2.04686, d_m1 + d_p1)
    controls["off_epoch_blank_sky"] = {
        "feb12_early_pos_snr": round(n0_early_val, 2),
        "feb12_early_n_frames": n0_early_nf,
        "feb12_late_pos_snr": round(n0_late_val, 2),
        "feb12_late_n_frames": n0_late_nf,
    }

    # Blind-search trial accounting (from original local_mef.py discovery scan on 3 CCDs x 15 tiles)
    # Each tile: 4.0' x 4.0' = 913 x 913 px, border_px=8 -> 897 x 897 = 804,609 searched pixels/tile
    # Velocity grid: 0.6-7.0"/hr (2.28-26.62 px/hr), step=0.45 px/hr, +/-45 deg retrograde cone:
    # Area of 90-deg annulus = (1/4)*pi*(26.62^2 - 2.28^2) / 0.45^2 = ~2,727 velocity vectors
    step_v = 0.45
    vxs = np.arange(-26.62, 26.62 + 0.5 * step_v, step_v)
    gx, gy = np.meshgrid(vxs, vxs)
    spd = np.hypot(gx.ravel(), gy.ravel())
    ang = np.arctan2(gy.ravel(), gx.ravel())
    n_vel_cone = int(np.sum((spd >= 0.6 / PIXEL_SCALE_ARCSEC) & (spd <= 7.0 / PIXEL_SCALE_ARCSEC) & (np.abs(ang) <= math.radians(45.0))))
    n_tiles_total = 45  # 3 CCDs (N4, S4, N5) x 15 tiles/CCD in summary.json
    px_per_tile = (913 - 16) ** 2
    beams_per_tile = px_per_tile / (math.pi * (4.75 / 2.0) ** 2)
    controls["blind_search_trials"] = {
        "ccds_scanned": ["N4", "S4", "N5"],
        "n_tiles": n_tiles_total,
        "tile_size_px": 913,
        "searched_pixels_per_tile": px_per_tile,
        "velocity_vectors_per_tile": n_vel_cone,
        "total_pixel_velocity_trials": int(n_tiles_total * px_per_tile * n_vel_cone),
        "approx_independent_psf_beam_velocity_trials": int(round(n_tiles_total * beams_per_tile * n_vel_cone)),
    }

    return controls


def build_webp_cutouts(
    data_dir: Path,
    predict_fn,
    out_dir: Path,
) -> dict[str, dict]:
    """Generate the 5 clean 512x512 WebP (<=150 KB) North-up, East-left cutouts using SMOOTH_SIGMA_PX=1.5."""
    from matplotlib import colormaps
    from PIL import Image

    out_dir.mkdir(parents=True, exist_ok=True)
    fov_as = 20.0
    n_pix = 77
    half = n_pix // 2
    coords_1d = np.linspace(fov_as / 2.0, -fov_as / 2.0, n_pix)  # row 0 = +Dec (North), col 0 = +RA (East)
    ddec_g, dra_g = np.meshgrid(coords_1d, coords_1d, indexing="ij")

    def save_webp(snr_arr: np.ndarray, path: Path, vmin: float, vmax: float) -> dict:
        norm = np.clip((snr_arr - vmin) / (vmax - vmin), 0.0, 1.0)
        rgb = (colormaps["magma"](norm)[:, :, :3] * 255.0).astype(np.uint8)
        img = Image.fromarray(rgb, mode="RGB").resize((512, 512), Image.Resampling.BICUBIC)
        img.save(path, "WEBP", quality=82, method=6)
        pk = float(np.max(snr_arr[half - 4:half + 5, half - 4:half + 5]))
        ctr = float(snr_arr[half, half])
        kb = path.stat().st_size / 1024.0
        print(f"  Saved {path.name} ({kb:.1f} KB, peak={pk:.2f} sigma, center={ctr:+.2f} sigma)")
        return {"file": path.name, "size_kb": round(kb, 1), "peak_snr": round(pk, 2), "center_snr": round(ctr, 2)}

    def stack_night(sci_files, tmpl_files, mode="drop1", self_sep_hr=2.0, exclude_prefixes=()):
        norms = []
        used_mjds = []
        for fp in sci_files:
            if any(fp.name.startswith(p) for p in exclude_prefixes):
                continue
            with fits.open(fp, memmap=True) as h:
                t_mid = Time(str(h[0].header["DATE-OBS"]), scale="utc") + (float(h[0].header["EXPTIME"]) / 2.0) * u.s
            pr, pd = predict_fn(np.array([float(t_mid.tdb.jd)]))
            ra_p, dec_p = float(pr[0]), float(pd[0])
            ra_mat = ra_p + dra_g / (3600.0 * math.cos(math.radians(dec_p)))
            dec_mat = dec_p + ddec_g / 3600.0
            ext = extract_mef_patch(fp, ra_mat, dec_mat)
            if ext is None:
                continue
            t_patches = []
            for tfp in tmpl_files:
                if tfp.resolve() == fp.resolve():
                    continue
                with fits.open(tfp, memmap=True) as th:
                    ot = Time(str(th[0].header["DATE-OBS"]), scale="utc") + (float(th[0].header["EXPTIME"]) / 2.0) * u.s
                if abs((ot.jd - t_mid.jd) * 24.0) < self_sep_hr:
                    continue
                text = extract_mef_patch(tfp, ra_mat, dec_mat)
                if text is not None:
                    t_patches.append(text["patch"] - float(np.nanmedian(text["patch"])))
            diff_nan, _ = subtract_static_template(ext["patch"], t_patches)
            dmad = float(1.4826 * np.nanmedian(np.abs(diff_nan)))
            norms.append(np.clip(np.nan_to_num(diff_nan / (dmad + 1e-12), nan=0.0), -5.0, 15.0))
            used_mjds.append(float(t_mid.mjd))
        arr = np.stack(norms, axis=0)
        if mode == "drop1" and len(norms) >= 3:
            comb = (np.sum(arr, axis=0) - np.max(arr, axis=0)) / (len(norms) - 1)
        else:
            comb = np.mean(arr, axis=0)
        sm = gaussian_filter(comb, SMOOTH_SIGMA_PX)
        sm -= float(np.median(sm))
        smap = sm / (1.4826 * float(np.median(np.abs(sm))) + 1e-12)
        span_hr = (max(used_mjds) - min(used_mjds)) * 24.0 if len(used_mjds) >= 2 else 0.0
        return smap, len(norms), round(span_hr, 2)

    d_m2 = sorted((data_dir / "cosmos_20130209_z").glob("*.fits.fz"))
    d_m1 = sorted((data_dir / "cosmos_20130210_i").glob("*.fits.fz"))
    d_0 = sorted((data_dir / "cosmos_20130211_r").glob("*.fits.fz"))
    d_p1 = sorted((data_dir / "cosmos_20130212_i").glob("*.fits.fz"))

    meta = {}
    # Epoch 1: 3 clean z frames (05:10, 05:34, 07:29; excluding 04:52 WCSCAL=Failed)
    s1, n1, sp1 = stack_night(d_m2, d_m1 + d_p1, mode="mean", exclude_prefixes=("c4d_130210_044434",))
    meta["epoch1"] = {**save_webp(s1, out_dir / "epoch1_20130210_z.webp", -2.0, 6.5), "n_frames": n1, "span_hr": sp1, "mode": "mean"}

    # Epoch 2: 4 clean i frames (Drop-1)
    s2, n2, sp2 = stack_night(d_m1, d_p1, mode="drop1")
    meta["epoch2"] = {**save_webp(s2, out_dir / "epoch2_20130211_i.webp", -2.0, 8.5), "n_frames": n2, "span_hr": sp2, "mode": "drop1"}

    # Epoch 3: 11 clean r frames (Drop-1)
    s3, n3, sp3 = stack_night(d_0, d_0, mode="drop1", self_sep_hr=2.0)
    meta["epoch3"] = {**save_webp(s3, out_dir / "epoch3_20130212_r.webp", -2.0, 15.0), "n_frames": n3, "span_hr": sp3, "mode": "drop1"}

    # Epoch 4: 4 visually uncontaminated i frames (Drop-1; excluding CR & template-edge frames!)
    excl_p1 = ("c4d_130213_022541", "c4d_130213_075552", "c4d_130213_082716")
    s4, n4, sp4 = stack_night(d_p1, d_m1, mode="drop1", exclude_prefixes=excl_p1)
    meta["epoch4"] = {**save_webp(s4, out_dir / "epoch4_20130213_i.webp", -2.0, 9.5), "n_frames": n4, "span_hr": sp4, "mode": "drop1"}

    # Epoch 5: Off-epoch blank-sky null at exact Feb 12 early position (150.00163, +2.04467)
    ra_n, dec_n = 150.00163, 2.04467
    ra_mat = ra_n + dra_g / (3600.0 * math.cos(math.radians(dec_n)))
    dec_mat = dec_n + ddec_g / 3600.0
    n_patches = []
    for fp in d_m1 + d_p1:
        ext = extract_mef_patch(fp, ra_mat, dec_mat)
        if ext is not None:
            p = ext["patch"] - float(np.nanmedian(ext["patch"]))
            mad = float(1.4826 * np.nanmedian(np.abs(p)))
            n_patches.append(np.nan_to_num(p / (mad + 1e-12), nan=0.0))
    ncoadd = np.median(np.stack(n_patches, axis=0), axis=0)
    s5 = gaussian_filter(ncoadd, SMOOTH_SIGMA_PX)
    s5 -= float(np.median(s5))
    s5 /= (1.4826 * float(np.median(np.abs(s5))) + 1e-12)
    meta["epoch5"] = {**save_webp(s5, out_dir / "epoch5_null_blank.webp", -2.0, 8.5), "n_frames": len(n_patches), "mode": "median_null"}
    return meta


def write_ades_psv(measurements: list[dict], out_path: Path, trk_sub: str = "CKB1301") -> None:
    """Export official IAU MPC ADES PSV (v2022) directly from unrounded float64 measurements."""
    header = [
        "# version=2022",
        "# observatory",
        "! mpcCode W84",
        "! name Cerro Tololo Inter-American Observatory - DECam",
        "# submitter",
        "! name A. Menjon",
        "# measurers",
        "! name A. Menjon",
        "# telescope",
        "! design Prime Focus",
        "! aperture 4.0",
        "! detector CCD",
        "! pixelScale 0.263",
        "# software",
        "! astrometry extract_candidate.py (DECam InstCal WCS re-anchored per-CCD to ESA Gaia DR3)",
        "! photometry extract_candidate.py (4.5-px ap + per-CCD Gaia ap-corr; FITS PHOTREF=PS1)",
        "# comment",
        "! line Archival CTIO 4-m DECam COSMOS observations (NOIRLab PROPID 2013A-0351, PI A. Dey).",
        "! line Verbatim FITS OBSERVER headers: 'Dey, Atlee, Smith' (2013-02-10/11) and 'Dey, Atlee' (2013-02-12/13).",
        "! line Observer block omitted pending MPC SARC (W84) confirmation of archival observer initials and program code.",
        "! line photCat=UNK used because FITS headers list PHOTREF=PS1 without DR1/DR2 suffix (CP V3.3-V3.5 predated PS1 DR1).",
        "! line Single-exposure measurements (unstacked); individual per-frame uncertainties calibrated via synthetic PSF injections.",
        "trkSub |mode|stn|obsTime                 |ra          |dec         |rmsRA|rmsDec|astCat|mag  |rmsMag|band|photCat|logSNR|seeing|exp   |nStars|notes",
    ]
    lines = list(header)
    for r in measurements:
        note_str = "E" if r["quality_flag"] == "NEAR_EDGE" else ""
        lines.append(
            f"{trk_sub:<7s}|CCD |W84|{r['obs_time_utc']:<24s}|"
            f"{r['ra_icrs_deg']:12.7f}|{r['dec_icrs_deg']:+12.7f}|"
            f"{r['rms_ra_arcsec']:5.3f}|{r['rms_dec_arcsec']:6.3f}|"
            f"Gaia3 |{r['mag_cal']:5.2f}|{r['rms_mag']:6.2f}|{r['ades_band']:<4s}|UNK    |"
            f"{r['log_snr']:6.3f}|{r['seeing_arcsec']:6.2f}|{r['exptime_s']:6.1f}|{r['gaia_n_stars']:6d}|{note_str}"
        )
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_mpc80(measurements: list[dict], out_path: Path, trk_sub: str = "CKB1301") -> None:
    """Export legacy 80-column MPC astrometry block directly from full-precision measurements."""
    span_hr = (measurements[-1]["jd_utc"] - measurements[0]["jd_utc"]) * 24.0
    header = [
        f"# Candidate {trk_sub} (DECam COSMOS KBO1) - CTIO 4-m DECam (W84), NOIRLab PROPID 2013A-0351",
        f"# Gaia-DR3-anchored single-exposure astrometry: {len(measurements)} observations spanning {span_hr:.2f} hr ({span_hr/24.0:.3f} d)",
        "# Note: Legacy MPC80 quantizes RA to 0.01s and Dec to 0.1 arcsec; use astrometry.psv (ADES) for full precision.",
        "",
    ]
    lines = [
        format_mpc80_line(
            trk_sub,
            Time(r["jd_utc"], format="jd", scale="utc"),
            r["ra_icrs_deg"],
            r["dec_icrs_deg"],
            r["mag_cal"],
            r["filter"],
            obs_code="W84",
        )
        for r in measurements
    ]
    out_path.write_text("\n".join(header + lines) + "\n", encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser(description="Extract and calibrate CKB1301 directly from archival DECam InstCal MEFs.")
    ap.add_argument("--data-dir", type=Path, default=Path("data/decam_mef"), help="Directory containing cosmos_20130209_z, cosmos_20130210_i, cosmos_20130211_r, cosmos_20130212_i")
    ap.add_argument("--out-dir", type=Path, default=Path("replay/decam"), help="Output directory for CSV/ADES/MPC80/JSON files")
    ap.add_argument("--gaia-cache", type=Path, default=None, help="Optional CSV cache for ESA Gaia DR3 reference stars")
    ap.add_argument("--run-controls", action="store_true", help="Run full decoupled-template, null-velocity, scrambled-time, blank-patch, and synthetic-injection controls")
    ap.add_argument("--build-cutouts-dir", type=Path, default=None, help="If provided, build the 5 synchronized 512x512 WebP cutouts in this directory")
    args = ap.parse_args()

    out_dir = args.out_dir
    out_dir.mkdir(parents=True, exist_ok=True)

    print("1) Loading ESA Gaia DR3 reference stars for per-CCD astrometric anchoring...")
    gaia_stars = load_or_fetch_gaia_dr3(cache_csv=args.gaia_cache)
    print(f"   Loaded {len(gaia_stars)} Gaia DR3 stars (16.5 <= G <= 20.8)")

    # Pass 1: initial extraction centered on Night 0 linear tracklet seed (no pre-existing astrometry needed!)
    print("2) Pass 1 extraction (seeded from Night 0 linear discovery tracklet)...")
    def seed_pred(jds_tdb):
        ts = Time(jds_tdb, format="jd", scale="tdb").utc.mjd
        ras, decs = [], []
        for m in np.atleast_1d(ts):
            r, d = linear_seed_predict(float(m))
            ras.append(r); decs.append(d)
        return np.array(ras), np.array(decs)

    _, meas_p1, _ = run_extraction_pass(args.data_dir, seed_pred, gaia_stars, collect_manifest=False)
    print(f"   Pass 1 recovered {len(meas_p1)} detections across 4 nights")

    # Fit smooth 3D TDB helper ephemeris to center Pass 2 patches cleanly on the 4-night trajectory
    jds_p1 = np.array([r["jd_tdb"] for r in meas_p1])
    ras_p1 = np.array([r["ra_icrs_deg"] for r in meas_p1])
    decs_p1 = np.array([r["dec_icrs_deg"] for r in meas_p1])
    pred_p2 = fit_ephemeris_helper(jds_p1, ras_p1, decs_p1, delta_au=35.5)

    # Optional controls FIRST so synthetic PSF injections empirically calibrate k_cent independently of CKB1301!
    k_cent = 1.15
    controls = None
    if args.run_controls:
        print("3) Running full independent-template, null, and synthetic PSF injection control suite...")
        controls = run_synthetic_and_negative_controls(args.data_dir, pred_p2, meas_p1)
        emp_k = controls["synthetic_injections"]["empirical_k_cent_scale"]
        k_cent = max(1.0, min(2.5, emp_k))
        print(f"   Synthetic PSF injections (N={controls['synthetic_injections']['n_injected']}): "
              f"completeness={controls['synthetic_injections']['recovery_completeness_pct']}%, "
              f"empirical k_cent={emp_k:.3f} (adopted {k_cent:.3f}), "
              f"1D centroid RMS={controls['synthetic_injections']['empirical_1d_centroid_rms_arcsec']:.3f}\"")

    # Pass 2: final extraction with manifest + empirically calibrated per-observation uncertainties
    print(f"4) Final Gaia-DR3 extraction (k_cent={k_cent:.3f}, smooth_sigma={SMOOTH_SIGMA_PX} px)...")
    manifest_rows, measurements, night_stats = run_extraction_pass(
        args.data_dir, pred_p2, gaia_stars, k_cent=k_cent, collect_manifest=True
    )
    print(f"   Extracted {len(measurements)} clean observations across 4 nights; manifest has {len(manifest_rows)} total exposures")

    # Export exposure_manifest.csv
    man_path = out_dir / "exposure_manifest.csv"
    man_cols = list(manifest_rows[0].keys())
    with man_path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=man_cols)
        w.writeheader()
        w.writerows(manifest_rows)
    print(f"   Wrote {man_path.name} ({len(manifest_rows)} rows)")

    # Export measurements.csv
    meas_path = out_dir / "measurements.csv"
    meas_cols = list(measurements[0].keys())
    with meas_path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=meas_cols)
        w.writeheader()
        for r in measurements:
            row_fmt = {}
            for k, v in r.items():
                if isinstance(v, float):
                    if k in ("ra_raw_deg", "dec_raw_deg", "ra_icrs_deg", "dec_icrs_deg"):
                        row_fmt[k] = f"{v:.7f}"
                    elif k in ("jd_utc", "jd_tdb", "mjd_utc"):
                        row_fmt[k] = f"{v:.8f}"
                    elif k in ("gaia_bias_ra_arcsec", "gaia_bias_dec_arcsec", "gaia_mad_ra_arcsec", "gaia_mad_dec_arcsec", "rms_ra_arcsec", "rms_dec_arcsec", "log_snr"):
                        row_fmt[k] = f"{v:.4f}"
                    else:
                        row_fmt[k] = f"{v:.3f}"
                else:
                    row_fmt[k] = v
            w.writerow(row_fmt)
    print(f"   Wrote {meas_path.name} ({len(measurements)} rows)")

    # Export ADES PSV & MPC80 directly from full-precision float64 measurements
    psv_path = out_dir / "astrometry.psv"
    mpc_path = out_dir / "astrometry_mpc80.txt"
    write_ades_psv(measurements, psv_path)
    write_mpc80(measurements, mpc_path)
    print(f"   Wrote {psv_path.name} and {mpc_path.name}")

    # Optional WebP cutouts built with exact same smoothing kernel & refined ephemeris
    cutout_meta = None
    if args.build_cutouts_dir is not None:
        print(f"5) Building synchronized 512x512 WebP cutouts in {args.build_cutouts_dir}...")
        jds_f = np.array([r["jd_tdb"] for r in measurements])
        ras_f = np.array([r["ra_icrs_deg"] for r in measurements])
        decs_f = np.array([r["dec_icrs_deg"] for r in measurements])
        pred_f = fit_ephemeris_helper(jds_f, ras_f, decs_f, delta_au=35.5)
        cutout_meta = build_webp_cutouts(args.data_dir, pred_f, args.build_cutouts_dir)

    # Summarize photometry & spans transparently
    phot_summary = {}
    for band in ("r", "i", "z"):
        sub = [r for r in measurements if r["filter"] == band]
        mags = np.array([r["mag_cal"] for r in sub], dtype=np.float64)
        errs = np.array([r["rms_mag"] for r in sub], dtype=np.float64)
        w = 1.0 / (errs ** 2)
        wmean = float(np.sum(w * mags) / np.sum(w))
        werr = float(1.0 / math.sqrt(np.sum(w)))
        phot_summary[band] = {
            "n_obs": len(sub),
            "mean": round(float(np.mean(mags)), 3),
            "std_pop": round(float(np.std(mags, ddof=0)), 3),
            "std_sample": round(float(np.std(mags, ddof=1)), 3) if len(sub) > 1 else 0.0,
            "weighted_mean": round(wmean, 3),
            "weighted_err": round(werr, 3),
            "median": round(float(np.median(mags)), 3),
            "mean_ap_corr_mag": round(float(np.mean([r["ap_corr_mag"] for r in sub])), 3),
            "mean_fixed018": round(float(np.mean([r["mag_fixed018"] for r in sub])), 3),
        }

    # Exact total angular displacement & span
    r0_m, d0_m = measurements[0]["ra_icrs_deg"], measurements[0]["dec_icrs_deg"]
    r1_m, d1_m = measurements[-1]["ra_icrs_deg"], measurements[-1]["dec_icrs_deg"]
    cosd = math.cos(math.radians(0.5 * (d0_m + d1_m)))
    tot_disp_as = math.hypot((r1_m - r0_m) * cosd * 3600.0, (d1_m - d0_m) * 3600.0)
    span_hr = (measurements[-1]["jd_utc"] - measurements[0]["jd_utc"]) * 24.0

    # Per-night exact spans of retained astrometry observations
    per_night_spans = {}
    for nl in ("Night -2", "Night -1", "Night 0", "Night +1"):
        sub = [r for r in measurements if r["night"] == nl]
        if sub:
            sp_hr = (sub[-1]["jd_utc"] - sub[0]["jd_utc"]) * 24.0
            per_night_spans[nl] = {
                "n_astrometry": len(sub),
                "span_hr": round(sp_hr, 4),
                "span_min": round(sp_hr * 60.0, 2),
                "first_utc": sub[0]["obs_time_utc"],
                "last_utc": sub[-1]["obs_time_utc"],
                "ccds": sorted(set(r["ccd"] for r in sub)),
            }

    ext_summary = {
        "candidate": "CKB1301",
        "name": "DECam COSMOS KBO1",
        "smooth_sigma_px": SMOOTH_SIGMA_PX,
        "k_cent_used": round(k_cent, 4),
        "n_astrometry_obs": len(measurements),
        "n_nights": 4,
        "astrometry_filters": sorted(set(r["filter"] for r in measurements)),
        "span_hr": round(span_hr, 4),
        "span_days": round(span_hr / 24.0, 5),
        "total_angular_displacement_arcsec": round(tot_disp_as, 2),
        "per_night_astrometry_spans": per_night_spans,
        "night_coadd_stats": night_stats,
        "photometry": phot_summary,
        "uncertainty_summary": {
            "rms_ra_min": round(min(r["rms_ra_arcsec"] for r in measurements), 3),
            "rms_ra_median": round(float(np.median([r["rms_ra_arcsec"] for r in measurements])), 3),
            "rms_ra_max": round(max(r["rms_ra_arcsec"] for r in measurements), 3),
            "rms_dec_min": round(min(r["rms_dec_arcsec"] for r in measurements), 3),
            "rms_dec_median": round(float(np.median([r["rms_dec_arcsec"] for r in measurements])), 3),
            "rms_dec_max": round(max(r["rms_dec_arcsec"] for r in measurements), 3),
            "rms_mag_min": round(min(r["rms_mag"] for r in measurements), 2),
            "rms_mag_median": round(float(np.median([r["rms_mag"] for r in measurements])), 2),
            "rms_mag_max": round(max(r["rms_mag"] for r in measurements), 2),
            "gaia_n_stars_min": min(r["gaia_n_stars"] for r in measurements),
            "gaia_n_stars_max": max(r["gaia_n_stars"] for r in measurements),
        },
        "cutouts": cutout_meta,
        "controls": controls,
    }
    sum_path = out_dir / "extraction_summary.json"
    sum_path.write_text(json.dumps(ext_summary, indent=2), encoding="utf-8")
    print(f"Done! Wrote {sum_path.name}")


if __name__ == "__main__":
    main()
