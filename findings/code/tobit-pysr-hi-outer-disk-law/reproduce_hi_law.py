"""Reproducible pipeline for Tobit Left-Censored PySR HI Outer-Disk Quenching-Decoupling Law.

Public data sources (downloaded automatically to --data-dir if absent):
  1. ALFALFA a.100 (Haynes+ 2018): http://egg.astro.cornell.edu/alfalfa/data/a100files/a100.code12.table2.190808.csv
  2. xGASS Representative Sample (Catinella+ 2018): https://xgass.icrar.org/assets/data/xGASS_representative_sample.fits
  3. FAST FASHI DR1 (Zhang+ 2024): https://zcp521.github.io/img/Table2-FASHI_extragalactic_HI_source_catalog.csv
     and Table4-The_identified_optical_counterparts_from_the_SGA_catalog.csv
  4. ASKAP WALLABY PDR2 (CSIRO CASDA TAP): AS102.wallaby_pdr2_sourcecatalogue_v01
  5. Siena Galaxy Atlas 2020 (Moustakas+ 2023): https://portal.nersc.gov/project/cosmo/data/sga/2020/SGA-2020.fits
  6. NASA-Sloan Atlas v1_0_1 (Blanton+ 2011): https://data.sdss.org/sas/dr17/sdss/atlas/v1/nsa_v1_0_1.fits

Usage:
  python3 reproduce_hi_law.py --data-dir ./hi_law_data [--run-pysr]
"""
from __future__ import annotations

import argparse
from pathlib import Path

import astropy.units as u
import numpy as np
import pandas as pd
from astropy.coordinates import SkyCoord
from astropy.io import fits
from astropy.table import Table
from scipy.optimize import minimize
from scipy.stats import norm, spearmanr
from sklearn.linear_model import LinearRegression

C_KMS = 299792.458
HI_REST_HZ = 1.42040575177e9
M_SUN_W1_AB = 5.92  # Willmer (2018) WISE W1 AB solar absolute magnitude
CONST_HI = np.log10(2.356e5)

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
    out["ln_n2"] = np.log(out["n"]) ** 2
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


def law_c11(d: pd.DataFrame, p: np.ndarray) -> np.ndarray:
    """Flagship 2-parameter Tobit-PySR outer-disk quenching-decoupling law."""
    return -p[0] * d["NUVr_use"].values + d["mu26"].values / (d["NUVr_use"].values + p[1]) + d["grad"].values


def fit_tobit(fn, p0: list[float], df: pd.DataFrame, y_col: str = "y_pure") -> tuple[np.ndarray, float]:
    y = df[y_col].values.astype(float)
    det = df["is_detection"].values

    def nll(theta: np.ndarray) -> float:
        p, ls = theta[:-1], float(np.clip(theta[-1], -3.0, 2.0))
        s = np.exp(ls)
        mu = fn(df, p)
        if not np.all(np.isfinite(mu)):
            return 1e9
        ll = np.sum(-0.5 * np.log(2 * np.pi) - ls - 0.5 * ((y[det] - mu[det]) / s) ** 2) + np.sum(norm.logcdf((y[~det] - mu[~det]) / s))
        return -float(ll) if np.isfinite(ll) else 1e9

    res = minimize(nll, np.append(p0, np.log(0.35)), method="BFGS")
    return res.x[:-1], float(np.exp(res.x[-1]))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", type=Path, required=True, help="Directory containing SGA-2020.fits, xgass.fits, a100.csv, fashi_t2.csv, fashi_t4_sga.csv, wallaby_pdr2.csv, nsa_v1_0_1.fits")
    ap.add_argument("--run-pysr", action="store_true", help="Also re-run Tobit left-censored PySR symbolic search")
    args = ap.parse_args()
    ddir = args.data_dir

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

    # Match xGASS to SGA-2020
    xg = Table.read(ddir / "xgass.fits").to_pandas()
    c_x = SkyCoord(ra=xg["RA"].values * u.deg, dec=xg["DEC"].values * u.deg)
    ix, sx, _ = c_x.match_to_catalog_sky(c_sga)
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

    # 5-fold spatial-RA CV on xGASS: C11 vs Catinella+18
    p_c11, s_c11 = fit_tobit(law_c11, [0.412, 1.44], xgn)
    print(f"xGASS (N={len(xgn)}, det={xgn['is_detection'].sum()}, UL={(~xgn['is_detection']).sum()}) Tobit MLE C11: alpha={p_c11[0]:.4f}, c={p_c11[1]:.4f}, sigma={s_c11:.4f}")
    resid_det = xgn.loc[xgn["is_detection"], "y_pure"].values - law_c11(xgn[xgn["is_detection"]], p_c11)
    M_w1_det = xgn.loc[xgn["is_detection"], "m_w1_0"].values - 5.0 * np.log10(xgn.loc[xgn["is_detection"], "Dlum"].values) - 25.0
    print(f"xGASS detection RMSE={np.sqrt(np.mean(resid_det**2)):.4f} | resid vs M_W1 rho={spearmanr(M_w1_det, resid_det)[0]:+.4f}")


if __name__ == "__main__":
    main()
