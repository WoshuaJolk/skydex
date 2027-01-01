#!/usr/bin/env python3
"""PSF spatial variation measurement, Kepler tile 1087 F146 (muse_keplerpsfspatial).
Frozen RULES.md (2026-12-13) defines tiers, sample, grids, estimators,
controls C1-C4 and the outlier gate. Estimators follow muse_deeppsfspatial.
Tier A: all on-disk pm slim exposures, FWHM only (no ellipticity columns on disk).
Tier B: frozen stride subset of raw L4 cats slimmed in 00_fetch_slim.py, full shapes.
Run from the project root."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import glob

import numpy as np
import pandas as pd
import pyarrow.parquet as pq

WORK = "work/muse_keplerpsfspatial"
TIER_A_DIR = "work/pm/kepler1087/roman"
TIER_B_DIR = f"{WORK}/cat_slim_b"
SEED = 20261213
rng = np.random.default_rng(SEED)


def mad_sigma(v):
    v = np.asarray(v, dtype=float)
    v = v[np.isfinite(v)]
    if v.size == 0:
        return np.nan
    return 1.4826 * np.median(np.abs(v - np.median(v)))


def primary_mask(df):
    flux = df["psf_flux"].to_numpy(dtype=float)
    with np.errstate(divide="ignore", invalid="ignore"):
        mag = 31.4 - 2.5 * np.log10(np.where(flux > 0, flux, np.nan))
        sn = flux / df["psf_flux_err"].to_numpy(dtype=float)
    m = ((flux > 0) & (mag >= 17.5) & (mag <= 21.0) & (sn > 50)
         & (df["nn_distance"].to_numpy(dtype=float) > 1.0)
         & (~df["is_extended"].fillna(True).to_numpy(dtype=bool))
         & (df["x_psf"].to_numpy(dtype=float) >= 20) & (df["x_psf"].to_numpy(dtype=float) <= 4060)
         & (df["y_psf"].to_numpy(dtype=float) >= 20) & (df["y_psf"].to_numpy(dtype=float) <= 4060))
    return m, mag


def add_halves(df):
    out = df.reset_index(drop=True).copy()
    exps_sorted = sorted(out["exp"].unique().tolist())
    parity = {e: i % 2 for i, e in enumerate(exps_sorted)}
    out["exp_half"] = out["exp"].map(parity).astype(int)
    out["bright"] = out["mag"] < 19.25
    return out


def load_tierA():
    cols = ["x_psf", "y_psf", "fwhm", "psf_flux", "psf_flux_err",
            "nn_distance", "is_extended", "det", "image_flags"]
    frames, log = [], []
    nfile = nrow = nprim = 0
    for f in sorted(glob.glob(os.path.join(TIER_A_DIR, "*.parquet"))):
        try:
            t = pq.read_table(f, columns=cols)
        except Exception as e:
            log.append(f"UNREADABLE {f}: {e}")
            continue
        nfile += 1
        nrow += t.num_rows
        df = t.to_pandas()
        m, mag = primary_mask(df)
        nprim += int(m.sum())
        if m.sum() == 0:
            continue
        sub = df.loc[m, cols].copy()
        sub["mag"] = mag[m]
        sub["prog"] = "1087"
        sub["filt"] = "F146"
        sub["exp"] = "_".join(os.path.basename(f).split("_")[:2])
        frames.append(sub)
    out = pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()
    out["det"] = out["det"].astype(int)
    out = add_halves(out)
    log.append(f"TierA: files={nfile} rows={nrow} primary={nprim}")
    return out, log


def load_tierB():
    cols = ["x_psf", "y_psf", "psf_flux", "psf_flux_err", "ellipticity",
            "orientation_sky", "orientation_pix", "semimajor", "semiminor",
            "fwhm", "nn_distance", "is_extended", "image_flags", "psf_flags",
            "prog", "exp", "filt", "det"]
    frames, log = [], []
    nfile = nrow = nprim = 0
    for f in sorted(glob.glob(os.path.join(TIER_B_DIR, "*.parquet"))):
        try:
            t = pq.read_table(f, columns=cols)
        except Exception as e:
            log.append(f"UNREADABLE {f}: {e}")
            continue
        nfile += 1
        nrow += t.num_rows
        df = t.to_pandas()
        m, mag = primary_mask(df)
        nprim += int(m.sum())
        if m.sum() == 0:
            continue
        sub = df.loc[m].copy()
        sub["mag"] = mag[m]
        frames.append(sub)
    out = pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()
    out["prog"] = out["prog"].astype(str)
    out["filt"] = out["filt"].astype(str).str.upper()
    out["det"] = out["det"].astype(int)
    out["exp"] = out["exp"].astype(str)
    ph = np.deg2rad(out["orientation_pix"].to_numpy(dtype=float))
    sh = np.deg2rad(out["orientation_sky"].to_numpy(dtype=float))
    out["e1p"] = out["ellipticity"].to_numpy(dtype=float) * np.cos(2 * ph)
    out["e2p"] = out["ellipticity"].to_numpy(dtype=float) * np.sin(2 * ph)
    out["e1s"] = out["ellipticity"].to_numpy(dtype=float) * np.cos(2 * sh)
    out["e2s"] = out["ellipticity"].to_numpy(dtype=float) * np.sin(2 * sh)
    out = add_halves(out)
    log.append(f"TierB: files={nfile} rows={nrow} primary={nprim}")
    return out, log


# ---------- Tier B (full shapes; follows muse_deeppsfspatial) ----------

def det_reference_B(df):
    rows = []
    for det, g in df.groupby("det", sort=True):
        rows.append(dict(prog="1087", filt="F146", det=int(det), tier="B",
                         n_det_total=len(g), n_exp_det=g["exp"].nunique(),
                         fwhm_det=g["fwhm"].median(), semi_det=g["semimajor"].median(),
                         e1p_det=g["e1p"].median(), e2p_det=g["e2p"].median(),
                         e1s_det=g["e1s"].median(), e2s_det=g["e2s"].median(),
                         mad_fwhm=mad_sigma(g["fwhm"]), mad_semi=mad_sigma(g["semimajor"]),
                         mad_e1p=mad_sigma(g["e1p"]), mad_e2p=mad_sigma(g["e2p"])))
    return pd.DataFrame(rows)


def bin_maps_B(df, ref, grid, fwhm=None, e1p=None, e2p=None):
    w = 4096.0 / grid
    d = pd.DataFrame({
        "prog": df["prog"].values, "filt": df["filt"].values, "det": df["det"].values,
        "exp": df["exp"].values,
        "bx": np.clip((df["x_psf"].to_numpy(dtype=float) // w).astype(int), 0, grid - 1),
        "by": np.clip((df["y_psf"].to_numpy(dtype=float) // w).astype(int), 0, grid - 1),
        "fwhm_raw": (df["fwhm"].to_numpy(dtype=float) if fwhm is None else fwhm),
        "semi": df["semimajor"].to_numpy(dtype=float),
        "e1p": (df["e1p"].to_numpy(dtype=float) if e1p is None else e1p),
        "e2p": (df["e2p"].to_numpy(dtype=float) if e2p is None else e2p),
        "e1s": df["e1s"].to_numpy(dtype=float), "e2s": df["e2s"].to_numpy(dtype=float),
    })
    g = d.groupby(["prog", "filt", "det", "bx", "by"], sort=True)
    bins = g.agg(n=("semi", "size"), n_exp=("exp", "nunique"),
                 fwhm_bin=("fwhm_raw", "median"), semi_bin=("semi", "median"),
                 e1p_bin=("e1p", "median"), e2p_bin=("e2p", "median"),
                 e1s_bin=("e1s", "median"), e2s_bin=("e2s", "median")).reset_index()
    bins = bins.merge(ref.drop(columns=["tier"]), on=["prog", "filt", "det"], how="left")
    bins["df"] = (bins["fwhm_bin"] - bins["fwhm_det"]) / bins["fwhm_det"]
    bins["ds"] = (bins["semi_bin"] - bins["semi_det"]) / bins["semi_det"]
    bins["de1"] = bins["e1p_bin"] - bins["e1p_det"]
    bins["de2"] = bins["e2p_bin"] - bins["e2p_det"]
    bins["absde"] = np.hypot(bins["de1"], bins["de2"])
    bins["sig_df_bin"] = 1.2533 * bins["mad_fwhm"] / np.sqrt(bins["n"]) / bins["fwhm_det"]
    bins["sig_e1_bin"] = 1.2533 * bins["mad_e1p"] / np.sqrt(bins["n"])
    bins["sig_e2_bin"] = 1.2533 * bins["mad_e2p"] / np.sqrt(bins["n"])
    return bins


def amplitudes_B(bins, ref):
    rows = []
    b = bins[bins["n"] >= 20]
    refd = ref.set_index("det")
    for det, g in b.groupby("det", sort=True):
        r = refd.loc[int(det)]
        w = g["n"].to_numpy(dtype=float)
        if len(g) < 4 or w.sum() == 0:
            continue

        def amp(vals):
            return float(np.sqrt(np.sum(w * np.asarray(vals, dtype=float) ** 2) / w.sum()))

        a_fwhm, a_semi = amp(g["df"]), amp(g["ds"])
        a_e = float(np.sqrt(np.sum(w * (g["de1"].to_numpy() ** 2 + g["de2"].to_numpy() ** 2)) / w.sum()))
        s_df = g["sig_df_bin"].to_numpy(dtype=float)
        draws_f = rng.normal(0.0, s_df, size=(2000, len(g)))
        noise_f = np.sqrt((draws_f ** 2 * w).sum(axis=1) / w.sum())
        s1, s2 = g["sig_e1_bin"].to_numpy(dtype=float), g["sig_e2_bin"].to_numpy(dtype=float)
        d1 = rng.normal(0.0, s1, size=(2000, len(g))); d2 = rng.normal(0.0, s2, size=(2000, len(g)))
        noise_e = np.sqrt(((d1 ** 2 + d2 ** 2) * w).sum(axis=1) / w.sum())
        nf, ne = float(np.median(noise_f)), float(np.median(noise_e))
        rows.append(dict(prog="1087", filt="F146", tier="B", det=int(det), nbins=len(g),
                         nrows=int(w.sum()),
                         A_fwhm=a_fwhm, A_fwhm_noise=nf,
                         A_fwhm_noise95=float(np.percentile(noise_f, 95)),
                         A_fwhm_sig=float(np.sqrt(max(a_fwhm ** 2 - nf ** 2, 0.0))),
                         A_semi=a_semi,
                         A_e=a_e, A_e_noise=ne, A_e_noise95=float(np.percentile(noise_e, 95)),
                         A_e_sig=float(np.sqrt(max(a_e ** 2 - ne ** 2, 0.0))),
                         df_range=float(g["df"].max() - g["df"].min()),
                         absde_range=float(g["absde"].max() - g["absde"].min()),
                         med_abs_df=float(g["df"].abs().median()),
                         fwhm_det=float(r["fwhm_det"]),
                         e_det_abs=float(np.hypot(r["e1p_det"], r["e2p_det"]))))
    return pd.DataFrame(rows)


def corr_pair_B(b1, b2, minn=10):
    m = b1.merge(b2, on=["prog", "filt", "det", "bx", "by"], suffixes=("_1", "_2"))
    m = m[(m["n_1"] >= minn) & (m["n_2"] >= minn)]
    rows = []
    for det, g in m.groupby("det", sort=True):
        if len(g) < 4:
            continue
        r_df = np.corrcoef(g["df_1"], g["df_2"])[0, 1] if g["df_1"].std() > 0 and g["df_2"].std() > 0 else np.nan
        x = np.concatenate([g["de1_1"], g["de2_1"]]); y = np.concatenate([g["de1_2"], g["de2_2"]])
        r_de = np.corrcoef(x, y)[0, 1] if x.std() > 0 and y.std() > 0 else np.nan
        rows.append(dict(prog="1087", filt="F146", tier="B", det=int(det), nbins=len(g),
                         r_df=r_df, r_de=r_de,
                         madiff_df=float(np.median(np.abs(g["df_1"] - g["df_2"]))),
                         madiff_de=float(np.median(np.hypot(g["de1_1"] - g["de1_2"], g["de2_1"] - g["de2_2"])))))
    return pd.DataFrame(rows), m


# ---------- Tier A (FWHM only) ----------

def det_reference_A(df):
    rows = []
    for det, g in df.groupby("det", sort=True):
        rows.append(dict(prog="1087", filt="F146", det=int(det), tier="A",
                         n_det_total=len(g), n_exp_det=g["exp"].nunique(),
                         fwhm_det=g["fwhm"].median(), semi_det=np.nan,
                         e1p_det=np.nan, e2p_det=np.nan, e1s_det=np.nan, e2s_det=np.nan,
                         mad_fwhm=mad_sigma(g["fwhm"]), mad_semi=np.nan,
                         mad_e1p=np.nan, mad_e2p=np.nan))
    return pd.DataFrame(rows)


def bin_maps_A(df, ref, grid, fwhm=None):
    w = 4096.0 / grid
    d = pd.DataFrame({
        "prog": df["prog"].values, "filt": df["filt"].values, "det": df["det"].values,
        "exp": df["exp"].values,
        "bx": np.clip((df["x_psf"].to_numpy(dtype=float) // w).astype(int), 0, grid - 1),
        "by": np.clip((df["y_psf"].to_numpy(dtype=float) // w).astype(int), 0, grid - 1),
        "fwhm_raw": (df["fwhm"].to_numpy(dtype=float) if fwhm is None else fwhm),
    })
    g = d.groupby(["prog", "filt", "det", "bx", "by"], sort=True)
    bins = g.agg(n=("fwhm_raw", "size"), n_exp=("exp", "nunique"),
                 fwhm_bin=("fwhm_raw", "median")).reset_index()
    bins = bins.merge(ref.drop(columns=["tier"]), on=["prog", "filt", "det"], how="left")
    bins["df"] = (bins["fwhm_bin"] - bins["fwhm_det"]) / bins["fwhm_det"]
    bins["sig_df_bin"] = 1.2533 * bins["mad_fwhm"] / np.sqrt(bins["n"]) / bins["fwhm_det"]
    return bins


def amplitudes_A(bins, ref, mc=True):
    rows = []
    b = bins[bins["n"] >= 20]
    refd = ref.set_index("det")
    for det, g in b.groupby("det", sort=True):
        r = refd.loc[int(det)]
        w = g["n"].to_numpy(dtype=float)
        if len(g) < 4 or w.sum() == 0:
            continue
        a_fwhm = float(np.sqrt(np.sum(w * g["df"].to_numpy(dtype=float) ** 2) / w.sum()))
        if mc:
            s_df = g["sig_df_bin"].to_numpy(dtype=float)
            draws = rng.normal(0.0, s_df, size=(2000, len(g)))
            noise = np.sqrt((draws ** 2 * w).sum(axis=1) / w.sum())
            nf = float(np.median(noise)); n95 = float(np.percentile(noise, 95))
        else:
            nf, n95 = 0.0, 0.0
        rows.append(dict(prog="1087", filt="F146", tier="A", det=int(det), nbins=len(g),
                         nrows=int(w.sum()),
                         A_fwhm=a_fwhm, A_fwhm_noise=nf, A_fwhm_noise95=n95,
                         A_fwhm_sig=float(np.sqrt(max(a_fwhm ** 2 - nf ** 2, 0.0))) if mc else np.nan,
                         A_semi=np.nan, A_e=np.nan, A_e_noise=np.nan, A_e_noise95=np.nan,
                         A_e_sig=np.nan,
                         df_range=float(g["df"].max() - g["df"].min()), absde_range=np.nan,
                         med_abs_df=float(g["df"].abs().median()),
                         fwhm_det=float(r["fwhm_det"]), e_det_abs=np.nan))
    return pd.DataFrame(rows)


def corr_pair_A(b1, b2, minn=10):
    m = b1.merge(b2, on=["prog", "filt", "det", "bx", "by"], suffixes=("_1", "_2"))
    m = m[(m["n_1"] >= minn) & (m["n_2"] >= minn)]
    rows = []
    for det, g in m.groupby("det", sort=True):
        if len(g) < 4:
            continue
        r_df = np.corrcoef(g["df_1"], g["df_2"])[0, 1] if g["df_1"].std() > 0 and g["df_2"].std() > 0 else np.nan
        rows.append(dict(prog="1087", filt="F146", tier="A", det=int(det), nbins=len(g),
                         r_df=r_df, r_de=np.nan,
                         madiff_df=float(np.median(np.abs(g["df_1"] - g["df_2"]))),
                         madiff_de=np.nan))
    return pd.DataFrame(rows), m


# ---------- shared variogram ----------

def variogram_scale(bins_by_grid, tier, quantities):
    lags_nom = np.array([512., 1024., 2048., 3072., 4096.])
    scale_rows, var_rows = [], []
    chosen = None
    for grid in (8, 4):
        b = bins_by_grid[grid]
        cnt = b[b["n"] >= 20].groupby("det")["n"].count()
        qual = cnt[cnt >= 16]
        if len(qual) >= 9:
            chosen = (grid, b[b["det"].isin(qual.index)])
            break
    if chosen is None:
        for q in quantities:
            scale_rows.append(dict(prog="1087", filt="F146", tier=tier, quantity=q, grid=np.nan,
                                   n_dets_qual=0, structure_scale="NOT_MEASURED", rho=None))
        return pd.DataFrame(scale_rows), pd.DataFrame(var_rows)
    grid, b = chosen
    s = 4096.0 / grid
    gam = {q: np.zeros(len(lags_nom)) for q in quantities}
    cntp = np.zeros(len(lags_nom))
    for det, g in b.groupby("det"):
        g = g[g["n"] >= 20]
        if len(g) < 16:
            continue
        bx, by = g["bx"].to_numpy(dtype=float), g["by"].to_numpy(dtype=float)
        vals = {q: g["df"].to_numpy(dtype=float) if q == "df" else None for q in quantities}
        for i in range(len(g)):
            for j in range(i + 1, len(g)):
                h = s * np.hypot(bx[i] - bx[j], by[i] - by[j])
                k = int(np.argmin(np.abs(lags_nom - h)))
                if "df" in quantities:
                    gam["df"][k] += 0.5 * (vals["df"][i] - vals["df"][j]) ** 2
                if "de" in quantities:
                    gam["de"][k] += 0.5 * ((g["de1"].iloc[i] - g["de1"].iloc[j]) ** 2
                                           + (g["de2"].iloc[i] - g["de2"].iloc[j]) ** 2)
                cntp[k] += 1
    for q in quantities:
        with np.errstate(divide="ignore", invalid="ignore"):
            gv = np.where(cntp > 0, gam[q] / np.maximum(cntp, 1), np.nan)
        var_rows.append(dict(prog="1087", filt="F146", tier=tier, quantity=q, grid=grid,
                             **{f"gamma_{int(l)}": (None if np.isnan(v) else float(v))
                                for l, v in zip(lags_nom, gv)},
                             **{f"npairs_{int(l)}": int(c) for l, c in zip(lags_nom, cntp)}))
        finite = np.isfinite(gv)
        if finite.sum() < 2 or gv[finite][-1] <= 0:
            scale_rows.append(dict(prog="1087", filt="F146", tier=tier, quantity=q, grid=grid,
                                   n_dets_qual=int(b["det"].nunique()),
                                   structure_scale="NOT_MEASURED", rho=None))
            continue
        rho = 1.0 - gv / gv[finite][-1]
        scale = f">{int(lags_nom[finite][-1])}"
        prev = None
        for i in range(len(rho)):
            if np.isfinite(rho[i]) and rho[i] < 0.5:
                if prev is None:
                    scale = f"<={int(lags_nom[i])}"
                else:
                    lo, hi = lags_nom[prev], lags_nom[i]
                    rlo, rhi = rho[prev], rho[i]
                    crossed = lo + (0.5 - rlo) * (hi - lo) / (rhi - rlo) if rhi != rlo else hi
                    scale = f"{crossed:.0f}"
                break
            if np.isfinite(rho[i]):
                prev = i
        scale_rows.append(dict(prog="1087", filt="F146", tier=tier, quantity=q, grid=grid,
                               n_dets_qual=int(b["det"].nunique()), structure_scale=scale,
                               rho=";".join("" if not np.isfinite(v) else f"{v:.3f}" for v in rho)))
    return pd.DataFrame(scale_rows), pd.DataFrame(var_rows)


def slope_rms(t, r):
    t = np.asarray(t, dtype=float); r = np.asarray(r, dtype=float)
    sl = float(np.sum(t * r) / np.sum(t * t)) if np.sum(t * t) > 0 else np.nan
    return sl, float(np.sqrt(np.mean((r - t) ** 2)))


def main():
    os.makedirs(WORK, exist_ok=True)
    dfA, logA = load_tierA()
    print("\n".join(logA), f"TierA primary rows={len(dfA)}", flush=True)
    dfB, logB = load_tierB()
    print("\n".join(logB), f"TierB primary rows={len(dfB)}", flush=True)
    with open(f"{WORK}/load_log.txt", "w") as fh:
        fh.write("\n".join(logA + logB) + f"\nTierA primary={len(dfA)}\nTierB primary={len(dfB)}\n")

    refA = det_reference_A(dfA)
    refB = det_reference_B(dfB)
    pd.concat([refA, refB], ignore_index=True).to_csv(f"{WORK}/detector_reference.csv", index=False)

    binsA = {g: bin_maps_A(dfA, refA, g) for g in (2, 4, 8)}
    binsB = {g: bin_maps_B(dfB, refB, g) for g in (2, 4, 8)}
    for g in (2, 4, 8):
        binsA[g].to_csv(f"{WORK}/binsA{g}.csv", index=False)
        binsB[g].to_csv(f"{WORK}/binsB{g}.csv", index=False)

    ampsA = amplitudes_A(binsA[4], refA)
    ampsB = amplitudes_B(binsB[4], refB)
    amps = pd.concat([ampsA, ampsB], ignore_index=True)
    amps.to_csv(f"{WORK}/amplitudes.csv", index=False)

    scA, vgA = variogram_scale(binsA, "A", ["df"])
    scB, vgB = variogram_scale(binsB, "B", ["df", "de"])
    pd.concat([scA, scB], ignore_index=True).to_csv(f"{WORK}/structure_scales.csv", index=False)
    pd.concat([vgA, vgB], ignore_index=True).to_csv(f"{WORK}/variogram.csv", index=False)

    pooled = []

    # Tier A controls (df only)
    c1a_A = bin_maps_A(dfA[dfA.exp_half == 0], refA, 4); c1b_A = bin_maps_A(dfA[dfA.exp_half == 1], refA, 4)
    c1_A, _ = corr_pair_A(c1a_A, c1b_A, minn=10); c1_A.insert(1, "control", "C1_exposure_halves")
    c2a_A = bin_maps_A(dfA[dfA.bright], refA, 4); c2b_A = bin_maps_A(dfA[~dfA.bright], refA, 4)
    c2_A, _ = corr_pair_A(c2a_A, c2b_A, minn=10); c2_A.insert(1, "control", "C2_bright_faint")

    # Tier B controls (df + de)
    c1a_B = bin_maps_B(dfB[dfB.exp_half == 0], refB, 4); c1b_B = bin_maps_B(dfB[dfB.exp_half == 1], refB, 4)
    c1_B, _ = corr_pair_B(c1a_B, c1b_B, minn=10); c1_B.insert(1, "control", "C1_exposure_halves")
    c2a_B = bin_maps_B(dfB[dfB.bright], refB, 4); c2b_B = bin_maps_B(dfB[~dfB.bright], refB, 4)
    c2_B, _ = corr_pair_B(c2a_B, c2b_B, minn=10); c2_B.insert(1, "control", "C2_bright_faint")

    controls = pd.concat([c1_A, c2_A, c1_B, c2_B], ignore_index=True)
    controls.to_csv(f"{WORK}/controls.csv", index=False)
    for tier, c1, c2 in (("A", c1_A, c2_A), ("B", c1_B, c2_B)):
        for name, c in (("C1_exposure_halves", c1), ("C2_bright_faint", c2)):
            pooled.append(dict(control=name, tier=tier, stat="median_r_df", value=float(c["r_df"].median())))
            pooled.append(dict(control=name, tier=tier, stat="median_r_de", value=float(c["r_de"].median())))
            pooled.append(dict(control=name, tier=tier, stat="median_madiff_df", value=float(c["madiff_df"].median())))
            pooled.append(dict(control=name, tier=tier, stat="median_madiff_de", value=float(c["madiff_de"].median())))

    # C3 scrambles x10
    # Tier A
    base4_A = (np.clip((dfA["x_psf"].to_numpy(dtype=float) // 1024).astype(int), 0, 3),
               np.clip((dfA["y_psf"].to_numpy(dtype=float) // 1024).astype(int), 0, 3))
    detsA = dfA["det"].to_numpy()
    scrA = []
    for seed in range(3000, 3010):
        r2 = np.random.default_rng(seed)
        bx, by = base4_A[0].copy(), base4_A[1].copy()
        for det in np.unique(detsA):
            idx = np.where(detsA == det)[0]
            p = r2.permutation(len(idx))
            bx[idx] = base4_A[0][idx][p]; by[idx] = base4_A[1][idx][p]
        d = pd.DataFrame({"prog": "1087", "filt": "F146", "det": detsA, "bx": bx, "by": by,
                          "fwhm": dfA["fwhm"].to_numpy(dtype=float)})
        gb = d.groupby(["prog", "filt", "det", "bx", "by"], sort=True).agg(
            n=("fwhm", "size"), fwhm_bin=("fwhm", "median")).reset_index()
        gb = gb.merge(refA.drop(columns=["tier"]).drop(columns=[c for c in refA.columns if c.startswith(("semi", "e1", "e2", "mad_semi", "mad_e"))]),
                      on=["prog", "filt", "det"], how="left")
        gb["df"] = (gb["fwhm_bin"] - gb["fwhm_det"]) / gb["fwhm_det"]
        sa = amplitudes_A(gb.assign(sig_df_bin=0.0), refA, mc=False)
        scrA.append(float(sa["A_fwhm"].median()))
    pooled.append(dict(control="C3_scramble", tier="A", stat="median_A_fwhm_scramble", value=float(np.median(scrA))))
    pooled.append(dict(control="C3_scramble", tier="A", stat="sd_A_fwhm_scramble", value=float(np.std(scrA, ddof=1))))

    # Tier B scramble (deep code path, constant prog/filt)
    base_bx = np.clip((dfB["x_psf"].to_numpy(dtype=float) // 1024).astype(int), 0, 3)
    base_by = np.clip((dfB["y_psf"].to_numpy(dtype=float) // 1024).astype(int), 0, 3)
    detsB = dfB["det"].to_numpy()
    scrB_f, scrB_e = [], []
    for seed in range(3000, 3010):
        r2 = np.random.default_rng(seed)
        bx, by = base_bx.copy(), base_by.copy()
        for det in np.unique(detsB):
            idx = np.where(detsB == det)[0]
            p = r2.permutation(len(idx))
            bx[idx] = base_bx[idx][p]; by[idx] = base_by[idx][p]
        d = pd.DataFrame({"prog": dfB["prog"].values, "filt": dfB["filt"].values,
                          "det": detsB, "bx": bx, "by": by,
                          "fwhm": dfB["fwhm"].to_numpy(dtype=float),
                          "e1p": dfB["e1p"].to_numpy(dtype=float),
                          "e2p": dfB["e2p"].to_numpy(dtype=float)})
        gb = d.groupby(["prog", "filt", "det", "bx", "by"], sort=True).agg(
            n=("fwhm", "size"), fwhm_bin=("fwhm", "median"),
            e1p_bin=("e1p", "median"), e2p_bin=("e2p", "median")).reset_index()
        gb = gb.merge(refB.drop(columns=["tier"]), on=["prog", "filt", "det"], how="left")
        gb["df"] = (gb["fwhm_bin"] - gb["fwhm_det"]) / gb["fwhm_det"]
        gb["de1"] = gb["e1p_bin"] - gb["e1p_det"]; gb["de2"] = gb["e2p_bin"] - gb["e2p_det"]
        gb["absde"] = np.hypot(gb["de1"], gb["de2"])
        sa = amplitudes_B(gb.assign(sig_df_bin=0.0, sig_e1_bin=0.0, sig_e2_bin=0.0,
                                    semi_bin=gb["fwhm_bin"], ds=gb["df"]), refB)
        scrB_f.append(float(sa["A_fwhm"].median())); scrB_e.append(float(sa["A_e"].median()))
    pooled.append(dict(control="C3_scramble", tier="B", stat="median_A_fwhm_scramble", value=float(np.median(scrB_f))))
    pooled.append(dict(control="C3_scramble", tier="B", stat="sd_A_fwhm_scramble", value=float(np.std(scrB_f, ddof=1))))
    pooled.append(dict(control="C3_scramble", tier="B", stat="median_A_e_scramble", value=float(np.median(scrB_e))))
    pooled.append(dict(control="C3_scramble", tier="B", stat="sd_A_e_scramble", value=float(np.std(scrB_e, ddof=1))))

    # C4 planted, Tier A (df only)
    xA = dfA["x_psf"].to_numpy(dtype=float); yA = dfA["y_psf"].to_numpy(dtype=float)
    facA = 1.0 + 0.03 * np.sin(2 * np.pi * xA / 4096.0) * np.cos(np.pi * yA / 4096.0)
    dplantA = dfA.copy(); dplantA["fwhm"] = dfA["fwhm"].to_numpy(dtype=float) * facA
    ref_pA = det_reference_A(dplantA)
    bins_pA = bin_maps_A(dplantA, ref_pA, 4)
    dtrA = pd.DataFrame({"det": detsA, "bx": base4_A[0], "by": base4_A[1], "t_df": facA - 1.0})
    truthA = dtrA.groupby(["det", "bx", "by"], sort=True).agg(t_df=("t_df", "median"), n=("t_df", "size")).reset_index()
    mpA = bins_pA.merge(truthA, on=["det", "bx", "by"], suffixes=("", "_t"))
    mpA = mpA[mpA["n"] >= 20]
    s, rr = slope_rms(mpA["t_df"], mpA["df"])
    pooled.append(dict(control="C4_planted", tier="A", stat="slope_df", value=s))
    pooled.append(dict(control="C4_planted", tier="A", stat="rms_df", value=rr))

    # C4 planted, Tier B (df + de)
    x = dfB["x_psf"].to_numpy(dtype=float); y = dfB["y_psf"].to_numpy(dtype=float)
    fac = 1.0 + 0.03 * np.sin(2 * np.pi * x / 4096.0) * np.cos(np.pi * y / 4096.0)
    add1 = 0.02 * np.sin(2 * np.pi * y / 4096.0); add2 = 0.02 * np.cos(2 * np.pi * x / 4096.0)
    dplant = dfB.copy()
    dplant["fwhm"] = dfB["fwhm"].to_numpy(dtype=float) * fac
    dplant["e1p"] = dfB["e1p"].to_numpy(dtype=float) + add1
    dplant["e2p"] = dfB["e2p"].to_numpy(dtype=float) + add2
    ref_p = det_reference_B(dplant)
    bins_p = bin_maps_B(dplant, ref_p, 4)
    dtr = pd.DataFrame({"prog": dfB["prog"].values, "filt": dfB["filt"].values, "det": detsB,
                        "bx": base_bx, "by": base_by, "t_df": fac - 1.0, "t_de1": add1, "t_de2": add2})
    truth = dtr.groupby(["prog", "filt", "det", "bx", "by"], sort=True).agg(
        t_df=("t_df", "median"), t_de1=("t_de1", "median"), t_de2=("t_de2", "median"), n=("t_df", "size")).reset_index()
    mp = bins_p.merge(truth, on=["prog", "filt", "det", "bx", "by"], suffixes=("", "_t"))
    mp = mp[mp["n"] >= 20]
    s_df, rms_df = slope_rms(mp["t_df"], mp["df"])
    s1, rms1 = slope_rms(mp["t_de1"], mp["de1"]); s2, rms2 = slope_rms(mp["t_de2"], mp["de2"])
    pooled.append(dict(control="C4_planted", tier="B", stat="slope_df", value=s_df))
    pooled.append(dict(control="C4_planted", tier="B", stat="rms_df", value=rms_df))
    pooled.append(dict(control="C4_planted", tier="B", stat="slope_de1", value=s1))
    pooled.append(dict(control="C4_planted", tier="B", stat="slope_de2", value=s2))
    pooled.append(dict(control="C4_planted", tier="B", stat="rms_de", value=float(np.hypot(rms1, rms2))))
    pd.DataFrame(pooled).to_csv(f"{WORK}/controls_pooled.csv", index=False)

    # Outlier gate, Tier B only (frozen)
    b4 = binsB[4].copy()
    sig_de_norm = np.hypot(b4["sig_e1_bin"], b4["sig_e2_bin"])
    cand = b4[(b4["n"] >= 30) & (b4["df"].abs() > 5 * b4["sig_df_bin"])
              & (b4["absde"] > 5 * sig_de_norm)].copy()
    if len(cand):
        h1 = c1a_B.set_index(["prog", "filt", "det", "bx", "by"])
        h2 = c1b_B.set_index(["prog", "filt", "det", "bx", "by"])
        br = c2a_B.set_index(["prog", "filt", "det", "bx", "by"])
        fa = c2b_B.set_index(["prog", "filt", "det", "bx", "by"])
        keep = []
        for _, r in cand.iterrows():
            k = (r["prog"], r["filt"], int(r["det"]), int(r["bx"]), int(r["by"]))
            try:
                a, b = h1.loc[k], h2.loc[k]
                if not (a["n"] >= 10 and b["n"] >= 10):
                    continue
                if not (np.sign(a["df"]) == np.sign(b["df"]) and a["df"] * b["df"] > 0):
                    continue
                if float(a["de1"] * b["de1"] + a["de2"] * b["de2"]) <= 0:
                    continue
                ba, fb = br.loc[k], fa.loc[k]
                if not (ba["df"] * fb["df"] > 0):
                    continue
            except KeyError:
                continue
            keep.append(k)
        keepset = set(keep)
        cand = cand[cand.apply(lambda r: (r["prog"], r["filt"], int(r["det"]), int(r["bx"]), int(r["by"])) in keepset, axis=1)]
    cand.to_csv(f"{WORK}/outliers.csv", index=False)

    lines = [f"TierA primary rows: {len(dfA)} exposures={dfA['exp'].nunique()}",
             f"TierB primary rows: {len(dfB)} exposures={dfB['exp'].nunique()}", ""]
    for tier, amps_t in (("A", ampsA), ("B", ampsB)):
        if len(amps_t):
            lines.append(f"Tier{tier} detectors={len(amps_t)} A_fwhm med={amps_t['A_fwhm'].median():.4f} "
                         f"noise={amps_t['A_fwhm_noise'].median():.4f} sig={amps_t['A_fwhm_sig'].median():.4f} | "
                         f"A_e med={amps_t['A_e'].median():.4f} noise={amps_t['A_e_noise'].median():.4f} "
                         f"sig={amps_t['A_e_sig'].median():.4f} | df_range med={amps_t['df_range'].median():.4f}")
    lines.append("")
    lines.append(f"C1 TierA median r_df={c1_A['r_df'].median():.3f} (n_det={len(c1_A)}); "
                 f"C1 TierB median r_df={c1_B['r_df'].median():.3f} r_de={c1_B['r_de'].median():.3f} (n_det={len(c1_B)})")
    lines.append(f"C2 TierA median r_df={c2_A['r_df'].median():.3f}; "
                 f"C2 TierB median r_df={c2_B['r_df'].median():.3f} r_de={c2_B['r_de'].median():.3f}")
    lines.append(f"outlier bins passing frozen gate (TierB): {len(cand)}")
    for nm, dfr in (("TierA", dfA), ("TierB", dfB)):
        if len(dfr):
            flags = dfr["image_flags"].to_numpy(dtype=np.int64)
            bitfrac = [(b, float(np.mean((flags >> b) & 1))) for b in range(32)]
            lines.append(f"{nm} image_flags bits >0.5%: " +
                         (", ".join(f"b{b}={v:.3f}" for b, v in bitfrac if v > 0.005) or "none"))
            lines.append(f"{nm} OTHER_BAD_PIXEL (bit30) fraction: {float(np.mean((flags >> 30) & 1)):.4f}")
    with open(f"{WORK}/summary_numbers.txt", "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines), flush=True)
    print("MEASURE_DONE", flush=True)


if __name__ == "__main__":
    main()
