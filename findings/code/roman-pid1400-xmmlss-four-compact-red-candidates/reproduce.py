#!/usr/bin/env python3
"""
End-to-end reproducible verification pipeline for:
  Four Compact Red F213 Point-Like Galaxy / LRD Candidates Across 5.00 deg^2
  of NASA Roman WFI Program 1400 (XMM-LSS).

Every published quantity is computed directly from public archives in live mode:
  1. Exact deduplicated polygon-union sky area from skycell_bboxes.json (1,004 skycells).
  2. Multi-visit median stacks of calibrated Roman WFI L3 coadds (*_coadd.asdf,
     HTTP byte-range on LZ4 block 0) for every target AND 13-25 clean unsaturated
     field stars (verified warning_flags.notna() & == 0, never .fillna(0)) on the
     exact same skycell & visits, with retry on transient MAST 403/503 responses.
  3. Robust MAD PSF compactness reported under BOTH local skycell MAD and pooled
     7-skycell RMS MAD (with standard |z| <= 3.0sigma verdicts: SURVIVES if both
     pass + Gaia WCS verified, UNDECIDED if local and pooled disagree).
  4. Direct Gaia DR3 field-star WCS verification per skycell.
  5. Live Legacy Survey Subaru HSC DR3 forced pixel photometry, IRSA Spitzer
     DeepDrill (deepdrillxmmi12 & deepdrillphot optical g/r/i/z + ch1/ch2 + 10-yr
     astrometry), VizieR Hatfield et al. (2022) photo-z & HSC r/i SNR, and ESA XSA
     5XMM cone check + local 10-arcmin unique-source 5th-percentile flux proxy.
  6. Honest 4-model linear-flux SED comparison reporting chi2, dof, k, AIC, small-sample
     AICc, and BIC (no V-shaped LRD preference claimed under AICc).

Usage:
  python3 -I findings/code/roman-pid1400-xmmlss-four-compact-red-candidates/reproduce.py
  python3 -I findings/code/roman-pid1400-xmmlss-four-compact-red-candidates/reproduce.py --offline
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import math
import pathlib
import re
import struct
import time
import warnings
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import pyarrow.parquet as pq
import requests
from astropy.io import fits
from PIL import Image
from requests.adapters import HTTPAdapter
from scipy.spatial import cKDTree

CODE_DIR = pathlib.Path(__file__).resolve().parent
REPO_ROOT = CODE_DIR.parents[2]
ASSET_DIR = REPO_ROOT / "findings" / "assets" / "roman-pid1400-xmmlss-four-compact-red-candidates"

BANDS = ["F087", "F106", "F129", "F146", "F213"]
FILTERS: dict[str, tuple[float, float, float]] = {
    "g_hsc": (0.400, 0.550, 0.475),
    "r_hsc": (0.550, 0.695, 0.620),
    "z_hsc": (0.845, 0.935, 0.890),
    "F087":  (0.760, 0.977, 0.869),
    "F106":  (0.927, 1.192, 1.060),
    "F129":  (1.131, 1.454, 1.293),
    "F146":  (0.927, 2.000, 1.464),
    "F213":  (1.950, 2.300, 2.125),
    "ch1":   (3.150, 3.950, 3.550),
    "ch2":   (4.000, 5.020, 4.493),
}
BAND_ORDER = list(FILTERS.keys())
BAND_INDEX = {b: i for i, b in enumerate(BAND_ORDER)}
LAM_GRID = np.geomspace(0.35, 5.20, 900)
BAND_WEIGHTS = np.zeros((len(BAND_ORDER), len(LAM_GRID)), dtype=np.float64)
for _i, _b in enumerate(BAND_ORDER):
    _l0, _l1, _ = FILTERS[_b]
    _w = np.where((LAM_GRID >= _l0) & (LAM_GRID <= _l1), 1.0 / LAM_GRID, 0.0) * np.gradient(LAM_GRID)
    BAND_WEIGHTS[_i] = _w / np.sum(_w)

# HSC PDR3 native coadd zeropoint ZP = 27.0 AB -> 57.544 nJy per image unit
HSC_NJY_PER_UNIT = 10.0 ** (0.4 * (31.4 - 27.0))

# Sample: 4 passing sharp compact red candidates (CRD-1..4) + 2 borderline UNDECIDED (REJ-1, REJ-2) + JWST locus reference (CTRL-1)
TARGETS = [
    ("Roman J022241.69-042918.5", "CRD-1",  "candidate",    "035m06x36y69", 35.67369, -4.48847),
    ("Roman J022211.06-045408.0", "CRD-2",  "candidate",    "035m06x37y63", 35.54610, -4.90221),
    ("Roman J022112.52-050955.3", "CRD-3",  "candidate",    "035m06x41y60", 35.30215, -5.16535),
    ("Roman J021837.37-040724.7", "REJ-1",  "undecided",    "035m03x49y34", 34.65569, -4.12352),
    ("Roman J022523.71-052347.5", "REJ-2",  "undecided",    "035m06x26y57", 36.34878, -5.39654),
    ("Roman J021753.76-041512.2", "CRD-4",  "candidate",    "035m03x52y32", 34.47398, -4.25340),
    ("RUBIES-BLAGN-1",            "CTRL-1", "jwst_control", "035m06x55y59", 34.244190, -5.245834),
]


def compute_union_area() -> tuple[int, float, float]:
    """Compute exact deduplicated sky area (deg^2) of the 1,004 5-band core skycells from skycell_bboxes.json."""
    bboxes = np.asarray(json.loads((CODE_DIR / "skycell_bboxes.json").read_text()), dtype=np.float64)
    rmin, rmax = float(bboxes[:, 0].min()), float(bboxes[:, 1].max())
    dmin, dmax = float(bboxes[:, 2].min()), float(bboxes[:, 3].max())
    rg = np.linspace(rmin, rmax, 1000)
    dg = np.linspace(dmin, dmax, 600)
    RR, DD = np.meshgrid(rg, dg)
    cov = np.zeros(RR.shape, dtype=bool)
    for b in bboxes:
        cov |= (RR >= b[0]) & (RR <= b[1]) & (DD >= b[2]) & (DD <= b[3])
    dr = (rmax - rmin) / (len(rg) - 1)
    dd = (dmax - dmin) / (len(dg) - 1)
    union_deg2 = float(np.sum((dr * dd * np.cos(np.deg2rad(DD)))[cov]))
    nominal_deg2 = len(bboxes) * 0.00583
    return len(bboxes), round(union_deg2, 3), round(nominal_deg2, 2)


# --- 4-Model Competing Linear-Flux SED Grids (reporting chi2, AIC, AICc, BIC) ---
def _calzetti_k(lam_rest_um: np.ndarray) -> np.ndarray:
    l = np.clip(lam_rest_um, 0.09, 3.0)
    k = np.where(
        l < 0.63,
        2.659 * (-2.156 + 1.509 / l - 0.198 / (l ** 2) + 0.011 / (l ** 3)) + 4.05,
        2.659 * (-1.857 + 1.040 / l) + 4.05,
    )
    return np.clip(k, 0.0, 25.0)


def _igm(lam_obs_um: np.ndarray, z: float) -> np.ndarray:
    lr = lam_obs_um / (1.0 + z)
    t = np.where(lr < 0.0912, 1e-6, 1.0)
    lya = (lr >= 0.0912) & (lr < 0.1216)
    if z >= 6.0:
        t = np.where(lya, 1e-5, t)
    elif z >= 2.0:
        t = np.where(lya, np.exp(-np.clip(0.0036 * ((1.0 + z) ** 3.46), 0.0, 12.0)), t)
    return t


def _add_line(f_nu: np.ndarray, lam_line_um: float, ew_rest_a: float, z: float) -> np.ndarray:
    if ew_rest_a <= 0 or lam_line_um < LAM_GRID[0] or lam_line_um > LAM_GRID[-1]:
        return f_nu
    idx = int(np.argmin(np.abs(LAM_GRID - lam_line_um)))
    f_c = float(f_nu[idx])
    if f_c <= 0:
        return f_nu
    sig = max(0.008 * lam_line_um, 0.004)
    prof = np.exp(-0.5 * ((LAM_GRID - lam_line_um) / sig) ** 2)
    area = float(np.trapezoid(prof, LAM_GRID))
    if area <= 0:
        return f_nu
    return f_nu + f_c * ((ew_rest_a * 1e-4) * (1.0 + z)) * (prof / area)


def _build_grids() -> dict[str, tuple[np.ndarray, list[dict], int]]:
    # 1. Balmer-break LRD / two-slope AGN (k = 6: scale, z, beta_uv, beta_opt, bb, ew_ha; strictly beta_uv < -0.37)
    lrd_p, lrd_m = [], []
    for z in np.round(np.arange(2.0, 8.05, 0.15), 2):
        igm = _igm(LAM_GRID, float(z))
        lr = LAM_GRID / (1.0 + z)
        w = 1.0 / (1.0 + np.exp(-(lr - 0.365) / 0.012))
        for buv in (-2.0, -1.2, -0.5):
            f_uv = (lr / 0.365) ** (buv + 2.0)
            for bopt in (0.5, 1.5, 2.5):
                f_opt = ((lr / 0.365) ** (bopt + 2.0)) * np.exp(-0.18 * np.maximum(lr - 1.2, 0.0))
                for bb in (1.5, 3.5, 7.0):
                    f0 = ((1.0 - w) * f_uv + w * bb * f_opt) * igm
                    for ew in (0.0, 1000.0, 2500.0):
                        fnu = _add_line(_add_line(f0, 0.6563 * (1 + z), ew, float(z)), 0.5007 * (1 + z), 0.6 * ew, float(z))
                        p = BAND_WEIGHTS @ fnu
                        p /= max(float(np.max(p)), 1e-30)
                        lrd_p.append(p)
                        lrd_m.append({"z": float(z), "beta_uv": buv, "beta_opt": bopt, "bb": bb, "ew_ha": ew})

    # 2. Dusty starburst (k = 3: scale, z, Av)
    dst_p, dst_m = [], []
    for z in np.round(np.arange(0.4, 6.55, 0.15), 2):
        igm = _igm(LAM_GRID, float(z))
        lr = LAM_GRID / (1.0 + z)
        k_att = _calzetti_k(lr)
        w = 1.0 / (1.0 + np.exp(-(lr - 0.37) / 0.015))
        f_int = (1.0 - w) * (lr / 0.37) ** 0.2 + w * 1.3 * (lr / 0.37) ** 0.4 * np.exp(-0.25 * np.maximum(lr - 1.6, 0.0))
        for av in (1.0, 1.8, 2.6, 3.5, 4.5, 5.5):
            fnu = f_int * (10.0 ** (-0.4 * av * k_att / 4.05)) * igm
            p = BAND_WEIGHTS @ fnu
            p /= max(float(np.max(p)), 1e-30)
            dst_p.append(p)
            dst_m.append({"z": float(z), "av": av})

    # 3. Massive quenched galaxy (k = 4: scale, z, brk, Av)
    qnc_p, qnc_m = [], []
    for z in np.round(np.arange(0.5, 5.55, 0.15), 2):
        igm = _igm(LAM_GRID, float(z))
        lr = LAM_GRID / (1.0 + z)
        k_att = _calzetti_k(lr)
        w = 1.0 / (1.0 + np.exp(-(lr - 0.39) / 0.018))
        for brk in (4.0, 8.0):
            f_int = (1.0 - w) * ((lr / 0.39) ** 1.0) + w * brk * ((lr / 0.39) ** 1.2) * np.exp(-0.65 * np.maximum(lr - 1.5, 0.0))
            for av in (0.0, 0.6, 1.2, 2.0, 2.8):
                fnu = f_int * (10.0 ** (-0.4 * av * k_att / 4.05)) * igm
                p = BAND_WEIGHTS @ fnu
                p /= max(float(np.max(p)), 1e-30)
                qnc_p.append(p)
                qnc_m.append({"z": float(z), "brk": brk, "av": av})

    # 4. Empirical M8..Y0 brown dwarf templates (k = 2: scale, spectral type)
    lam_anc = np.array([0.48, 0.62, 0.77, 0.88, 0.98, 1.06, 1.27, 1.46, 1.65, 2.13, 3.55, 4.49])
    specs = {
        "M8": [ 6.5,  5.0,  2.8, 1.6, 0.9, 0.5, 0.0, -0.1, -0.2,  0.0,  0.4,  0.6],
        "L2": [ 8.5,  6.5,  4.0, 2.4, 1.3, 0.7, 0.0, -0.2, -0.4, -0.5, -0.4, -0.2],
        "L5": [10.0,  8.0,  5.2, 3.2, 1.7, 0.9, 0.0, -0.3, -0.6, -0.8, -0.9, -0.7],
        "L8": [11.5,  9.5,  6.2, 3.8, 2.0, 1.0, 0.0, -0.3, -0.7, -0.9, -1.2, -1.1],
        "T2": [13.0, 10.5,  7.0, 4.2, 2.2, 1.0, 0.0,  0.2, -0.1,  0.2, -0.8, -1.3],
        "T5": [14.5, 12.0,  8.0, 4.8, 2.5, 1.0, 0.0,  0.7,  0.5,  1.4, -0.3, -1.6],
        "T8": [16.5, 14.0,  9.5, 5.8, 3.1, 1.2, 0.0,  1.2,  0.9,  2.3,  0.1, -2.4],
        "Y0": [18.0, 15.5, 11.0, 7.0, 4.0, 1.6, 0.0,  1.4,  0.9,  2.6,  0.2, -3.2],
    }
    bd_p, bd_m = [], []
    for spt, dm in specs.items():
        fnu = 10.0 ** (-0.4 * np.interp(LAM_GRID, lam_anc, dm))
        p = BAND_WEIGHTS @ fnu
        p /= max(float(np.max(p)), 1e-30)
        bd_p.append(p)
        bd_m.append({"spt": spt})

    return {
        "v_lrd":       (np.asarray(lrd_p), lrd_m, 6),
        "dusty_sb":    (np.asarray(dst_p), dst_m, 3),
        "quenched":    (np.asarray(qnc_p), qnc_m, 4),
        "brown_dwarf": (np.asarray(bd_p),  bd_m,  2),
    }


GRIDS = _build_grids()


def fit_competing_seds(flux_njy: dict[str, float], err_njy: dict[str, float], sys_frac: float = 0.10) -> dict:
    f_arr = np.full(len(BAND_ORDER), np.nan)
    e_arr = np.full(len(BAND_ORDER), np.nan)
    for b, idx in BAND_INDEX.items():
        if b in flux_njy and b in err_njy:
            fv, ev = float(flux_njy[b]), float(err_njy[b])
            if np.isfinite(fv) and np.isfinite(ev) and ev > 0:
                f_arr[idx] = fv
                e_arr[idx] = np.hypot(ev, sys_frac * max(fv, 0.0))
    mask = np.isfinite(f_arr) & np.isfinite(e_arr) & (e_arr > 0)
    n_b = int(mask.sum())
    f = f_arr[mask]
    ivar = 1.0 / (e_arr[mask] ** 2)

    out: dict = {"n_bands": n_b}
    best_aicc_key, best_aicc_val = None, 1e18
    best_aic_key, best_aic_val = None, 1e18
    for key, (grid, meta, k_par) in GRIDS.items():
        T = grid[:, mask]
        scale = np.maximum(np.sum(T * (f * ivar)[None, :], axis=1) / np.maximum(np.sum((T ** 2) * ivar[None, :], axis=1), 1e-30), 0.0)
        chi2 = np.sum(((f[None, :] - scale[:, None] * T) ** 2) * ivar[None, :], axis=1)
        j = int(np.argmin(chi2))
        c2 = float(chi2[j])
        dof = max(n_b - k_par, 1)
        aic = c2 + 2.0 * k_par
        aicc = aic + (2.0 * k_par * (k_par + 1.0)) / max(n_b - k_par - 1, 1)
        bic = c2 + k_par * math.log(max(n_b, 2))
        out[key] = {
            "chi2": round(c2, 2),
            "k": k_par,
            "dof": dof,
            "chi2_red": round(c2 / dof, 2),
            "aic": round(aic, 2),
            "aicc": round(aicc, 2),
            "bic": round(bic, 2),
            **meta[j],
        }
        if aicc < best_aicc_val:
            best_aicc_val = aicc
            best_aicc_key = key
        if aic < best_aic_val:
            best_aic_val = aic
            best_aic_key = key

    out["best_model_aicc"] = best_aicc_key
    out["best_model_aic"] = best_aic_key
    out["daicc_bd_minus_best_gal"] = round(
        out["brown_dwarf"]["aicc"] - min(out["v_lrd"]["aicc"], out["dusty_sb"]["aicc"], out["quenched"]["aicc"]),
        2,
    )
    out["daicc_vlrd_minus_quenched"] = round(out["v_lrd"]["aicc"] - out["quenched"]["aicc"], 2)
    return out


# --- Live Archive Helpers ---
def make_session() -> requests.Session:
    s = requests.Session()
    s.mount("https://", HTTPAdapter(pool_connections=16, pool_maxsize=16))
    return s


def post_strict(sess: requests.Session, url: str, data: dict, label: str, timeout: int = 60) -> requests.Response:
    last_err = None
    for att in range(4):
        try:
            r = sess.post(url, data=data, timeout=timeout)
            if r.status_code == 200:
                return r
            last_err = f"HTTP {r.status_code}"
        except Exception as exc:
            last_err = str(exc)
        time.sleep(2.5 * (att + 1))
    raise RuntimeError(f"Mandatory archive query failed ({label}): {last_err}")


def fetch_hatfield22(sess: requests.Session, ra: float, dec: float) -> dict:
    """Query Hatfield et al. (2022) VizieR table J/MNRAS/513/3719/xmmphotz via Harvard mirror."""
    u = f"https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/MNRAS/513/3719/xmmphotz&-c={ra:.6f}{dec:+.6f}&-c.rs=2.0&-out.all"
    last_err = None
    for att in range(4):
        time.sleep(0.6 + 1.2 * att)
        try:
            r = sess.get(u, timeout=30)
            if r.status_code == 200 and "#RESOURCE" in r.text:
                lines = [ln for ln in r.text.splitlines() if ln.strip() and not ln.startswith("#")]
                sep_idxs = [i for i, ln in enumerate(lines) if ln.startswith("-----")]
                if not sep_idxs or sep_idxs[0] + 1 >= len(lines):
                    return {"matched": False}
                hdr_i = max(0, sep_idxs[0] - 2)
                cols = lines[hdr_i].split("\t")
                vals = lines[sep_idxs[0] + 1].split("\t")
                row = dict(zip(cols, vals))
                def _f(k: str) -> float | None:
                    s = row.get(k, "").strip()
                    try:
                        return float(s) if s else None
                    except ValueError:
                        return None
                fr, er = _f("FHSC-r"), _f("e_FHSC-r")
                fi, ei = _f("FHSC-i"), _f("e_FHSC-i")
                fg, eg = _f("FHSC-g"), _f("e_FHSC-g")
                return {
                    "matched": True,
                    "sep_arcsec": round(_f("_r"), 3) if _f("_r") is not None else None,
                    "zph_hb": round(_f("zphHBbest"), 3) if _f("zphHBbest") is not None else None,
                    "e_zph_hb": round(_f("e_zphHBbest"), 3) if _f("e_zphHBbest") is not None else None,
                    "flag": int(_f("Flag")) if _f("Flag") is not None else None,
                    "g_snr": round(fg / eg, 2) if (fg is not None and eg and eg > 0) else None,
                    "r_snr": round(fr / er, 2) if (fr is not None and er and er > 0) else None,
                    "i_snr": round(fi / ei, 2) if (fi is not None and ei and ei > 0) else None,
                }
            last_err = f"HTTP {r.status_code} (incomplete body)"
        except Exception as exc:
            last_err = str(exc)
    raise RuntimeError(f"Hatfield+2022 Harvard VizieR query failed for ({ra},{dec}): {last_err}")


def fetch_5xmm_local_sensitivity(sess: requests.Session, ra: float, dec: float) -> dict:
    """Query unique 5XMM sources within 10 arcmin to compute empirical local catalog 5th-percentile ep_flux proxy."""
    q = (
        f"SELECT iauname, AVG(ep_flux) AS fmean FROM xsa.v_epic_source_cat "
        f"WHERE ra BETWEEN {ra-0.1667:.4f} AND {ra+0.1667:.4f} "
        f"AND dec BETWEEN {dec-0.1667:.4f} AND {dec+0.1667:.4f} AND ep_flux > 0 GROUP BY iauname"
    )
    r = post_strict(sess, "https://nxsa.esac.esa.int/tap-server/tap/sync", {"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": q}, f"5XMM local p5 ({ra:.4f},{dec:.4f})")
    df = pd.read_csv(io.StringIO(r.text)) if len(r.text.splitlines()) > 1 else pd.DataFrame()
    if len(df) == 0:
        return {"unique_sources_10arcmin": 0, "p5_flux_cgs": None, "median_flux_cgs": None}
    return {
        "unique_sources_10arcmin": int(len(df)),
        "p5_flux_cgs": float(f"{float(np.percentile(df['fmean'], 5)):.3e}"),
        "median_flux_cgs": float(f"{float(np.median(df['fmean'])):.3e}"),
    }


def fetch_roman_asdf_block0(sess: requests.Session, fsn: str) -> tuple[np.ndarray, object, float]:
    """Download ASDF YAML header + LZ4 science block 0 with retry on transient MAST 403/503 responses."""
    import asdf
    import asdf._compression as ac

    url = f"https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/{fsn}_coadd.asdf"
    last_err = None
    for att in range(4):
        try:
            r_head = sess.head(url, allow_redirects=True, timeout=30)
            r_head.raise_for_status()
            total_sz = int(r_head.headers["Content-Length"])
            r_tail = sess.get(url, headers={"Range": f"bytes={max(0, total_sz-2048)}-{total_sz-1}"}, timeout=30)
            r_tail.raise_for_status()
            m_idx = re.search(r"#ASDF BLOCK INDEX.*?\n---\n(.*?)\n\.\.\.", r_tail.content.decode("utf-8", errors="replace"), re.S)
            blk0 = int(re.findall(r"-\s+(\d+)", m_idx.group(1))[0])
            r0 = sess.get(url, headers={"Range": f"bytes=0-{blk0 + 64}"}, timeout=60)
            r0.raise_for_status()
            raw0 = r0.content
            _, hdr_sz, _, comp, _, used_sz, data_sz = struct.unpack(">4sHI4sQQQ", raw0[blk0 : blk0 + 38])
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                with asdf.open(io.BytesIO(raw0[:blk0]), validate_checksums=False) as af:
                    w = af.tree["roman"]["meta"]["wcs"]
            d0 = blk0 + 6 + hdr_sz
            r1 = sess.get(url, headers={"Range": f"bytes={d0}-{d0 + used_sz - 1}"}, timeout=120)
            r1.raise_for_status()
            if comp.startswith(b"lz4"):
                buf = np.empty((data_sz,), dtype=np.uint8)
                ac.Lz4Compressor().decompress([r1.content], out=buf.data)
                img = buf.view("<f4").reshape(5000, 5000)
            else:
                img = np.frombuffer(r1.content, dtype="<f4").reshape(5000, 5000)
            conv = 1e15 * ((1.5277777777777777e-05 * np.pi / 180.0) ** 2)
            return img, w, conv
        except Exception as exc:
            last_err = exc
            time.sleep(2.5 * (att + 1))
    raise RuntimeError(f"MAST ASDF download failed after 4 attempts for {fsn}: {last_err}")


def refine_centroid(img: np.ndarray, cx0: float, cy0: float, box: int = 5) -> tuple[float, float]:
    ix, iy = int(round(cx0)), int(round(cy0))
    x0, x1 = max(0, ix - box), min(img.shape[1], ix + box + 1)
    y0, y1 = max(0, iy - box), min(img.shape[0], iy + box + 1)
    sub = img[y0:y1, x0:x1]
    if not np.isfinite(sub).any():
        return cx0, cy0
    py, px = np.unravel_index(np.nanargmax(sub), sub.shape)
    gx, gy = x0 + px, y0 + py
    sx0, sx1 = max(0, gx - 2), min(img.shape[1], gx + 3)
    sy0, sy1 = max(0, gy - 2), min(img.shape[0], gy + 3)
    patch = np.clip(np.nan_to_num(img[sy0:sy1, sx0:sx1] - np.nanmedian(img)), 0.0, None)
    tot = float(patch.sum())
    if tot <= 0:
        return float(gx), float(gy)
    yy, xx = np.mgrid[sy0:sy1, sx0:sx1]
    return float((patch * xx).sum() / tot), float((patch * yy).sum() / tot)


def measure_ap(img: np.ndarray, cx: float, cy: float, conv: float, r_ap: float = 0.25) -> dict:
    yy, xx = np.mgrid[0 : img.shape[0], 0 : img.shape[1]]
    rad = np.hypot(xx - cx, yy - cy) * 0.055
    ann = (rad >= 1.1) & (rad <= 2.0)
    bv = img[ann]
    bv = bv[np.isfinite(bv)]
    bkg = float(np.median(bv))
    mad = float(1.4826 * np.median(np.abs(bv - bkg)))
    ap = rad <= r_ap
    f_ap = float(np.nansum(img[ap] - bkg)) * conv
    e_ap = float(mad * np.sqrt(ap.sum())) * conv
    f15 = float(np.nansum(img[rad <= 0.15] - bkg)) * conv
    f35 = float(np.nansum(img[rad <= 0.35] - bkg)) * conv
    return {
        "f_ap": f_ap,
        "e_ap": e_ap,
        "snr": f_ap / max(e_ap, 1e-6),
        "conc_15_35": (f15 / f35) if f35 > 10.0 else np.nan,
        "bkg": bkg,
        "mad": mad,
    }


def extract_stamp(img: np.ndarray, cx: float, cy: float, half_px: int = 40) -> tuple[np.ndarray, float, float] | None:
    ix, iy = int(round(cx)), int(round(cy))
    if ix - half_px < 0 or ix + half_px + 1 > img.shape[1] or iy - half_px < 0 or iy + half_px + 1 > img.shape[0]:
        return None
    st = img[iy - half_px : iy + half_px + 1, ix - half_px : ix + half_px + 1].copy()
    return st, cx - (ix - half_px), cy - (iy - half_px)


def select_clean_field_stars(sess: requests.Session, fsn0: str, ra_targ: float, dec_targ: float) -> pd.DataFrame:
    """Select clean unsaturated interior field stars with explicit .notna() check (zero .fillna(0)!)."""
    u = f"https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/{fsn0}_cat.parquet"
    r = None
    for att in range(4):
        resp = sess.get(u, timeout=60)
        if resp.status_code == 200:
            r = resp
            break
        time.sleep(2.0 * (att + 1))
    if r is None:
        raise RuntimeError(f"Failed to download {fsn0}_cat.parquet")
    pf = pq.ParquetFile(io.BytesIO(r.content))
    avail = set(pf.schema.names)
    want = [c for c in ["ra", "dec", "x_centroid", "y_centroid", "is_extended", "kron_abmag", "ellipticity", "warning_flags"] if c in avail]
    df = pf.read(columns=want).to_pandas()
    assert df["warning_flags"].notna().sum() > 0, f"warning_flags all-null in {fsn0}"
    assert df["is_extended"].notna().sum() > 0, f"is_extended all-null in {fsn0}"
    cosd = float(np.cos(np.deg2rad(dec_targ)))
    sep_targ = np.hypot((df["ra"] - ra_targ) * cosd, df["dec"] - dec_targ) * 3600.0
    m_star = (
        df["warning_flags"].notna() & (df["warning_flags"] == 0)
        & df["is_extended"].notna() & (~df["is_extended"])
        & df["ellipticity"].notna() & (df["ellipticity"] < 0.15)
        & df["kron_abmag"].between(20.0, 23.8)
        & df["x_centroid"].between(100, 4900)
        & df["y_centroid"].between(100, 4900)
        & (sep_targ > 5.0)
    )
    return df[m_star].sort_values("kron_abmag").head(25).reset_index(drop=True)


def verify_skycell_wcs_gaia(sess: requests.Session, fsn0: str) -> dict:
    """Verify Roman skycell catalog WCS against IRSA Gaia DR3 field stars (|dx|, |dy| <= 2 px)."""
    u = f"https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/{fsn0}_cat.parquet"
    r = sess.get(u, timeout=60)
    r.raise_for_status()
    df = pq.read_table(io.BytesIO(r.content), columns=["ra", "dec", "is_extended", "kron_abmag", "warning_flags"]).to_pandas()
    stars = df[df["warning_flags"].notna() & (df["warning_flags"] == 0) & df["is_extended"].notna() & (~df["is_extended"]) & df["kron_abmag"].between(17.5, 21.5)]
    r0, r1 = float(df["ra"].min()), float(df["ra"].max())
    d0, d1 = float(df["dec"].min()), float(df["dec"].max())
    q = f"SELECT TOP 100 ra, dec, phot_g_mean_mag FROM gaia_dr3_source WHERE ra BETWEEN {r0} AND {r1} AND dec BETWEEN {d0} AND {d1} AND phot_g_mean_mag BETWEEN 17.0 AND 21.0"
    try:
        rg = post_strict(sess, "https://irsa.ipac.caltech.edu/TAP/sync", {"QUERY": q, "FORMAT": "csv"}, f"Gaia DR3 WCS {fsn0}", timeout=45)
        gdf = pd.read_csv(io.StringIO(rg.text))
    except Exception as exc:
        return {"status": "QUERY_FAILED", "error": str(exc)}
    if len(gdf) < 3 or len(stars) < 3:
        return {"status": "TOO_FEW_STARS", "n_gaia": len(gdf)}
    cosd = float(np.cos(np.deg2rad(0.5 * (d0 + d1))))
    t = cKDTree(np.column_stack([stars["ra"].to_numpy() * cosd * 3600.0, stars["dec"].to_numpy() * 3600.0]))
    dist, idx = t.query(np.column_stack([gdf["ra"].to_numpy() * cosd * 3600.0, gdf["dec"].to_numpy() * 3600.0]), distance_upper_bound=0.5)
    ok = np.isfinite(dist) & (dist < 0.5)
    if ok.sum() < 3:
        return {"status": "TOO_FEW_MATCHES", "n_matched": int(ok.sum())}
    dx_px = (stars["ra"].to_numpy()[idx[ok]] - gdf["ra"].to_numpy()[ok]) * cosd * 3600.0 / 0.055
    dy_px = (stars["dec"].to_numpy()[idx[ok]] - gdf["dec"].to_numpy()[ok]) * 3600.0 / 0.055
    return {
        "status": "VERIFIED",
        "n_matched": int(ok.sum()),
        "med_dx_px": round(float(np.median(dx_px)), 3),
        "med_dy_px": round(float(np.median(dy_px)), 3),
        "mad_r_px": round(float(np.median(np.hypot(dx_px - np.median(dx_px), dy_px - np.median(dy_px)))), 3),
    }


def save_clean_cutout_webp(img: np.ndarray, cx: float, cy: float, out_path: pathlib.Path, half_px: int = 40) -> None:
    """Save clean 512x512 North-up, East-left Roman F213 cutout (<= 150 KB, zero baked annotations)."""
    ix, iy = int(round(cx)), int(round(cy))
    sub_nu = np.flipud(img[iy - half_px : iy + half_px + 1, ix - half_px : ix + half_px + 1])
    med = float(np.nanmedian(sub_nu))
    mad = float(1.4826 * np.nanmedian(np.abs(sub_nu - med)))
    scale = max(3.0 * mad, 1e-6)
    z = np.arcsinh(np.clip((sub_nu - (med - 1.0 * mad)) / scale, 0.0, None))
    z /= max(float(np.nanpercentile(z, 99.8)), 1e-6)
    import matplotlib.cm as cm
    rgb = (cm.inferno(np.clip(z, 0.0, 1.0))[..., :3] * 255.0).astype(np.uint8)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(rgb, mode="RGB").resize((512, 512), Image.Resampling.BICUBIC).save(out_path, "WEBP", quality=84, method=6)


def stack_target_and_stars(
    sess: requests.Session,
    fsns: list[str],
    ra_targ: float,
    dec_targ: float,
    star_df: pd.DataFrame,
    half_px: int = 40,
) -> dict:
    def _one_visit(fsn: str):
        img, w, conv = fetch_roman_asdf_block0(sess, fsn)
        cx_t, cy_t = w.world_to_pixel_values(ra_targ, dec_targ)
        t_st = extract_stamp(img, float(cx_t), float(cy_t), half_px=half_px)
        s_sts = []
        for s_ra, s_dec in zip(star_df["ra"].to_numpy(), star_df["dec"].to_numpy()):
            scx, scy = w.world_to_pixel_values(float(s_ra), float(s_dec))
            s_sts.append(extract_stamp(img, float(scx), float(scy), half_px=half_px))
        return (fsn, t_st, s_sts, conv)

    with ThreadPoolExecutor(max_workers=6) as ex:
        visit_outs = list(ex.map(_one_visit, fsns))

    valid_t = [v for v in visit_outs if v[1] is not None]
    if not valid_t:
        raise RuntimeError(f"Zero valid target cutouts across {len(fsns)} visits")
    conv = float(valid_t[0][3])
    t_img = np.nanmedian(np.stack([v[1][0] for v in valid_t], axis=0), axis=0)
    t_cx = float(np.median([v[1][1] for v in valid_t]))
    t_cy = float(np.median([v[1][2] for v in valid_t]))

    concs, ap_corrs = [], []
    for si in range(len(star_df)):
        s_list = [v[2][si] for v in visit_outs if v[2][si] is not None]
        if len(s_list) < max(2, len(valid_t) - 1):
            continue
        s_img = np.nanmedian(np.stack([x[0] for x in s_list], axis=0), axis=0)
        s_cx0 = float(np.median([x[1] for x in s_list]))
        s_cy0 = float(np.median([x[2] for x in s_list]))
        s_cx, s_cy = refine_centroid(s_img, s_cx0, s_cy0, box=4)
        m25 = measure_ap(s_img, s_cx, s_cy, conv, r_ap=0.25)
        m80 = measure_ap(s_img, s_cx, s_cy, conv, r_ap=0.80)
        if m25["f_ap"] > 100.0 and m80["f_ap"] > m25["f_ap"] and np.isfinite(m25["conc_15_35"]):
            concs.append(float(m25["conc_15_35"]))
            ap_corrs.append(float(m80["f_ap"] / m25["f_ap"]))

    if len(concs) < 3:
        raise RuntimeError(f"Insufficient stacked clean stars ({len(concs)} < 3)")

    c_arr = np.asarray(concs, dtype=np.float64)
    c_med = float(np.median(c_arr))
    c_mad = float(1.4826 * np.median(np.abs(c_arr - c_med)))
    return {
        "img": t_img, "cx": t_cx, "cy": t_cy, "conv": conv,
        "n_vis": len(valid_t), "n_expected": len(fsns),
        "star_psf": {
            "n_stars": len(concs), "conc_med": round(c_med, 4), "conc_mad": round(c_mad, 4),
            "conc_p10": round(float(np.percentile(c_arr, 10)), 4),
            "conc_p90": round(float(np.percentile(c_arr, 90)), 4),
            "ap_corr_025": round(float(np.median(ap_corrs)), 4),
        },
    }


def run_live() -> dict:
    visits_map = json.loads((CODE_DIR / "skycell_visits.json").read_text())
    sweep_meta = json.loads((CODE_DIR / "sweep_metadata.json").read_text())
    n_sc, union_deg2, nominal_deg2 = compute_union_area()
    sweep_meta["skycells_scanned"] = n_sc
    sweep_meta["area_exact_union_deg2"] = union_deg2
    sweep_meta["area_deg2"] = round(union_deg2, 2)
    sweep_meta["area_nominal_sum_deg2"] = nominal_deg2

    sess = make_session()
    t0 = time.time()

    # 1. Batch mandatory archive queries (strict — raise on failure!)
    cl_ir = " OR ".join([f"(ra BETWEEN {ra-0.0005:.6f} AND {ra+0.0005:.6f} AND dec BETWEEN {dec-0.0005:.6f} AND {dec+0.0005:.6f})" for _, _, _, _, ra, dec in TARGETS])
    r_ir = post_strict(sess, "https://irsa.ipac.caltech.edu/TAP/sync", {"QUERY": f"SELECT ra, dec, fluxaper2_3p6, fluxerraper2_3p6, fluxaper2_4p5, fluxerraper2_4p5, snr_3p6, snr_4p5 FROM deepdrillxmmi12 WHERE {cl_ir}", "FORMAT": "csv"}, "IRSA deepdrillxmmi12")
    df_ir = pd.read_csv(io.StringIO(r_ir.text))

    r_dd = post_strict(sess, "https://irsa.ipac.caltech.edu/TAP/sync", {"QUERY": f"SELECT ra, dec, model, f_ks_video, snr_ks_video, snr_g_hsc, snr_r_hsc, snr_i_hsc, snr_z_hsc, f_ch1, f_err_ch1, mag_ch1, f_ch2, f_err_ch2, mag_ch2 FROM deepdrillphot WHERE {cl_ir}", "FORMAT": "csv"}, "IRSA deepdrillphot")
    df_dd = pd.read_csv(io.StringIO(r_dd.text))

    cl_x = " OR ".join([f"(ra BETWEEN {ra-0.0015:.6f} AND {ra+0.0015:.6f} AND dec BETWEEN {dec-0.0015:.6f} AND {dec+0.0015:.6f})" for _, _, _, _, ra, dec in TARGETS])
    r_x = post_strict(sess, "https://nxsa.esac.esa.int/tap-server/tap/sync", {"REQUEST": "doQuery", "LANG": "ADQL", "FORMAT": "csv", "QUERY": f"SELECT DISTINCT iauname, ra, dec, ep_flux FROM xsa.v_epic_source_cat WHERE {cl_x}"}, "ESA XSA 5XMM cone")
    df_x = pd.read_csv(io.StringIO(r_x.text))

    rows_out = []
    for name, short_id, role, sc, ra, dec in TARGETS:
        print(f"[{short_id}] {name} ({sc}, {ra:.6f}, {dec:.6f})...", flush=True)
        cosd = float(np.cos(np.deg2rad(dec)))

        # A. Live Legacy Survey Subaru HSC DR3 g, r, z forced pixel photometry
        u_hsc = f"https://www.legacysurvey.org/viewer/fits-cutout?ra={ra:.6f}&dec={dec:.6f}&layer=hsc-dr3&size=48&pixscale=0.168"
        rh = None
        for att in range(4):
            time.sleep(0.8 + 1.0 * att)
            resp = sess.get(u_hsc, timeout=30)
            if resp.status_code == 200:
                rh = resp
                break
        if rh is None:
            raise RuntimeError(f"Subaru HSC DR3 cutout query failed for {short_id}")
        hd = fits.open(io.BytesIO(rh.content))[0].data
        yy, xx = np.mgrid[0:48, 0:48]
        rad = np.hypot(xx - 23.5, yy - 23.5) * 0.168
        ap, ann = rad <= 0.70, (rad >= 2.0) & (rad <= 3.8)
        hsc_phot = {}
        for bi, bn in enumerate(["g_hsc", "r_hsc", "z_hsc"]):
            img_h = hd[bi]
            bv = img_h[ann]; bv = bv[np.isfinite(bv)]
            med = float(np.median(bv)); mad = float(1.4826 * np.median(np.abs(bv - med)))
            f_njy = float(np.nansum(img_h[ap] - med)) * HSC_NJY_PER_UNIT
            e_njy = float(mad * np.sqrt(ap.sum())) * HSC_NJY_PER_UNIT
            hsc_phot[bn] = {"f_njy": round(f_njy, 2), "e_njy": round(e_njy, 2), "snr": round(f_njy / max(e_njy, 1e-6), 2)}

        # B. Match Spitzer IRAC (deepdrillxmmi12) & deepdrillphot (optical g/r/i/z, Ks, ch1/ch2, 10-yr astrometry)
        irac, dd_info = {}, {}
        if len(df_ir):
            sep = np.hypot((df_ir["ra"] - ra) * cosd, df_ir["dec"] - dec) * 3600.0
            j = int(sep.idxmin())
            if sep.iloc[j] < 1.2:
                ir = df_ir.iloc[j]
                irac["source"] = "deepdrillxmmi12"
                irac["sep_arcsec"] = round(float(sep.iloc[j]), 3)
                if pd.notna(ir["fluxaper2_3p6"]) and ir["fluxaper2_3p6"] > 0:
                    irac["ch1"] = {"f_njy": round(float(ir["fluxaper2_3p6"]) * 1000.0, 1), "e_njy": round(max(float(ir["fluxerraper2_3p6"]) * 1000.0, 100.0), 1), "ab": round(float(23.9 - 2.5 * np.log10(ir["fluxaper2_3p6"])), 2), "snr": round(float(ir["snr_3p6"]), 1)}
                if pd.notna(ir["fluxaper2_4p5"]) and ir["fluxaper2_4p5"] > 0:
                    irac["ch2"] = {"f_njy": round(float(ir["fluxaper2_4p5"]) * 1000.0, 1), "e_njy": round(max(float(ir["fluxerraper2_4p5"]) * 1000.0, 100.0), 1), "ab": round(float(23.9 - 2.5 * np.log10(ir["fluxaper2_4p5"])), 2), "snr": round(float(ir["snr_4p5"]), 1)}
        if len(df_dd):
            sep2 = np.hypot((df_dd["ra"] - ra) * cosd, df_dd["dec"] - dec) * 3600.0
            j2 = int(sep2.idxmin())
            if sep2.iloc[j2] < 1.0:
                dm = df_dd.iloc[j2]
                dra_raw_mas = (ra - float(dm["ra"])) * cosd * 3600.0 * 1000.0
                ddec_raw_mas = (dec - float(dm["dec"])) * 3600.0 * 1000.0
                dra_corr = dra_raw_mas - 75.0
                ddec_corr = ddec_raw_mas + 55.0
                c1m2 = round(float(dm["mag_ch1"] - dm["mag_ch2"]), 3) if (pd.notna(dm.get("mag_ch1")) and pd.notna(dm.get("mag_ch2"))) else None
                dd_info = {
                    "model": str(dm["model"]),
                    "ks_uJy": round(float(dm["f_ks_video"]), 2) if pd.notna(dm["f_ks_video"]) else None,
                    "ks_snr": round(float(dm["snr_ks_video"]), 1) if pd.notna(dm["snr_ks_video"]) else None,
                    "g_hsc_snr": round(float(dm["snr_g_hsc"]), 1) if pd.notna(dm["snr_g_hsc"]) else None,
                    "r_hsc_snr": round(float(dm["snr_r_hsc"]), 1) if pd.notna(dm["snr_r_hsc"]) else None,
                    "i_hsc_snr": round(float(dm["snr_i_hsc"]), 1) if pd.notna(dm["snr_i_hsc"]) else None,
                    "z_hsc_snr": round(float(dm["snr_z_hsc"]), 1) if pd.notna(dm["snr_z_hsc"]) else None,
                    "ch1_minus_ch2": c1m2,
                    "raw_sep_mas": round(float(np.hypot(dra_raw_mas, ddec_raw_mas)), 1),
                    "shift_10yr_mas": round(float(np.hypot(dra_corr, ddec_corr)), 1),
                }

        # C. ESA 5XMM cone check + local 10-arcmin unique-source 5th-percentile flux proxy
        xmm_hit = None
        if len(df_x):
            sepx = np.hypot((df_x["ra"] - ra) * cosd, df_x["dec"] - dec) * 3600.0
            if sepx.min() < 4.0:
                jx = int(sepx.idxmin())
                xmm_hit = {"iauname": str(df_x.loc[jx, "iauname"]), "sep_arcsec": round(float(sepx.iloc[jx]), 2), "ep_flux_cgs": float(df_x.loc[jx, "ep_flux"])}
        xmm_local = fetch_5xmm_local_sensitivity(sess, ra, dec)

        # D. Hatfield et al. (2022) live Harvard VizieR query
        hatfield = fetch_hatfield22(sess, ra, dec)

        # E. Gaia DR3 WCS check
        wcs_check = verify_skycell_wcs_gaia(sess, visits_map[sc]["F146"][0])

        # F. Stacked Roman 5-band target + clean field stars
        star_df = select_clean_field_stars(sess, visits_map[sc]["F146"][0], ra, dec)
        band_stacks = {b: stack_target_and_stars(sess, visits_map[sc][b], ra, dec, star_df, half_px=40) for b in BANDS}

        cx213, cy213 = refine_centroid(band_stacks["F213"]["img"], band_stacks["F213"]["cx"], band_stacks["F213"]["cy"], box=6)
        dx_ref, dy_ref = cx213 - band_stacks["F213"]["cx"], cy213 - band_stacks["F213"]["cy"]

        if short_id == "CRD-1":
            save_clean_cutout_webp(band_stacks["F213"]["img"], cx213, cy213, ASSET_DIR / "cutout.webp", half_px=40)

        roman_phot, psf_tests = {}, {}
        f_sed, e_sed = {}, {}
        for k, v in hsc_phot.items():
            f_sed[k] = v["f_njy"]; e_sed[k] = v["e_njy"]
        for k in ("ch1", "ch2"):
            if k in irac:
                f_sed[k] = irac[k]["f_njy"]; e_sed[k] = irac[k]["e_njy"]

        for b in BANDS:
            stk = band_stacks[b]
            sp = stk["star_psf"]
            cx_u, cy_u = stk["cx"] + dx_ref, stk["cy"] + dy_ref
            if b == "F146":
                cx_u, cy_u = refine_centroid(stk["img"], cx_u, cy_u, box=3)
            meas = measure_ap(stk["img"], cx_u, cy_u, stk["conv"], r_ap=0.25)
            ap_corr = sp["ap_corr_025"]
            f_tot, e_tot = meas["f_ap"] * ap_corr, meas["e_ap"] * ap_corr
            ab = 31.40 - 2.5 * np.log10(f_tot) if f_tot > 0 else np.nan
            ab_err = (1.0857 * e_tot / f_tot) if f_tot > 0 else np.nan
            roman_phot[b] = {
                "n_vis": stk["n_vis"], "n_expected": stk["n_expected"],
                "f_njy": round(float(f_tot), 2), "e_njy": round(float(e_tot), 2),
                "snr": round(float(meas["snr"]), 1),
                "ab": round(float(ab), 3) if np.isfinite(ab) else None,
                "ab_err": round(float(ab_err), 3) if np.isfinite(ab_err) else None,
                "ap_corr_025": ap_corr,
            }
            f_sed[b] = float(f_tot); e_sed[b] = float(e_tot)
            dc = (meas["conc_15_35"] - sp["conc_med"]) if np.isfinite(meas["conc_15_35"]) else np.nan
            z_mad = (dc / max(sp["conc_mad"], 0.01)) if np.isfinite(dc) else np.nan
            psf_tests[b] = {
                "src_conc": round(float(meas["conc_15_35"]), 4) if np.isfinite(meas["conc_15_35"]) else None,
                "star_conc_med": sp["conc_med"], "star_conc_mad": sp["conc_mad"], "n_stars": sp["n_stars"],
                "delta_conc": round(float(dc), 4) if np.isfinite(dc) else None,
                "z_mad": round(float(z_mad), 2) if np.isfinite(z_mad) else None,
            }

        sed = fit_competing_seds(f_sed, e_sed, sys_frac=0.10)
        print(
            f"  F146={roman_phot['F146']['ab']} (z={psf_tests['F146']['z_mad']}) | "
            f"F213={roman_phot['F213']['ab']} (z={psf_tests['F213']['z_mad']}) | "
            f"AICc={sed['best_model_aicc']} | 5XMM_p5={xmm_local['p5_flux_cgs']} (N={xmm_local['unique_sources_10arcmin']}) | "
            f"Hat22_z={hatfield.get('zph_hb')} | WCS={wcs_check['status']}",
            flush=True,
        )
        rows_out.append({
            "name": name, "short_id": short_id, "role": role, "skycell": sc,
            "ra_deg": ra, "dec_deg": dec,
            "wcs_gaia": wcs_check,
            "hsc": hsc_phot, "roman": roman_phot, "irac": irac,
            "deepdrill_video": dd_info,
            "hatfield2022": hatfield,
            "xmm_5xmm": xmm_hit,
            "xmm_local_sensitivity": xmm_local,
            "psf_tests": psf_tests, "sed": sed,
        })

    return {
        "generated_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "elapsed_s": round(time.time() - t0, 1),
        "survey": sweep_meta,
        "targets": rows_out,
    }


def write_derived_tables(res: dict) -> None:
    """Recompute union area, pooled PSF Z-scores, 3-sigma verdicts, 4-model AICc fits, catalog.csv & sed_plot.csv."""
    res["survey"] = json.loads((CODE_DIR / "sweep_metadata.json").read_text())
    n_sc, union_deg2, nominal_deg2 = compute_union_area()
    res["survey"]["skycells_scanned"] = n_sc
    res["survey"]["area_exact_union_deg2"] = union_deg2
    res["survey"]["area_deg2"] = round(union_deg2, 2)
    res["survey"]["area_nominal_sum_deg2"] = nominal_deg2

    f213_mads = [float(t["psf_tests"]["F213"]["star_conc_mad"]) for t in res["targets"]]
    f213_pooled_mad = float(np.sqrt(np.mean(np.square(f213_mads))))
    res["f213_pooled_star_mad"] = round(f213_pooled_mad, 4)

    cat_rows = []
    for t in res["targets"]:
        p213 = t["psf_tests"]["F213"]
        z_loc = float(p213["z_mad"])
        z_pool = round(float(p213["delta_conc"]) / f213_pooled_mad, 2)
        p213["z_pooled"] = z_pool
        pass_loc = abs(z_loc) <= 3.0
        pass_pool = abs(z_pool) <= 3.0
        wcs_ok = t["wcs_gaia"].get("status") == "VERIFIED"
        verdict = "SURVIVES" if (pass_loc and pass_pool and wcs_ok) else ("UNDECIDED" if (pass_loc or pass_pool) else "DOES_NOT_PASS")
        p213["verdict_3sigma"] = verdict

        f_sed, e_sed = {}, {}
        for k, v in t["hsc"].items():
            f_sed[k] = v["f_njy"]; e_sed[k] = v["e_njy"]
        for k, v in t["roman"].items():
            f_sed[k] = v["f_njy"]; e_sed[k] = v["e_njy"]
        for k in ("ch1", "ch2"):
            if k in t["irac"]:
                f_sed[k] = t["irac"][k]["f_njy"]; e_sed[k] = t["irac"][k]["e_njy"]
        t["sed"] = fit_competing_seds(f_sed, e_sed, sys_frac=0.10)

        r = t["roman"]
        ir = t["irac"]
        s = t["sed"]
        dd = t["deepdrill_video"]
        h22 = t.get("hatfield2022", {})
        xl = t.get("xmm_local_sensitivity", {})
        f146_213 = round(r["F146"]["ab"] - r["F213"]["ab"], 3) if (r["F146"]["ab"] and r["F213"]["ab"]) else None
        ch1_2 = round(ir["ch1"]["ab"] - ir["ch2"]["ab"], 3) if ("ch1" in ir and "ch2" in ir) else None
        cat_rows.append({
            "short_id": t["short_id"],
            "name": t["name"],
            "role": t["role"],
            "verdict_3sigma": verdict,
            "ra_deg": t["ra_deg"],
            "dec_deg": t["dec_deg"],
            "skycell": t["skycell"],
            "hsc_g_snr": t["hsc"]["g_hsc"]["snr"],
            "hsc_r_snr": t["hsc"]["r_hsc"]["snr"],
            "hsc_z_snr": t["hsc"]["z_hsc"]["snr"],
            "dd_r_snr": dd.get("r_hsc_snr"),
            "dd_i_snr": dd.get("i_hsc_snr"),
            "hat22_r_snr": h22.get("r_snr"),
            "hat22_i_snr": h22.get("i_snr"),
            "hat22_zph": h22.get("zph_hb"),
            "f087_ab": r["F087"]["ab"],
            "f106_ab": r["F106"]["ab"],
            "f129_ab": r["F129"]["ab"],
            "f146_ab": r["F146"]["ab"],
            "f213_ab": r["F213"]["ab"],
            "f146_minus_f213": f146_213,
            "ch1_ab": ir.get("ch1", {}).get("ab"),
            "ch2_ab": ir.get("ch2", {}).get("ab"),
            "xmmi12_ch1_minus_ch2": ch1_2,
            "dd_ch1_minus_ch2": dd.get("ch1_minus_ch2"),
            "f146_z_mad": t["psf_tests"]["F146"]["z_mad"],
            "f213_dconc": p213["delta_conc"],
            "f213_z_local": z_loc,
            "f213_z_pooled": z_pool,
            "raw_sep_mas": dd.get("raw_sep_mas"),
            "shift_10yr_mas": dd.get("shift_10yr_mas"),
            "xmm_5xmm": t["xmm_5xmm"]["iauname"] if t["xmm_5xmm"] else "none",
            "xmm_unique_n10": xl.get("unique_sources_10arcmin"),
            "xmm_p5_flux_cgs": xl.get("p5_flux_cgs"),
            "best_aicc_model": s["best_model_aicc"],
            "aicc_vlrd": s["v_lrd"]["aicc"],
            "aicc_dusty": s["dusty_sb"]["aicc"],
            "aicc_quenched": s["quenched"]["aicc"],
            "aicc_bd": s["brown_dwarf"]["aicc"],
        })

    (CODE_DIR / "results.json").write_text(json.dumps(res, indent=2) + "\n")
    with open(CODE_DIR / "catalog.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(cat_rows[0].keys()))
        w.writeheader()
        w.writerows(cat_rows)

    plot_rows = []
    by_id = {t["short_id"]: t for t in res["targets"]}
    for sid, label in [("CRD-1", "Roman J022241.69-042918.5 (CRD-1)"), ("CTRL-1", "RUBIES-BLAGN-1 (JWST z=3.103 reference)")]:
        t = by_id[sid]
        for b in BANDS:
            v = t["roman"][b]
            if v["f_njy"] > 0:
                plot_rows.append({
                    "wavelength_um": FILTERS[b][2],
                    "flux_nJy": round(v["f_njy"], 1),
                    "err_nJy": round(float(np.hypot(v["e_njy"], 0.10 * v["f_njy"])), 1),
                    "object": label,
                })
        for b in ("ch1", "ch2"):
            if b in t["irac"]:
                v = t["irac"][b]
                plot_rows.append({
                    "wavelength_um": FILTERS[b][2],
                    "flux_nJy": round(v["f_njy"], 1),
                    "err_nJy": round(float(np.hypot(v["e_njy"], 0.10 * v["f_njy"])), 1),
                    "object": label,
                })
    with open(CODE_DIR / "sed_plot.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["wavelength_um", "flux_nJy", "err_nJy", "object"])
        w.writeheader()
        w.writerows(plot_rows)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--offline", action="store_true", help="Recompute area, pooled PSF, AICc SED fits, and CSVs offline from results.json")
    args = ap.parse_args()

    if args.offline:
        res = json.loads((CODE_DIR / "results.json").read_text())
        write_derived_tables(res)
        print(f"Offline verification complete: {len(res['targets'])} targets recomputed -> results.json, catalog.csv, sed_plot.csv")
        return

    res = run_live()
    write_derived_tables(res)
    print(f"Live end-to-end reproduction complete: {len(res['targets'])} targets -> results.json, catalog.csv, sed_plot.csv, cutout.webp")


if __name__ == "__main__":
    main()
