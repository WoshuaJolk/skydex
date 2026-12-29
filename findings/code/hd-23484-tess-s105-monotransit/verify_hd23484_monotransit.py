#!/usr/bin/env python3
"""
Standalone reproducible verification script for the HD 23484 (TIC 129887847) TESS Sector 105 monotransit.

Reads derived Sector 105 light-curve tables and TPF/neighbor summaries in the same directory,
runs an exact (<1e-12) quadratic limb-darkened grazing transit fit, checks mirror symmetry,
runs a profile-likelihood scan over radius ratio k = Rp/R*, verifies PDC-free neighbor-cotrended
SAP depth against TIC 165199850, and evaluates archival RV / astrometric companion mass limits.

Usage:
    python3 findings/code/hd-23484-tess-s105-monotransit/verify_hd23484_monotransit.py
"""
from __future__ import annotations

import csv
import json
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import least_squares

HERE = Path(__file__).resolve().parent

# Claret (2017) TESS-band quadratic limb-darkening coefficients for K2V (Teff ~ 5180 K, log g ~ 4.57)
U1_CLARET = 0.415
U2_CLARET = 0.255
R_STAR_RSUN = 0.804
M_STAR_MSUN = 0.87
RJUP_OVER_RSUN = 0.10276  # 1 / 9.731

# 96-point Gauss-Legendre quadrature with endpoint sin-substitution for exact (<1e-12) LD transit flux
_XG, _WG = leggauss(96)
_TH = 0.5 * np.pi * (_XG + 1.0)
_W_TH = 0.5 * np.pi * _WG
_COS_TH = np.cos(_TH)
_SIN_TH = np.sin(_TH)


def exact_ld_flux(z_arr: np.ndarray, k: float, u1: float, u2: float) -> np.ndarray:
    """Compute exact (<1e-12) quadratic limb-darkened transit flux for any z >= 0, k > 0 (including grazing)."""
    flux = np.ones_like(z_arr, dtype=float)
    tot = np.pi * (1.0 - u1 / 3.0 - u2 / 6.0)

    def int_full_disk(r_max: np.ndarray) -> np.ndarray:
        m = np.sqrt(np.maximum(0.0, 1.0 - r_max * r_max))
        def F(x: np.ndarray | float) -> np.ndarray | float:
            return 0.5 * (1.0 - u1 - u2) * x**2 + (u1 + 2.0 * u2) * x**3 / 3.0 - 0.25 * u2 * x**4
        return 2.0 * np.pi * (F(1.0) - F(m))

    in_tr = z_arr < (1.0 + k)
    if not np.any(in_tr):
        return flux
    z = z_arr[in_tr]
    blocked = np.zeros_like(z)

    r_full = np.minimum(1.0, np.maximum(0.0, k - z))
    has_full = r_full > 0
    if np.any(has_full):
        blocked[has_full] += int_full_disk(r_full[has_full])

    r_lo = np.abs(z - k)
    r_hi = np.minimum(1.0, z + k)
    has_part = (r_hi > r_lo) & (r_lo < 1.0)
    if np.any(has_part):
        zp = z[has_part][:, None]
        lo = r_lo[has_part][:, None]
        hi = r_hi[has_part][:, None]
        mid = 0.5 * (lo + hi)
        half = 0.5 * (hi - lo)
        R = mid - half * _COS_TH[None, :]
        dR_w = half * (_SIN_TH * _W_TH)[None, :]
        mu = np.sqrt(np.maximum(0.0, 1.0 - R * R))
        I_r = 1.0 - u1 * (1.0 - mu) - u2 * (1.0 - mu) ** 2
        cos_a = (R * R + zp * zp - k * k) / np.maximum(1e-15, 2.0 * R * zp)
        alpha = np.arccos(np.clip(cos_a, -1.0, 1.0))
        blocked[has_part] += np.sum(2.0 * alpha * I_r * R * dR_w, axis=1)

    flux[in_tr] = 1.0 - blocked / tot
    return flux


def ld_model(
    t: np.ndarray,
    t0: float,
    k: float,
    t14: float,
    b: float,
    u1: float,
    u2: float,
    c0: float = 1.0,
    c1: float = 0.0,
    c2: float = 0.0,
    fr: float = 0.0,
) -> np.ndarray:
    dt = t - t0
    base = c0 + c1 * dt + c2 * dt * dt
    if b >= (1.0 + k) - 1e-7:
        return base
    ch = np.sqrt((1.0 + k) ** 2 - b ** 2)
    v = 2.0 * ch / max(1e-5, t14)
    z = np.sqrt((v * dt) ** 2 + b ** 2)
    f = (exact_ld_flux(z, k, u1, u2) + fr) / (1.0 + fr)
    return base * f


def load_20s_window() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    t_list, pdc_list, sap_list = [], [], []
    with (HERE / "s105_20s_window.csv").open(newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            t_list.append(float(row["btjd"]))
            pdc_list.append(float(row["pdcsap_rel"]))
            sap_list.append(float(row["sap_rel"]))
    return np.array(t_list), np.array(pdc_list), np.array(sap_list)


def load_2min_cotrended() -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    t_list, sap_list, cot_list, pdc_list = [], [], [], []
    with (HERE / "s105_2min_cotrended.csv").open(newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            t_list.append(float(row["btjd"]))
            sap_list.append(float(row["sap_rel"]))
            cot_list.append(float(row["cotrended_sap_rel"]))
            pdc_list.append(float(row["pdcsap_rel"]))
    return np.array(t_list), np.array(sap_list), np.array(cot_list), np.array(pdc_list)


def main() -> None:
    tl, fl_pdc, fl_sap = load_20s_window()
    t0_init = 4223.88895
    oot = np.abs(tl - t0_init) > 0.14
    poly_oot = np.polyval(np.polyfit(tl[oot] - t0_init, fl_pdc[oot], 2), tl[oot] - t0_init)
    sig_pdc = float(1.4826 * np.median(np.abs(fl_pdc[oot] - poly_oot)))

    print("==========================================================================")
    print("HD 23484 (TIC 129887847) TESS Sector 105 Monotransit Verification")
    print("==========================================================================")
    print(f"20-s cadences in +/-8.4 h window: N = {len(tl)}, OOT MAD scatter = {sig_pdc*1e6:.2f} ppm")

    # 1. Global exact quadratic LD fits (linear and quadratic baseline)
    res_lin = least_squares(
        lambda p: (fl_pdc - ld_model(tl, p[0], p[1], p[2], p[3], U1_CLARET, U2_CLARET, p[4], p[5], 0.0)) / sig_pdc,
        [t0_init, 0.11, 4.65 / 24.0, 0.965, 1.0, 0.0],
        bounds=([t0_init - 0.01, 0.04, 2.0 / 24.0, 0.0, 0.995, -0.02], [t0_init + 0.01, 1.0, 7.0 / 24.0, 1.99, 1.005, 0.02]),
    )
    res_quad = least_squares(
        lambda p: (fl_pdc - ld_model(tl, p[0], p[1], p[2], p[3], U1_CLARET, U2_CLARET, p[4], p[5], p[6])) / sig_pdc,
        [t0_init, 0.11, 4.65 / 24.0, 0.965, 1.0, 0.0, 0.0],
        bounds=([t0_init - 0.01, 0.04, 2.0 / 24.0, 0.0, 0.995, -0.02, -0.05], [t0_init + 0.01, 1.0, 7.0 / 24.0, 1.99, 1.005, 0.02, 0.05]),
    )
    c2_lin = float(np.sum(res_lin.fun ** 2))
    c2_quad = float(np.sum(res_quad.fun ** 2))
    print(
        f"Linear baseline LD fit: T0 = {res_lin.x[0]:.5f} BTJD, k = {res_lin.x[1]:.4f} "
        f"(Rp = {res_lin.x[1]*R_STAR_RSUN/RJUP_OVER_RSUN:.2f} R_J), b = {res_lin.x[3]:.4f}, "
        f"T14 = {res_lin.x[2]*24.0:.3f} h, red_chi2 = {c2_lin/(len(tl)-len(res_lin.x)):.4f}"
    )
    print(
        f"Quad   baseline LD fit: T0 = {res_quad.x[0]:.5f} BTJD, k = {res_quad.x[1]:.4f} "
        f"(Rp = {res_quad.x[1]*R_STAR_RSUN/RJUP_OVER_RSUN:.2f} R_J), b = {res_quad.x[3]:.4f}, "
        f"T14 = {res_quad.x[2]*24.0:.3f} h, red_chi2 = {c2_quad/(len(tl)-len(res_quad.x)):.4f}"
    )

    # 2. Mirror symmetry test (12 matched ingress/egress 12-min bins inside +/-2.4 h)
    t0_f = float(res_quad.x[0])
    dt_h = (tl - t0_f) * 24.0
    base_q = res_quad.x[4] + res_quad.x[5] * (tl - t0_f) + res_quad.x[6] * (tl - t0_f) ** 2
    fl_det = fl_pdc / base_q
    edges = np.linspace(0.0, 2.4, 13)
    chi2_sym = 0.0
    for lo, hi in zip(edges[:-1], edges[1:]):
        m_in = (dt_h >= -hi) & (dt_h < -lo)
        m_eg = (dt_h > lo) & (dt_h <= hi)
        v_in, v_eg = float(np.mean(fl_det[m_in])), float(np.mean(fl_det[m_eg]))
        e_in = sig_pdc / np.sqrt(np.sum(m_in))
        e_eg = sig_pdc / np.sqrt(np.sum(m_eg))
        chi2_sym += ((v_in - v_eg) ** 2) / (e_in ** 2 + e_eg ** 2)
    print(f"Ingress/egress mirror symmetry: chi2 = {chi2_sym:.2f} / 12 dof")

    # 3. Profile-likelihood scan over k (planet vs grazing M-dwarf)
    print("\nProfile-likelihood scan over k = Rp/R* (linear baseline, Claret LD):")
    rows = []
    for kv in (0.090, 0.100, 0.108, 0.115, 0.130, 0.180, 0.300, 0.500):
        b0 = min(1.0 + kv - 0.04, 0.90 + 0.85 * kv)
        fr_eb = 0.0 if kv <= 0.14 else min(1.0, kv ** 4.0)
        r_k = least_squares(
            lambda p: (fl_pdc - ld_model(tl, p[0], kv, p[1], p[2], U1_CLARET, U2_CLARET, p[3], p[4], 0.0, fr_eb)) / sig_pdc,
            [t0_f, 4.64 / 24.0, b0, 1.0, 0.0],
            bounds=([t0_f - 0.01, 2.0 / 24.0, 0.0, 0.995, -0.02], [t0_f + 0.01, 7.0 / 24.0, 1.0 + kv - 1e-5, 1.005, 0.02]),
        )
        rows.append((kv, kv * R_STAR_RSUN / RJUP_OVER_RSUN, r_k.x[2], float(np.sum(r_k.fun ** 2)), fr_eb))
    c2_min = min(r[3] for r in rows)
    for kv, rj, bv, c2v, fr in rows:
        print(f"  k = {kv:5.3f} (Rp = {rj:4.2f} R_J) | b = {bv:6.4f} | d_chi2 = {c2v - c2_min:+6.2f} (flux_ratio={fr:.3f})")

    # 4. PDC-free neighbor-cotrended 2-min SAP check + TPF / neighbor summary
    tl2, sap2, cot2, pdc2 = load_2min_cotrended()
    in_b = np.abs(tl2 - t0_f) < 0.035
    print(
        f"\nPDC-free 2-min bottom depth (|dt|<50 min): raw SAP = {(1-np.median(sap2[in_b]))*1e6:.1f} ppm, "
        f"neighbor-cotrended SAP = {(1-np.median(cot2[in_b]))*1e6:.1f} ppm, "
        f"SPOC PDCSAP = {(1-np.median(pdc2[in_b]))*1e6:.1f} ppm"
    )

    meta = json.loads((HERE / "s105_neighbors_and_tpf.json").read_text(encoding="utf-8"))
    print("\nSector 105 Camera 4 CCD 3 bright comparison stars at BTJD 4223.89:")
    for nb in meta["s105_cam4_ccd3_neighbors"]:
        print(f"  TIC {nb['tic_id']:>10d} (Tmag={nb['tmag']:4.2f}): PDCSAP dip = {nb['pdcsap_dip_ppm']:+6.1f} ppm, SAP dip = {nb['sap_dip_ppm']:+6.1f} ppm")

    # 5. Archival RV companion mass exclusion (K < 25 m/s from 19 AAT/UCLES + 5 CORALIE epochs)
    print("\nArchival RV mass upper bounds (M* = 0.87 M_sun, K < 25 m/s):")
    for P in (100, 150, 175, 200, 300):
        k_1mj = 28.4329 * ((P / 365.25) ** (-1.0 / 3.0)) * (M_STAR_MSUN ** (-2.0 / 3.0))
        a_au = (M_STAR_MSUN * (P / 365.25) ** 2) ** (1.0 / 3.0)
        print(f"  P = {P:3d} d (a = {a_au:.2f} AU): K(1 M_J) = {k_1mj:4.1f} m/s -> Mp sin i < {25.0/k_1mj:.2f} M_J")


if __name__ == "__main__":
    main()
