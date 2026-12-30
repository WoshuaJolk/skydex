#!/usr/bin/env python3
"""Reproducible verifier for Roman J210332.80-071708.2 (PID 1020, 315m06x38y31)."""
import csv, json, math
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent

def main():
    with open(HERE / "photometry.csv") as f: phot = list(csv.DictReader(f))
    with open(HERE / "l4_exposures.csv") as f: exps = list(csv.DictReader(f))
    nc = json.load(open(HERE / "null_control.json"))
    print(f"Roman J210332.80-071708.2: {len(phot)} WFI bands, {len(exps)} wfi16 visits")
    for r in phot:
        print(f"  {r['filter']}: psf={r['psf_ab']}±{r['psf_err']} (dered={r['dered_ab']}) raw_SNR={r['raw_asdf_snr']} NaNs={r['n_nan']} nulls={r['nulls_ge_300']}/300")
    xs = np.array([float(e["det_x_px"]) for e in exps]); ys = np.array([float(e["det_y_px"]) for e in exps])
    ras = np.array([float(e["ra_deg"]) for e in exps]); decs = np.array([float(e["dec_deg"]) for e in exps])
    cosd = math.cos(math.radians(float(decs.mean())))
    print(f"Detector walk: {xs.max()-xs.min():.2f} x {ys.max()-ys.min():.2f} px | Sky span: {(ras.max()-ras.min())*cosd*3600000:.1f} x {(decs.max()-decs.min())*3600000:.1f} mas")
    assert len(phot) == 7 and len(exps) == 7
    assert all(v["n_nan"] == 0 and v["nulls_ge"] == 0 for v in nc["coadds"].values())
    print("ALL ASSERTIONS PASSED.")

if __name__ == "__main__":
    main()
