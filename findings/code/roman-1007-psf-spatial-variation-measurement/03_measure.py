#!/usr/bin/env python3
"""PSF spatial variation measurement, program 1007 (muse_1007psfspatial).
Frozen RULES.md definitions (from deep/kepler psfspatial): sample, grids,
amplitudes+noise MC, variogram structure scales, controls C1-C4, outlier gate.
Grouping per (tier,filt,det). Tier A = on-disk varnative points_parts
read-only (fwhm only, no nn cut possible); Tier B = fetched slim subset.
Run from the project root."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import glob
import json

import numpy as np
import pandas as pd
import pyarrow.parquet as pq

WORK = "work/muse_1007psfspatial"
SEED = 20261213
rng = np.random.default_rng(SEED)
FILTS = ["f062", "f087", "f106", "f129", "f146", "f158", "f184", "f213"]


def mad_sigma(v):
    v = np.asarray(v, dtype=float)
    v = v[np.isfinite(v)]
    if v.size == 0:
        return np.nan
    return 1.4826 * np.median(np.abs(v - np.median(v)))


def load_tierA():
    """On-disk varnative points_parts (read-only). Primary per RULES (no nn)."""
    en = pd.read_csv(f"{WORK}/exposure_names_1007_copy.csv", dtype={"visit": str})
    en["exp"] = en["visit"] + "_" + en["expnum"].astype(int).astype(str).str.zfill(4)
    exp_by_id = en["exp"].tolist()
    frames, log = [], []
    nrow_tot = nprim = 0
    for f in sorted(glob.glob("work/muse_1007varnative/points_parts/*.parquet")):
        t = pq.read_table(f, columns=["filt", "det", "expid", "x", "y", "mag", "snr", "fwhm", "ext", "iflag"])
        nrow_tot += t.num_rows
        d = t.to_pandas()
        x = d["x"].to_numpy(dtype=float); y = d["y"].to_numpy(dtype=float)
        mag = d["mag"].to_numpy(dtype=float); sn = d["snr"].to_numpy(dtype=float)
        fw = d["fwhm"].to_numpy(dtype=float)
        m = ((mag >= 17.5) & (mag <= 21.0) & (sn > 50) & (~d["ext"].fillna(True).to_numpy(dtype=bool))
             & (x >= 20) & (x <= 4060) & (y >= 20) & (y <= 4060) & np.isfinite(fw) & (fw > 0))
        nprim += int(m.sum())
        if m.sum() == 0:
            continue
        sub = pd.DataFrame({
            "tier": "A",
            "filt": d["filt"].to_numpy()[m].astype(int),
            "det": d["det"].to_numpy()[m].astype(int),
            "expid": d["expid"].to_numpy()[m].astype(int),
            "x": x[m], "y": y[m], "mag": mag[m], "fwhm": fw[m],
            "semi": np.nan, "e1p": np.nan, "e2p": np.nan, "e1s": np.nan, "e2s": np.nan,
            "image_flags": d["iflag"].to_numpy(dtype=np.int64)[m],
        })
        frames.append(sub)
    out = pd.concat(frames, ignore_index=True)
    out["filt"] = out["filt"].map(lambda c: FILTS[int(c)].upper())
    out["exp"] = out["expid"].map(lambda i: exp_by_id[int(i)])
    log.append(f"TierA varnative parts rows={nrow_tot} primary={nprim} (no nn cut on disk; see RULES)")
    return out, log


def load_tierB():
    frames, log = [], []
    nrow_tot = nprim = 0
    per_exp = []
    for f in sorted(glob.glob(f"{WORK}/cat_slim_b/*.parquet")):
        t = pq.read_table(f, columns=["x_psf", "y_psf", "psf_flux", "psf_flux_err", "ellipticity",
                                      "orientation_sky", "orientation_pix", "semimajor", "semiminor",
                                      "fwhm", "nn_distance", "is_extended", "image_flags",
                                      "mag", "filt", "det", "exp"])
        nrow_tot += t.num_rows
        d = t.to_pandas()
        flux = d["psf_flux"].to_numpy(dtype=float)
        mag = d["mag"].to_numpy(dtype=float)
        with np.errstate(divide="ignore", invalid="ignore"):
            sn = flux / d["psf_flux_err"].to_numpy(dtype=float)
        x = d["x_psf"].to_numpy(dtype=float); y = d["y_psf"].to_numpy(dtype=float)
        m = ((flux > 0) & (mag >= 17.5) & (mag <= 21.0) & (sn > 50)
             & (d["nn_distance"].to_numpy(dtype=float) > 1.0)
             & (~d["is_extended"].fillna(True).to_numpy(dtype=bool))
             & (x >= 20) & (x <= 4060) & (y >= 20) & (y <= 4060))
        nprim += int(m.sum())
        if m.sum():
            subd = d.loc[m]
            ph = np.deg2rad(subd["orientation_pix"].to_numpy(dtype=float))
            sh = np.deg2rad(subd["orientation_sky"].to_numpy(dtype=float))
            el = subd["ellipticity"].to_numpy(dtype=float)
            frames.append(pd.DataFrame({
                "tier": "B", "filt": subd["filt"].astype(str).str.upper().values,
                "det": subd["det"].to_numpy(dtype=int), "exp": subd["exp"].astype(str).values,
                "x": x[m], "y": y[m], "mag": mag[m],
                "fwhm": subd["fwhm"].to_numpy(dtype=float),
                "semi": subd["semimajor"].to_numpy(dtype=float),
                "e1p": el * np.cos(2 * ph), "e2p": el * np.sin(2 * ph),
                "e1s": el * np.cos(2 * sh), "e2s": el * np.sin(2 * sh),
                "image_flags": subd["image_flags"].to_numpy(dtype=np.int64),
            }))
    out = pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()
    log.append(f"TierB slim files rows={nrow_tot} primary={nprim}")
    # per-exposure primary counts for the frozen subset (0 for exposures with none)
    with open(f"{WORK}/exposure_subset_tierB.json") as fh:
        subset = json.load(fh)
    en = pd.read_csv(f"{WORK}/exposure_names_1007_copy.csv", dtype={"visit": str})
    en["exp"] = en["visit"] + "_" + en["expnum"].astype(int).astype(str).str.zfill(4)
    visit_of = dict(zip(en["exp"], en["visit"]))
    cnt = out.groupby("exp").size().to_dict() if len(out) else {}
    for it in subset:
        per_exp.append(dict(exp=it["exp"], filt=it["filt"], visit=visit_of.get(it["exp"], ""),
                            idx_in_filter=it["idx_in_filter"], n_primary=int(cnt.get(it["exp"], 0))))
    pd.DataFrame(per_exp).to_csv(f"{WORK}/tierB_primary_per_exp.csv", index=False)
    return out, log


def det_reference(df):
    rows = []
    for (tier, filt, det), g in df.groupby(["tier", "filt", "det"], sort=True):
        rows.append(dict(tier=tier, filt=filt, det=det, n_det_total=len(g),
                         fwhm_det=g["fwhm"].median(), semi_det=g["semi"].median(),
                         e1p_det=g["e1p"].median(), e2p_det=g["e2p"].median(),
                         e1s_det=g["e1s"].median(), e2s_det=g["e2s"].median(),
                         mad_fwhm=mad_sigma(g["fwhm"]), mad_semi=mad_sigma(g["semi"]),
                         mad_e1p=mad_sigma(g["e1p"]), mad_e2p=mad_sigma(g["e2p"]),
                         n_exp_det=g["exp"].nunique()))
    return pd.DataFrame(rows)


def bin_maps(df, ref, grid, fwhm=None, e1p=None, e2p=None):
    w = 4096.0 / grid
    d = pd.DataFrame({
        "tier": df["tier"].values, "filt": df["filt"].values, "det": df["det"].values,
        "exp": df["exp"].values,
        "bx": np.clip((df["x"].to_numpy(dtype=float) // w).astype(int), 0, grid - 1),
        "by": np.clip((df["y"].to_numpy(dtype=float) // w).astype(int), 0, grid - 1),
        "fwhm_raw": (df["fwhm"].to_numpy(dtype=float) if fwhm is None else fwhm),
        "semi": df["semi"].to_numpy(dtype=float),
        "e1p": (df["e1p"].to_numpy(dtype=float) if e1p is None else e1p),
        "e2p": (df["e2p"].to_numpy(dtype=float) if e2p is None else e2p),
        "e1s": df["e1s"].to_numpy(dtype=float), "e2s": df["e2s"].to_numpy(dtype=float),
    })
    g = d.groupby(["tier", "filt", "det", "bx", "by"], sort=True)
    bins = g.agg(n=("semi", "size"), n_exp=("exp", "nunique"),
                 fwhm_bin=("fwhm_raw", "median"), semi_bin=("semi", "median"),
                 e1p_bin=("e1p", "median"), e2p_bin=("e2p", "median"),
                 e1s_bin=("e1s", "median"), e2s_bin=("e2s", "median")).reset_index()
    bins = bins.merge(ref, on=["tier", "filt", "det"], how="left")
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
    rows = []
    b = bins[bins["n"] >= 20]
    for (tier, filt, det), g in b.groupby(["tier", "filt", "det"], sort=True):
        r = ref[(ref.tier == tier) & (ref.filt == filt) & (ref.det == det)].iloc[0]
        w = g["n"].to_numpy(dtype=float)
        if len(g) < 4 or w.sum() == 0:
            continue

        def amp(vals):
            v = np.asarray(vals, dtype=float)
            ok = np.isfinite(v)
            if ok.sum() < 4:
                return np.nan
            return float(np.sqrt(np.sum(w[ok] * v[ok] ** 2) / w[ok].sum()))

        a_fwhm = amp(g["df"]); a_semi = amp(g["ds"])
        a_e = amp(np.hypot(g["de1"], g["de2"]).to_numpy(dtype=float)) if tier == "B" else np.nan
        s_df = g["sig_df_bin"].to_numpy(dtype=float)
        draws_f = rng.normal(0.0, np.nan_to_num(s_df), size=(2000, len(g)))
        noise_f = np.sqrt((draws_f ** 2 * w).sum(axis=1) / w.sum())
        nf = float(np.median(noise_f))
        ne = np.nan; n95e = np.nan
        if tier == "B":
            s1 = np.nan_to_num(g["sig_e1_bin"].to_numpy(dtype=float))
            s2 = np.nan_to_num(g["sig_e2_bin"].to_numpy(dtype=float))
            d1 = rng.normal(0.0, s1, size=(2000, len(g))); d2 = rng.normal(0.0, s2, size=(2000, len(g)))
            noise_e = np.sqrt(((d1 ** 2 + d2 ** 2) * w).sum(axis=1) / w.sum())
            ne = float(np.median(noise_e)); n95e = float(np.percentile(noise_e, 95))
        rows.append(dict(tier=tier, filt=filt, det=det, nbins=len(g), nrows=int(w.sum()),
                         A_fwhm=a_fwhm, A_fwhm_noise=nf,
                         A_fwhm_noise95=float(np.percentile(noise_f, 95)),
                         A_fwhm_sig=float(np.sqrt(max(a_fwhm ** 2 - nf ** 2, 0.0))),
                         A_semi=a_semi,
                         A_e=a_e, A_e_noise=ne, A_e_noise95=n95e,
                         A_e_sig=(float(np.sqrt(max(a_e ** 2 - ne ** 2, 0.0))) if np.isfinite(a_e) else np.nan),
                         df_range=float(np.nanmax(g["df"]) - np.nanmin(g["df"])),
                         absde_range=(float(np.nanmax(g["absde"]) - np.nanmin(g["absde"])) if tier == "B" else np.nan),
                         med_abs_df=float(np.nanmedian(np.abs(g["df"]))),
                         fwhm_det=float(r["fwhm_det"])))
    return pd.DataFrame(rows)


def variogram_scale(bins_by_grid):
    lags_nom = np.array([512., 1024., 2048., 3072., 4096.])
    scale_rows, var_rows = [], []
    keys = sorted(bins_by_grid[4][["tier", "filt"]].drop_duplicates().itertuples(index=False, name=None))
    for tier, filt in keys:
        quantities = ("df", "de") if tier == "B" else ("df",)
        chosen = None
        for grid in (8, 4):
            b = bins_by_grid[grid]
            b = b[(b.tier == tier) & (b.filt == filt)]
            cnt = b[b["n"] >= 20].groupby("det")["n"].count()
            qual = cnt[cnt >= 16]
            if len(qual) >= 9:
                chosen = (grid, b[b["det"].isin(qual.index)])
                break
        if chosen is None:
            for q in quantities:
                scale_rows.append(dict(tier=tier, filt=filt, quantity=q, grid=np.nan,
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
            de1 = np.nan_to_num(g["de1"].to_numpy(dtype=float)); de2 = np.nan_to_num(g["de2"].to_numpy(dtype=float))
            for i in range(len(g)):
                for j in range(i + 1, len(g)):
                    h = s * np.hypot(bx[i] - bx[j], by[i] - by[j])
                    k = int(np.argmin(np.abs(lags_nom - h)))
                    gam["df"][k] += 0.5 * (dfv[i] - dfv[j]) ** 2
                    gam["de"][k] += 0.5 * ((de1[i] - de1[j]) ** 2 + (de2[i] - de2[j]) ** 2)
                    cntp[k] += 1
        for q in quantities:
            with np.errstate(divide="ignore", invalid="ignore"):
                gv = np.where(cntp > 0, gam[q] / np.maximum(cntp, 1), np.nan)
            var_rows.append(dict(tier=tier, filt=filt, quantity=q, grid=grid,
                                 **{f"gamma_{int(l)}": (None if np.isnan(v) else float(v))
                                    for l, v in zip(lags_nom, gv)},
                                 **{f"npairs_{int(l)}": int(c) for l, c in zip(lags_nom, cntp)}))
            finite = np.isfinite(gv)
            if finite.sum() < 2 or gv[finite][-1] <= 0:
                scale_rows.append(dict(tier=tier, filt=filt, quantity=q, grid=grid,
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
            scale_rows.append(dict(tier=tier, filt=filt, quantity=q, grid=grid,
                                   n_dets_qual=int(b["det"].nunique()), structure_scale=scale,
                                   rho=";".join("" if not np.isfinite(v) else f"{v:.3f}" for v in rho)))
    return pd.DataFrame(scale_rows), pd.DataFrame(var_rows)


def corr_pair(b1, b2, minn=10):
    m = b1.merge(b2, on=["tier", "filt", "det", "bx", "by"], suffixes=("_1", "_2"))
    m = m[(m["n_1"] >= minn) & (m["n_2"] >= minn)]
    rows = []
    for (tier, filt, det), g in m.groupby(["tier", "filt", "det"], sort=True):
        if len(g) < 4:
            continue
        r_df = np.corrcoef(g["df_1"], g["df_2"])[0, 1] if g["df_1"].std() > 0 and g["df_2"].std() > 0 else np.nan
        if tier == "B":
            x = np.concatenate([g["de1_1"], g["de2_1"]]); y = np.concatenate([g["de1_2"], g["de2_2"]])
            r_de = np.corrcoef(x, y)[0, 1] if x.std() > 0 and y.std() > 0 else np.nan
            mad_de = float(np.median(np.hypot(g["de1_1"] - g["de1_2"], g["de2_1"] - g["de2_2"])))
        else:
            r_de = np.nan; mad_de = np.nan
        rows.append(dict(tier=tier, filt=filt, det=det, nbins=len(g), r_df=r_df, r_de=r_de,
                         madiff_df=float(np.median(np.abs(g["df_1"] - g["df_2"]))), madiff_de=mad_de))
    return pd.DataFrame(rows), m


def main():
    os.makedirs(WORK, exist_ok=True)
    dfA, logA = load_tierA()
    dfB, logB = load_tierB()
    df = pd.concat([dfA, dfB], ignore_index=True)
    # split-half parity within (tier,filt) by sorted exp id; bright flag
    half = np.zeros(len(df), dtype=int)
    for _, idx in df.groupby(["tier", "filt"], sort=False).groups.items():
        exps_sorted = sorted(df.loc[idx, "exp"].unique().tolist())
        parity = {e: i % 2 for i, e in enumerate(exps_sorted)}
        half[df.index.get_indexer(idx)] = df.loc[idx, "exp"].map(parity).to_numpy(dtype=int)
    df["exp_half"] = half
    df["bright"] = df["mag"] < 19.25
    log = logA + logB + [f"TierA primary rows={len(dfA)} exposures={dfA['exp'].nunique()}",
                         f"TierB primary rows={len(dfB)} exposures={dfB['exp'].nunique()}"]
    with open(f"{WORK}/load_log.txt", "w") as fh:
        fh.write("\n".join(log) + f"\nprimary rows total: {len(df)}\n")
    print("\n".join(log), flush=True)

    ref = det_reference(df)
    ref.to_csv(f"{WORK}/detector_reference.csv", index=False)
    bins = {g: bin_maps(df, ref, g) for g in (2, 4, 8)}
    for g in (2, 4, 8):
        bins[g][bins[g].tier == "A"].to_csv(f"{WORK}/binsA{g}.csv", index=False)
        bins[g][bins[g].tier == "B"].to_csv(f"{WORK}/binsB{g}.csv", index=False)

    amps = amplitudes(bins[4], ref)
    amps.to_csv(f"{WORK}/amplitudes.csv", index=False)

    scales, variogram = variogram_scale(bins)
    scales.to_csv(f"{WORK}/structure_scales.csv", index=False)
    variogram.to_csv(f"{WORK}/variogram.csv", index=False)

    c1a = bin_maps(df[df.exp_half == 0], ref, 4); c1b = bin_maps(df[df.exp_half == 1], ref, 4)
    c1, _ = corr_pair(c1a, c1b, minn=10); c1.insert(1, "control", "C1_exposure_halves")
    c2a = bin_maps(df[df.bright], ref, 4); c2b = bin_maps(df[~df.bright], ref, 4)
    c2, _ = corr_pair(c2a, c2b, minn=10); c2.insert(1, "control", "C2_bright_faint")
    controls = pd.concat([c1, c2], ignore_index=True)
    controls.to_csv(f"{WORK}/controls.csv", index=False)

    pooled = []
    for (tier, filt), g in controls.groupby(["tier", "filt"]):
        for cname, cg in g.groupby("control"):
            pooled.append(dict(control=cname, tier=tier, filt=filt, stat="median_r_df", value=float(cg["r_df"].median())))
            pooled.append(dict(control=cname, tier=tier, filt=filt, stat="median_r_de", value=float(cg["r_de"].median())))
            pooled.append(dict(control=cname, tier=tier, filt=filt, stat="median_madiff_df", value=float(cg["madiff_df"].median())))
            pooled.append(dict(control=cname, tier=tier, filt=filt, stat="median_madiff_de", value=float(cg["madiff_de"].median())))
    for (tier, filt), g in controls.groupby(["tier", "filt"]):
        pass
    # pooled over filters per tier/control
    for (cname, tier), cg in controls.groupby(["control", "tier"]):
        pooled.append(dict(control=cname, tier=tier, filt="ALL", stat="median_r_df", value=float(cg["r_df"].median())))
        pooled.append(dict(control=cname, tier=tier, filt="ALL", stat="median_r_de", value=float(cg["r_de"].median())))
        pooled.append(dict(control=cname, tier=tier, filt="ALL", stat="median_madiff_df", value=float(cg["madiff_df"].median())))
        pooled.append(dict(control=cname, tier=tier, filt="ALL", stat="median_madiff_de", value=float(cg["madiff_de"].median())))

    # C3 scramble x10
    base_bx = np.clip((df["x"].to_numpy(dtype=float) // 1024).astype(int), 0, 3)
    base_by = np.clip((df["y"].to_numpy(dtype=float) // 1024).astype(int), 0, 3)
    key = (df["tier"].astype(str) + "|" + df["filt"].astype(str) + "|" + df["det"].astype(str)).to_numpy()
    groups = {}
    for i, k in enumerate(key):
        groups.setdefault(k, []).append(i)
    scr_rows = []
    for seed in range(3000, 3010):
        r2 = np.random.default_rng(seed)
        bx = base_bx.copy(); by = base_by.copy()
        for idx in groups.values():
            idx = np.asarray(idx)
            p = r2.permutation(len(idx))
            bx[idx] = base_bx[idx][p]; by[idx] = base_by[idx][p]
        d = pd.DataFrame({"tier": df["tier"].values, "filt": df["filt"].values, "det": df["det"].values,
                          "bx": bx, "by": by, "fwhm": df["fwhm"].to_numpy(dtype=float),
                          "semi": df["semi"].to_numpy(dtype=float),
                          "e1p": df["e1p"].to_numpy(dtype=float), "e2p": df["e2p"].to_numpy(dtype=float)})
        gb = d.groupby(["tier", "filt", "det", "bx", "by"], sort=True).agg(
            n=("fwhm", "size"), fwhm_bin=("fwhm", "median"), semi_bin=("semi", "median"),
            e1p_bin=("e1p", "median"), e2p_bin=("e2p", "median")).reset_index()
        gb["e1s_bin"] = np.nan; gb["e2s_bin"] = np.nan
        gb = gb.merge(ref, on=["tier", "filt", "det"], how="left")
        gb["df"] = (gb["fwhm_bin"] - gb["fwhm_det"]) / gb["fwhm_det"]
        gb["ds"] = (gb["semi_bin"] - gb["semi_det"]) / gb["semi_det"]
        gb["de1"] = gb["e1p_bin"] - gb["e1p_det"]; gb["de2"] = gb["e2p_bin"] - gb["e2p_det"]
        gb["absde"] = np.hypot(gb["de1"], gb["de2"])
        gb["sig_df_bin"] = 0.0; gb["sig_e1_bin"] = 0.0; gb["sig_e2_bin"] = 0.0
        gb["exp"] = "scr"
        sa = amplitudes(gb, ref)
        for (tier, filt), gg in sa.groupby(["tier", "filt"]):
            scr_rows.append(dict(seed=seed, tier=tier, filt=filt,
                                 median_A_fwhm=float(gg["A_fwhm"].median()),
                                 median_A_e=(float(gg["A_e"].median()) if tier == "B" else np.nan)))
        print(f"scramble seed {seed} done", flush=True)
    scr = pd.DataFrame(scr_rows)
    scr.to_csv(f"{WORK}/scrambles.csv", index=False)
    for (tier, filt), gg in scr.groupby(["tier", "filt"]):
        pooled.append(dict(control="C3_scramble", tier=tier, filt=filt, stat="median_A_fwhm_scramble", value=float(gg["median_A_fwhm"].median())))
        pooled.append(dict(control="C3_scramble", tier=tier, filt=filt, stat="sd_A_fwhm_scramble", value=float(gg["median_A_fwhm"].std())))
        pooled.append(dict(control="C3_scramble", tier=tier, filt=filt, stat="median_A_e_scramble", value=float(gg["median_A_e"].median())))
        pooled.append(dict(control="C3_scramble", tier=tier, filt=filt, stat="sd_A_e_scramble", value=float(gg["median_A_e"].std())))
    for tier, gg in scr.groupby("tier"):
        pooled.append(dict(control="C3_scramble", tier=tier, filt="ALL", stat="median_A_fwhm_scramble", value=float(gg["median_A_fwhm"].median())))
        pooled.append(dict(control="C3_scramble", tier=tier, filt="ALL", stat="median_A_e_scramble", value=float(gg["median_A_e"].median())))

    # C4 planted
    x = df["x"].to_numpy(dtype=float); y = df["y"].to_numpy(dtype=float)
    fac = 1.0 + 0.03 * np.sin(2 * np.pi * x / 4096.0) * np.cos(np.pi * y / 4096.0)
    add1 = np.where(df["tier"].to_numpy() == "B", 0.02 * np.sin(2 * np.pi * y / 4096.0), 0.0)
    add2 = np.where(df["tier"].to_numpy() == "B", 0.02 * np.cos(2 * np.pi * x / 4096.0), 0.0)
    dplant = df.copy()
    dplant["fwhm"] = df["fwhm"].to_numpy(dtype=float) * fac
    dplant["e1p"] = df["e1p"].to_numpy(dtype=float) + add1
    dplant["e2p"] = df["e2p"].to_numpy(dtype=float) + add2
    ref_p = det_reference(dplant)
    bins_p = bin_maps(dplant, ref_p, 4)
    dtr = pd.DataFrame({"tier": df["tier"].values, "filt": df["filt"].values, "det": df["det"].values,
                        "bx": base_bx, "by": base_by, "t_df": fac - 1.0, "t_de1": add1, "t_de2": add2})
    truth = dtr.groupby(["tier", "filt", "det", "bx", "by"], sort=True).agg(
        t_df=("t_df", "median"), t_de1=("t_de1", "median"), t_de2=("t_de2", "median"), n=("t_df", "size")).reset_index()
    mp = bins_p.merge(truth, on=["tier", "filt", "det", "bx", "by"], suffixes=("", "_t"))
    mp = mp[mp["n"] >= 20]
    for (tier, filt), g in mp.groupby(["tier", "filt"], sort=True):
        def slope_rms(t, r):
            t = np.asarray(t, dtype=float); r = np.asarray(r, dtype=float)
            ok = np.isfinite(t) & np.isfinite(r)
            t, r = t[ok], r[ok]
            sl = float(np.sum(t * r) / np.sum(t * t)) if np.sum(t * t) > 0 else np.nan
            return sl, float(np.sqrt(np.mean((r - t) ** 2))) if len(t) else np.nan
        s_df, rms_df = slope_rms(g["t_df"], g["df"])
        s1, rms1 = slope_rms(g["t_de1"], g["de1"]); s2, rms2 = slope_rms(g["t_de2"], g["de2"])
        pooled.append(dict(control="C4_planted", tier=tier, filt=filt, stat="slope_df", value=s_df))
        pooled.append(dict(control="C4_planted", tier=tier, filt=filt, stat="rms_df", value=rms_df))
        pooled.append(dict(control="C4_planted", tier=tier, filt=filt, stat="slope_de1", value=s1))
        pooled.append(dict(control="C4_planted", tier=tier, filt=filt, stat="slope_de2", value=s2))
        pooled.append(dict(control="C4_planted", tier=tier, filt=filt, stat="rms_de", value=float(np.hypot(rms1, rms2))))
    for tier, gg in mp.groupby("tier"):
        def slope_rms2(t, r):
            t = np.asarray(t, dtype=float); r = np.asarray(r, dtype=float)
            ok = np.isfinite(t) & np.isfinite(r); t, r = t[ok], r[ok]
            return (float(np.sum(t * r) / np.sum(t * t)) if np.sum(t * t) > 0 else np.nan,
                    float(np.sqrt(np.mean((r - t) ** 2))) if len(t) else np.nan)
        s_df, rms_df = slope_rms2(gg["t_df"], gg["df"])
        s1, rms1 = slope_rms2(gg["t_de1"], gg["de1"]); s2, rms2 = slope_rms2(gg["t_de2"], gg["de2"])
        pooled.append(dict(control="C4_planted", tier=tier, filt="ALL", stat="slope_df", value=s_df))
        pooled.append(dict(control="C4_planted", tier=tier, filt="ALL", stat="rms_df", value=rms_df))
        pooled.append(dict(control="C4_planted", tier=tier, filt="ALL", stat="slope_de1", value=s1))
        pooled.append(dict(control="C4_planted", tier=tier, filt="ALL", stat="slope_de2", value=s2))
        pooled.append(dict(control="C4_planted", tier=tier, filt="ALL", stat="rms_de", value=float(np.hypot(rms1, rms2))))
    pd.DataFrame(pooled).to_csv(f"{WORK}/controls_pooled.csv", index=False)

    # Outlier gate, Tier B only (frozen)
    b4 = bins[4]; b4b = b4[b4.tier == "B"].copy()
    sig_de_norm = np.hypot(b4b["sig_e1_bin"], b4b["sig_e2_bin"])
    cand = b4b[(b4b["n"] >= 30) & (b4b["df"].abs() > 5 * b4b["sig_df_bin"])
               & (b4b["absde"] > 5 * sig_de_norm)].copy()
    if len(cand):
        def sub(tierdf):
            s = tierdf[tierdf.tier == "B"].set_index(["filt", "det", "bx", "by"])
            return s
        h1 = sub(c1a); h2 = sub(c1b); br = sub(c2a); fa = sub(c2b)
        keep = []
        for _, r in cand.iterrows():
            k = (r["filt"], int(r["det"]), int(r["bx"]), int(r["by"]))
            try:
                a, b = h1.loc[k], h2.loc[k]
                if not (a["n"] >= 10 and b["n"] >= 10):
                    continue
                if not (np.sign(a["df"]) == np.sign(b["df"]) and a["df"] * b["df"] > 0):
                    continue
                if float(a["de1"] * b["de1"] + a["de2"] * b["de2"]) <= 0:
                    continue
                if not (br.loc[k]["df"] * fa.loc[k]["df"] > 0):
                    continue
            except KeyError:
                continue
            keep.append(k)
        cand = cand[cand.apply(lambda r: (r["filt"], int(r["det"]), int(r["bx"]), int(r["by"])) in set(keep), axis=1)]
    cand.to_csv(f"{WORK}/outliers.csv", index=False)

    lines = [f"TierA primary rows: {len(dfA)} exposures={dfA['exp'].nunique()}",
             f"TierB primary rows: {len(dfB)} exposures={dfB['exp'].nunique()}", ""]
    for (tier, filt), g in sorted(df.groupby(["tier", "filt"]).groups.items()):
        gg = df.loc[g]
        lines.append(f"Tier {tier} {filt}: n={len(gg)} n_exp={gg['exp'].nunique()} "
                     f"fwhm_med={gg['fwhm'].median():.4f} mag_med={gg['mag'].median():.2f}")
    lines.append("")
    for (tier, filt), g in amps.groupby(["tier", "filt"]):
        lines.append(f"Tier {tier} {filt} detectors={len(g)} A_fwhm med={g['A_fwhm'].median():.4f} "
                     f"noise={g['A_fwhm_noise'].median():.4f} sig={g['A_fwhm_sig'].median():.4f} | "
                     f"A_e med={g['A_e'].median():.4f} noise={g['A_e_noise'].median():.4f} "
                     f"sig={g['A_e_sig'].median():.4f} | ndet_total={len(g)}")
    lines.append("")
    for (cname, tier), cg in controls.groupby(["control", "tier"]):
        lines.append(f"{cname} Tier {tier}: median r_df={cg['r_df'].median():.3f} r_de={cg['r_de'].median():.3f} "
                     f"(n_groups={len(cg)}) madiff_df={cg['madiff_df'].median():.4f}")
    lines.append(f"outlier bins passing frozen gate (Tier B): {len(cand)}")
    for tier in ("A", "B"):
        fl = df[df.tier == tier]["image_flags"].to_numpy(dtype=np.int64)
        bf = float(np.mean((fl >> 30) & 1)) if len(fl) else np.nan
        lines.append(f"Tier {tier} OTHER_BAD_PIXEL bit30 fraction of primary: {bf:.4f}")
    with open(f"{WORK}/summary_numbers.txt", "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines), flush=True)
    print("MEASURE_DONE", flush=True)


if __name__ == "__main__":
    main()
