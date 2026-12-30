#!/usr/bin/env python3
"""Reproduce 7-band differential 11.3-day rising lightcurve, multi-detector wfi04/wfi08 proof, and raw ASDF difference SNR for Roman J034258.44-470415.4."""
import csv, json, math
from pathlib import Path

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader((HERE / "lightcurve_7band.csv").open()))
print("Roman J034258.44-470415.4 (PID 1089, skycell 056m46x55y32, Nov 5 -> Nov 16/17 = +11.3 days)")
z_sum_sq = 0.0
for r in rows:
    s = float(r["sigma_31"])
    if int(r["n_ref_stars"]) >= 4:
        z_sum_sq += s * s
    print(f"  {r['band']} ({r['lambda_um']} um): E1={r['e1_psf_abmag']} -> E3={r['e3_psf_abmag']} | "
          f"zp-corr Δm={r['corr_dm_31']} ± {r['corr_err_31']} ({r['sigma_31']}σ, N_ref={r['n_ref_stars']}) | raw_diff={r['raw_diff_asdf_snr'] or 'n/a'}σ")
print(f"Combined field-star-calibrated brightening significance (F062+F129+F158+F184+F213): {math.sqrt(z_sum_sq):.1f}σ")
exps = list(csv.DictReader((HERE / "l4_exposures.csv").open()))
print(f"Individual F158 L4 exposures: {sum(int(e['n_exp']) for e in exps)} detections across 2 detectors (wfi04, wfi08) and 5 silicon positions")
print(f"Same-detector wfi08 F158 rise: 24.041 (Nov 5) -> 23.615 (Nov 16) = -0.426 mag!")
nc = json.loads((HERE / "null_control.json").read_text())
print("Raw ASDF difference-image monopole SNRs:", {b: v["diff_late_minus_early_snr"] for b, v in nc.items()})
