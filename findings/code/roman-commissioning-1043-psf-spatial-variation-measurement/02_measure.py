#!/usr/bin/env python3
"""PSF spatial variation measurement (muse_1043psfspatial). Frozen RULES.md (2026-12-13)
defines the sample, grids, estimators, controls C1-C4 and the outlier gate.
Run from the project root. Reads audited on-disk slim L4 catalogues (read-only)."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import glob
import json

import numpy as np
import pandas as pd
import pyarrow.parquet as pq

WORK = "work/muse_1043psfspatial"
SOURCES = [("1043", "work/muse_1043psfspatial/cat_slim1043")]
COLS = ["x_psf", "y_psf", "psf_flux", "psf_flux_err", "ellipticity",
        "orientation_sky", "orientation_pix", "semimajor", "semiminor",
        "fwhm", "nn_distance", "is_extended", "prog", "exp", "filt", "det",
        "image_flags", "psf_flags"]
SEED = 20261213
rng = np.random.default_rng(SEED)


def mad_sigma(v):
    v = np.asarray(v, dtype=float)
    v = v[np.isfinite(v)]
    if v.size == 0:
        return np.nan
    return 1.4826 * np.median(np.abs(v - np.median(v)))


def load_primary():
    frames, log = [], []
    for prog, d in SOURCES:
        files = sorted(glob.glob(os.path.join(d, "*.parquet")))
        nfile = nrow = nprim = 0
        for f in files:
            try:
                t = pq.read_table(f, columns=COLS)
            except Exception as e:  # logged, never silent
                log.append(f"UNREADABLE {f}: {e}")
                continue
            nfile += 1
            nrow += t.num_rows
            df = t.to_pandas()
            flux = df["psf_flux"].to_numpy(dtype=float)
            with np.errstate(divide="ignore", invalid="ignore"):
                mag = 31.4 - 2.5 * np.log10(np.where(flux > 0, flux, np.nan))
                sn = flux / df["psf_flux_err"].to_numpy(dtype=float)
            m = ((flux > 0) & (mag >= 17.5) & (mag <= 21.0) & (sn > 50)
                 & (df["nn_distance"].to_numpy(dtype=float) > 1.0)
                 & (~df["is_extended"].fillna(True).to_numpy(dtype=bool))
                 & (df["x_psf"].to_numpy(dtype=float) >= 20) & (df["x_psf"].to_numpy(dtype=float) <= 4060)
                 & (df["y_psf"].to_numpy(dtype=float) >= 20) & (df["y_psf"].to_numpy(dtype=float) <= 4060))
            nprim += int(m.sum())
            if m.sum() == 0:
                continue
            sub = df.loc[m].copy()
            sub["mag"] = mag[m]
            frames.append(sub)
        log.append(f"{prog}: files={nfile} rows={nrow} primary={nprim}")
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
    # split-half by exposure: parity of exp index within (prog,filt), sorted by exp id
    half = np.zeros(len(out), dtype=int)
    for _, idx in out.groupby(["prog", "filt"], sort=False).groups.items():
        exps_sorted = sorted(out.loc[idx, "exp"].unique().tolist())
        parity = {e: i % 2 for i, e in enumerate(exps_sorted)}
        half[out.index.get_indexer(idx)] = out.loc[idx, "exp"].map(parity).to_numpy(dtype=int)
    out["exp_half"] = half
    out["bright"] = out["mag"] < 19.25
    with open(f"{WORK}/exposures_1043.json") as fh:
        _exps = json.load(fh)
    epoch_of = {d["exp"]: d["epoch"] for d in _exps}
    out["epoch"] = out["exp"].map(epoch_of).astype(int)
    out["epoch_half"] = np.where(out["epoch"].to_numpy() == 0, 0, 1)
    return out, log


def det_reference(df):
    rows = []
    for (prog, filt, det), g in df.groupby(["prog", "filt", "det"], sort=True):
        rows.append(dict(prog=prog, filt=filt, det=det, n_det_total=len(g),
                         fwhm_det=g["fwhm"].median(), semi_det=g["semimajor"].median(),
                         e1p_det=g["e1p"].median(), e2p_det=g["e2p"].median(),
                         e1s_det=g["e1s"].median(), e2s_det=g["e2s"].median(),
                         mad_fwhm=mad_sigma(g["fwhm"]), mad_semi=mad_sigma(g["semimajor"]),
                         mad_e1p=mad_sigma(g["e1p"]), mad_e2p=mad_sigma(g["e2p"]),
                         n_exp_det=g["exp"].nunique()))
    return pd.DataFrame(rows)


def bin_maps(df, ref, grid, fwhm=None, e1p=None, e2p=None):
    """Bin medians on a grid x grid detector grid; df/de vs the given reference."""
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
    bins = bins.merge(ref, on=["prog", "filt", "det"], how="left")
    bins["df"] = (bins["fwhm_bin"] - bins["fwhm_det"]) / bins["fwhm_det"]
    bins["ds"] = (bins["semi_bin"] - bins["semi_det"]) / bins["semi_det"]
    bins["de1"] = bins["e1p_bin"] - bins["e1p_det"]
    bins["de2"] = bins["e2p_bin"] - bins["e2p_det"]
    bins["absde"] = np.hypot(bins["de1"], bins["de2"])
    bins["sig_df_bin"] = 1.2533 * bins["mad_fwhm"] / np.sqrt(bins["n"]) / bins["fwhm_det"]
    bins["sig_e1_bin"] = 1.2533 * bins["mad_e1p"] / np.sqrt(bins["n"])
    bins["sig_e2_bin"] = 1.2533 * bins["mad_e2p"] / np.sqrt(bins["n"])
    return bins


def amplitudes(bins, ref):
    """Per (prog,filt,det) amplitudes on bins with n>=20 + MC noise (2000 draws)."""
    rows = []
    b = bins[bins["n"] >= 20]
    for (prog, filt, det), g in b.groupby(["prog", "filt", "det"], sort=True):
        r = ref[(ref.prog == prog) & (ref.filt == filt) & (ref.det == det)].iloc[0]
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
        rows.append(dict(prog=prog, filt=filt, det=det, nbins=len(g), nrows=int(w.sum()),
                         A_fwhm=a_fwhm, A_fwhm_noise=nf, A_fwhm_noise95=float(np.percentile(noise_f, 95)),
                         A_fwhm_sig=float(np.sqrt(max(a_fwhm ** 2 - nf ** 2, 0.0))),
                         A_semi=a_semi,
                         A_e=a_e, A_e_noise=ne, A_e_noise95=float(np.percentile(noise_e, 95)),
                         A_e_sig=float(np.sqrt(max(a_e ** 2 - ne ** 2, 0.0))),
                         df_range=float(g["df"].max() - g["df"].min()),
                         absde_range=float(g["absde"].max() - g["absde"].min()),
                         med_abs_df=float(g["df"].abs().median()),
                         fwhm_det=float(r["fwhm_det"]), e_det_abs=float(np.hypot(r["e1p_det"], r["e2p_det"]))))
    return pd.DataFrame(rows)


def variogram_scale(bins_by_grid):
    """Frozen structure-scale rule (see RULES.md). Returns (scale_rows, variogram_rows)."""
    lags_nom = np.array([512., 1024., 2048., 3072., 4096.])
    scale_rows, var_rows = [], []
    keys = sorted(bins_by_grid[4][["prog", "filt"]].drop_duplicates().itertuples(index=False, name=None))
    for prog, filt in keys:
        chosen = None
        for grid in (8, 4):
            b = bins_by_grid[grid]
            b = b[(b.prog == prog) & (b.filt == filt)]
            cnt = b[b["n"] >= 20].groupby("det")["n"].count()
            qual = cnt[cnt >= 16]
            if len(qual) >= 9:
                chosen = (grid, b[b["det"].isin(qual.index)])
                break
        if chosen is None:
            for q in ("df", "de"):
                scale_rows.append(dict(prog=prog, filt=filt, quantity=q, grid=np.nan,
                                       n_dets_qual=0, structure_scale="NOT_MEASURED", rho=None))
            continue
        grid, b = chosen
        s = 4096.0 / grid
        gam = {"df": np.zeros(len(lags_nom)), "de": np.zeros(len(lags_nom))}
        cntp = np.zeros(len(lags_nom))
        for det, g in b.groupby("det"):
            g = g[g["n"] >= 20]
            if len(g) < 16:
                continue
            bx, by = g["bx"].to_numpy(dtype=float), g["by"].to_numpy(dtype=float)
            dfv = g["df"].to_numpy(dtype=float)
            de1, de2 = g["de1"].to_numpy(dtype=float), g["de2"].to_numpy(dtype=float)
            for i in range(len(g)):
                for j in range(i + 1, len(g)):
                    h = s * np.hypot(bx[i] - bx[j], by[i] - by[j])
                    k = int(np.argmin(np.abs(lags_nom - h)))
                    gam["df"][k] += 0.5 * (dfv[i] - dfv[j]) ** 2
                    gam["de"][k] += 0.5 * ((de1[i] - de1[j]) ** 2 + (de2[i] - de2[j]) ** 2)
                    cntp[k] += 1
        for q in ("df", "de"):
            with np.errstate(divide="ignore", invalid="ignore"):
                gv = np.where(cntp > 0, gam[q] / np.maximum(cntp, 1), np.nan)
            var_rows.append(dict(prog=prog, filt=filt, quantity=q, grid=grid,
                                 **{f"gamma_{int(l)}": (None if np.isnan(v) else float(v))
                                    for l, v in zip(lags_nom, gv)},
                                 **{f"npairs_{int(l)}": int(c) for l, c in zip(lags_nom, cntp)}))
            finite = np.isfinite(gv)
            if finite.sum() < 2 or gv[finite][-1] <= 0:
                scale_rows.append(dict(prog=prog, filt=filt, quantity=q, grid=grid,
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
            scale_rows.append(dict(prog=prog, filt=filt, quantity=q, grid=grid,
                                   n_dets_qual=int(b["det"].nunique()),
                                   structure_scale=scale,
                                   rho=";".join("" if not np.isfinite(v) else f"{v:.3f}" for v in rho)))
    return pd.DataFrame(scale_rows), pd.DataFrame(var_rows)


def corr_pair(b1, b2, minn=10):
    m = b1.merge(b2, on=["prog", "filt", "det", "bx", "by"], suffixes=("_1", "_2"))
    m = m[(m["n_1"] >= minn) & (m["n_2"] >= minn)]
    rows = []
    for (prog, filt, det), g in m.groupby(["prog", "filt", "det"], sort=True):
        if len(g) < 4:
            continue
        r_df = np.corrcoef(g["df_1"], g["df_2"])[0, 1] if g["df_1"].std() > 0 and g["df_2"].std() > 0 else np.nan
        x = np.concatenate([g["de1_1"], g["de2_1"]]); y = np.concatenate([g["de1_2"], g["de2_2"]])
        r_de = np.corrcoef(x, y)[0, 1] if x.std() > 0 and y.std() > 0 else np.nan
        rows.append(dict(prog=prog, filt=filt, det=det, nbins=len(g), r_df=r_df, r_de=r_de,
                         madiff_df=float(np.median(np.abs(g["df_1"] - g["df_2"]))),
                         madiff_de=float(np.median(np.hypot(g["de1_1"] - g["de1_2"], g["de2_1"] - g["de2_2"])))))
    return pd.DataFrame(rows), m


def main():
    os.makedirs(WORK, exist_ok=True)
    df, log = load_primary()
    with open(f"{WORK}/load_log.txt", "w") as fh:
        fh.write("\n".join(log) + f"\nprimary rows total: {len(df)}\n")
    print("\n".join(log), flush=True)

    ref = det_reference(df)
    ref.to_csv(f"{WORK}/detector_reference.csv", index=False)

    bins = {g: bin_maps(df, ref, g) for g in (2, 4, 8)}
    bins[2].to_csv(f"{WORK}/bins2.csv", index=False)
    bins[4].to_csv(f"{WORK}/bins4.csv", index=False)
    bins[8].to_csv(f"{WORK}/bins8.csv", index=False)

    amps = amplitudes(bins[4], ref)
    amps.to_csv(f"{WORK}/amplitudes.csv", index=False)

    scales, variogram = variogram_scale(bins)
    scales.to_csv(f"{WORK}/structure_scales.csv", index=False)
    variogram.to_csv(f"{WORK}/variogram.csv", index=False)

    # C1 split-half BY EPOCH (primary, frozen RULES): E0 vs E1+E2 pooled.
    # C1b exposure-parity halves (secondary, deep-field definition).
    # C2 bright/faint. Full-detector reference for both halves throughout.
    cEa = bin_maps(df[df.epoch_half == 0], ref, 4); cEb = bin_maps(df[df.epoch_half == 1], ref, 4)
    cE, mE = corr_pair(cEa, cEb, minn=10); cE.insert(1, "control", "C1_epoch_halves")
    c1a = bin_maps(df[df.exp_half == 0], ref, 4); c1b = bin_maps(df[df.exp_half == 1], ref, 4)
    c1, m1 = corr_pair(c1a, c1b, minn=10); c1.insert(1, "control", "C1b_exposure_halves")
    c2a = bin_maps(df[df.bright], ref, 4); c2b = bin_maps(df[~df.bright], ref, 4)
    c2, m2 = corr_pair(c2a, c2b, minn=10); c2.insert(1, "control", "C2_bright_faint")
    controls = pd.concat([cE, c1, c2], ignore_index=True)
    controls.to_csv(f"{WORK}/controls.csv", index=False)

    pooled = []
    for name, c in (("C1_epoch_halves", cE), ("C1b_exposure_halves", c1), ("C2_bright_faint", c2)):
        pooled.append(dict(control=name, stat="median_r_df", value=float(c["r_df"].median())))
        pooled.append(dict(control=name, stat="median_r_de", value=float(c["r_de"].median())))
        pooled.append(dict(control=name, stat="median_madiff_df", value=float(c["madiff_df"].median())))
        pooled.append(dict(control=name, stat="median_madiff_de", value=float(c["madiff_de"].median())))

    # C3 position scramble x10 (seeds 3000..3009): shuffle grid-bin assignment within detector
    scr_f, scr_e = [], []
    base_bx = np.clip((df["x_psf"].to_numpy(dtype=float) // 1024).astype(int), 0, 3)
    base_by = np.clip((df["y_psf"].to_numpy(dtype=float) // 1024).astype(int), 0, 3)
    key = (df["prog"].astype(str) + df["filt"].astype(str) + df["det"].astype(str)).to_numpy()
    groups = {}
    for i, k in enumerate(key):
        groups.setdefault(k, []).append(i)
    for seed in range(3000, 3010):
        r2 = np.random.default_rng(seed)
        bx = base_bx.copy(); by = base_by.copy()
        for idx in groups.values():
            idx = np.asarray(idx)
            p = r2.permutation(len(idx))
            bx[idx] = base_bx[idx][p]; by[idx] = base_by[idx][p]
        d = pd.DataFrame({"prog": df["prog"].values, "filt": df["filt"].values,
                          "det": df["det"].values, "bx": bx, "by": by,
                          "fwhm": df["fwhm"].to_numpy(dtype=float),
                          "e1p": df["e1p"].to_numpy(dtype=float),
                          "e2p": df["e2p"].to_numpy(dtype=float)})
        gb = d.groupby(["prog", "filt", "det", "bx", "by"], sort=True).agg(
            n=("fwhm", "size"), fwhm_bin=("fwhm", "median"),
            e1p_bin=("e1p", "median"), e2p_bin=("e2p", "median")).reset_index()
        gb = gb.merge(ref, on=["prog", "filt", "det"], how="left")
        gb["df"] = (gb["fwhm_bin"] - gb["fwhm_det"]) / gb["fwhm_det"]
        gb["de1"] = gb["e1p_bin"] - gb["e1p_det"]; gb["de2"] = gb["e2p_bin"] - gb["e2p_det"]
        gb["absde"] = np.hypot(gb["de1"], gb["de2"])
        sa = amplitudes(gb.assign(sig_df_bin=0.0, sig_e1_bin=0.0, sig_e2_bin=0.0,
                                  semi_bin=gb["fwhm_bin"], ds=gb["df"], mad_fwhm=0.0,
                                  mad_e1p=0.0, mad_e2p=0.0), ref)
        # amplitudes() computes MC with the (zero) sigmas above only for noise cols; A cols are the scramble values
        scr_f.append(sa.groupby(["prog", "filt"])["A_fwhm"].median())
        scr_e.append(sa.groupby(["prog", "filt"])["A_e"].median())
    scr_f = pd.concat(scr_f, axis=1); scr_e = pd.concat(scr_e, axis=1)
    for (prog, filt) in scr_f.index:
        pooled.append(dict(control=f"C3_scramble_{prog}_{filt}", stat="median_A_fwhm_scramble",
                           value=float(scr_f.loc[(prog, filt)].median())))
        pooled.append(dict(control=f"C3_scramble_{prog}_{filt}", stat="sd_A_fwhm_scramble",
                           value=float(scr_f.loc[(prog, filt)].std())))
        pooled.append(dict(control=f"C3_scramble_{prog}_{filt}", stat="median_A_e_scramble",
                           value=float(scr_e.loc[(prog, filt)].median())))
        pooled.append(dict(control=f"C3_scramble_{prog}_{filt}", stat="sd_A_e_scramble",
                           value=float(scr_e.loc[(prog, filt)].std())))

    # C4 planted field through the binning pipeline
    x = df["x_psf"].to_numpy(dtype=float); y = df["y_psf"].to_numpy(dtype=float)
    fac = 1.0 + 0.03 * np.sin(2 * np.pi * x / 4096.0) * np.cos(np.pi * y / 4096.0)
    add1 = 0.02 * np.sin(2 * np.pi * y / 4096.0); add2 = 0.02 * np.cos(2 * np.pi * x / 4096.0)
    dplant = df.copy()
    dplant["fwhm"] = df["fwhm"].to_numpy(dtype=float) * fac
    dplant["e1p"] = df["e1p"].to_numpy(dtype=float) + add1
    dplant["e2p"] = df["e2p"].to_numpy(dtype=float) + add2
    dplant["semi_truth"] = fac - 1.0
    ref_p = det_reference(dplant)
    bins_p = bin_maps(dplant, ref_p, 4)
    dtr = pd.DataFrame({"prog": df["prog"].values, "filt": df["filt"].values, "det": df["det"].values,
                        "bx": base_bx, "by": base_by, "t_df": fac - 1.0, "t_de1": add1, "t_de2": add2})
    truth = dtr.groupby(["prog", "filt", "det", "bx", "by"], sort=True).agg(
        t_df=("t_df", "median"), t_de1=("t_de1", "median"), t_de2=("t_de2", "median"), n=("t_df", "size")).reset_index()
    mp = bins_p.merge(truth, on=["prog", "filt", "det", "bx", "by"], suffixes=("", "_t"))
    mp = mp[mp["n"] >= 20]
    for (prog, filt), g in mp.groupby(["prog", "filt"], sort=True):
        def slope_rms(t, r):
            t = np.asarray(t, dtype=float); r = np.asarray(r, dtype=float)
            sl = float(np.sum(t * r) / np.sum(t * t)) if np.sum(t * t) > 0 else np.nan
            return sl, float(np.sqrt(np.mean((r - t) ** 2)))
        s_df, rms_df = slope_rms(g["t_df"], g["df"])
        s1, rms1 = slope_rms(g["t_de1"], g["de1"]); s2, rms2 = slope_rms(g["t_de2"], g["de2"])
        pooled.append(dict(control="C4_planted", stat=f"slope_df_{prog}_{filt}", value=s_df))
        pooled.append(dict(control="C4_planted", stat=f"rms_df_{prog}_{filt}", value=rms_df))
        pooled.append(dict(control="C4_planted", stat=f"slope_de1_{prog}_{filt}", value=s1))
        pooled.append(dict(control="C4_planted", stat=f"slope_de2_{prog}_{filt}", value=s2))
        pooled.append(dict(control="C4_planted", stat=f"rms_de_{prog}_{filt}",
                           value=float(np.hypot(rms1, rms2))))
    pooled_df = pd.DataFrame(pooled)
    pooled_df.to_csv(f"{WORK}/controls_pooled.csv", index=False)

    # Outlier gate (frozen): full bins4 + C1/C2 subset agreement
    b4 = bins[4].copy()
    sig_de_norm = np.hypot(b4["sig_e1_bin"], b4["sig_e2_bin"])
    cand = b4[(b4["n"] >= 30) & (b4["df"].abs() > 5 * b4["sig_df_bin"])
              & (b4["absde"] > 5 * sig_de_norm)].copy()
    if len(cand):
        h1 = cEa.set_index(["prog", "filt", "det", "bx", "by"])
        h2 = cEb.set_index(["prog", "filt", "det", "bx", "by"])
        br = c2a.set_index(["prog", "filt", "det", "bx", "by"])
        fa = c2b.set_index(["prog", "filt", "det", "bx", "by"])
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
        cand = cand[cand.apply(lambda r: (r["prog"], r["filt"], int(r["det"]), int(r["bx"]), int(r["by"])) in set(keep), axis=1)]
    cand.to_csv(f"{WORK}/outliers.csv", index=False)

    # Summary numbers
    lines = [f"primary rows: {len(df)}", ""]
    for (prog, filt), g in sorted(df.groupby(["prog", "filt"]).groups.items()):
        gg = df.loc[g]
        lines.append(f"{prog} {filt}: n={len(gg)} n_exp={gg['exp'].nunique()} "
                     f"fwhm_det_med={gg['fwhm'].median():.4f} mag_med={gg['mag'].median():.2f}")
    lines.append("")
    for (prog, filt), g in amps.groupby(["prog", "filt"]):
        lines.append(f"{prog} {filt} detectors={len(g)} A_fwhm med={g['A_fwhm'].median():.4f} "
                     f"noise={g['A_fwhm_noise'].median():.4f} sig={g['A_fwhm_sig'].median():.4f} | "
                     f"A_e med={g['A_e'].median():.4f} noise={g['A_e_noise'].median():.4f} "
                     f"sig={g['A_e_sig'].median():.4f} | df_range med={g['df_range'].median():.4f}")
    lines.append("")
    lines.append(f"C1 epoch halves (E0 vs E1+E2) median r_df={cE['r_df'].median():.3f} r_de={cE['r_de'].median():.3f} "
                 f"(n_det={len(cE)}); C1b exposure halves r_df={c1['r_df'].median():.3f} r_de={c1['r_de'].median():.3f} "
                 f"(n_det={len(c1)}); C2 median r_df={c2['r_df'].median():.3f} r_de={c2['r_de'].median():.3f} "
                 f"(n_det={len(c2)})")
    lines.append(f"outlier bins passing frozen gate: {len(cand)}")
    flags = df["image_flags"].to_numpy(dtype=np.int64)
    bitfrac = [(b, float(np.mean((flags >> b) & 1))) for b in range(32)]
    lines.append("image_flags bits >0.5% of primary: " +
                 ", ".join(f"b{b}={v:.3f}" for b, v in bitfrac if v > 0.005) or "none")
    lines.append(f"OTHER_BAD_PIXEL (bit30) fraction: {float(np.mean((flags >> 30) & 1)):.4f}")
    with open(f"{WORK}/summary_numbers.txt", "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines), flush=True)
    print("MEASURE_DONE", flush=True)


if __name__ == "__main__":
    main()
