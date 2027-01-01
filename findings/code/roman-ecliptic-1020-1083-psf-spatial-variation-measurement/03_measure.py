#!/usr/bin/env python3
"""PSF spatial variation measurement, ecliptic 1020/1083 (muse_eclipticpsfspatial).
Frozen RULES.md (2026-12-13): F158, per-subfield maps, controls C1-C5,
outlier gate. Reads on-disk slim L4 catalogues from 02_build_slim.py.
Group key throughout: (subfield, det)."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import glob

import numpy as np
import pandas as pd
import pyarrow.parquet as pq

WORK = "work/muse_eclipticpsfspatial"
SLIM = f"{WORK}/cat_slim"
COLS = ["x_psf", "y_psf", "ra_psf", "dec_psf", "psf_flux", "psf_flux_err", "ellipticity",
        "orientation_sky", "orientation_pix", "semimajor", "semiminor", "fwhm",
        "nn_distance", "is_extended", "prog", "exp", "filt", "det", "subfield",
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
    files = sorted(glob.glob(os.path.join(SLIM, "*/*.parquet")))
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
        x = df["x_psf"].to_numpy(dtype=float); y = df["y_psf"].to_numpy(dtype=float)
        nn = df["nn_distance"].to_numpy(dtype=float)
        notext = ~df["is_extended"].fillna(True).to_numpy(dtype=bool)
        edge = (x >= 20) & (x <= 4060) & (y >= 20) & (y <= 4060)
        pre = (flux > 0) & (mag >= 17.5) & (mag <= 21.0) & (sn > 50) & notext & edge
        m = pre & (nn > 1.0)
        nprim += int(m.sum())
        if m.sum() == 0:
            continue
        sub = df.loc[m].copy()
        sub["mag"] = mag[m]
        frames.append(sub)
    log.append(f"1020/1083 F158: files={nfile} rows={nrow} primary={nprim}")
    out = pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()
    out["prog"] = out["prog"].astype(str)
    out["filt"] = out["filt"].astype(str).str.upper()
    out["det"] = out["det"].astype(int)
    out["subfield"] = out["subfield"].astype(str)
    out["exp"] = out["exp"].astype(str)
    ph = np.deg2rad(out["orientation_pix"].to_numpy(dtype=float))
    sh = np.deg2rad(out["orientation_sky"].to_numpy(dtype=float))
    out["e1p"] = out["ellipticity"].to_numpy(dtype=float) * np.cos(2 * ph)
    out["e2p"] = out["ellipticity"].to_numpy(dtype=float) * np.sin(2 * ph)
    out["e1s"] = out["ellipticity"].to_numpy(dtype=float) * np.cos(2 * sh)
    out["e2s"] = out["ellipticity"].to_numpy(dtype=float) * np.sin(2 * sh)
    # split-half by exposure within subfield: parity of exp index, sorted by exp id
    half = np.zeros(len(out), dtype=int)
    for _, idx in out.groupby(["subfield"], sort=False).groups.items():
        exps_sorted = sorted(out.loc[idx, "exp"].unique().tolist())
        parity = {e: i % 2 for i, e in enumerate(exps_sorted)}
        half[out.index.get_indexer(idx)] = out.loc[idx, "exp"].map(parity).to_numpy(dtype=int)
    out["exp_half"] = half
    out["bright"] = out["mag"] < 19.25
    return out, log


def det_reference(df):
    rows = []
    for (subfield, det), g in df.groupby(["subfield", "det"], sort=True):
        rows.append(dict(subfield=subfield, det=det, n_det_total=len(g),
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
        "subfield": df["subfield"].values, "det": df["det"].values, "exp": df["exp"].values,
        "bx": np.clip((df["x_psf"].to_numpy(dtype=float) // w).astype(int), 0, grid - 1),
        "by": np.clip((df["y_psf"].to_numpy(dtype=float) // w).astype(int), 0, grid - 1),
        "fwhm_raw": (df["fwhm"].to_numpy(dtype=float) if fwhm is None else fwhm),
        "semi": df["semimajor"].to_numpy(dtype=float),
        "e1p": (df["e1p"].to_numpy(dtype=float) if e1p is None else e1p),
        "e2p": (df["e2p"].to_numpy(dtype=float) if e2p is None else e2p),
        "e1s": df["e1s"].to_numpy(dtype=float), "e2s": df["e2s"].to_numpy(dtype=float),
    })
    g = d.groupby(["subfield", "det", "bx", "by"], sort=True)
    bins = g.agg(n=("semi", "size"), n_exp=("exp", "nunique"),
                 fwhm_bin=("fwhm_raw", "median"), semi_bin=("semi", "median"),
                 e1p_bin=("e1p", "median"), e2p_bin=("e2p", "median"),
                 e1s_bin=("e1s", "median"), e2s_bin=("e2s", "median")).reset_index()
    bins = bins.merge(ref, on=["subfield", "det"], how="left")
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
    """Per (subfield,det) amplitudes on bins with n>=20 + MC noise (2000 draws)."""
    rows = []
    b = bins[bins["n"] >= 20]
    for (subfield, det), g in b.groupby(["subfield", "det"], sort=True):
        r = ref[(ref.subfield == subfield) & (ref.det == det)].iloc[0]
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
        rows.append(dict(subfield=subfield, det=det, nbins=len(g), nrows=int(w.sum()),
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
    """Frozen structure-scale rule (see RULES.md). Per subfield, pooled over detectors."""
    lags_nom = np.array([512., 1024., 2048., 3072., 4096.])
    scale_rows, var_rows = [], []
    for subfield in sorted({s for b in bins_by_grid.values() for s in b["subfield"].unique()}):
        chosen = None
        for grid in (8, 4):
            b = bins_by_grid[grid]
            b = b[b.subfield == subfield]
            cnt = b[b["n"] >= 20].groupby("det")["n"].count()
            qual = cnt[cnt >= 16]
            if len(qual) >= 9:
                chosen = (grid, b[b["det"].isin(qual.index)])
                break
        if chosen is None:
            for q in ("df", "de"):
                scale_rows.append(dict(subfield=subfield, quantity=q, grid=np.nan,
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
            var_rows.append(dict(subfield=subfield, quantity=q, grid=grid,
                                 **{f"gamma_{int(l)}": (None if np.isnan(v) else float(v))
                                    for l, v in zip(lags_nom, gv)},
                                 **{f"npairs_{int(l)}": int(c) for l, c in zip(lags_nom, cntp)}))
            finite = np.isfinite(gv)
            if finite.sum() < 2 or gv[finite][-1] <= 0:
                scale_rows.append(dict(subfield=subfield, quantity=q, grid=grid,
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
            scale_rows.append(dict(subfield=subfield, quantity=q, grid=grid,
                                   n_dets_qual=int(b["det"].nunique()),
                                   structure_scale=scale,
                                   rho=";".join("" if not np.isfinite(v) else f"{v:.3f}" for v in rho)))
    return pd.DataFrame(scale_rows), pd.DataFrame(var_rows)


def corr_pair(b1, b2, minn=10):
    m = b1.merge(b2, on=["subfield", "det", "bx", "by"], suffixes=("_1", "_2"))
    m = m[(m["n_1"] >= minn) & (m["n_2"] >= minn)]
    rows = []
    for (subfield, det), g in m.groupby(["subfield", "det"], sort=True):
        if len(g) < 4:
            continue
        r_df = np.corrcoef(g["df_1"], g["df_2"])[0, 1] if g["df_1"].std() > 0 and g["df_2"].std() > 0 else np.nan
        x = np.concatenate([g["de1_1"], g["de2_1"]]); y = np.concatenate([g["de1_2"], g["de2_2"]])
        r_de = np.corrcoef(x, y)[0, 1] if x.std() > 0 and y.std() > 0 else np.nan
        rows.append(dict(subfield=subfield, det=det, nbins=len(g), r_df=r_df, r_de=r_de,
                         madiff_df=float(np.median(np.abs(g["df_1"] - g["df_2"]))),
                         madiff_de=float(np.median(np.hypot(g["de1_1"] - g["de1_2"], g["de2_1"] - g["de2_2"])))))
    return pd.DataFrame(rows), m


def main():
    os.makedirs(WORK, exist_ok=True)
    df, log = load_primary()
    with open(f"{WORK}/load_log.txt", "w") as fh:
        fh.write("\n".join(log) + "\n")
        fh.write(f"primary rows total: {len(df)}\n")
        for s in sorted(df.subfield.unique()):
            sub = df[df.subfield == s]
            fh.write(f"subfield {s}: primary={len(sub)} n_exp={sub['exp'].nunique()} "
                     f"fwhm_med={sub['fwhm'].median():.4f} mag_med={sub['mag'].median():.2f} "
                     f"n_primary_per_det_med={sub.groupby('det').size().median():.0f}\n")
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

    pooled = []
    # C1 split-half by exposure; C2 bright/faint (full-detector reference for both)
    c1a = bin_maps(df[df.exp_half == 0], ref, 4); c1b = bin_maps(df[df.exp_half == 1], ref, 4)
    c1, m1 = corr_pair(c1a, c1b, minn=10); c1.insert(1, "control", "C1_exposure_halves")
    c2a = bin_maps(df[df.bright], ref, 4); c2b = bin_maps(df[~df.bright], ref, 4)
    c2, m2 = corr_pair(c2a, c2b, minn=10); c2.insert(1, "control", "C2_bright_faint")
    controls = pd.concat([c for c in (c1, c2) if len(c)], ignore_index=True)
    controls.to_csv(f"{WORK}/controls.csv", index=False)
    for name, c in (("C1_exposure_halves", c1), ("C2_bright_faint", c2)):
        if len(c):
            pooled.append(dict(control=name, stat="median_r_df", value=float(c["r_df"].median())))
            pooled.append(dict(control=name, stat="median_r_de", value=float(c["r_de"].median())))
            pooled.append(dict(control=name, stat="median_madiff_df", value=float(c["madiff_df"].median())))
            pooled.append(dict(control=name, stat="median_madiff_de", value=float(c["madiff_de"].median())))

    # C5 repeat-pointing replication: 1020_A030B030 vs 1020_A040B030 (bins n>=20 both)
    b4 = bins[4]
    c5rows = []
    for det, g in b4.groupby("det"):
        g0 = g[(g.subfield == "1020_A030B030") & (g["n"] >= 20)]; g1 = g[(g.subfield == "1020_A040B030") & (g["n"] >= 20)]
        mm = g0.merge(g1, on=["det", "bx", "by"], suffixes=("_0", "_1"))
        if len(mm) < 4:
            continue
        r_df = np.corrcoef(mm["df_0"], mm["df_1"])[0, 1] if mm["df_0"].std() > 0 and mm["df_1"].std() > 0 else np.nan
        x = np.concatenate([mm["de1_0"], mm["de2_0"]]); y = np.concatenate([mm["de1_1"], mm["de2_1"]])
        r_de = np.corrcoef(x, y)[0, 1] if x.std() > 0 and y.std() > 0 else np.nan
        c5rows.append(dict(det=det, nbins=len(mm), r_df=r_df, r_de=r_de))
    c5 = pd.DataFrame(c5rows)
    c5.to_csv(f"{WORK}/repeat_pointing.csv", index=False)
    pooled.append(dict(control="C5_repeat_pointing", stat="median_r_df", value=float(c5["r_df"].median()) if len(c5) else np.nan))
    pooled.append(dict(control="C5_repeat_pointing", stat="median_r_de", value=float(c5["r_de"].median()) if len(c5) else np.nan))
    # per-subfield audit table (frozen thresholds; scoped stops stated)
    audit_rows = []
    for s in sorted(df.subfield.unique()):
        sub = df[df.subfield == s]
        ga = amps[amps.subfield == s] if len(amps) else amps
        audit_rows.append(dict(subfield=s, n_exp_selected=int(sub["exp"].nunique()),
                               n_primary=int(len(sub)), n_detectors=18,
                               n_dets_measured=int(len(ga)),
                               max_primary_per_det=int(sub.groupby("det").size().max()),
                               status=("MEASURED" if len(ga) >= 1 else "NOT_MEASURED")))
    pd.DataFrame(audit_rows).to_csv(f"{WORK}/subfield_audit.csv", index=False)

    # C3 position scramble x10 (seeds 3000..3009): shuffle grid-bin assignment within (subfield,det)
    scr_f, scr_e = [], []
    base_bx = np.clip((df["x_psf"].to_numpy(dtype=float) // 1024).astype(int), 0, 3)
    base_by = np.clip((df["y_psf"].to_numpy(dtype=float) // 1024).astype(int), 0, 3)
    key = (df["subfield"].astype(str) + "_" + df["det"].astype(str)).to_numpy()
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
        d = pd.DataFrame({"subfield": df["subfield"].values, "det": df["det"].values, "bx": bx, "by": by,
                          "fwhm": df["fwhm"].to_numpy(dtype=float),
                          "e1p": df["e1p"].to_numpy(dtype=float),
                          "e2p": df["e2p"].to_numpy(dtype=float)})
        gb = d.groupby(["subfield", "det", "bx", "by"], sort=True).agg(
            n=("fwhm", "size"), fwhm_bin=("fwhm", "median"),
            e1p_bin=("e1p", "median"), e2p_bin=("e2p", "median")).reset_index()
        gb = gb.merge(ref, on=["subfield", "det"], how="left")
        gb["df"] = (gb["fwhm_bin"] - gb["fwhm_det"]) / gb["fwhm_det"]
        gb["de1"] = gb["e1p_bin"] - gb["e1p_det"]; gb["de2"] = gb["e2p_bin"] - gb["e2p_det"]
        gb["absde"] = np.hypot(gb["de1"], gb["de2"])
        sa = amplitudes(gb.assign(sig_df_bin=0.0, sig_e1_bin=0.0, sig_e2_bin=0.0,
                                   semi_bin=gb["fwhm_bin"], ds=gb["df"], mad_fwhm=0.0,
                                   mad_e1p=0.0, mad_e2p=0.0), ref)
        scr_f.append(sa.groupby(["subfield"])["A_fwhm"].median())
        scr_e.append(sa.groupby(["subfield"])["A_e"].median())
    scr_f = pd.concat(scr_f, axis=1); scr_e = pd.concat(scr_e, axis=1)
    for subfield in scr_f.index:
        pooled.append(dict(control=f"C3_scramble_{subfield}", stat="median_A_fwhm_scramble",
                           value=float(scr_f.loc[subfield].median())))
        pooled.append(dict(control=f"C3_scramble_{subfield}", stat="sd_A_fwhm_scramble",
                           value=float(scr_f.loc[subfield].std())))
        pooled.append(dict(control=f"C3_scramble_{subfield}", stat="median_A_e_scramble",
                           value=float(scr_e.loc[subfield].median())))
        pooled.append(dict(control=f"C3_scramble_{subfield}", stat="sd_A_e_scramble",
                           value=float(scr_e.loc[subfield].std())))

    # C4 planted field through the binning pipeline
    x = df["x_psf"].to_numpy(dtype=float); y = df["y_psf"].to_numpy(dtype=float)
    fac = 1.0 + 0.03 * np.sin(2 * np.pi * x / 4096.0) * np.cos(np.pi * y / 4096.0)
    add1 = 0.02 * np.sin(2 * np.pi * y / 4096.0); add2 = 0.02 * np.cos(2 * np.pi * x / 4096.0)
    dplant = df.copy()
    dplant["fwhm"] = df["fwhm"].to_numpy(dtype=float) * fac
    dplant["e1p"] = df["e1p"].to_numpy(dtype=float) + add1
    dplant["e2p"] = df["e2p"].to_numpy(dtype=float) + add2
    ref_p = det_reference(dplant)
    bins_p = bin_maps(dplant, ref_p, 4)
    dtr = pd.DataFrame({"subfield": df["subfield"].values, "det": df["det"].values,
                        "bx": base_bx, "by": base_by, "t_df": fac - 1.0, "t_de1": add1, "t_de2": add2})
    truth = dtr.groupby(["subfield", "det", "bx", "by"], sort=True).agg(
        t_df=("t_df", "median"), t_de1=("t_de1", "median"), t_de2=("t_de2", "median"), n=("t_df", "size")).reset_index()
    mp = bins_p.merge(truth, on=["subfield", "det", "bx", "by"], suffixes=("", "_t"))
    mp = mp[mp["n"] >= 20]
    for subfield, g in mp.groupby(["subfield"], sort=True):
        def slope_rms(t, r):
            t = np.asarray(t, dtype=float); r = np.asarray(r, dtype=float)
            sl = float(np.sum(t * r) / np.sum(t * t)) if np.sum(t * t) > 0 else np.nan
            return sl, float(np.sqrt(np.mean((r - t) ** 2)))
        s_df, rms_df = slope_rms(g["t_df"], g["df"])
        s1, rms1 = slope_rms(g["t_de1"], g["de1"]); s2, rms2 = slope_rms(g["t_de2"], g["de2"])
        pooled.append(dict(control="C4_planted", stat=f"slope_df_{subfield}", value=s_df))
        pooled.append(dict(control="C4_planted", stat=f"rms_df_{subfield}", value=rms_df))
        pooled.append(dict(control="C4_planted", stat=f"slope_de1_{subfield}", value=s1))
        pooled.append(dict(control="C4_planted", stat=f"slope_de2_{subfield}", value=s2))
        pooled.append(dict(control="C4_planted", stat=f"rms_de_{subfield}",
                           value=float(np.hypot(rms1, rms2))))
    pooled_df = pd.DataFrame(pooled)
    pooled_df.to_csv(f"{WORK}/controls_pooled.csv", index=False)

    # Outlier gate (frozen): full bins4 + C1/C2 subset agreement
    b4c = bins[4].copy()
    sig_de_norm = np.hypot(b4c["sig_e1_bin"], b4c["sig_e2_bin"])
    cand = b4c[(b4c["n"] >= 30) & (b4c["df"].abs() > 5 * b4c["sig_df_bin"])
               & (b4c["absde"] > 5 * sig_de_norm)].copy()
    if len(cand):
        h1 = c1a.set_index(["subfield", "det", "bx", "by"])
        h2 = c1b.set_index(["subfield", "det", "bx", "by"])
        br = c2a.set_index(["subfield", "det", "bx", "by"])
        fa = c2b.set_index(["subfield", "det", "bx", "by"])
        keep = []
        for _, r in cand.iterrows():
            k = (str(r["subfield"]), int(r["det"]), int(r["bx"]), int(r["by"]))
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
        cand = cand[cand.apply(lambda r: (str(r["subfield"]), int(r["det"]), int(r["bx"]), int(r["by"])) in set(keep), axis=1)]
    cand.to_csv(f"{WORK}/outliers.csv", index=False)

    lines = [f"primary rows: {len(df)}", ""]
    for subfield, gg in sorted(df.groupby(["subfield"]).groups.items()):
        g2 = df.loc[gg]
        lines.append(f"subfield {subfield}: n={len(g2)} n_exp={g2['exp'].nunique()} "
                     f"fwhm_det_med={g2['fwhm'].median():.4f} mag_med={g2['mag'].median():.2f}")
    lines.append("")
    for subfield, g in amps.groupby(["subfield"]):
        lines.append(f"subfield {subfield} detectors={len(g)} A_fwhm med={g['A_fwhm'].median():.4f} "
                     f"noise={g['A_fwhm_noise'].median():.4f} sig={g['A_fwhm_sig'].median():.4f} | "
                     f"A_e med={g['A_e'].median():.4f} noise={g['A_e_noise'].median():.4f} "
                     f"sig={g['A_e_sig'].median():.4f} | df_range med={g['df_range'].median():.4f}")
    lines.append("")
    def cmed(c, col):
        return float(c[col].median()) if len(c) else float("nan")
    lines.append(f"C1 median r_df={cmed(c1,'r_df'):.3f} r_de={cmed(c1,'r_de'):.3f} (n_det={len(c1)}); "
                 f"C2 median r_df={cmed(c2,'r_df'):.3f} r_de={cmed(c2,'r_de'):.3f} (n_det={len(c2)}); "
                 f"C5 repeat-pointing median r_df={cmed(c5,'r_df'):.3f} r_de={cmed(c5,'r_de'):.3f} (n_det={len(c5)})")
    lines.append(f"outlier bins passing frozen gate: {len(cand)}")
    flags = df["image_flags"].to_numpy(dtype=np.int64)
    bitfrac = [(b, float(np.mean((flags >> b) & 1))) for b in range(32)]
    bf = ", ".join(f"b{b}={v:.3f}" for b, v in bitfrac if v > 0.005)
    lines.append("image_flags bits >0.5% of primary: " + (bf or "none"))
    lines.append(f"OTHER_BAD_PIXEL (bit30) fraction: {float(np.mean((flags >> 30) & 1)):.4f}")
    with open(f"{WORK}/summary_numbers.txt", "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines), flush=True)
    print("MEASURE_DONE", flush=True)


if __name__ == "__main__":
    main()
