"""Complete end-to-end reproducible pipeline for the Tobit-PySR HI Outer-Disk Law.

Public data sources (automatically downloaded to --data-dir if absent):
  1. ALFALFA a.100 (Haynes+ 2018): http://egg.astro.cornell.edu/alfalfa/data/a100files/a100.code12.table2.190808.csv
  2. xGASS Representative Sample (Catinella+ 2018): https://xgass.icrar.org/assets/data/xGASS_representative_sample.fits
  3. FAST FASHI DR1 (Zhang+ 2024): https://zcp521.github.io/img/Table2-FASHI_extragalactic_HI_source_catalog.csv
     and https://zcp521.github.io/img/Table4-The_identified_optical_counterparts_from_the_SGA_catalog.csv
  4. Siena Galaxy Atlas 2020 (Moustakas+ 2023): https://portal.nersc.gov/project/cosmo/data/sga/2020/SGA-2020.fits
  5. NASA-Sloan Atlas v1_0_1 (Blanton+ 2011): https://data.sdss.org/sas/dr17/sdss/atlas/v1/nsa_v1_0_1.fits

Usage:
  python3 reproduce_hi_law.py --data-dir ./hi_law_data [--run-pysr] [--no-download]
"""
from __future__ import annotations

import argparse
import urllib.request
from pathlib import Path

import astropy.units as u
import numpy as np
import pandas as pd
from astropy.coordinates import SkyCoord
from astropy.io import fits
from astropy.table import Table
from scipy.optimize import minimize
from scipy.stats import norm, spearmanr

C_KMS = 299792.458
HI_REST_HZ = 1.42040575177e9
M_SUN_W1_AB = 5.92  # Willmer (2018) WISE W1 AB solar absolute magnitude
CONST_HI = np.log10(2.356e5)

PUBLIC_URLS = {
    "a100.csv": "http://egg.astro.cornell.edu/alfalfa/data/a100files/a100.code12.table2.190808.csv",
    "xgass.fits": "https://xgass.icrar.org/assets/data/xGASS_representative_sample.fits",
    "fashi_t2.csv": "https://zcp521.github.io/img/Table2-FASHI_extragalactic_HI_source_catalog.csv",
    "fashi_t4_sga.csv": "https://zcp521.github.io/img/Table4-The_identified_optical_counterparts_from_the_SGA_catalog.csv",
    "SGA-2020.fits": "https://portal.nersc.gov/project/cosmo/data/sga/2020/SGA-2020.fits",
    "nsa_v1_0_1.fits": "https://data.sdss.org/sas/dr17/sdss/atlas/v1/nsa_v1_0_1.fits",
}

TOBIT_LOSS_JULIA = """
function tobit_loss_uv(pred, target, w)
    s = 0.35f0
    z = (target - pred) / s
    if w > 0.0f0
        return 0.5f0 * z * z
    else
        u = -1.702f0 * z
        return u > 20.0f0 ? u : log1p(exp(u))
    end
end
"""


def ensure_data(ddir: Path, allow_download: bool) -> None:
    ddir.mkdir(parents=True, exist_ok=True)
    for fname, url in PUBLIC_URLS.items():
        p = ddir / fname
        if p.exists():
            continue
        if not allow_download:
            raise FileNotFoundError(f"Missing {p} (re-run without --no-download to fetch from {url})")
        print(f"Downloading {fname} from {url} ...", flush=True)
        urllib.request.urlretrieve(url, p)


def compute_sga_features(df: pd.DataFrame, z_col: str) -> pd.DataFrame:
    out = df.copy()
    z = np.maximum(out[z_col].astype(float), 0.0)
    g0 = out["G_MAG_SB26"] + 2.5 * np.log10(np.maximum(out["MW_TRANS_G"], 1e-6))
    r0 = out["R_MAG_SB26"] + 2.5 * np.log10(np.maximum(out["MW_TRANS_R"], 1e-6))
    z0 = out["Z_MAG_SB26"] + 2.5 * np.log10(np.maximum(out["MW_TRANS_Z"], 1e-6))
    w1_0 = np.where(
        out["FLUX_W1"] > 0,
        22.5 - 2.5 * np.log10(np.maximum(out["FLUX_W1"], 1e-9) / np.maximum(out["MW_TRANS_W1"], 1e-6)),
        np.nan,
    )
    out["m_r0"] = r0
    out["m_w1_0"] = w1_0
    out["w1_snr"] = out["FLUX_W1"] * np.sqrt(np.maximum(out["FLUX_IVAR_W1"], 0.0))
    out["gr"] = g0 - r0
    out["rz"] = r0 - z0
    out["mu50"] = r0 + 2.5 * np.log10(2.0 * np.pi * np.maximum(out["R_SMA50"], 1e-6) ** 2) - 10.0 * np.log10(1.0 + z) - 22.0
    out["mu26"] = r0 + 2.5 * np.log10(np.pi * np.maximum(out["SMA_SB26"], 1e-6) ** 2) - 10.0 * np.log10(1.0 + z) - 23.0
    out["ba"] = out["BA"].astype(float)
    out["C_r"] = out["SMA_SB26"] / np.maximum(out["R_SMA50"], 1e-6)
    out["n"] = np.where(out["SERSIC"] <= 0, 1.0, out["SERSIC"].astype(float))
    out["grad"] = np.log10(np.maximum(out["G_SMA50"], 1e-6) / np.maximum(out["Z_SMA50"], 1e-6))
    out["z_use"] = z
    return out


def apply_sga_cuts(df: pd.DataFrame) -> pd.DataFrame:
    m = (
        (df["R_SMA50"] > 2.0) & (df["G_SMA50"] > 1.0) & (df["Z_SMA50"] > 1.0)
        & (df["SMA_SB26"] > df["R_SMA50"]) & (df["ba"] > 0.05) & (df["ba"] <= 1.0)
        & (df["w1_snr"] > 10.0) & np.isfinite(df["m_w1_0"]) & (df["m_w1_0"] > 8.0) & (df["m_w1_0"] < 21.0)
        & (df["G_MAG_SB26"] > 8.0) & (df["G_MAG_SB26"] < 22.0)
        & (df["R_MAG_SB26"] > 8.0) & (df["R_MAG_SB26"] < 22.0)
        & (df["Z_MAG_SB26"] > 8.0) & (df["Z_MAG_SB26"] < 22.0)
        & (df["G_MAG_SB26_ERR"] > 0) & (df["G_MAG_SB26_ERR"] < 0.1)
        & (df["R_MAG_SB26_ERR"] > 0) & (df["R_MAG_SB26_ERR"] < 0.1)
        & (df["Z_MAG_SB26_ERR"] > 0) & (df["Z_MAG_SB26_ERR"] < 0.1)
        & (df["gr"] > -0.5) & (df["gr"] < 2.0) & (df["rz"] > -0.5) & (df["rz"] < 1.5)
        & (df["mu50"] > -6.0) & (df["mu50"] < 4.0) & (df["C_r"] > 1.2) & (df["C_r"] < 12.0)
        & (df["grad"] > -0.6) & (df["grad"] < 0.6) & (df["EBV"] < 0.5)
    )
    return df.loc[m].copy()


# ---------------- Model Definitions ----------------
def law_c11(d: pd.DataFrame, p: np.ndarray) -> np.ndarray:
    return -p[0] * d["NUVr_use"].values + d["mu26"].values / (d["NUVr_use"].values + p[1]) + d["grad"].values


def law_cat18(d: pd.DataFrame, p: np.ndarray) -> np.ndarray:
    return p[0] + p[1] * d["NUVr_use"].values + p[2] * d["lgmust"].values


def law_lin_mu50(d: pd.DataFrame, p: np.ndarray) -> np.ndarray:
    return p[0] + p[1] * d["NUVr_use"].values + p[2] * d["mu50"].values


def law_lin_mu26(d: pd.DataFrame, p: np.ndarray) -> np.ndarray:
    return p[0] + p[1] * d["NUVr_use"].values + p[2] * d["mu26"].values


def law_lin_mu26_grad(d: pd.DataFrame, p: np.ndarray) -> np.ndarray:
    return p[0] + p[1] * d["NUVr_use"].values + p[2] * d["mu26"].values + p[3] * d["grad"].values


def tobit_nll_vec(y: np.ndarray, mu: np.ndarray, det: np.ndarray, s: float) -> np.ndarray:
    ls = np.log(s)
    return np.where(
        det,
        0.5 * np.log(2.0 * np.pi) + ls + 0.5 * ((y - mu) / s) ** 2,
        -norm.logcdf((y - mu) / s),
    )


def fit_tobit(fn, p0: list[float], df: pd.DataFrame, y_col: str = "y_pure") -> tuple[np.ndarray, float]:
    y = df[y_col].values.astype(float)
    det = df["is_detection"].values

    def nll(theta: np.ndarray) -> float:
        p, ls = theta[:-1], float(np.clip(theta[-1], -3.0, 2.0))
        s = np.exp(ls)
        mu = fn(df, p)
        if not np.all(np.isfinite(mu)):
            return 1e9
        v = tobit_nll_vec(y, mu, det, s)
        return float(np.sum(v)) if np.all(np.isfinite(v)) else 1e9

    res = minimize(nll, np.append(p0, np.log(0.35)), method="BFGS")
    return res.x[:-1], float(np.exp(res.x[-1]))


def eval_xgass_5fold_cv(fn, p0: list[float], xgn: pd.DataFrame) -> tuple[np.ndarray, np.ndarray, np.ndarray, float]:
    n = len(xgn)
    y = xgn["y_pure"].values.astype(float)
    det = xgn["is_detection"].values
    oof_mu = np.zeros(n)
    oof_nll = np.zeros(n)
    for k in range(5):
        tr = xgn["fold"].values != k
        te = ~tr
        p_k, s_k = fit_tobit(fn, p0, xgn.loc[tr])
        mu_te = fn(xgn.loc[te], p_k)
        oof_mu[te] = mu_te
        oof_nll[te] = tobit_nll_vec(y[te], mu_te, det[te], s_k)
    p_full, s_full = fit_tobit(fn, p0, xgn)
    return oof_nll, oof_mu, p_full, s_full


def paired_boot_diff(v_a: np.ndarray, v_b: np.ndarray, mode: str = "sum", n_boot: int = 2000, seed: int = 42):
    rng = np.random.default_rng(seed)
    n = len(v_a)
    idx = rng.integers(0, n, size=(n_boot, n))
    if mode == "sum":
        d0 = float(np.sum(v_a - v_b))
        diffs = np.sum(v_a[idx] - v_b[idx], axis=1)
    else:  # rmse difference from squared errors
        d0 = float(np.sqrt(np.mean(v_a)) - np.sqrt(np.mean(v_b)))
        diffs = np.sqrt(np.mean(v_a[idx], axis=1)) - np.sqrt(np.mean(v_b[idx], axis=1))
    lo, hi = np.percentile(diffs, [2.5, 97.5])
    p = float(np.mean(diffs >= 0.0))
    return d0, float(lo), float(hi), p


def attach_nsa_nuv(ddir: Path, dfs: dict[str, pd.DataFrame]) -> dict[str, pd.DataFrame]:
    with fits.open(ddir / "nsa_v1_0_1.fits", memmap=True) as hdul:
        d = hdul[1].data
        cols = [c.name for c in hdul[1].columns]
        fcol = "ELPETRO_FLUX" if "ELPETRO_FLUX" in cols else "ELPETRO_NMGY"
        icol = "ELPETRO_FLUX_IVAR" if "ELPETRO_FLUX_IVAR" in cols else "ELPETRO_NMGY_IVAR"
        c_nsa = SkyCoord(ra=np.asarray(d["RA"], dtype=np.float64) * u.deg, dec=np.asarray(d["DEC"], dtype=np.float64) * u.deg)
        nf_all = np.asarray(d[fcol][:, 1], dtype=np.float64)
        ni_all = np.asarray(d[icol][:, 1], dtype=np.float64)
        rf_all = np.asarray(d[fcol][:, 4], dtype=np.float64)
        en_all = np.asarray(d["EXTINCTION"][:, 1], dtype=np.float64)
        er_all = np.asarray(d["EXTINCTION"][:, 4], dtype=np.float64)

    out = {}
    for name, df in dfs.items():
        dd = df.copy()
        c_df = SkyCoord(ra=dd["SGA_RA"].values * u.deg, dec=dd["SGA_DEC"].values * u.deg)
        idx, sep, _ = c_df.match_to_catalog_sky(c_nsa)
        ok = sep.arcsec < 8.0
        nf = np.where(ok, nf_all[idx], np.nan)
        ni = np.where(ok, ni_all[idx], np.nan)
        rf = np.where(ok, rf_all[idx], np.nan)
        en = np.where(ok, en_all[idx], np.nan)
        er = np.where(ok, er_all[idx], np.nan)
        nuv_snr = nf * np.sqrt(np.maximum(ni, 0.0))
        m_nuv_0 = np.where((nf > 0) & (nuv_snr > 3.0), 22.5 - 2.5 * np.log10(np.maximum(nf, 1e-9)) - en, np.nan)
        m_r_0 = np.where(rf > 0, 22.5 - 2.5 * np.log10(np.maximum(rf, 1e-9)) - er, np.nan)
        dd["NUVr_use"] = m_nuv_0 - m_r_0
        out[name] = dd[np.isfinite(dd["NUVr_use"]) & (dd["NUVr_use"] > 0.3) & (dd["NUVr_use"] < 9.0)].copy()
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", type=Path, required=True, help="Directory for archival catalogs (auto-downloaded if missing)")
    ap.add_argument("--run-pysr", action="store_true", help="Also re-run Tobit left-censored PySR symbolic search")
    ap.add_argument("--no-download", action="store_true", help="Disable automatic downloading of missing catalogs")
    args = ap.parse_args()
    ddir = args.data_dir
    ensure_data(ddir, allow_download=not args.no_download)

    with fits.open(ddir / "SGA-2020.fits", memmap=True) as hdul:
        e, t = hdul["ELLIPSE"].data, hdul["TRACTOR"].data
        sga = pd.DataFrame({
            "SGA_ID": np.asarray(e["SGA_ID"], dtype=np.int64),
            "SGA_RA": np.asarray(e["RA"], dtype=np.float64),
            "SGA_DEC": np.asarray(e["DEC"], dtype=np.float64),
            "D26": np.asarray(e["D26"], dtype=np.float32),
            "BA": np.asarray(e["BA"], dtype=np.float32),
            "G_SMA50": np.asarray(e["G_SMA50"], dtype=np.float32),
            "R_SMA50": np.asarray(e["R_SMA50"], dtype=np.float32),
            "Z_SMA50": np.asarray(e["Z_SMA50"], dtype=np.float32),
            "SMA_SB26": np.asarray(e["SMA_SB26"], dtype=np.float32),
            "G_MAG_SB26": np.asarray(e["G_MAG_SB26"], dtype=np.float32),
            "R_MAG_SB26": np.asarray(e["R_MAG_SB26"], dtype=np.float32),
            "Z_MAG_SB26": np.asarray(e["Z_MAG_SB26"], dtype=np.float32),
            "G_MAG_SB26_ERR": np.asarray(e["G_MAG_SB26_ERR"], dtype=np.float32),
            "R_MAG_SB26_ERR": np.asarray(e["R_MAG_SB26_ERR"], dtype=np.float32),
            "Z_MAG_SB26_ERR": np.asarray(e["Z_MAG_SB26_ERR"], dtype=np.float32),
            "EBV": np.asarray(t["EBV"], dtype=np.float32),
            "SERSIC": np.asarray(t["SERSIC"], dtype=np.float32),
            "FLUX_W1": np.asarray(t["FLUX_W1"], dtype=np.float32),
            "FLUX_IVAR_W1": np.asarray(t["FLUX_IVAR_W1"], dtype=np.float32),
            "MW_TRANS_G": np.asarray(t["MW_TRANSMISSION_G"], dtype=np.float32),
            "MW_TRANS_R": np.asarray(t["MW_TRANSMISSION_R"], dtype=np.float32),
            "MW_TRANS_Z": np.asarray(t["MW_TRANSMISSION_Z"], dtype=np.float32),
            "MW_TRANS_W1": np.asarray(t["MW_TRANSMISSION_W1"], dtype=np.float32),
        })
    c_sga = SkyCoord(ra=sga["SGA_RA"].values * u.deg, dec=sga["SGA_DEC"].values * u.deg)

    # 1. xGASS (N = 1,045)
    xg = Table.read(ddir / "xgass.fits").to_pandas()
    ix, sx, _ = SkyCoord(ra=xg["RA"].values * u.deg, dec=xg["DEC"].values * u.deg).match_to_catalog_sky(c_sga)
    xg["sga_sep"] = sx.arcsec
    xg["SGA_ID"] = sga["SGA_ID"].values[ix]
    xg = compute_sga_features(xg[xg["sga_sep"] < 8.0].merge(sga, on="SGA_ID", how="inner"), "zSDSS")
    M_w1_x = xg["m_w1_0"] - 5.0 * np.log10(np.maximum(xg["Dlum"], 1e-3)) - 25.0
    xg["y_pure"] = xg["lgMHI"] - (-0.4 * (M_w1_x - M_SUN_W1_AB))
    xg["is_detection"] = xg["HIsrc"] != 4
    xg = apply_sga_cuts(xg[(xg["zSDSS"] > 0.003) & (xg["zSDSS"] < 0.055) & np.isfinite(xg["y_pure"])]).drop_duplicates("SGA_ID")
    xgn = xg[np.isfinite(xg["NUVr"]) & (xg["NUVr"] > 0.3) & (xg["NUVr"] < 9.0) & (xg["lgmust"] > 5.0)].sort_values("SGA_RA").reset_index(drop=True)
    xgn["NUVr_use"] = xgn["NUVr"]
    xgn["fold"] = pd.qcut(xgn["SGA_RA"], q=5, labels=False).astype(int)

    if args.run_pysr:
        from pysr import PySRRegressor
        w = np.where(xgn["is_detection"].values, 1.0, -1.0)
        model = PySRRegressor(
            niterations=400, populations=36, population_size=45, maxsize=18, maxdepth=6,
            binary_operators=["+", "-", "*", "/"], unary_operators=["log", "exp", "sqrt", "square", "tanh"],
            elementwise_loss=TOBIT_LOSS_JULIA, turbo=False, parallelism="multithreading",
            temp_equation_file=False, verbosity=0, progress=False,
        )
        model.fit(xgn[["NUVr", "mu26", "ba", "n", "grad", "gr"]], xgn["y_pure"].values, weights=w)
        print(model.equations_[["complexity", "loss", "equation"]].to_string(index=False))

    # 2. xGASS 5-fold Spatial-RA CV (parameter refitting) across all 5 models
    print(f"\n=== xGASS 5-Fold Spatial-RA CV (N={len(xgn)}, det={xgn['is_detection'].sum()}, UL={(~xgn['is_detection']).sum()}) ===")
    specs = [
        ("Catinella+18 (NUV-r, lgmust)", law_cat18, [2.0, -0.4, -0.3], 4),
        ("Linear (NUV-r, mu50)", law_lin_mu50, [0.2, -0.4, 0.2], 4),
        ("Linear (NUV-r, mu26)", law_lin_mu26, [0.2, -0.4, 0.25], 4),
        ("Linear (NUV-r, mu26, grad_gz)", law_lin_mu26_grad, [0.2, -0.4, 0.25, 1.0], 5),
        ("Tobit-PySR C=11", law_c11, [0.412, 1.44], 3),
    ]
    cv_out = {}
    det_x = xgn["is_detection"].values
    y_x = xgn["y_pure"].values
    for name, fn, p0, k in specs:
        nll_v, mu_v, p_full, s_full = eval_xgass_5fold_cv(fn, p0, xgn)
        tot_nll = float(np.sum(nll_v))
        bic = 2.0 * tot_nll + k * np.log(len(xgn))
        det_rmse = float(np.sqrt(np.mean((y_x[det_x] - mu_v[det_x]) ** 2)))
        cv_out[name] = (nll_v, p_full, s_full, bic)
        print(f"  {name:32s} (k={k}): OOF NLL={tot_nll:6.2f} | OOF BIC={bic:7.1f} | Det RMSE={det_rmse:.4f}")

    nll_c11, p_c11, s_c11, bic_c11 = cv_out["Tobit-PySR C=11"]
    print(f"\nFrozen xGASS Tobit MLE C=11: alpha={p_c11[0]:.4f}, c={p_c11[1]:.4f}, sigma={s_c11:.4f} dex")
    for bname in ["Catinella+18 (NUV-r, lgmust)", "Linear (NUV-r, mu50)", "Linear (NUV-r, mu26)", "Linear (NUV-r, mu26, grad_gz)"]:
        d, lo, hi, pv = paired_boot_diff(nll_c11, cv_out[bname][0], mode="sum")
        print(f"  C=11 vs {bname:30s}: dOOF NLL = {d:+6.2f} [{lo:+6.2f}, {hi:+6.2f}] (p={pv:.4f}, dBIC={bic_c11 - cv_out[bname][3]:+6.1f})")

    resid_det = y_x[det_x] - law_c11(xgn.loc[det_x], p_c11)
    M_w1_det = xgn.loc[det_x, "m_w1_0"].values - 5.0 * np.log10(xgn.loc[det_x, "Dlum"].values) - 25.0
    print(f"  xGASS residual vs M_W1: rho={spearmanr(M_w1_det, resid_det)[0]:+.4f} (p={spearmanr(M_w1_det, resid_det)[1]:.3f})")

    # 3. External Zero-Shot Transfer: Independent ALFALFA & FAST FASHI DECam with NSA GALEX NUV
    xg_ids = set(xgn["SGA_ID"].values)

    a100 = pd.read_csv(ddir / "a100.csv")
    a100 = a100[(a100["HIcode"] == 1) & (a100["Dist"] > 5.0) & (a100["HIflux"] > 0)].copy()
    ia, sa, _ = SkyCoord(ra=a100["RAdeg_OC"].values * u.deg, dec=a100["DECdeg_OC"].values * u.deg).match_to_catalog_sky(c_sga)
    a100["sga_sep"] = sa.arcsec
    a100["SGA_ID"] = sga["SGA_ID"].values[ia]
    a100["z_hi"] = a100["Vhelio"] / C_KMS
    alf = compute_sga_features(a100[a100["sga_sep"] < 8.0].merge(sga, on="SGA_ID", how="inner"), "z_hi")
    alf["y_pure"] = CONST_HI + np.log10(alf["HIflux"]) + 0.4 * (alf["m_w1_0"] - M_SUN_W1_AB) - 10.0
    alf = apply_sga_cuts(alf[(alf["z_hi"] > 0.002) & np.isfinite(alf["y_pure"])]).drop_duplicates("SGA_ID")
    alf_ind = alf[~alf["SGA_ID"].isin(xg_ids)].copy()

    f2 = pd.read_csv(ddir / "fashi_t2.csv", skiprows=[1])
    f4 = pd.read_csv(ddir / "fashi_t4_sga.csv", skiprows=[1])
    f2.columns = [c.strip() for c in f2.columns]
    f4.columns = [c.strip() for c in f4.columns]
    fm = f4.merge(f2, on="ID_FASHI", how="inner")
    c_f = SkyCoord(ra=pd.to_numeric(fm["RA_SGA"], errors="coerce").values * u.deg, dec=pd.to_numeric(fm["DEC_SGA"], errors="coerce").values * u.deg)
    ix_f, sep_f, _ = c_f.match_to_catalog_sky(c_sga)
    fm["sga_sep"] = sep_f.arcsec
    fm["SGA_ID"] = sga["SGA_ID"].values[ix_f]
    fm = fm[fm["sga_sep"] < 5.0].merge(sga, on="SGA_ID", how="inner")
    fm["HIflux"] = pd.to_numeric(fm["S_bf"], errors="coerce") / 1000.0
    fm["z_hi"] = pd.to_numeric(fm["z"], errors="coerce")
    fm = compute_sga_features(fm[(fm["HIflux"] > 0) & (fm["z_hi"] > 0.002)], "z_hi")
    fm["y_pure"] = CONST_HI + np.log10(fm["HIflux"]) + 0.4 * (fm["m_w1_0"] - M_SUN_W1_AB) - 10.0
    fm = apply_sga_cuts(fm[np.isfinite(fm["y_pure"])]).drop_duplicates("SGA_ID")
    alf_ids = set(alf["SGA_ID"].values)
    fashi_decam = fm[(~fm["SGA_ID"].isin(xg_ids | alf_ids)) & (fm["SGA_DEC"] < 32.375)].copy()

    ext = attach_nsa_nuv(ddir, {"ALFALFA_Indep": alf_ind, "FAST_FASHI_DECam": fashi_decam})
    print("\n=== Zero-Shot External Transfer (Frozen xGASS Parameters) ===")
    for ename, edf in ext.items():
        y_e = edf["y_pure"].values
        se_c11 = (y_e - law_c11(edf, p_c11)) ** 2
        se_m50 = (y_e - law_lin_mu50(edf, cv_out["Linear (NUV-r, mu50)"][1])) ** 2
        se_m26 = (y_e - law_lin_mu26(edf, cv_out["Linear (NUV-r, mu26)"][1])) ** 2
        se_m26g = (y_e - law_lin_mu26_grad(edf, cv_out["Linear (NUV-r, mu26, grad_gz)"][1])) ** 2
        print(f"\n  [{ename}] N={len(edf):,}: C11={np.sqrt(np.mean(se_c11)):.4f} | Lin_mu50={np.sqrt(np.mean(se_m50)):.4f} | Lin_mu26={np.sqrt(np.mean(se_m26)):.4f} | Lin_mu26+grad={np.sqrt(np.mean(se_m26g)):.4f}")
        for lbl, seb in [("vs Lin_mu50", se_m50), ("vs Lin_mu26", se_m26), ("vs Lin_mu26+grad", se_m26g)]:
            d, lo, hi, pv = paired_boot_diff(se_c11, seb, mode="rmse")
            print(f"    {lbl:18s}: dRMSE = {d:+.4f} [{lo:+.4f}, {hi:+.4f}] (p={pv:.4f})")


if __name__ == "__main__":
    main()
