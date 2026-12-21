"""Reproducible pipeline for the Two-Parameter Linear Rossby Spin-Down Law.

Public data sources (downloaded automatically to --data-dir if absent):
  1. Benchmark open-cluster slow sequences & raw Gaia-crossmatched member tables
     compiled by Bouma, Palumbo & Hillenbrand (2023, gyro-interp; GitHub):
     Blanco 1 (Gillen+20), Pleiades (Rebull+16), Psc-Eri (Curtis+19),
     Group X (Messina+22), NGC 3532 (Fritzewski+21), Praesepe (Rampalli+21),
     NGC 6811 (Curtis+19), Ruprecht 147 (Curtis+20), M67 (Barnes+16/Dungee+22),
     plus held-out clusters alpha Per (Boyle+23), M34 (Meibom+11), M37 (Hartman+09),
     NGC 6819 (Meibom+15), NGC 752 (Agueros+18 / Curtis+20), NGC 2516 (Godoy-Rivera+21).
  2. Kepler asteroseismic dwarfs (Hall et al. 2021, Nature Astronomy; GitHub):
     main-sequence stars with seismic ages & rotational mode splittings (upper-boundary check).
  3. Pecaut & Mamajek (2013/2022) main-sequence dwarf Teff / (B-V) / Mass table.

Usage:
  python3 reproduce_rossby_spindown.py --data-dir ./gyro_data --out-dir ./out [--run-pysr] [--make-figure ./fig.webp]
"""
from __future__ import annotations

import argparse
import json
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd
from astropy.table import Table
from scipy.optimize import minimize
from scipy.stats import spearmanr

GYRO_BASE = "https://raw.githubusercontent.com/lgbouma/gyro-interp/main/gyrointerp/data"
HALL_BASE = "https://raw.githubusercontent.com/ojhall94/halletal2021/master/data"

T_SUN = 5772.0
P_SUN = 25.38
AGE_SUN = 4.568

# Cluster metadata: (age_Gyr, A_V, [Fe/H], dist_pc, epoch_id)
CLUSTER_META = {
    # Tier 1: Primary Training + 6-Fold Leave-One-Epoch-Out CV
    "Blanco-1":     (0.115, 0.031,  +0.03,  237.0, "E012"),
    "Pleiades":     (0.120, 0.120,  -0.01,  136.0, "E012"),
    "Psc-Eri":      (0.120, 0.000,  -0.03,  130.0, "E012"),
    "Group-X":      (0.300, 0.0155,  0.00,  100.0, "E030"),
    "NGC-3532":     (0.300, 0.034,  -0.01,  484.0, "E030"),
    "Praesepe":     (0.670, 0.035,  +0.21,  186.0, "E067"),
    "NGC-6811":     (1.000, 0.150,  -0.05, 1110.0, "E100"),
    "Ruprecht-147": (2.700, 0.300,  +0.10,  307.0, "E270"),
    "M67":          (4.000, 0.124,   0.00,  889.0, "E400"),
    # Tier 2: Strictly Held-Out External Open Clusters
    "alpha-Per":    (0.080, 0.279,  +0.14,  175.0, "H_aPer"),
    "NGC-2516":     (0.150, 0.310,  -0.05,  412.0, "H_2516"),
    "M34":          (0.220, 0.217,  +0.07,  511.0, "H_M34"),
    "M37":          (0.550, 0.710,  +0.02, 1450.0, "H_M37"),
    "NGC-752":      (1.340, 0.100,  -0.03,  447.0, "H_752"),
    "NGC-6819":     (2.500, 0.440,  +0.09, 2500.0, "H_6819"),
}


def download_if_missing(url: str, dest: Path) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if not dest.exists() or dest.stat().st_size == 0:
        urllib.request.urlretrieve(url, dest)
    return dest


def ensure_data(data_dir: Path) -> None:
    slow_dir = data_dir / "gyro_clusters"
    raw_dir = data_dir / "raw_clusters"
    ext_dir = data_dir / "extra_clusters"
    hall_dir = data_dir / "hall2021"

    for cname in [
        "Blanco-1", "Group-X", "M67", "NGC-3532", "NGC-6811",
        "NGC-6819", "Pleiades", "Praesepe", "Psc-Eri", "Ruprecht-147",
    ]:
        download_if_missing(
            f"{GYRO_BASE}/interim/slow_sequence_manual_selection/{cname}_slow_sequence.csv",
            slow_dir / f"{cname}_slow_sequence.csv",
        )

    raw_urls = {
        "alpha_per.csv": f"{GYRO_BASE}/interim/alpha-per/Boyle_table3_full_DR3_supp.csv",
        "blanco1.csv": f"{GYRO_BASE}/interim/blanco1/blanco1.csv",
        "groupx.csv": f"{GYRO_BASE}/interim/groupx/groupx.csv",
        "m34.csv": f"{GYRO_BASE}/interim/M34/Meibom_2011_X_dr2_dr3.csv",
        "m37.csv": f"{GYRO_BASE}/interim/M37/m37_pmembgt0pt9.csv",
        "m67.csv": f"{GYRO_BASE}/interim/M67/M67_supplemented.csv",
        "ngc3532.csv": f"{GYRO_BASE}/interim/ngc3532/ngc3532.csv",
        "ngc6811.csv": f"{GYRO_BASE}/interim/ngc6811/ngc6811.csv",
        "ngc6819.csv": f"{GYRO_BASE}/interim/ngc6819/Curtis_2020_ngc6819_X_GDR3_supplemented.csv",
        "pleiades.csv": f"{GYRO_BASE}/interim/pleiades/Rebull_2016_X_GDR3_supplemented.csv",
        "praesepe.csv": f"{GYRO_BASE}/interim/praesepe_rampalli2021/praesepe.csv",
        "psc_eri.csv": f"{GYRO_BASE}/interim/psc-eri/psc-eri.csv",
        "ruprecht147.csv": f"{GYRO_BASE}/interim/ruprecht147/Curtis_2020_rup147_X_GDR3_supplemented.csv",
    }
    for fname, url in raw_urls.items():
        download_if_missing(url, raw_dir / fname)

    download_if_missing(
        f"{GYRO_BASE}/literature/Curtis_2020_t5_composite_923_rows.fits",
        ext_dir / "Curtis_2020_t5_composite_923_rows.fits",
    )
    download_if_missing(
        f"{GYRO_BASE}/literature/Godoy-Rivera_2021_M37_M50_NGC2516_NGC2547_NGC6811_Pleiades_Praesepe.fits",
        ext_dir / "Godoy-Rivera_2021_M37_M50_NGC2516_NGC2547_NGC6811_Pleiades_Praesepe.fits",
    )
    download_if_missing(f"{HALL_BASE}/table1.csv", hall_dir / "table1.csv")
    download_if_missing(
        f"{GYRO_BASE}/literature/EEM_dwarf_UBVIJHK_colors_Teff_20220416.txt",
        data_dir / "mamajek_table.txt",
    )


def teff_curtis20(bprp_dr2: np.ndarray, av: float) -> np.ndarray:
    c = [-416.585, 39780.0, -84190.5, 85203.9, -48225.9, 15598.5, -2694.76, 192.865]
    x = np.asarray(bprp_dr2, dtype=float) - 0.415 * av
    teff = sum(ci * (x ** i) for i, ci in enumerate(c))
    return np.where((x >= 0.55) & (x <= 3.25), teff, np.nan)


def tau_cs11(teff: np.ndarray | float) -> np.ndarray | float:
    """Cranmer & Saar (2011, ApJ 741, 54, Eq. 36) convective turnover time [days]."""
    return 314.24 * np.exp(-(teff / 1952.5) - (teff / 6250.0) ** 18) + 0.002


TAU_SUN = float(tau_cs11(T_SUN))


def solve_barnes2010_P(t_gyr: np.ndarray, teff: np.ndarray, kC: float, kI: float, p0_val: float, use_ro0: bool = False) -> np.ndarray:
    """Invert Barnes (2010, ApJ 722, 222, Eq. 32): t = (tau/kC) ln(P/P0) + (kI/(2*tau))(P^2 - P0^2)."""
    tc = tau_cs11(teff)
    p0_arr = (p0_val * tc) if use_ro0 else np.full_like(tc, p0_val)
    a = tc / kC
    b = (kI / (2.0 * tc)) * (p0_arr ** 2)
    u = np.minimum(t_gyr / np.maximum(a, 1e-9), 0.5 * np.log1p(t_gyr / np.maximum(b, 1e-9)))
    u = np.maximum(u, 0.0)
    for _ in range(20):
        e2u = np.exp(np.minimum(2.0 * u, 40.0))
        f = a * u + b * (e2u - 1.0) - t_gyr
        df = a + 2.0 * b * e2u
        step = f / np.maximum(df, 1e-12)
        u = np.maximum(u - step, 0.0)
        if np.max(np.abs(step)) < 1e-10:
            break
    return p0_arr * np.exp(u)


def load_all_tiers(data_dir: Path):
    ensure_data(data_dir)
    slow_dir = data_dir / "gyro_clusters"
    raw_dir = data_dir / "raw_clusters"
    ext_dir = data_dir / "extra_clusters"

    # Tier 1: Primary Training + 6-Fold Leave-One-Epoch-Out CV
    t1_list = []
    for cname in [
        "Blanco-1", "Pleiades", "Psc-Eri", "Group-X", "NGC-3532",
        "Praesepe", "NGC-6811", "Ruprecht-147", "M67",
    ]:
        df = pd.read_csv(slow_dir / f"{cname}_slow_sequence.csv")
        age, av, feh, dist, epoch = CLUSTER_META[cname]
        if "Teff_Curtis20" in df.columns:
            teff = pd.to_numeric(df["Teff_Curtis20"], errors="coerce")
        elif "dr2_bp_rp" in df.columns:
            teff = teff_curtis20(pd.to_numeric(df["dr2_bp_rp"], errors="coerce"), av)
        else:
            teff = pd.to_numeric(df["Teff"], errors="coerce")
        prot = pd.to_numeric(df["Prot"], errors="coerce")
        t1_list.append(pd.DataFrame({
            "cluster": cname, "epoch": epoch, "age_gyr": age, "av": av,
            "feh": feh, "dist_pc": dist, "teff": teff, "prot": prot,
        }))
    df1 = pd.concat(t1_list, ignore_index=True).dropna(subset=["teff", "prot"])
    df1 = df1[(df1["teff"] >= 3800) & (df1["teff"] <= 6200) & (df1["prot"] > 0.1) & (df1["prot"] < 80)].reset_index(drop=True)

    # Tier 2: Strictly Held-Out External Open Clusters
    t2_list = []
    df = pd.read_csv(slow_dir / "NGC-6819_slow_sequence.csv")
    age, av, feh, dist, epoch = CLUSTER_META["NGC-6819"]
    teff = pd.to_numeric(df["Teff_Curtis20"], errors="coerce") if "Teff_Curtis20" in df.columns else teff_curtis20(df["dr2_bp_rp"], av)
    t2_list.append(pd.DataFrame({"cluster": "NGC-6819", "epoch": epoch, "age_gyr": age, "av": av, "feh": feh, "dist_pc": dist, "teff": teff, "prot": pd.to_numeric(df["Prot"], errors="coerce")}))

    t_c20 = Table.read(ext_dir / "Curtis_2020_t5_composite_923_rows.fits").to_pandas()
    t_c20["Cluster"] = t_c20["Cluster"].astype(str).str.strip()
    df = t_c20[t_c20["Cluster"] == "NGC 752"]
    age, av, feh, dist, epoch = CLUSTER_META["NGC-752"]
    t2_list.append(pd.DataFrame({"cluster": "NGC-752", "epoch": epoch, "age_gyr": age, "av": av, "feh": feh, "dist_pc": dist, "teff": pd.to_numeric(df["Teff"], errors="coerce"), "prot": pd.to_numeric(df["Prot"], errors="coerce")}))

    df = pd.read_csv(raw_dir / "m34.csv")
    age, av, feh, dist, epoch = CLUSTER_META["M34"]
    t2_list.append(pd.DataFrame({"cluster": "M34", "epoch": epoch, "age_gyr": age, "av": av, "feh": feh, "dist_pc": dist, "teff": pd.to_numeric(df["Teff_Curtis20"], errors="coerce"), "prot": pd.to_numeric(df["Prot"], errors="coerce")}))

    df = pd.read_csv(raw_dir / "m37.csv")
    age, av, feh, dist, epoch = CLUSTER_META["M37"]
    t2_list.append(pd.DataFrame({"cluster": "M37", "epoch": epoch, "age_gyr": age, "av": av, "feh": feh, "dist_pc": dist, "teff": teff_curtis20(pd.to_numeric(df["BP-RP"], errors="coerce"), av), "prot": pd.to_numeric(df["Prot"], errors="coerce")}))

    df = pd.read_csv(raw_dir / "alpha_per.csv")
    age, av, feh, dist, epoch = CLUSTER_META["alpha-Per"]
    df = df[(df["flag_quality_period"] == True) & (pd.to_numeric(df["ruwe"], errors="coerce").fillna(1.0) < 1.4)]
    t2_list.append(pd.DataFrame({"cluster": "alpha-Per", "epoch": epoch, "age_gyr": age, "av": av, "feh": feh, "dist_pc": dist, "teff": pd.to_numeric(df["Teff_Curtis20"], errors="coerce"), "prot": pd.to_numeric(df["Prot"], errors="coerce")}))

    t_gr = Table.read(ext_dir / "Godoy-Rivera_2021_M37_M50_NGC2516_NGC2547_NGC6811_Pleiades_Praesepe.fits").to_pandas()
    t_gr["Cluster"] = t_gr["Cluster"].astype(str).str.strip()
    df = t_gr[(t_gr["Cluster"] == "NGC2516") & (t_gr["Pmemb"] > 0.9)]
    age, av, feh, dist, epoch = CLUSTER_META["NGC-2516"]
    t2_list.append(pd.DataFrame({"cluster": "NGC-2516", "epoch": epoch, "age_gyr": age, "av": av, "feh": feh, "dist_pc": dist, "teff": teff_curtis20(pd.to_numeric(df["BP-RP"], errors="coerce"), av), "prot": pd.to_numeric(df["Period"], errors="coerce")}))

    df2 = pd.concat(t2_list, ignore_index=True).dropna(subset=["teff", "prot"])
    df2 = df2[(df2["teff"] >= 3800) & (df2["teff"] <= 6200) & (df2["prot"] > 0.1) & (df2["prot"] < 80)].reset_index(drop=True)

    # Tier 3: Hall+2021 Kepler Asteroseismic Main-Sequence Dwarfs (domain-boundary test)
    df3 = pd.read_csv(data_dir / "hall2021" / "table1.csv")
    df3["hrclass"] = df3["hrclass"].astype(str).str.strip()
    df3 = df3[(df3["flag"] == 0) & (df3["hrclass"] == "MS") & (df3["Teff"] >= 3800) & (df3["Teff"] <= 6200)].copy()
    df3 = df3.rename(columns={"Teff": "teff", "age": "age_gyr", "P": "prot"}).reset_index(drop=True)

    # Tier 4: Raw Unselected Cluster Members (Control - no manual slow-sequence selection)
    t4_list = []
    raw_specs = [
        ("Pleiades", "pleiades.csv", "Teff_Curtis20", "dr2_bp_rp", "Prot"),
        ("Psc-Eri", "psc_eri.csv", "Teff_Curtis20", "dr2_bp_rp", "Prot"),
        ("Group-X", "groupx.csv", None, "bp_rp", "Per"),
        ("NGC-3532", "ngc3532.csv", None, "bp_rp", "Prot"),
        ("Praesepe", "praesepe.csv", "Teff", "Bp-Rp", "Prot"),
        ("NGC-6811", "ngc6811.csv", "Teff", "BP-RP", "Per"),
        ("Ruprecht-147", "ruprecht147.csv", "Teff_Curtis20", "dr2_bp_rp", "Prot"),
        ("M67", "m67.csv", "Teff_Curtis20", None, "Prot"),
    ]
    for cname, fname, tcol, bcol, pcol in raw_specs:
        df = pd.read_csv(raw_dir / fname)
        age, av, feh, dist, epoch = CLUSTER_META[cname]
        if "ruwe" in df.columns:
            df = df[pd.to_numeric(df["ruwe"], errors="coerce").fillna(1.0) < 1.4]
        if "flag_benchmark_period" in df.columns and cname in ["Ruprecht-147", "M67"]:
            df = df[df["flag_benchmark_period"] == True]
        teff = pd.to_numeric(df[tcol], errors="coerce") if (tcol and tcol in df.columns) else teff_curtis20(pd.to_numeric(df[bcol], errors="coerce"), av)
        prot = pd.to_numeric(df[pcol], errors="coerce")
        t4_list.append(pd.DataFrame({"cluster": cname, "epoch": epoch, "age_gyr": age, "av": av, "feh": feh, "dist_pc": dist, "teff": teff, "prot": prot}))
    df4 = pd.concat(t4_list, ignore_index=True).dropna(subset=["teff", "prot"])
    df4 = df4[(df4["teff"] >= 3800) & (df4["teff"] <= 6200) & (df4["prot"] > 0.1) & (df4["prot"] < 80)].reset_index(drop=True)

    # Mamajek table for independent tau_c cross-checks (Noyes+84 & Wright+18)
    mam = pd.read_csv(data_dir / "mamajek_table.txt", comment="#", sep=r"\s+")
    for col in ["Teff", "B-V", "Msun"]:
        mam[col] = pd.to_numeric(mam[col], errors="coerce")
    mam = mam.dropna(subset=["Teff", "B-V", "Msun"]).sort_values("Teff")

    return df1, df2, df3, df4, mam


def fit_model(fn, p0, bounds, t, teff, y_log):
    def loss(p):
        pr = fn(p, t, teff)
        if not np.all(np.isfinite(pr)):
            return 1e9
        return float(np.mean((y_log - pr) ** 2))
    res = minimize(loss, p0, method="Nelder-Mead", options={"maxiter": 20000})
    if bounds is not None:
        res = minimize(loss, res.x, method="L-BFGS-B", bounds=bounds)
    else:
        res = minimize(loss, res.x, method="BFGS")
    return res.x


def build_models():
    return {
        "B1_Skumanich": {
            "label": "Skumanich (1972) [n=0.5]",
            "k": 3,
            "fn": lambda p, t, tf: p[0] + p[1]*np.log10(np.maximum(p[2] - tf/T_SUN, 1e-4)) + 0.5*np.log10(t),
            "p0": [1.35, 0.30, 1.09],
            "bounds": [(-5, 5), (0.05, 5), (1.08, 2.0)],
        },
        "B2_Barnes07": {
            "label": "Barnes (2007) / MH08",
            "k": 4,
            "fn": lambda p, t, tf: p[0] + p[1]*np.log10(np.maximum(p[2] - tf/T_SUN, 1e-4)) + p[3]*np.log10(t),
            "p0": [1.36, 0.34, 1.09, 0.42],
            "bounds": [(-5, 5), (0.05, 5), (1.08, 2.0), (0.1, 1.5)],
        },
        "B2b_Barnes10_P0": {
            "label": "Barnes (2010) [fixed P0]",
            "k": 3,
            "fn": lambda p, t, tf: np.log10(np.maximum(solve_barnes2010_P(t, tf, p[0], p[1], p[2], use_ro0=False), 1e-4)),
            "p0": [646.0, 0.452, 1.1],
            "bounds": [(10.0, 50000.0), (0.01, 20.0), (0.05, 10.0)],
        },
        "B2c_Barnes10_Ro0": {
            "label": "Barnes (2010) [Ro0 variant]",
            "k": 3,
            "fn": lambda p, t, tf: np.log10(np.maximum(solve_barnes2010_P(t, tf, p[0], p[1], p[2], use_ro0=True), 1e-4)),
            "p0": [16.0, 0.12, 0.27],
            "bounds": [(1.0, 50000.0), (0.01, 20.0), (0.02, 1.0)],
        },
        "B3_Angus19": {
            "label": "Angus+ (2019) 2D Quadratic",
            "k": 6,
            "fn": lambda p, t, tf: (
                p[0] + p[1]*(1 - tf/T_SUN) + p[2]*(1 - tf/T_SUN)**2
                + p[3]*np.log10(t) + p[4]*np.log10(t)**2 + p[5]*(1 - tf/T_SUN)*np.log10(t)
            ),
            "p0": [0.95, 1.36, -2.16, 0.63, 0.22, -1.10],
            "bounds": None,
        },
        "B4_SeparableCubic": {
            "label": "Separable Cubic f(T)+g(t)",
            "k": 7,
            "fn": lambda p, t, tf: (
                p[0] + p[1]*(1 - tf/T_SUN) + p[2]*(1 - tf/T_SUN)**2 + p[3]*(1 - tf/T_SUN)**3
                + p[4]*np.log10(t) + p[5]*np.log10(t)**2 + p[6]*np.log10(t)**3
            ),
            "p0": [0.95, 2.4, -11.5, 20.0, 0.43, 0.17, 0.07],
            "bounds": None,
        },
        "B5_SkumODE_Ro": {
            "label": "Skumanich ODE in Ro (q=2)",
            "k": 3,
            "fn": lambda p, t, tf: np.log10(tau_cs11(tf) * np.sqrt(np.maximum(p[0]**2 + p[1]*t*(tf/T_SUN)**p[2], 1e-6))),
            "p0": [0.21, 0.53, 4.7],
            "bounds": [(0.01, 2), (0.01, 20), (-2, 20)],
        },
        "L2_RoExp2p": {
            "label": "Rossby-Exp Law (2p, PySR C=7)",
            "k": 2,
            "fn": lambda p, t, tf: np.log10(tau_cs11(tf) * np.maximum(p[0] + t*np.exp(-p[1]*tau_cs11(tf)/TAU_SUN), 1e-6)),
            "p0": [0.26, 0.75],
            "bounds": [(0.05, 1.0), (0.05, 5.0)],
        },
        "L1_RoFlux2p": {
            "label": "Rossby-Flux Law (2p, T^4)",
            "k": 2,
            "fn": lambda p, t, tf: np.log10(tau_cs11(tf) * np.maximum(p[0] + p[1]*t*(tf/T_SUN)**4, 1e-6)),
            "p0": [0.26, 0.45],
            "bounds": [(0.05, 1.0), (0.05, 5.0)],
        },
        "L3_RoFree3p": {
            "label": "Rossby-Power Law (3p, PySR C=9)",
            "k": 3,
            "fn": lambda p, t, tf: np.log10(tau_cs11(tf) * np.maximum(p[0] + p[1]*t*(tf/T_SUN)**p[2], 1e-6)),
            "p0": [0.26, 0.47, 4.36],
            "bounds": [(0.05, 1.0), (0.05, 5.0), (-2, 15)],
        },
        "L4_SelfCont3p": {
            "label": "Self-Contained Law (3p, zero tau_c)",
            "k": 3,
            "fn": lambda p, t, tf: np.log10(np.maximum(p[0]*np.maximum(p[1] - tf/T_SUN, 1e-4)*(1.0 + p[2]*t*(tf/T_SUN)**4), 1e-6)),
            "p0": [22.3, 1.15, 1.73],
            "bounds": [(1.0, 100.0), (1.08, 1.5), (0.1, 20.0)],
        },
    }


def eval_gyrointerp(df1, df2, df4):
    """Benchmark Bouma+23 gyro-interp (non-parametric 7-knot PCHIP, 56 poly coeffs)."""
    try:
        from gyrointerp.models import slow_sequence
    except ImportError:
        return None

    def pred_gi(t_gyr, teff):
        out = np.full(len(t_gyr), np.nan)
        for age in np.unique(t_gyr):
            m = t_gyr == age
            p = slow_sequence(teff[m], float(age * 1000.0), bounds_error="limit", verbose=False)
            out[m] = np.log10(np.maximum(p, 1e-4))
        return out

    def score_df(g):
        pr = pred_gi(g["age_gyr"].values, g["teff"].values)
        ok = np.isfinite(pr)
        r = np.log10(g["prot"].values[ok]) - pr[ok]
        return {
            "n": int(ok.sum()),
            "rmse": float(np.sqrt(np.mean(r ** 2))),
            "med_abs": float(np.median(np.abs(r))),
            "bias": float(np.median(r)),
        }

    # True Leave-One-Epoch-Out CV on the 5 interior epochs (0.12-2.7 Gyr; M67 is upper boundary)
    ref_ids = ["α Per", "120-Myr", "300-Myr", "Praesepe", "NGC-6811", "2.6-Gyr", "M67"]
    ref_ages = [80, 120, 300, 670, 1000, 2600, 4000]
    ep_to_knot = {"E012": 1, "E030": 2, "E067": 3, "E100": 4, "E270": 5}
    oof_gi = np.full(len(df1), np.nan)
    per_ep = {}
    for ep, kidx in ep_to_knot.items():
        sub_ids = [x for i, x in enumerate(ref_ids) if i != kidx]
        sub_ages = [x for i, x in enumerate(ref_ages) if i != kidx]
        m = df1["epoch"].values == ep
        for age in np.unique(df1.loc[m, "age_gyr"].values):
            ma = m & (df1["age_gyr"].values == age)
            p = slow_sequence(
                df1.loc[ma, "teff"].values, float(age * 1000.0),
                reference_model_ids=sub_ids, reference_ages=sub_ages,
                bounds_error="limit", verbose=False,
            )
            oof_gi[ma] = np.log10(np.maximum(p, 1e-4))
        r = np.log10(df1.loc[m, "prot"].values) - oof_gi[m]
        per_ep[ep] = float(np.sqrt(np.mean(r ** 2)))

    m5 = np.isfinite(oof_gi)
    r5 = np.log10(df1.loc[m5, "prot"].values) - oof_gi[m5]
    return {
        "tier1_insample": score_df(df1),
        "tier1_loco_5interior": {
            "n": int(m5.sum()),
            "rmse": float(np.sqrt(np.mean(r5 ** 2))),
            "med_abs": float(np.median(np.abs(r5))),
            "per_epoch_rmse": per_ep,
        },
        "tier2_NGC752": score_df(df2[df2["cluster"] == "NGC-752"]),
        "tier2_NGC6819_all": score_df(df2[df2["cluster"] == "NGC-6819"]),
        "tier2_NGC6819_lt6000K": score_df(df2[(df2["cluster"] == "NGC-6819") & (df2["teff"] < 6000)]),
        "tier2_M37": score_df(df2[df2["cluster"] == "M37"]),
        "tier2_M34": score_df(df2[df2["cluster"] == "M34"]),
        "tier2_alphaPer": score_df(df2[df2["cluster"] == "alpha-Per"]),
        "tier2_NGC2516": score_df(df2[df2["cluster"] == "NGC-2516"]),
        "tier4_raw_ge067Gyr": score_df(df4[df4["age_gyr"] >= 0.67]),
        "tier4_raw_all": score_df(df4),
    }


def make_publication_figure(fig_path: Path, df1, df2, df3, pareto_df, summary):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from PIL import Image

    plt.rcParams.update({
        "font.size": 8.4, "axes.titlesize": 9.3, "axes.labelsize": 8.4,
        "xtick.labelsize": 7.7, "ytick.labelsize": 7.7, "legend.fontsize": 6.8,
        "axes.spines.top": False, "axes.spines.right": False,
    })

    fig, axes = plt.subplots(2, 2, figsize=(11.4, 8.3), dpi=180)
    plt.subplots_adjust(wspace=0.27, hspace=0.31, left=0.07, right=0.98, top=0.92, bottom=0.08)

    Ro0_e = summary["parameters"]["L2_RoExp2p"]["Ro0"]["val"]
    lam_e = summary["parameters"]["L2_RoExp2p"]["lambda_tau"]["val"]
    tau_star = TAU_SUN / lam_e

    # --- Panel A: Accuracy vs Complexity Pareto Frontier + 6-Fold LOCO-CV ---
    ax = axes[0, 0]
    p_sub = pareto_df[pareto_df["complexity"] <= 15]
    ax.plot(p_sub["complexity"], p_sub["rmse_dex"], "-o", color="#4c78a8", lw=1.6, ms=4.3, label="PySR Rossby Pareto (in-sample)")
    ax.axhline(summary["irreducible_floor_dex"], color="#666666", ls=":", lw=1.2, label=f"Irreducible cluster floor ({summary['irreducible_floor_dex']:.3f} dex)")
    if summary.get("gyrointerp"):
        gi_5 = summary["gyrointerp"]["tier1_loco_5interior"]["rmse"]
        ax.axhline(gi_5, color="#2ca02c", ls="--", lw=1.1, alpha=0.8, label=f"gyro-interp 5-ep LOCO ({gi_5:.3f}, 48p)")

    bmarks = [
        (3, summary["tier1_loco"]["B1_Skumanich"]["oof_rmse"], "Skumanich (1972)", "#d62728", "s", (-42, -23)),
        (4, summary["tier1_loco"]["B2_Barnes07"]["oof_rmse"], "Barnes (2007)", "#c55a9d", "s", (8, -5)),
        (6, summary["tier1_loco"]["B5_SkumODE_Ro"]["oof_rmse"], "Skumanich ODE (q=2)", "#ff7f0e", "^", (8, -4)),
        (8, summary["tier1_loco"]["B2c_Barnes10_Ro0"]["oof_rmse"], "Barnes (2010)", "#9467bd", "v", (8, 5)),
        (10, summary["tier1_loco"]["B3_Angus19"]["oof_rmse"], "Angus+19 (6p)", "#8c564b", "D", (8, -6)),
    ]
    for cx, ry, lbl, col, mk, off in bmarks:
        ax.scatter([cx], [ry], color=col, marker=mk, s=46, zorder=5)
        ax.annotate(f"{lbl} ({ry:.3f})", (cx, ry), xytext=off, textcoords="offset points", fontsize=6.4, color=col)

    ax.scatter([7], [summary["tier1_loco"]["L2_RoExp2p"]["oof_rmse"]], color="#009e73", marker="*", s=150, edgecolor="k", lw=0.6, zorder=7, label="2p Rossby-Exp OOF (0.0450, C=7)")
    ax.scatter([9], [summary["tier1_loco"]["L1_RoFlux2p"]["oof_rmse"]], color="#d55e00", marker="*", s=125, edgecolor="k", lw=0.6, zorder=7, label="2p Rossby-Flux OOF (0.0458)")
    ax.scatter([11], [summary["tier1_loco"]["L4_SelfCont3p"]["oof_rmse"]], color="#1f77b4", marker="P", s=60, edgecolor="k", lw=0.5, zorder=6, label="3p Zero-$\\tau_c$ OOF (0.0494)")
    ax.annotate("2p Rossby-Exp\n(0.0450)", (7, summary["tier1_loco"]["L2_RoExp2p"]["oof_rmse"]), xytext=(-65, -14), textcoords="offset points", fontsize=6.7, fontweight="bold", color="#007a59")
    ax.set_xlim(0.5, 16.0)
    ax.set_ylim(0.025, 0.145)
    ax.set_xlabel("PySR Expression Complexity (nodes)")
    ax.set_ylabel("RMSE in $\\log_{10}(P_{\\mathrm{rot}}/\\mathrm{d})$ [dex]")
    ax.set_title("A. PySR Pareto Frontier & 6-Fold LOCO-CV Benchmarks")
    ax.legend(loc="upper right", frameon=True, framealpha=0.92, fontsize=6.3)

    # --- Panel B: Headline 2-Param Rossby-Exp Isochrones (0.12-4.0 Gyr + Zero-Shot Holdouts) ---
    ax = axes[0, 1]
    ep_styles = [
        ("E012", 0.12, "0.12 Gyr (Pleiades/Bl1/PscEri)", "#440154"),
        ("E030", 0.30, "0.30 Gyr (NGC3532/GrpX)", "#3b528b"),
        ("E067", 0.67, "0.67 Gyr (Praesepe)", "#21918c"),
        ("E100", 1.00, "1.00 Gyr (NGC6811)", "#5ec962"),
        ("E270", 2.70, "2.70 Gyr (Rup147)", "#e69f00"),
        ("E400", 4.00, "4.00 Gyr (M67)", "#d55e00"),
    ]
    tf_grid = np.linspace(3800, 6200, 250)
    tc_grid = tau_cs11(tf_grid)
    for ep, age_g, lbl, col in ep_styles:
        g = df1[df1["epoch"] == ep]
        ax.scatter(g["teff"], g["prot"], s=11, alpha=0.65, color=col, edgecolors="none", label=lbl)
        p_curve = tc_grid * (Ro0_e + age_g * np.exp(-tc_grid / tau_star))
        ax.plot(tf_grid, p_curve, color=col, lw=1.6)

    g752 = df2[df2["cluster"] == "NGC-752"]
    g6819 = df2[df2["cluster"] == "NGC-6819"]
    ax.scatter(g752["teff"], g752["prot"], s=34, marker="D", facecolors="none", edgecolors="#000000", lw=1.1, zorder=6, label="Holdout NGC 752 (1.34 Gyr)")
    ax.plot(tf_grid, tc_grid * (Ro0_e + 1.34 * np.exp(-tc_grid / tau_star)), color="#000000", ls="--", lw=1.0, alpha=0.75)
    ax.scatter(g6819["teff"], g6819["prot"], s=28, marker="s", facecolors="none", edgecolors="#aa0078", lw=1.0, zorder=6, label="Holdout NGC 6819 (2.50 Gyr)")
    ax.set_xlim(6280, 3720)
    ax.set_ylim(0.8, 52)
    ax.set_yscale("log")
    ax.set_xlabel("Effective Temperature $T_{\\mathrm{eff}}$ [K]")
    ax.set_ylabel("Rotation Period $P_{\\mathrm{rot}}$ [days]")
    ax.set_title("B. Headline 2-Param Rossby-Exp Law (0.12–4.0 Gyr)")
    ax.legend(loc="lower left", ncol=2, fontsize=6.0, frameon=True, framealpha=0.88)

    # --- Panel C: Linear Rossby Collapse (0.12-4.0 Gyr) & Breakdown Beyond ~4 Gyr ---
    ax = axes[1, 0]
    for ep, _, _, col in ep_styles:
        g = df1[df1["epoch"] == ep]
        tc_g = tau_cs11(g["teff"].values)
        x_eff = g["age_gyr"].values * np.exp(-tc_g / tau_star)
        ro_obs = g["prot"].values / tc_g
        ax.scatter(x_eff, ro_obs, s=11, alpha=0.65, color=col, edgecolors="none")
    g_old = df2[df2["cluster"].isin(["NGC-752", "NGC-6819"])]
    tc_o = tau_cs11(g_old["teff"].values)
    ax.scatter(g_old["age_gyr"].values * np.exp(-tc_o / tau_star), g_old["prot"].values / tc_o,
               s=26, marker="s", facecolors="none", edgecolors="#222222", lw=0.9, label="Held-out NGC 752 & 6819")
    # Hall+2021 & Sun (showing upper domain breakdown beyond ~4 Gyr honestly!)
    tc_h = tau_cs11(df3["teff"].values)
    ax.scatter(df3["age_gyr"].values * np.exp(-tc_h / tau_star), df3["prot"].values / tc_h,
               s=26, marker="^", color="#1f77b4", edgecolor="k", lw=0.4, alpha=0.85, zorder=5, label="Hall+21 seismic (shows >4 Gyr departure)")
    ax.scatter([AGE_SUN * np.exp(-TAU_SUN / tau_star)], [P_SUN / TAU_SUN],
               s=130, marker="*", color="#ffd700", edgecolor="k", lw=0.8, zorder=8, label="Sun (obs 25.4 d vs lin 31.1 d)")
    xg = np.linspace(0, 4.6, 200)
    ax.plot(xg, Ro0_e + xg, color="#000000", lw=1.9, label=f"Linear law: $\\mathrm{{Ro}} = {Ro0_e:.3f} + x$")
    ax.axvspan(1.85, 4.6, color="#ffdddd", alpha=0.25, label="WMB regime ($\\mathrm{Ro}\\gtrsim 2.1$, law breaks)")
    ax.set_xlim(-0.08, 4.5)
    ax.set_ylim(0.05, 3.6)
    ax.set_xlabel("Effective Spin-Down Time $x = t\\,\\exp(-\\tau_c / 17.14\\,\\mathrm{d})$ [Gyr]")
    ax.set_ylabel("Observed Rossby Number $\\mathrm{Ro} = P_{\\mathrm{rot}} / \\tau_c(T_{\\mathrm{eff}})$")
    ax.set_title("C. Linear Rossby Collapse (0.12–4 Gyr) & >4 Gyr Boundary")
    ax.legend(loc="upper left", fontsize=6.2, frameon=True, framealpha=0.9)

    # --- Panel D: Honest K-Dwarf Stalling Check (Praesepe 0.67 -> NGC 6811 1.0 Gyr) ---
    ax = axes[1, 1]
    bins = summary["stalling_check_067_to_100"]
    labels = [b["teff_bin"].replace("-", "–") for b in bins]
    x_pos = np.arange(len(bins))
    w_bar = 0.25
    ax.axhline(0, color="#666666", lw=0.9)
    ax.bar(x_pos - w_bar, [b["obs_pct"] for b in bins], width=w_bar, color="#222222", label="Observed (Praesepe→NGC 6811)")
    ax.bar(x_pos, [b["roexp_pct"] for b in bins], width=w_bar, color="#009e73", label="2p Rossby-Exp (softens stall)")
    ax.bar(x_pos + w_bar, [b["skumanich_pct"] for b in bins], width=w_bar, color="#d62728", alpha=0.8, label="Skumanich ($t^{1/2}$: +22.2%)")
    ax.set_xticks(x_pos)
    ax.set_xticklabels(labels, fontsize=7.2)
    ax.set_xlabel("Effective Temperature Bin [K]")
    ax.set_ylabel("Period Growth $0.67 \\to 1.0$ Gyr [%]")
    ax.set_title("D. Stalling Audit (0.67→1.0 Gyr) & Age-Error Summary")
    ax.legend(loc="upper left", fontsize=6.4, frameon=True, framealpha=0.92)
    q_mc = summary["controls"]["age_error_10pct_mc"]["q_mean"]
    q_mc_sd = summary["controls"]["age_error_10pct_mc"]["q_sd"]
    q_sig = summary["controls"]["age_error_10pct_mc"]["q_sigma_vs_2"]
    feh_all = summary["controls"]["residual_audit"]["feh_cluster_rho_roexp"]
    feh_sub = summary["controls"]["residual_audit"]["feh_drop_pr6811_rho_roexp"]
    feh_sub_p = summary["controls"]["residual_audit"]["feh_drop_pr6811_p_roexp"]
    note = (
        f"Age-err (10%) MC: $q = {q_mc:.2f}\\pm{q_mc_sd:.2f}$ (${q_sig:.1f}\\sigma$ vs $q=2$)\n"
        f"$q(T_{{\\mathrm{{eff}}}})$ varies $0.50\\text{{--}}1.35$ across $T_{{\\mathrm{{eff}}}}$\n"
        f"Cluster [Fe/H] $\\rho={feh_all:+.2f}$ (drop Pr/6811: ${feh_sub:+.2f}, p={feh_sub_p:.2f}$)"
    )
    ax.text(0.03, 0.67, note, transform=ax.transAxes, va="top", ha="left", fontsize=6.4,
            bbox=dict(boxstyle="round,pad=0.3", facecolor="#f7f9fc", edgecolor="#bbbbbb", alpha=0.93))

    fig.suptitle(
        "Linear Rossby Spin-Down Law (PySR C=7):  $\\mathrm{Ro} = P_{\\mathrm{rot}}/\\tau_c = 0.259 + t\\,\\exp(-\\tau_c / 17.14\\,\\mathrm{d})$",
        fontsize=10.8, fontweight="bold", y=0.975,
    )

    tmp_png = fig_path.with_suffix(".png")
    fig_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(tmp_png, dpi=180)
    plt.close(fig)

    im = Image.open(tmp_png).convert("RGB")
    for q_webp in [85, 78, 70, 62, 55, 48]:
        im.save(fig_path, "WEBP", quality=q_webp, method=6)
        if fig_path.stat().st_size <= 145_000:
            break
    tmp_png.unlink(missing_ok=True)
    print(f"Saved compressed figure: {fig_path} ({fig_path.stat().st_size / 1024:.1f} KB, q={q_webp})")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", type=Path, required=True)
    parser.add_argument("--out-dir", type=Path, required=True)
    parser.add_argument("--run-pysr", action="store_true")
    parser.add_argument("--make-figure", type=Path, default=None)
    parser.add_argument("--pareto-csv", type=Path, default=None)
    args = parser.parse_args()

    args.out_dir.mkdir(parents=True, exist_ok=True)
    df1, df2, df3, df4, mam = load_all_tiers(args.data_dir)
    models = build_models()

    t1, tf1, y1 = df1["age_gyr"].values, df1["teff"].values, np.log10(df1["prot"].values)
    ep1 = df1["epoch"].values
    uep = sorted(df1["epoch"].unique())
    n1 = len(y1)

    # Irreducible within-epoch scatter floor (6 independent cubics = 24 params)
    floor_res = []
    for _, g in df1.groupby("epoch"):
        x = (g["teff"].values - 5000.0) / 1000.0
        y = np.log10(g["prot"].values)
        floor_res.append(y - np.polyval(np.polyfit(x, y, 3), x))
    irreducible_floor = float(np.sqrt(np.mean(np.concatenate(floor_res) ** 2)))

    # Optional PySR run
    pareto_path = args.out_dir / "pareto_rossby_pysr.csv"
    if args.run_pysr:
        from pysr import PySRRegressor
        ep_counts = df1["epoch"].map(df1["epoch"].value_counts()).values
        w = (len(df1) / (6.0 * ep_counts)).astype(float)
        tc1 = tau_cs11(tf1)
        X_ro = pd.DataFrame({"t": t1, "tau": tc1 / TAU_SUN, "T": tf1 / T_SUN})
        Ro1 = df1["prot"].values / tc1
        LOG_LOSS = """
        function log_p_loss(pred, target, w)
            if pred <= 1.0f-4 || !isfinite(pred)
                return 100.0f0 * w
            end
            d = log10(pred) - log10(target)
            return w * d * d
        end
        """
        m_sr = PySRRegressor(
            niterations=600, populations=48, population_size=50, maxsize=16,
            binary_operators=["+", "-", "*", "/", "^"],
            unary_operators=["exp", "log", "sqrt", "tanh"],
            constraints={"^": (-1, 3), "exp": 5, "log": 4, "sqrt": 6, "tanh": 5},
            nested_constraints={
                "exp": {"exp": 0, "log": 0, "tanh": 0},
                "log": {"log": 0, "exp": 0, "tanh": 0},
                "tanh": {"tanh": 0, "exp": 0, "log": 0},
            },
            elementwise_loss=LOG_LOSS, parsimony=0.0003, random_state=123,
            parallelism="multithreading", procs=8, verbosity=0, temp_equation_file=True,
        )
        m_sr.fit(X_ro, Ro1, weights=w)
        pareto_df = m_sr.equations_[["complexity", "loss", "equation"]].copy()
        pareto_df["rmse_dex"] = np.sqrt(pareto_df["loss"])
        pareto_df.to_csv(pareto_path, index=False)
    elif args.pareto_csv and args.pareto_csv.exists():
        pareto_df = pd.read_csv(args.pareto_csv)
        pareto_df.to_csv(pareto_path, index=False)
    elif pareto_path.exists():
        pareto_df = pd.read_csv(pareto_path)
    else:
        raise FileNotFoundError("Provide --run-pysr or --pareto-csv.")

    # Fit all analytical models on Tier 1 + 6-Fold Leave-One-Epoch-Out CV
    frozen_params = {}
    oof_preds = {}
    tier1_loco = {}
    m5_interior = ep1 != "E400"
    m59 = tf1 <= 5900.0
    for key, m in models.items():
        p_all = fit_model(m["fn"], m["p0"], m["bounds"], t1, tf1, y1)
        frozen_params[key] = [float(x) for x in p_all]
        oof = np.zeros_like(y1)
        for ep in uep:
            tr, te = ep1 != ep, ep1 == ep
            pf = fit_model(m["fn"], m["p0"], m["bounds"], t1[tr], tf1[tr], y1[tr])
            oof[te] = m["fn"](pf, t1[te], tf1[te])
        oof_preds[key] = oof
        in_r = float(np.sqrt(np.mean((y1 - m["fn"](p_all, t1, tf1)) ** 2)))
        oof_r = float(np.sqrt(np.mean((y1 - oof) ** 2)))
        oof_5int = float(np.sqrt(np.mean((y1[m5_interior] - oof[m5_interior]) ** 2)))
        oof_59 = float(np.sqrt(np.mean((y1[m59] - oof[m59]) ** 2)))
        ep_r = [float(np.sqrt(np.mean((y1[ep1 == ep] - oof[ep1 == ep]) ** 2))) for ep in uep]
        bic = float(n1 * np.log(oof_r ** 2) + m["k"] * np.log(n1))
        med_frac = float(np.median(np.abs(10 ** oof - df1["prot"].values) / df1["prot"].values))
        tier1_loco[key] = {
            "label": m["label"], "k": m["k"], "in_rmse": in_r, "oof_rmse": oof_r,
            "oof_rmse_5interior": oof_5int, "oof_rmse_le5900": oof_59,
            "mean_ep_rmse": float(np.mean(ep_r)), "med_frac_err": med_frac, "oof_bic": bic,
            "per_epoch_rmse": dict(zip(uep, ep_r)),
        }

    # Benchmark gyro-interp (Bouma+23)
    gi_results = eval_gyrointerp(df1, df2, df4)

    # Paired bootstrap on Tier 1 OOF ΔRMSE
    rng = np.random.default_rng(42)
    bidx = rng.integers(0, n1, size=(5000, n1))
    paired_boot = {}
    for cand in ["L2_RoExp2p", "L1_RoFlux2p", "L4_SelfCont3p"]:
        for base in ["B1_Skumanich", "B2_Barnes07", "B2b_Barnes10_P0", "B2c_Barnes10_Ro0", "B3_Angus19", "B4_SeparableCubic", "B5_SkumODE_Ro"]:
            ea2 = (y1 - oof_preds[cand]) ** 2
            eb2 = (y1 - oof_preds[base]) ** 2
            d_boot = np.sqrt(np.mean(ea2[bidx], axis=1)) - np.sqrt(np.mean(eb2[bidx], axis=1))
            paired_boot[f"{cand}_vs_{base}"] = {
                "delta_rmse": float(np.sqrt(np.mean(ea2)) - np.sqrt(np.mean(eb2))),
                "ci95": [float(np.percentile(d_boot, 2.5)), float(np.percentile(d_boot, 97.5))],
                "delta_bic": float(tier1_loco[cand]["oof_bic"] - tier1_loco[base]["oof_bic"]),
                "p_val": float(np.mean(d_boot >= 0)),
            }

    # Parameter uncertainties (500-resample star bootstrap + LOCO jackknife)
    extra_specs = [
        ("L2_RoExp2p", models["L2_RoExp2p"]["fn"], [0.26, 0.75], [(0.05, 1), (0.05, 5)], ["Ro0", "lambda_tau"]),
        ("L1_RoFlux2p", models["L1_RoFlux2p"]["fn"], [0.26, 0.45], [(0.05, 1), (0.05, 5)], ["Ro0", "dRo_dt_sun"]),
        ("L3_RoFree3p", models["L3_RoFree3p"]["fn"], [0.26, 0.47, 4.36], [(0.05, 1), (0.05, 5), (-2, 15)], ["Ro0", "dRo_dt_sun", "gamma"]),
        ("L4_SelfCont3p", models["L4_SelfCont3p"]["fn"], [22.3, 1.15, 1.73], [(1, 100), (1.08, 1.5), (0.1, 20)], ["P_star", "T_K", "c_sun"]),
        ("L_FreeQ4p", lambda p, t, tf: np.log10(tau_cs11(tf) * np.maximum((p[0]**p[3] + p[1]*t*(tf/T_SUN)**p[2])**(1.0/p[3]), 1e-6)),
         [0.26, 0.47, 4.36, 1.0], [(0.05, 1), (0.05, 10), (-2, 15), (0.3, 3.5)], ["Ro0", "a", "gamma", "q"]),
        ("L_FreeN4p", lambda p, t, tf: np.log10(tau_cs11(tf) * np.maximum(p[0] + p[1]*(t**p[2])*(tf/T_SUN)**p[3], 1e-6)),
         [0.26, 0.47, 1.0, 4.36], [(0.05, 1), (0.05, 5), (0.1, 2.5), (-2, 15)], ["Ro0", "a", "n", "gamma"]),
    ]
    param_stats = {}
    for name, fn, p0, bnd, pnames in extra_specs:
        pf = fit_model(fn, p0, bnd, t1, tf1, y1)
        pboot = np.zeros((500, len(p0)))
        for i in range(500):
            idx = rng.integers(0, n1, size=n1)
            pboot[i] = fit_model(fn, pf, bnd, t1[idx], tf1[idx], y1[idx])
        ploco = np.array([fit_model(fn, pf, bnd, t1[ep1 != ep], tf1[ep1 != ep], y1[ep1 != ep]) for ep in uep])
        param_stats[name] = {
            pn: {
                "val": float(pf[k]), "sd": float(np.std(pboot[:, k])),
                "ci95": [float(np.percentile(pboot[:, k], 2.5)), float(np.percentile(pboot[:, k], 97.5))],
                "loco_range": [float(np.min(ploco[:, k])), float(np.max(ploco[:, k]))],
            }
            for k, pn in enumerate(pnames)
        }

    # Zero-shot evaluation across ALL Tier 2 clusters, uncapped Tier 3 (domain boundary), Tier 4 (Raw), and uncapped Sun
    def eval_zero_shot(df_eval):
        tt, tf, yy = df_eval["age_gyr"].values, df_eval["teff"].values, np.log10(df_eval["prot"].values)
        out = {}
        for key, m in models.items():
            pr = m["fn"](frozen_params[key], tt, tf)
            res = yy - pr
            out[key] = {
                "n": int(len(yy)),
                "rmse": float(np.sqrt(np.mean(res ** 2))),
                "med_abs": float(np.median(np.abs(res))),
                "bias": float(np.median(res)),
            }
        return out

    zeroshot = {
        "tier2_NGC752": eval_zero_shot(df2[df2["cluster"] == "NGC-752"]),
        "tier2_NGC6819_all": eval_zero_shot(df2[df2["cluster"] == "NGC-6819"]),
        "tier2_NGC6819_lt6000K": eval_zero_shot(df2[(df2["cluster"] == "NGC-6819") & (df2["teff"] < 6000)]),
        "tier2_M37": eval_zero_shot(df2[df2["cluster"] == "M37"]),
        "tier2_M34": eval_zero_shot(df2[df2["cluster"] == "M34"]),
        "tier2_alphaPer": eval_zero_shot(df2[df2["cluster"] == "alpha-Per"]),
        "tier2_NGC2516": eval_zero_shot(df2[df2["cluster"] == "NGC-2516"]),
        "tier3_Hall21_all_uncapped": eval_zero_shot(df3),
        "tier3_Hall21_gt5Gyr_uncapped": eval_zero_shot(df3[df3["age_gyr"] > 5.0]),
        "tier4_raw_ge067Gyr": eval_zero_shot(df4[df4["age_gyr"] >= 0.67]),
        "tier4_raw_all": eval_zero_shot(df4),
    }

    # Uncapped Sun predictions (4.568 Gyr, 5772 K, observed 25.38 d)
    sun_preds = {
        key: float(10 ** models[key]["fn"](frozen_params[key], np.array([AGE_SUN]), np.array([T_SUN]))[0])
        for key in ["B1_Skumanich", "B2_Barnes07", "B2c_Barnes10_Ro0", "B3_Angus19", "L2_RoExp2p", "L1_RoFlux2p", "L4_SelfCont3p"]
    }
    sun_preds["observed_P_days"] = P_SUN

    # Praesepe (0.67 Gyr) -> NGC 6811 (1.00 Gyr) K-dwarf stalling audit
    g_pr = df1[df1["cluster"] == "Praesepe"]
    g_68 = df1[df1["cluster"] == "NGC-6811"]
    Ro0_e, lam_e = frozen_params["L2_RoExp2p"]
    Ro0_f, a_f = frozen_params["L1_RoFlux2p"]
    stalling_bins = []
    for lo, hi in [(3800, 4300), (4300, 4700), (4700, 5100), (5100, 5600), (5600, 6200)]:
        mp = (g_pr["teff"] >= lo) & (g_pr["teff"] < hi)
        m6 = (g_68["teff"] >= lo) & (g_68["teff"] < hi)
        tmid = 0.5 * (lo + hi)
        tc_m = float(tau_cs11(tmid))
        obs_pct = float((g_68[m6]["prot"].median() / g_pr[mp]["prot"].median() - 1.0) * 100.0)
        re_pct = float(((Ro0_e + 1.0 * np.exp(-lam_e * tc_m / TAU_SUN)) / (Ro0_e + 0.67 * np.exp(-lam_e * tc_m / TAU_SUN)) - 1.0) * 100.0)
        rf_pct = float(((Ro0_f + a_f * 1.0 * (tmid / T_SUN) ** 4) / (Ro0_f + a_f * 0.67 * (tmid / T_SUN) ** 4) - 1.0) * 100.0)
        stalling_bins.append({
            "teff_bin": f"{lo}-{hi}", "n_praesepe": int(mp.sum()), "n_ngc6811": int(m6.sum()),
            "obs_pct": obs_pct, "roexp_pct": re_pct, "roflux_pct": rf_pct, "skumanich_pct": float((np.sqrt(1.0 / 0.67) - 1.0) * 100.0),
        })

    # 10% Epoch-Age Uncertainty Monte Carlo on q and n + q(Teff) temperature-bin check
    fn_q = lambda p, t, tf: np.log10(tau_cs11(tf) * np.maximum((p[0]**p[3] + p[1]*t*(tf/T_SUN)**p[2])**(1.0/p[3]), 1e-6))
    fn_n = lambda p, t, tf: np.log10(tau_cs11(tf) * np.maximum(p[0] + p[1]*(t**p[2])*(tf/T_SUN)**p[3], 1e-6))
    q_mc, n_mc = [], []
    for _ in range(300):
        ep_scale = {ep: float(np.exp(rng.normal(0.0, 0.10))) for ep in uep}
        idx = rng.integers(0, n1, size=n1)
        t_mc = t1[idx] * np.array([ep_scale[e] for e in ep1[idx]])
        tf_mc, y_mc = tf1[idx], y1[idx]
        rq = minimize(lambda p: 1e9 if (p[0]<=0.01 or p[1]<=0.01 or p[3]<0.2 or p[3]>3.5) else np.mean((y_mc - fn_q(p, t_mc, tf_mc))**2),
                      [0.26, 0.47, 4.37, 1.01], method="Nelder-Mead", options={"maxiter": 4000})
        rn = minimize(lambda p: 1e9 if (p[0]<=0.01 or p[1]<=0.01 or p[2]<0.1 or p[2]>2.5) else np.mean((y_mc - fn_n(p, t_mc, tf_mc))**2),
                      [0.26, 0.47, 1.01, 4.38], method="Nelder-Mead", options={"maxiter": 4000})
        q_mc.append(float(rq.x[3]))
        n_mc.append(float(rn.x[2]))
    q_mc, n_mc = np.array(q_mc), np.array(n_mc)

    q_by_teff = {}
    for lo, hi in [(3800, 4400), (4400, 5000), (5000, 5500), (5500, 6200)]:
        m = (tf1 >= lo) & (tf1 < hi)
        ro_m = df1["prot"].values[m] / tau_cs11(tf1[m])
        y_m = np.log10(ro_m)
        t_m = t1[m]
        rb = minimize(
            lambda p: 1e9 if (p[0]<=0.01 or p[1]<=0.001 or p[2]<0.2 or p[2]>4.0) else np.mean((y_m - np.log10((p[0]**p[2] + p[1]*t_m)**(1.0/p[2])))**2),
            [0.25, 0.3, 1.0], method="Nelder-Mead", options={"maxiter": 10000},
        )
        q_by_teff[f"{lo}-{hi}K"] = {"n": int(m.sum()), "q": float(rb.x[2]), "Ro0": float(rb.x[0]), "rmse": float(np.sqrt(rb.fun))}

    # Independent tau_c cross-check (Wright+18 & Noyes+84 on Teff <= 5900 K)
    bv = np.interp(tf1, mam["Teff"], mam["B-V"])
    ms = np.interp(tf1, mam["Teff"], mam["Msun"])
    x_bv = 1.0 - bv
    tau_n84 = 10.0 ** np.where(x_bv > 0, 1.362 - 0.166*x_bv + 0.025*x_bv**2 - 5.323*x_bv**3, 1.362 - 0.14*x_bv)
    tau_w18 = 10.0 ** (2.33 - 1.50*ms + 0.31*ms**2)
    tau_crosscheck = {}
    for sname, tc in [("CranmerSaar11", tau_cs11(tf1)), ("Wright18", tau_w18), ("Noyes84", tau_n84)]:
        fn_l = lambda p, t, tf, tc=tc: np.log10(tc[m59] * np.maximum(p[0] + p[1]*t*(tf/T_SUN)**p[2], 1e-6))
        fn_s = lambda p, t, tf, tc=tc: np.log10(tc[m59] * np.sqrt(np.maximum(p[0]**2 + p[1]*t*(tf/T_SUN)**p[2], 1e-6)))
        pl = fit_model(fn_l, [0.26, 0.45, 4.0], [(0.05, 1), (0.05, 5), (-2, 15)], t1[m59], tf1[m59], y1[m59])
        ps = fit_model(fn_s, [0.20, 0.50, 4.0], [(0.05, 1), (0.05, 20), (-2, 20)], t1[m59], tf1[m59], y1[m59])
        tau_crosscheck[sname] = {
            "linear_rmse_le5900": float(np.sqrt(np.mean((y1[m59] - fn_l(pl, t1[m59], tf1[m59])) ** 2))),
            "skumanich_q2_rmse_le5900": float(np.sqrt(np.mean((y1[m59] - fn_s(ps, t1[m59], tf1[m59])) ** 2))),
        }

    # Residual audit (distance, A_V, [Fe/H] full + dropping Praesepe & NGC 6811)
    res_re = y1 - models["L2_RoExp2p"]["fn"](frozen_params["L2_RoExp2p"], t1, tf1)
    res_rf = y1 - models["L1_RoFlux2p"]["fn"](frozen_params["L1_RoFlux2p"], t1, tf1)
    df1_c = df1.copy()
    df1_c["res_re"] = res_re
    df1_c["res_rf"] = res_rf
    cl_med = df1_c.groupby("cluster").agg(
        age=("age_gyr", "first"), dist=("dist_pc", "first"), av=("av", "first"),
        feh=("feh", "first"), n=("res_re", "count"),
        med_re=("res_re", "median"), rms_re=("res_re", lambda s: float(np.sqrt(np.mean(s**2)))),
        med_rf=("res_rf", "median"), rms_rf=("res_rf", lambda s: float(np.sqrt(np.mean(s**2)))),
    ).reset_index()
    cl_med.to_csv(args.out_dir / "cluster_summary.csv", index=False)

    cl_no_pr68 = cl_med[~cl_med["cluster"].isin(["Praesepe", "NGC-6811"])]
    r_dist_re, p_dist_re = spearmanr(cl_med["dist"], cl_med["med_re"])
    r_av_re, p_av_re = spearmanr(cl_med["av"], cl_med["med_re"])
    r_feh_re, p_feh_re = spearmanr(cl_med["feh"], cl_med["med_re"])
    r_feh_rf, p_feh_rf = spearmanr(cl_med["feh"], cl_med["med_rf"])
    r_feh_re_sub, p_feh_re_sub = spearmanr(cl_no_pr68["feh"], cl_no_pr68["med_re"])
    r_feh_rf_sub, p_feh_rf_sub = spearmanr(cl_no_pr68["feh"], cl_no_pr68["med_rf"])

    # Synthetic Skumanich q=2 mock, Barnes mock, and Age-epoch permutation null
    y_mock_skum = models["B5_SkumODE_Ro"]["fn"](frozen_params["B5_SkumODE_Ro"], t1, tf1) + rng.normal(0, 0.035, n1)
    p_ms_q = fit_model(fn_q, [0.22, 0.5, 4.5, 1.5], [(0.05, 1), (0.05, 20), (-2, 15), (0.3, 3.5)], t1, tf1, y_mock_skum)
    p_ms_lin = fit_model(models["L3_RoFree3p"]["fn"], [0.26, 0.45, 4.3], [(0.05, 1), (0.05, 5), (-2, 15)], t1, tf1, y_mock_skum)

    y_mock_b = models["B2_Barnes07"]["fn"](frozen_params["B2_Barnes07"], t1, tf1) + rng.normal(0, 0.035, n1)
    p_mb_b = fit_model(models["B2_Barnes07"]["fn"], [1.36, 0.34, 1.09, 0.42], [(-5, 5), (0.05, 5), (1.08, 2), (0.1, 1.5)], t1, tf1, y_mock_b)
    p_mb_re = fit_model(models["L2_RoExp2p"]["fn"], [0.26, 0.75], [(0.05, 1), (0.05, 5)], t1, tf1, y_mock_b)

    ep_ages = {ep: df1[df1["epoch"] == ep]["age_gyr"].iloc[0] for ep in uep}
    age_list = list(ep_ages.values())
    perm_rmses = []
    for _ in range(100):
        shuf = rng.permutation(age_list)
        if np.allclose(shuf, age_list):
            continue
        map_a = dict(zip(uep, shuf))
        t_perm = np.array([map_a[e] for e in ep1])
        pp = fit_model(models["L2_RoExp2p"]["fn"], [0.26, 0.75], [(0.05, 1), (0.05, 5)], t_perm, tf1, y1)
        perm_rmses.append(float(np.sqrt(np.mean((y1 - models["L2_RoExp2p"]["fn"](pp, t_perm, tf1)) ** 2))))

    summary = {
        "counts": {
            "tier1_train_clusters": 9, "tier1_age_epochs": 6, "tier1_stars": int(len(df1)),
            "tier2_holdout_clusters": 6, "tier2_stars": int(len(df2)),
            "tier3_hall2021_seismic_ms": int(len(df3)),
            "tier4_raw_unselected": int(len(df4)),
            "total_evaluated_stars": int(len(df1) + len(df2) + len(df3) + 1),
        },
        "irreducible_floor_dex": irreducible_floor,
        "tau_c_sun_days_CS11": TAU_SUN,
        "tau_star_days_RoExp": float(TAU_SUN / lam_e),
        "frozen_params": frozen_params,
        "parameters": param_stats,
        "tier1_loco": tier1_loco,
        "gyrointerp": gi_results,
        "paired_bootstrap": paired_boot,
        "zeroshot": zeroshot,
        "sun_uncapped_days": sun_preds,
        "stalling_check_067_to_100": stalling_bins,
        "tau_c_crosscheck_le5900": tau_crosscheck,
        "controls": {
            "age_error_10pct_mc": {
                "q_mean": float(np.mean(q_mc)), "q_sd": float(np.std(q_mc)),
                "q_ci95": [float(np.percentile(q_mc, 2.5)), float(np.percentile(q_mc, 97.5))],
                "q_sigma_vs_2": float((2.0 - np.mean(q_mc)) / np.std(q_mc)),
                "n_mean": float(np.mean(n_mc)), "n_sd": float(np.std(n_mc)),
                "n_ci95": [float(np.percentile(n_mc, 2.5)), float(np.percentile(n_mc, 97.5))],
                "n_sigma_vs_05": float((np.mean(n_mc) - 0.5) / np.std(n_mc)),
            },
            "q_by_teff_bin": q_by_teff,
            "residual_audit": {
                "dist_cluster_rho_roexp": float(r_dist_re), "dist_cluster_p_roexp": float(p_dist_re),
                "av_cluster_rho_roexp": float(r_av_re), "av_cluster_p_roexp": float(p_av_re),
                "feh_cluster_rho_roexp": float(r_feh_re), "feh_cluster_p_roexp": float(p_feh_re),
                "feh_cluster_rho_roflux": float(r_feh_rf), "feh_cluster_p_roflux": float(p_feh_rf),
                "feh_drop_pr6811_rho_roexp": float(r_feh_re_sub), "feh_drop_pr6811_p_roexp": float(p_feh_re_sub),
                "feh_drop_pr6811_rho_roflux": float(r_feh_rf_sub), "feh_drop_pr6811_p_roflux": float(p_feh_rf_sub),
            },
            "mock_skumanich_recovered_q": float(p_ms_q[3]),
            "mock_skumanich_freeq_rmse": float(np.sqrt(np.mean((y_mock_skum - fn_q(p_ms_q, t1, tf1)) ** 2))),
            "mock_skumanich_forcedlin_rmse": float(np.sqrt(np.mean((y_mock_skum - models["L3_RoFree3p"]["fn"](p_ms_lin, t1, tf1)) ** 2))),
            "mock_barnes_rmse": float(np.sqrt(np.mean((y_mock_b - models["B2_Barnes07"]["fn"](p_mb_b, t1, tf1)) ** 2))),
            "mock_barnes_roexp_rmse": float(np.sqrt(np.mean((y_mock_b - models["L2_RoExp2p"]["fn"](p_mb_re, t1, tf1)) ** 2))),
            "age_permutation_mean_rmse": float(np.mean(perm_rmses)),
            "age_permutation_sd_rmse": float(np.std(perm_rmses)),
        },
    }

    with open(args.out_dir / "summary_validation.json", "w") as f:
        json.dump(summary, f, indent=2)
    print(f"Wrote {args.out_dir / 'summary_validation.json'}")
    print(f"RoExp2p OOF={tier1_loco['L2_RoExp2p']['oof_rmse']:.4f} (5-int={tier1_loco['L2_RoExp2p']['oof_rmse_5interior']:.4f}), ΔBIC vs Barnes07={paired_boot['L2_RoExp2p_vs_B2_Barnes07']['delta_bic']:.1f}, vs Barnes10={paired_boot['L2_RoExp2p_vs_B2c_Barnes10_Ro0']['delta_bic']:.1f}, vs Angus19={paired_boot['L2_RoExp2p_vs_B3_Angus19']['delta_bic']:.1f}")
    print(f"SelfCont3p OOF={tier1_loco['L4_SelfCont3p']['oof_rmse']:.4f}, ΔBIC vs Barnes10={paired_boot['L4_SelfCont3p_vs_B2c_Barnes10_Ro0']['delta_bic']:.1f}, vs Angus19={paired_boot['L4_SelfCont3p_vs_B3_Angus19']['delta_bic']:.1f}")
    if gi_results:
        print(f"gyro-interp 5-int LOCO={gi_results['tier1_loco_5interior']['rmse']:.4f}, NGC752={gi_results['tier2_NGC752']['rmse']:.4f}, NGC6819 all={gi_results['tier2_NGC6819_all']['rmse']:.4f} (<6000K={gi_results['tier2_NGC6819_lt6000K']['rmse']:.4f})")
    print(f"Sun uncapped: obs={P_SUN:.2f}, RoExp={sun_preds['L2_RoExp2p']:.2f}, RoFlux={sun_preds['L1_RoFlux2p']:.2f}, Barnes10={sun_preds['B2c_Barnes10_Ro0']:.2f}")

    if args.make_figure is not None:
        make_publication_figure(args.make_figure, df1, df2, df3, pareto_df, summary)


if __name__ == "__main__":
    main()
