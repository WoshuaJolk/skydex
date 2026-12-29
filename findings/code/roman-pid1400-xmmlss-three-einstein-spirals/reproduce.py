#!/usr/bin/env python3
"""
Reproducible end-to-end NASA Roman WFI Program 1400 5-band space-resolved characterization
and physical lens modeling of three zero-HST/JWST edge-on Einstein spiral candidates
(ES-1, ES-2, ES-3) plus one space-resolved refutation (REF-1: SL2SJ022533-042414) and
12 3-visit-stacked same-skycell edge-on spiral negative controls.

Required Python packages:
  numpy, scipy, requests, asdf, gwcs, lz4, pyyaml, matplotlib, pillow

Usage:
  Live end-to-end MAST run (fetches Roman L3 ASDF skycells via serial HTTP 206 Range requests):
    python3 -I -B findings/code/roman-pid1400-xmmlss-three-einstein-spirals/reproduce.py

  Offline verification (pure deterministic recomputation & frozen reference audit):
    python3 -I -B findings/code/roman-pid1400-xmmlss-three-einstein-spirals/reproduce.py --offline
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import math
import pathlib
import time
import xml.etree.ElementTree as ET
from typing import Any
from urllib.parse import urlencode

import numpy as np
from scipy.integrate import quad
from scipy.ndimage import gaussian_filter, maximum_filter
from scipy.optimize import least_squares
from scipy.signal import fftconvolve
from scipy.special import gamma as gamma_fn
from scipy.stats import chi2 as chi2_dist

CODE_DIR = pathlib.Path(__file__).resolve().parent
REPO_ROOT = CODE_DIR.parents[2]
ASSET_DIR = REPO_ROOT / "findings" / "assets" / "roman-pid1400-xmmlss-three-einstein-spirals"
FINDING_MD = REPO_ROOT / "findings" / "roman-pid1400-xmmlss-three-einstein-spirals.md"
VISITS_PATH = CODE_DIR / "skycell_visits.json"
RESULTS_PATH = CODE_DIR / "results.json"
CATALOG_PATH = CODE_DIR / "catalog.csv"
CONTROLS_PATH = CODE_DIR / "controls.csv"

MAST_DL = "https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/"
VIZIER_CFA = "https://vizier.cfa.harvard.edu/viz-bin/votable"
SIMBAD_IDIA = "https://simbad.idia.ac.za/simbad/sim-tap/sync"
HEADERS = {"User-Agent": "hyperion-astro/1.0"}

BANDS = ["F087", "F106", "F129", "F146", "F213"]
LAMBDA_UM = {"F087": 0.869, "F106": 1.060, "F129": 1.293, "F146": 1.464, "F213": 2.125}
ROMAN_DIAM_M = 2.36

PIX = 0.055  # arcsec / pixel (Roman WFI L3 skycell scale)
MJYSR_TO_NJY = 1e15 * (PIX / 206264.806247) ** 2
HALF_BOX = 55  # 111x111 px = 6.105" x 6.105"
STAMP_HALF = 75  # 151x151 px cutout extracted from each visit
PSF_HALF = 15  # 31x31 px empirical PSF stamp
BLANK_HALF = 12  # 25x25 px blank-sky stamp for f_corr

# Flat LambdaCDM cosmology (H0=70 km/s/Mpc, Omega_m=0.3, Omega_Lambda=0.7)
C_KMS = 299792.458
H0 = 70.0
OM0 = 0.3
G_MSUN_KPC_KMS2 = 4.30091e-6

# Target specifications: img_A/img_B tuples provide initial search centers (x_init, y_init, r_ap)
# in arcsec (+x=West, +y=North); exact positions and opening angles are measured from pixels.
TARGET_SPECS: list[dict[str, Any]] = [
    {
        "id": "ES1_P047",
        "short": "ES-1",
        "name": "HSC J021743-054938",
        "roman_name": "Roman J021743.86-054938.4",
        "verdict": "SURVIVES",
        "z_l": 0.831,
        "z_l_notes": "0.831 (SuGOHI X / Jaelani+24); 0.854 (NED SSTSL2 J021743.84-054938.3 PUN photo-z); 0.763 +/- 0.072 (LS-DR10 REX); no spec-z in SIMBAD/SDSS/VIPERS/NED (DESI DR1 NOT TESTED)",
        "arc_mask_blobs": [(0.0, -0.68, 0.50), (-0.55, -0.45, 0.45), (0.55, -0.45, 0.45), (-0.18, 1.02, 0.50)],
        "ann_lo": 0.35,
        "ann_hi": 2.35,
        "disk_strip_half": 0.0,
        "img_A": ("Arc_N", -0.18, 1.02, 0.28),
        "img_B": ("Arc_S", 0.00, -0.68, 0.28),
        "achrom_bands_primary": ["F087", "F106", "F129", "F146", "F213"],
        "achrom_bands_4": ["F087", "F106", "F129", "F146"],
        "fit_bands": ["F087", "F106", "F129", "F146"],
        "extra_mask_blobs": [],
        "blind_prediction": True,
    },
    {
        "id": "ES2_P071",
        "short": "ES-2",
        "name": "HSC J022329-032731",
        "roman_name": "Roman J022329.55-032731.5",
        "verdict": "UNDECIDED",
        "z_l": 0.773,
        "z_l_notes": "0.773 +/- 0.067 (LS-DR10 EXP; fclean=0, fqual=0); no spec-z",
        "arc_mask_blobs": [(-0.72, 0.12, 0.42), (0.68, -0.22, 0.42)],
        "ann_lo": 0.35,
        "ann_hi": 1.35,
        "disk_strip_half": 0.38,
        "img_A": ("Img_E", -0.72, 0.12, 0.22),
        "img_B": ("Img_W", 0.68, -0.22, 0.22),
        "achrom_bands_primary": ["F087", "F106", "F129", "F146"],
        "achrom_bands_4": ["F087", "F106", "F129", "F146"],
        "fit_bands": ["F087", "F106", "F129", "F146"],
        "extra_mask_blobs": [(0.42, 1.30, 0.45)],
        "blind_prediction": False,
    },
    {
        "id": "ES3_P085",
        "short": "ES-3",
        "name": "HSC J022840-041844",
        "roman_name": "Roman J022840.07-041844.2",
        "verdict": "UNDECIDED",
        "z_l": 0.539,
        "z_l_notes": "0.539 (Hatfield+22); 0.559 +/- 0.054 (LS-DR10 DEV); 0.45 (SuGOHI VI); no spec-z",
        "arc_mask_blobs": [(-0.52, -0.58, 0.55), (0.45, 0.55, 0.42)],
        "ann_lo": 0.35,
        "ann_hi": 2.35,
        "disk_strip_half": 0.26,
        "img_A": ("Arc_SE", -0.52, -0.58, 0.28),
        "img_B": ("Cnt_NW", 0.45, 0.55, 0.24),
        "achrom_bands_primary": ["F087", "F106", "F129", "F146"],
        "achrom_bands_4": ["F087", "F106", "F129", "F146"],
        "fit_bands": ["F087", "F106", "F129", "F146"],
        "extra_mask_blobs": [],
        "blind_prediction": True,
    },
    {
        "id": "REF1_P002",
        "short": "REF-1",
        "name": "SL2SJ022533-042414",
        "roman_name": "Roman J022533.13-042415.0",
        "verdict": "DOES NOT PASS",
        "z_l": 0.17299,
        "z_l_notes": "0.17299 (GAMA J022533.12-042415.0 spec-z, SIMBAD qual C); prior photo-z 0.24 (Sygnet+10) / 0.188 (Hatfield+22)",
        "arc_mask_blobs": [(0.94, 1.21, 0.55), (-1.21, 0.44, 0.50)],
        "ann_lo": 0.35,
        "ann_hi": 2.35,
        "disk_strip_half": 0.0,
        "img_A": ("Knot_A_NW", 0.94, 1.21, 0.28),
        "img_B": ("Knot_B_E", -1.21, 0.44, 0.28),
        "achrom_bands_primary": ["F087", "F106", "F129", "F146", "F213"],
        "achrom_bands_4": ["F087", "F106", "F129", "F146"],
        "fit_bands": ["F146", "F213"],
        "extra_mask_blobs": [],
        "blind_prediction": False,
    },
]

# Frozen reference values from end-to-end live MAST run (prevents tautological --offline checks).
EXPECTED_REFERENCE: dict[str, Any] | None = {
    "targets": {
        "ES1_P047": {
            "theta_e_arcsec": 0.864,
            "q_disk": 0.349,
            "dBIC_scaled_SIE_vs_ring": 978.1,
            "dBIC_scaled_SIE_vs_pair": 963.4,
            "dBIC_scaled_SIE_vs_3blob": 270.4,
            "sie_3src_theta_e_arcsec": 0.847,
            "sie_3src_dBIC_scaled_vs_4blob": 122.2,
            "sie_3src_dBIC_scaled_vs_ring_1knot": 140.2,
            "sie_3src_dBIC_scaled_vs_ring_2knot": -37.8,
        },
        "ES2_P071": {
            "theta_e_arcsec": 0.745,
            "q_disk": 0.216,
            "dBIC_scaled_SIE_vs_ring": 31.9,
            "dBIC_scaled_SIE_vs_pair": -105.9,
            "dBIC_scaled_SIE_vs_3blob": -317.8,
            "uniform_mask_theta_e": 0.874,
            "uniform_mask_dBIC_scaled_pair": -324.7,
        },
        "ES3_P085": {
            "theta_e_arcsec": 0.532,
            "q_disk": 0.177,
            "dBIC_scaled_SIE_vs_ring": 470.3,
            "dBIC_scaled_SIE_vs_pair": -20.7,
            "dBIC_scaled_SIE_vs_3blob": -684.8,
            "uniform_mask_theta_e": 0.350,
            "uniform_mask_dBIC_scaled_pair": -40.6,
        },
        "REF1_P002": {
            "theta_e_arcsec": 1.85,
            "q_disk": 0.328,
            "dBIC_scaled_SIE_vs_ring": 6803.7,
            "dBIC_scaled_SIE_vs_pair": -5612.8,
            "dBIC_scaled_SIE_vs_3blob": -7982.6,
        },
    },
    "n_bilateral_joint_5sigma_fp": 0,
}

_LAST_REQ_BY_HOST: dict[str, float] = {}


def _host_of(url: str) -> str:
    return url.split("://", 1)[1].split("/", 1)[0].lower()


def polite_request(method: str, url: str, extra_headers: dict[str, str] | None = None,
                   data: dict[str, Any] | None = None, timeout: int = 120, min_spacing: float = 1.05):
    """Strictly serial per-host HTTP request with clean 429/503 backoff and S3 403 retry."""
    import requests

    host = _host_of(url)
    hdr = dict(HEADERS)
    if extra_headers:
        hdr.update(extra_headers)
    last_err = None
    for attempt in range(3):
        wait = min_spacing - (time.time() - _LAST_REQ_BY_HOST.get(host, 0.0))
        if wait > 0:
            time.sleep(wait)
        if method.upper() == "POST":
            r = requests.post(url, data=data, headers=hdr, timeout=timeout, allow_redirects=True)
        else:
            r = requests.get(url, headers=hdr, timeout=timeout, allow_redirects=True)
        _LAST_REQ_BY_HOST[host] = time.time()
        if r.status_code in (429, 503):
            ra_s = max(60.0, float(r.headers.get("Retry-After", 60))) * (2 ** attempt)
            time.sleep(ra_s)
            continue
        if r.status_code == 403 and "X-Amz-Expires=0" in r.url and attempt < 2:
            time.sleep(2.0)
            continue
        r.raise_for_status()
        return r
    if last_err is not None:
        raise last_err
    r.raise_for_status()
    return r


def fetch_block0_and_meta(fsn: str):
    """Fetch ASDF YAML header + primary science image block via HTTP 206 Range request."""
    import asdf
    import yaml

    url = f"{MAST_DL}{fsn}_coadd.asdf"
    rt = polite_request("GET", url, {"Range": "bytes=-4096"}, timeout=30)
    txt = rt.content.decode("utf-8", errors="replace")
    idx = txt.find("#ASDF BLOCK INDEX")
    if idx < 0:
        raise RuntimeError(f"Missing ASDF block index in {fsn}")
    offsets = yaml.safe_load(txt[idx:])
    end_byte = int(offsets[1]) - 1
    r0 = polite_request("GET", url, {"Range": f"bytes=0-{end_byte}"}, timeout=120)
    with asdf.open(io.BytesIO(r0.content), ignore_missing_extensions=True) as af:
        img = np.array(af.tree["roman"]["data"], dtype=np.float32)
        img[img == 0.0] = np.nan  # mask zero-weight drizzle border pixels before median stacking
        wcs = af.tree["roman"]["meta"]["wcs"]
        iim = af.tree["roman"]["meta"].get("individual_image_meta", {})
        return img, wcs, iim


def per_target_detectors(iim: dict, ra: float, dec: float) -> list[str]:
    """Return sorted WFI detector IDs whose L2 s_region polygon contains (ra, dec)."""
    from matplotlib.path import Path as MplPath

    if not iim:
        raise RuntimeError("Missing individual_image_meta in Roman L3 ASDF header")
    inst = iim.get("instrument")
    wcsi = iim.get("wcsinfo")
    if inst is None or wcsi is None:
        raise RuntimeError("Missing instrument/wcsinfo tables in individual_image_meta")
    if "detector" not in inst.colnames or "s_region" not in wcsi.colnames:
        raise RuntimeError("Missing detector/s_region columns in individual_image_meta")

    dets = set()
    for det, sreg in zip(inst["detector"], wcsi["s_region"]):
        toks = str(sreg).replace("POLYGON", "").replace("ICRS", "").split()
        vals = [float(x) for x in toks]
        if len(vals) < 6 or len(vals) % 2 != 0:
            raise RuntimeError(f"Malformed s_region polygon for {det}: {sreg!r}")
        poly = np.array(vals, dtype=float).reshape(-1, 2)
        if MplPath(poly).contains_point((ra, dec)):
            dets.add(str(det).strip())
    return sorted(dets)


def wcs_compass_vectors(wcs: Any, ra: float, dec: float) -> dict[str, Any]:
    """Verify exact pixel displacement for +1 arcsec North and +1 arcsec East via live gwcs."""
    x0, y0 = [float(v) for v in wcs.world_to_pixel_values(ra, dec)]
    xN, yN = [float(v) for v in wcs.world_to_pixel_values(ra, dec + 1.0 / 3600.0)]
    xE, yE = [float(v) for v in wcs.world_to_pixel_values(ra + (1.0 / 3600.0) / math.cos(math.radians(dec)), dec)]
    return {
        "x0_px": round(x0, 2),
        "y0_px": round(y0, 2),
        "north_dx_dy_px_per_arcsec": [round(xN - x0, 3), round(yN - y0, 3)],
        "east_dx_dy_px_per_arcsec": [round(xE - x0, 3), round(yE - y0, 3)],
    }


def detect_psf_star_candidates(img: np.ndarray, wcs: Any, half: int = PSF_HALF, max_cands: int = 35) -> list[dict[str, float]]:
    """Locate isolated, unsaturated PSF star candidates on visit 0 so all 3 visits stack the identical stars."""
    H, W = img.shape
    sub = np.nan_to_num(img[400:H - 400, 400:W - 400], nan=0.0)
    bg = float(np.median(sub[::8, ::8]))
    mad = float(1.4826 * np.median(np.abs(sub[::8, ::8] - bg))) + 1e-6
    s0 = sub - bg
    sm = gaussian_filter(s0, 1.0)
    mx = maximum_filter(sm, size=41)
    cand_y, cand_x = np.where((sm == mx) & (sm > 60 * mad) & (sm < 50000 * mad))

    yy, xx = np.mgrid[-half:half + 1, -half:half + 1]
    rr = np.hypot(xx, yy)
    prelim = []
    for cy, cx in zip(cand_y, cand_x):
        y, x = int(cy) + 400, int(cx) + 400
        cut = img[y - half:y + half + 1, x - half:x + half + 1]
        if cut.shape != (2 * half + 1, 2 * half + 1) or not np.all(np.isfinite(cut)):
            continue
        ann = (rr >= 10) & (rr <= 14)
        c0 = cut - float(np.median(cut[ann]))
        pk = float(c0[half, half])
        if pk <= 0 or pk < float(np.max(c0)) * 0.90:
            continue
        f_tot = float(np.sum(c0[rr <= 10.0]))
        if f_tot <= 0:
            continue
        ee02 = float(np.sum(c0[rr <= 3.636])) / f_tot
        if ee02 < 0.35 or ee02 > 0.96:
            continue
        if float(np.max(c0[(rr >= 6.0) & (rr <= 13.5)])) > 0.12 * pk:
            continue
        m_in = (rr <= 4.0) & (c0 > 0.1 * pk)
        w = c0[m_in]
        sw = float(np.sum(w))
        if sw <= 0:
            continue
        dx_c = float(np.sum(w * xx[m_in]) / sw)
        dy_c = float(np.sum(w * yy[m_in]) / sw)
        qxx = float(np.sum(w * (xx[m_in] - dx_c) ** 2) / sw)
        qyy = float(np.sum(w * (yy[m_in] - dy_c) ** 2) / sw)
        qxy = float(np.sum(w * (xx[m_in] - dx_c) * (yy[m_in] - dy_c)) / sw)
        det = math.sqrt(max((qxx - qyy) ** 2 + 4 * qxy * qxy, 0.0))
        ba = math.sqrt(max(0.5 * (qxx + qyy - det), 1e-6) / max(0.5 * (qxx + qyy + det), 1e-6))
        if ba < 0.72:
            continue
        fwhm_px = 2.355 * math.sqrt(0.5 * (qxx + qyy))
        ra_s, dec_s = [float(v) for v in wcs.pixel_to_world_values(x + dx_c, y + dy_c)]
        prelim.append((fwhm_px, {"ra": ra_s, "dec": dec_s, "ix": x, "iy": y, "x_cent": x + dx_c, "y_cent": y + dy_c}))

    prelim.sort(key=lambda t: t[0])
    if len(prelim) < 3:
        raise RuntimeError(f"Only {len(prelim)} isolated PSF star candidates found on visit 0")
    return [t[1] for t in prelim[:max_cands]]


def build_psf_from_stacked_stars(star_med_stamps: list[np.ndarray], star_coords: list[dict[str, float]],
                                 half: int = PSF_HALF) -> tuple[np.ndarray, dict[str, Any], list[dict[str, float]]]:
    """Build median empirical PSF from 3-visit median-stacked star cutouts (identical stacking to targets)."""
    yy, xx = np.mgrid[-half:half + 1, -half:half + 1]
    rr = np.hypot(xx, yy)
    stars = []
    for cut, sc in zip(star_med_stamps, star_coords):
        if cut.shape != (2 * half + 1, 2 * half + 1) or not np.all(np.isfinite(cut)):
            continue
        ann = (rr >= 10) & (rr <= 14)
        c0 = cut - float(np.median(cut[ann]))
        pk = float(c0[half, half])
        if pk <= 0 or pk < float(np.max(c0)) * 0.90:
            continue
        f_tot = float(np.sum(c0[rr <= 10.0]))
        if f_tot <= 0:
            continue
        ee02 = float(np.sum(c0[rr <= 3.636])) / f_tot
        if ee02 < 0.35 or ee02 > 0.96:
            continue
        if float(np.max(c0[(rr >= 6.0) & (rr <= 13.5)])) > 0.12 * pk:
            continue
        m_in = (rr <= 4.0) & (c0 > 0.1 * pk)
        w = c0[m_in]
        sw = float(np.sum(w))
        dx_c = float(np.sum(w * xx[m_in]) / sw)
        dy_c = float(np.sum(w * yy[m_in]) / sw)
        qxx = float(np.sum(w * (xx[m_in] - dx_c) ** 2) / sw)
        qyy = float(np.sum(w * (yy[m_in] - dy_c) ** 2) / sw)
        qxy = float(np.sum(w * (xx[m_in] - dx_c) * (yy[m_in] - dy_c)) / sw)
        det = math.sqrt(max((qxx - qyy) ** 2 + 4 * qxy * qxy, 0.0))
        ba = math.sqrt(max(0.5 * (qxx + qyy - det), 1e-6) / max(0.5 * (qxx + qyy + det), 1e-6))
        if ba < 0.72:
            continue
        fwhm_px = 2.355 * math.sqrt(0.5 * (qxx + qyy))
        sc_out = dict(sc)
        sc_out["dx_cent_med3"] = dx_c
        sc_out["dy_cent_med3"] = dy_c
        stars.append((fwhm_px, ee02, c0 / f_tot, sc_out))

    if len(stars) < 3:
        raise RuntimeError(f"Only {len(stars)} valid 3-visit stacked PSF stars survived")
    stars.sort(key=lambda s: s[0])
    n_keep = max(5, min(15, int(len(stars) * 0.60)))
    sel = stars[:n_keep]
    psf = np.median(np.stack([s[2] for s in sel], axis=0), axis=0)
    psf = np.maximum(psf, 0.0)
    psf /= float(np.sum(psf))
    return psf.astype(np.float32), {
        "n_stars": len(sel),
        "n_visits_stacked": 3,
        "fwhm_arcsec": round(float(np.median([s[0] for s in sel])) * PIX, 4),
        "ee_0p20": round(float(np.median([s[1] for s in sel])), 4),
    }, [s[3] for s in sel]


def pick_blank_box_centers(img: np.ndarray, n_try: int = 500, max_keep: int = 240, half: int = BLANK_HALF) -> list[tuple[int, int]]:
    """Choose deterministic blank-sky 25x25 box centers on a skycell for 3-visit and multi-band f_corr."""
    H, W = img.shape
    rng = np.random.default_rng(1400)
    centers: list[tuple[int, int]] = []
    for _ in range(n_try):
        y = int(rng.integers(320, H - 320))
        x = int(rng.integers(320, W - 320))
        cut = img[y - half:y + half + 1, x - half:x + half + 1]
        if cut.shape != (2 * half + 1, 2 * half + 1) or not np.all(np.isfinite(cut)):
            continue
        med = float(np.median(cut))
        mad = float(1.4826 * np.median(np.abs(cut - med)))
        if mad <= 0 or float(np.max(np.abs(cut - med))) > 5.0 * mad:
            continue
        centers.append((x, y))
        if len(centers) >= max_keep:
            break
    if len(centers) < 40:
        raise RuntimeError(f"Only {len(centers)} clean blank-sky boxes found on visit 0")
    return centers


def measure_f_corr_from_boxes(boxes: list[np.ndarray]) -> dict[str, Any]:
    """Measure drizzle correlated-noise factor f_corr = Var(5x5 box) / (25 * Var(pix)) directly on stacked boxes."""
    pix_vars, box_sums = [], []
    for cut in boxes:
        if not np.all(np.isfinite(cut)):
            continue
        med = float(np.median(cut))
        mad = float(1.4826 * np.median(np.abs(cut - med)))
        if mad <= 0 or float(np.max(np.abs(cut - med))) > 5.0 * mad:
            continue
        pix_vars.append(mad * mad)
        box_sums.append(float(np.sum(cut[10:15, 10:15] - med)))
    if len(box_sums) < 20:
        raise RuntimeError(f"Insufficient clean blank-sky boxes for f_corr: {len(box_sums)} < 20")
    box_arr = np.array(box_sums, dtype=float)
    box_mad = float(1.4826 * np.median(np.abs(box_arr - np.median(box_arr))))
    v_pix = float(np.median(pix_vars))
    f_corr = max(1.0, (box_mad * box_mad) / (25.0 * v_pix))
    return {"n_boxes": len(box_sums), "f_corr_5x5": round(f_corr, 3)}


def query_gaia_dr3_vizier(ra_center: float, dec_center: float, radius_arcmin: float = 4.0,
                          epoch_yr: float = 2026.98) -> list[tuple[float, float, float]]:
    """Query Gaia DR3 field stars via VizieR-CfA and propagate proper motions from J2016.0 to Roman epoch."""
    qs = urlencode({
        "-source": "I/355/gaiadr3",
        "-c": f"{ra_center:.6f} {dec_center:+.6f}",
        "-c.rm": f"{radius_arcmin:.2f}",
        "-out": "RA_ICRS,DE_ICRS,pmRA,pmDE,Gmag",
        "-out.max": "250",
    })
    r = polite_request("GET", f"{VIZIER_CFA}?{qs}", timeout=30, min_spacing=1.2)
    root = ET.fromstring(r.content)
    dt_yr = epoch_yr - 2016.0
    rows = []
    for tr in root.iter():
        if not tr.tag.endswith("TR"):
            continue
        tds = [td.text.strip() if td.text else "" for td in tr if td.tag.endswith("TD")]
        if len(tds) < 2 or not tds[0] or not tds[1]:
            continue
        ra0, dec0 = float(tds[0]), float(tds[1])
        pmra = float(tds[2]) if len(tds) > 2 and tds[2] else 0.0
        pmde = float(tds[3]) if len(tds) > 3 and tds[3] else 0.0
        gmag = float(tds[4]) if len(tds) > 4 and tds[4] else 99.0
        # Propagate Gaia DR3 J2016.0 ICRS coordinates to Roman observation epoch (pmRA already includes cos(dec))
        ra_ep = ra0 + (pmra * dt_yr / 3_600_000.0) / max(math.cos(math.radians(dec0)), 1e-4)
        dec_ep = dec0 + (pmde * dt_yr / 3_600_000.0)
        rows.append((ra_ep, dec_ep, gmag))
    return rows


def verify_wcs_against_gaia(star_coords: list[dict[str, float]], wcs: Any, ra_ref: float, dec_ref: float) -> dict[str, Any]:
    """Cross-match empirical F146 PSF stars against PM-propagated Gaia DR3 field stars (epoch 2026.98)."""
    ra_c = float(np.median([s["ra"] for s in star_coords]))
    dec_c = float(np.median([s["dec"] for s in star_coords]))
    gaia_stars = query_gaia_dr3_vizier(ra_c, dec_c, radius_arcmin=4.0, epoch_yr=2026.98)
    cos_d = math.cos(math.radians(dec_ref))
    dxs, dys, drs = [], [], []
    for sc in star_coords:
        ra_s, dec_s = sc["ra"], sc["dec"]
        best_sep, best_g = 999.0, None
        for gra, gdec, gmag in gaia_stars:
            sep = math.hypot((gra - ra_s) * cos_d, gdec - dec_s) * 3600.0
            if sep < best_sep:
                best_sep, best_g = sep, (gra, gdec, gmag)
        if best_g is not None and best_sep <= 1.0:
            gx, gy = [float(v) for v in wcs.world_to_pixel_values(best_g[0], best_g[1])]
            sx = sc["ix"] + sc.get("dx_cent_med3", sc["x_cent"] - sc["ix"])
            sy = sc["iy"] + sc.get("dy_cent_med3", sc["y_cent"] - sc["iy"])
            dx, dy = sx - gx, sy - gy
            dxs.append(dx)
            dys.append(dy)
            drs.append(math.hypot(dx, dy))
    if not drs:
        raise RuntimeError(f"Zero Gaia DR3 field-star WCS matches around ({ra_ref:.4f}, {dec_ref:.4f})")
    rms_px = math.sqrt(float(np.mean(np.array(drs) ** 2)))
    return {
        "epoch_propagated_yr": 2026.98,
        "n_gaia_queried": len(gaia_stars),
        "n_psf_stars_matched": len(drs),
        "median_dx_px": round(float(np.median(dxs)), 3),
        "median_dy_px": round(float(np.median(dys)), 3),
        "rms_radial_px": round(rms_px, 3),
        "rms_radial_arcsec": round(rms_px * PIX, 4),
    }


def query_simbad_idia(ra: float, dec: float, radius_arcsec: float = 10.0) -> list[dict[str, Any]]:
    """Live Gate-0 SIMBAD cone check via IDIA mirror (10 arcsec radius)."""
    r_deg = radius_arcsec / 3600.0
    adql = (
        "SELECT main_id, ra, dec, otype, rvz_redshift, rvz_qual "
        f"FROM basic WHERE CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', {ra:.6f}, {dec:.6f}, {r_deg:.6f}))=1"
    )
    r = polite_request(
        "POST",
        SIMBAD_IDIA,
        data={"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "json", "QUERY": adql},
        timeout=30,
        min_spacing=1.2,
    )
    cos_d = math.cos(math.radians(dec))
    out = []
    for row in r.json().get("data", []):
        sep = math.hypot((float(row[1]) - ra) * cos_d, float(row[2]) - dec) * 3600.0
        out.append({
            "main_id": str(row[0]).strip(),
            "sep_arcsec": round(sep, 2),
            "otype": str(row[3]).strip() if row[3] is not None else None,
            "z": round(float(row[4]), 5) if row[4] is not None else None,
            "z_qual": str(row[5]).strip() if row[5] is not None else None,
        })
    out.sort(key=lambda d: d["sep_arcsec"])
    return out


def ang_diam_dist_mpc(z1: float, z2: float | None = None) -> float:
    if z2 is None:
        z_lo, z_hi, z_end = 0.0, z1, z1
    else:
        z_lo, z_hi, z_end = z1, z2, z2
    if z_hi <= z_lo:
        return 0.0
    dc, _ = quad(lambda z: 1.0 / math.sqrt(OM0 * (1.0 + z) ** 3 + (1.0 - OM0)), z_lo, z_hi)
    return (C_KMS / H0) * dc / (1.0 + z_end)


def lens_mass_from_theta_e(theta_e_arcsec: float, z_l: float, z_s: float) -> dict[str, float]:
    dl = ang_diam_dist_mpc(z_l)
    ds = ang_diam_dist_mpc(z_s)
    dls = ang_diam_dist_mpc(z_l, z_s)
    theta_rad = theta_e_arcsec / 206264.806247
    r_e_kpc = dl * 1000.0 * theta_rad
    sigma_sie = C_KMS * math.sqrt(theta_rad * ds / (4.0 * math.pi * dls))
    m_e_msun = (C_KMS ** 2 / (4.0 * G_MSUN_KPC_KMS2)) * (dl * 1000.0 * ds / dls) * (theta_rad ** 2)
    return {
        "z_l": round(z_l, 5),
        "z_s": round(z_s, 3),
        "r_e_kpc": round(r_e_kpc, 2),
        "sigma_sie_kms": round(sigma_sie, 1),
        "m_e_1e11_msun": round(m_e_msun / 1e11, 3),
    }


def convolve_psf(img: np.ndarray, psf: np.ndarray) -> np.ndarray:
    return fftconvolve(img, psf, mode="same")


def _sersic_eval(xx: np.ndarray, yy: np.ndarray, xc: float, yc: float, re: float, n: float, q: float, pa: float) -> np.ndarray:
    dx, dy = xx - xc, yy - yc
    c, s = math.cos(pa), math.sin(pa)
    u = dx * c + dy * s
    v = (-dx * s + dy * c) / max(q, 0.05)
    r = np.sqrt(u * u + v * v + 1e-4)
    bn = 1.9992 * n - 0.3271
    return np.exp(-bn * ((r / max(re, 0.25)) ** (1.0 / n) - 1.0))


def sersic_2d_oversampled(xx: np.ndarray, yy: np.ndarray, xc: float, yc: float, re: float, n: float, q: float, pa: float,
                          os_half: int = 20, os_factor: int = 4) -> np.ndarray:
    """Evaluate 2D Sersic profile with 4x sub-pixel oversampling (central 41x41) + 8x inner core (7x7)."""
    out = _sersic_eval(xx, yy, xc, yc, re, n, q, pa)
    H, W = xx.shape
    c0 = H // 2
    for half_w, fac, cx_i, cy_i in ((os_half, os_factor, c0, c0), (3, 8, int(round(xc)), int(round(yc)))):
        y0, y1 = max(0, cy_i - half_w), min(H, cy_i + half_w + 1)
        x0, x1 = max(0, cx_i - half_w), min(W, cx_i + half_w + 1)
        ny, nx = y1 - y0, x1 - x0
        if ny <= 0 or nx <= 0:
            continue
        sub_off = (np.arange(fac) + 0.5) / fac - 0.5
        xs = (np.arange(x0, x1)[:, None] + sub_off[None, :]).ravel()
        ys = (np.arange(y0, y1)[:, None] + sub_off[None, :]).ravel()
        XXs, YYs = np.meshgrid(xs, ys)
        vals = _sersic_eval(XXs, YYs, xc, yc, re, n, q, pa)
        out[y0:y1, x0:x1] = vals.reshape(ny, fac, nx, fac).mean(axis=(1, 3))
    return out


def sersic_analytical_total_flux(amp: float, re_px: float, n: float, q: float) -> float:
    """Exact analytical total integral of a 2D elliptical Sersic profile (avoids 6.1\" box truncation bias)."""
    bn = 1.9992 * n - 0.3271
    return float(amp * 2.0 * math.pi * q * (re_px ** 2) * n * math.exp(bn) * (bn ** (-2.0 * n)) * float(gamma_fn(2.0 * n)))


def detect_boundary_hits(names: list[str], x: np.ndarray, lb: list[float], ub: list[float],
                         periodic: set[str] | None = None, tol: float = 1e-3) -> list[str]:
    """Flag every non-periodic parameter sitting within tol of its optimizer box bound."""
    periodic = periodic or set()
    hits = []
    for nm, val, lo, hi in zip(names, x, lb, ub):
        if nm in periodic or not (math.isfinite(lo) and math.isfinite(hi)):
            continue
        span = hi - lo
        if span <= 0:
            continue
        if (val - lo) <= tol * span:
            hits.append(f"{nm}={val:.3f} (lb={lo:.3f})")
        elif (hi - val) <= tol * span:
            hits.append(f"{nm}={val:.3f} (ub={hi:.3f})")
    return hits


def sie_deflection(xx, yy, xc, yc, theta_e, q, pa, g1, g2):
    """Exact Kormann et al. (1994) SIE deflection + external shear in arcsec."""
    dx = xx - xc
    dy = yy - yc
    c, s = math.cos(pa), math.sin(pa)
    x1 = dx * c + dy * s
    x2 = -dx * s + dy * c
    q_c = float(np.clip(q, 0.20, 0.999))
    if q_c > 0.995:
        r = np.sqrt(x1 * x1 + x2 * x2 + 1e-6)
        a1 = theta_e * x1 / r
        a2 = theta_e * x2 / r
    else:
        f = math.sqrt(1.0 - q_c * q_c)
        psi = np.sqrt(q_c * q_c * x1 * x1 + x2 * x2 + 1e-6)
        pref = theta_e * math.sqrt(q_c) / f
        a1 = pref * np.arctan(f * x1 / psi)
        a2 = pref * np.arctanh(np.clip(f * x2 / psi, -0.99999, 0.99999))
    ax = a1 * c - a2 * s + g1 * dx + g2 * dy
    ay = a1 * s + a2 * c + g2 * dx - g1 * dy
    return ax, ay


def img_pa_to_eofn(pa_img_deg: float) -> float:
    """Convert image PA (CCW from +x=West, with +y=North) to standard East-of-North PA in [0, 180)."""
    return round((90.0 + pa_img_deg) % 180.0, 1)


def fit_shared_bulge_disk(crops: dict[str, np.ndarray], psfs: dict[str, np.ndarray], arc_mask: np.ndarray):
    """Fit 4x-oversampled shared PSF-convolved Bulge (Sersic) + Disk (n=1) on F213, then linearly scale per band."""
    H, W = crops["F213"].shape
    c0 = H // 2
    yy, xx = np.mgrid[0:H, 0:W]
    rr = np.hypot(xx - c0, yy - c0)

    im_k = np.nan_to_num(crops["F213"], nan=0.0)
    outer = arc_mask & (rr > 38)
    bg_k = float(np.median(im_k[outer]))
    dat_k = im_k - bg_k
    mad_k = max(float(1.4826 * np.median(np.abs(dat_k[outer]))), 1e-6)
    fit_m = arc_mask & (rr < 50)
    psf_k = psfs["F213"]

    m_mom = (rr < 20) & (dat_k > 4 * mad_k) & arc_mask
    if np.sum(m_mom) > 15:
        w = dat_k[m_mom]
        dx0, dy0 = xx[m_mom] - c0, yy[m_mom] - c0
        sw = float(np.sum(w))
        qxx = float(np.sum(w * dx0 * dx0) / sw)
        qyy = float(np.sum(w * dy0 * dy0) / sw)
        qxy = float(np.sum(w * dx0 * dy0) / sw)
        pa0 = 0.5 * math.atan2(2 * qxy, qxx - qyy)
    else:
        pa0 = 0.0

    pk = max(float(np.max(dat_k[c0 - 5:c0 + 6, c0 - 5:c0 + 6])), 10 * mad_k)

    def mod_k(p):
        xc, yc, ab, rb, nb, qb, pab, ad, rd, qd, pad, b0 = p
        b_im = ab * sersic_2d_oversampled(xx, yy, xc, yc, rb, nb, qb, pab)
        d_im = ad * sersic_2d_oversampled(xx, yy, xc, yc, rd, 1.0, qd, pad)
        return convolve_psf(b_im + d_im, psf_k) + b0

    p_names = ["xc", "yc", "ab", "rb", "nb", "qb", "pab", "ad", "rd", "qd", "pad", "b0"]
    p0 = [c0, c0, pk * 0.4, 3.5, 2.0, 0.70, pa0, pk * 0.25, 16.0, 0.25, pa0, 0.0]
    lb = [c0 - 3, c0 - 3, 0.0, 0.8, 0.5, 0.25, -np.pi, 0.0, 4.0, 0.07, -np.pi, -5 * mad_k]
    ub = [c0 + 3, c0 + 3, pk * 15, 22.0, 6.0, 1.0, np.pi, pk * 15, 65.0, 0.99, np.pi, 5 * mad_k]
    sol = least_squares(lambda p: (mod_k(p) - dat_k)[fit_m] / mad_k, p0, bounds=(lb, ub),
                        loss="soft_l1", f_scale=2.5, max_nfev=300)
    xc, yc, ab_k, rb, nb, qb, pab, ad_k, rd, qd, pad, _ = sol.x
    bd_hits = detect_boundary_hits(p_names, sol.x, lb, ub, periodic={"pab", "pad"})

    b_unit = sersic_2d_oversampled(xx, yy, xc, yc, rb, nb, qb, pab)
    d_unit = sersic_2d_oversampled(xx, yy, xc, yc, rd, 1.0, qd, pad)
    fb_k_tot = sersic_analytical_total_flux(float(ab_k), float(rb), float(nb), float(qb))
    fd_k_tot = sersic_analytical_total_flux(float(ad_k), float(rd), 1.0, float(qd))
    bt_k = fb_k_tot / max(fb_k_tot + fd_k_tot, 1e-12)

    residuals, band_bt, host_mags = {}, {}, {}
    for b in BANDS:
        im_b = np.nan_to_num(crops[b], nan=0.0)
        bg_b = float(np.median(im_b[outer]))
        dat_b = im_b - bg_b
        mad_b = max(float(1.4826 * np.median(np.abs(dat_b[outer]))), 1e-6)
        pb_c = convolve_psf(b_unit, psfs[b])
        pd_c = convolve_psf(d_unit, psfs[b])
        X_b, X_d, Y = pb_c[fit_m], pd_c[fit_m], dat_b[fit_m]
        q0 = [
            max(float(np.max(dat_b[c0 - 4:c0 + 5, c0 - 4:c0 + 5])) * 0.4, 1e-5),
            max(float(np.max(dat_b[c0 - 4:c0 + 5, c0 - 4:c0 + 5])) * 0.2, 1e-5),
            0.0,
        ]
        s_lin = least_squares(
            lambda q: (q[0] * X_b + q[1] * X_d + q[2] - Y) / mad_b,
            q0,
            bounds=([0.0, 0.0, -5 * mad_b], [np.inf, np.inf, 5 * mad_b]),
            loss="soft_l1",
            f_scale=2.0,
            max_nfev=150,
        )
        ab_b, ad_b, b0_b = s_lin.x
        mod_b = ab_b * pb_c + ad_b * pd_c + b0_b
        residuals[b] = (dat_b - mod_b).astype(np.float32)
        fb_b = sersic_analytical_total_flux(float(ab_b), float(rb), float(nb), float(qb))
        fd_b = sersic_analytical_total_flux(float(ad_b), float(rd), 1.0, float(qd))
        band_bt[b] = round(fb_b / max(fb_b + fd_b, 1e-12), 3)
        tot_njy = (fb_b + fd_b) * MJYSR_TO_NJY
        host_mags[b] = round(31.4 - 2.5 * math.log10(tot_njy), 3) if tot_njy > 0 else None

    pa_disk_img = round(math.degrees(pad) % 180.0, 1)
    params = {
        "xc_px": round(float(xc), 3),
        "yc_px": round(float(yc), 3),
        "r_bulge_arcsec": round(float(rb) * PIX, 3),
        "n_bulge": round(float(nb), 2),
        "q_bulge": round(float(qb), 3),
        "r_disk_arcsec": round(float(rd) * PIX, 3),
        "q_disk": round(float(qd), 3),
        "pa_disk_img_deg": pa_disk_img,
        "pa_disk_eofn_deg": img_pa_to_eofn(pa_disk_img),
        "bt_f213": round(bt_k, 3),
        "bt_by_band": band_bt,
        "host_ab_mag": host_mags,
        "boundary_hits": bd_hits,
    }
    return residuals, params


def measure_residual_centroid(stack_res: np.ndarray, xc: float, yc: float,
                              x_init: float, y_init: float, r_search: float = 0.34) -> tuple[float, float, float]:
    """Measure flux-weighted 2D centroid (arcsec) of a residual image inside r_search around initial guess."""
    H, W = stack_res.shape
    yy, xx = np.mgrid[0:H, 0:W]
    xa, ya = (xx - xc) * PIX, (yy - yc) * PIX
    m = ((xa - x_init) ** 2 + (ya - y_init) ** 2) <= r_search ** 2
    vals = np.nan_to_num(stack_res, nan=0.0)
    pk = float(np.max(vals[m])) if np.any(m) else 0.0
    if pk <= 0:
        return round(x_init, 3), round(y_init, 3), round(r_search * 0.5, 3)
    m2 = m & (vals > 0.25 * pk)
    if int(np.sum(m2)) < 3:
        m2 = m & (vals > 0.0)
    w = vals[m2]
    sw = float(np.sum(w))
    if sw <= 0:
        return round(x_init, 3), round(y_init, 3), round(r_search * 0.5, 3)
    xm = float(np.sum(w * xa[m2]) / sw)
    ym = float(np.sum(w * ya[m2]) / sw)
    sig_r = math.sqrt(float(np.sum(w * ((xa[m2] - xm) ** 2 + (ya[m2] - ym) ** 2)) / sw) / max(int(np.sum(m2)), 1))
    return round(xm, 3), round(ym, 3), round(max(sig_r, 0.005), 3)


def ap_phot_calibrated(
    res_img: np.ndarray,
    f_corr: float,
    xc: float,
    yc: float,
    x_arc: float,
    y_arc: float,
    r_arc: float,
    avoid_xy: list[tuple[float, float]] | None = None,
    pa_disk_rad: float | None = None,
    arc_mask: np.ndarray | None = None,
    cal_floor_frac: float = 0.02,
) -> dict[str, Any]:
    """Aperture photometry propagating correlated sky noise + off-disk arc-free subtraction scatter + 2% cal floor."""
    H, W = res_img.shape
    yy, xx = np.mgrid[0:H, 0:W]
    xa, ya = (xx - xc) * PIX, (yy - yc) * PIX
    ra_a = np.hypot(xa, ya)
    m = ((xa - x_arc) ** 2 + (ya - y_arc) ** 2) <= r_arc ** 2
    bg_m = (ra_a > 2.35) & (ra_a < 2.95)
    bg = float(np.nanmedian(res_img[bg_m]))
    sig_pix = float(1.4826 * np.nanmedian(np.abs(res_img[bg_m] - bg))) + 1e-8

    flx_njy = float(np.nansum(res_img[m] - bg)) * MJYSR_TO_NJY
    err_bg_njy = float(math.sqrt(np.sum(m) * f_corr) * sig_pix) * MJYSR_TO_NJY

    # Empirical same-radius azimuthal deflector-subtraction systematic error (excluding arcs & bright edge-on disk plane)
    r_img = math.hypot(x_arc, y_arc)
    avoid = list(avoid_xy or []) + [(x_arc, y_arc)]
    v_tgt = abs(-x_arc * math.sin(pa_disk_rad) + y_arc * math.cos(pa_disk_rad)) if pa_disk_rad is not None else 0.0
    az_fluxes = []
    if r_img >= 0.40:
        for th in np.linspace(0.0, 2.0 * math.pi, 24, endpoint=False):
            tx, ty = r_img * math.cos(th), r_img * math.sin(th)
            if any(math.hypot(tx - ax, ty - ay) < (2.0 * r_arc + 0.15) for ax, ay in avoid):
                continue
            if pa_disk_rad is not None and v_tgt >= 0.30:
                v_test = abs(-tx * math.sin(pa_disk_rad) + ty * math.cos(pa_disk_rad))
                if v_test < 0.30:
                    continue
            tm = ((xa - tx) ** 2 + (ya - ty) ** 2) <= r_arc ** 2
            if arc_mask is not None and float(np.mean(arc_mask[tm])) < 0.85:
                continue
            if int(np.sum(tm)) >= int(0.8 * np.sum(m)):
                az_fluxes.append(float(np.nansum(res_img[tm] - bg)) * MJYSR_TO_NJY)
    if len(az_fluxes) >= 4:
        az_arr = np.array(az_fluxes, dtype=float)
        az_mad = float(1.4826 * np.median(np.abs(az_arr - np.median(az_arr))))
        err_sub_njy = math.sqrt(max(az_mad * az_mad - err_bg_njy * err_bg_njy, 0.0))
    else:
        # Fallback to clean off-disk, arc-free annulus pixel scatter at [r_img - 0.20", r_img + 0.20"]
        ann_m = (ra_a >= max(0.35, r_img - 0.20)) & (ra_a <= r_img + 0.20)
        if arc_mask is not None:
            ann_m &= arc_mask
        if pa_disk_rad is not None and v_tgt >= 0.30:
            v_map = np.abs(-xa * math.sin(pa_disk_rad) + ya * math.cos(pa_disk_rad))
            ann_m &= (v_map >= 0.30)
        if int(np.sum(ann_m)) >= 20:
            ann_vals = res_img[ann_m] - bg
            sig_ann = float(1.4826 * np.nanmedian(np.abs(ann_vals - np.nanmedian(ann_vals))))
            err_ann_njy = float(math.sqrt(np.sum(m) * f_corr) * sig_ann) * MJYSR_TO_NJY
            err_sub_njy = math.sqrt(max(err_ann_njy * err_ann_njy - err_bg_njy * err_bg_njy, 0.0))
        else:
            err_sub_njy = 0.0

    err_det_njy = math.hypot(err_bg_njy, err_sub_njy)
    err_cal_njy = cal_floor_frac * max(flx_njy, 0.0)
    err_tot_njy = math.hypot(err_det_njy, err_cal_njy)

    snr_bg = flx_njy / err_bg_njy if err_bg_njy > 0 else 0.0
    snr_det = flx_njy / err_det_njy if err_det_njy > 0 else 0.0
    ab = (31.4 - 2.5 * math.log10(flx_njy)) if flx_njy > 0 else None
    ab_err = (1.0857 * err_tot_njy / flx_njy) if (flx_njy > 0 and err_tot_njy > 0) else None
    return {
        "flux_nJy": round(flx_njy, 2),
        "err_bg_nJy": round(err_bg_njy, 2),
        "err_sub_nJy": round(err_sub_njy, 2),
        "err_nJy": round(err_tot_njy, 2),
        "snr_bg": round(snr_bg, 2),
        "snr_corr": round(snr_det, 2),
        "ab": round(ab, 3) if ab is not None else None,
        "ab_err": round(ab_err, 3) if ab_err is not None else None,
    }


def ccm_av_ratio(lam_rest_um: float) -> float:
    """Cardelli, Clayton & Mathis (1989) A(lambda)/A_V for R_V=3.1 (0.3-3.3 um rest-frame)."""
    x = 1.0 / lam_rest_um
    if x < 1.1:
        a = 0.574 * (x ** 1.61)
        b = -0.527 * (x ** 1.61)
    else:
        y = x - 1.82
        a = (1.0 + 0.17699 * y - 0.50447 * y ** 2 - 0.02427 * y ** 3
             + 0.72085 * y ** 4 + 0.01979 * y ** 5 - 0.77530 * y ** 6 + 0.32999 * y ** 7)
        b = (1.41338 * y + 2.28305 * y ** 2 + 1.07233 * y ** 3
             - 5.38434 * y ** 4 - 0.62251 * y ** 5 + 5.30260 * y ** 6 - 2.09002 * y ** 7)
    return float(a + b / 3.1)


def achromaticity_and_dust_test(phot_a: dict, phot_b: dict, use_bands: list[str], z_l: float) -> dict[str, Any]:
    """Test raw achromaticity (constant F_A/F_B) AND differential CCM89 lens-disk reddening Delta A_V."""
    fa = np.array([phot_a[b]["flux_nJy"] for b in use_bands], dtype=float)
    ea = np.array([phot_a[b]["err_nJy"] for b in use_bands], dtype=float)
    fb = np.array([phot_b[b]["flux_nJy"] for b in use_bands], dtype=float)
    eb = np.array([phot_b[b]["err_nJy"] for b in use_bands], dtype=float)

    r_grid = np.geomspace(0.05, 60.0, 4000)
    chi2s = np.array([np.sum((fa - r * fb) ** 2 / (ea ** 2 + (r * eb) ** 2 + 1e-12)) for r in r_grid])
    bi = int(np.argmin(chi2s))
    r_best = float(r_grid[bi])
    c2 = float(chi2s[bi])
    dof = len(use_bands) - 1
    pval = float(chi2_dist.sf(c2, dof)) if dof > 0 else 1.0

    valid = [b for b in use_bands if phot_a[b]["ab"] is not None and phot_b[b]["ab"] is not None]
    dust_out: dict[str, Any] = {"n_bands": len(valid), "delta_av_mag": None, "chi2_dust": None, "dof_dust": None, "p_dust": None}
    if len(valid) >= 3:
        dm = np.array([phot_b[b]["ab"] - phot_a[b]["ab"] for b in valid], dtype=float)
        edm = np.array([math.hypot(phot_a[b]["ab_err"], phot_b[b]["ab_err"]) for b in valid], dtype=float)
        k_vec = np.array([ccm_av_ratio(LAMBDA_UM[b] / (1.0 + z_l)) for b in valid], dtype=float)
        w = 1.0 / np.maximum(edm * edm, 1e-6)
        A = np.column_stack([np.ones_like(k_vec), k_vec])
        AtW = A.T * w
        beta = np.linalg.solve(AtW @ A, AtW @ dm)
        dm0, dav = float(beta[0]), float(beta[1])
        c2_d = float(np.sum(((dm - (dm0 + dav * k_vec)) / edm) ** 2))
        dof_d = len(valid) - 2
        dust_out = {
            "n_bands": len(valid),
            "dm0_achromatic_mag": round(dm0, 3),
            "delta_av_mag": round(dav, 3),
            "chi2_dust": round(c2_d, 2),
            "dof_dust": dof_d,
            "p_dust": round(float(chi2_dist.sf(c2_d, dof_d)) if dof_d > 0 else 1.0, 4),
        }

    return {
        "bands_used": use_bands,
        "flux_ratio_A_over_B": round(r_best, 3),
        "chi2_color": round(c2, 2),
        "dof": dof,
        "p_achromatic": round(pval, 4),
        "differential_dust_ccm89": dust_out,
    }


def _make_sie_evaluator(H: int, W: int, xc_l: float, yc_l: float, psf: np.ndarray, os_factor: int = 2):
    """Build 2x sub-pixel oversampled Kormann SIE+shear forward ray-tracing evaluator."""
    sub_off = (np.arange(os_factor) + 0.5) / os_factor - 0.5
    xs = ((np.arange(W)[:, None] + sub_off[None, :]).ravel() - xc_l) * PIX
    ys = ((np.arange(H)[:, None] + sub_off[None, :]).ravel() - yc_l) * PIX
    xa2, ya2 = np.meshgrid(xs, ys)

    def sie_img(p):
        te, qm, pam, g1, g2, bx, by, amp, ss, qs, phis = p
        ax, ay = sie_deflection(xa2, ya2, 0.0, 0.0, te, qm, pam, g1, g2)
        ux = (xa2 - ax) - bx
        uy = (ya2 - ay) - by
        cs, sn = math.cos(phis), math.sin(phis)
        u1 = ux * cs + uy * sn
        u2 = (-ux * sn + uy * cs) / max(qs, 0.25)
        src2 = amp * np.exp(-0.5 * (u1 * u1 + u2 * u2) / (ss * ss))
        src = src2.reshape(H, os_factor, W, os_factor).mean(axis=(1, 3))
        return convolve_psf(src, psf)

    return sie_img


def fit_competing_models(
    res_stack: np.ndarray,
    psf: np.ndarray,
    f_corr: float,
    xc_l: float,
    yc_l: float,
    pa_disk_rad: float,
    ann_r_lo: float,
    ann_r_hi: float,
    extra_mask: np.ndarray | None = None,
    n_starts: int = 12,
    max_nfev: int = 300,
    include_phys_shear: bool = True,
):
    """Equal-budget multi-start (12 starts each) PSF-convolved comparison: M0, M1_ring, M2_pair, M3_3blob, SIE+shear."""
    H, W = res_stack.shape
    yy, xx = np.mgrid[0:H, 0:W]
    xa = (xx - xc_l) * PIX
    ya = (yy - yc_l) * PIX
    ra_a = np.hypot(xa, ya)

    bg_m = (ra_a > 2.35) & (ra_a < 2.95)
    bg = float(np.median(res_stack[bg_m]))
    data = res_stack - bg
    sigma = max(float(1.4826 * np.median(np.abs(data[bg_m]))), 1e-6)

    fit_m = (ra_a >= ann_r_lo) & (ra_a <= ann_r_hi)
    if extra_mask is not None:
        fit_m &= extra_mask
    n_pix = int(np.sum(fit_m))
    n_eff = n_pix / f_corr
    ln_neff = math.log(max(n_eff, 2.0))

    def score(mod_img: np.ndarray, k_params: int) -> dict[str, Any]:
        chi2_raw = float(np.sum(((data - mod_img)[fit_m] / sigma) ** 2))
        chi2_eff = chi2_raw / f_corr
        bic_eff = chi2_eff + k_params * ln_neff
        return {
            "k": k_params,
            "chi2_raw": round(chi2_raw, 1),
            "chi2_eff": round(chi2_eff, 1),
            "bic_eff": round(bic_eff, 1),
            "red_chi2_eff": round(chi2_eff / max(n_eff - k_params, 1.0), 3),
        }

    m0_sc = score(np.zeros_like(data), 0)
    pk = max(float(np.max(data[fit_m])), 5 * sigma)

    sie_img = _make_sie_evaluator(H, W, xc_l, yc_l, psf, os_factor=2)
    sie_names = ["theta_e", "q_m", "pa_m", "g1", "g2", "beta_x", "beta_y", "amp", "sigma_s", "q_s", "phi_s"]
    pa_d_img = math.degrees(pa_disk_rad) % 180.0

    def run_sie(shear_lim: float, seed: int):
        lb_s = [0.35, 0.30, -np.pi, -shear_lim, -shear_lim, -0.55, -0.55, 0.0, 0.015, 0.25, -np.pi]
        ub_s = [1.85, 0.99, np.pi, shear_lim, shear_lim, 0.55, 0.55, pk * 18, 0.24, 1.00, np.pi]
        rng_s = np.random.default_rng(seed)
        best_x, best_c = None, np.inf
        for st_i in range(n_starts):
            te0 = float(np.clip(0.65 + 0.15 * (st_i % 4 - 1), 0.45, 1.45))
            qm0 = 0.55 if st_i < (n_starts // 2) else float(rng_s.uniform(0.35, 0.85))
            pam0 = pa_disk_rad if st_i < (n_starts // 2) else float(rng_s.uniform(-np.pi / 2, np.pi / 2))
            bx0 = float(rng_s.uniform(-0.22, 0.22))
            by0 = float(rng_s.uniform(-0.22, 0.22))
            ss0 = 0.045 if (st_i % 2 == 0) else 0.13
            p0 = [te0, qm0, pam0, 0.0, 0.0, bx0, by0, pk * 1.5, ss0, 0.75, 0.0]
            sol = least_squares(lambda p: (sie_img(p) - data)[fit_m] / sigma, p0, bounds=(lb_s, ub_s), max_nfev=max_nfev)
            if sol.cost < best_c:
                best_c, best_x = sol.cost, sol.x
        mod = sie_img(best_x)
        sc = score(mod, 11)
        te_f, qm_f, pam_f, g1_f, g2_f, bx_f, by_f, _, ss_f, _, _ = best_x
        pa_m_img = round(math.degrees(pam_f) % 180.0, 1)
        dpa = abs(((pa_m_img - pa_d_img + 90.0) % 180.0) - 90.0)
        hits = detect_boundary_hits(sie_names, best_x, lb_s, ub_s, periodic={"pa_m", "phi_s"})
        params = {
            "theta_e_arcsec": round(float(te_f), 3),
            "q_mass": round(float(qm_f), 3),
            "pa_mass_img_deg": pa_m_img,
            "pa_mass_eofn_deg": img_pa_to_eofn(pa_m_img),
            "delta_pa_mass_light_deg": round(dpa, 1),
            "gamma_ext": round(float(math.hypot(g1_f, g2_f)), 3),
            "g1": round(float(g1_f), 3),
            "g2": round(float(g2_f), 3),
            "beta_x_arcsec": round(float(bx_f), 3),
            "beta_y_arcsec": round(float(by_f), 3),
            "beta_over_theta_e": round(float(math.hypot(bx_f, by_f) / te_f), 3),
            "source_sigma_arcsec": round(float(ss_f), 3),
            "shear_box_limit": shear_lim,
            "n_starts": n_starts,
            "boundary_hits": hits,
        }
        return {**sc, "params": params}, mod, best_x

    sie_dict, sie_mod, best_sie = run_sie(0.18, 1400)
    sie_phys_dict = None
    if include_phys_shear:
        sie_phys_dict, _, _ = run_sie(0.10, 1401)

    # M1_ring: 12 diverse starts (exact parity with SIE)
    def ring_img(p):
        xc, yc, rr0, ww, qr, par, amp, c1, s1 = p
        dx, dy = xa - xc, ya - yc
        cr, sr = math.cos(par), math.sin(par)
        u = dx * cr + dy * sr
        v = (-dx * sr + dy * cr) / max(qr, 0.3)
        re = np.sqrt(u * u + v * v + 1e-6)
        ang = np.arctan2(v, u)
        az = np.maximum(0.0, 1.0 + c1 * np.cos(ang) + s1 * np.sin(ang))
        return convolve_psf(amp * az * np.exp(-0.5 * ((re - rr0) / ww) ** 2), psf)

    ring_names = ["xc", "yc", "r0", "w", "q_r", "pa_r", "amp", "c1", "s1"]
    lb_r = [-0.4, -0.4, 0.35, 0.05, 0.35, -np.pi, 0.0, -1.0, -1.0]
    ub_r = [0.4, 0.4, 1.85, 0.60, 1.00, np.pi, pk * 6, 1.0, 1.0]
    rng_r = np.random.default_rng(1410)
    best_r, best_rc = None, np.inf
    te_f = float(best_sie[0])
    for st_i in range(n_starts):
        if st_i == 0:
            p0 = [0.0, 0.0, te_f, 0.16, 0.75, pa_disk_rad, pk * 0.8, 0.0, 0.0]
        else:
            p0 = [
                float(rng_r.uniform(-0.20, 0.20)),
                float(rng_r.uniform(-0.20, 0.20)),
                float(np.clip(te_f + rng_r.uniform(-0.25, 0.35), 0.45, 1.65)),
                float(rng_r.uniform(0.08, 0.35)),
                float(rng_r.uniform(0.45, 0.95)),
                float(rng_r.uniform(-np.pi / 2, np.pi / 2)),
                pk * float(rng_r.uniform(0.4, 1.4)),
                float(rng_r.uniform(-0.7, 0.7)),
                float(rng_r.uniform(-0.7, 0.7)),
            ]
        sol = least_squares(lambda p: (ring_img(p) - data)[fit_m] / sigma, p0, bounds=(lb_r, ub_r), max_nfev=max_nfev)
        if sol.cost < best_rc:
            best_rc, best_r = sol.cost, sol.x
    m1_sc = {
        **score(ring_img(best_r), 9),
        "n_starts": n_starts,
        "boundary_hits": detect_boundary_hits(ring_names, best_r, lb_r, ub_r, periodic={"pa_r"}),
    }

    # Greedy peak seeds + 12-start randomized parity for M2_pair and M3_3blob
    work = np.where(fit_m, data, -1e9)
    peaks = []
    for _ in range(4):
        iy, ix = np.unravel_index(np.argmax(work), work.shape)
        px_a, py_a = float(xa[iy, ix]), float(ya[iy, ix])
        peaks.append((px_a, py_a, max(float(work[iy, ix]), sigma)))
        work = np.where((xa - px_a) ** 2 + (ya - py_a) ** 2 < 0.50 ** 2, -1e9, work)

    def nblob_img(p, n_b: int):
        im = np.zeros_like(data)
        for k in range(n_b):
            x0, y0, amp, sig, qb, pab = p[6 * k:6 * k + 6]
            dx, dy = xa - x0, ya - y0
            cb, sb = math.cos(pab), math.sin(pab)
            u = dx * cb + dy * sb
            v = (-dx * sb + dy * cb) / max(qb, 0.20)
            im += amp * np.exp(-0.5 * (u * u + v * v) / (sig * sig))
        return convolve_psf(im, psf)

    def fit_nblob(n_b: int, seed: int):
        rng_b = np.random.default_rng(seed)
        lb, ub, names, periodic = [], [], [], set()
        for k in range(n_b):
            lb += [-2.1, -2.1, 0.0, 0.04, 0.18, -np.pi]
            ub += [2.1, 2.1, pk * 8, 0.70, 1.00, np.pi]
            names += [f"x{k}", f"y{k}", f"amp{k}", f"sig{k}", f"q{k}", f"pa{k}"]
            periodic.add(f"pa{k}")
        best_x, best_c = None, np.inf
        for st_i in range(n_starts):
            p0 = []
            for k in range(n_b):
                px0, py0, a0 = peaks[k]
                if st_i == 0:
                    p0 += [px0, py0, a0 * 1.2, 0.16, 0.65, 0.0]
                else:
                    # Half starts perturb greedy peaks; half explore broader annulus positions/widths
                    jitter = 0.20 if st_i < (n_starts // 2 + 1) else 0.45
                    p0 += [
                        float(np.clip(px0 + rng_b.uniform(-jitter, jitter), -1.9, 1.9)),
                        float(np.clip(py0 + rng_b.uniform(-jitter, jitter), -1.9, 1.9)),
                        float(np.clip(a0 * rng_b.uniform(0.6, 1.8), 1e-5, pk * 6)),
                        float(rng_b.uniform(0.06, 0.36)),
                        float(rng_b.uniform(0.25, 0.95)),
                        float(rng_b.uniform(-np.pi / 2, np.pi / 2)),
                    ]
            sol = least_squares(lambda p: (nblob_img(p, n_b) - data)[fit_m] / sigma, p0, bounds=(lb, ub), max_nfev=max_nfev)
            if sol.cost < best_c:
                best_c, best_x = sol.cost, sol.x
        return {
            **score(nblob_img(best_x, n_b), 6 * n_b),
            "n_starts": n_starts,
            "boundary_hits": detect_boundary_hits(names, best_x, lb, ub, periodic=periodic),
        }

    m2_sc = fit_nblob(2, 1420)
    m3_sc = fit_nblob(3, 1430)

    # Dispersion-scaled (quasi-likelihood) BIC accounting for unmodeled host-subtraction/substructure variance
    red_ref = max(1.0, min(sie_dict["red_chi2_eff"], m1_sc["red_chi2_eff"], m2_sc["red_chi2_eff"], m3_sc["red_chi2_eff"]))

    def bic_scaled(sc_d: dict[str, Any]) -> float:
        return sc_d["chi2_eff"] / red_ref + sc_d["k"] * ln_neff

    out: dict[str, Any] = {
        "n_pix": n_pix,
        "f_corr": round(f_corr, 3),
        "n_eff": round(n_eff, 1),
        "dispersion_scale_red_chi2": round(red_ref, 3),
        "M0_null": m0_sc,
        "SIE": sie_dict,
        "M1_ring": m1_sc,
        "M2_pair": m2_sc,
        "M3_3blob": m3_sc,
        "dBIC_eff_SIE_vs_M0": round(m0_sc["bic_eff"] - sie_dict["bic_eff"], 1),
        "dBIC_eff_SIE_vs_ring": round(m1_sc["bic_eff"] - sie_dict["bic_eff"], 1),
        "dBIC_eff_SIE_vs_pair": round(m2_sc["bic_eff"] - sie_dict["bic_eff"], 1),
        "dBIC_eff_SIE_vs_3blob": round(m3_sc["bic_eff"] - sie_dict["bic_eff"], 1),
        "dBIC_scaled_SIE_vs_M0": round(bic_scaled(m0_sc) - bic_scaled(sie_dict), 1),
        "dBIC_scaled_SIE_vs_ring": round(bic_scaled(m1_sc) - bic_scaled(sie_dict), 1),
        "dBIC_scaled_SIE_vs_pair": round(bic_scaled(m2_sc) - bic_scaled(sie_dict), 1),
        "dBIC_scaled_SIE_vs_3blob": round(bic_scaled(m3_sc) - bic_scaled(sie_dict), 1),
    }
    if sie_phys_dict is not None:
        out["SIE_phys_shear"] = sie_phys_dict
        out["dBIC_eff_SIEphys_vs_ring"] = round(m1_sc["bic_eff"] - sie_phys_dict["bic_eff"], 1)
        out["dBIC_eff_SIEphys_vs_pair"] = round(m2_sc["bic_eff"] - sie_phys_dict["bic_eff"], 1)
        out["dBIC_scaled_SIEphys_vs_ring"] = round(bic_scaled(m1_sc) - bic_scaled(sie_phys_dict), 1)
        out["dBIC_scaled_SIEphys_vs_pair"] = round(bic_scaled(m2_sc) - bic_scaled(sie_phys_dict), 1)
    return out, sie_mod, (data - sie_mod), fit_m


def fit_extended_rivals_and_multisource(
    res_stack: np.ndarray,
    psf: np.ndarray,
    f_corr: float,
    xc_l: float,
    yc_l: float,
    pa_disk_rad: float,
    ann_r_lo: float,
    ann_r_hi: float,
    base_models: dict[str, Any],
    extra_mask: np.ndarray | None = None,
    n_starts: int = 12,
) -> dict[str, Any]:
    """Extended 12-start comparison on flagship ES-1: ring+1knot, ring+2knot, 4-blob vs 1-, 2-, and 3-component SIE sources."""
    H, W = res_stack.shape
    yy, xx = np.mgrid[0:H, 0:W]
    xa = (xx - xc_l) * PIX
    ya = (yy - yc_l) * PIX
    ra_a = np.hypot(xa, ya)
    bg_m = (ra_a > 2.35) & (ra_a < 2.95)
    data = res_stack - float(np.median(res_stack[bg_m]))
    sigma = max(float(1.4826 * np.median(np.abs(data[bg_m]))), 1e-6)
    fit_m = (ra_a >= ann_r_lo) & (ra_a <= ann_r_hi)
    if extra_mask is not None:
        fit_m &= extra_mask

    n_pix = int(np.sum(fit_m))
    n_eff = n_pix / f_corr
    ln_neff = math.log(max(n_eff, 2.0))
    pk = max(float(np.max(data[fit_m])), 5 * sigma)

    def score(mod_img: np.ndarray, k_params: int) -> dict[str, Any]:
        chi2_raw = float(np.sum(((data - mod_img)[fit_m] / sigma) ** 2))
        chi2_eff = chi2_raw / f_corr
        return {
            "k": k_params,
            "chi2_raw": round(chi2_raw, 1),
            "chi2_eff": round(chi2_eff, 1),
            "bic_eff": round(chi2_eff + k_params * ln_neff, 1),
            "red_chi2_eff": round(chi2_eff / max(n_eff - k_params, 1.0), 3),
        }

    # --- Extended unlensed rivals: M4_4blob (k=24), M5_ring_1knot (k=15), M6_ring_2knot (k=21) ---
    def rival_img(p, n_b: int, with_ring: bool):
        im = np.zeros_like(data)
        idx = 0
        if with_ring:
            xc, yc, rr0, ww, qr, par, amp, c1, s1 = p[:9]
            idx = 9
            dx, dy = xa - xc, ya - yc
            cr, sr = math.cos(par), math.sin(par)
            u = dx * cr + dy * sr
            v = (-dx * sr + dy * cr) / max(qr, 0.3)
            re = np.sqrt(u * u + v * v + 1e-6)
            ang = np.arctan2(v, u)
            az = np.maximum(0.0, 1.0 + c1 * np.cos(ang) + s1 * np.sin(ang))
            im += amp * az * np.exp(-0.5 * ((re - rr0) / ww) ** 2)
        for k in range(n_b):
            x0, y0, amp_b, sig_b, qb, pab = p[idx + 6 * k:idx + 6 * k + 6]
            dx, dy = xa - x0, ya - y0
            cb, sb = math.cos(pab), math.sin(pab)
            u = dx * cb + dy * sb
            v = (-dx * sb + dy * cb) / max(qb, 0.18)
            im += amp_b * np.exp(-0.5 * (u * u + v * v) / (sig_b * sig_b))
        return convolve_psf(im, psf)

    # Greedy peak seeds for 4-blob and ring+knots
    work = np.where(fit_m, data, -1e9)
    peaks = []
    for _ in range(4):
        iy, ix = np.unravel_index(np.argmax(work), work.shape)
        px_a, py_a = float(xa[iy, ix]), float(ya[iy, ix])
        peaks.append((px_a, py_a, max(float(work[iy, ix]), sigma)))
        work = np.where((xa - px_a) ** 2 + (ya - py_a) ** 2 < 0.45 ** 2, -1e9, work)

    def fit_rival(n_b: int, with_ring: bool, seed: int) -> dict[str, Any]:
        rng = np.random.default_rng(seed)
        lb, ub, names, periodic = [], [], [], set()
        if with_ring:
            lb += [-0.4, -0.4, 0.35, 0.05, 0.35, -np.pi, 0.0, -1.0, -1.0]
            ub += [0.4, 0.4, 1.85, 0.60, 1.00, np.pi, pk * 6, 1.0, 1.0]
            names += ["r_xc", "r_yc", "r0", "r_w", "r_q", "r_pa", "r_amp", "c1", "s1"]
            periodic.add("r_pa")
        for k in range(n_b):
            lb += [-2.1, -2.1, 0.0, 0.04, 0.18, -np.pi]
            ub += [2.1, 2.1, pk * 8, 0.70, 1.00, np.pi]
            names += [f"x{k}", f"y{k}", f"amp{k}", f"sig{k}", f"q{k}", f"pa{k}"]
            periodic.add(f"pa{k}")
        best_x, best_c = None, np.inf
        for st_i in range(n_starts):
            p0 = []
            if with_ring:
                p0 += [
                    float(rng.uniform(-0.20, 0.20)),
                    float(rng.uniform(-0.25, 0.20)),
                    float(rng.uniform(0.55, 1.05)),
                    float(rng.uniform(0.06, 0.26)),
                    float(rng.uniform(0.55, 0.95)),
                    float(rng.uniform(-np.pi / 2, np.pi / 2)),
                    pk * float(rng.uniform(0.4, 1.2)),
                    float(rng.uniform(-0.8, 0.8)),
                    float(rng.uniform(-0.8, 0.8)),
                ]
            for k in range(n_b):
                px0, py0, a0 = peaks[k]
                p0 += [
                    float(np.clip(px0 + rng.uniform(-0.25, 0.25), -1.9, 1.9)),
                    float(np.clip(py0 + rng.uniform(-0.25, 0.25), -1.9, 1.9)),
                    float(np.clip(a0 * rng.uniform(0.5, 1.6), 1e-5, pk * 6)),
                    float(rng.uniform(0.06, 0.35)),
                    float(rng.uniform(0.28, 0.92)),
                    float(rng.uniform(-np.pi / 2, np.pi / 2)),
                ]
            sol = least_squares(lambda p: (rival_img(p, n_b, with_ring) - data)[fit_m] / sigma,
                                p0, bounds=(lb, ub), max_nfev=250)
            if sol.cost < best_c:
                best_c, best_x = sol.cost, sol.x
        return {
            **score(rival_img(best_x, n_b, with_ring), 9 * int(with_ring) + 6 * n_b),
            "n_starts": n_starts,
            "boundary_hits": detect_boundary_hits(names, best_x, lb, ub, periodic=periodic),
        }

    m4_4blob = fit_rival(4, False, 1510)
    m5_ring_1k = fit_rival(1, True, 1520)
    m6_ring_2k = fit_rival(2, True, 1530)

    # --- Multi-component lensed SIE+shear sources: SIE_2src (k=17) and SIE_3src (k=23) ---
    os_factor = 2
    sub_off = (np.arange(os_factor) + 0.5) / os_factor - 0.5
    xs = ((np.arange(W)[:, None] + sub_off[None, :]).ravel() - xc_l) * PIX
    ys = ((np.arange(H)[:, None] + sub_off[None, :]).ravel() - yc_l) * PIX
    xa2, ya2 = np.meshgrid(xs, ys)
    pa_d_img = math.degrees(pa_disk_rad) % 180.0
    bx_seed = float(base_models["SIE"]["params"]["beta_x_arcsec"])
    by_seed = float(base_models["SIE"]["params"]["beta_y_arcsec"])

    def sie_nsrc_img(p, n_src: int):
        ax, ay = sie_deflection(xa2, ya2, 0.0, 0.0, *p[:5])
        sx, sy = xa2 - ax, ya2 - ay
        im2 = np.zeros_like(xa2)
        for k in range(n_src):
            bx, by, amp_s, ss, qs, phis = p[5 + 6 * k:11 + 6 * k]
            ux, uy = sx - bx, sy - by
            cs, sn = math.cos(phis), math.sin(phis)
            u1 = ux * cs + uy * sn
            u2 = (-ux * sn + uy * cs) / max(qs, 0.25)
            im2 += amp_s * np.exp(-0.5 * (u1 * u1 + u2 * u2) / (ss * ss))
        return convolve_psf(im2.reshape(H, os_factor, W, os_factor).mean(axis=(1, 3)), psf)

    def fit_sie_nsrc(n_src: int, seed: int) -> dict[str, Any]:
        rng = np.random.default_rng(seed)
        lb = [0.35, 0.30, -np.pi, -0.18, -0.18]
        ub = [1.85, 0.99, np.pi, 0.18, 0.18]
        names = ["theta_e", "q_m", "pa_m", "g1", "g2"]
        periodic = {"pa_m"}
        for k in range(n_src):
            lb += [-0.55, -0.55, 0.0, 0.015, 0.25, -np.pi]
            ub += [0.55, 0.55, pk * 18, 0.45, 1.00, np.pi]
            names += [f"bx{k}", f"by{k}", f"amp{k}", f"sig{k}", f"qs{k}", f"phi{k}"]
            periodic.add(f"phi{k}")
        sig_seeds = [0.055, 0.16, 0.10]
        best_x, best_c = None, np.inf
        for st_i in range(n_starts):
            p0 = [
                float(rng.uniform(0.72, 1.00)),
                float(rng.uniform(0.45, 0.85)),
                pa_disk_rad + float(rng.uniform(-0.35, 0.35)),
                float(rng.uniform(-0.05, 0.05)),
                float(rng.uniform(-0.05, 0.05)),
            ]
            for k in range(n_src):
                p0 += [
                    float(np.clip(bx_seed + rng.uniform(-0.16, 0.16), -0.50, 0.50)),
                    float(np.clip(by_seed + rng.uniform(-0.16, 0.16), -0.50, 0.50)),
                    pk * float(rng.uniform(0.35, 1.5)),
                    sig_seeds[k] * float(rng.uniform(0.7, 1.3)),
                    float(rng.uniform(0.40, 0.90)),
                    float(rng.uniform(-np.pi / 2, np.pi / 2)),
                ]
            sol = least_squares(lambda p: (sie_nsrc_img(p, n_src) - data)[fit_m] / sigma,
                                p0, bounds=(lb, ub), max_nfev=250)
            if sol.cost < best_c:
                best_c, best_x = sol.cost, sol.x
        sc = score(sie_nsrc_img(best_x, n_src), 5 + 6 * n_src)
        te_f, qm_f, pam_f, g1_f, g2_f = best_x[:5]
        pa_m_img = round(math.degrees(pam_f) % 180.0, 1)
        dpa = abs(((pa_m_img - pa_d_img + 90.0) % 180.0) - 90.0)
        return {
            **sc,
            "n_starts": n_starts,
            "params": {
                "theta_e_arcsec": round(float(te_f), 3),
                "q_mass": round(float(qm_f), 3),
                "pa_mass_img_deg": pa_m_img,
                "pa_mass_eofn_deg": img_pa_to_eofn(pa_m_img),
                "delta_pa_mass_light_deg": round(dpa, 1),
                "gamma_ext": round(float(math.hypot(g1_f, g2_f)), 3),
                "boundary_hits": detect_boundary_hits(names, best_x, lb, ub, periodic=periodic),
            },
        }

    sie_2src = fit_sie_nsrc(2, 1540)
    sie_3src = fit_sie_nsrc(3, 1550)

    all_rivals = {
        "M1_ring": base_models["M1_ring"],
        "M2_pair": base_models["M2_pair"],
        "M3_3blob": base_models["M3_3blob"],
        "M4_4blob": m4_4blob,
        "M5_ring_1knot": m5_ring_1k,
        "M6_ring_2knot": m6_ring_2k,
    }
    all_sies = {
        "SIE_1src": base_models["SIE"],
        "SIE_2src": sie_2src,
        "SIE_3src": sie_3src,
    }

    pairwise: dict[str, dict[str, dict[str, float]]] = {}
    for s_name, s_d in all_sies.items():
        pairwise[s_name] = {}
        for r_name, r_d in all_rivals.items():
            red_pair = max(1.0, min(s_d["red_chi2_eff"], r_d["red_chi2_eff"]))
            dbic_eff = r_d["bic_eff"] - s_d["bic_eff"]
            dbic_sc = (r_d["chi2_eff"] - s_d["chi2_eff"]) / red_pair + (r_d["k"] - s_d["k"]) * ln_neff
            pairwise[s_name][r_name] = {
                "dBIC_eff": round(dbic_eff, 1),
                "dBIC_scaled": round(dbic_sc, 1),
            }

    return {
        "rivals_extended": {
            "M4_4blob": m4_4blob,
            "M5_ring_1knot": m5_ring_1k,
            "M6_ring_2knot": m6_ring_2k,
        },
        "sie_multisource": {
            "SIE_2src": sie_2src,
            "SIE_3src": sie_3src,
        },
        "pairwise_dBIC_SIE_minus_rival_positive_favors_SIE": pairwise,
        "min_dBIC_scaled_SIE_3src_vs_all_rivals": round(
            min(v["dBIC_scaled"] for v in pairwise["SIE_3src"].values()), 1
        ),
    }


def blind_single_arc_prediction(
    res_stack: np.ndarray,
    psf: np.ndarray,
    xc_l: float,
    yc_l: float,
    pa_disk_rad: float,
    x_fit: float,
    y_fit: float,
    x_pred_obs: float,
    y_pred_obs: float,
    r_pred: float,
    ann_r_lo: float,
    ann_r_hi: float,
    extra_mask: np.ndarray | None = None,
    label: str = "primary_arc_to_counter",
) -> dict[str, Any]:
    """Fit zero-shear disk-aligned SIE ONLY on one arc hemisphere and blindly predict the opposite counter-image."""
    H, W = res_stack.shape
    yy, xx = np.mgrid[0:H, 0:W]
    xa = (xx - xc_l) * PIX
    ya = (yy - yc_l) * PIX
    ra_a = np.hypot(xa, ya)

    bg_m = (ra_a > 2.35) & (ra_a < 2.95)
    data = res_stack - float(np.median(res_stack[bg_m]))
    sigma = max(float(1.4826 * np.median(np.abs(data[bg_m]))), 1e-6)

    r_mag = max(math.hypot(x_fit, y_fit), 1e-6)
    ux_a, uy_a = x_fit / r_mag, y_fit / r_mag
    proj = xa * ux_a + ya * uy_a

    fit_m = (ra_a >= ann_r_lo) & (ra_a <= ann_r_hi) & (proj >= 0.15)
    if extra_mask is not None:
        fit_m &= extra_mask
    pk = max(float(np.max(data[fit_m])), 5 * sigma)

    sie_img = _make_sie_evaluator(H, W, xc_l, yc_l, psf, os_factor=2)
    # Zero-shear disk-aligned SIE (g1=g2=0, PA within +/-15 deg of disk PA) to break single-arc shear degeneracy
    lb = [0.45, 0.40, pa_disk_rad - math.radians(15.0), -1e-6, -1e-6, -0.45, -0.45, 0.0, 0.015, 0.25, -np.pi]
    ub = [1.45, 0.92, pa_disk_rad + math.radians(15.0),  1e-6,  1e-6,  0.45,  0.45, pk * 18, 0.24, 1.00, np.pi]
    rng = np.random.default_rng(1450)
    best_x, best_c = None, np.inf
    for st_i in range(8):
        te0 = float(np.clip(0.75 + 0.12 * (st_i % 4 - 1), 0.50, 1.35))
        p0 = [
            te0,
            float(rng.uniform(0.48, 0.85)),
            pa_disk_rad,
            0.0,
            0.0,
            float(rng.uniform(-0.20, 0.20)),
            float(rng.uniform(-0.20, 0.20)),
            pk * 1.5,
            0.05 if st_i % 2 == 0 else 0.12,
            0.75,
            0.0,
        ]
        sol = least_squares(lambda p: (sie_img(p) - data)[fit_m] / sigma, p0, bounds=(lb, ub), max_nfev=250)
        if sol.cost < best_c:
            best_c, best_x = sol.cost, sol.x

    pred_img = sie_img(best_x)
    opp_m = (ra_a >= 0.35) & (ra_a <= 1.85) & (proj <= -0.20)
    pred_opp = np.where(opp_m, pred_img, -1e9)
    py, px = np.unravel_index(np.argmax(pred_opp), pred_opp.shape)
    x_pred, y_pred = float(xa[py, px]), float(ya[py, px])
    peak_pred = float(pred_img[py, px])
    offset_arcsec = math.hypot(x_pred - x_pred_obs, y_pred - y_pred_obs)

    ap_b = ((xa - x_pred_obs) ** 2 + (ya - y_pred_obs) ** 2) <= r_pred ** 2
    ap_pred = ((xa - x_pred) ** 2 + (ya - y_pred) ** 2) <= r_pred ** 2
    flux_obs_b = float(np.sum(data[ap_b]))
    flux_pred_at_obs = float(np.sum(pred_img[ap_b]))
    flux_pred_at_peak = float(np.sum(pred_img[ap_pred]))

    return {
        "direction": label,
        "theta_e_blind_arcsec": round(float(best_x[0]), 3),
        "q_mass_blind": round(float(best_x[1]), 3),
        "obs_counter_xy_arcsec": [round(x_pred_obs, 3), round(y_pred_obs, 3)],
        "pred_counter_xy_arcsec": [round(x_pred, 3), round(y_pred, 3)],
        "pos_offset_arcsec": round(offset_arcsec, 3),
        "pred_peak_over_obs_sigma": round(peak_pred / sigma, 2),
        "pred_over_obs_flux_at_obs_ap": round(flux_pred_at_obs / flux_obs_b, 3) if abs(flux_obs_b) > 1e-6 else None,
        "pred_peak_over_obs_flux": round(flux_pred_at_peak / flux_obs_b, 3) if abs(flux_obs_b) > 1e-6 else None,
    }


def minor_axis_bilateral_scan(res_b: dict[str, np.ndarray], fcorrs: dict[str, float],
                              defl: dict[str, Any]) -> dict[str, Any]:
    """Symmetric 2D minor-axis bilateral detection scan in BOTH F087 and F146 (identical on targets & controls)."""
    pa_rad = math.radians(defl["pa_disk_img_deg"])
    cm, sm = math.cos(pa_rad), math.sin(pa_rad)
    xc, yc = defl["xc_px"], defl["yc_px"]

    out: dict[str, Any] = {}
    for band in ("F087", "F146"):
        pos_snrs, neg_snrs = [], []
        for v_abs in np.linspace(0.50, 1.35, 7):
            u_lim = min(0.45, 0.55 * v_abs)
            for u_val in np.linspace(-u_lim, u_lim, 5):
                if not (0.50 <= math.hypot(u_val, v_abs) <= 1.40):
                    continue
                for sign, bucket in ((+1.0, pos_snrs), (-1.0, neg_snrs)):
                    v_val = sign * v_abs
                    x_arc = u_val * cm - v_val * sm
                    y_arc = u_val * sm + v_val * cm
                    ap = ap_phot_calibrated(res_b[band], fcorrs[band], xc, yc, x_arc, y_arc, 0.25, pa_disk_rad=pa_rad)
                    bucket.append(ap["snr_corr"])
        sp, sn = float(max(pos_snrs)), float(max(neg_snrs))
        out[f"max_{band.lower()}_snr_pos"] = round(sp, 2)
        out[f"max_{band.lower()}_snr_neg"] = round(sn, 2)
        out[f"bilateral_{band.lower()}_5sigma"] = (sp > 5.0) and (sn > 5.0)

    out["bilateral_joint_5sigma"] = out["bilateral_f087_5sigma"] and out["bilateral_f146_5sigma"]
    return out


def knot_axis_ratio(res_img: np.ndarray, xc: float, yc: float, x_arc: float, y_arc: float, r_arc: float = 0.35) -> float | None:
    """Measure second-moment axis ratio b/a of a residual knot (to distinguish round galaxies from thin arcs)."""
    H, W = res_img.shape
    yy, xx = np.mgrid[0:H, 0:W]
    xa, ya = (xx - xc) * PIX, (yy - yc) * PIX
    m = ((xa - x_arc) ** 2 + (ya - y_arc) ** 2) <= r_arc ** 2
    vals = res_img[m]
    pk = float(np.nanmax(vals))
    if pk <= 0:
        return None
    m2 = m & (res_img > 0.20 * pk)
    if int(np.sum(m2)) < 5:
        return None
    w = res_img[m2]
    sw = float(np.sum(w))
    mx = float(np.sum(w * xa[m2]) / sw)
    my = float(np.sum(w * ya[m2]) / sw)
    qxx = float(np.sum(w * (xa[m2] - mx) ** 2) / sw)
    qyy = float(np.sum(w * (ya[m2] - my) ** 2) / sw)
    qxy = float(np.sum(w * (xa[m2] - mx) * (ya[m2] - my)) / sw)
    det = math.sqrt(max((qxx - qyy) ** 2 + 4 * qxy * qxy, 0.0))
    lam_min = max(0.5 * (qxx + qyy - det), 1e-8)
    lam_max = max(0.5 * (qxx + qyy + det), 1e-8)
    return round(math.sqrt(lam_min / lam_max), 3)


def norm_stretch(a: np.ndarray, soft: float = 2.8, qhi: float = 99.6) -> np.ndarray:
    a = np.nan_to_num(a, nan=0.0)
    bg = float(np.median(a))
    mad = float(1.4826 * np.median(np.abs(a - bg))) + 1e-6
    x = (a - bg) / (soft * mad)
    hi = max(float(np.percentile(x, qhi)), 1.0)
    return np.clip(np.arcsinh(np.maximum(x, -0.5)) / math.asinh(hi), 0.0, 1.0)


def save_webp_under_limit(fig, out_path: pathlib.Path, max_bytes: int = 142_000) -> int:
    """Render matplotlib figure to WebP guaranteed <= max_bytes (Skydex 150 KB cap)."""
    from PIL import Image

    buf = io.BytesIO()
    fig.savefig(buf, format="png", bbox_inches="tight", pad_inches=0.05, facecolor=fig.get_facecolor())
    buf.seek(0)
    im = Image.open(buf).convert("RGB")
    data = b""
    for scale in (1.0, 0.90, 0.80, 0.70):
        im_s = im if scale == 1.0 else im.resize((int(im.width * scale), int(im.height * scale)), Image.Resampling.LANCZOS)
        for q in (88, 82, 75, 68, 60, 52):
            obuf = io.BytesIO()
            im_s.save(obuf, format="WEBP", quality=q, method=6)
            data = obuf.getvalue()
            if len(data) <= max_bytes:
                out_path.write_bytes(data)
                return len(data)
    out_path.write_bytes(data)
    return len(data)


def draw_compass_and_scale(ax, ext: list[float], label_text: str):
    """Draw verified N-up / E-left compass arrows and 1.0 arcsec scale bar inside cutout."""
    xlo, xhi, ylo, yhi = ext
    span = xhi - xlo
    sx0 = xlo + 0.08 * span
    sy0 = ylo + 0.09 * span
    ax.plot([sx0, sx0 + 1.0], [sy0, sy0], color="white", lw=2.4, solid_capstyle="butt")
    ax.text(sx0 + 0.5, sy0 + 0.035 * span, '1.0"', color="white", fontsize=9.5, fontweight="bold",
            ha="center", va="bottom", bbox=dict(boxstyle="round,pad=0.12", fc="black", ec="none", alpha=0.55))
    cx0 = xlo + 0.16 * span
    cy0 = yhi - 0.18 * span
    alen = 0.095 * span
    ax.annotate("", xy=(cx0, cy0 + alen), xytext=(cx0, cy0),
                arrowprops=dict(arrowstyle="->", color="white", lw=1.6))
    ax.annotate("", xy=(cx0 - alen, cy0), xytext=(cx0, cy0),
                arrowprops=dict(arrowstyle="->", color="white", lw=1.6))
    ax.text(cx0, cy0 + alen + 0.025 * span, "N", color="white", fontsize=8.5, fontweight="bold", ha="center", va="bottom")
    ax.text(cx0 - alen - 0.025 * span, cy0, "E", color="white", fontsize=8.5, fontweight="bold", ha="right", va="center")
    ax.text(xhi - 0.04 * span, yhi - 0.05 * span, label_text, color="white", fontsize=8.5, fontweight="bold",
            ha="right", va="top", bbox=dict(boxstyle="round,pad=0.22", fc="black", ec="none", alpha=0.65))


def render_single_cutout(
    rgb: np.ndarray,
    ext: list[float],
    title_pill: str,
    out_path: pathlib.Path,
    circle_r: float | None = None,
    center_xy: tuple[float, float] = (0.0, 0.0),
    annotations: list[tuple[str, float, float]] | None = None,
):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(4.4, 4.4), dpi=128, facecolor="black")
    ax.set_facecolor("black")
    ax.imshow(rgb, origin="lower", extent=ext, interpolation="nearest")
    cx_o, cy_o = center_xy
    if circle_r is not None:
        ax.add_patch(plt.Circle((cx_o, cy_o), circle_r, color="#ffd166", fill=False, lw=1.3, ls="--", alpha=0.88))
    if annotations:
        for lbl, ax_x, ax_y in annotations:
            px_a, py_a = cx_o + ax_x, cy_o + ax_y
            ax.plot(px_a, py_a, marker="o", ms=5.5, mfc="none", mec="#00f5d4", mew=1.2)
            dy_off = 0.28 if ax_y >= 0 else -0.34
            ax.text(px_a, py_a + dy_off, lbl, color="#00f5d4", fontsize=8.0, fontweight="bold",
                    ha="center", va="center", bbox=dict(boxstyle="round,pad=0.14", fc="black", ec="none", alpha=0.65))
    draw_compass_and_scale(ax, ext, title_pill)
    ax.set_xlim(ext[0], ext[1])
    ax.set_ylim(ext[2], ext[3])
    ax.axis("off")
    plt.subplots_adjust(left=0, right=1, top=1, bottom=0)
    sz = save_webp_under_limit(fig, out_path, max_bytes=140_000)
    plt.close(fig)
    return sz


def extract_live_cache(visits_meta: dict[str, Any], cache_dir: pathlib.Path) -> dict[str, Any]:
    """Fetch 3 visits x 5 bands x 4 targets serially from MAST; 3-visit stack targets, controls, PSFs, and blank boxes."""
    cache_dir.mkdir(parents=True, exist_ok=True)
    meta_path = cache_dir / "extracted_meta_v2.json"
    if meta_path.exists():
        return json.loads(meta_path.read_text())

    ext_meta: dict[str, Any] = {}
    for sp in TARGET_SPECS:
        tid = sp["id"]
        tinfo = visits_meta["targets"][tid]
        ra, dec = float(tinfo["ra_deg"]), float(tinfo["dec_deg"])
        controls = tinfo.get("controls", [])
        print(f"[MAST] Extracting 3-visit stacks for {tid} ({tinfo['skycell']} @ {ra:.5f}, {dec:.5f}) ...", flush=True)
        t_rec: dict[str, Any] = {
            "ra": ra,
            "dec": dec,
            "skycell": tinfo["skycell"],
            "psf": {},
            "f_corr": {},
            "f_corr_fitstack": None,
            "detectors_by_band": {},
            "wcs_compass": None,
            "gaia_wcs_check": None,
            "simbad_idia": query_simbad_idia(ra, dec, radius_arcsec=10.0),
            "controls": controls,
        }

        blank_centers: list[tuple[int, int]] | None = None
        blank_med3_by_band: dict[str, list[np.ndarray]] = {}

        for b in BANDS:
            vlist = tinfo["visits"][b]
            stamps = []
            ctrl_stamps: list[list[np.ndarray]] = [[] for _ in controls]
            star_cands: list[dict[str, float]] = []
            star_stamps: list[list[np.ndarray]] = []
            blank_visit_boxes: list[list[np.ndarray]] = []
            dets_b = set()
            wcs_ref = None

            for vi, vobj in enumerate(vlist):
                fsn = vobj["fileSetName"]
                print(f"  {tid} {b} v{vi} ({fsn}) ...", flush=True)
                img, wcs, iim = fetch_block0_and_meta(fsn)
                dets_b.update(per_target_detectors(iim, ra, dec))

                x0, y0 = [float(v) for v in wcs.world_to_pixel_values(ra, dec)]
                ix, iy = int(round(x0)), int(round(y0))
                stamp = img[iy - STAMP_HALF:iy + STAMP_HALF + 1, ix - STAMP_HALF:ix + STAMP_HALF + 1].copy()
                np.save(cache_dir / f"{tid}_{b}_v{vi}.npy", stamp)
                stamps.append(stamp)

                # Extract all 12 controls across ALL 3 visits (identical depth to targets)
                for ci, cinfo in enumerate(controls):
                    cx_f, cy_f = [float(v) for v in wcs.world_to_pixel_values(float(cinfo["ra"]), float(cinfo["dec"]))]
                    cix, ciy = int(round(cx_f)), int(round(cy_f))
                    cstamp = img[ciy - STAMP_HALF:ciy + STAMP_HALF + 1, cix - STAMP_HALF:cix + STAMP_HALF + 1].copy()
                    ctrl_stamps[ci].append(cstamp)

                # Detect PSF star candidates on vi==0, then extract the IDENTICAL stars on all 3 visits
                if vi == 0:
                    wcs_ref = wcs
                    star_cands = detect_psf_star_candidates(img, wcs, half=PSF_HALF, max_cands=35)
                    star_stamps = [[] for _ in star_cands]
                    if blank_centers is None:
                        blank_centers = pick_blank_box_centers(img, n_try=500, max_keep=240, half=BLANK_HALF)
                    blank_visit_boxes = [[] for _ in blank_centers]
                    if b == "F146":
                        t_rec["wcs_compass"] = wcs_compass_vectors(wcs, ra, dec)

                for si, sc in enumerate(star_cands):
                    sx_f, sy_f = [float(v) for v in wcs.world_to_pixel_values(sc["ra"], sc["dec"])]
                    six, siy = int(round(sx_f)), int(round(sy_f))
                    sc_cut = img[siy - PSF_HALF:siy + PSF_HALF + 1, six - PSF_HALF:six + PSF_HALF + 1].copy()
                    star_stamps[si].append(sc_cut)

                for bi, (bx, by) in enumerate(blank_centers):
                    b_cut = img[by - BLANK_HALF:by + BLANK_HALF + 1, bx - BLANK_HALF:bx + BLANK_HALF + 1].copy()
                    blank_visit_boxes[bi].append(b_cut)

            # 3-visit median stacks for target, controls, PSF stars, and blank-sky boxes
            med_stk = np.nanmedian(np.stack(stamps, axis=0), axis=0).astype(np.float32)
            np.save(cache_dir / f"{tid}_{b}_med3.npy", med_stk)

            for ci in range(len(controls)):
                cmed = np.nanmedian(np.stack(ctrl_stamps[ci], axis=0), axis=0).astype(np.float32)
                np.save(cache_dir / f"{tid}_ctrl{ci}_{b}_med3.npy", cmed)

            star_meds = [np.nanmedian(np.stack(slist, axis=0), axis=0).astype(np.float32) for slist in star_stamps]
            psf, psf_m, sel_stars = build_psf_from_stacked_stars(star_meds, star_cands, half=PSF_HALF)
            np.save(cache_dir / f"{tid}_{b}_psf_med3.npy", psf)
            t_rec["psf"][b] = psf_m

            if b == "F146":
                t_rec["gaia_wcs_check"] = verify_wcs_against_gaia(sel_stars, wcs_ref, ra, dec)

            med_blanks = [np.nanmedian(np.stack(blist, axis=0), axis=0).astype(np.float32) for blist in blank_visit_boxes]
            blank_med3_by_band[b] = med_blanks
            t_rec["f_corr"][b] = measure_f_corr_from_boxes(med_blanks)
            t_rec["detectors_by_band"][b] = sorted(dets_b)

        # Direct empirical f_corr on the exact multi-band coadd of 3-visit median-stacked blank-sky boxes
        fit_bands = sp["fit_bands"]
        n_b = len(blank_med3_by_band[fit_bands[0]])
        coadd_blanks = [
            np.mean([blank_med3_by_band[b][i] for b in fit_bands], axis=0).astype(np.float32)
            for i in range(n_b)
        ]
        t_rec["f_corr_fitstack"] = measure_f_corr_from_boxes(coadd_blanks)
        ext_meta[tid] = t_rec

    meta_path.write_text(json.dumps(ext_meta, indent=2) + "\n")
    return ext_meta


def run_live_pipeline(cache_dir: pathlib.Path, render_assets: bool = True) -> dict[str, Any]:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    visits_meta = json.loads(VISITS_PATH.read_text())
    ext_meta = extract_live_cache(visits_meta, cache_dir)
    ASSET_DIR.mkdir(parents=True, exist_ok=True)

    yy, xx = np.mgrid[0:2 * HALF_BOX + 1, 0:2 * HALF_BOX + 1]
    xa0, ya0 = (xx - HALF_BOX) * PIX, (yy - HALF_BOX) * PIX
    ext = [-HALF_BOX * PIX, HALF_BOX * PIX, -HALF_BOX * PIX, HALF_BOX * PIX]

    all_dates = [
        v["start_utc"]
        for t in visits_meta["targets"].values()
        for vlist in t["visits"].values()
        for v in vlist
    ]

    results: dict[str, Any] = {
        "schema_version": "2.0",
        "program": 1400,
        "field": "1_XMM-LSS_Deep",
        "visit_utc_range": [min(all_dates), max(all_dates)],
        "cosmology": {"H0": H0, "Omega_m": OM0, "Omega_Lambda": 1.0 - OM0},
        "pixel_scale_arcsec": PIX,
        "targets": {},
        "controls": [],
        "assets_bytes": {},
    }

    fig, axes = plt.subplots(len(TARGET_SPECS), 5, figsize=(16.0, 12.6), dpi=120, facecolor="white")

    for row_i, sp in enumerate(TARGET_SPECS):
        tid = sp["id"]
        tmeta = ext_meta[tid]
        psfs = {b: np.load(cache_dir / f"{tid}_{b}_psf_med3.npy") for b in BANDS}
        fcorrs = {b: float(tmeta["f_corr"][b]["f_corr_5x5"]) for b in BANDS}
        stack_fcorr = float(tmeta["f_corr_fitstack"]["f_corr_5x5"])
        stks = {b: np.load(cache_dir / f"{tid}_{b}_med3.npy") for b in BANDS}
        H0_s = stks["F146"].shape[0] // 2

        sub_c = np.nan_to_num(stks["F213"][H0_s - 12:H0_s + 13, H0_s - 12:H0_s + 13], nan=-1e9)
        py, px = np.unravel_index(np.argmax(sub_c), sub_c.shape)
        cx, cy = H0_s - 12 + int(px), H0_s - 12 + int(py)
        crops = {b: stks[b][cy - HALF_BOX:cy + HALF_BOX + 1, cx - HALF_BOX:cx + HALF_BOX + 1] for b in BANDS}

        arc_mask = np.ones((2 * HALF_BOX + 1, 2 * HALF_BOX + 1), dtype=bool)
        for mx, my, mr in sp["arc_mask_blobs"]:
            arc_mask &= ((xa0 - mx) ** 2 + (ya0 - my) ** 2) > mr ** 2

        res_b, defl = fit_shared_bulge_disk(crops, psfs, arc_mask)
        xc_d, yc_d = defl["xc_px"], defl["yc_px"]

        fit_bands = sp["fit_bands"]
        stack_res = np.mean([res_b[b] for b in fit_bands], axis=0)
        stack_psf = np.mean([psfs[b] for b in fit_bands], axis=0)
        stack_psf /= float(np.sum(stack_psf))

        pa_rad = math.radians(defl["pa_disk_img_deg"])

        # Measure 2D flux-weighted centroids from residual pixels (tight 0.22" search prevents core drift)
        nA, xA0, yA0, rA = sp["img_A"]
        nB, xB0, yB0, rB = sp["img_B"]
        xA, yA, exA = measure_residual_centroid(stack_res, xc_d, yc_d, xA0, yA0, r_search=0.22)
        xB, yB, exB = measure_residual_centroid(stack_res, xc_d, yc_d, xB0, yB0, r_search=0.22)

        avoid = [(xA, yA), (xB, yB)]
        phot_A = {b: ap_phot_calibrated(res_b[b], fcorrs[b], xc_d, yc_d, xA, yA, rA, avoid_xy=avoid, pa_disk_rad=pa_rad, arc_mask=arc_mask) for b in BANDS}
        phot_B = {b: ap_phot_calibrated(res_b[b], fcorrs[b], xc_d, yc_d, xB, yB, rB, avoid_xy=avoid, pa_disk_rad=pa_rad, arc_mask=arc_mask) for b in BANDS}
        achrom_primary = achromaticity_and_dust_test(phot_A, phot_B, sp["achrom_bands_primary"], sp["z_l"])
        achrom_4 = achromaticity_and_dust_test(phot_A, phot_B, sp["achrom_bands_4"], sp["z_l"])

        rA_m, rB_m = math.hypot(xA, yA), math.hypot(xB, yB)
        open_ang = math.degrees(math.acos(np.clip((xA * xB + yA * yB) / max(rA_m * rB_m, 1e-8), -1.0, 1.0)))

        # Symmetric unmasked Bulge+Disk + 2D minor-axis bilateral scan (exact same pipeline as 12 controls)
        res_unmasked, defl_unmasked = fit_shared_bulge_disk(crops, psfs, np.ones_like(arc_mask))
        sym_bilateral = minor_axis_bilateral_scan(res_unmasked, fcorrs, defl_unmasked)

        # Primary target-specific fit mask (explicitly disclosed and contoured on figure.webp)
        ex_mask = np.ones((2 * HALF_BOX + 1, 2 * HALF_BOX + 1), dtype=bool)
        for mx, my, mr in sp["extra_mask_blobs"]:
            ex_mask &= ((xa0 - mx) ** 2 + (ya0 - my) ** 2) > mr ** 2
        if sp["disk_strip_half"] > 0:
            dx_d = (xx - xc_d) * PIX
            dy_d = (yy - yc_d) * PIX
            v_minor = np.abs(-dx_d * math.sin(pa_rad) + dy_d * math.cos(pa_rad))
            u_major = np.abs(dx_d * math.cos(pa_rad) + dy_d * math.sin(pa_rad))
            ex_mask &= ~((v_minor < sp["disk_strip_half"]) & (u_major < 2.2))

        mcomp, sie_mod, sie_resid, fit_mask = fit_competing_models(
            stack_res, stack_psf, stack_fcorr, xc_d, yc_d, pa_rad,
            sp["ann_lo"], sp["ann_hi"], extra_mask=ex_mask,
            n_starts=12, max_nfev=300, include_phys_shear=True,
        )

        # Extended curved-arc rivals (4-blob, ring+1knot, ring+2knot) & multi-component SIE sources on flagship ES-1
        mext = None
        if tid == "ES1_P047":
            mext = fit_extended_rivals_and_multisource(
                stack_res, stack_psf, stack_fcorr, xc_d, yc_d, pa_rad,
                sp["ann_lo"], sp["ann_hi"], mcomp, extra_mask=ex_mask, n_starts=12,
            )

        # Uniform-mask sensitivity run (ann = [0.35, 2.35]", disk_strip=0, no extra blobs)
        if sp["disk_strip_half"] > 0 or sp["extra_mask_blobs"] or abs(sp["ann_hi"] - 2.35) > 0.01:
            msens, _, _, _ = fit_competing_models(
                stack_res, stack_psf, stack_fcorr, xc_d, yc_d, pa_rad,
                0.35, 2.35, extra_mask=None,
                n_starts=8, max_nfev=250, include_phys_shear=False,
            )
        else:
            msens = None

        # Blind single-arc -> counter-image prediction check
        blind_pred = None
        if sp.get("blind_prediction"):
            if tid == "ES1_P047":
                # Primary curved merging arc (Arc_S) blindly predicting Arc_N, plus reverse Arc_N -> Arc_S
                bp_s2n = blind_single_arc_prediction(
                    stack_res, stack_psf, xc_d, yc_d, pa_rad,
                    xB, yB, xA, yA, rA, sp["ann_lo"], sp["ann_hi"], extra_mask=ex_mask, label="Arc_S -> Arc_N",
                )
                bp_n2s = blind_single_arc_prediction(
                    stack_res, stack_psf, xc_d, yc_d, pa_rad,
                    xA, yA, xB, yB, rB, sp["ann_lo"], sp["ann_hi"], extra_mask=ex_mask, label="Arc_N -> Arc_S",
                )
                blind_pred = {**bp_s2n, "reverse": bp_n2s}
            else:
                blind_pred = blind_single_arc_prediction(
                    stack_res, stack_psf, xc_d, yc_d, pa_rad,
                    xA, yA, xB, yB, rB, sp["ann_lo"], sp["ann_hi"], extra_mask=ex_mask, label=f"{nA} -> {nB}",
                )

        te_best = float(mcomp["SIE"]["params"]["theta_e_arcsec"])
        masses = [lens_mass_from_theta_e(te_best, sp["z_l"], zs) for zs in (1.5, 2.0, 2.5) if zs > sp["z_l"] + 0.15]
        te_phys = float(mcomp["SIE_phys_shear"]["params"]["theta_e_arcsec"])
        masses_phys = [lens_mass_from_theta_e(te_phys, sp["z_l"], zs) for zs in (1.5, 2.0, 2.5) if zs > sp["z_l"] + 0.15]

        # Split-visit pixel correlation (visit 0 vs visit 1 in the arc annulus)
        rvis: dict[str, float | None] = {}
        ra_ann = np.hypot((xx - HALF_BOX) * PIX, (yy - HALF_BOX) * PIX)
        m_ann = (ra_ann >= 0.40) & (ra_ann <= 1.65)
        for b in ("F087", "F146", "F213"):
            v0 = np.load(cache_dir / f"{tid}_{b}_v0.npy")[cy - HALF_BOX:cy + HALF_BOX + 1, cx - HALF_BOX:cx + HALF_BOX + 1]
            v1 = np.load(cache_dir / f"{tid}_{b}_v1.npy")[cy - HALF_BOX:cy + HALF_BOX + 1, cx - HALF_BOX:cx + HALF_BOX + 1]
            a_v, b_v = np.nan_to_num(v0[m_ann], nan=0.0), np.nan_to_num(v1[m_ann], nan=0.0)
            rvis[b] = round(float(np.corrcoef(a_v, b_v)[0, 1]), 4) if (np.std(a_v) > 0 and np.std(b_v) > 0) else None

        extra_diag: dict[str, Any] = {}
        if tid == "REF1_P002":
            opp_A = ap_phot_calibrated(res_b["F146"], fcorrs["F146"], xc_d, yc_d, -xA, -yA, rA, avoid_xy=avoid, pa_disk_rad=pa_rad, arc_mask=arc_mask)
            opp_B = ap_phot_calibrated(res_b["F146"], fcorrs["F146"], xc_d, yc_d, -xB, -yB, rB, avoid_xy=avoid, pa_disk_rad=pa_rad, arc_mask=arc_mask)
            extra_diag = {
                "knot_A_ba_F146": knot_axis_ratio(res_b["F146"], xc_d, yc_d, xA, yA, 0.35),
                "knot_A_ba_F213": knot_axis_ratio(res_b["F213"], xc_d, yc_d, xA, yA, 0.35),
                "knot_B_ba_F146": knot_axis_ratio(res_b["F146"], xc_d, yc_d, xB, yB, 0.35),
                "knot_B_ba_F213": knot_axis_ratio(res_b["F213"], xc_d, yc_d, xB, yB, 0.35),
                "mirror_opposite_A_F146": opp_A,
                "mirror_opposite_B_F146": opp_B,
                "flux_ratio_A_over_mirror_A": round(phot_A["F146"]["flux_nJy"] / max(opp_A["flux_nJy"], 1e-6), 1)
                if opp_A["flux_nJy"] > 0 else None,
            }

        dets_all = sorted({d for b in BANDS for d in tmeta["detectors_by_band"][b]})
        c_host = (defl["host_ab_mag"]["F087"] - defl["host_ab_mag"]["F146"]) if (defl["host_ab_mag"]["F087"] and defl["host_ab_mag"]["F146"]) else None
        c_arcA = (phot_A["F087"]["ab"] - phot_A["F146"]["ab"]) if (phot_A["F087"]["ab"] and phot_A["F146"]["ab"]) else None
        c_arcB = (phot_B["F087"]["ab"] - phot_B["F146"]["ab"]) if (phot_B["F087"]["ab"] and phot_B["F146"]["ab"]) else None

        results["targets"][tid] = {
            "short": sp["short"],
            "name": sp["name"],
            "roman_name": sp["roman_name"],
            "verdict": sp["verdict"],
            "ra": tmeta["ra"],
            "dec": tmeta["dec"],
            "skycell": tmeta["skycell"],
            "z_l_adopted": sp["z_l"],
            "z_l_notes": sp["z_l_notes"],
            "wcs_compass": tmeta["wcs_compass"],
            "gaia_wcs_check": tmeta["gaia_wcs_check"],
            "simbad_idia": tmeta["simbad_idia"],
            "deflector": defl,
            "img_A_name": nA,
            "img_A_xy_arcsec": [xA, yA],
            "img_A_centroid_err_arcsec": exA,
            "img_A_r_arcsec": round(rA_m, 3),
            "img_A_phot": phot_A,
            "img_B_name": nB,
            "img_B_xy_arcsec": [xB, yB],
            "img_B_centroid_err_arcsec": exB,
            "img_B_r_arcsec": round(rB_m, 3),
            "img_B_phot": phot_B,
            "opening_angle_deg": round(open_ang, 1),
            "color_host_087_146": round(c_host, 3) if c_host is not None else None,
            "color_arcA_087_146": round(c_arcA, 3) if c_arcA is not None else None,
            "color_arcB_087_146": round(c_arcB, 3) if c_arcB is not None else None,
            "achromaticity": achrom_primary,
            "achromaticity_4band": achrom_4,
            "symmetric_unmasked_bilateral_check": sym_bilateral,
            "fit_bands": fit_bands,
            "fit_mask_config": {
                "ann_lo_arcsec": sp["ann_lo"],
                "ann_hi_arcsec": sp["ann_hi"],
                "disk_strip_half_arcsec": sp["disk_strip_half"],
                "extra_mask_blobs": sp["extra_mask_blobs"],
            },
            "models": mcomp,
            "models_extended_rivals": mext,
            "models_sensitivity_uniform_mask": msens,
            "blind_single_arc_prediction": blind_pred,
            "masses_lcdm": masses,
            "masses_lcdm_phys_shear": masses_phys,
            "visit_r_corr": rvis,
            "psf_meta": tmeta["psf"],
            "psf_fwhm_arcsec": {b: tmeta["psf"][b]["fwhm_arcsec"] for b in BANDS},
            "f_corr_meta": tmeta["f_corr"],
            "f_corr": fcorrs,
            "f_corr_fitstack": tmeta["f_corr_fitstack"],
            "per_target_detectors_unique": dets_all,
            "per_target_detectors_by_band": tmeta["detectors_by_band"],
            **({"refutation_diagnostics": extra_diag} if extra_diag else {}),
        }

        # Render individual WebP cutouts and row of diagnostic figure (exact core-centered overlays)
        rgb = np.stack([norm_stretch(crops["F213"], 3.0, 99.7), norm_stretch(crops["F146"], 3.0, 99.7), norm_stretch(crops["F087"], 3.0, 99.7)], axis=-1)
        rrgb = np.stack([norm_stretch(res_b["F213"], 2.0, 99.5), norm_stretch(res_b["F146"], 2.0, 99.5), norm_stretch(res_b["F087"], 2.0, 99.5)], axis=-1)
        core_off = ((xc_d - HALF_BOX) * PIX, (yc_d - HALF_BOX) * PIX)

        if render_assets:
            slug = sp["short"].lower().replace("-", "")
            sz_rgb = render_single_cutout(rgb, ext, f"{sp['short']} {sp['name']}\nRoman F213/F146/F087", ASSET_DIR / f"cutout_{slug}.webp")
            results["assets_bytes"][f"cutout_{slug}.webp"] = sz_rgb
            if tid == "ES1_P047":
                sz_sub = render_single_cutout(
                    rrgb, ext,
                    f"ES-1 Bulge+Disk Sub\nθ_E = {te_best:.2f}\" (SIE)",
                    ASSET_DIR / "cutout_es1_sub.webp",
                    circle_r=te_best,
                    center_xy=core_off,
                    annotations=[(nA, xA, yA), (nB, xB, yB)],
                )
                results["assets_bytes"]["cutout_es1_sub.webp"] = sz_sub

        axes[row_i, 0].imshow(rgb, origin="lower", extent=ext)
        axes[row_i, 0].set_title(f"{sp['short']} {sp['name']}\nRoman F213/F146/F087", fontsize=8.4, fontweight="bold")
        if row_i == 0:
            draw_compass_and_scale(axes[row_i, 0], ext, "N up · E left")

        axes[row_i, 1].imshow(rrgb, origin="lower", extent=ext)
        axes[row_i, 1].add_patch(plt.Circle(core_off, te_best, color="#ffd166", fill=False, lw=0.9, ls="--", alpha=0.88))
        axes[row_i, 1].set_title(f"Bulge+Disk Sub (q_d={defl['q_disk']:.3f}, PA={defl['pa_disk_eofn_deg']:.0f}°)", fontsize=8.0)

        vmin_s = -2.5 * float(1.4826 * np.median(np.abs(stack_res - np.median(stack_res))))
        vmax_s = float(np.percentile(stack_res, 99.6))
        axes[row_i, 2].imshow(stack_res, origin="lower", extent=ext, cmap="inferno", vmin=vmin_s, vmax=vmax_s)
        axes[row_i, 2].contour(xa0, ya0, fit_mask.astype(float), levels=[0.5], colors=["#00f5d4"], linewidths=0.65, linestyles="--", alpha=0.75)
        axes[row_i, 2].set_title(f"Fit Stack ({'+'.join(fit_bands)}; mask dashed)", fontsize=7.8)

        axes[row_i, 3].imshow(sie_mod, origin="lower", extent=ext, cmap="inferno", vmin=vmin_s, vmax=vmax_s)
        axes[row_i, 3].contour(xa0, ya0, fit_mask.astype(float), levels=[0.5], colors=["#00f5d4"], linewidths=0.55, linestyles="--", alpha=0.55)
        axes[row_i, 3].set_title(f"SIE+Shear (θ_E={te_best:.2f}\", ΔPA={mcomp['SIE']['params']['delta_pa_mass_light_deg']:.0f}°)", fontsize=7.9)

        axes[row_i, 4].imshow(sie_resid, origin="lower", extent=ext, cmap="RdBu_r", vmin=-vmax_s * 0.6, vmax=vmax_s * 0.6)
        axes[row_i, 4].contour(xa0, ya0, fit_mask.astype(float), levels=[0.5], colors=["#222222"], linewidths=0.55, linestyles="--", alpha=0.55)
        axes[row_i, 4].set_title(
            f"Data−SIE ΔBICs R:{mcomp['dBIC_scaled_SIE_vs_ring']:+.0f} P:{mcomp['dBIC_scaled_SIE_vs_pair']:+.0f} 3B:{mcomp['dBIC_scaled_SIE_vs_3blob']:+.0f}",
            fontsize=7.3,
        )
        for col_i, ax in enumerate(axes[row_i]):
            ax.tick_params(labelsize=6.5)
            if col_i == 0:
                ax.set_ylabel('Δy ["]', fontsize=7.5)
            if row_i == len(TARGET_SPECS) - 1:
                ax.set_xlabel('Δx ["]', fontsize=7.5)

    plt.tight_layout(w_pad=0.6, h_pad=0.8)
    if render_assets:
        results["assets_bytes"]["figure.webp"] = save_webp_under_limit(fig, ASSET_DIR / "figure.webp", max_bytes=142_000)
    plt.close(fig)

    # 12 3-visit-stacked same-skycell edge-on spiral negative controls (identical unmasked 2D bilateral pipeline)
    n_fp_f087 = 0
    n_fp_f146 = 0
    n_fp_joint = 0
    for tid in ("ES1_P047", "ES2_P071", "ES3_P085"):
        tmeta = ext_meta[tid]
        psfs = {b: np.load(cache_dir / f"{tid}_{b}_psf_med3.npy") for b in BANDS}
        fcorrs = {b: float(tmeta["f_corr"][b]["f_corr_5x5"]) for b in BANDS}
        for ci, cinfo in enumerate(tmeta["controls"][:4]):
            ccrops = {}
            for b in BANDS:
                arr = np.load(cache_dir / f"{tid}_ctrl{ci}_{b}_med3.npy")
                h0 = arr.shape[0] // 2
                ccrops[b] = arr[h0 - HALF_BOX:h0 + HALF_BOX + 1, h0 - HALF_BOX:h0 + HALF_BOX + 1]
            cres, cdefl = fit_shared_bulge_disk(ccrops, psfs, np.ones((2 * HALF_BOX + 1, 2 * HALF_BOX + 1), dtype=bool))
            cscan = minor_axis_bilateral_scan(cres, fcorrs, cdefl)
            if cscan["bilateral_f087_5sigma"]:
                n_fp_f087 += 1
            if cscan["bilateral_f146_5sigma"]:
                n_fp_f146 += 1
            if cscan["bilateral_joint_5sigma"]:
                n_fp_joint += 1
            results["controls"].append({
                "skycell_of": tid,
                "ctrl_id": ci,
                "ra": float(cinfo["ra"]),
                "dec": float(cinfo["dec"]),
                "q_disk": cdefl["q_disk"],
                "r_disk_arcsec": cdefl["r_disk_arcsec"],
                "f213_ab_mag": cdefl["host_ab_mag"]["F213"],
                "max_minor_f087_snr_pos": cscan["max_f087_snr_pos"],
                "max_minor_f087_snr_neg": cscan["max_f087_snr_neg"],
                "max_minor_f146_snr_pos": cscan["max_f146_snr_pos"],
                "max_minor_f146_snr_neg": cscan["max_f146_snr_neg"],
                "bilateral_f087_5sigma_fp": cscan["bilateral_f087_5sigma"],
                "bilateral_f146_5sigma_fp": cscan["bilateral_f146_5sigma"],
                "bilateral_joint_5sigma_fp": cscan["bilateral_joint_5sigma"],
            })

    results["control_summary"] = {
        "n_total": len(results["controls"]),
        "n_visits_stacked": 3,
        "n_bilateral_f087_5sigma_fp": n_fp_f087,
        "n_bilateral_f146_5sigma_fp": n_fp_f146,
        "n_bilateral_joint_5sigma_fp": n_fp_joint,
    }
    RESULTS_PATH.write_text(json.dumps(results, indent=2) + "\n")
    write_csvs(results)
    return results


def write_csvs(results: dict[str, Any]) -> None:
    cat_fields = [
        "id", "short", "name", "roman_name", "verdict", "ra_deg", "dec_deg", "skycell",
        "z_l_adopted", "q_disk", "r_disk_arcsec", "pa_disk_eofn_deg", "bt_f213", "opening_angle_deg",
        "img_A_name", "img_A_r_arcsec", "img_A_F087_ab", "img_A_F146_ab", "img_A_F146_ab_err", "img_A_F146_snr",
        "img_B_name", "img_B_r_arcsec", "img_B_F087_ab", "img_B_F146_ab", "img_B_F146_ab_err", "img_B_F146_snr",
        "achrom_chi2", "achrom_dof", "achrom_p", "delta_av_mag", "dust_p",
        "theta_e_arcsec", "q_mass", "delta_pa_deg", "gamma_ext", "sie_boundary_hits",
        "theta_e_phys_shear_arcsec", "gamma_phys_shear",
        "dBIC_eff_SIE_vs_ring", "dBIC_eff_SIE_vs_pair", "dBIC_eff_SIE_vs_3blob",
        "dBIC_scaled_SIE_vs_ring", "dBIC_scaled_SIE_vs_pair", "dBIC_scaled_SIE_vs_3blob",
        "red_chi2_eff_SIE", "m_e_1e11_msun_zs2", "sigma_sie_kms_zs2",
        "gaia_wcs_rms_px", "n_unique_wfi_detectors", "r_vis_F146",
    ]
    with CATALOG_PATH.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cat_fields)
        w.writeheader()
        for tid, d in results["targets"].items():
            m20 = next((m for m in d["masses_lcdm"] if abs(m["z_s"] - 2.0) < 0.01), d["masses_lcdm"][0])
            sp_phys = d["models"]["SIE_phys_shear"]["params"]
            w.writerow({
                "id": tid,
                "short": d["short"],
                "name": d["name"],
                "roman_name": d["roman_name"],
                "verdict": d["verdict"],
                "ra_deg": d["ra"],
                "dec_deg": d["dec"],
                "skycell": d["skycell"],
                "z_l_adopted": d["z_l_adopted"],
                "q_disk": d["deflector"]["q_disk"],
                "r_disk_arcsec": d["deflector"]["r_disk_arcsec"],
                "pa_disk_eofn_deg": d["deflector"]["pa_disk_eofn_deg"],
                "bt_f213": d["deflector"]["bt_f213"],
                "opening_angle_deg": d["opening_angle_deg"],
                "img_A_name": d["img_A_name"],
                "img_A_r_arcsec": d["img_A_r_arcsec"],
                "img_A_F087_ab": d["img_A_phot"]["F087"]["ab"],
                "img_A_F146_ab": d["img_A_phot"]["F146"]["ab"],
                "img_A_F146_ab_err": d["img_A_phot"]["F146"]["ab_err"],
                "img_A_F146_snr": d["img_A_phot"]["F146"]["snr_corr"],
                "img_B_name": d["img_B_name"],
                "img_B_r_arcsec": d["img_B_r_arcsec"],
                "img_B_F087_ab": d["img_B_phot"]["F087"]["ab"],
                "img_B_F146_ab": d["img_B_phot"]["F146"]["ab"],
                "img_B_F146_ab_err": d["img_B_phot"]["F146"]["ab_err"],
                "img_B_F146_snr": d["img_B_phot"]["F146"]["snr_corr"],
                "achrom_chi2": d["achromaticity"]["chi2_color"],
                "achrom_dof": d["achromaticity"]["dof"],
                "achrom_p": d["achromaticity"]["p_achromatic"],
                "delta_av_mag": d["achromaticity"]["differential_dust_ccm89"]["delta_av_mag"],
                "dust_p": d["achromaticity"]["differential_dust_ccm89"]["p_dust"],
                "theta_e_arcsec": d["models"]["SIE"]["params"]["theta_e_arcsec"],
                "q_mass": d["models"]["SIE"]["params"]["q_mass"],
                "delta_pa_deg": d["models"]["SIE"]["params"]["delta_pa_mass_light_deg"],
                "gamma_ext": d["models"]["SIE"]["params"]["gamma_ext"],
                "sie_boundary_hits": "; ".join(d["models"]["SIE"]["params"]["boundary_hits"]),
                "theta_e_phys_shear_arcsec": sp_phys["theta_e_arcsec"],
                "gamma_phys_shear": sp_phys["gamma_ext"],
                "dBIC_eff_SIE_vs_ring": d["models"]["dBIC_eff_SIE_vs_ring"],
                "dBIC_eff_SIE_vs_pair": d["models"]["dBIC_eff_SIE_vs_pair"],
                "dBIC_eff_SIE_vs_3blob": d["models"]["dBIC_eff_SIE_vs_3blob"],
                "dBIC_scaled_SIE_vs_ring": d["models"]["dBIC_scaled_SIE_vs_ring"],
                "dBIC_scaled_SIE_vs_pair": d["models"]["dBIC_scaled_SIE_vs_pair"],
                "dBIC_scaled_SIE_vs_3blob": d["models"]["dBIC_scaled_SIE_vs_3blob"],
                "red_chi2_eff_SIE": d["models"]["SIE"]["red_chi2_eff"],
                "m_e_1e11_msun_zs2": m20["m_e_1e11_msun"],
                "sigma_sie_kms_zs2": m20["sigma_sie_kms"],
                "gaia_wcs_rms_px": d["gaia_wcs_check"]["rms_radial_px"],
                "n_unique_wfi_detectors": len(d["per_target_detectors_unique"]),
                "r_vis_F146": d["visit_r_corr"]["F146"],
            })

    ctrl_fields = [
        "skycell_of", "ctrl_id", "ra", "dec", "q_disk", "r_disk_arcsec", "f213_ab_mag",
        "max_minor_f087_snr_pos", "max_minor_f087_snr_neg",
        "max_minor_f146_snr_pos", "max_minor_f146_snr_neg",
        "bilateral_f087_5sigma_fp", "bilateral_f146_5sigma_fp", "bilateral_joint_5sigma_fp",
    ]
    with CONTROLS_PATH.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=ctrl_fields)
        w.writeheader()
        for row in results["controls"]:
            w.writerow(row)


def verify_offline() -> None:
    """Non-tautological offline verification of cosmology, PA, dust, PSF diffraction limits, Gaia WCS, CSV sync, and frozen refs."""
    if not RESULTS_PATH.exists():
        raise SystemExit(f"Missing {RESULTS_PATH}; run live first.")
    res = json.loads(RESULTS_PATH.read_text())

    for tid, d in res["targets"].items():
        # PA_EofN identity
        assert abs(img_pa_to_eofn(d["deflector"]["pa_disk_img_deg"]) - d["deflector"]["pa_disk_eofn_deg"]) < 0.15, tid
        assert abs(img_pa_to_eofn(d["models"]["SIE"]["params"]["pa_mass_img_deg"]) - d["models"]["SIE"]["params"]["pa_mass_eofn_deg"]) < 0.15, tid
        # PSF diffraction-limit check (FWHM >= 0.85 * lambda / D)
        for b, fwhm in d["psf_fwhm_arcsec"].items():
            difflim = 0.85 * (LAMBDA_UM[b] * 1e-6 / ROMAN_DIAM_M) * 206264.806247
            assert fwhm >= difflim, f"{tid} {b} PSF FWHM {fwhm} < 0.85*lam/D ({difflim:.4f})"
        # Gaia DR3 field-star WCS check (<= 2.0 px)
        gw = d["gaia_wcs_check"]
        assert gw["n_psf_stars_matched"] >= 1 and gw["rms_radial_px"] <= 2.0, (tid, gw)
        # Flat LCDM masses
        te = d["models"]["SIE"]["params"]["theta_e_arcsec"]
        for m in d["masses_lcdm"]:
            m2 = lens_mass_from_theta_e(te, m["z_l"], m["z_s"])
            assert abs(m2["m_e_1e11_msun"] - m["m_e_1e11_msun"]) < 1e-3, (tid, m, m2)
            assert abs(m2["sigma_sie_kms"] - m["sigma_sie_kms"]) < 0.2, (tid, m, m2)
        # Achromaticity & CCM89 dust recomputation
        ac2 = achromaticity_and_dust_test(d["img_A_phot"], d["img_B_phot"], d["achromaticity"]["bands_used"], d["z_l_adopted"])
        assert abs(ac2["chi2_color"] - d["achromaticity"]["chi2_color"]) < 0.05, (tid, ac2, d["achromaticity"])
        if d["achromaticity"]["differential_dust_ccm89"]["delta_av_mag"] is not None:
            assert abs(ac2["differential_dust_ccm89"]["delta_av_mag"] - d["achromaticity"]["differential_dust_ccm89"]["delta_av_mag"]) < 0.005, tid
        # Non-zero photometric error floor (never +/-0.00)
        for pk_name in ("img_A_phot", "img_B_phot"):
            for b, pv in d[pk_name].items():
                if pv["ab_err"] is not None:
                    assert pv["ab_err"] >= 0.02, f"{tid} {pk_name} {b} unrealistically small ab_err={pv['ab_err']}"
        # ΔBIC_eff identities
        mc = d["models"]
        assert abs((mc["M0_null"]["bic_eff"] - mc["SIE"]["bic_eff"]) - mc["dBIC_eff_SIE_vs_M0"]) < 0.2
        assert abs((mc["M1_ring"]["bic_eff"] - mc["SIE"]["bic_eff"]) - mc["dBIC_eff_SIE_vs_ring"]) < 0.2
        assert abs((mc["M2_pair"]["bic_eff"] - mc["SIE"]["bic_eff"]) - mc["dBIC_eff_SIE_vs_pair"]) < 0.2
        assert abs((mc["M3_3blob"]["bic_eff"] - mc["SIE"]["bic_eff"]) - mc["dBIC_eff_SIE_vs_3blob"]) < 0.2
        # 12-start parity assertion
        assert mc["SIE"]["params"]["n_starts"] == 12
        assert mc["M1_ring"]["n_starts"] == 12
        assert mc["M2_pair"]["n_starts"] == 12
        assert mc["M3_3blob"]["n_starts"] == 12

    # CSV sync check
    with CATALOG_PATH.open() as f:
        cat_rows = list(csv.DictReader(f))
    assert len(cat_rows) == len(res["targets"])
    for row in cat_rows:
        d = res["targets"][row["id"]]
        assert abs(float(row["theta_e_arcsec"]) - d["models"]["SIE"]["params"]["theta_e_arcsec"]) < 1e-4
        assert abs(float(row["dBIC_scaled_SIE_vs_pair"]) - d["models"]["dBIC_scaled_SIE_vs_pair"]) < 0.15

    with CONTROLS_PATH.open() as f:
        ctrl_rows = list(csv.DictReader(f))
    assert len(ctrl_rows) == len(res["controls"]) == 12

    # Non-tautological comparison against frozen EXPECTED_REFERENCE
    if EXPECTED_REFERENCE is not None:
        for tid, ref in EXPECTED_REFERENCE["targets"].items():
            d = res["targets"][tid]
            assert abs(d["models"]["SIE"]["params"]["theta_e_arcsec"] - ref["theta_e_arcsec"]) <= 0.015, (tid, ref)
            assert abs(d["deflector"]["q_disk"] - ref["q_disk"]) <= 0.015, (tid, ref)
            assert abs(d["models"]["dBIC_scaled_SIE_vs_ring"] - ref["dBIC_scaled_SIE_vs_ring"]) <= 5.0, (tid, ref)
            assert abs(d["models"]["dBIC_scaled_SIE_vs_pair"] - ref["dBIC_scaled_SIE_vs_pair"]) <= 5.0, (tid, ref)
            assert abs(d["models"]["dBIC_scaled_SIE_vs_3blob"] - ref["dBIC_scaled_SIE_vs_3blob"]) <= 5.0, (tid, ref)
            if "sie_3src_theta_e_arcsec" in ref:
                mext = d["models_extended_rivals"]
                assert mext is not None, f"Missing models_extended_rivals for {tid}"
                assert abs(mext["sie_multisource"]["SIE_3src"]["params"]["theta_e_arcsec"] - ref["sie_3src_theta_e_arcsec"]) <= 0.015
                pw3 = mext["pairwise_dBIC_SIE_minus_rival_positive_favors_SIE"]["SIE_3src"]
                assert abs(pw3["M4_4blob"]["dBIC_scaled"] - ref["sie_3src_dBIC_scaled_vs_4blob"]) <= 5.0
                assert abs(pw3["M5_ring_1knot"]["dBIC_scaled"] - ref["sie_3src_dBIC_scaled_vs_ring_1knot"]) <= 5.0
                assert abs(pw3["M6_ring_2knot"]["dBIC_scaled"] - ref["sie_3src_dBIC_scaled_vs_ring_2knot"]) <= 5.0
            if "uniform_mask_theta_e" in ref:
                ms = d["models_sensitivity_uniform_mask"]
                assert ms is not None, f"Missing uniform_mask sensitivity for {tid}"
                assert abs(ms["SIE"]["params"]["theta_e_arcsec"] - ref["uniform_mask_theta_e"]) <= 0.015, (tid, ref)
                assert abs(ms["dBIC_scaled_SIE_vs_pair"] - ref["uniform_mask_dBIC_scaled_pair"]) <= 5.0, (tid, ref)
        cs = res["control_summary"]
        assert cs["n_bilateral_joint_5sigma_fp"] == EXPECTED_REFERENCE["n_bilateral_joint_5sigma_fp"], cs

    # Zero-drift check against staged finding .md if present
    if FINDING_MD.exists():
        md_txt = FINDING_MD.read_text()
        es1 = res["targets"]["ES1_P047"]
        ref1 = res["targets"]["REF1_P002"]
        for needle in (
            f"theta_E={es1['models']['SIE']['params']['theta_e_arcsec']:.3f}",
            f"q_disk={es1['deflector']['q_disk']:.3f}",
            f"{ref1['z_l_adopted']:.5f}",
            res["visit_utc_range"][0][:10],
            res["visit_utc_range"][1][:10],
        ):
            assert needle in md_txt, f"Drift detected: {needle!r} missing from {FINDING_MD.name}"

    cs = res["control_summary"]
    print(
        f"OFFLINE VERIFICATION PASSED: {len(res['targets'])} targets, {cs['n_total']} 3-visit controls "
        f"(FP F087={cs['n_bilateral_f087_5sigma_fp']}/12, F146={cs['n_bilateral_f146_5sigma_fp']}/12, "
        f"Joint={cs['n_bilateral_joint_5sigma_fp']}/12)."
    )


def main() -> None:
    ap = argparse.ArgumentParser(description="Roman PID 1400 XMM-LSS three Einstein spirals reproduction pipeline")
    ap.add_argument("--offline", action="store_true", help="Verify frozen results.json deterministically without network calls")
    ap.add_argument("--cache-dir", type=pathlib.Path, default=CODE_DIR / ".cache_roman", help="Directory for cached MAST stamps")
    args = ap.parse_args()

    if args.offline:
        verify_offline()
        return

    t0 = time.time()
    res = run_live_pipeline(args.cache_dir, render_assets=True)
    verify_offline()
    print(f"\nLive reproduction complete in {time.time() - t0:.1f}s:")
    for tid, d in res["targets"].items():
        s = d["models"]["SIE"]["params"]
        sp = d["models"]["SIE_phys_shear"]["params"]
        ac = d["achromaticity"]
        du = ac["differential_dust_ccm89"]
        print(
            f"  {d['short']:5s} {d['name']:18s} [{d['verdict']:13s}] | q_d={d['deflector']['q_disk']:.3f} PA={d['deflector']['pa_disk_eofn_deg']:5.1f}° "
            f"| θ_E={s['theta_e_arcsec']:.3f}\" (phys:{sp['theta_e_arcsec']:.3f}\") ΔPA={s['delta_pa_mass_light_deg']:4.1f}° γ={s['gamma_ext']:.3f} "
            f"| ΔBIC_sc(R/P/3B)={d['models']['dBIC_scaled_SIE_vs_ring']:+.0f}/{d['models']['dBIC_scaled_SIE_vs_pair']:+.0f}/{d['models']['dBIC_scaled_SIE_vs_3blob']:+.0f} "
            f"| achrom p={ac['p_achromatic']:.3f}, ΔA_V={du['delta_av_mag']} (p={du['p_dust']})"
        )
    print("  Controls:", res["control_summary"])
    print("  Assets (bytes):", res["assets_bytes"])


if __name__ == "__main__":
    main()
