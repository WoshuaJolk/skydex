#!/usr/bin/env python3
"""Reproduce 7-band photometry, neighbor differential control, L4 dither span, and SED fit for Roman J215444.31-475048.1."""
import csv, json, math
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent

def main():
    phot = list(csv.DictReader((HERE / "photometry.csv").open()))
    l4 = list(csv.DictReader((HERE / "l4_exposures.csv").open()))
    nulls = json.loads((HERE / "null_control.json").read_text())

    # 1. L4 detector dither span
    xs = [float(r["det_x"]) for r in l4]
    ys = [float(r["det_y"]) for r in l4]
    print(f"L4 wfi03 detections: {len(l4)}/7 bands | DET_SPAN = {max(xs)-min(xs):.1f} x {max(ys)-min(ys):.1f} px")

    # 2. Differential brightening relative to 2.1" neighbor NB1 (DES r=23.104, z=23.270) & DES host (r=22.997, z=22.406)
    f62 = float(phot[0]["kron_abmag"]); nb1_62 = float(phot[0]["nb1_2p1arcsec_abmag"])
    f87 = float(phot[1]["kron_abmag"]); nb1_87 = float(phot[1]["nb1_2p1arcsec_abmag"])
    dm_r_diff = (f62 - nb1_62) - (22.997 - 23.104)
    dm_z_diff = (f87 - nb1_87) - (22.406 - 23.270)
    dm_r_zp = float(phot[0]["des_zp_cal_abmag"]) - 22.997
    dm_z_zp = float(phot[1]["des_zp_cal_abmag"]) - 22.406
    print(f"Differential brightening vs 2.1\" static neighbor NB1: d_r = {dm_r_diff:+.2f} mag, d_z = {dm_z_diff:+.2f} mag")
    print(f"Field-star ZP-calibrated brightening vs DES DR2 host: d_r = {dm_r_zp:+.2f} mag, d_z = {dm_z_zp:+.2f} mag")

    # 3. 7-band power-law continuum slope F_nu ~ nu^alpha
    lams = np.array([float(r["lambda_um"]) for r in phot])
    mags = np.array([float(r["kron_abmag"]) for r in phot])
    fnu_ujy = 3631.0 * 10**(-0.4 * mags) * 1e6
    beta, _ = np.polyfit(np.log10(lams), np.log10(fnu_ujy), 1)
    print(f"7-band continuum: F_nu = {[round(x,2) for x in fnu_ujy]} uJy | power-law alpha_nu = {-beta:+.2f}")

    # 4. Raw ASDF shifted-sky null controls
    z_min = min(v["z_null"] for v in nulls.values())
    z_max = max(v["z_null"] for v in nulls.values())
    n_nan = sum(v["n_nan"] for v in nulls.values())
    n_exc = sum(v["n_gt"] for v in nulls.values())
    print(f"Raw ASDF null controls across 7 bands: z = {z_min:.1f}..{z_max:.1f} sigma | total NaNs = {n_nan} | exceedances = {n_exc}")

if __name__ == "__main__":
    main()
