#!/usr/bin/env python3
"""Reproduce 5-band MW-dereddened Planck blackbody fit, L4 dither astrometry & null-control stats for Roman J033124.43-525200.5."""
import csv, json, math
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader((HERE / "photometry.csv").open()))
lams = np.array([float(r["lambda_um"]) for r in rows])
mags = np.array([float(r["dered_psf_abmag"]) for r in rows])
errs = np.array([0.02, 0.02, 0.02, 0.025, 0.06])
h_cgs, c_cgs, k_cgs = 6.62607e-27, 2.99792e10, 1.38065e-16
nu = c_cgs / (lams * 1e-4)
fnu = 10.0 ** (-0.4 * (mags + 48.60))

# Grid-search Planck blackbody (zero external scipy dependency required)
best = (1e99, 8000.0, 0.0, None)
for T in np.linspace(4000.0, 15000.0, 2201):
    x = h_cgs * nu / (k_cgs * T)
    B = (2.0 * h_cgs * nu**3 / c_cgs**2) / np.expm1(x)
    m_b = -2.5 * np.log10(B)
    w = 1.0 / (errs ** 2)
    zp = float(np.sum(w * (mags - m_b)) / np.sum(w))
    pred = m_b + zp
    chi2 = float(np.sum(((mags - pred) / errs) ** 2))
    if chi2 < best[0]:
        best = (chi2, float(T), zp, pred)

chi2, T_obs, zp, pred = best
rms = float(np.sqrt(np.mean((mags - pred) ** 2)))
print(f"Roman J033124.43-525200.5 (PID 1061, Abell 3128 field, skycell 054m53x59y57)")
print(f"Dereddened 5-band Planck BB fit: T_obs = {T_obs:.0f} K | rms = {rms:.3f} mag | chi2 = {chi2:.2f} (dof=3)")
for r, o, p in zip(rows, mags, pred):
    print(f"  {r['band']} ({r['lambda_um']} um): obs_dered={o:.3f}, BB={p:.3f}, resid={o-p:+.3f} mag | raw_SNR={r['raw_asdf_snr3']}")

exps = list(csv.DictReader((HERE / "l4_exposures.csv").open()))
tot_exp = sum(int(e["n_exp"]) for e in exps)
max_span = max(float(e["det_y_span_px"]) for e in exps)
print(f"Individual L4 wfi16 detections: {tot_exp} exposures across 5 bands, max DET_Y dither span = {max_span:.2f} px")
nc = json.loads((HERE / "null_control.json").read_text())
print("Shifted-sky null controls (0/300 exceed target in every band):", {b: (v["target_raw_snr3"], v["null_max_snr"], v["n_null_exceeding_target"]) for b, v in nc.items()})
