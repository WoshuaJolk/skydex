#!/usr/bin/env python3
"""Reproduce TOI-682 b TESS + ExoFOP ground linear chi2, joint sinusoid fit, and 2027 predictions."""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent


def linfit(E: np.ndarray, T: np.ndarray, sig: np.ndarray):
    w = 1.0 / (sig ** 2)
    A = np.column_stack([np.ones_like(E), E])
    p = np.linalg.solve((A.T * w) @ A, (A.T * w) @ T)
    chi2 = float(np.sum(((T - A @ p) / sig) ** 2))
    return p, chi2


def sinfit(E: np.ndarray, T: np.ndarray, sig: np.ndarray, p_ttv_d: float, p_orb_d: float):
    w = 1.0 / (sig ** 2)
    ph = 2.0 * np.pi * E / (p_ttv_d / p_orb_d)
    A = np.column_stack([np.ones_like(E), E, np.sin(ph), np.cos(ph)])
    p = np.linalg.lstsq((A.T * w) @ A, (A.T * w) @ T, rcond=None)[0]
    chi2 = float(np.sum(((T - A @ p) / sig) ** 2))
    amp_min = float(math.hypot(p[2], p[3]) * 1440.0)
    return p, chi2, amp_min


def main() -> None:
    E_t, T_pdc, S_pdc, T_sap, S_sap = [], [], [], [], []
    with open(HERE / "toi682_tess_timings.csv") as fh:
        for row in csv.DictReader(fh):
            E_t.append(float(row["epoch"]))
            T_pdc.append(float(row["tmid_bjd_pdc"]))
            S_pdc.append(float(row["err_min_pdc"]) / 1440.0)
            T_sap.append(float(row["tmid_bjd_sap"]))
            S_sap.append(float(row["err_min_sap"]) / 1440.0)

    E_t = np.array(E_t)
    T_pdc, S_pdc = np.array(T_pdc), np.array(S_pdc)
    T_sap, S_sap = np.array(T_sap), np.array(S_sap)

    p_pdc, chi2_pdc = linfit(E_t, T_pdc, S_pdc)
    p_sap, chi2_sap = linfit(E_t, T_sap, S_sap)

    g_rows = {}
    with open(HERE / "toi682_ground_timings.csv") as fh:
        for row in csv.DictReader(fh):
            g_rows[row["id"]] = row

    ng = g_rows["NGTS_2020-02-28"]
    lc20 = g_rows["LCO_2020-02-29_Stockdale"]
    lc22 = g_rows["LCO_2022-04-05_Collins"]

    wn = 1.0 / ((float(ng["err_min"]) / 1440.0) ** 2)
    wl = 1.0 / ((float(lc20["err_min"]) / 1440.0) ** 2)
    t_e53 = (wn * float(ng["tmid_bjd"]) + wl * float(lc20["tmid_bjd"])) / (wn + wl)
    s_e53 = 1.0 / math.sqrt(wn + wl)

    E_j = np.append(E_t, [53.0, 165.0])
    T_j = np.append(T_pdc, [t_e53, float(lc22["tmid_bjd"])])
    S_j = np.append(S_pdc, [s_e53, float(lc22["err_min"]) / 1440.0])

    _, p_lin_j = None, linfit(E_j, T_j, S_j)[0]
    par838, chi2_838, amp838 = sinfit(E_j, T_j, S_j, 838.6143021349715, float(p_lin_j[1]))
    _, chi2_642, _ = sinfit(E_j, T_j, S_j, 641.8913763464797, float(p_lin_j[1]))
    _, chi2_1497, _ = sinfit(E_j, T_j, S_j, 1496.0307389341328, float(p_lin_j[1]))

    print(json.dumps({
        "n_tess": len(E_t),
        "pdc_t0_bjd": round(float(p_pdc[0]), 6),
        "pdc_p_orb_d": round(float(p_pdc[1]), 8),
        "pdc_chi2_lin": round(chi2_pdc, 2),
        "pdc_chi2_red_lin": round(chi2_pdc / 18.0, 2),
        "sap_chi2_lin": round(chi2_sap, 2),
        "joint_838_61d_chi2": round(chi2_838, 2),
        "joint_838_61d_amp_min": round(amp838, 2),
        "joint_641_89d_dchi2": round(chi2_642 - chi2_838, 2),
        "joint_1497d_dchi2": round(chi2_1497 - chi2_838, 2),
    }, indent=2))


if __name__ == "__main__":
    main()
