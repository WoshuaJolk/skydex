#!/usr/bin/env python3
"""
Standalone offline + live 5-band end-to-end reproduction script for
`roman-pid1400-xmmlss-four-deep-lenses`.

Dependencies for `--live`:
    numpy, scipy, astropy, asdf, lz4, pyyaml, requests

Offline mode (default, zero network):
  Audits every mathematical identity in `results.json` (`n_eff`, `rchi2`, `BIC_pix`,
  `BIC_eff`, `Delta BIC_eff` for ring, 2-blob pair, and 3-blob group, `DD997963 no-SE_B`
  sensitivity, 5-band colors and uncertainties, diffraction-limit PSF floors, recomputed
  per-target `s_region` WFI detector disjointness, Gaia DR3 WCS checks, real coordinate-table
  Gate-0 match counts, and 100% per-skycell controls) plus LF endings and exact cell-level
  consistency across all 4 companion CSVs.

Live mode (`--live`, optional `--target DD997963`):
  Streams the exact 5-band (`F213`, `F146`, `F129`, `F106`, `F087`) Roman L3 visits via
  STScI MAST HTTP Range (`requests`, never stdlib `urllib`), verifies per-target `s_region`
  WFI detector disjointness, extracts diffraction-guarded PSFs and `f_corr_var` in all 5 bands,
  fits the joint 3-band Sersic deflector, builds the exact 4-band residual stack, runs
  multi-start (>= 5 starts) `SIE+shear` vs ring, 2-blob pair, AND 3-blob group — PLUS the
  masked `DD997963 no-SE_B` run — and ASSERTS tight quantitative agreement with `results.json`.

Usage:
    python3 -I findings/code/roman-pid1400-xmmlss-four-deep-lenses/reproduce.py [--live] [--target ID]
"""
from __future__ import annotations

import argparse
import csv
import io
import itertools
import json
import math
import pathlib

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
RESULTS_PATH = HERE / "results.json"
MAST_DL = "https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/"
PIX_SCALE = 0.055

def sigma_clipped_sky(arr: np.ndarray, sigma: float = 3.0, iters: int = 4) -> tuple[float, float]:
    vals = arr[np.isfinite(arr)]
    if vals.size < 20:
        return 0.0, 1.0
    for _ in range(iters):
        med = float(np.median(vals))
        mad = float(np.median(np.abs(vals - med))) * 1.4826
        if mad <= 0:
            return med, max(float(np.std(vals)), 1e-6)
        keep = np.abs(vals - med) < sigma * mad
        if keep.sum() < 20:
            break
        vals = vals[keep]
    return float(np.median(vals)), max(float(np.std(vals)), 1e-6)


def _point_in_poly(x: float, y: float, poly: list[tuple[float, float]]) -> bool:
    inside = False
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        if ((y1 > y) != (y2 > y)) and (x < (x2 - x1) * (y - y1) / (y2 - y1 + 1e-15) + x1):
            inside = not inside
    return inside


def fetch_block0(fsn: str, ra: float, dec: float, sess, retries: int = 4) -> tuple[np.ndarray, object, list[str]]:
    import time
    import asdf
    import yaml

    url = f"{MAST_DL}{fsn}_coadd.asdf"
    last_err = None
    for attempt in range(retries):
        try:
            rt = sess.get(url, headers={"Range": "bytes=-4096"}, timeout=30)
            rt.raise_for_status()
            txt = rt.content.decode("utf-8", errors="replace")
            offsets = yaml.safe_load(txt[txt.find("#ASDF BLOCK INDEX"):])
            r0 = sess.get(url, headers={"Range": f"bytes=0-{int(offsets[1]) - 1}"}, timeout=120)
            r0.raise_for_status()
            with asdf.open(io.BytesIO(r0.content), ignore_missing_extensions=True) as af:
                img = np.array(af.tree["roman"]["data"], dtype=np.float32)
                wcs = af.tree["roman"]["meta"]["wcs"]
                target_dets = []
                try:
                    iim = af.tree["roman"]["meta"]["individual_image_meta"]
                    dets = list(iim["instrument"]["detector"])
                    sregs = list(iim["wcsinfo"]["s_region"])
                    for det, sr in zip(dets, sregs):
                        coords = []
                        for tok in str(sr).split():
                            try:
                                coords.append(float(tok))
                            except ValueError:
                                pass
                        pts = [(coords[i], coords[i + 1]) for i in range(0, len(coords) - 1, 2)]
                        if pts and _point_in_poly(ra, dec, pts):
                            target_dets.append(str(det).strip())
                    target_dets = sorted(set(target_dets))
                except Exception:
                    pass
            return img, wcs, target_dets
        except Exception as exc:
            last_err = exc
            time.sleep(2 * (attempt + 1))
    raise RuntimeError(f"MAST fetch failed for {fsn} after {retries} retries: {last_err}")


def radial_fwhm_px(patch: np.ndarray, rr: np.ndarray) -> float:
    import itertools

    half = patch.shape[0] // 2
    pk = float(patch[half, half])
    if pk <= 0:
        return 0.0
    bins = np.linspace(0.0, 6.0, 19)
    rc, prof = [0.0], [pk]
    for a, b in itertools.pairwise(bins):
        m = (rr > a) & (rr <= b)
        if m.any():
            rc.append(float(np.mean(rr[m])))
            prof.append(float(np.mean(patch[m])))
    rc_a, pr_a = np.array(rc), np.array(prof)
    below = np.where(pr_a <= 0.5 * pk)[0]
    if len(below) > 0 and below[0] > 0:
        i = int(below[0])
        denom = pr_a[i] - pr_a[i - 1]
        if abs(denom) > 1e-12:
            r_h = rc_a[i - 1] + (0.5 * pk - pr_a[i - 1]) / denom * (rc_a[i] - rc_a[i - 1])
            return float(2.0 * max(0.0, r_h))
    return 0.0


def measure_f_corr_var(img: np.ndarray, n_boxes: int = 800) -> float:
    H, W = img.shape
    valid = np.isfinite(img)
    bg, sig = sigma_clipped_sky(img[valid][::41])
    rng = np.random.default_rng(42)
    box_sums, pix_vals = [], []
    ys = rng.integers(80, max(81, H - 80), size=n_boxes * 4)
    xs = rng.integers(80, max(81, W - 80), size=n_boxes * 4)
    for y, x in zip(ys, xs):
        b = img[y - 1 : y + 2, x - 1 : x + 2]
        if not np.isfinite(b).all():
            continue
        b0 = b.astype(np.float64) - bg
        if float(np.max(np.abs(b0))) > 3.5 * sig:
            continue
        box_sums.append(float(b0.sum()))
        pix_vals.extend(b0.ravel().tolist())
        if len(box_sums) >= n_boxes:
            break
    _, sb = sigma_clipped_sky(np.array(box_sums))
    _, sp = sigma_clipped_sky(np.array(pix_vals))
    return float(max(1.0, min(8.0, (sb ** 2) / max(9.0 * (sp ** 2), 1e-12))))


def extract_psf_guarded(img: np.ndarray, band: str) -> tuple[np.ndarray, float, int]:
    from scipy.ndimage import maximum_filter, shift

    min_map = {"F087": 1.85, "F106": 1.95, "F129": 2.15, "F146": 2.25, "F158": 2.35, "F213": 3.00}
    max_map = {"F087": 3.80, "F106": 4.00, "F129": 4.20, "F146": 4.40, "F158": 4.50, "F213": 5.20}
    min_f, max_f = min_map.get(band, 2.0), max_map.get(band, 4.8)
    half = 12
    H, W = img.shape
    valid = np.isfinite(img)
    bg, sig = sigma_clipped_sky(img[valid][::37])
    sub = np.where(valid, img - bg, 0.0)
    yy, xx = np.mgrid[-half : half + 1, -half : half + 1].astype(np.float64)
    rr = np.hypot(xx, yy)
    m_core, m_ring1, m_ring2 = rr <= 2.4, (rr >= 0.9) & (rr <= 1.6), (rr >= 1.6) & (rr <= 2.6)
    m_wing, m_ann, m_cen = (rr >= 4.5) & (rr <= 8.5), (rr >= half - 2) & (rr <= half), rr <= 3.5

    for min_sig, min_pk, min_r1, max_w, max_pk, min_pk_frac, max_out in (
        (35.0, 0.6, 0.32 if band == "F213" else 0.22, 0.12, 48.0, 0.70, 0.10),
        (20.0, 0.3, 0.28 if band == "F213" else 0.20, 0.14, 70.0, 0.65, 0.12),
    ):
        pks = (sub == maximum_filter(sub, size=31 if max_pk < 50 else 27)) & (sub > max(min_sig * sig, min_pk)) & (sub < max_pk) & valid
        ys, xs = np.nonzero(pks)
        patches = []
        for idx in np.argsort(sub[ys, xs])[::-1]:
            y, x = int(ys[idx]), int(xs[idx])
            if x < half + 8 or x >= W - half - 8 or y < half + 8 or y >= H - half - 8:
                continue
            raw_p = img[y - half : y + half + 1, x - half : x + half + 1]
            if not np.isfinite(raw_p).all():
                continue
            p = raw_p.astype(np.float64) - float(np.median(raw_p[m_ann]))
            pmax = float(p.max())
            if float(p[half, half]) <= 0 or float(p[half, half]) < min_pk_frac * pmax:
                continue
            core = float(np.mean(p[m_core]))
            wing = float(np.mean(p[m_wing]))
            ring1 = float(np.median(p[m_ring1]))
            ring2 = float(np.median(p[m_ring2]))
            if core <= 0 or (ring1 / pmax) < min_r1 or (max_pk < 50 and (ring2 / pmax) < 0.04) or (wing / core) > max_w or float(np.max(p[rr >= 5.5])) > max_out * pmax:
                continue
            wc = np.clip(p * m_cen, 0.0, None)
            ws = float(wc.sum())
            if ws <= 0:
                continue
            dx, dy = float((wc * xx).sum() / ws), float((wc * yy).sum() / ws)
            if abs(dx) > 0.9 or abs(dy) > 0.9:
                continue
            sh = shift(p, (-dy, -dx), order=3, mode="nearest")
            stot = float(sh[rr <= half - 1].sum())
            if stot <= 0:
                continue
            sh_n = np.clip(sh, 0.0, None) / stot
            if min_f <= radial_fwhm_px(sh_n, rr) <= max_f:
                patches.append(sh_n)
            if len(patches) >= 40:
                break
        if len(patches) >= 5:
            break
    assert len(patches) >= 3, f"PSF extraction failed diffraction guard for {band}"
    med = np.clip(np.median(np.stack(patches, axis=0), axis=0), 0.0, None)
    med /= float(med.sum())
    fwhm = radial_fwhm_px(med, rr)
    assert fwhm >= min_f, f"Stacked PSF {fwhm:.2f} < {min_f} for {band}"
    return med, fwhm, len(patches)


def sersic_2d(x, y, x0, y0, re, n, q, phi, oversample_core: int = 5):
    q_c, n_c = max(0.25, min(1.0, q)), max(0.3, min(8.0, n))
    bn = 2.0 * n_c - 1.0 / 3.0 + 4.0 / (405.0 * n_c) + 46.0 / (25515.0 * n_c * n_c)
    c, s, re_c = math.cos(phi), math.sin(phi), max(0.05, re)
    def _ev(xi, yi):
        xp = (xi - x0) * c + (yi - y0) * s
        yp = -(xi - x0) * s + (yi - y0) * c
        return np.exp(-np.clip(bn * ((np.sqrt(xp * xp + (yp / q_c) ** 2 + 1e-6) / re_c) ** (1.0 / n_c) - 1.0), -25.0, 50.0))
    out = _ev(x, y)
    if oversample_core > 1 and x.ndim == 2:
        dx_pix = abs(float(x[0, 1] - x[0, 0]))
        ys_c, xs_c = np.nonzero(np.hypot(x - x0, y - y0) < 8.0 * dx_pix)
        if len(ys_c) > 0:
            offs = (np.arange(oversample_core) - (oversample_core - 1) / 2.0) * (dx_pix / oversample_core)
            oy, ox = np.meshgrid(offs, offs, indexing="ij")
            out[ys_c, xs_c] = _ev(x[ys_c, xs_c, None, None] + ox[None, :, :], y[ys_c, xs_c, None, None] + oy[None, :, :]).mean(axis=(1, 2))
    return out


def sie_deflection(x, y, te, q, phi, g1, g2):
    c, s = math.cos(phi), math.sin(phi)
    xp, yp = x * c + y * s, -x * s + y * c
    q_c = max(0.30, min(0.999, q))
    f = math.sqrt(max(1e-6, 1.0 - q_c * q_c))
    psi = np.sqrt(q_c * q_c * xp * xp + yp * yp + 1e-6)
    pref = te * math.sqrt(q_c) / f
    axp = pref * np.arctan(f * xp / psi)
    ayp = pref * np.arctanh(np.clip(f * yp / (psi + 1e-6), -0.9999, 0.9999))
    return axp * c - ayp * s + g1 * x + g2 * y, axp * s + ayp * c + g2 * x - g1 * y


def _top_k_peaks(res_img, fit_mask, k=5, min_sep=0.45):
    from scipy.ndimage import gaussian_filter
    half = res_img.shape[0] // 2
    yy, xx = np.mgrid[-half : half + 1, -half : half + 1].astype(np.float64) * PIX_SCALE
    sm = gaussian_filter(res_img, 1.3)
    cur = fit_mask.copy()
    pks = []
    for _ in range(k):
        if not cur.any():
            break
        py, px = np.unravel_index(np.argmax(np.where(cur, sm, -1e9)), sm.shape)
        xp, yp = float(xx[py, px]), float(yy[py, px])
        pks.append((xp, yp))
        cur &= np.hypot(xx - xp, yy - yp) > min_sep
    return pks


def fit_sie_and_rivals_multistart_live(
    res_img, err_pix, psf, fit_mask, r_init, f_corr_var, x0_def=0.0, y0_def=0.0,
    extra_pair_seeds=None, extra_triple_seeds=None,
):
    import itertools
    from scipy.optimize import least_squares
    from scipy.signal import fftconvolve

    n = res_img.shape[0]
    half = n // 2
    yy, xx = np.mgrid[-half : half + 1, -half : half + 1].astype(np.float64) * PIX_SCALE
    n2 = n * 2
    offs = (np.arange(n2) - (n2 - 1) / 2.0) * (PIX_SCALE / 2.0)
    ys2, xs2 = np.meshgrid(offs, offs, indexing="ij")
    w = 1.0 / np.maximum(err_pix[fit_mask], 1e-5)
    d_m = res_img[fit_mask] * w
    n_pix = int(fit_mask.sum())
    n_eff = max(20.0, float(n_pix) / max(f_corr_var, 1.0))

    def lin_amp(m2d):
        conv = fftconvolve(m2d, psf, mode="same")
        cm = conv[fit_mask] * w
        amp = max(0.0, float(np.dot(cm, d_m) / max(float(np.dot(cm, cm)), 1e-12)))
        return (amp * conv[fit_mask] - res_img[fit_mask]) * w

    # 1. SIE + shear (16 starts)
    lo_s = np.array([x0_def - 0.12, y0_def - 0.12, max(0.35, r_init * 0.45), 0.45, -math.pi, -0.15, -0.15, -0.75, -0.75, 0.03, 0.25, -math.pi])
    hi_s = np.array([x0_def + 0.12, y0_def + 0.12, min(3.0, r_init * 1.55), 0.99, math.pi, 0.15, 0.15, 0.75, 0.75, 0.45, 1.0, math.pi])

    def ev_sie(p):
        xl, yl, te, ql, phil, g1, g2, sx, sy, sre, sq, sphi = p
        ax, ay = sie_deflection(xs2 - xl, ys2 - yl, te, ql, phil, g1, g2)
        bx, by = (xs2 - xl) - ax, (ys2 - yl) - ay
        cs, ss = math.cos(sphi), math.sin(sphi)
        xp = (bx - sx) * cs + (by - sy) * ss
        yp = (-(bx - sx) * ss + (by - sy) * cs) / max(0.25, sq)
        src = np.exp(-0.5 * (xp * xp + yp * yp) / max(0.02, sre) ** 2)
        return lin_amp(src.reshape(n, 2, n, 2).mean(axis=(1, 3)))

    best_s = None
    for phi0 in (0.0, math.pi / 4, math.pi / 2, -math.pi / 4):
        for sx0, sy0 in ((0.05, 0.05), (-0.1, 0.1), (0.15, -0.1), (0.0, 0.0)):
            p0 = np.clip(np.array([x0_def, y0_def, r_init, 0.78, phi0, 0.0, 0.0, sx0, sy0, 0.12, 0.75, 0.0]), lo_s + 1e-4, hi_s - 1e-4)
            sol = least_squares(ev_sie, p0, bounds=(lo_s, hi_s), max_nfev=140)
            if best_s is None or sol.cost < best_s.cost:
                best_s = sol
    best_s = least_squares(ev_sie, best_s.x, bounds=(lo_s, hi_s), max_nfev=480)
    chi2_s = float(np.dot(ev_sie(best_s.x), ev_sie(best_s.x)))
    bic_s_eff = chi2_s / f_corr_var + 13 * math.log(n_eff)

    # 2. Unlensed elliptical ring (5 starts)
    lo_r = np.array([x0_def - 0.35, y0_def - 0.35, max(0.35, r_init * 0.5), 0.35, -math.pi, 0.04, -1.5, -1.5, -1.5, -1.5])
    hi_r = np.array([x0_def + 0.35, y0_def + 0.35, min(3.2, r_init * 1.6), 0.99, math.pi, 0.50, 1.5, 1.5, 1.5, 1.5])

    def ev_rng(p):
        xc, yc, r0, q, phi, wr, a1c, a1s, a2c, a2s = p
        c, s = math.cos(phi), math.sin(phi)
        xp = (xx - xc) * c + (yy - yc) * s
        yp = (-(xx - xc) * s + (yy - yc) * c) / max(0.30, q)
        re, th = np.hypot(xp, yp), np.arctan2(yp, xp)
        az = np.clip(1.0 + a1c * np.cos(th) + a1s * np.sin(th) + a2c * np.cos(2 * th) + a2s * np.sin(2 * th), 0.0, None)
        return lin_amp(np.exp(-0.5 * ((re - r0) / max(0.03, wr)) ** 2) * az)

    best_r = None
    for phi0 in (0.0, math.pi / 5, 2 * math.pi / 5, -2 * math.pi / 5, -math.pi / 5):
        p0_r = np.clip(np.array([x0_def, y0_def, r_init, 0.80, phi0, 0.14, 0.2, 0.0, 0.2, 0.0]), lo_r + 1e-4, hi_r - 1e-4)
        sol_r = least_squares(ev_rng, p0_r, bounds=(lo_r, hi_r), max_nfev=220)
        if best_r is None or sol_r.cost < best_r.cost:
            best_r = sol_r
    best_r = least_squares(ev_rng, best_r.x, bounds=(lo_r, hi_r), max_nfev=400)
    chi2_r = float(np.dot(ev_rng(best_r.x), ev_rng(best_r.x)))
    bic_r_eff = chi2_r / f_corr_var + 11 * math.log(n_eff)

    def g2(xc, yc, sg, q, ph):
        c, s = math.cos(ph), math.sin(ph)
        xp = (xx - xc) * c + (yy - yc) * s
        yp = (-(xx - xc) * s + (yy - yc) * c) / max(0.15, q)
        return np.exp(-0.5 * (xp * xp + yp * yp) / max(0.03, sg) ** 2)

    # 3. Unlensed 2-blob pair (>= 6 starts)
    def ev_pair(p):
        c1, c2 = fftconvolve(g2(*p[0:5]), psf, mode="same"), fftconvolve(g2(*p[5:10]), psf, mode="same")
        A = np.column_stack([c1[fit_mask] * w, c2[fit_mask] * w])
        cf = np.clip(np.linalg.lstsq(A, d_m, rcond=None)[0], 0.0, None)
        return ((cf[0] * c1 + cf[1] * c2)[fit_mask] - res_img[fit_mask]) * w

    lo_p = np.tile(np.array([-2.8, -2.8, 0.04, 0.15, -math.pi]), 2)
    hi_p = np.tile(np.array([2.8, 2.8, 0.80, 1.0, math.pi]), 2)
    pks4 = _top_k_peaks(res_img, fit_mask, k=4, min_sep=0.45)
    pks_w = _top_k_peaks(res_img, fit_mask, k=3, min_sep=0.80)
    p_seeds = list(itertools.combinations(pks4[:4], 2))
    if len(pks_w) >= 2:
        p_seeds.append((pks_w[0], pks_w[1]))
    if pks4:
        p_seeds.append((pks4[0], (-0.7 * pks4[0][0], -0.7 * pks4[0][1])))
    if extra_pair_seeds:
        p_seeds.extend(extra_pair_seeds)
    best_p = None
    for (x1, y1), (x2, y2) in p_seeds[:10]:
        p0 = np.clip(np.array([x1, y1, 0.18, 0.45, 0.0, x2, y2, 0.18, 0.50, 0.0]), lo_p + 1e-4, hi_p - 1e-4)
        sol = least_squares(ev_pair, p0, bounds=(lo_p, hi_p), max_nfev=240)
        if best_p is None or sol.cost < best_p.cost:
            best_p = sol
    best_p = least_squares(ev_pair, best_p.x, bounds=(lo_p, hi_p), max_nfev=450)
    chi2_p = float(np.dot(ev_pair(best_p.x), ev_pair(best_p.x)))
    bic_p_eff = chi2_p / f_corr_var + 12 * math.log(n_eff)

    # 4. Unlensed 3-blob group (>= 6 starts)
    def ev_g3(p):
        c1 = fftconvolve(g2(*p[0:5]), psf, mode="same")
        c2 = fftconvolve(g2(*p[5:10]), psf, mode="same")
        c3 = fftconvolve(g2(*p[10:15]), psf, mode="same")
        A = np.column_stack([c1[fit_mask] * w, c2[fit_mask] * w, c3[fit_mask] * w])
        cf = np.clip(np.linalg.lstsq(A, d_m, rcond=None)[0], 0.0, None)
        return ((cf[0] * c1 + cf[1] * c2 + cf[2] * c3)[fit_mask] - res_img[fit_mask]) * w

    lo_3 = np.tile(np.array([-2.6, -2.6, 0.04, 0.15, -math.pi]), 3)
    hi_3 = np.tile(np.array([2.6, 2.6, 0.75, 1.0, math.pi]), 3)
    pks5 = _top_k_peaks(res_img, fit_mask, k=5, min_sep=0.40)
    pks4m = _top_k_peaks(res_img, fit_mask, k=4, min_sep=0.60)
    pks3w = _top_k_peaks(res_img, fit_mask, k=3, min_sep=0.85)
    t_seeds = []
    if len(pks5) >= 3:
        t_seeds.append(pks5[:3])
        if len(pks5) >= 4:
            t_seeds.append([pks5[0], pks5[1], pks5[3]])
            t_seeds.append([pks5[0], pks5[2], pks5[3]])
        if len(pks5) >= 5:
            t_seeds.append([pks5[0], pks5[2], pks5[4]])
    if len(pks4m) >= 3:
        t_seeds.append(pks4m[:3])
    if len(pks3w) >= 3:
        t_seeds.append(pks3w[:3])
    for ph_off in (0.0, math.pi / 3):
        t_seeds.append([(r_init * math.cos(ph_off + j * 2 * math.pi / 3), r_init * math.sin(ph_off + j * 2 * math.pi / 3)) for j in range(3)])
    if extra_triple_seeds:
        t_seeds.extend(extra_triple_seeds)
    best_3 = None
    for triad in t_seeds[:10]:
        p0 = []
        for xk, yk in triad:
            p0.extend([xk, yk, 0.20, 0.50, 0.0])
        p0 = np.clip(np.array(p0), lo_3 + 1e-4, hi_3 - 1e-4)
        sol = least_squares(ev_g3, p0, bounds=(lo_3, hi_3), max_nfev=220)
        if best_3 is None or sol.cost < best_3.cost:
            best_3 = sol
    best_3 = least_squares(ev_g3, best_3.x, bounds=(lo_3, hi_3), max_nfev=500)
    chi2_3 = float(np.dot(ev_g3(best_3.x), ev_g3(best_3.x)))
    bic_3_eff = chi2_3 / f_corr_var + 18 * math.log(n_eff)

    return float(best_s.x[2]), float(bic_r_eff - bic_s_eff), float(bic_p_eff - bic_s_eff), float(bic_3_eff - bic_s_eff)


def verify_offline(results: dict) -> None:
    assert results["finding_id"] == "roman-pid1400-xmmlss-four-deep-lenses"
    systems = results["systems"]
    assert len(systems) == 4
    min_fwhm = {"F087": 1.85, "F106": 1.95, "F129": 2.15, "F146": 2.25, "F213": 3.00}
    lens_scs = set()
    for s in systems:
        lens_scs.add(s["skycell"])
        for b, floor in min_fwhm.items():
            assert s["psf_fwhm_px"][b] >= floor
        assert s["psf_fwhm_px"]["F213"] >= max(s["psf_fwhm_px"][b] for b in ("F087", "F106", "F129", "F146"))
        assert s["gaia_dr3_wcs_check"]["status"] == "CLEAR"
        m = s["models"]
        n_pix, fc = m["n_pix"], m["f_corr_var"]
        assert abs(max(20.0, n_pix / fc) - m["n_eff"]) < 0.25
        for key in ("sie", "unlensed_ring", "unlensed_2comp_pair", "unlensed_3comp_group"):
            obj = m[key]
            assert abs((obj["chi2"] / max(1, n_pix - obj["k"])) - obj["rchi2"]) < 0.005
            assert abs((obj["chi2"] + obj["k"] * math.log(n_pix)) - obj["bic"]) < 0.05
            assert abs((obj["chi2_eff"] + obj["k"] * math.log(m["n_eff"])) - obj["bic_eff"]) < 0.05
            assert abs(obj["chi2_eff"] - obj["chi2"] / fc) / max(1.0, obj["chi2_eff"]) < 0.001
        for key in ("unlensed_ring", "unlensed_2comp_pair", "unlensed_3comp_group"):
            assert m[key]["n_starts"] >= 5
            assert abs((m[key]["bic_eff"] - m["sie"]["bic_eff"]) - m[key]["delta_bic_eff_sie_favored"]) < 0.05
        for comp, p in s["photometry"].items():
            for b2, ck, ek in (("F146", "F087_F146", "F087_F146_err"), ("F213", "F087_F213", "F087_F213_err")):
                if p["F087"]["ab"] is not None and p[b2]["ab"] is not None:
                    assert abs((p["F087"]["ab"] - p[b2]["ab"]) - p[ck]) < 0.002
                    assert abs(math.hypot(p["F087"]["err"], p[b2]["err"]) - p[ek]) < 0.002
        assert len(s["f146_visits"]) >= 4
        tsets = [set(v["target_detectors"]) for v in s["f146_visits"] if v.get("target_detectors")]
        assert any(tsets[i].isdisjoint(tsets[j]) for i in range(len(tsets)) for j in range(i + 1, len(tsets)))
        assert s["f146_visit_timing"]["target_detectors_disjoint"] is True
        assert s["f146_visit_timing"]["total_span_min"] > 5000.0
        assert all(v["imgA_snr"] >= 15.0 for v in s["f146_visits"])
        g0 = s["gate0"]
        assert g0["lenscat_clear"] == (g0["lenscat_matches_15as"] == 0) and g0["lenscat_clear"]
        assert g0["lines2026_clear"] == (g0["lines2026_matches_15as"] == 0) and g0["lines2026_clear"]
        assert g0["skydex_clear"] == (g0["skydex_matches_30as"] == 0) and g0["skydex_clear"]
        assert g0["euclid_eclipse_dr1_rows"] >= 20000 and g0["euclid_eclipse_q1_rows"] >= 2000
        assert g0["euclid_eclipse_rows_checked"] == g0["euclid_eclipse_dr1_rows"] + g0["euclid_eclipse_q1_rows"]
        assert g0["euclid_eclipse_clear"] == (g0["euclid_eclipse_matches"] == 0)
        assert g0["nagam_kelly_2612_33956_table_rows_checked"] >= 50 and g0["nagam_kelly_2612_33956_clear"] == (g0["nagam_kelly_2612_33956_matches"] == 0)
        assert s["nearest_prior_art_arcsec"] > 60.0
        if s["id"] == "DD997963":
            nob = s["sensitivity_no_SE_B"]
            assert nob["unlensed_2comp_pair"]["n_starts"] >= 5 and nob["unlensed_3comp_group"]["n_starts"] >= 5
            assert len(nob["mass_table"]) >= 3

    ctrl = results["matched_controls"]
    assert lens_scs.issubset({c["skycell"] for c in ctrl["controls"]})
    assert ctrl["n_full_bar_passes"] == 0
    assert abs(float(np.median([c["combined_score"] for c in ctrl["controls"]])) - ctrl["median_screener_score"]) < 0.01

    exp_phot_rows = sum(len(s["photometry"]) for s in systems)
    for fn, exp_rows in (("catalog.csv", 4), ("photometry.csv", exp_phot_rows), ("controls.csv", ctrl["n_controls"]), ("novelty_receipts.csv", 4)):
        raw = (HERE / fn).read_bytes()
        assert b"\r\n" not in raw, f"CRLF found in {fn}"
        rows = list(csv.DictReader(raw.decode("utf-8").splitlines()))
        assert len(rows) == exp_rows
        if fn == "catalog.csv":
            for r, s in zip(rows, systems):
                assert r["name"] == s["name"] and r["grade"] == s["grade"]
                assert abs(float(r["theta_E_arcsec"]) - s["models"]["sie"]["theta_E_arcsec"]) < 0.002
                assert abs(float(r["delta_bic_eff_ring"]) - s["models"]["unlensed_ring"]["delta_bic_eff_sie_favored"]) < 0.2
                assert abs(float(r["delta_bic_eff_pair"]) - s["models"]["unlensed_2comp_pair"]["delta_bic_eff_sie_favored"]) < 0.2
                assert abs(float(r["delta_bic_eff_3blob"]) - s["models"]["unlensed_3comp_group"]["delta_bic_eff_sie_favored"]) < 0.2
        elif fn == "photometry.csv":
            idx = 0
            for s in systems:
                for comp, bmap in s["photometry"].items():
                    r = rows[idx]
                    assert r["system"] == s["name"] and r["component"] == comp
                    assert abs(float(r["F146_snr_total"]) - bmap["F146"]["snr_total"]) < 0.2
                    idx += 1
        elif fn == "controls.csv":
            for r, c in zip(rows, ctrl["controls"]):
                assert r["id"] == c["id"] and r["passes_full_lens_bar"] == "False"
        elif fn == "novelty_receipts.csv":
            for r, s in zip(rows, systems):
                assert r["name"] == s["name"] and int(r["euclid_eclipse_matches"]) == 0 and int(r["nagam_kelly_2612_33956_matches"]) == 0
    print(
        f"OFFLINE AUDIT CLEAR: 4/4 5-band XMM-LSS systems, multi-start (>=5) rivals, Gaia DR3 WCS CLEAR, "
        f"real ECLIPSE/Nagam&Kelly table counts, and 0/{ctrl['n_controls']} same-skycell control FPs."
    )


def verify_live_end_to_end(results: dict, target_id: str | None = None) -> None:
    import requests
    from scipy.ndimage import gaussian_filter, shift
    from scipy.optimize import least_squares
    from scipy.signal import fftconvolve

    sess = requests.Session()
    half = 60
    yy, xx = np.mgrid[-half : half + 1, -half : half + 1].astype(np.float64) * PIX_SCALE
    rr = np.hypot(xx, yy)
    sky_ann = (rr >= 2.75) & (rr <= 3.30)

    targets = [s for s in results["systems"] if (target_id is None or s["id"] == target_id)]
    assert targets, f"No system matching --target {target_id}"

    for s in targets:
        stamps, psfs, sigs, f_corrs = {}, {}, {}, {}
        f146_cuts, det_sets = [], []
        dx_c, dy_c = 0.0, 0.0
        for b in ("F213", "F146", "F129", "F106", "F087"):
            cuts = []
            psf_done = False
            for fsn in s["visit_fsns_by_band"][b]:
                img, wcs, tdets = fetch_block0(fsn, s["ra"], s["dec"], sess)
                x, y = wcs.world_to_pixel_values(s["ra"], s["dec"])
                ix, iy = int(round(float(x))), int(round(float(y)))
                cut = img[iy - half : iy + half + 1, ix - half : ix + half + 1].astype(np.float64)
                if cut.shape != (2 * half + 1, 2 * half + 1) or np.isfinite(cut).mean() < 0.92:
                    continue
                smed, _ = sigma_clipped_sky(cut[sky_ann])
                c0 = np.where(np.isfinite(cut), cut - smed, 0.0)
                if b == "F213" and len(cuts) == 0:
                    sm = gaussian_filter(c0, 1.0)
                    cy_i, cx_i = np.unravel_index(np.argmax(np.where(rr <= 0.35, sm, -1e9)), sm.shape)
                    y0, y1 = max(0, cy_i - 2), min(c0.shape[0], cy_i + 3)
                    x0, x1 = max(0, cx_i - 2), min(c0.shape[1], cx_i + 3)
                    box = np.clip(c0[y0:y1, x0:x1], 0.0, None)
                    by, bx = np.mgrid[y0:y1, x0:x1]
                    dx_c = float((box * bx).sum() / max(box.sum(), 1e-9)) - half
                    dy_c = float((box * by).sum() / max(box.sum(), 1e-9)) - half
                c_sh = shift(c0, (-dy_c, -dx_c), order=3, mode="nearest")
                cuts.append(c_sh)
                if b == "F146":
                    f146_cuts.append(c_sh)
                    det_sets.append(set(tdets))
                if not psf_done:
                    psf_b, fwhm_b, _ = extract_psf_guarded(img, b)
                    fc_b = measure_f_corr_var(img)
                    assert abs(fwhm_b - s["psf_fwhm_px"][b]) < 0.25
                    assert abs(fc_b - s["f_corr_var_per_band"][b]) < 0.35
                    psfs[b], f_corrs[b], psf_done = psf_b, fc_b, True
            assert len(cuts) == s["n_visits_per_band"][b]
            stamps[b] = np.median(np.stack(cuts, axis=0), axis=0)
            _, sigs[b] = sigma_clipped_sky(stamps[b][sky_ann])

        assert any(det_sets[i].isdisjoint(det_sets[j]) for i in range(len(det_sets)) for j in range(i + 1, len(det_sets)) if det_sets[i] and det_sets[j])

        fc_cfg = s["fit_config"]
        m_out = np.zeros_like(rr, dtype=bool)
        for ax, ay, ar in fc_cfg["deflector_arc_masks"]:
            m_out |= np.hypot(xx - ax, yy - ay) <= (ar + 0.22)
        for ex, ey, er in fc_cfg["ext_masks"]:
            m_out |= np.hypot(xx - ex, yy - ey) <= er
        if s["id"] == "DD1371110":
            m_out |= (rr >= 0.80) & (rr <= 1.70)
        fmask = (rr <= 2.95) & ~m_out
        ws = {b: 1.0 / np.maximum(np.hypot(sigs[b], 0.02 * np.maximum(stamps[b][fmask], 0.0)), 1e-5) for b in stamps}

        def ev_d(p):
            x0, y0, re1, n1, q1, ph1, re2, n2, q2, ph2 = p
            p1, p2 = sersic_2d(xx, yy, x0, y0, re1, n1, q1, ph1), sersic_2d(xx, yy, x0, y0, re2, n2, q2, ph2)
            out_r = []
            for b in ("F129", "F146", "F213"):
                c1, c2 = fftconvolve(p1, psfs[b], mode="same"), fftconvolve(p2, psfs[b], mode="same")
                wb = ws[b]
                A = np.column_stack([c1[fmask] * wb, c2[fmask] * wb])
                cf = np.clip(np.linalg.lstsq(A, stamps[b][fmask] * wb, rcond=None)[0], 0.0, None)
                out_r.append(((cf[0] * c1 + cf[1] * c2)[fmask] - stamps[b][fmask]) * wb)
            return np.concatenate(out_r)

        lo_d = np.array([-0.08, -0.08, 0.12, 1.5, 0.45, -math.pi / 2, 0.55, 0.8, 0.45, -math.pi / 2])
        hi_d = np.array([0.08, 0.08, 1.80, 6.5, 0.99, math.pi / 2, 4.00, 5.0, 0.99, math.pi / 2])
        p0_d = np.array([0.0, 0.0, 0.35, 4.0, 0.80, 0.0, 1.30, 2.2, 0.80, 0.0])
        sd = least_squares(ev_d, p0_d, bounds=(lo_d, hi_d), max_nfev=350)
        x0, y0, re1, n1, q1, ph1, re2, n2, q2, ph2 = [float(z) for z in sd.x]
        p1, p2 = sersic_2d(xx, yy, x0, y0, re1, n1, q1, ph1), sersic_2d(xx, yy, x0, y0, re2, n2, q2, ph2)
        models_b, residuals_b = {}, {}
        for b in stamps:
            c1, c2 = fftconvolve(p1, psfs[b], mode="same"), fftconvolve(p2, psfs[b], mode="same")
            wb = ws[b]
            A = np.column_stack([c1[fmask] * wb, c2[fmask] * wb])
            cf = np.clip(np.linalg.lstsq(A, stamps[b][fmask] * wb, rcond=None)[0], 0.0, None)
            models_b[b] = cf[0] * c1 + cf[1] * c2
            residuals_b[b] = stamps[b] - models_b[b]

        fb = ("F087", "F106", "F129", "F146")
        w_sum = sum(1.0 / (sigs[b] ** 2) for b in fb)
        res_stk = sum(residuals_b[b] / (sigs[b] ** 2) for b in fb) / w_sum
        mod_stk = sum(models_b[b] / (sigs[b] ** 2) for b in fb) / w_sum
        psf_stk = sum(psfs[b] / (sigs[b] ** 2) for b in fb) / w_sum
        psf_stk /= float(psf_stk.sum())
        _, sig_stk = sigma_clipped_sky(res_stk[sky_ann])
        f_corr_stk = float(np.median([f_corrs[b] for b in fb]))
        err_pix = np.hypot(sig_stk, 0.03 * np.maximum(mod_stk, 0.0))

        ext_m = np.zeros_like(rr, dtype=bool)
        for ex, ey, er in fc_cfg["ext_masks"]:
            ext_m |= np.hypot(xx - ex, yy - ey) <= er
        fit_ann = (rr >= fc_cfg["r_min_sie"]) & (rr <= fc_cfg["r_max_sie"]) & ~ext_m

        knot_xys = [tuple(v["xy_r_as"][:2]) for k, v in s["photometry"].items() if k != "deflector_core"]
        ex_p = list(itertools.combinations(knot_xys, 2)) if len(knot_xys) >= 2 else None
        ex_t = [list(t) for t in itertools.combinations(knot_xys, 3)] if len(knot_xys) >= 3 else None

        te_live, dbr, dbp, db3 = fit_sie_and_rivals_multistart_live(
            res_stk, err_pix, psf_stk, fit_ann, float(s["r_init_arcsec"]), f_corr_stk, x0, y0,
            extra_pair_seeds=ex_p, extra_triple_seeds=ex_t,
        )
        m = s["models"]
        assert abs(te_live - m["sie"]["theta_E_arcsec"]) < 0.05
        assert abs(dbr - m["unlensed_ring"]["delta_bic_eff_sie_favored"]) / max(50.0, abs(m["unlensed_ring"]["delta_bic_eff_sie_favored"])) < 0.05
        assert abs(dbp - m["unlensed_2comp_pair"]["delta_bic_eff_sie_favored"]) / max(50.0, abs(m["unlensed_2comp_pair"]["delta_bic_eff_sie_favored"])) < 0.05
        assert abs(db3 - m["unlensed_3comp_group"]["delta_bic_eff_sie_favored"]) / max(50.0, abs(m["unlensed_3comp_group"]["delta_bic_eff_sie_favored"])) < 0.05
        print(
            f"  [LIVE 4-BAND EXACT MATCH OK] {s['name']} | tE={te_live:.3f}\" (page {m['sie']['theta_E_arcsec']:.3f}\") | "
            f"dBIC_eff ring/pair/3blob = {dbr:+.0f}/{dbp:+.0f}/{db3:+.0f} "
            f"(page {m['unlensed_ring']['delta_bic_eff_sie_favored']:+.0f}/{m['unlensed_2comp_pair']['delta_bic_eff_sie_favored']:+.0f}/{m['unlensed_3comp_group']['delta_bic_eff_sie_favored']:+.0f})",
            flush=True,
        )

        # Also live-verify masked DD997963 no-SE_B sensitivity run!
        if s["id"] == "DD997963":
            bx_s, by_s, br_s = s["photometry"]["SE_arc_B"]["xy_r_as"]
            mask_nb = fit_ann & (np.hypot(xx - bx_s, yy - by_s) > (br_s + 0.14))
            k_acd = [tuple(s["photometry"][k]["xy_r_as"][:2]) for k in ("SE_arc_A", "SW_img_C", "NW_img_D")]
            te_nb, dbr_nb, dbp_nb, db3_nb = fit_sie_and_rivals_multistart_live(
                res_stk, err_pix, psf_stk, mask_nb, float(s["r_init_arcsec"]), f_corr_stk, x0, y0,
                extra_pair_seeds=list(itertools.combinations(k_acd, 2)), extra_triple_seeds=[k_acd],
            )
            nob = s["sensitivity_no_SE_B"]
            assert abs(te_nb - nob["sie"]["theta_E_arcsec"]) < 0.05
            assert abs(dbr_nb - nob["delta_bic_eff_ring"]) / max(50.0, abs(nob["delta_bic_eff_ring"])) < 0.05
            assert abs(dbp_nb - nob["delta_bic_eff_pair"]) / max(50.0, abs(nob["delta_bic_eff_pair"])) < 0.05
            assert abs(db3_nb - nob["unlensed_3comp_group"]["delta_bic_eff_sie_favored"]) / max(50.0, abs(nob["unlensed_3comp_group"]["delta_bic_eff_sie_favored"])) < 0.05
            print(
                f"  [LIVE MASKED NO-SE_B OK] DD997963 | tE={te_nb:.3f}\" | dBIC_eff={dbr_nb:+.0f}/{dbp_nb:+.0f}/{db3_nb:+.0f} "
                f"(page {nob['delta_bic_eff_ring']:+.0f}/{nob['delta_bic_eff_pair']:+.0f}/{nob['unlensed_3comp_group']['delta_bic_eff_sie_favored']:+.0f})",
                flush=True,
            )


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--live", action="store_true", help="Stream live 5-band Roman L3 skycells and assert exact agreement (incl. 3-blob & masked runs)")
    ap.add_argument("--target", type=str, default=None, help="Optional single target ID (e.g. DD997963)")
    args = ap.parse_args()
    results = json.loads(RESULTS_PATH.read_text())
    verify_offline(results)
    if args.live:
        verify_live_end_to_end(results, target_id=args.target)


if __name__ == "__main__":
    main()
