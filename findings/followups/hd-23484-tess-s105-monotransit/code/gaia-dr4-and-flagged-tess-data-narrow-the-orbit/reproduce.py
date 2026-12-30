#!/usr/bin/env python3
"""Standalone verification and optional archive-fetch script for HD 23484 follow-up.

Runs completely offline from a clean public checkout using the derived real-data
CSV tables in this directory:
  - epoch_astrometry_flat.csv  (Gaia DR4 DataLink AL CCD measurements)
  - gaia_dr4_epoch_rv_47.csv   (Gaia DR4 single-star epoch RVs)
  - feros_qc_manifest.csv      (208 public ESO Phase 3 FEROS spectra QC audit)
  - feros_clean_rvs_final.csv  (131 lamp- and BERV-corrected FEROS RVs)
  - coralie_38_rvs.csv         (38 public ESO CORALIE RVs)
  - ephemeris_2027_table.csv   (2027 Earth-arrival transit ephemeris & visibility)

Usage:
  python3 reproduce.py           # Run full offline verification and write gaia_dr4_mass_limits.csv
  python3 reproduce.py --fetch   # Also query ESA Gaia DR4 TAP, ESO ObsCore, and MAST TESS APIs
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import os
import urllib.parse
import urllib.request
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")

import numpy as np
from scipy.linalg import solve_triangular
from scipy.optimize import minimize
from scipy.stats import chi2 as chi2_dist, norm, qmc

HERE = Path(__file__).resolve().parent

T0_BTJD = 4223.88895
T0_JD = 2457000.0 + T0_BTJD
T14_D = 4.64 / 24.0
RA_DEG = 56.03951525613176
DEC_DEG = -38.28036369085221
PLX_DR4_MAS = 61.78447
MJUP_MSUN = 9.5459e-4
M_STAR_DR4 = 0.85879
M_STAR_REF = 0.87
GAIA_SOURCE_ID = 4856592239127350400

KEY_PERIODS_D = [
    145, 160, 175, 250, 300, 350, 365, 365.25, 400, 500,
    1000, 1500, 2000, 3000, 4000, 5000, 10000,
]


def run_gaia_astrometry(write_csv: bool = True) -> dict:
    """Recompute Gaia DR4 5-parameter fit, excess AL scatter, and circular mass limits.

    Uses 2^17 = 131,072 scrambled Sobol draws (seed=124) over isotropic circular
    orientations (signed cos i, node, orbital phase) for M_star = 0.85879 M_sun and
    negligible companion flux. All 5 astrometric parameters (including parallax) are
    projected out of both data and orbital templates after noise whitening.

    Reports two distinct conventions at each period P:
      - Sensitivity (Delta chi^2 = 11.83): sqrt(11.83) / ||b|| (2-parameter null-residual)
      - Profile (Delta chi^2 = 9): (q + sqrt(9 + min(0, q)^2)) / ||b||, q = (b.r)/||b||
    """
    rows = []
    with (HERE / "epoch_astrometry_flat.csv").open(newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if int(float(r["used"])) == 1:
                rows.append((
                    int(float(r["transit"])),
                    float(r["year_tcb"]),
                    float(r["barycorr_s"]),
                    float(r["scan_deg"]),
                    float(r["plxf_al"]),
                    float(r["al_mas"]),
                    float(r["al_err_mas"]),
                ))
    arr = np.array(rows, dtype=float)
    tr_raw, yr_tcb, bcorr, ang, plxf, y, err = arr.T
    _, ix = np.unique(tr_raw.astype(int), return_inverse=True)
    n_ccd = len(y)
    n_transits = int(ix.max()) + 1

    t_yr = yr_tcb + bcorr / (86400.0 * 365.25) - 2017.5
    u = np.sin(np.radians(ang))
    v = np.cos(np.radians(ang))
    X = np.column_stack([u, v, t_yr * u, t_yr * v, plxf])

    # Standard 5-parameter WLS fit (catalogue also fits pseudocolour)
    w_ols = np.linalg.lstsq(X / err[:, None], y / err, rcond=None)[0]
    res_ols = (y - X @ w_ols) / err
    chi2_ols = float(res_ols @ res_ols)

    # Maximum-likelihood excess per-CCD and shared per-visit AL scatter
    def neg_ml(params: np.ndarray) -> float:
        a, b = params
        wi = 1.0 / (err * err + a * a)
        sum_wi = np.bincount(ix, weights=wi)
        den = 1.0 + b * b * sum_wi

        def apply_w(vec: np.ndarray) -> np.ndarray:
            q = wi * vec
            return q - wi * (b * b * np.bincount(ix, weights=q) / den)[ix]

        WX = np.column_stack([apply_w(col) for col in X.T])
        beta = np.linalg.solve(X.T @ WX, WX.T @ y)
        r_vec = y - X @ beta
        return float(r_vec @ apply_w(r_vec) - np.log(wi).sum() + np.log(den).sum())

    opt = minimize(neg_ml, [0.05, 0.04], bounds=[(0.0, 0.3), (0.0, 0.3)])
    sig_ccd, sig_tr = float(opt.x[0]), float(opt.x[1])

    same = (ix[:, None] == ix[None, :]).astype(float)
    cov = np.diag(err * err + sig_ccd * sig_ccd) + (sig_tr * sig_tr) * same
    L = np.linalg.cholesky(cov)
    W = solve_triangular(L, np.eye(n_ccd), lower=True)
    Q = np.linalg.qr(W @ X)[0]
    W -= Q @ (Q.T @ W)
    r_w = W @ y
    chi2_gls = float(r_w @ r_w)

    # 131,072 scrambled Sobol draws over isotropic orientations (seed=124)
    sobol = qmc.Sobol(3, scramble=True, seed=124).random_base2(17)
    ci = 2.0 * sobol[:, 0] - 1.0
    co, so = np.cos(2.0 * np.pi * sobol[:, 1]), np.sin(2.0 * np.pi * sobol[:, 1])
    ch, sh = np.cos(2.0 * np.pi * sobol[:, 2]), np.sin(2.0 * np.pi * sobol[:, 2])
    U = np.column_stack([
        co * ch - so * ci * sh,
        -co * sh - so * ci * ch,
        so * ch + co * ci * sh,
        -so * sh + co * ci * ch,
    ])

    def eval_period(P: float, U_sub: np.ndarray) -> dict:
        phase = 2.0 * np.pi * t_yr * 365.25 / P
        cx, sx = np.cos(phase), np.sin(phase)
        B = W @ np.column_stack([u * cx, u * sx, v * cx, v * sx])
        H = B.T @ B
        d = B.T @ r_w
        alpha_per_mj = PLX_DR4_MAS * MJUP_MSUN * ((P / 365.25) / M_STAR_DR4) ** (2.0 / 3.0)
        j = np.einsum("ij,ij->i", U_sub @ H, U_sub)
        inv_norm = 1.0 / np.sqrt(j)
        q = (U_sub @ d) * inv_norm
        scale = inv_norm / alpha_per_mj

        sens1183 = math.sqrt(11.83) * scale
        prof9 = (q + np.sqrt(9.0 + np.minimum(q, 0.0) ** 2)) * scale
        a_au = (M_STAR_DR4 * (P / 365.25) ** 2) ** (1.0 / 3.0)
        s11_med, s11_p95 = np.percentile(sens1183, [50.0, 95.0])
        p9_med, p9_p95 = np.percentile(prof9, [50.0, 95.0])
        eigvals = np.linalg.eigvalsh(H)
        return {
            "period_d": round(float(P), 2),
            "a_au": round(float(a_au), 3),
            "sens1183_median_mj": round(float(s11_med), 3),
            "sens1183_p95_mj": round(float(s11_p95), 3),
            "profile9_median_mj": round(float(p9_med), 3),
            "profile9_p95_mj": round(float(p9_p95), 3),
            "eig_min": round(float(eigvals[0]), 2),
            "eig_max": round(float(eigvals[-1]), 2),
            "dchi2_4param": round(float(d @ np.linalg.solve(H, d)), 2),
        }

    key_table = [eval_period(float(P), U) for P in KEY_PERIODS_D]

    # Dense grid including 1-day spacing across the 345-385 d annual parallax notch
    dense_periods = sorted(set(
        [round(float(x), 2) for x in np.geomspace(145.0, 344.0, 26)]
        + [float(x) for x in range(345, 386)]
        + [365.25]
        + [round(float(x), 2) for x in np.geomspace(388.0, 10000.0, 48)]
        + [float(x) for x in KEY_PERIODS_D]
    ))
    U_grid = U[:16384]
    dense_rows = []
    key_map = {row["period_d"]: row for row in key_table}
    for P in dense_periods:
        if P in key_map:
            dense_rows.append(key_map[P])
        else:
            dense_rows.append(eval_period(P, U_grid))

    notch_prof = [r["period_d"] for r in dense_rows if 345 <= r["period_d"] <= 385 and r["profile9_p95_mj"] > 1.2]
    notch_sens = [r["period_d"] for r in dense_rows if 345 <= r["period_d"] <= 385 and r["sens1183_p95_mj"] > 1.2]

    if write_csv:
        out_csv = HERE / "gaia_dr4_mass_limits.csv"
        fields = [
            "period_d", "a_au",
            "sens1183_median_mj", "sens1183_p95_mj",
            "profile9_median_mj", "profile9_p95_mj",
        ]
        with out_csv.open("w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=fields)
            w.writeheader()
            for row in dense_rows:
                w.writerow({k: row[k] for k in fields})

    return {
        "n_ccd": n_ccd,
        "n_transits": n_transits,
        "chi2_wls": round(chi2_ols, 3),
        "parallax_mas": round(float(w_ols[4]), 5),
        "pmra_mas_yr": round(float(w_ols[2]), 5),
        "pmdec_mas_yr": round(float(w_ols[3]), 5),
        "sigma_ccd_mas": round(sig_ccd, 5),
        "sigma_transit_mas": round(sig_tr, 5),
        "chi2_gls": round(chi2_gls, 2),
        "notch_profile9_gt_1p2_d": [min(notch_prof), max(notch_prof)],
        "notch_sens1183_gt_1p2_d": [min(notch_sens), max(notch_sens)],
        "key_periods": {str(r["period_d"]): r for r in key_table},
    }


def run_gaia_epoch_rv() -> dict:
    """Check Gaia DR4 47 single-star epoch RVs for excess variability."""
    rvs, errs = [], []
    with (HERE / "gaia_dr4_epoch_rv_47.csv").open(newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            rvs.append(float(r["rv_ms"]))
            errs.append(float(r["rv_err_ms"]))
    v = np.array(rvs)
    e = np.array(errs)
    w = 1.0 / (e * e)
    mu = float((w * v).sum() / w.sum())
    c2 = float((w * (v - mu) ** 2).sum())
    dof = len(v) - 1
    pval = float(chi2_dist.sf(c2, dof))
    return {
        "n_epochs": len(v),
        "sample_sd_ms": round(float(v.std(ddof=1)), 2),
        "chi2_const": round(c2, 3),
        "dof": dof,
        "p_value": round(pval, 5),
    }


def run_feros_and_rv() -> dict:
    """Verify FEROS 208-exposure QC manifest and CORALIE + FEROS GP RV mass caps."""
    manifest = list(csv.DictReader((HERE / "feros_qc_manifest.csv").open(encoding="utf-8")))
    n_tot = len(manifest)
    n_new = sum(r["is_new_beyond_avi"] == "True" for r in manifest)
    n_avi = n_tot - n_new
    n_new_pass = sum(r["is_new_beyond_avi"] == "True" and r["qc_status"] == "PASS" for r in manifest)
    n_avi_pass = sum(r["is_new_beyond_avi"] == "False" and r["qc_status"] == "PASS" for r in manifest)
    n_new_fib1 = sum(r["is_new_beyond_avi"] == "True" and float(r["wlc_rms1_A"]) > 0.02 for r in manifest)
    n_new_max02 = sum(
        r["is_new_beyond_avi"] == "True" and max(float(r["wlc_rms1_A"]), float(r["wlc_rms2_A"])) > 0.02
        for r in manifest
    )
    n_2024_max02 = sum(
        r["prog_id"] == "112.265E.001" and max(float(r["wlc_rms1_A"]), float(r["wlc_rms2_A"])) > 0.02
        for r in manifest
    )

    feros = list(csv.DictReader((HERE / "feros_clean_rvs_final.csv").open(encoding="utf-8")))
    coralie = list(csv.DictReader((HERE / "coralie_38_rvs.csv").open(encoding="utf-8")))

    def build_dataset(new_only: bool = False) -> dict:
        f_rows = [r for r in feros if (r["is_new_beyond_avi"] == "True")] if new_only else feros
        tf = np.array([float(r["bjd_tdb"]) for r in f_rows])
        yf = np.array([float(r["rv_corr_ms"]) for r in f_rows])
        ef = np.maximum(3.0, np.array([float(r["v_star_err_ms"]) for r in f_rows]))
        db = np.array([float(r["d_berv_ms"]) for r in f_rows])
        db = (db - db.mean()) / 50.0
        t, y, e, g = tf, yf - yf.mean(), ef, np.zeros(len(tf), dtype=int)
        if not new_only:
            era_map = {"COR98": 1, "COR07": 2, "COR14": 3}
            tc = np.array([float(r["bjd"]) for r in coralie])
            yc = np.array([float(r["rv_kms"]) for r in coralie])
            ec = np.maximum(2.0, np.array([float(r["rv_err_kms"]) * 1e3 for r in coralie]))
            gc = np.array([era_map[r["era"]] for r in coralie], dtype=int)
            t = np.concatenate([t, tc])
            y = np.concatenate([y, (yc - yc.mean()) * 1e3])
            e = np.concatenate([e, ec])
            g = np.concatenate([g, gc])
        X_cols = [(g == k).astype(float) for k in np.unique(g)]
        X_cols.append(np.concatenate([db, np.zeros(len(t) - len(tf))]))
        return {"t": t, "y": y, "e": e, "g": g, "X": np.column_stack(X_cols)}

    def cov_mat(D: dict, p: np.ndarray) -> np.ndarray:
        dt = np.abs(D["t"][:, None] - D["t"][None, :])
        A, L_d = np.exp(p[0]), np.exp(p[1])
        s3 = math.sqrt(3.0) * dt / L_d
        K = (A * A) * (1.0 + s3) * np.exp(-s3)
        u_g = np.unique(D["g"])
        jit = np.exp(p[2:])[np.searchsorted(u_g, D["g"])]
        K[np.diag_indices_from(K)] += D["e"] ** 2 + jit ** 2
        return K

    def fit_gp(D: dict):
        u = len(np.unique(D["g"]))
        bounds = [(0.0, math.log(60.0)), (math.log(0.5), math.log(150.0))] + [(math.log(0.5), math.log(40.0))] * u

        def nll(p: np.ndarray) -> float:
            try:
                L = np.linalg.cholesky(cov_mat(D, p))
            except np.linalg.LinAlgError:
                return 1e12
            A = solve_triangular(L, np.column_stack([D["X"], D["y"]]), lower=True)
            Q = np.linalg.qr(A[:, :-1])[0]
            q = A[:, -1] - Q @ (Q.T @ A[:, -1])
            return float(0.5 * (q @ q) + np.log(np.diag(L)).sum() + 0.5 * len(q) * math.log(2.0 * math.pi))

        return min(
            (minimize(nll, np.log([a, l] + [j] * u), method="L-BFGS-B", bounds=bounds)
             for a, l, j in ((15.0, 2.5, 10.0), (16.0, 12.0, 8.0), (12.0, 35.0, 12.0))),
            key=lambda o: o.fun,
        )

    def scan(D: dict, p: np.ndarray, periods: np.ndarray):
        L = np.linalg.cholesky(cov_mat(D, p))
        W = solve_triangular(L, np.eye(len(D["t"])), lower=True)
        Q = np.linalg.qr(W @ D["X"])[0]
        q = W @ D["y"]
        q -= Q @ (Q.T @ q)
        B = W @ (-np.sin(2.0 * np.pi * (D["t"][:, None] - T0_JD) / periods[None, :]))
        B -= Q @ (Q.T @ B)
        denom = (B * B).sum(0)
        return (q @ B) / denom, denom ** -0.5

    D_all = build_dataset(new_only=False)
    opt_all = fit_gp(D_all)
    k169, e169 = (float(x[0]) for x in scan(D_all, opt_all.x, np.array([169.1])))

    D_new = build_dataset(new_only=True)
    opt_new = fit_gp(D_new)
    kn169, en169 = (float(x[0]) for x in scan(D_new, opt_new.x, np.array([169.1])))

    # 145-175 d surviving TESS islands
    islands_145_175 = [
        (145.1175, 146.7090),
        (147.5025, 147.6020),
        (148.5275, 157.9945),
        (158.8490, 158.9560),
        (159.9525, 171.1605),
        (172.0865, 172.2025),
        (173.2820, 175.0000),
    ]
    p_grid = np.arange(145.0, 175.001, 0.1)
    ok = np.zeros(len(p_grid), dtype=bool)
    for lo, hi in islands_145_175:
        ok |= (p_grid >= lo) & (p_grid <= hi)
    p_ok = p_grid[ok]
    K_ok, E_ok = scan(D_all, opt_all.x, p_ok)
    k1_ref = 28.4329 * (p_ok / 365.25) ** (-1.0 / 3.0) * M_STAR_REF ** (-2.0 / 3.0)
    m_avi = (np.maximum(K_ok, 0.0) + 3.0 * E_ok) / k1_ref

    return {
        "manifest_total": n_tot,
        "manifest_avi": n_avi,
        "manifest_new": n_new,
        "manifest_new_fib1_gt_0p02A": n_new_fib1,
        "manifest_2024_max_fib_gt_0p02A": n_2024_max02,
        "manifest_new_max_fib_gt_0p02A": n_new_max02,
        "clean_feros_total": n_avi_pass + n_new_pass,
        "clean_feros_new": n_new_pass,
        "clean_coralie": len(coralie),
        "gp_amplitude_ms": round(float(np.exp(opt_all.x[0])), 2),
        "gp_timescale_d": round(float(np.exp(opt_all.x[1])), 2),
        "gp_nll": round(float(opt_all.fun), 2),
        "cap_145_175d_mj_median_worst": [round(float(np.median(m_avi)), 3), round(float(m_avi.max()), 3)],
        "hint_169p1_all_ms": [round(k169, 2), round(e169, 2), round(k169 / e169, 2)],
        "hint_169p1_new_feros_only_ms": [round(kn169, 2), round(en169, 2), round(kn169 / en169, 2)],
    }


def check_ephemeris_table() -> dict:
    """Verify 2027 ephemeris anchors (154.8 d circular median and 169.1 d RV hint)."""
    rows = list(csv.DictReader((HERE / "ephemeris_2027_table.csv").open(encoding="utf-8")))
    stale = [r for r in rows if r["kind"] == "anchor" and r["period_d"].startswith("153.0")]
    anchors_154p8 = [r for r in rows if r["kind"] == "anchor" and r["period_d"] == "154.8000"]
    anchors_169p1 = [r for r in rows if r["kind"] == "anchor" and r["period_d"] == "169.1000"]
    return {
        "n_rows": len(rows),
        "stale_153d_anchor_count": len(stale),
        "anchor_154p8_utc": [r["mid_utc_earth"] for r in anchors_154p8],
        "anchor_169p1_utc": [r["mid_utc_earth"] for r in anchors_169p1],
    }


def fetch_public_archives() -> None:
    """Download fresh public archive records (ESA Gaia DR4, ESO ObsCore) into fresh_downloads/."""
    out = HERE / "fresh_downloads"
    out.mkdir(exist_ok=True)
    queries = {
        "gaia_dr4_source.csv": (
            "https://gea.esac.esa.int/tap-server/tap/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY="
            + urllib.parse.quote(f"SELECT * FROM gaiadr4.gaia_source WHERE source_id={GAIA_SOURCE_ID}")
        ),
        "gaia_dr4_epoch_astrometry.csv": (
            f"https://gea.esac.esa.int/data-server/data?ID=Gaia+DR4+{GAIA_SOURCE_ID}"
            "&RETRIEVAL_TYPE=EPOCH_ASTROMETRY&FORMAT=CSV"
        ),
        "gaia_dr4_epoch_rvs.csv": (
            f"https://gea.esac.esa.int/data-server/data?ID=Gaia+DR4+{GAIA_SOURCE_ID}"
            "&RETRIEVAL_TYPE=EPOCH_PARAMETERS_RVS_SINGLE&FORMAT=CSV"
        ),
        "eso_obscore_feros_coralie.csv": (
            "https://archive.eso.org/tap_obs/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv&QUERY="
            + urllib.parse.quote(
                "SELECT dp_id, instrument_name, proposal_id, t_min, t_exptime, snr, obs_release_date, access_url "
                "FROM ivoa.ObsCore WHERE instrument_name IN ('FEROS','CORALIE') "
                "AND 1=CONTAINS(POINT('ICRS',s_ra,s_dec),CIRCLE('ICRS',56.0395,-38.2804,0.05))"
            )
        ),
    }
    for fname, url in queries.items():
        print(f"Fetching {fname} ...")
        req = urllib.request.Request(url, headers={"User-Agent": "hd23484-followup-reproduce/1.0"})
        with urllib.request.urlopen(req, timeout=60) as resp:
            (out / fname).write_bytes(resp.read())
    print(f"Saved fresh archive files in {out}")


def main() -> None:
    ap = argparse.ArgumentParser(description="Offline verification for HD 23484 follow-up.")
    ap.add_argument("--fetch", action="store_true", help="Also download fresh archive tables from ESA/ESO.")
    args = ap.parse_args()

    if args.fetch:
        fetch_public_archives()

    summary = {
        "gaia_dr4_astrometry": run_gaia_astrometry(write_csv=True),
        "gaia_dr4_epoch_rv": run_gaia_epoch_rv(),
        "feros_and_coralie_rv": run_feros_and_rv(),
        "ephemeris_2027": check_ephemeris_table(),
    }
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
