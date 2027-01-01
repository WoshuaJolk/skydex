#!/usr/bin/env python3
"""Brighter-fatter catalogue measurement, bulge 1054 (frozen RULES.md
2026-12-14, mirroring muse_bfdeepfields with mandatory crowded-field
isolation nn>2 arcsec). Gate groups: (subfield,F146) + pooled F146.
Other filters descriptive single-exposure. Controls C1-C8 incl. isolation
ladder. Reads our own slim in-folder read-only after build."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import glob
import numpy as np
import pandas as pd
import pyarrow.parquet as pq
from scipy import stats

WORK = "work/muse_bulgebf"
SLIM = f"{WORK}/cat_slim1054"
COLS = ["x_psf", "y_psf", "ra_psf", "dec_psf", "psf_flux", "psf_flux_err",
        "ellipticity", "orientation_sky", "orientation_pix", "semimajor",
        "semiminor", "fwhm", "sharpness", "nn_distance", "is_extended",
        "aper01_flux", "image_flags", "warning_flags", "psf_flags",
        "segment_area", "det", "mag", "prog", "exp", "filt", "subfield"]
OBS = ["lnfwhm", "lnsemi", "lnseminor", "sharpness", "ellipticity",
       "lnaper01ratio", "e1p", "e2p"]
KEYCELL = ["filt", "det", "exp", "subfield"]


def load():
    frames, log = [], []
    files = sorted(glob.glob(os.path.join(SLIM, "*.parquet")))
    nrow = 0
    for f in files:
        try:
            t = pq.read_table(f, columns=COLS)
        except Exception as e:
            log.append(f"UNREADABLE {f}: {e}")
            continue
        nrow += t.num_rows
        df = t.to_pandas()
        if len(df):
            frames.append(df)
    log.append(f"1054: files={len(files)} rows={nrow}")
    out = pd.concat(frames, ignore_index=True)
    out["prog"] = out["prog"].astype(str)
    out["filt"] = out["filt"].astype(str).str.upper()
    out["det"] = out["det"].astype(int)
    out["exp"] = out["exp"].astype(str)
    out["subfield"] = out["subfield"].astype(int)
    flux = out["psf_flux"].to_numpy(dtype=float)
    with np.errstate(divide="ignore", invalid="ignore"):
        out["mag_calc"] = 31.4 - 2.5 * np.log10(np.where(flux > 0, flux, np.nan))
        out["sn"] = flux / out["psf_flux_err"].to_numpy(dtype=float)
        out["lnaper01ratio"] = np.log(out["aper01_flux"].to_numpy(dtype=float) / np.where(flux > 0, flux, np.nan))
    out["mag"] = out["mag_calc"]
    out["lnfwhm"] = np.log(out["fwhm"].to_numpy(dtype=float))
    out["lnsemi"] = np.log(out["semimajor"].to_numpy(dtype=float))
    out["lnseminor"] = np.log(out["semiminor"].to_numpy(dtype=float))
    ph = np.deg2rad(out["orientation_pix"].to_numpy(dtype=float))
    out["e1p"] = out["ellipticity"].to_numpy(dtype=float) * np.cos(2 * ph)
    out["e2p"] = out["ellipticity"].to_numpy(dtype=float) * np.sin(2 * ph)
    out["bx"] = np.clip((out["x_psf"].to_numpy(dtype=float) // 1024).astype(int), 0, 3)
    out["by"] = np.clip((out["y_psf"].to_numpy(dtype=float) // 1024).astype(int), 0, 3)
    out["group"] = np.where(out["filt"].to_numpy() == "F146",
                             "sf" + out["subfield"].astype(str) + "_F146", out["filt"].to_numpy())
    return out, log


def mask(df, snmin=50, magmax=21.0, nnmin=2.0):
    return ((df["mag"] >= 17.0) & (df["mag"] <= magmax) & (df["sn"] > snmin)
            & (df["nn_distance"].to_numpy(dtype=float) > nnmin)
            & (~df["is_extended"].fillna(True).to_numpy(dtype=bool))
            & (df["x_psf"].to_numpy(dtype=float) >= 20) & (df["x_psf"].to_numpy(dtype=float) <= 4060)
            & (df["y_psf"].to_numpy(dtype=float) >= 20) & (df["y_psf"].to_numpy(dtype=float) <= 4060)
            & np.isfinite(df["fwhm"].to_numpy(dtype=float)) & (df["fwhm"].to_numpy(dtype=float) > 0)
            & np.isfinite(df["semimajor"].to_numpy(dtype=float)) & (df["semimajor"].to_numpy(dtype=float) > 0)
            & np.isfinite(df["semiminor"].to_numpy(dtype=float)) & (df["semiminor"].to_numpy(dtype=float) > 0))


def demean(df, cols, by):
    g = df.groupby(by, sort=False)
    return {c: df[c].to_numpy(dtype=float) - g[c].transform("mean").to_numpy(dtype=float) for c in cols}


def slope_se(x, y):
    m = np.isfinite(x) & np.isfinite(y)
    x, y = x[m], y[m]
    if len(x) < 10 or np.sum(x * x) == 0:
        return np.nan, np.nan, int(len(x))
    b = float(np.sum(x * y) / np.sum(x * x))
    r = y - b * x
    dof = max(len(x) - 2, 1)
    se = float(np.sqrt(np.sum(r * r) / dof / np.sum(x * x)))
    return b, se, int(len(x))


def pooled_slopes(df, dm, keys):
    rows = []
    tmp = pd.DataFrame({k: df[k].to_numpy() for k in keys})
    tmp["_i"] = np.arange(len(df))
    for keyvals, g in tmp.groupby(list(keys), sort=True):
        if not isinstance(keyvals, tuple):
            keyvals = (keyvals,)
        ii = g["_i"].to_numpy()
        row = dict(zip(keys, keyvals)); row["n"] = int(len(ii))
        for ob in OBS:
            b, se, _ = slope_se(dm["mag"][ii], dm[ob][ii])
            row[f"b_{ob}"] = b; row[f"se_{ob}"] = se
        rows.append(row)
    return pd.DataFrame(rows)


def group_pooled(df, dm, group_series):
    """Pooled slopes per value of group_series (array aligned with df)."""
    rows = []
    for gv in sorted(pd.unique(group_series)):
        ii = np.where(group_series == gv)[0]
        row = dict(group=str(gv), n=int(len(ii)))
        for ob in OBS:
            b, se, _ = slope_se(dm["mag"][ii], dm[ob][ii])
            row[f"b_{ob}"] = b; row[f"se_{ob}"] = se
        rows.append(row)
    return pd.DataFrame(rows)


def main():
    os.makedirs(WORK, exist_ok=True)
    df, log = load()
    prim = df[mask(df)].copy().reset_index(drop=True)
    sdeep = df[mask(df, nnmin=1.0)].copy().reset_index(drop=True)
    sloose = df[mask(df, snmin=20, magmax=21.5, nnmin=1.0)].copy().reset_index(drop=True)
    dm = demean(prim, ["mag"] + OBS, KEYCELL)

    # per-detector descriptive tables
    per_sf_det = pooled_slopes(prim, dm, ["subfield", "filt", "det"])
    per_sf_det.to_csv(f"{WORK}/slopes_per_subfield_detector.csv", index=False)
    perdet = pooled_slopes(prim, dm, ["filt", "det"])
    perdet.to_csv(f"{WORK}/slopes_per_detector.csv", index=False)

    # pooled per group (gate groups F146 sf + descriptive other filters) + pooled F146
    pool = group_pooled(prim, dm, prim["group"].to_numpy())
    # pooled F146 across subfields as its own group row
    frames = [pool]
    m146 = (prim["filt"].to_numpy() == "F146")
    ii = np.where(m146)[0]
    row = dict(group="ALL_F146", n=int(len(ii)))
    for ob in OBS:
        b, se, _ = slope_se(dm["mag"][ii], dm[ob][ii]); row[f"b_{ob}"] = b; row[f"se_{ob}"] = se
    frames.append(pd.DataFrame([row]))
    pool_all = pd.concat(frames, ignore_index=True)
    # per-detector median/IQR within F146 subfield groups and ALL_F146
    extra = []
    for gv in sorted(set(pd.unique(prim["group"].to_numpy()).tolist()) | {"ALL_F146"}):
        if gv == "ALL_F146":
            g = perdet[perdet["filt"] == "F146"]
        elif gv.endswith("_F146"):
            sf = int(str(gv)[2])
            g = per_sf_det[(per_sf_det["subfield"] == sf) & (per_sf_det["filt"] == "F146")]
        else:
            g = perdet[perdet["filt"] == gv]
        r = dict(group=str(gv))
        for ob in OBS:
            v = g[f"b_{ob}"].to_numpy(dtype=float) if len(g) else np.array([])
            r[f"detmed_b_{ob}"] = float(np.nanmedian(v)) if len(v) else np.nan
            r[f"detq25_b_{ob}"] = float(np.nanpercentile(v, 25)) if len(v) else np.nan
            r[f"detq75_b_{ob}"] = float(np.nanpercentile(v, 75)) if len(v) else np.nan
            r[f"detnegfrac_b_{ob}"] = float(np.mean(v < 0)) if len(v) else np.nan
        extra.append(r)
    pool_all = pool_all.merge(pd.DataFrame(extra), on="group", how="left")
    pool_all.insert(0, "sample", "primary_nn2_Sn50_mag21")
    pool_all.to_csv(f"{WORK}/slopes_pooled.csv", index=False)

    # sensitivity samples pooled (F146 groups only reported in summary; all groups in file)
    sens_rows = []
    for name, s in (("Sdeep_nn1", sdeep), ("Sloose_nn1_Sn20_mag21.5", sloose)):
        dms = demean(s, ["mag"] + OBS, KEYCELL)
        p = group_pooled(s, dms, s["group"].to_numpy())
        p.insert(0, "sample", name)
        sens_rows.append(p)
        ii = np.where(s["filt"].to_numpy() == "F146")[0]
        rr = dict(sample=name, group="ALL_F146", n=int(len(ii)))
        for ob in OBS:
            b, se, _ = slope_se(dms["mag"][ii], dms[ob][ii]); rr[f"b_{ob}"] = b; rr[f"se_{ob}"] = se
        sens_rows.append(pd.DataFrame([rr]))
    pd.concat(sens_rows, ignore_index=True).to_csv(f"{WORK}/slopes_sensitivity.csv", index=False)

    # amplitudes
    prim2 = prim.copy()
    prim2["rel_lnfwhm"] = prim["lnfwhm"].to_numpy(float) - prim.groupby(KEYCELL, sort=False)["lnfwhm"].transform("median").to_numpy(float)
    prim2["rel_lnsemi"] = prim["lnsemi"].to_numpy(float) - prim.groupby(KEYCELL, sort=False)["lnsemi"].transform("median").to_numpy(float)
    prim2["magbin"] = np.clip(((prim2["mag"] - 17.0) // 1.0).astype(int), 0, 3)
    amp = prim2.groupby(["group", "magbin"]).agg(n=("rel_lnfwhm", "size"),
        med_rel_lnfwhm=("rel_lnfwhm", "median"), med_rel_lnsemi=("rel_lnsemi", "median")).reset_index()
    amp.to_csv(f"{WORK}/amplitudes_bins.csv", index=False)
    amps = []
    for gv, g in amp.groupby("group"):
        d = {int(r.magbin): r for r in g.itertuples()}
        if 0 in d and 3 in d:
            amps.append(dict(group=str(gv), A_lnfwhm=float(d[0].med_rel_lnfwhm - d[3].med_rel_lnfwhm),
                             A_lnsemi=float(d[0].med_rel_lnsemi - d[3].med_rel_lnsemi),
                             n_bright=int(d[0].n), n_faint=int(d[3].n)))
    # ALL_F146 amplitude
    a146 = prim2[prim2["filt"] == "F146"]
    g = a146.groupby("magbin")["rel_lnfwhm"].median()
    gg = a146.groupby("magbin")["rel_lnsemi"].median()
    nn_b = a146.groupby("magbin").size()
    if 0 in g.index and 3 in g.index:
        amps.append(dict(group="ALL_F146", A_lnfwhm=float(g[0]-g[3]), A_lnsemi=float(gg[0]-gg[3]),
                         n_bright=int(nn_b[0]), n_faint=int(nn_b[3])))
    pd.DataFrame(amps).to_csv(f"{WORK}/amplitudes.csv", index=False)

    controls = []
    groups_all = sorted(set(prim["group"].unique().tolist()) | {"ALL_F146", "F146"})
    def group_mask(gv):
        if gv == "ALL_F146":
            return (prim["filt"].to_numpy() == "F146")
        if gv == "F146":
            return (prim["filt"].to_numpy() == "F146")
        if gv.endswith("_F146"):
            return (prim["group"].to_numpy() == gv)
        return (prim["filt"].to_numpy() == gv)

    # C1 scramble (within filt,det,exp,subfield cells), 200 seeds
    cell = (prim["filt"].astype(str) + "|" + prim["det"].astype(str) + "|" +
            prim["exp"].astype(str) + "|" + prim["subfield"].astype(str)).to_numpy()
    cells = {}
    for i, c in enumerate(cell):
        cells.setdefault(c, []).append(i)
    cell_idx = [np.asarray(v) for v in cells.values()]
    xdm, ydm = dm["mag"], dm["lnfwhm"]
    gidx = {gv: np.where(group_mask(gv))[0] for gv in groups_all}
    den = {gv: float(np.sum(xdm[ii] ** 2)) for gv, ii in gidx.items()}
    real_b = {gv: float(np.sum(xdm[ii] * ydm[ii]) / den[gv]) if den[gv] > 0 else np.nan for gv, ii in gidx.items()}
    scr = {gv: [] for gv in groups_all}
    for s in range(4000, 4200):
        rng = np.random.default_rng(s)
        xp = xdm.copy()
        for ii in cell_idx:
            if len(ii) > 1:
                xp[ii] = xdm[ii][rng.permutation(len(ii))]
        for gv, ii in gidx.items():
            scr[gv].append(float(np.sum(xp[ii] * ydm[ii]) / den[gv]) if den[gv] > 0 else np.nan)
    for gv in groups_all:
        v = np.asarray(scr[gv], dtype=float)
        controls.append(dict(control="C1_scramble", group=gv, stat="scramble_sd_b_lnfwhm", value=float(np.nanstd(v))))
        controls.append(dict(control="C1_scramble", group=gv, stat="scramble_absb_p99", value=float(np.nanpercentile(np.abs(v), 99))))
        controls.append(dict(control="C1_real", group=gv, stat="pooled_b_lnfwhm", value=real_b[gv]))
        controls.append(dict(control="C1_real", group=gv, stat="ratio_absb_over_sd", value=float(abs(real_b[gv]) / np.nanstd(v)) if np.nanstd(v) > 0 else np.nan))

    # C2 exposure halves (sorted exp id parity within group)
    exps_by_group = {}
    for gv in groups_all:
        ii = gidx[gv]
        exps_by_group[gv] = sorted(prim["exp"].to_numpy()[ii].tolist())
        exps_by_group[gv] = sorted(set(exps_by_group[gv]))
    parity = {}
    for gv, exps in exps_by_group.items():
        parity[gv] = {e: i % 2 for i, e in enumerate(exps)}
    exp_arr = prim["exp"].to_numpy()
    for h in (0, 1):
        for gv in groups_all:
            ii = gidx[gv]
            sel = ii[[parity[gv].get(exp_arr[i], -1) == h for i in ii]] if len(ii) else ii
            b, se, n = slope_se(dm["mag"][sel], dm["lnfwhm"][sel]) if len(sel) else (np.nan, np.nan, 0)
            controls.append(dict(control=f"C2_half{h}", group=gv, stat="b_lnfwhm", value=b))
            controls.append(dict(control=f"C2_half{h}", group=gv, stat="se_lnfwhm", value=se))
            controls.append(dict(control=f"C2_half{h}", group=gv, stat="n", value=float(n)))

    # C3 spatial demeaning
    dm3 = demean(prim, ["mag", "lnfwhm"], ["filt", "det", "exp", "subfield", "bx", "by"])
    for gv in groups_all:
        sel = group_mask(gv)
        b, se, n = slope_se(dm3["mag"][sel], dm3["lnfwhm"][sel])
        controls.append(dict(control="C3_spatial_demean", group=gv, stat="b_lnfwhm", value=b))
        controls.append(dict(control="C3_spatial_demean", group=gv, stat="se_lnfwhm", value=se))

    # C4 subranges
    for label, lo, hi in (("C4_mag17_19", 17.0, 19.0), ("C4_mag19_21", 19.0, 21.01)):
        m = (prim["mag"].to_numpy(float) >= lo) & (prim["mag"].to_numpy(float) < hi)
        for gv in groups_all:
            sel = m & group_mask(gv)
            b, se, n = slope_se(dm["mag"][sel], dm["lnfwhm"][sel])
            controls.append(dict(control=label, group=gv, stat="b_lnfwhm", value=b))
            controls.append(dict(control=label, group=gv, stat="se_lnfwhm", value=se))
            controls.append(dict(control=label, group=gv, stat="n", value=float(n)))
    pd.DataFrame([r for r in controls if r["control"].startswith("C4")]).to_csv(f"{WORK}/slopes_subrange.csv", index=False)

    # C5 planted
    pl = prim.copy()
    pl["fwhm"] = pl["fwhm"].to_numpy(float) * np.exp(-0.020 * (pl["mag"].to_numpy(float) - 19.0))
    pl["lnfwhm"] = np.log(pl["fwhm"].to_numpy(float))
    pl["ellipticity"] = pl["ellipticity"].to_numpy(float) + 0.010 * (pl["mag"].to_numpy(float) - 19.0)
    dmp = demean(pl, ["mag", "lnfwhm", "ellipticity"], KEYCELL)
    for gv in groups_all:
        sel = group_mask(gv)
        bp, _, _ = slope_se(dmp["mag"][sel], dmp["lnfwhm"][sel])
        be, _, _ = slope_se(dmp["mag"][sel], dmp["ellipticity"][sel])
        breal, _, _ = slope_se(dm["mag"][sel], dm["ellipticity"][sel])
        controls.append(dict(control="C5_planted", group=gv, stat="recovery_b_lnfwhm_minus_real", value=float(bp - real_b[gv]) if np.isfinite(bp) else np.nan))
        controls.append(dict(control="C5_planted", group=gv, stat="recovery_b_ellipticity_minus_real", value=float(be - breal) if np.isfinite(be) else np.nan))

    # C6 seeing interaction
    dm6 = demean(prim, ["mag", "lnfwhm"], ["filt", "exp", "det", "subfield"])
    erows = []
    for (filt, exp, sf), g in prim.groupby(["filt", "exp", "subfield"], sort=True):
        ii = g.index.to_numpy()
        b, se, n = slope_se(dm6["mag"][ii], dm6["lnfwhm"][ii])
        faint = g[(g["mag"] >= 20.0) & (g["mag"] <= 21.0)]
        erows.append(dict(filt=filt, exp=exp, subfield=int(sf), b_lnfwhm=b, se=se, n=n,
                          faint_med_fwhm=float(faint["fwhm"].median()) if len(faint) else np.nan, n_faint=int(len(faint))))
    edf = pd.DataFrame(erows)
    edf.to_csv(f"{WORK}/per_exposure_slopes.csv", index=False)
    for gv in ("ALL_F146",):
        g = edf[edf["filt"] == "F146"].dropna(subset=["b_lnfwhm", "faint_med_fwhm"])
        if len(g) >= 8:
            pr = stats.pearsonr(g["faint_med_fwhm"], g["b_lnfwhm"]); sr = stats.spearmanr(g["faint_med_fwhm"], g["b_lnfwhm"])
            controls.append(dict(control="C6_seeing", group=gv, stat="pearson_r_b_vs_faintfwhm", value=float(pr[0])))
            controls.append(dict(control="C6_seeing", group=gv, stat="spearman_r", value=float(sr[0])))
            controls.append(dict(control="C6_seeing", group=gv, stat="n_exp", value=float(len(g))))
        else:
            controls.append(dict(control="C6_seeing", group=gv, stat="pearson_r_b_vs_faintfwhm", value=np.nan))
            controls.append(dict(control="C6_seeing", group=gv, stat="n_exp", value=float(len(g))))

    # C8 isolation ladder (F146, primary cuts otherwise)
    iso_rows = []
    for nnmin in (1.0, 2.0, 3.0):
        s = df[mask(df, nnmin=nnmin)].copy().reset_index(drop=True)
        dms = demean(s, ["mag", "lnfwhm"], KEYCELL)
        for gv in ["ALL_F146"] + [f"sf{sf}_F146" for sf in range(6)]:
            if gv == "ALL_F146":
                sel = (s["filt"].to_numpy() == "F146")
            else:
                sel = (s["group"].to_numpy() == gv)
            b, se, n = slope_se(dms["mag"][sel], dms["lnfwhm"][sel])
            iso_rows.append(dict(nn_min=nnmin, group=gv, b_lnfwhm=b, se_lnfwhm=se, n=n))
            controls.append(dict(control="C8_isolation", group=gv, stat=f"b_lnfwhm_nn{nnmin}", value=b))
    pd.DataFrame(iso_rows).to_csv(f"{WORK}/slopes_isolation.csv", index=False)

    cdf = pd.DataFrame(controls)
    cdf.to_csv(f"{WORK}/controls.csv", index=False)

    # detection (frozen gate; F146 subfield + ALL_F146 only)
    det_rows = []
    piv = cdf.pivot_table(index="group", columns=["control", "stat"], values="value", aggfunc="first")
    gate_groups = [f"sf{sf}_F146" for sf in range(6)] + ["ALL_F146"]
    for gv in gate_groups:
        try:
            b = float(real_b[gv])
            sd = float(piv.loc[gv, ("C1_scramble", "scramble_sd_b_lnfwhm")])
            p99 = float(piv.loc[gv, ("C1_scramble", "scramble_absb_p99")])
            b3 = float(piv.loc[gv, ("C3_spatial_demean", "b_lnfwhm")])
            h0 = float(piv.loc[gv, ("C2_half0", "b_lnfwhm")]); h1 = float(piv.loc[gv, ("C2_half1", "b_lnfwhm")])
            ok1 = (b < 0) and (abs(b) > 3 * sd) and (abs(b) > p99)
            ok3 = (np.sign(b3) == np.sign(b)) and (b != 0) and (0.5 <= abs(b3 / b) <= 2.0)
            ok2 = (h0 < 0) and (h1 < 0)
            det_rows.append(dict(group=gv, b_lnfwhm=b, scramble_sd=sd, scramble_p99=p99, b_spatial=b3,
                                 b_half0=h0, b_half1=h1, pass_scramble=bool(ok1), pass_spatial=bool(ok3),
                                 pass_halves=bool(ok2), BF_SIGNAL=bool(ok1 and ok3 and ok2), gate_status="GATED"))
        except Exception:
            det_rows.append(dict(group=gv, b_lnfwhm=float(real_b.get(gv, np.nan)), BF_SIGNAL=False, gate_status="NOT_MEASURED"))
    for gv in sorted(set(groups_all) - set(gate_groups) - {"F146"}):
        det_rows.append(dict(group=gv, b_lnfwhm=float(real_b.get(gv, np.nan)), BF_SIGNAL=False,
                             gate_status="NOT_MEASURED_single_exposure_descriptive_only"))
    detdf = pd.DataFrame(det_rows)
    detdf.to_csv(f"{WORK}/detection.csv", index=False)

    lines = []
    lines.append(f"slim rows total loaded: {len(df)} primary rows (nn>2): {len(prim)} Sdeep rows (nn>1): {len(sdeep)} Sloose rows: {len(sloose)}")
    lines.append("primary counts by group:")
    for gv, g in prim.groupby("group"):
        lines.append(f" {gv}: n={len(g)} n_exp={g['exp'].nunique()} mag_med={g['mag'].median():.2f}")
    lines.append("")
    lines.append("pooled primary slopes:")
    for r in pool_all.itertuples():
        lines.append(f" {r.group}: n={r.n} b_lnfwhm={r.b_lnfwhm:+.5f} +- {r.se_lnfwhm:.5f} b_lnsemi={r.b_lnsemi:+.5f} "
                     f"b_sharp={r.b_sharpness:+.5f} b_ell={r.b_ellipticity:+.5f} b_lnaper01ratio={r.b_lnaper01ratio:+.5f} "
                     f"detmed={r.detmed_b_lnfwhm:+.5f} detnegfrac={r.detnegfrac_b_lnfwhm:.2f}")
    lines.append("")
    lines.append("amplitudes:")
    for r in pd.DataFrame(amps).itertuples():
        lines.append(f" {r.group}: A_lnfwhm={r.A_lnfwhm:+.4f} A_lnsemi={r.A_lnsemi:+.4f} n_bright={r.n_bright} n_faint={r.n_faint}")
    lines.append("")
    lines.append("detection (frozen gate):")
    for r in detdf.itertuples():
        lines.append(f" {r.group}: BF_SIGNAL={r.BF_SIGNAL} gate={r.gate_status} b={r.b_lnfwhm:+.5f}")
    gg = detdf[detdf["gate_status"] == "GATED"]
    lines.append(f"BF_SIGNAL gated groups: {int(gg['BF_SIGNAL'].sum()) if len(gg) else 0} of {len(gg)}")
    lines.append("")
    lines.append("isolation ladder C8 (F146 pooled):")
    for r in pd.DataFrame(iso_rows).query("group=='ALL_F146'").itertuples():
        lines.append(f" nn>{r.nn_min}: b={r.b_lnfwhm:+.5f} +- {r.se_lnfwhm:.5f} n={r.n}")
    flags = prim["image_flags"].to_numpy(dtype=np.int64) if len(prim) else np.array([], dtype=np.int64)
    if len(flags):
        bitfrac = [(b, float(np.mean((flags >> b) & 1))) for b in range(32)]
        lines.append("image_flags bits >0.5% of primary: " + (", ".join(f"b{b}={v:.3f}" for b, v in bitfrac if v > 0.005) or "none"))
        lines.append(f"OTHER_BAD_PIXEL (bit30) fraction: {float(np.mean((flags >> 30) & 1)):.4f}")
    lines.append("load log:"); lines.extend(log)
    with open(f"{WORK}/summary_numbers.txt", "w") as fh:
        fh.write("\n".join(lines) + "\n")
    prim[["group", "filt", "subfield", "det", "exp", "mag", "x_psf", "y_psf", "fwhm"]].to_csv(f"{WORK}/primary_rows_head.csv", index=False)
    print("\n".join(lines), flush=True)
    print("MEASURE_DONE", flush=True)


if __name__ == "__main__":
    main()
