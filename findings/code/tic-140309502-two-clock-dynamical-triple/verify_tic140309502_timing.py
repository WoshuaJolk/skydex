#!/usr/bin/env python3
"""Standalone offline verifier for TIC 140309502 two-clock hierarchical triple timing."""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
AU_MIN = 499.004784 / 60.0
YR_DAYS = 365.25


def kepler_outer(t: np.ndarray, p_out: float, tp_btjd: float, e_out: float, w_deg: float) -> tuple[np.ndarray, np.ndarray]:
    w_rad = math.radians(w_deg)
    M = 2.0 * np.pi * (((t - tp_btjd) / p_out) % 1.0)
    E = M + e_out * np.sin(M)
    for _ in range(15):
        E -= (E - e_out * np.sin(E) - M) / (1.0 - e_out * np.cos(E))
    nu = 2.0 * np.arctan2(
        np.sqrt(1.0 + e_out) * np.sin(E / 2.0),
        np.sqrt(1.0 - e_out) * np.cos(E / 2.0),
    )
    roe = (1.0 - e_out * np.cos(E)) * np.sin(nu + w_rad)
    dnu = np.mod(nu - M + np.pi, 2.0 * np.pi) - np.pi
    dyn = dnu + e_out * np.sin(nu)
    return roe, dyn


def load_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main() -> None:
    meta = json.loads((HERE / "gaia_dr4_and_model_summary.json").read_text(encoding="utf-8"))
    g = meta["gaia_dr4"]

    # 1. Verify eclipse timing model on attached 44 eclipses
    erows = load_csv(HERE / "eclipse_times.csv")
    sec = np.array([int(r["sector"]) for r in erows])
    n_idx = np.array([int(r["half_cycle_n"]) for r in erows])
    par = np.array([int(r["parity_odd"]) for r in erows], dtype=float)
    tc = np.array([float(r["tc_btjd"]) for r in erows])
    sig_d = np.array([float(r["err_min"]) for r in erows]) / 1440.0

    roe_e, dyn_e = kepler_outer(tc, g["period_d"], g["t_periastron_btjd"], g["eccentricity"], g["arg_periastron_deg"])
    X0 = np.column_stack([np.ones_like(tc), n_idx / 2.0, par])
    X1 = np.column_stack([np.ones_like(tc), n_idx / 2.0, par, roe_e])
    X2 = np.column_stack([np.ones_like(tc), n_idx / 2.0, par, roe_e, dyn_e])

    def wls(X: np.ndarray, mask: np.ndarray | None = None):
        m = np.ones(len(tc), dtype=bool) if mask is None else mask
        W = X[m] / sig_d[m, None]
        y = tc[m] / sig_d[m]
        c = np.linalg.lstsq(W, y, rcond=None)[0]
        r_min = (tc[m] - X[m] @ c) * 1440.0
        chi2 = float(np.sum(((tc[m] - X[m] @ c) / sig_d[m]) ** 2))
        cov = np.linalg.inv(W.T @ W)
        sc = math.sqrt(max(1.0, chi2 / max(1, m.sum() - X.shape[1])))
        se = np.sqrt(np.diag(cov)) * sc
        bic_g = m.sum() * math.log(float(np.mean(r_min ** 2))) + X.shape[1] * math.log(m.sum())
        return c, se, chi2, float(np.sqrt(np.mean(r_min ** 2))), bic_g

    c0, _, chi2_0, rms_0, bic_0 = wls(X0)
    c1, _, chi2_1, rms_1, bic_1 = wls(X1)
    c2, se2, chi2_2, rms_2, bic_2 = wls(X2)

    # Retrospective S110-111 holdout
    tr = sec < 100
    c0_tr, *_ = wls(X0, tr)
    c2_tr, *_ = wls(X2, tr)
    ho_lin_mae = float(np.mean(np.abs((tc[~tr] - X0[~tr] @ c0_tr) * 1440.0)))
    ho_mod_mae = float(np.mean(np.abs((tc[~tr] - X2[~tr] @ c2_tr) * 1440.0)))

    # 2. Verify 10-sector antiphase 7.14 c/d pulsation clock and 5-epoch correlation
    prows = load_csv(HERE / "pulsation_phases.csv")
    p_sec = np.array([int(r["sector"]) for r in prows])
    p_t = np.array([float(r["t_btjd"]) for r in prows])
    p_delay = np.array([float(r["delay_min"]) for r in prows])
    p_amp = np.array([float(r["amp_7p14_ppm"]) for r in prows])

    roe_p, _ = kepler_outer(p_t, g["period_d"], g["t_periastron_btjd"], g["eccentricity"], g["arg_periastron_deg"])
    Xp = np.column_stack([np.ones_like(p_t), (p_t - 3000.0) / 1000.0, roe_p])
    cp = np.linalg.lstsq(Xp, p_delay, rcond=None)[0]
    K_puls_fit = float(cp[2])

    # Model-free 5-epoch correlation between detrended eclipse O-C and 7.14 c/d delay
    oc0_min = (tc - X0 @ c0) * 1440.0
    epochs = [(8, 9), (34, 35), (61, 62), (88, 89), (110, 111)]
    ep_e = np.array([float(np.mean(oc0_min[np.isin(sec, ep)])) for ep in epochs])
    ep_p = np.array([float(np.mean(p_delay[np.isin(p_sec, ep)])) for ep in epochs])
    r_5ep = float(np.corrcoef(ep_e, ep_p)[0, 1])

    # 3. Conditional dynamical masses from reported amplitudes and fixed Gaia DR4 outer geometry
    et = meta["eclipse_timing"]
    pt = meta["pulsation_timing_7p14_cd"]
    sin_i = math.sin(math.radians(g["inclination_deg"]))
    K_eb = et["A_LTTE_min"]
    K_p = pt["K_puls_min"]
    a_au = (K_eb + K_p) / (AU_MIN * sin_i)
    m_tot = (a_au ** 3) / ((g["period_d"] / YR_DAYS) ** 2)
    m_puls = m_tot * K_eb / (K_eb + K_p)
    m_eb = m_tot * K_p / (K_eb + K_p)

    print("TIC 140309502 / TYC 7674-01413-1 / Gaia DR4 5522771525362039680")
    print(f"Eclipses loaded: {len(tc)} across {len(set(sec.tolist()))} sectors")
    print(f"  Linear:      P={c0[1]:.8f} d, chi2={chi2_0:.2f}, rms={rms_0:.2f} min")
    print(f"  LTTE only:   P={c1[1]:.8f} d, chi2={chi2_1:.2f}, rms={rms_1:.2f} min")
    print(
        f"  LTTE + dyn:  P={c2[1]:.8f} d, chi2={chi2_2:.2f}, rms={rms_2:.2f} min, "
        f"A_LTTE={-c2[3]*1440:.2f}+/-{se2[3]*1440:.2f} min, A_dyn={c2[4]*1440:.2f}+/-{se2[4]*1440:.2f} min"
    )
    print(f"  Gaussian BIC improvement: +{bic_0 - bic_2:.1f} vs linear, +{bic_1 - bic_2:.1f} vs LTTE-only")
    print(f"  Retrospective S110-111 holdout MAE (attached table): {ho_mod_mae:.2f} min vs {ho_lin_mae:.2f} min linear")
    print(f"Pulsation (7.14 c/d, 10 sectors): K_puls={K_puls_fit:.2f} min, amp median={np.median(p_amp):.0f} ppm (rel std {np.std(p_amp)/np.mean(p_amp)*100:.1f}%)")
    print(f"Model-free 5-epoch Pearson r(eclipse, pulsation) = {r_5ep:.3f}")
    print(f"Conditional dynamical masses (at A_LTTE={K_eb:.2f}, K_puls={K_p:.2f} min, fixed Gaia DR4 outer orbit):")
    print(f"  a_out = {a_au:.3f} AU, M_tot = {m_tot:.2f} M_sun -> m_pulsator = {m_puls:.2f} M_sun, m_EB = {m_eb:.2f} M_sun")
    print(f"  vs Gaia DR4 nss_masses: {g['nss_masses_m1_Msun']:.3f} + {g['nss_masses_m2_Msun']:.3f} M_sun (dark-secondary assumption)")


if __name__ == "__main__":
    main()
