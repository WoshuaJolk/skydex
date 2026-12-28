#!/usr/bin/env python3
"""Standalone reproducible analysis for WFI05-27990 and WFI16-36294.

Reproduces all multi-epoch (Roman Programs 1006 + 1018) double-mode radial
pulsation solutions, chromatic amplitude & optical-to-NIR phase-lag fits,
combination-frequency tests, 2P binary-hypothesis rejections, and per-filter
amplitude/phase spectra directly from the bundled CSV tables.

Run offline:
    python3 -I findings/code/roman-lmc-double-mode-dsct-2/analyze.py
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares

HERE = Path(__file__).resolve().parent
LC_CSV = HERE / "lightcurves_p1006_p1018.csv"
SED_CSV = HERE / "multiband_sed_p1006.csv"
MEAS_JSON = HERE / "measurements.json"

FILT_ORDER = ["F062", "F087", "F106", "F129", "F146", "F158", "F184", "F213"]
FILT_LAM = {
    "F062": 0.620,
    "F087": 0.869,
    "F106": 1.060,
    "F129": 1.293,
    "F146": 1.464,
    "F158": 1.577,
    "F184": 1.842,
    "F213": 2.125,
}
INIT_GUESS = {
    "WFI05-27990": (1.584, 1.238),
    "WFI16-36294": (2.015, 1.588),
}


def load_lightcurves(path: Path) -> dict[str, dict[str, np.ndarray]]:
    grouped: dict[str, list[dict[str, str]]] = {}
    with path.open("r", encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            grouped.setdefault(row["target"], []).append(row)
    out: dict[str, dict[str, np.ndarray]] = {}
    for target, rows in grouped.items():
        rows.sort(key=lambda r: float(r["bjd_tdb"]))
        out[target] = {
            "pid": np.array([int(r["pid"]) for r in rows], dtype=int),
            "flt": np.array([r["filter"] for r in rows], dtype=object),
            "lam": np.array([float(r["lambda_um"]) for r in rows], dtype=float),
            "bjd": np.array([float(r["bjd_tdb"]) for r in rows], dtype=float),
            "dmag": np.array([float(r["dmag_aper02"]) for r in rows], dtype=float),
            "err": np.array([float(r["err_aper02"]) for r in rows], dtype=float),
            "mag_psf": np.array([float(r["mag_psf"]) if r["mag_psf"] else np.nan for r in rows], dtype=float),
            "mag_aper": np.array([float(r["mag_aper02"]) for r in rows], dtype=float),
        }
    return out


def load_sed(path: Path) -> dict[str, list[dict[str, float | str | int]]]:
    out: dict[str, list[dict[str, float | str | int]]] = {}
    with path.open("r", encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            out.setdefault(row["target"], []).append(
                {
                    "filter": row["filter"],
                    "lambda_um": float(row["lambda_um"]),
                    "n_exp": int(row["n_exp"]),
                    "mag_psf_med": float(row["mag_psf_med"]),
                    "err_psf_emp": float(row["err_psf_emp"]),
                    "mag_aper02_med": float(row["mag_aper02_med"]),
                    "err_aper02_emp": float(row["err_aper02_emp"]),
                    "n_comp_stars": int(row["n_comp_stars"]),
                }
            )
    return out


def build_design(
    t_hr: np.ndarray,
    pid: np.ndarray,
    flt: np.ndarray,
    lam: np.ndarray,
    freqs: list[float],
    alpha: float = 1.0,
    bphi: float = 0.0,
    coherent: bool = False,
    harmonic_idx: set[int] | None = None,
) -> tuple[np.ndarray, int]:
    """Design matrix with per-(pid, filter) zero-point offsets and chromatic Fourier terms."""
    groups = sorted({(int(p), str(f)) for p, f in zip(pid, flt)})
    cols = [((pid == p) & (flt == f)).astype(float) for p, f in groups]
    n_off = len(cols)
    scale = (lam / 1.464) ** (-alpha)
    lnl = np.log(lam / 1.464)
    dphi = bphi * lnl
    h_idx = harmonic_idx or set()

    masks = [np.ones_like(t_hr)] if coherent else [(pid == p).astype(float) for p in sorted(set(pid.tolist()))]
    for mask in masks:
        for idx, f_cph in enumerate(freqs):
            lag = dphi * (2.0 if idx in h_idx else 1.0)
            phase = 2.0 * np.pi * f_cph * t_hr + lag
            cols.append(mask * scale * np.cos(phase))
            cols.append(mask * scale * np.sin(phase))
    return np.column_stack(cols), n_off


def solve_linear(
    t_hr: np.ndarray,
    y: np.ndarray,
    err: np.ndarray,
    pid: np.ndarray,
    flt: np.ndarray,
    lam: np.ndarray,
    freqs: list[float],
    alpha: float = 1.0,
    bphi: float = 0.0,
    coherent: bool = False,
    harmonic_idx: set[int] | None = None,
) -> tuple[np.ndarray, np.ndarray, float, int]:
    X, n_off = build_design(t_hr, pid, flt, lam, freqs, alpha=alpha, bphi=bphi, coherent=coherent, harmonic_idx=harmonic_idx)
    w = 1.0 / err
    beta = np.linalg.lstsq(X * w[:, None], y * w, rcond=None)[0]
    res_w = (y - X @ beta) * w
    chi2 = float(np.sum(res_w**2))
    return beta, res_w, chi2, n_off


def analyze_target(name: str, data: dict[str, np.ndarray]) -> dict:
    bjd = data["bjd"]
    t_hr = (bjd - bjd.min()) * 24.0
    pid = data["pid"]
    flt = data["flt"]
    lam = data["lam"]
    y = data["dmag"]
    err = data["err"]

    p0_init, p1_init = INIT_GUESS[name]
    f0_init, f1_init = 1.0 / p0_init, 1.0 / p1_init

    # Soft 5-MAD residual clip against initial 2-mode model (removes occasional cosmic/edge outliers)
    _, r0, _, _ = solve_linear(t_hr, y, err, pid, flt, lam, [f0_init, 2 * f0_init, 3 * f0_init, f1_init], alpha=1.0)
    med_r = float(np.median(r0))
    mad_r = 1.4826 * float(np.median(np.abs(r0 - med_r)))
    good = np.abs(r0 - med_r) < 5.0 * mad_r
    n_clip = int((~good).sum())

    t_g, y_g, e_g, p_g, fl_g, l_g = t_hr[good], y[good], err[good], pid[good], flt[good], lam[good]
    n_tot = int(good.sum())
    n_1006 = int((p_g == 1006).sum())
    n_1018 = int((p_g == 1018).sum())

    # 1. Constant-flux baseline and single-mode (f0, 2f0, 3f0) null
    _, _, chi2_const, n_off = solve_linear(t_g, y_g, e_g, p_g, fl_g, l_g, [])

    def res_1mode(x: np.ndarray) -> np.ndarray:
        f0 = x[0]
        return solve_linear(t_g, y_g, e_g, p_g, fl_g, l_g, [f0, 2 * f0, 3 * f0], alpha=1.0, coherent=False)[1]

    r_1m = least_squares(res_1mode, [f0_init], x_scale=1e-3)
    chi2_1m = float(np.sum(r_1m.fun**2))

    # 2. Per-epoch 2-mode fit WITHOUT wavelength phase lag (f0, f1, 2f0, f0+f1, f1-f0)
    def res_2m_nolag(x: np.ndarray) -> np.ndarray:
        f0, f1, alpha = x
        return solve_linear(t_g, y_g, e_g, p_g, fl_g, l_g, [f0, f1, 2 * f0, f0 + f1, f1 - f0], alpha=alpha, bphi=0.0, coherent=False)[1]

    r_nl = least_squares(res_2m_nolag, [f0_init, f1_init, 1.0], bounds=([0.3, 0.3, 0.2], [1.5, 1.5, 2.5]))
    chi2_nl = float(np.sum(r_nl.fun**2))
    npar_nl = n_off + 20 + 3
    dof_nl = n_tot - npar_nl
    red_nl = chi2_nl / dof_nl
    cov_nl = np.linalg.pinv(r_nl.jac.T @ r_nl.jac) * red_nl
    f0_nl, f1_nl, alpha_nl = r_nl.x
    ef0_nl, ef1_nl = math.sqrt(cov_nl[0, 0]), math.sqrt(cov_nl[1, 1])
    rho_nl = f0_nl / f1_nl
    erho_nl = rho_nl * math.sqrt(cov_nl[0, 0] / f0_nl**2 + cov_nl[1, 1] / f1_nl**2 - 2 * cov_nl[0, 1] / (f0_nl * f1_nl))

    # 3. Per-epoch 2-mode fit WITH optical-to-NIR chromatic phase lag phi(lam) = bphi * ln(lam/1.464)
    def res_2m_lag(x: np.ndarray) -> np.ndarray:
        f0, f1, alpha, bphi = x
        return solve_linear(
            t_g,
            y_g,
            e_g,
            p_g,
            fl_g,
            l_g,
            [f0, f1, 2 * f0, f0 + f1, f1 - f0],
            alpha=alpha,
            bphi=bphi,
            coherent=False,
            harmonic_idx={2},
        )[1]

    r_lg = least_squares(res_2m_lag, [f0_nl, f1_nl, alpha_nl, -0.35], bounds=([0.3, 0.3, 0.2, -3.0], [1.5, 1.5, 2.5, 3.0]))
    chi2_lg = float(np.sum(r_lg.fun**2))
    npar_lg = n_off + 20 + 4
    dof_lg = n_tot - npar_lg
    red_lg = chi2_lg / dof_lg
    cov_lg = np.linalg.pinv(r_lg.jac.T @ r_lg.jac) * red_lg
    f0_lg, f1_lg, alpha_lg, bphi_lg = r_lg.x
    ef0_lg, ef1_lg, ebphi_lg = math.sqrt(cov_lg[0, 0]), math.sqrt(cov_lg[1, 1]), math.sqrt(cov_lg[3, 3])
    rho_lg = f0_lg / f1_lg
    erho_lg = rho_lg * math.sqrt(cov_lg[0, 0] / f0_lg**2 + cov_lg[1, 1] / f1_lg**2 - 2 * cov_lg[0, 1] / (f0_lg * f1_lg))
    lag_deg = bphi_lg * math.log(2.125 / 0.620) * 180.0 / math.pi
    elag_deg = ebphi_lg * math.log(2.125 / 0.620) * 180.0 / math.pi

    # Noise-inflated (chi2_nu = 1) Delta BIC for 2nd mode + combinations and for phase lag
    dchi2_lag_infl = (chi2_nl - chi2_lg) / red_lg
    dbic_lag_infl = dchi2_lag_infl - math.log(n_tot)

    # 4. Multi-epoch phase-coherent alias search near incoherent solution
    best_coh = None
    for df0 in np.linspace(-0.008, 0.008, 21):
        for df1 in np.linspace(-0.012, 0.012, 21):
            r_try = least_squares(
                lambda x: solve_linear(
                    t_g,
                    y_g,
                    e_g,
                    p_g,
                    fl_g,
                    l_g,
                    [x[0], x[1], 2 * x[0], x[0] + x[1], x[1] - x[0]],
                    alpha=alpha_lg,
                    bphi=bphi_lg,
                    coherent=True,
                    harmonic_idx={2},
                )[1],
                [f0_lg + df0, f1_lg + df1],
                max_nfev=8,
            )
            if best_coh is None or r_try.cost < best_coh.cost:
                best_coh = r_try
    r_coh = least_squares(
        lambda x: solve_linear(
            t_g,
            y_g,
            e_g,
            p_g,
            fl_g,
            l_g,
            [x[0], x[1], 2 * x[0], x[0] + x[1], x[1] - x[0]],
            alpha=alpha_lg,
            bphi=bphi_lg,
            coherent=True,
            harmonic_idx={2},
        )[1],
        best_coh.x,
    )
    chi2_coh = float(np.sum(r_coh.fun**2))
    f0_c, f1_c = r_coh.x
    dof_c = n_tot - (n_off + 10 + 2)
    cov_c = np.linalg.pinv(r_coh.jac.T @ r_coh.jac) * (chi2_coh / dof_c)
    ef0_c, ef1_c = math.sqrt(cov_c[0, 0]), math.sqrt(cov_c[1, 1])

    # 5. Independent epoch-only recovery (Program 1006 alone & Program 1018 alone)
    epoch_fits = {}
    for ep in [1006, 1018]:
        m = p_g == ep
        _, _, c0_ep, _ = solve_linear(t_g[m], y_g[m], e_g[m], p_g[m], fl_g[m], l_g[m], [])
        r_1e = least_squares(
            lambda x: solve_linear(t_g[m], y_g[m], e_g[m], p_g[m], fl_g[m], l_g[m], [x[0], 2 * x[0], 3 * x[0]], alpha=alpha_lg, bphi=bphi_lg if ep == 1006 else 0.0, harmonic_idx={1})[1],
            [f0_lg],
        )
        c1_ep = float(np.sum(r_1e.fun**2))
        r_2e = least_squares(
            lambda x: solve_linear(t_g[m], y_g[m], e_g[m], p_g[m], fl_g[m], l_g[m], [x[0], x[1], 2 * x[0], x[0] + x[1], x[1] - x[0]], alpha=alpha_lg, bphi=bphi_lg if ep == 1006 else 0.0, harmonic_idx={2})[1],
            [f0_lg, f1_lg],
        )
        c2_ep = float(np.sum(r_2e.fun**2))
        dof_ep = int(m.sum()) - (len(set(fl_g[m])) + 10 + 2)
        red_ep = c2_ep / dof_ep
        cov_ep = np.linalg.pinv(r_2e.jac.T @ r_2e.jac) * red_ep
        fe0, fe1 = r_2e.x
        efe0, efe1 = math.sqrt(cov_ep[0, 0]), math.sqrt(cov_ep[1, 1])
        epoch_fits[str(ep)] = {
            "n_exp": int(m.sum()),
            "span_hr": round(float(t_g[m].max() - t_g[m].min()), 2),
            "P0_hr": round(1.0 / fe0, 5),
            "eP0_hr": round(efe0 / fe0**2, 5),
            "P1_hr": round(1.0 / fe1, 5),
            "eP1_hr": round(efe1 / fe1**2, 5),
            "P1_over_P0": round(fe0 / fe1, 4),
            "chi2_const": round(c0_ep, 1),
            "chi2_1mode": round(c1_ep, 1),
            "chi2_2mode": round(c2_ep, 1),
            "dchi2_2nd_mode_infl": round((c1_ep - c2_ep) / red_ep, 1),
            "single_freq_power": round(1.0 - c1_ep / c0_ep, 4),
        }

    # 6. Combination frequency (f0+f1) test & random-frequency Monte Carlo 99% threshold
    base_comb = [f0_lg, f1_lg, 2 * f0_lg]
    _, _, chi2_no_comb, _ = solve_linear(t_g, y_g, e_g, p_g, fl_g, l_g, base_comb, alpha=alpha_lg, bphi=bphi_lg, harmonic_idx={2})
    _, _, chi2_with_comb, _ = solve_linear(t_g, y_g, e_g, p_g, fl_g, l_g, base_comb + [f0_lg + f1_lg], alpha=alpha_lg, bphi=bphi_lg, harmonic_idx={2})
    dchi2_comb_infl = (chi2_no_comb - chi2_with_comb) / red_lg
    dbic_comb_infl = dchi2_comb_infl - 4.0 * math.log(n_tot)

    rng = np.random.default_rng(42)
    rand_dchi2 = []
    for fh in rng.uniform(0.9, 2.5, 250):
        _, _, c_r, _ = solve_linear(t_g, y_g, e_g, p_g, fl_g, l_g, base_comb + [float(fh)], alpha=alpha_lg, bphi=bphi_lg, harmonic_idx={2})
        rand_dchi2.append((chi2_no_comb - c_r) / red_lg)
    rand_99 = float(np.percentile(rand_dchi2, 99))

    # 7. 2P eclipsing binary hypothesis (odd subharmonics f0/2, 3f0/2 vs f1, f0+f1)
    base_3h = [f0_lg, 2 * f0_lg, 3 * f0_lg]
    _, _, chi2_3h, _ = solve_linear(t_g, y_g, e_g, p_g, fl_g, l_g, base_3h, alpha=alpha_lg, bphi=bphi_lg, harmonic_idx={1})
    _, _, chi2_2p, _ = solve_linear(t_g, y_g, e_g, p_g, fl_g, l_g, base_3h + [0.5 * f0_lg, 1.5 * f0_lg], alpha=alpha_lg, bphi=bphi_lg, harmonic_idx={1})
    _, _, chi2_dm, _ = solve_linear(t_g, y_g, e_g, p_g, fl_g, l_g, base_3h + [f1_lg, f0_lg + f1_lg], alpha=alpha_lg, bphi=bphi_lg, harmonic_idx={1})
    dchi2_2p_infl = (chi2_3h - chi2_2p) / red_lg
    dchi2_dm_infl = (chi2_3h - chi2_dm) / red_lg
    dbic_2mode_infl = (chi2_1m - chi2_lg) / red_lg - (npar_lg - (n_off + 12 + 1)) * math.log(n_tot)

    # 8. Per-filter f0 semi-amplitude and phase in Program 1006 (removing f1, 2f0, f0+f1, f1-f0)
    beta_lg, _, _, _ = solve_linear(
        t_g, y_g, e_g, p_g, fl_g, l_g, [f0_lg, f1_lg, 2 * f0_lg, f0_lg + f1_lg, f1_lg - f0_lg], alpha=alpha_lg, bphi=bphi_lg, harmonic_idx={2}
    )
    X_full, _ = build_design(
        t_g, p_g, fl_g, l_g, [f0_lg, f1_lg, 2 * f0_lg, f0_lg + f1_lg, f1_lg - f0_lg], alpha=alpha_lg, bphi=bphi_lg, harmonic_idx={2}
    )
    # Subtract the non-f0 components for PID 1006 (columns n_off+2 .. n_off+10)
    other_1006 = X_full[:, n_off + 2 : n_off + 10] @ beta_lg[n_off + 2 : n_off + 10]
    per_filter = []
    for f_name in FILT_ORDER:
        m = (p_g == 1006) & (fl_g == f_name)
        if m.sum() < 15:
            continue
        yy = y_g[m] - other_1006[m]
        A = np.column_stack([np.ones(m.sum()), np.cos(2 * np.pi * f0_lg * t_g[m]), np.sin(2 * np.pi * f0_lg * t_g[m])])
        co = np.linalg.lstsq(A, yy, rcond=None)[0]
        rs = yy - A @ co
        cv = np.linalg.inv(A.T @ A) * float(np.var(rs, ddof=3))
        amp = float(math.hypot(co[1], co[2]))
        e_amp = float(math.sqrt(0.5 * (cv[1, 1] + cv[2, 2])))
        # Phase of minimum magnitude (maximum light): dmag = -amp * cos(2*pi*f0*t + phi_max)
        # co[1]*cos + co[2]*sin = amp*cos(theta - atan2(co[2], co[1])) -> max light at theta = atan2(co[2], co[1]) + pi
        phi_rad = float(math.atan2(-co[2], co[1]))
        per_filter.append(
            {
                "filter": f_name,
                "lambda_um": FILT_LAM[f_name],
                "n_exp": int(m.sum()),
                "semi_amp_mag": round(amp, 4),
                "err_amp_mag": round(e_amp, 4),
                "phase_rad": round(phi_rad, 3),
            }
        )

    # Unwrap per-filter phases smoothly relative to F146
    ref_phi = next(r["phase_rad"] for r in per_filter if r["filter"] == "F146")
    for r in per_filter:
        d = (r["phase_rad"] - ref_phi + math.pi) % (2 * math.pi) - math.pi
        r["dphase_vs_f146_deg"] = round(d * 180.0 / math.pi, 1)

    # 9. Waveform asymmetry (t_rise/P and R21) on Program 1018 F146
    b18 = beta_lg[n_off + 10 : n_off + 20]
    a_f0 = math.hypot(b18[0], b18[1])
    a_2f0 = math.hypot(b18[4], b18[5])
    r21 = a_2f0 / a_f0
    grid = np.linspace(0.0, 1.0, 2000, endpoint=False)
    wave = b18[0] * np.cos(2 * np.pi * grid) + b18[1] * np.sin(2 * np.pi * grid) + b18[4] * np.cos(4 * np.pi * grid) + b18[5] * np.sin(4 * np.pi * grid)
    # Brightest = minimum dmag; faintest = maximum dmag
    i_min_flux = int(np.argmax(wave))
    i_max_flux = int(np.argmin(wave))
    t_rise_frac = ((i_max_flux - i_min_flux) % len(grid)) / len(grid)

    return {
        "n_total": n_tot,
        "n_p1006": n_1006,
        "n_p1018": n_1018,
        "n_clipped": n_clip,
        "baseline_days": round(float(bjd.max() - bjd.min()), 3),
        "incoherent_no_lag": {
            "P0_hr": round(1.0 / f0_nl, 5),
            "eP0_hr": round(ef0_nl / f0_nl**2, 5),
            "P1_hr": round(1.0 / f1_nl, 5),
            "eP1_hr": round(ef1_nl / f1_nl**2, 5),
            "P1_over_P0": round(rho_nl, 4),
            "eP1_over_P0": round(erho_nl, 4),
            "alpha_amp": round(float(alpha_nl), 3),
            "chi2": round(chi2_nl, 1),
            "dof": dof_nl,
            "red_chi2": round(red_nl, 3),
        },
        "incoherent_with_phase_lag": {
            "P0_hr": round(1.0 / f0_lg, 5),
            "eP0_hr": round(ef0_lg / f0_lg**2, 5),
            "P0_day": round((1.0 / f0_lg) / 24.0, 6),
            "P1_hr": round(1.0 / f1_lg, 5),
            "eP1_hr": round(ef1_lg / f1_lg**2, 5),
            "P1_day": round((1.0 / f1_lg) / 24.0, 6),
            "P1_over_P0": round(rho_lg, 4),
            "eP1_over_P0": round(erho_lg, 4),
            "alpha_amp": round(float(alpha_lg), 3),
            "beta_phi_rad_per_lnlam": round(float(bphi_lg), 3),
            "ebeta_phi": round(float(ebphi_lg), 3),
            "lag_f062_to_f213_deg": round(lag_deg, 1),
            "elag_deg": round(elag_deg, 1),
            "lag_sigma": round(abs(bphi_lg / ebphi_lg), 2),
            "dchi2_raw_vs_nolag": round(chi2_nl - chi2_lg, 1),
            "dchi2_infl_vs_nolag": round(dchi2_lag_infl, 1),
            "dbic_infl_vs_nolag": round(dbic_lag_infl, 1),
            "chi2": round(chi2_lg, 1),
            "dof": dof_lg,
            "red_chi2": round(red_lg, 3),
        },
        "coherent_best_alias": {
            "P0_hr": round(1.0 / f0_c, 5),
            "eP0_hr": round(ef0_c / f0_c**2, 5),
            "P1_hr": round(1.0 / f1_c, 5),
            "eP1_hr": round(ef1_c / f1_c**2, 5),
            "P1_over_P0": round(f0_c / f1_c, 4),
            "alias_tooth_spacing_P0_hr": round((1.0 / f0_c) ** 2 / ((bjd.max() - bjd.min()) * 24.0), 4),
            "chi2": round(chi2_coh, 1),
            "dof": dof_c,
        },
        "single_epoch_fits": epoch_fits,
        "tests": {
            "chi2_const": round(chi2_const, 1),
            "chi2_1mode_3h": round(chi2_1m, 1),
            "dbic_2mode_infl": round(dbic_2mode_infl, 1),
            "dchi2_f0_plus_f1_infl": round(dchi2_comb_infl, 1),
            "dbic_f0_plus_f1_infl": round(dbic_comb_infl, 1),
            "random_freq_99pct_dchi2_infl": round(rand_99, 1),
            "dchi2_2P_binary_infl": round(dchi2_2p_infl, 1),
            "dchi2_double_mode_vs_3h_infl": round(dchi2_dm_infl, 1),
            "t_rise_over_P_f146": round(t_rise_frac, 3),
            "R21_f146": round(r21, 3),
        },
        "per_filter_f0_p1006": per_filter,
    }


def main() -> None:
    lcs = load_lightcurves(LC_CSV)
    seds = load_sed(SED_CSV)
    results = {}
    for target in ["WFI05-27990", "WFI16-36294"]:
        res = analyze_target(target, lcs[target])
        res["sed_p1006"] = seds[target]
        results[target] = res

        nl = res["incoherent_no_lag"]
        lg = res["incoherent_with_phase_lag"]
        ch = res["coherent_best_alias"]
        ts = res["tests"]
        e6 = res["single_epoch_fits"]["1006"]
        e18 = res["single_epoch_fits"]["1018"]
        print(f"\n=== {target} (N={res['n_total']}: PID 1006={res['n_p1006']}, PID 1018={res['n_p1018']}, clipped={res['n_clipped']}) ===")
        print(f"  PID 1006 alone ({e6['span_hr']} h): P0={e6['P0_hr']:.4f}+/-{e6['eP0_hr']:.4f} h | P1={e6['P1_hr']:.4f}+/-{e6['eP1_hr']:.4f} h | P1/P0={e6['P1_over_P0']:.4f} | 2nd-mode dchi2_infl={e6['dchi2_2nd_mode_infl']}")
        print(f"  PID 1018 alone ({e18['span_hr']} h): P0={e18['P0_hr']:.4f}+/-{e18['eP0_hr']:.4f} h | P1={e18['P1_hr']:.4f}+/-{e18['eP1_hr']:.4f} h | P1/P0={e18['P1_over_P0']:.4f} | 2nd-mode dchi2_infl={e18['dchi2_2nd_mode_infl']}")
        print(f"  Joint (no lag):   P0={nl['P0_hr']:.4f}+/-{nl['eP0_hr']:.4f} h | P1={nl['P1_hr']:.4f}+/-{nl['eP1_hr']:.4f} h | P1/P0={nl['P1_over_P0']:.4f}+/-{nl['eP1_over_P0']:.4f} | alpha={nl['alpha_amp']:.2f} | chi2/dof={nl['chi2']}/{nl['dof']}")
        print(f"  Joint (+lag):     P0={lg['P0_hr']:.4f}+/-{lg['eP0_hr']:.4f} h | P1={lg['P1_hr']:.4f}+/-{lg['eP1_hr']:.4f} h | P1/P0={lg['P1_over_P0']:.4f}+/-{lg['eP1_over_P0']:.4f} | alpha={lg['alpha_amp']:.2f} | chi2/dof={lg['chi2']}/{lg['dof']}")
        print(f"    Phase lag F062->F213 = {lg['lag_f062_to_f213_deg']:+.1f}+/-{lg['elag_deg']:.1f} deg ({lg['lag_sigma']:.1f} sigma, dchi2_raw={lg['dchi2_raw_vs_nolag']:+.1f}, dBIC_infl={lg['dbic_infl_vs_nolag']:+.1f})")
        print(f"  Coherent alias:   P0={ch['P0_hr']:.5f}+/-{ch['eP0_hr']:.5f} h | P1={ch['P1_hr']:.5f}+/-{ch['eP1_hr']:.5f} h | P1/P0={ch['P1_over_P0']:.4f} (alias spacing +/-{ch['alias_tooth_spacing_P0_hr']:.4f} h)")
        print(f"  Combination f0+f1: dchi2_infl={ts['dchi2_f0_plus_f1_infl']:.1f} (99% random null={ts['random_freq_99pct_dchi2_infl']:.1f}, dBIC_infl={ts['dbic_f0_plus_f1_infl']:.1f})")
        print(f"  2P binary vs DM:  2P dchi2_infl={ts['dchi2_2P_binary_infl']:.1f} vs Double-mode dchi2_infl={ts['dchi2_double_mode_vs_3h_infl']:.1f} | t_rise/P={ts['t_rise_over_P_f146']:.3f}, R21={ts['R21_f146']:.3f}")
        amps_str = ", ".join(f"{r['filter']}:{r['semi_amp_mag']:.3f}({r['dphase_vs_f146_deg']:+.0f}d)" for r in res["per_filter_f0_p1006"])
        print(f"  Chromatic f0:     {amps_str}")

    if MEAS_JSON.exists():
        # Verify consistency against saved measurements.json if present
        saved = json.loads(MEAS_JSON.read_text(encoding="utf-8"))
        if "targets" in saved:
            for t in ["WFI05-27990", "WFI16-36294"]:
                if t in saved["targets"] and "incoherent_with_phase_lag" in saved["targets"][t]:
                    p0_s = saved["targets"][t]["incoherent_with_phase_lag"]["P0_hr"]
                    p0_n = results[t]["incoherent_with_phase_lag"]["P0_hr"]
                    assert abs(p0_s - p0_n) < 1e-4, f"Mismatch for {t}: {p0_s} vs {p0_n}"
            print("\nVerification against measurements.json: PASS")


if __name__ == "__main__":
    main()
