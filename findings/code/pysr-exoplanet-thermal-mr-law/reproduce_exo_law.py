"""Single-source-of-truth reproducible pipeline for the PySR Exoplanet Mass-Radius Scaling Law.

Automatically downloads the NASA Exoplanet Archive Planetary Systems (`ps`, default_flag=1)
dynamical transiting planet sample (~300 KB) if absent, then computes and saves EVERY metric,
CI, baseline, and control reported in the Skydex submission and figure to `--out-json`:

  Flagship (genuinely pre-registered & blind, 2 params, zero intercept):
    C=13 (log S):  log10(R_p / R_E) = tanh[a * (m^3 + log10 P)] + b * log10 S
      where m = log10(M_p / M_E), P in days, S in S_E (also tested with R_*-free S_ms).

  Baselines (all refitted on identical training splits):
    - B1: Single Power Law (k=2)
    - B2: Linear in (m, p, s) (k=4)
    - B3: Chen & Kipping (2017) continuous 3-regime broken power law in m (k=6)
    - B4: Weiss et al. (2013) piecewise irradiated power law split at 150 M_E (k=6)
    - B5: Continuous 3-regime broken power law + separate low/high-mass irradiation slopes (k=8)

  Exploratory post-unblinding companion (explicitly labeled post-hoc, 3 params):
    C=15 (tau):    log10(R_p / R_E) = tanh[a * m * (m^2 + c - tau)] + b * tau
      where tau = T_eq / 1000 K = 0.2785 * S^(1/4), plus ablation removing -tau inside tanh.

Usage:
  python3 reproduce_exo_law.py --data-dir ./exo_law_data [--out-json ./reproduce_results.json] [--run-pysr]
"""
from __future__ import annotations

import argparse
import json
import urllib.parse
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import least_squares
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.model_selection import GroupKFold

NASA_TAP_QUERY = """select pl_name,hostname,discoverymethod,disc_year,disc_facility,
rv_flag,ttv_flag,tran_flag,
pl_rade,pl_radeerr1,pl_radeerr2,pl_bmasse,pl_bmasseerr1,pl_bmasseerr2,pl_bmassprov,
pl_orbper,pl_orbsmax,pl_orbeccen,pl_insol,pl_eqt,
st_teff,st_rad,st_mass,st_met,st_logg,sy_dist
from ps
where default_flag=1 and tran_flag=1 and (rv_flag=1 or ttv_flag=1)
and pl_rade is not null and pl_bmasse is not null and pl_bmassprov='Mass'"""

SOLAR_SYSTEM = [
    ("Mercury",  0.0553,  0.3829,    87.969,  0.3871, 6.674),
    ("Venus",    0.8150,  0.9499,   224.701,  0.7233, 1.911),
    ("Earth",    1.0000,  1.0000,   365.256,  1.0000, 1.000),
    ("Mars",     0.1074,  0.5320,   686.980,  1.5237, 0.431),
    ("Jupiter", 317.83,  10.973,   4332.59,   5.2044, 0.0369),
    ("Saturn",   95.16,   9.140,  10759.22,   9.5826, 0.0109),
    ("Uranus",   14.54,   3.981,  30688.50,  19.1913, 0.00272),
    ("Neptune",  17.15,   3.865,  60195.00,  30.0700, 0.00111),
]


def smad(r: np.ndarray) -> float:
    return float(1.4826 * np.median(np.abs(r - np.median(r))))


def rmse(r: np.ndarray) -> float:
    return float(np.sqrt(np.mean(r ** 2)))


def ensure_data(ddir: Path) -> Path:
    ddir.mkdir(parents=True, exist_ok=True)
    csv_path = ddir / "nasa_ps_dynamical.csv"
    if not csv_path.exists():
        url = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query=" + urllib.parse.quote(NASA_TAP_QUERY) + "&format=csv"
        print(f"Downloading NASA Exoplanet Archive dynamical sample to {csv_path} ...", flush=True)
        req = urllib.request.Request(url, headers={"User-Agent": "skydex-reproduce/1.0"})
        with urllib.request.urlopen(req, timeout=45) as resp:
            csv_path.write_bytes(resp.read())
    return csv_path


def load_clean(csv_path: Path) -> tuple[pd.DataFrame, pd.DataFrame, dict]:
    df = pd.read_csv(csv_path)
    df["m_frac"] = 0.5 * (df["pl_bmasseerr1"].abs() + df["pl_bmasseerr2"].abs()) / df["pl_bmasse"]
    df["r_frac"] = 0.5 * (df["pl_radeerr1"].abs() + df["pl_radeerr2"].abs()) / df["pl_rade"]
    a_kep = (df["st_mass"] * (df["pl_orbper"] / 365.2524) ** 2) ** (1.0 / 3.0)
    a_use = df["pl_orbsmax"].fillna(a_kep)
    df["insol_from_archive"] = df["pl_insol"].notna()
    df["insol"] = df["pl_insol"].fillna((df["st_rad"] ** 2) * ((df["st_teff"] / 5778.0) ** 4) / (a_use ** 2))
    df["insol_ms"] = (df["st_mass"] ** 1.7) * ((df["st_teff"] / 5778.0) ** 4) / (a_kep ** 2)

    clean = df[
        (df["m_frac"] > 0.0) & (df["m_frac"] < 0.25)
        & (df["r_frac"] > 0.0) & (df["r_frac"] < 0.15)
        & (df["pl_bmasse"] > 0.05) & (df["pl_bmasse"] < 4100.0)
        & (df["pl_rade"] > 0.3) & (df["pl_rade"] < 30.0)
        & np.isfinite(df["insol"]) & (df["insol"] > 0.0)
        & np.isfinite(df["insol_ms"]) & (df["insol_ms"] > 0.0)
        & np.isfinite(df["st_mass"]) & (df["st_mass"] > 0.05)
        & np.isfinite(df["st_teff"]) & (df["st_teff"] > 2000.0)
        & np.isfinite(df["pl_orbper"]) & (df["pl_orbper"] > 0.1)
    ].copy().drop_duplicates("pl_name").reset_index(drop=True)

    clean["logR"] = np.log10(clean["pl_rade"])
    clean["m"] = np.log10(clean["pl_bmasse"])
    clean["p"] = np.log10(clean["pl_orbper"])
    clean["s"] = np.log10(clean["insol"])
    clean["s_ms"] = np.log10(clean["insol_ms"])
    clean["tau"] = 0.2785 * (clean["insol"] ** 0.25)
    clean["tau_ms"] = 0.2785 * (clean["insol_ms"] ** 0.25)
    clean["is_tess"] = clean["disc_facility"].str.contains("TESS", na=False)
    clean["is_rv_only"] = (clean["rv_flag"] == 1) & (clean["ttv_flag"] == 0)
    clean["is_ttv_only"] = (clean["ttv_flag"] == 1) & (clean["rv_flag"] == 0)

    ss = pd.DataFrame(SOLAR_SYSTEM, columns=["pl_name", "pl_bmasse", "pl_rade", "pl_orbper", "pl_orbsmax", "insol"])
    ss["logR"] = np.log10(ss["pl_rade"])
    ss["m"] = np.log10(ss["pl_bmasse"])
    ss["p"] = np.log10(ss["pl_orbper"])
    ss["s"] = np.log10(ss["insol"])
    ss["s_ms"] = ss["s"]
    ss["tau"] = 0.2785 * (ss["insol"] ** 0.25)
    ss["tau_ms"] = ss["tau"]

    provenance = {
        "n_total": int(len(clean)),
        "n_hosts": int(clean["hostname"].nunique()),
        "mass_min_ME": float(clean["pl_bmasse"].min()),
        "mass_max_ME": float(clean["pl_bmasse"].max()),
        "n_sub_earth": int((clean["pl_bmasse"] < 1.0).sum()),
        "period_p95_days": float(np.percentile(clean["pl_orbper"], 95)),
        "n_insol_computed": int((~clean["insol_from_archive"]).sum()),
        "n_insol_archive": int(clean["insol_from_archive"].sum()),
    }
    return clean, ss, provenance


# ---------------- Model Definitions ----------------
def pred_b1_pl(d: pd.DataFrame, th: np.ndarray) -> np.ndarray:
    return th[0] + th[1] * d["m"].to_numpy()


def pred_b2_lin(d: pd.DataFrame, th: np.ndarray) -> np.ndarray:
    return th[0] + th[1] * d["m"].to_numpy() + th[2] * d["p"].to_numpy() + th[3] * d["s"].to_numpy()


def pred_b3_ck(d: pd.DataFrame, th: np.ndarray) -> np.ndarray:
    mv = d["m"].to_numpy()
    return th[0] + th[1] * mv + (th[2] - th[1]) * np.maximum(mv - th[4], 0.0) + (th[3] - th[2]) * np.maximum(mv - th[5], 0.0)


def pred_b4_weiss(d: pd.DataFrame, th: np.ndarray) -> np.ndarray:
    mv, sv = d["m"].to_numpy(), d["s"].to_numpy()
    return np.where(mv < np.log10(150.0), th[0] + th[1] * mv + th[2] * sv, th[3] + th[4] * mv + th[5] * sv)


def pred_b5_bpl_irrad8(d: pd.DataFrame, th: np.ndarray) -> np.ndarray:
    """Fair 8-param baseline: 3-regime continuous broken power law in m + separate low/high-mass log S slopes."""
    mv, sv = d["m"].to_numpy(), d["s"].to_numpy()
    c0, s1, s2, s3, b1, b2, g_lo, g_hi = th
    base = c0 + s1 * mv + (s2 - s1) * np.maximum(mv - b1, 0.0) + (s3 - s2) * np.maximum(mv - b2, 0.0)
    # Smoothly or sharply switch irradiation slope at upper break b2
    return base + np.where(mv < b2, g_lo * sv, g_hi * sv)


def pred_b5_bpl_tau8(d: pd.DataFrame, th: np.ndarray) -> np.ndarray:
    """Fair 8-param baseline in tau: 3-regime continuous broken power law in m + separate low/high-mass tau slopes."""
    mv, tv = d["m"].to_numpy(), d["tau"].to_numpy()
    c0, s1, s2, s3, b1, b2, g_lo, g_hi = th
    base = c0 + s1 * mv + (s2 - s1) * np.maximum(mv - b1, 0.0) + (s3 - s2) * np.maximum(mv - b2, 0.0)
    return base + np.where(mv < b2, g_lo * tv, g_hi * tv)


def pred_c13_s(d: pd.DataFrame, th: np.ndarray, scol: str = "s") -> np.ndarray:
    """Blind flagship (2 params, zero intercept): tanh[a*(m^3 + log10 P)] + b*log10 S."""
    mv, pv, sv = d["m"].to_numpy(), d["p"].to_numpy(), d[scol].to_numpy()
    return np.tanh(th[0] * (mv ** 3 + pv)) + th[1] * sv


def pred_c13_tau(d: pd.DataFrame, th: np.ndarray, tcol: str = "tau") -> np.ndarray:
    """Exploratory tau variant of C=13 (2 params): tanh[a*(m^3 + log10 P)] + b*tau."""
    mv, pv, tv = d["m"].to_numpy(), d["p"].to_numpy(), d[tcol].to_numpy()
    return np.tanh(th[0] * (mv ** 3 + pv)) + th[1] * tv


def pred_c15_tau(d: pd.DataFrame, th: np.ndarray, tcol: str = "tau") -> np.ndarray:
    """Exploratory post-hoc universal 3-param law: tanh[a*m*(m^2 + c - tau)] + b*tau."""
    mv, tv = d["m"].to_numpy(), d[tcol].to_numpy()
    return np.tanh(th[0] * mv * (mv ** 2 + th[1] - tv)) + th[2] * tv


def pred_c13_const_abl(d: pd.DataFrame, th: np.ndarray) -> np.ndarray:
    """Ablation of C=13 replacing +b*log10 S with a constant offset c0."""
    mv, pv = d["m"].to_numpy(), d["p"].to_numpy()
    return np.tanh(th[0] * (mv ** 3 + pv)) + th[1]


def pred_c15_ablation(d: pd.DataFrame, th: np.ndarray, tcol: str = "tau") -> np.ndarray:
    """Ablation of C=15 removing -tau inside tanh: tanh[a*m*(m^2 + c)] + b*tau."""
    mv, tv = d["m"].to_numpy(), d[tcol].to_numpy()
    return np.tanh(th[0] * mv * (mv ** 2 + th[1])) + th[2] * tv


def pred_tf18_giants(d: pd.DataFrame, th: np.ndarray) -> np.ndarray:
    """Thorngren & Fortney (2018)-style giant-planet thresholded hinge inflation (M > 95 M_E, 4 params)."""
    mv, sv = d["m"].to_numpy(), d["s"].to_numpy()
    return th[0] + th[1] * mv + th[2] * np.maximum(sv - th[3], 0.0)


MODELS = {
    "B1_PowerLaw":      (pred_b1_pl,        [0.1, 0.4],                                      (-np.inf, np.inf), 2),
    "B2_Linear_mps":    (pred_b2_lin,       [0.1, 0.4, 0.0, 0.0],                            (-np.inf, np.inf), 4),
    "B3_ChenKipping":   (pred_b3_ck,        [0.02, 0.28, 0.59, 0.0, 0.4, 2.0],               ([-1,0,0,-0.5,-0.5,1.2], [1,1,1.5,0.5,1.2,3.0]), 6),
    "B4_Weiss13":       (pred_b4_weiss,     [0.0, 0.5, 0.0, 1.0, 0.0, 0.1],                  (-np.inf, np.inf), 6),
    "B5_BrokenPL_S8p":  (pred_b5_bpl_irrad8,[0.02, 0.30, 0.60, 0.0, 0.5, 2.0, -0.04, 0.07],  ([-1,0,0,-0.5,-0.5,1.2,-0.5,-0.5], [1,1,1.5,0.5,1.2,3.0,0.5,0.5]), 8),
    "B5_BrokenPL_T8p":  (pred_b5_bpl_tau8,  [0.02, 0.30, 0.60, 0.0, 0.5, 2.0, -0.05, 0.12],  ([-1,0,0,-0.5,-0.5,1.2,-0.5,-0.5], [1,1,1.5,0.5,1.2,3.0,0.5,0.5]), 8),
    "C13_logS_2p":      (pred_c13_s,        [0.187, 0.052],                                  (-np.inf, np.inf), 2),
    "C13_logS_noRst":   (lambda d, th: pred_c13_s(d, th, "s_ms"), [0.187, 0.052],            (-np.inf, np.inf), 2),
    "C13_const_abl":    (pred_c13_const_abl,[0.187, 0.10],                                   (-np.inf, np.inf), 2),
    "C13_tau_2p":       (pred_c13_tau,      [0.194, 0.096],                                  (-np.inf, np.inf), 2),
    "C15_tau_3p":       (pred_c15_tau,      [0.193, 1.85, 0.097],                            (-np.inf, np.inf), 3),
    "C15_tau_noRst":    (lambda d, th: pred_c15_tau(d, th, "tau_ms"), [0.193, 1.85, 0.097],  (-np.inf, np.inf), 3),
    "C15_ablation_noT": (pred_c15_ablation, [0.193, 1.85, 0.097],                            (-np.inf, np.inf), 3),
}


def fit_all(df_tr: pd.DataFrame) -> dict[str, np.ndarray]:
    y = df_tr["logR"].to_numpy()
    return {
        nm: least_squares(lambda th: fn(df_tr, th) - y, p0, bounds=b, max_nfev=4000).x
        for nm, (fn, p0, b, _) in MODELS.items()
    }


def paired_boot(r_a: np.ndarray, r_b: np.ndarray, n_boot: int = 5000, seed: int = 42) -> dict:
    rng = np.random.default_rng(seed)
    n = len(r_a)
    idx = rng.integers(0, n, size=(n_boot, n))
    se_a, se_b = r_a ** 2, r_b ** 2
    d_r = float(np.sqrt(np.mean(se_a)) - np.sqrt(np.mean(se_b)))
    br = np.sqrt(np.mean(se_a[idx], axis=1)) - np.sqrt(np.mean(se_b[idx], axis=1))
    lo_r, hi_r = np.percentile(br, [2.5, 97.5])
    p_r = float(np.mean(br >= 0.0))

    d_m = smad(r_a) - smad(r_b)
    ra_b, rb_b = r_a[idx], r_b[idx]
    bm = 1.4826 * (
        np.median(np.abs(ra_b - np.median(ra_b, axis=1, keepdims=True)), axis=1)
        - np.median(np.abs(rb_b - np.median(rb_b, axis=1, keepdims=True)), axis=1)
    )
    lo_m, hi_m = np.percentile(bm, [2.5, 97.5])
    p_m = float(np.mean(bm >= 0.0))
    return {
        "d_rmse": d_r, "ci_rmse": [float(lo_r), float(hi_r)], "p_rmse": p_r,
        "d_smad": float(d_m), "ci_smad": [float(lo_m), float(hi_m)], "p_smad": p_m,
    }


def ols_slope_and_se(sub: pd.DataFrame, xcol: str) -> tuple[float, float]:
    """Deterministic analytical OLS partial slope d(logR)/d(xcol) controlling for m."""
    X = np.column_stack([np.ones(len(sub)), sub["m"].to_numpy(), sub[xcol].to_numpy()])
    y = sub["logR"].to_numpy()
    beta = np.linalg.lstsq(X, y, rcond=None)[0]
    resid = y - X @ beta
    dof = max(len(y) - 3, 1)
    s2 = float(np.sum(resid ** 2) / dof)
    cov = s2 * np.linalg.inv(X.T @ X)
    return float(beta[2]), float(np.sqrt(cov[2, 2]))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", type=Path, default=Path("./exo_law_data"))
    ap.add_argument("--out-json", type=Path, default=None, help="Optional path to save full JSON summary")
    ap.add_argument("--run-pysr", action="store_true", help="Also re-run blind PySR discovery on pre-2022 (m, s, p)")
    args = ap.parse_args()

    exo, ss, prov = load_clean(ensure_data(args.data_dir))
    tr_pre = exo[exo["disc_year"] <= 2021].copy().reset_index(drop=True)
    hosts_pre = set(tr_pre["hostname"])
    te_post = exo[(exo["disc_year"] >= 2022) & (~exo["hostname"].isin(hosts_pre))].copy().reset_index(drop=True)

    tr_nt = exo[~exo["is_tess"]].copy().reset_index(drop=True)
    te_ts = exo[exo["is_tess"] & (~exo["hostname"].isin(set(tr_nt["hostname"])))].copy().reset_index(drop=True)
    tr_rv = exo[exo["is_rv_only"]].copy().reset_index(drop=True)
    te_ttv = exo[exo["is_ttv_only"] & (~exo["hostname"].isin(set(tr_rv["hostname"])))].copy().reset_index(drop=True)

    # Exact overlap transparency counts!
    overlaps = {
        "train_pre2022_n": int(len(tr_pre)),
        "train_pre2022_hosts": int(tr_pre["hostname"].nunique()),
        "test_2022plus_n": int(len(te_post)),
        "test_2022plus_hosts": int(te_post["hostname"].nunique()),
        "tess_test_n": int(len(te_ts)),
        "tess_in_2022plus": int(te_ts["pl_name"].isin(set(te_post["pl_name"])).sum()),
        "tess_in_pre2022": int(te_ts["pl_name"].isin(set(tr_pre["pl_name"])).sum()),
        "ttv_test_n": int(len(te_ttv)),
        "ttv_in_pre2022": int(te_ttv["pl_name"].isin(set(tr_pre["pl_name"])).sum()),
        "ttv_in_2022plus": int(te_ttv["pl_name"].isin(set(te_post["pl_name"])).sum()),
    }
    print(f"Dataset: N={prov['n_total']} ({prov['n_hosts']} hosts) | M in [{prov['mass_min_ME']:.2f}, {prov['mass_max_ME']:.0f}] M_E ({prov['n_sub_earth']} < 1 M_E)")
    print(f"  Insolation: {prov['n_insol_archive']} archive, {prov['n_insol_computed']} computed from (R_*, T_eff, a)")
    print(f"  Splits: pre-2022={overlaps['train_pre2022_n']} | blind 2022+={overlaps['test_2022plus_n']} | TESS={overlaps['tess_test_n']} ({overlaps['tess_in_2022plus']} in 2022+, {overlaps['tess_in_pre2022']} in pre-2022) | TTV={overlaps['ttv_test_n']} ({overlaps['ttv_in_pre2022']} in pre-2022)")

    if args.run_pysr:
        from pysr import PySRRegressor
        model = PySRRegressor(
            niterations=300, populations=32, population_size=50, maxsize=24, maxdepth=8,
            binary_operators=["+", "-", "*", "/"], unary_operators=["tanh", "exp", "square"],
            nested_constraints={"tanh": {"tanh": 0, "exp": 0}, "exp": {"exp": 0, "tanh": 0}, "square": {"square": 0}},
            parsimony=0.001, turbo=False, parallelism="multithreading", random_state=303,
            temp_equation_file=False, verbosity=0, progress=False,
        )
        model.fit(tr_pre[["m", "s", "p"]].to_numpy(), tr_pre["logR"].to_numpy(), variable_names=["m", "s", "p"])
        print(model.equations_[["complexity", "loss", "equation"]].to_string(index=False))

    results = {"provenance": prov, "overlaps": overlaps}

    # 1. 5-Fold Host-Grouped CV + Pre-2022 Training RMSE (for apples-to-apples Panel A!)
    print(f"\n=== 1. 5-Fold Host-Grouped CV & Training RMSE (Pre-2022, N={len(tr_pre)}) ===")
    y_tr = tr_pre["logR"].to_numpy()
    splits = list(GroupKFold(5).split(tr_pre, y_tr, tr_pre["hostname"].to_numpy()))
    fit_pre = fit_all(tr_pre)
    cv_res = {}
    train_res = {}
    for nm, (fn, p0, b, k) in MODELS.items():
        oof = np.zeros_like(y_tr)
        for ti, vi in splits:
            th = least_squares(lambda t: fn(tr_pre.iloc[ti], t) - y_tr[ti], p0, bounds=b, max_nfev=3000).x
            oof[vi] = fn(tr_pre.iloc[vi], th)
        r = y_tr - oof
        rm, md = rmse(r), smad(r)
        r_tr = y_tr - fn(tr_pre, fit_pre[nm])
        bic = float(len(y_tr) * np.log(np.mean(r ** 2)) + k * np.log(len(y_tr)))
        cv_res[nm] = {"k": k, "rmse": rm, "smad": md, "bic": bic}
        train_res[nm] = {"k": k, "rmse": rmse(r_tr), "smad": smad(r_tr)}
        print(f"  {nm:18s} (k={k}): CV RMSE={rm:.4f} (tr={rmse(r_tr):.4f}) | sMAD={md:.4f} | BIC={bic:8.1f}")
    # Also nonparametric 1D HGBR(m) pre-registered baseline!
    oof_hg = np.zeros_like(y_tr)
    for ti, vi in splits:
        oof_hg[vi] = HistGradientBoostingRegressor(max_depth=4, min_samples_leaf=15, random_state=42).fit(tr_pre[["m"]].iloc[ti], y_tr[ti]).predict(tr_pre[["m"]].iloc[vi])
    cv_res["B6_HGBR_1D"] = {"k": 99, "rmse": rmse(y_tr - oof_hg), "smad": smad(y_tr - oof_hg), "bic": None}
    hg_pre = HistGradientBoostingRegressor(max_depth=4, min_samples_leaf=15, random_state=42).fit(tr_pre[["m"]], y_tr)
    train_res["B6_HGBR_1D"] = {"k": 99, "rmse": rmse(y_tr - hg_pre.predict(tr_pre[["m"]])), "smad": smad(y_tr - hg_pre.predict(tr_pre[["m"]]))}
    print(f"  {'B6_HGBR_1D':18s} (NP): CV RMSE={cv_res['B6_HGBR_1D']['rmse']:.4f} (tr={train_res['B6_HGBR_1D']['rmse']:.4f}) | sMAD={cv_res['B6_HGBR_1D']['smad']:.4f}")
    results["cv_pre2022"] = cv_res
    results["train_pre2022"] = train_res

    # 2. Frozen Pre-2022 Fits + Host-Block Bootstrap Parameter SEs (N_boot=1000)
    rng = np.random.default_rng(42)
    hosts = tr_pre["hostname"].unique()
    h2i = {h: np.where(tr_pre["hostname"].to_numpy() == h)[0] for h in hosts}
    bp = {k: [] for k in ["C13_logS_2p", "C13_tau_2p", "C15_tau_3p"]}
    for _ in range(1000):
        idx = np.concatenate([h2i[h] for h in rng.choice(hosts, size=len(hosts), replace=True)])
        sub = tr_pre.iloc[idx]
        ys = sub["logR"].to_numpy()
        for nm in bp:
            fn, _, b, _ = MODELS[nm]
            bp[nm].append(least_squares(lambda th: fn(sub, th) - ys, fit_pre[nm], bounds=b, max_nfev=1500).x)
    param_se = {}
    print("\n=== 2. Frozen Pre-2022 Parameters (1000 Host-Block Bootstrap SEs) ===")
    for nm, pnames in [("C13_logS_2p", ["a", "b"]), ("C13_tau_2p", ["a", "b"]), ("C15_tau_3p", ["a", "c", "b"])]:
        ses = np.std(bp[nm], axis=0)
        param_se[nm] = {pn: {"val": float(v), "se": float(s)} for pn, v, s in zip(pnames, fit_pre[nm], ses)}
        print(f"  {nm:14s}: " + ", ".join(f"{pn}={v:.4f} ± {s:.4f}" for pn, v, s in zip(pnames, fit_pre[nm], ses)))
    results["params_pre2022"] = param_se

    # 3. Evaluation across Temporal Holdout (Blind!), TESS, TTV, and Solar System
    domains = {}
    for key, label, d_tr, d_te, f_pre in [
        ("temporal_2022plus", "Blind Temporal Holdout (2022-2026)", tr_pre, te_post, fit_pre),
        ("cross_mission_tess", "Cross-Mission Transfer (Non-TESS -> TESS)", tr_nt, te_ts, None),
        ("cross_method_ttv", "Cross-Method Transfer (RV-only -> TTV-only)", tr_rv, te_ttv, None),
        ("solar_system", "Zero-Shot Solar System (frozen pre-2022)", tr_pre, ss, fit_pre),
    ]:
        f = fit_all(d_tr) if f_pre is None else f_pre
        y_te = d_te["logR"].to_numpy()
        res = {nm: y_te - fn(d_te, f[nm]) for nm, (fn, _, _, _) in MODELS.items()}
        hg_m = hg_pre if f_pre is not None else HistGradientBoostingRegressor(max_depth=4, min_samples_leaf=15, random_state=42).fit(d_tr[["m"]], d_tr["logR"].to_numpy())
        res["B6_HGBR_1D"] = y_te - hg_m.predict(d_te[["m"]])
        met = {}
        print(f"\n=== 3. {label} (N_train={len(d_tr)}, N_test={len(d_te)}) ===")
        for nm in list(MODELS.keys()) + ["B6_HGBR_1D"]:
            rm, md = rmse(res[nm]), smad(res[nm])
            r2 = float(1.0 - np.mean(res[nm] ** 2) / np.var(y_te))
            k_m = MODELS[nm][3] if nm in MODELS else 99
            met[nm] = {"k": k_m, "rmse": rm, "smad": md, "r2": r2}
            print(f"  {nm:18s} (k={k_m:2d}): RMSE={rm:.4f} | sMAD={md:.4f} | R2={r2:.4f}")
        boots = {}
        if len(d_te) >= 20:
            for cand in ["C13_logS_2p", "C13_logS_noRst", "C13_tau_2p", "C15_tau_3p"]:
                boots[cand] = {}
                for base in ["B3_ChenKipping", "B4_Weiss13", "B5_BrokenPL_S8p", "B5_BrokenPL_T8p", "B6_HGBR_1D", "C13_const_abl", "C15_ablation_noT"]:
                    if base == "C15_ablation_noT" and cand != "C15_tau_3p":
                        continue
                    if base == "C13_const_abl" and cand not in ["C13_logS_2p", "C13_logS_noRst"]:
                        continue
                    b = paired_boot(res[cand], res[base])
                    boots[cand][base] = b
                    if base in ["B3_ChenKipping", "B4_Weiss13", "B5_BrokenPL_S8p", "B5_BrokenPL_T8p", "B6_HGBR_1D", "C13_const_abl"] or (cand == "C15_tau_3p" and base == "C15_ablation_noT"):
                        print(
                            f"    {cand:14s} vs {base:16s}: "
                            f"dRMSE={b['d_rmse']:+.4f} [{b['ci_rmse'][0]:+.4f},{b['ci_rmse'][1]:+.4f}] (p={b['p_rmse']:.4f}) | "
                            f"dsMAD={b['d_smad']:+.4f} [{b['ci_smad'][0]:+.4f},{b['ci_smad'][1]:+.4f}] (p={b['p_smad']:.4f})"
                        )
        dom_obj = {"n_train": int(len(d_tr)), "n_test": int(len(d_te)), "metrics": met, "bootstrap": boots}
        if key == "temporal_2022plus":
            # Thorngren & Fortney (2018)-style giant-planet-only hinge benchmark (M > 95 M_E)
            tr_g = d_tr[d_tr["pl_bmasse"] >= 95.0]
            te_g = d_te[d_te["pl_bmasse"] >= 95.0]
            th_tf = least_squares(lambda th: pred_tf18_giants(tr_g, th) - tr_g["logR"].to_numpy(), [1.0, -0.02, 0.12, 2.0], bounds=([0.5,-0.5,0.0,0.0],[1.5,0.5,0.5,4.0])).x
            r_tf_g = te_g["logR"].to_numpy() - pred_tf18_giants(te_g, th_tf)
            r_c13_g = res["C13_logS_2p"][(d_te["pl_bmasse"] >= 95.0).to_numpy()]
            b_tf = paired_boot(r_c13_g, r_tf_g)
            dom_obj["giants_vs_thorngren18"] = {
                "N_giants": int(len(te_g)),
                "thorngren18_4p": {"rmse": rmse(r_tf_g), "smad": smad(r_tf_g)},
                "c13_2p": {"rmse": rmse(r_c13_g), "smad": smad(r_c13_g)},
                "boot": b_tf,
            }
            print(f"  Giants-only (M>=95 M_E, N={len(te_g)}): Thorngren18 hinge (4p) RMSE={rmse(r_tf_g):.4f}/sMAD={smad(r_tf_g):.4f} vs unified C13 (2p) RMSE={rmse(r_c13_g):.4f}/sMAD={smad(r_c13_g):.4f} (dRMSE={b_tf['d_rmse']:+.4f}, p={b_tf['p_rmse']:.4f})")
            # Regime breakdown on blind 2022+!
            reg = {}
            print("  Regime breakdown (blind 2022-2026):")
            for rlbl, lo, hi in [("lt15_ME", 0.05, 15.0), ("15_95_ME", 15.0, 95.0), ("gt95_ME", 95.0, 4100.0)]:
                msk = ((d_te["pl_bmasse"] >= lo) & (d_te["pl_bmasse"] < hi)).to_numpy()
                reg[rlbl] = {
                    "N": int(msk.sum()),
                    **{nm: {"rmse": rmse(res[nm][msk]), "smad": smad(res[nm][msk])} for nm in ["B3_ChenKipping", "B4_Weiss13", "B5_BrokenPL_S8p", "C13_logS_2p", "C13_tau_2p", "C15_tau_3p"]},
                }
                print(
                    f"    {rlbl:10s} (N={msk.sum():3d}): CK={reg[rlbl]['B3_ChenKipping']['rmse']:.4f} | "
                    f"Weiss={reg[rlbl]['B4_Weiss13']['rmse']:.4f} | BPL8={reg[rlbl]['B5_BrokenPL_S8p']['rmse']:.4f} | "
                    f"C13_S={reg[rlbl]['C13_logS_2p']['rmse']:.4f} | C15_T={reg[rlbl]['C15_tau_3p']['rmse']:.4f}"
                )
            dom_obj["regimes"] = reg
        if key == "solar_system":
            ss_rows = []
            for i, row in ss.iterrows():
                r_true = float(row["pl_rade"])
                r_c15 = float(10 ** pred_c15_tau(ss.iloc[[i]], f["C15_tau_3p"])[0])
                r_ck = float(10 ** pred_b3_ck(ss.iloc[[i]], f["B3_ChenKipping"])[0])
                r_pl = float(10 ** pred_b1_pl(ss.iloc[[i]], f["B1_PowerLaw"])[0])
                ss_rows.append({
                    "planet": row["pl_name"], "M_E": float(row["pl_bmasse"]), "R_true": r_true,
                    "R_PL": r_pl, "R_CK17": r_ck, "R_C15": r_c15,
                    "pct_err_C15": (r_c15 / r_true - 1.0) * 100.0,
                })
            abs_pct = [abs(x["pct_err_C15"]) for x in ss_rows]
            dom_obj["planets"] = ss_rows
            dom_obj["c15_median_abs_pct_err"] = float(np.median(abs_pct))
            print(f"  Solar System C=15 median |% error| = {np.median(abs_pct):.1f}% (sMAD={met['C15_tau_3p']['smad']:.4f}, RMSE={met['C15_tau_3p']['rmse']:.4f}; PowerLaw RMSE={met['B1_PowerLaw']['rmse']:.4f})")
        domains[key] = dom_obj
    results["domains"] = domains

    # 4. Deterministic 7-Bin Empirical Irradiation Slope Check (d logR / d logS & d logR / d tau)
    # Using exact analytical OLS SEs -> 100% deterministic across runs!
    print("\n=== 4. 7-Bin Empirical Partial Irradiation Slopes (Deterministic Analytical OLS SEs) ===")
    bins = [(-1.3, 0.6), (0.6, 1.15), (1.15, 1.55), (1.55, 2.0), (2.0, 2.45), (2.45, 2.85), (2.85, 3.65)]
    a_s, b_s = fit_pre["C13_logS_2p"]
    w_th = fit_pre["B4_Weiss13"]
    bin_rows = []
    for lo, hi in bins:
        sub = exo[(exo["m"] >= lo) & (exo["m"] < hi)]
        sl_s, se_s = ols_slope_and_se(sub, "s")
        sl_t, se_t = ols_slope_and_se(sub, "tau")
        # For C=13 (tanh[a(m^3 + p)] + b*s): at fixed star (M_*, T_eff), dp/ds = -3/4 (Kepler + L ~ const),
        # so effective d(logR)/d(logS) = b - (3/4)*a*sech^2(a*(m^3 + p))!
        # At fixed (m, p), partial d(logR)/d(logS) = +b, while partial d(logR)/d(logP) = +a*sech^2(a*(m^3+p))!
        mm = float(np.median(sub["m"]))
        pm = float(np.median(sub["p"]))
        sech2_13 = 1.0 / (np.cosh(np.clip(a_s * (mm ** 3 + pm), -20, 20)) ** 2)
        pred_c13_eff_s = float(b_s - 0.75 * a_s * sech2_13)
        pred_weiss_s = float(w_th[2] if mm < np.log10(150.0) else w_th[5])
        # Also empirical partial slope with respect to log10 P (at fixed m, s)!
        Xp = np.column_stack([np.ones(len(sub)), sub["m"].to_numpy(), sub["s"].to_numpy(), sub["p"].to_numpy()])
        yp = sub["logR"].to_numpy()
        bp_ols = np.linalg.lstsq(Xp, yp, rcond=None)[0]
        s2p = float(np.sum((yp - Xp @ bp_ols) ** 2) / max(len(yp) - 4, 1))
        covp = s2p * np.linalg.inv(Xp.T @ Xp)
        sl_p_given_s = float(bp_ols[3]); se_p_given_s = float(np.sqrt(covp[3, 3]))
        pred_c13_p = float(a_s * sech2_13)
        bin_rows.append({
            "lo": lo, "hi": hi, "m_med": mm, "p_med": pm, "N": int(len(sub)),
            "emp_dR_dS": sl_s, "se_dR_dS": se_s,
            "pred_C13_eff_dR_dS": pred_c13_eff_s, "pred_Weiss_dR_dS": pred_weiss_s,
            "emp_dR_dP_given_S": sl_p_given_s, "se_dR_dP_given_S": se_p_given_s,
            "pred_C13_dR_dP": pred_c13_p,
            "emp_dR_dtau": sl_t, "se_dR_dtau": se_t,
        })
        print(
            f"  m in [{lo:+.2f},{hi:+.2f}] (N={len(sub):3d}): "
            f"dR/dS={sl_s:+.4f}±{se_s:.4f} (C13_eff={pred_c13_eff_s:+.4f}, Weiss={pred_weiss_s:+.4f}) | "
            f"dR/dP|S={sl_p_given_s:+.4f}±{se_p_given_s:.4f} (C13={pred_c13_p:+.4f})"
        )

    bdf = pd.DataFrame(bin_rows)
    # Chi^2 for dR/dS (all 7 bins)
    ws = 1.0 / (bdf["se_dR_dS"].to_numpy() ** 2)
    fmean_s = float(np.sum(ws * bdf["emp_dR_dS"]) / np.sum(ws))
    chi2_s_flat = float(np.sum(ws * (bdf["emp_dR_dS"] - fmean_s) ** 2))
    chi2_s_c13 = float(np.sum(ws * (bdf["emp_dR_dS"] - bdf["pred_C13_eff_dR_dS"]) ** 2))
    chi2_s_weiss = float(np.sum(ws * (bdf["emp_dR_dS"] - bdf["pred_Weiss_dR_dS"]) ** 2))
    # Chi^2 for partial dR/dP | (m, s) (testing C=13's exact sech^2 period-turnoff mechanism!)
    wp = 1.0 / (bdf["se_dR_dP_given_S"].to_numpy() ** 2)
    fmean_p = float(np.sum(wp * bdf["emp_dR_dP_given_S"]) / np.sum(wp))
    chi2_p_zero = float(np.sum(wp * (bdf["emp_dR_dP_given_S"] ** 2)))
    chi2_p_flat = float(np.sum(wp * (bdf["emp_dR_dP_given_S"] - fmean_p) ** 2))
    chi2_p_c13 = float(np.sum(wp * (bdf["emp_dR_dP_given_S"] - bdf["pred_C13_dR_dP"]) ** 2))
    print(f"  -> 7-bin dR/dS chi^2   : Flat={chi2_s_flat:.1f} | Weiss+13={chi2_s_weiss:.1f} | C13_eff={chi2_s_c13:.1f}")
    print(f"  -> 7-bin dR/dP|S chi^2 : Zero={chi2_p_zero:.1f} | Flat={chi2_p_flat:.1f} | C13 a*sech^2={chi2_p_c13:.1f} (Delta chi^2 vs flat = {chi2_p_flat - chi2_p_c13:+.1f}!!)")
    results["binned_slopes"] = {
        "rows": bin_rows,
        "chi2_dR_dS": {"flat_mean": fmean_s, "flat": chi2_s_flat, "weiss13": chi2_s_weiss, "c13_eff": chi2_s_c13},
        "chi2_dR_dP_given_S": {"flat_mean": fmean_p, "zero": chi2_p_zero, "flat": chi2_p_flat, "c13": chi2_p_c13, "delta_vs_flat": float(chi2_p_flat - chi2_p_c13)},
    }

    # 5. 200-Trial 1D Chen & Kipping + Transit-Depth Selection Mock Control (BOTH C=13 and C=15!)
    print("\n=== 5. 200-Trial 1D + Transit-Depth Selection Mock (depth >= 100 ppm) ===")
    th_ck = fit_pre["B3_ChenKipping"]
    y_1d = pred_b3_ck(exo, th_ck)
    st_rad_re = exo["st_rad"].to_numpy() * 109.076
    mock_c13_b, mock_c13_drmse, mock_c15_b, mock_c15_drmse = [], [], [], []
    mock_sl_p_low, mock_sl_s_hi = [], []
    for _ in range(200):
        ysim = y_1d + rng.normal(0.0, 0.105, size=len(exo))
        keep = ((10.0 ** ysim / st_rad_re) ** 2) * 1e6 >= 100.0
        dm = exo.loc[keep].copy()
        dm["logR"] = ysim[keep]
        tr_m = dm[dm["disc_year"] <= 2021]
        te_m = dm[(dm["disc_year"] >= 2022) & (~dm["hostname"].isin(set(tr_m["hostname"])))]
        ytr_m, yte_m = tr_m["logR"].to_numpy(), te_m["logR"].to_numpy()
        p_ck_m = least_squares(lambda th: pred_b3_ck(tr_m, th) - ytr_m, th_ck, bounds=MODELS["B3_ChenKipping"][2], max_nfev=1500).x
        p_13_m = least_squares(lambda th: pred_c13_s(tr_m, th) - ytr_m, [0.19, 0.0], max_nfev=1500).x
        p_15_m = least_squares(lambda th: pred_c15_tau(tr_m, th) - ytr_m, [0.19, 1.85, 0.0], max_nfev=1500).x
        r_ck = rmse(yte_m - pred_b3_ck(te_m, p_ck_m))
        r_13 = rmse(yte_m - pred_c13_s(te_m, p_13_m))
        r_15 = rmse(yte_m - pred_c15_tau(te_m, p_15_m))
        mock_c13_b.append(float(p_13_m[1]))
        mock_c13_drmse.append(r_13 - r_ck)
        mock_c15_b.append(float(p_15_m[2]))
        mock_c15_drmse.append(r_15 - r_ck)
        s_lo = dm[(dm["m"] >= 0.6) & (dm["m"] < 1.15)]
        s_hi = dm[(dm["m"] >= 2.0) & (dm["m"] < 2.45)]
        mock_sl_p_low.append(ols_slope_and_se(s_lo, "p")[0])
        mock_sl_s_hi.append(ols_slope_and_se(s_hi, "s")[0])

    real_13_drmse = domains["temporal_2022plus"]["bootstrap"]["C13_logS_2p"]["B3_ChenKipping"]["d_rmse"]
    real_15_drmse = domains["temporal_2022plus"]["bootstrap"]["C15_tau_3p"]["B3_ChenKipping"]["d_rmse"]
    mock_out = {
        "n_trials": 200,
        "c13_b_mock": [float(np.mean(mock_c13_b)), float(np.std(mock_c13_b))],
        "c13_b_real": float(fit_pre["C13_logS_2p"][1]),
        "c13_drmse_mock": [float(np.mean(mock_c13_drmse)), float(np.std(mock_c13_drmse))],
        "c13_drmse_real": float(real_13_drmse),
        "c13_drmse_z": float((real_13_drmse - np.mean(mock_c13_drmse)) / np.std(mock_c13_drmse)),
        "c15_b_mock": [float(np.mean(mock_c15_b)), float(np.std(mock_c15_b))],
        "c15_b_real": float(fit_pre["C15_tau_3p"][2]),
        "c15_drmse_mock": [float(np.mean(mock_c15_drmse)), float(np.std(mock_c15_drmse))],
        "c15_drmse_real": float(real_15_drmse),
        "mock_dR_dP_subnep": [float(np.mean(mock_sl_p_low)), float(np.std(mock_sl_p_low))],
        "mock_dR_dS_hj": [float(np.mean(mock_sl_s_hi)), float(np.std(mock_sl_s_hi))],
    }
    print(f"  C=13 (logS): mock b={mock_out['c13_b_mock'][0]:+.4f}±{mock_out['c13_b_mock'][1]:.4f} (real={mock_out['c13_b_real']:+.4f}) | mock dRMSE={mock_out['c13_drmse_mock'][0]:+.4f}±{mock_out['c13_drmse_mock'][1]:.4f} vs real={real_13_drmse:+.4f} ({mock_out['c13_drmse_z']:.1f} sigma!)")
    print(f"  C=15 (tau) : mock b={mock_out['c15_b_mock'][0]:+.4f}±{mock_out['c15_b_mock'][1]:.4f} (real={mock_out['c15_b_real']:+.4f}, note ceiling absorption!) | mock dRMSE={mock_out['c15_drmse_mock'][0]:+.4f}±{mock_out['c15_drmse_mock'][1]:.4f} vs real={real_15_drmse:+.4f}")
    results["transit_selection_mock"] = mock_out

    if args.out_json is not None:
        args.out_json.parent.mkdir(parents=True, exist_ok=True)
        args.out_json.write_text(json.dumps(results, indent=2))
        print(f"\nSaved complete JSON results to {args.out_json}")


if __name__ == "__main__":
    main()
