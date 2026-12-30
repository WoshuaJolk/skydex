#!/usr/bin/env python3
"""Recompute three-visit out-of-sample confirmation and negative-control rates
for the 42 faint eclipsing binary candidates on Roman WFI13 and WFI04.

Needs numpy and pandas. Reads targets.csv, three_visit_photometry.csv, and
quiet_controls.csv in this directory. For each of the 42 targets:
  1. Fits a 6-harmonic template to Nov 29-30 (Program 1018) and scores Nov 17
     (+13 deg roll, 12.1 days earlier) out-of-sample with a single offset.
  2. Fits a joint 6-harmonic template to Program 1018 (Nov 29-30 + Nov 17) and
     scores Program 1006 F146 (Nov 9-10, 20.5 days earlier, -25 deg roll,
     different/rotated WFI detectors) out-of-sample with a single offset.
  3. Reports the quiet-star negative-control false-positive rates across 453
     Nov 17 and 518 Program 1006 F146 ordinary stars in the same two fields.
"""
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
targets = pd.read_csv(HERE / "targets.csv")
phot = pd.read_csv(HERE / "three_visit_photometry.csv")
controls = pd.read_csv(HERE / "quiet_controls.csv")


def design(t: np.ndarray, period: float, nharm: int = 6) -> np.ndarray:
    ph = (t / period) % 1.0
    cols = [np.ones_like(ph)]
    for k in range(1, nharm + 1):
        cols.append(np.cos(2.0 * np.pi * k * ph))
        cols.append(np.sin(2.0 * np.pi * k * ph))
    return np.column_stack(cols)


def fit_template(t: np.ndarray, y: np.ndarray, e: np.ndarray, period: float, nharm: int = 6) -> np.ndarray:
    X = design(t, period, nharm)
    w = 1.0 / np.clip(e, 0.3, None) ** 2
    XtW = X.T * w
    return np.linalg.lstsq(XtW @ X + 1e-9 * np.eye(X.shape[1]), XtW @ y, rcond=None)[0]


def score_out_of_sample(t: np.ndarray, y: np.ndarray, e: np.ndarray, period: float, beta: np.ndarray) -> tuple[float, float]:
    pred = design(t, period, (len(beta) - 1) // 2) @ beta
    w = 1.0 / np.clip(e, 0.3, None) ** 2
    mu = float(np.sum(w * y) / np.sum(w))
    off = float(np.sum(w * (y - pred)) / np.sum(w))
    chi2_const = float(np.sum(w * (y - mu) ** 2))
    chi2_mod = float(np.sum(w * (y - (pred + off)) ** 2))
    r = float(np.corrcoef(y, pred)[0, 1]) if (np.std(y) > 1e-9 and np.std(pred) > 1e-9) else 0.0
    return r, chi2_const - chi2_mod


print(f"{'designation':26} {'SCA':5} {'F146':>5} {'P (d)':>9} {'r17':>6} {'dchi17':>7} {'n09':>3} {'r09':>6} {'dchi09':>7} {'P1006 SCAs'}")
n_pass = 0
for _, row in targets.iterrows():
    sid = int(row["source_id"])
    P = float(row["period_d"])
    g = phot[phot["source_id"] == sid]
    g29 = g[g["visit"] == "Nov29_P1018"]
    g17 = g[g["visit"] == "Nov17_P1018"]
    g09 = g[g["visit"] == "Nov09_P1006"]

    b29 = fit_template(g29["t_bary"].to_numpy(), g29["rel_flux_pct"].to_numpy(), g29["rel_err_pct"].to_numpy(), P)
    r17, dc17 = score_out_of_sample(g17["t_bary"].to_numpy(), g17["rel_flux_pct"].to_numpy(), g17["rel_err_pct"].to_numpy(), P, b29)

    g12 = pd.concat([g29, g17], ignore_index=True)
    b12 = fit_template(g12["t_bary"].to_numpy(), g12["rel_flux_pct"].to_numpy(), g12["rel_err_pct"].to_numpy(), P)
    r09, dc09 = score_out_of_sample(g09["t_bary"].to_numpy(), g09["rel_flux_pct"].to_numpy(), g09["rel_err_pct"].to_numpy(), P, b12)

    if r17 >= 0.85 and dc17 >= 75.0 and r09 >= 0.75 and dc09 >= 28.0:
        n_pass += 1
    scas = ",".join(sorted(g09["detector"].unique()))
    print(f"{row['designation']:26} {row['discovery_sca']:5} {row['F146_ab']:5.2f} {P:9.6f} {r17:6.3f} {dc17:7.1f} {len(g09):3d} {r09:6.3f} {dc09:7.1f} {scas}")

p1006_c = controls[controls["visit"] == "Nov09_P1006_F146"]
nov17_c = controls[controls["visit"] == "Nov17_P1018_F146"]
fp09 = int(((p1006_c["metric_corr"] >= 0.75) & (p1006_c["dchi2_template"] >= 28.0)).sum())
fp09_dchi = int((p1006_c["dchi2_template"] >= 28.0).sum())
fp17 = int(((nov17_c["metric_corr"] >= 0.85) & (nov17_c["dchi2_template"] >= 75.0)).sum())
fp17_dchi = int((nov17_c["dchi2_template"] >= 20.0).sum())
print(f"\nTargets passing 3-visit verification: {n_pass} / {len(targets)}")
print(f"Program 1006 F146 quiet controls: {fp09} / {len(p1006_c)} pass r>=0.75 & dchi2>=28 ({fp09_dchi} / {len(p1006_c)} pass dchi2>=28 alone; median MAD {p1006_c['mad_pct'].median():.2f}%, max dchi2 {p1006_c['dchi2_template'].max():.2f})")
print(f"Nov 17 P1018 F146 quiet controls: {fp17} / {len(nov17_c)} pass r>=0.85 & dchi2>=75 ({fp17_dchi} / {len(nov17_c)} pass dchi2>=20 alone; median MAD {nov17_c['mad_pct'].median():.2f}%, max dchi2 {nov17_c['dchi2_template'].max():.2f})")
