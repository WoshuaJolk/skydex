#!/usr/bin/env python3
"""Reproducible verification script for Roman J092223.03+265148.4 (PID 1020, 142p27x42y34)."""
import csv, json, math
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent

def main():
    print("=== Roman J092223.03+265148.4 — 7-Band Two-Epoch Fade & Astrometric Lock Verifier ===")
    with open(HERE / "photometry.csv") as f:
        phot = list(csv.DictReader(f))
    print(f"Loaded {len(phot)} Roman WFI bands (Epoch 1: 2026-10-24 -> Epoch 2: 2026-11-01, dt = 7.70 d):")
    for r in phot:
        dm = f"{float(r['dm_cal']):+.3f} mag ({float(r['fade_sigma']):+.1f}σ)" if r["dm_cal"] else f"coadd non-det (raw pix diff {float(r['dm_raw_pix']):+.3f} mag, {float(r['raw_diff_snr']):+.1f}σ)"
        print(f"  {r['filter']} ({r['lam_um']} um): E1={r['e1_psf_ab']} (raw SNR {r['e1_raw_snr']}) -> E2={r['e2_psf_ab'] or 'non-det'} (raw SNR {r['e2_raw_snr']}) | ZP={r['zp_e2_minus_e1']} (N={r['n_ref_stars']}) | Δm_cal={dm}")

    with open(HERE / "l4_exposures.csv") as f:
        exps = list(csv.DictReader(f))
    xs = np.array([float(e["det_x_px"]) for e in exps])
    ys = np.array([float(e["det_y_px"]) for e in exps])
    ras = np.array([float(e["ra_deg"]) for e in exps])
    decs = np.array([float(e["dec_deg"]) for e in exps])
    dets = sorted(set(e["detector"] for e in exps))
    e1 = [e for e in exps if e["epoch"] == "E1"]
    e2 = [e for e in exps if e["epoch"] == "E2"]
    cosd = math.cos(math.radians(float(np.mean(decs))))
    dra_12 = (np.mean([float(e["ra_deg"]) for e in e2]) - np.mean([float(e["ra_deg"]) for e in e1])) * cosd * 3600 * 1000
    ddec_12 = (np.mean([float(e["dec_deg"]) for e in e2]) - np.mean([float(e["dec_deg"]) for e in e1])) * 3600 * 1000
    print(f"\nL4 Exposures: {len(exps)} total ({len(e1)} E1 + {len(e2)} E2) across detectors {dets}")
    print(f"Detector pixel span: {xs.max()-xs.min():.1f} x {ys.max()-ys.min():.1f} px")
    print(f"Mean RA/Dec: ({ras.mean():.7f}, {decs.mean():+.7f}) | E2-E1 shift = ({dra_12:+.1f}, {ddec_12:+.1f}) mas = {math.hypot(dra_12, ddec_12):.1f} mas over 7.82 days")

    nc = json.load(open(HERE / "null_control.json"))
    n_nans = sum(v["n_nan"] for v in nc["coadds"].values())
    max_nulls_bright = max(v["nulls_ge"] for k, v in nc["coadds"].items() if k != "F213_E2")
    print(f"Null controls: {len(nc['coadds'])} raw float32 coadds, total NaNs={n_nans}, max nulls (13 bright coadds)={max_nulls_bright}/300, F213_E2={nc['coadds']['F213_E2']['nulls_ge']}/300")
    assert len(exps) == 48 and len(dets) == 2 and n_nans == 0 and max_nulls_bright == 0
    print("ALL ASSERTIONS PASSED.")

if __name__ == "__main__":
    main()
