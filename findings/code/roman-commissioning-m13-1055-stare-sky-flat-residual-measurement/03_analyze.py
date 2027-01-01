"""muse_m13skyflat 03_analyze: frozen per-(filt,det) statistics + controls.

Implements RULES.md exactly (Amendments A1/A2 affect measurement only).
Inputs: work/muse_m13skyflat/{sample.csv, frames.csv, grids/*.npz}.
Outputs: maps_summary.csv, controls_summary.txt, maps_store.npz,
date_deltas.csv. No network.

C1 block-shuffle: permute kept G values among kept positions per frame,
refit plane, rerun identical aggregation (20 realisations).
C2 date-label shuffle: permute date labels among exposures within group
keeping per-date counts, recompute r_xdate (200 realisations, primary).
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np, pandas as pd

W = "work/muse_m13skyflat"
DET_ORDER = [f"wfi{d:02d}" for d in range(1, 19)]
SEED = 20261214
N_SHUF = 20
N_LABEL = 200
N_FP_PERM = 1000

UU = (np.arange(32) * 128.0 + 64.0 - 2043.5) / 2043.5
VV = (np.arange(32) * 128.0 + 64.0 - 2043.5) / 2043.5
Ug, Vg = np.meshgrid(UU, VV)


def plane_fit(G):
    ys, xs = np.where(np.isfinite(G))
    if len(ys) < 50:
        return np.nan, np.nan, np.nan
    u = Ug[ys, xs]; v = Vg[ys, xs]
    A = np.column_stack([np.ones_like(u), u, v])
    coef, *_ = np.linalg.lstsq(A, G[ys, xs], rcond=None)
    return float(coef[0]), float(coef[1]), float(coef[2])


def fgrid(G):
    a, bx, by = plane_fit(G)
    if not np.isfinite(a) or a == 0:
        return np.full_like(np.asarray(G, dtype=float), np.nan)
    return (G - (a + bx * Ug + by * Vg)) / a


def arcmin_map(f32):
    out = np.full((8, 8), np.nan)
    for I in range(8):
        for J in range(8):
            sub = f32[4 * I:4 * I + 4, 4 * J:4 * J + 4]
            if int(np.isfinite(sub).sum()) >= 8:
                out[I, J] = float(np.nanmedian(sub))
    return out


def pear(a, b):
    m = np.isfinite(a) & np.isfinite(b)
    if m.sum() < 8:
        return np.nan
    aa, bb = a[m], b[m]
    if aa.std() <= 0 or bb.std() <= 0:
        return np.nan
    return float(np.corrcoef(aa, bb)[0, 1])


def rms(a):
    m = np.isfinite(a)
    return float(np.sqrt(np.mean(a[m] ** 2))) if m.sum() >= 8 else np.nan


def nanmean_stack(maps):
    if len(maps) == 0:
        return np.full((8, 8), np.nan)
    with np.errstate(invalid="ignore"):
        return np.nanmean(np.stack(maps), axis=0)


def agg(exp_maps, exp_dates):
    """exp_maps: list of 8x8 per-exposure maps; exp_dates: list of date str.
    Returns dict with date-mean maps (sorted dates), grand, early, late,
    valid_all (bins finite in every date mean), r_xdate, r_wdate (Fisher)."""
    dates = sorted(set(exp_dates))
    dmeans = {}
    for d in dates:
        dmeans[d] = nanmean_stack([m for m, dd in zip(exp_maps, exp_dates) if dd == d])
    grand = nanmean_stack(exp_maps)
    valid_all = np.ones((8, 8), dtype=bool)
    for d in dates:
        valid_all &= np.isfinite(dmeans[d])
    out = dict(dates=dates, dmeans=dmeans, grand=grand, valid_all=valid_all,
               n_valid_all=int(valid_all.sum()))
    if valid_all.sum() >= 8:
        g = grand.copy(); g[~valid_all] = np.nan
        out["A8"] = rms(g)
        gm = grand.copy()
        out["grand_valid"] = gm
    else:
        out["A8"] = np.nan
        out["grand_valid"] = grand
    # r_xdate
    if len(dates) >= 2:
        ne = int(np.ceil(len(dates) / 2))
        e = nanmean_stack([dmeans[d] for d in dates[:ne]])
        l = nanmean_stack([dmeans[d] for d in dates[ne:]])
        e = np.where(valid_all, e, np.nan); l = np.where(valid_all, l, np.nan)
        out["early"] = e; out["late"] = l
        out["r_xdate"] = pear(e, l)
    else:
        out["early"] = np.full((8, 8), np.nan); out["late"] = np.full((8, 8), np.nan)
        out["r_xdate"] = np.nan
    # r_wdate Fisher-z across dates with >=2 exposures
    zs, per = [], {}
    for d in dates:
        idx = [i for i, dd in enumerate(exp_dates) if dd == d]
        if len(idx) >= 2:
            a1 = nanmean_stack([exp_maps[i] for i in idx[0::2]])
            a2 = nanmean_stack([exp_maps[i] for i in idx[1::2]])
            r = pear(a1, a2)
            per[d] = r
            if np.isfinite(r) and abs(r) < 1:
                zs.append(np.arctanh(np.clip(r, -0.999999, 0.999999)))
    out["r_wdate_per_date"] = per
    out["r_wdate"] = float(np.tanh(np.mean(zs))) if zs else np.nan
    out["n_wdate_dates"] = len(zs)
    return out


def main():
    f = pd.read_csv(f"{W}/frames.csv", dtype={"exp": str})
    f = f[f["status"] == "OK"].copy()
    f["badq_s"] = f["badq"].fillna("").astype(str).str.strip()
    f = f[f["badq_s"] != "BADQ"].copy()
    f = f.sort_values(["filt", "det", "date", "start", "exp"])
    # dedupe resume retries: keep last row per (exp,det,filt)
    f = f.drop_duplicates(subset=["exp", "det", "filt"], keep="last").reset_index(drop=True)
    f["fidx"] = np.arange(len(f))
    print(f"usable frames (OK, non-BADQ, deduped): {len(f)} of 756 expected", flush=True)

    # load grids
    frames = []  # dicts with keys + G,Gb,Core
    for r in f.itertuples():
        fl = str(r.filt).lower()
        p = f"{W}/grids/{r.exp}_{r.det}_{fl}.npz"
        if not os.path.exists(p):
            print("MISSING GRID", p, flush=True)
            continue
        z = np.load(p)
        frames.append(dict(filt=r.filt, det=r.det, date=str(r.date), exp=str(r.exp),
                           start=str(r.start), roll_ref=float(r.roll_ref), fidx=int(r.fidx),
                           G=z["G"], Gb=z["Gb"], Core=z["Core"],
                           ncat_frame=int(r.ncat) if "ncat" in f.columns and pd.notna(r.ncat) else np.nan,
                           n_core_blocks=int(z["Core"].sum())))
    groups = {}
    for fr in frames:
        groups.setdefault((fr["filt"], fr["det"]), []).append(fr)
    for gk in groups:
        groups[gk] = sorted(groups[gk], key=lambda x: (x["date"], x["start"], x["exp"]))

    rows = []
    store = {}
    delta_rows = []
    for gidx, gk in enumerate(sorted(groups.keys())):
        filt, det = gk
        frs = groups[gk]
        dates_e = [x["date"] for x in frs]
        maps = [arcmin_map(fgrid(x["G"])) for x in frs]
        maps_b = [arcmin_map(fgrid(x["Gb"])) for x in frs]
        maps_c = []
        for x in frs:
            fc = fgrid(x["G"]); fc = np.where(x["Core"], np.nan, fc)
            maps_c.append(arcmin_map(fc))
        A = agg(maps, dates_e)
        Ab = agg(maps_b, dates_e)
        Ac = agg(maps_c, dates_e)
        nd = len(A["dates"])
        measurable = nd >= 2 and A["n_valid_all"] >= 40
        measurable_w = A["grand"].shape == (8, 8) and int(np.isfinite(A["grand"]).sum()) >= 40 and A["n_wdate_dates"] >= 1

        # C1 block shuffle
        a8sh, rxsh, rwsh = [], [], []
        ne = int(np.ceil(nd / 2))
        for real in range(N_SHUF):
            smaps = []
            for x in frs:
                rng = np.random.default_rng(SEED + 1000 * x["fidx"] + real)
                G = x["G"]
                vals = G[np.isfinite(G)]
                perm = rng.permutation(len(vals))
                Gsh = np.full_like(G, np.nan)
                Gsh[np.isfinite(G)] = vals[perm]
                smaps.append(arcmin_map(fgrid(Gsh)))
            S = agg(smaps, dates_e)
            a8sh.append(S["A8"]); rxsh.append(S["r_xdate"]); rwsh.append(S["r_wdate"])
        a8sh = np.array(a8sh, dtype=float); rxsh = np.array(rxsh, dtype=float); rwsh = np.array(rwsh, dtype=float)
        def p95(v):
            v = v[np.isfinite(v)]
            return float(np.percentile(v, 95)) if len(v) else np.nan
        a8sh_med = float(np.nanmedian(a8sh)) if np.isfinite(a8sh).any() else np.nan
        rx_p95 = p95(rxsh); rw_p95 = p95(rwsh)

        # C2 date-label shuffle (primary only)
        lab_p95 = np.nan; lab_frac = np.nan
        if nd >= 2:
            rng = np.random.default_rng(SEED + 777000 + gidx)
            labs = np.array(dates_e)
            vals = []
            for _real in range(N_LABEL):
                perm_dates = rng.permutation(labs)
                S = agg(maps, list(perm_dates))
                vals.append(S["r_xdate"])
            vals = np.array(vals, dtype=float)
            lab_p95 = p95(vals)
            if np.isfinite(A["r_xdate"]):
                lab_frac = float(np.nanmean(vals[np.isfinite(vals)] >= A["r_xdate"])) if np.isfinite(vals).any() else np.nan

        rollv = sorted(set(round(float(x["roll_ref"]), 3) for x in frs))
        row = dict(filt=filt, det=det, n_exp=len(frs), n_dates=nd,
                   dates=";".join(A["dates"]),
                   n_valid_all=A["n_valid_all"],
                   n_valid_grand=int(np.isfinite(A["grand"]).sum()),
                   A8_1e3=A["A8"] * 1e3 if np.isfinite(A["A8"]) else np.nan,
                   A8_sh_med_1e3=a8sh_med * 1e3 if np.isfinite(a8sh_med) else np.nan,
                   r_xdate=A["r_xdate"], r_xdate_sh_p95=rx_p95,
                   r_wdate=A["r_wdate"], r_wdate_sh_p95=rw_p95,
                   r_labelshuffle_p95=lab_p95, r_labelshuffle_frac_ge=lab_frac,
                   A8_bright_1e3=Ab["A8"] * 1e3 if np.isfinite(Ab["A8"]) else np.nan,
                   r_xdate_bright=Ab["r_xdate"], r_wdate_bright=Ab["r_wdate"],
                   n_valid_bright=Ab["n_valid_all"],
                   A8_core_1e3=Ac["A8"] * 1e3 if np.isfinite(Ac["A8"]) else np.nan,
                   r_xdate_core=Ac["r_xdate"], r_wdate_core=Ac["r_wdate"],
                   n_valid_core=Ac["n_valid_all"],
                   n_wdate_dates=A["n_wdate_dates"],
                   r_wdate_json=str({k: (round(v, 4) if np.isfinite(v) else None) for k, v in A["r_wdate_per_date"].items()}),
                   measurable_primary=bool(measurable), measurable_w=bool(measurable_w),
                   roll_values=";".join(str(v) for v in rollv),
                   roll_spread_deg=(max(rollv) - min(rollv)) if rollv else np.nan,
                   mean_ncat=float(np.nanmean([x["ncat_frame"] for x in frs])),
                   mean_n_core_blocks=float(np.mean([x["n_core_blocks"] for x in frs])) if frs else np.nan,
                   )
        row["A8_ratio_sh"] = row["A8_1e3"] / row["A8_sh_med_1e3"] if row["A8_sh_med_1e3"] else np.nan
        row["A8bright_ratio"] = row["A8_bright_1e3"] / row["A8_1e3"] if row["A8_1e3"] else np.nan
        row["A8core_ratio"] = row["A8_core_1e3"] / row["A8_1e3"] if row["A8_1e3"] else np.nan
        # verdicts (classification filled after cross-det/filter computed)
        gate1 = bool(measurable and np.isfinite(row["A8_ratio_sh"]) and row["A8_ratio_sh"] > 2)
        gate2 = bool(measurable and np.isfinite(A["r_xdate"]) and A["r_xdate"] >= 0.5 and (not np.isfinite(rx_p95) or A["r_xdate"] > rx_p95))
        gate3 = bool(measurable and Ab["n_valid_all"] >= 40 and np.isfinite(row["A8bright_ratio"]) and row["A8bright_ratio"] >= 0.5 and np.isfinite(Ab["r_xdate"]) and Ab["r_xdate"] >= 0.5)
        gate4 = bool(measurable and Ac["n_valid_all"] >= 40 and np.isfinite(row["A8core_ratio"]) and row["A8core_ratio"] >= 0.5 and np.isfinite(Ac["r_xdate"]) and Ac["r_xdate"] >= 0.5)
        row["gate1_noise"] = gate1; row["gate2_xdate"] = gate2
        row["gate3_bright"] = gate3; row["gate4_core"] = gate4
        row["verdict_primary"] = "REPRODUCIBLE-PATTERN" if (gate1 and gate2 and gate3 and gate4) else ("UNMEASURABLE" if not measurable else "NO-REPRODUCIBLE-PATTERN")
        gatew1 = bool(measurable_w and np.isfinite(row["A8_ratio_sh"]) and row["A8_ratio_sh"] > 2)
        gatew2 = bool(measurable_w and np.isfinite(A["r_wdate"]) and A["r_wdate"] >= 0.5 and (not np.isfinite(rw_p95) or A["r_wdate"] > rw_p95))
        gatew3 = bool(measurable_w and np.isfinite(row["A8bright_ratio"]) and row["A8bright_ratio"] >= 0.5 and np.isfinite(Ab["r_wdate"]) and Ab["r_wdate"] >= 0.5)
        row["verdict_within"] = "WITHIN-DATE-REPRODUCIBLE" if (gatew1 and gatew2 and gatew3) else "NO-WITHIN-DATE-REPRODUCIBLE"
        rows.append(row)
        store[f"{filt}_{det}_grand"] = A["grand"]
        store[f"{filt}_{det}_early"] = A["early"]
        store[f"{filt}_{det}_late"] = A["late"]
        store[f"{filt}_{det}_bright"] = Ab["grand"]
        store[f"{filt}_{det}_core"] = Ac["grand"]
        for d in A["dates"]:
            store[f"{filt}_{det}_date_{d}"] = A["dmeans"][d]
        # focal-plane delta per frame
        for x in frs:
            fv = fgrid(x["G"])
            delta_rows.append(dict(filt=filt, det=det, date=x["date"], exp=x["exp"],
                                   delta=float(np.nanmean(fv)) if np.isfinite(fv).any() else np.nan))

    R = pd.DataFrame(rows)
    # rotation correlation
    rrot = []
    for r in R.itertuples():
        g = store[f"{r.filt}_{r.det}_grand"]
        rrot.append(pear(g, np.rot90(g, 2)))
    R["r_rot"] = rrot
    # cross-detector (same filt) and cross-filter (same det)
    rxdet, rxfilt = [], []
    grand = {(r.filt, r.det): store[f"{r.filt}_{r.det}_grand"] for r in R.itertuples()}
    for r in R.itertuples():
        vals = [pear(grand[(r.filt, r.det)], grand[(r.filt, d2)]) for d2 in DET_ORDER
                if d2 != r.det and (r.filt, d2) in grand]
        vals = [v for v in vals if np.isfinite(v)]
        rxdet.append(float(np.median(vals)) if vals else np.nan)
        vals = [pear(grand[(r.filt, r.det)], grand[(f2, r.det)]) for f2 in sorted(set(R["filt"]))
                if f2 != r.filt and (f2, r.det) in grand]
        vals = [v for v in vals if np.isfinite(v)]
        rxfilt.append(float(np.median(vals)) if vals else np.nan)
    R["r_xdet"] = rxdet; R["r_xfilt"] = rxfilt
    def classify(r):
        if r.verdict_primary != "REPRODUCIBLE-PATTERN":
            return ""
        if np.isfinite(r.r_xdate) and np.isfinite(r.r_xdet):
            if r.r_xdate - r.r_xdet >= 0.2:
                return "DETECTOR-SPECIFIC"
            if r.r_xdet >= r.r_xdate - 0.05:
                return "FIELD-COMMON"
        return "ORIGIN-UNRESOLVED"
    R["classification"] = [classify(r) for r in R.itertuples()]
    R["symmetric_flag"] = [bool(np.isfinite(r.r_rot) and np.isfinite(r.r_xdate) and r.r_rot >= r.r_xdate) for r in R.itertuples()]
    R["filter_common_flag"] = [bool(np.isfinite(r.r_xfilt) and r.r_xfilt >= 0.5) for r in R.itertuples()]
    R = R.sort_values(["filt", "det"]).reset_index(drop=True)
    R.to_csv(f"{W}/maps_summary.csv", index=False)
    np.savez_compressed(f"{W}/maps_store.npz", **store)

    D = pd.DataFrame(delta_rows)
    D.to_csv(f"{W}/date_deltas.csv", index=False)
    # focal-plane coherence per multi-date filter
    fp_lines = []
    for filt, g in D.groupby("filt"):
        dates = sorted(g["date"].unique())
        if len(dates) < 2:
            fp_lines.append(f"{filt}: single date, FP coherence not applicable")
            continue
        piv = g.groupby(["date", "det"])["delta"].mean().unstack()
        piv = piv.reindex(columns=[d for d in DET_ORDER if d in piv.columns])
        def cfp(M):
            cs = []
            for i in range(len(M)):
                for j in range(i + 1, len(M)):
                    cs.append(pear(M[i], M[j]))
            cs = [c for c in cs if np.isfinite(c)]
            return float(np.mean(cs)) if cs else np.nan
        M = piv.to_numpy(dtype=float)
        real = cfp(M)
        rng = np.random.default_rng(SEED + 555)
        null = []
        for _ in range(N_FP_PERM):
            Mp = np.stack([row[rng.permutation(len(row))] for row in M])
            null.append(cfp(Mp))
        null = np.array(null); null = null[np.isfinite(null)]
        p99 = float(np.percentile(null, 99)) if len(null) else np.nan
        fp_lines.append(f"{filt}: C_fp={real:.4f} perm_p99={p99:.4f} FP-PATTERN={bool(np.isfinite(real) and real > p99)} (dates={dates})")

    n_prim_meas = int(R["measurable_primary"].sum())
    n_prim_pass = int((R["verdict_primary"] == "REPRODUCIBLE-PATTERN").sum())
    n_within = int((R["verdict_within"] == "WITHIN-DATE-REPRODUCIBLE").sum())
    lines = [
        f"frames usable: {len(f)} (expected 756 minus BADQ/ERROR)",
        f"groups (filt,det): {len(R)} (expected 144 = 8 filters x 18)",
        f"primary measurable: {n_prim_meas} (expected <=72: 4 multi-date filters x 18)",
        f"primary REPRODUCIBLE-PATTERN: {n_prim_pass}",
        f"WITHIN-DATE-REPRODUCIBLE (all filters): {n_within}",
        f"within-date pass by filter: " + str(R[R.verdict_within == 'WITHIN-DATE-REPRODUCIBLE'].groupby('filt').size().to_dict()),
        f"median A8 primary-measurable (1e-3): {R[R.measurable_primary]['A8_1e3'].median():.3f}",
        f"median A8_sh (1e-3): {R[R.measurable_primary]['A8_sh_med_1e3'].median():.3f}",
        f"median r_xdate primary: {R[R.measurable_primary]['r_xdate'].median():.3f}",
        f"median r_wdate (measurable_w): {R[R.measurable_w]['r_wdate'].median():.3f}",
        "focal-plane:",
    ] + ["  " + s for s in fp_lines]
    txt = "\n".join(lines)
    open(f"{W}/controls_summary.txt", "w").write(txt + "\n")
    print(txt, flush=True)
    print("DONE analyze", flush=True)


if __name__ == "__main__":
    main()
