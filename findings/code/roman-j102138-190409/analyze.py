#!/usr/bin/env python3
"""Reproducible 7-band Planck blackbody fit, L4 dither-span & astrometric motion verifier
for Roman J102138.59+190408.6 (NASA Roman WFI PID 1020, skycell 156p18x55y66)."""
import csv, json
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent

def planck_ab(lam_um: np.ndarray, T: float, c_off: float) -> np.ndarray:
    x = np.clip(14387.7688 / (lam_um * T), 1e-4, 500.0)
    f_nu = (lam_um ** -3.0) / np.expm1(x)
    return -2.5 * np.log10(f_nu) + c_off

def main() -> None:
    rows = list(csv.DictReader((HERE / "photometry.csv").open()))
    lams = np.array([float(r["lambda_um"]) for r in rows])
    mags = np.array([float(r["dered_abmag"]) for r in rows])
    errs = np.array([max(float(r["psf_merr"]), 0.02) for r in rows])
    ts = np.linspace(4000.0, 25000.0, 4201)
    best_chi2, best_T, best_c = 1e99, 10000.0, 20.0
    w = 1.0 / (errs ** 2)
    for T in ts:
        base = planck_ab(lams, T, 0.0)
        c = float(np.sum(w * (mags - base)) / np.sum(w))
        chi2 = float(np.sum(w * ((mags - (base + c)) ** 2)))
        if chi2 < best_chi2:
            best_chi2, best_T, best_c = chi2, float(T), c
    pred = planck_ab(lams, best_T, best_c)
    rms = float(np.sqrt(np.mean((mags - pred) ** 2)))
    print(f"7-band MW-dereddened Planck BB: T_obs = {best_T:.0f} K | RMS = {rms:.4f} mag")
    for r, m0, mp in zip(rows, mags, pred):
        print(f"  {r['filter']} ({r['lambda_um']} um): dered={m0:.3f} vs BB={mp:.3f} (resid={m0-mp:+.3f}) | raw_SNR={r['raw_asdf_snr']} | null={r['null_exceed']}/{r['null_total']}")
    exps = list(csv.DictReader((HERE / "l4_exposures.csv").open()))
    dx = [float(e["det_x"]) for e in exps]
    dy = [float(e["det_y"]) for e in exps]
    dra = [float(e["dra_mas"]) for e in exps]
    ddec = [float(e["ddec_mas"]) for e in exps]
    print(f"L4 Exposures: {len(exps)} on wfi15 | DET_X span={max(dx)-min(dx):.1f} px | DET_Y span={max(dy)-min(dy):.1f} px | RMS dRA={np.std(dra):.1f} mas, dDec={np.std(ddec):.1f} mas")
    nc = json.loads((HERE / "null_control.json").read_text())
    m = nc["motion_2p93hr"]
    print(f"2.93 h astrometric lock (elong={m['solar_elong_deg']} deg): dRA/dt={m['dra_mas_hr']:+.2f}+/-{m['dra_err']:.2f}, dDec/dt={m['ddec_mas_hr']:+.2f}+/-{m['ddec_err']:.2f} mas/hr (total {m['total_mas_hr']:.2f} mas/hr)")

if __name__ == "__main__":
    main()
