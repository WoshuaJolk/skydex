"""muse_skyflat 03_analyze: frozen per-(prog,filt,det) statistics + controls.

Implements RULES.md exactly. Inputs: work/muse_skyflat/{sample.csv,
frames_reuse.csv, frames_new.csv, reuse_grids/*.npz, grids/*.npz} and
work/transients/cat parquet (focal-plane slot geometry, read-only).
Outputs in work/muse_skyflat/: maps_summary.csv, date_deltas.csv,
focalplane_summary.csv, leave_one_det_out.csv, xdet_rows.csv,
xfilt_rows.csv, shuffle_dists.csv, maps_store.npz, focalplane_store.npz,
controls_summary.txt. No network access.

C1 shuffle (frozen text): permute the kept G values among kept block
positions, REFIT the plane on the shuffled grid, recompute f = R/a on the
shuffled grid, then rerun the identical per-(prog,filt,det) pipeline.
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np, pandas as pd

W = "work/muse_skyflat"
DET_ORDER = [f"wfi{d:02d}" for d in range(1, 19)]
SEED = 20261213
N_SHUF = 20
N_FP_PERM = 1000

UU = (np.arange(32) * 128.0 + 64.0 - 2043.5) / 2043.5
VV = (np.arange(32) * 128.0 + 64.0 - 2043.5) / 2043.5
Ug, Vg = np.meshgrid(UU, VV)  # block (row i, col j): u = Ug[i,j], v = Vg[i,j]


def plane_fit(G):
    ys, xs = np.where(np.isfinite(G))
    if len(ys) < 50:
        return np.nan, np.nan, np.nan
    u = Ug[ys, xs]
    v = Vg[ys, xs]
    A = np.column_stack([np.ones_like(u), u, v])
    coef, *_ = np.linalg.lstsq(A, G[ys, xs], rcond=None)
    return float(coef[0]), float(coef[1]), float(coef[2])


def fgrid(G):
    a, bx, by = plane_fit(G)
    if not np.isfinite(a) or a == 0:
        return np.full_like(G, np.nan)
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


def main():
    # ---------- load frame table
    fr = pd.read_csv(f"{W}/frames_reuse.csv", dtype={"exp": str})
    fn = pd.read_csv(f"{W}/frames_new.csv", dtype={"exp": str})
    cols = ["prog", "filt", "date", "exp", "det", "start", "mjd_mid", "exptime",
            "roll_ref", "conversion_megajanskys", "frac_usable0", "nblocks",
            "plane_a_njy_as2", "badq", "status", "source"]
    f = pd.concat([fr[[c for c in cols if c in fr.columns]],
                   fn[[c for c in cols if c in fn.columns]]], ignore_index=True)
    f["prog"] = f["prog"].astype(int)
    f = f.sort_values(["prog", "filt", "det", "date", "exp"]).reset_index(drop=True)
    f["fidx"] = np.arange(len(f))
    F = f[(f["status"] == "OK")].copy()
    F["badq_s"] = F["badq"].fillna("").astype(str).str.strip()
    F = F[F["badq_s"] != "BADQ"].copy()

    # ---------- load grids
    G_map, Gb_map, meta_map = {}, {}, {}
    for r in F.itertuples():
        fl = str(r.filt).lower()
        name = f"{r.exp}_{r.det}_{fl}.npz"
        p = None
        for sub in ("reuse_grids", "grids"):
            if os.path.exists(f"{W}/{sub}/{name}"):
                p = f"{W}/{sub}/{name}"
                break
        if p is None:
            continue
        z = np.load(p)
        k = (r.prog, r.filt, r.det, r.date)
        G_map[k] = z["G"]
        Gb_map[k] = z["Gb"]
        meta_map[k] = r.fidx

    # ---------- group into (prog,filt,det)
    keys = sorted(G_map.keys())
    groups = {}
    for k in keys:
        groups.setdefault((k[0], k[1], k[2]), []).append(k)
    for gk in groups:
        groups[gk] = sorted(groups[gk], key=lambda k: k[3])  # by date

    R, Rb = {}, {}
    for gk, ks in groups.items():
        dates = [k[3] for k in ks]
        nd = len(dates)
        Gs = np.stack([G_map[k] for k in ks])
        A8 = np.stack([arcmin_map(fgrid(G_map[k])) for k in ks])
        valid = np.all(np.isfinite(A8), axis=0)
        if nd < 2 or valid.sum() < 40:
            R[gk] = dict(n_dates=nd, n_valid=int(valid.sum()), measurable=False, dates=dates)
        else:
            ne = int(np.ceil(nd / 2))
            F32 = np.stack([fgrid(G_map[k]) for k in ks])
            valid32 = np.all(np.isfinite(F32), axis=0)
            mean8 = np.nanmean(A8, axis=0); mean8[~valid] = np.nan
            mean32 = np.nanmean(F32, axis=0); mean32[~valid32] = np.nan
            e8 = np.nanmean(A8[:ne], axis=0); e8[~valid] = np.nan
            l8 = np.nanmean(A8[ne:], axis=0); l8[~valid] = np.nan
            rolls = np.array([F[(F.prog == gk[0]) & (F.filt == gk[1]) & (F.det == gk[2]) &
                               (F.date == d)]["roll_ref"].iloc[0] for d in dates])
            R[gk] = dict(n_dates=nd, n_valid=int(valid.sum()), measurable=True, dates=dates,
                         valid=valid, valid32=valid32, A8=A8, Gs=Gs, F32=F32,
                         mean8=mean8, mean32=mean32, early8=e8, late8=l8, rolls=rolls)
        # bright variant maps (no shuffle needed)
        A8b = np.stack([arcmin_map(fgrid(Gb_map[k])) for k in ks])
        validb = np.all(np.isfinite(A8b), axis=0)
        if nd >= 2 and validb.sum() >= 40:
            ne = int(np.ceil(nd / 2))
            mean8b = np.nanmean(A8b, axis=0); mean8b[~validb] = np.nan
            e8b = np.nanmean(A8b[:ne], axis=0); e8b[~validb] = np.nan
            l8b = np.nanmean(A8b[ne:], axis=0); l8b[~validb] = np.nan
            Rb[gk] = dict(measurable=True, mean8=mean8b, early8=e8b, late8=l8b)
        else:
            Rb[gk] = dict(measurable=False)

    # ---------- C1 shuffle null (permute G values, refit plane, identical pipeline)
    S = {}
    for gk, d in R.items():
        if not d.get("measurable"):
            continue
        nd = d["n_dates"]; ne = int(np.ceil(nd / 2))
        a8sh, rsh = [], []
        for real in range(N_SHUF):
            maps = []
            for di, k in enumerate(sorted(groups[gk], key=lambda k: k[3])):
                fidx = meta_map[k]
                rng = np.random.default_rng(SEED + 1000 * fidx + real)
                G = d["Gs"][di]
                vals = G[np.isfinite(G)]
                perm = rng.permutation(len(vals))
                Gsh = np.full_like(G, np.nan)
                Gsh[np.isfinite(G)] = vals[perm]
                maps.append(arcmin_map(fgrid(Gsh)))
            A8s = np.stack(maps)
            v = np.all(np.isfinite(A8s), axis=0)
            if v.sum() < 40:
                a8sh.append(np.nan); rsh.append(np.nan); continue
            m = np.nanmean(A8s, axis=0); m[~v] = np.nan
            a8sh.append(rms(m))
            e = np.nanmean(A8s[:ne], axis=0); e[~v] = np.nan
            l = np.nanmean(A8s[ne:], axis=0); l[~v] = np.nan
            rsh.append(pear(e, l))
        S[gk] = (np.array(a8sh), np.array(rsh))

    # ---------- per-map rows
    rows = []
    maps_store = {}
    for gk, d in sorted(R.items()):
        prog, filt, det = gk
        row = dict(prog=prog, filt=filt, det=det, n_dates=d["n_dates"], n_valid_bins=d.get("n_valid"))
        if not d.get("measurable"):
            row.update(measurable=False, verdict="UNMEASURABLE",
                       roll_spread_deg=np.nan)
            rows.append(row)
            continue
        A8 = rms(d["mean8"]) * 1e3
        A32 = rms(d["mean32"]) * 1e3
        r_split = pear(d["early8"], d["late8"])
        a8sh, rsh = S[gk]
        a8sh_med = float(np.nanmedian(a8sh)) * 1e3
        fin = rsh[np.isfinite(rsh)]
        rsh_p95 = float(np.nanpercentile(fin, 95)) if len(fin) else np.nan
        db = Rb[gk]
        if db.get("measurable"):
            A8b = rms(db["mean8"]) * 1e3
            r_split_b = pear(db["early8"], db["late8"])
        else:
            A8b, r_split_b = np.nan, np.nan
        r_rot = pear(d["mean8"], np.rot90(d["mean8"], 2))
        row.update(measurable=True,
                   roll_spread_deg=float(np.nanmax(d["rolls"]) - np.nanmin(d["rolls"])),
                   A8_1e3=A8, A32_1e3=A32, A8_shuffle_med_1e3=a8sh_med,
                   r_split=r_split, r_shuffle_p95=rsh_p95,
                   A8_bright_1e3=A8b, r_split_bright=r_split_b, r_rot=r_rot)
        g_noise = A8 > 2 * a8sh_med
        g_repro = (np.isfinite(r_split) and r_split >= 0.5 and
                   np.isfinite(rsh_p95) and r_split > rsh_p95)
        g_dil = (np.isfinite(A8b) and A8 > 0 and A8b / A8 >= 0.5 and
                 np.isfinite(r_split_b) and r_split_b >= 0.5)
        verdict = "REPRODUCIBLE-PATTERN" if (g_noise and g_repro and g_dil) else "NO-REPRODUCIBLE-PATTERN"
        row.update(gate_noise=bool(g_noise), gate_repro=bool(g_repro), gate_dilation=bool(g_dil),
                   verdict=verdict)
        rows.append(row)
        maps_store[f"{prog}_{filt}_{det}"] = d["mean8"]
    M = pd.DataFrame(rows)

    # ---------- C2 cross-detector, C3 cross-filter
    def mv(gk):
        d = R.get(gk, {})
        if d.get("measurable"):
            return d["mean8"], d["valid"]
        return None, None

    xdet_rows, xfilt_rows = [], []
    for gk, d in sorted(R.items()):
        if not d.get("measurable"):
            continue
        prog, filt, det = gk
        mi, vi = mv(gk)
        cors = []
        for detj in DET_ORDER:
            if detj == det:
                continue
            mj, vj = mv((prog, filt, detj))
            if mj is None:
                continue
            both = vi & vj
            if both.sum() >= 20:
                cors.append(pear(mi[both], mj[both]))
        r_xdet = float(np.nanmedian(cors)) if cors else np.nan
        cf = []
        for gk2 in R:
            if gk2[0] != prog or gk2[2] != det or gk2[1] == filt:
                continue
            mj, vj = mv(gk2)
            if mj is None:
                continue
            both = vi & vj
            if both.sum() >= 20:
                cf.append(pear(mi[both], mj[both]))
        r_xfilt = float(np.nanmedian(cf)) if cf else np.nan
        M.loc[(M.prog == prog) & (M.filt == filt) & (M.det == det), "r_xdet"] = r_xdet
        M.loc[(M.prog == prog) & (M.filt == filt) & (M.det == det), "r_xfilt"] = r_xfilt
        xdet_rows.append(dict(prog=prog, filt=filt, det=det, r_xdet=r_xdet, n_pairs=len(cors)))
        xfilt_rows.append(dict(prog=prog, filt=filt, det=det, r_xfilt=r_xfilt, n_pairs=len(cf)))

    def classify(r):
        if r["verdict"] != "REPRODUCIBLE-PATTERN":
            return ""
        rx = r.get("r_xdet", np.nan)
        if np.isfinite(rx) and r["r_split"] - rx >= 0.2:
            return "DETECTOR-SPECIFIC"
        if np.isfinite(rx) and rx >= r["r_split"] - 0.05:
            return "FIELD-COMMON"
        return "ORIGIN-UNRESOLVED"

    M["classification"] = M.apply(classify, axis=1)
    M["flag_symmetric"] = M.apply(
        lambda r: bool(r["verdict"] == "REPRODUCIBLE-PATTERN" and np.isfinite(r["r_rot"])
                       and r["r_rot"] >= r["r_split"]), axis=1)
    M["flag_filter_common"] = M.apply(
        lambda r: bool(r["verdict"] == "REPRODUCIBLE-PATTERN" and np.isfinite(r.get("r_xfilt", np.nan))
                       and r["r_xfilt"] >= 0.5), axis=1)

    # ---------- C6 leave-one-detector-out
    loo = []
    for prog in sorted(M.prog.unique()):
        sub = M[(M.prog == prog) & (M.verdict == "REPRODUCIBLE-PATTERN")]
        for det in DET_ORDER:
            s2 = sub[sub.det != det]
            loo.append(dict(prog=prog, left_out=det,
                            med_A8_1e3=float(s2["A8_1e3"].median()) if len(s2) else np.nan,
                            n_repro=int(len(s2))))
    LOO = pd.DataFrame(loo)

    # ---------- focal plane
    def slot_geometry(prog):
        man = pd.read_csv(f"{W}/sample.csv", dtype={"exp": str})
        mp = man[man.prog == prog].sort_values("start")
        exp0, filt0 = mp.iloc[0]["exp"], mp.iloc[0]["filt"]
        cat = pd.read_parquet(f"work/transients/cat/{prog}/{exp0}_{filt0.lower()}.parquet",
                              columns=["det", "ra", "dec"])
        med = cat.groupby("det")[["ra", "dec"]].median()
        ra0, dec0 = float(np.median(cat["ra"])), float(np.median(cat["dec"]))
        cosd = np.cos(np.radians(dec0))
        dra = (med["ra"] - ra0 + 180.0) % 360.0 - 180.0
        x = dra * cosd * 3600.0
        y = (med["dec"] - dec0) * 3600.0
        # local catalogue det is an integer 1..18; frame labels are wfiNN
        return {f"wfi{int(d):02d}": (float(x[d]), float(y[d])) for d in med.index}

    deltas = []
    for r in F.itertuples():
        k = (r.prog, r.filt, r.det, r.date)
        if k not in G_map:
            continue
        fg = fgrid(G_map[k])
        deltas.append(dict(prog=r.prog, filt=r.filt, det=r.det, date=r.date, exp=r.exp,
                           delta=float(np.nanmean(fg)) if np.isfinite(fg).any() else np.nan,
                           level_asb_njy_as2=float(r.plane_a_njy_as2) * float(r.conversion_megajanskys)))
    D = pd.DataFrame(deltas)
    D.to_csv(f"{W}/date_deltas.csv", index=False)

    fp_rows = []
    fp_store = {}
    for prog in sorted(D.prog.unique()):
        slots = slot_geometry(prog)
        for filt in sorted(D[D.prog == prog].filt.unique()):
            g = D[(D.prog == prog) & (D.filt == filt)]
            piv = g.pivot_table(index="date", columns="det", values="delta")
            piv = piv[[c for c in DET_ORDER if c in piv.columns]]
            dates = list(piv.index)
            vecs = piv.to_numpy()
            ok = np.all(np.isfinite(vecs), axis=1)
            vecs = vecs[ok]
            if len(vecs) < 2:
                continue
            cors = [pear(vecs[i], vecs[j]) for i in range(len(vecs)) for j in range(i + 1, len(vecs))]
            c_fp = float(np.nanmean(cors))
            seed = SEED + 7 * int(prog) + (int(filt[1:]) if filt.startswith("F") else 0)
            rng = np.random.default_rng(seed)
            nd, nslot = vecs.shape
            null = np.empty(N_FP_PERM)
            for t in range(N_FP_PERM):
                vp = np.empty_like(vecs)
                for i in range(nd):
                    vp[i] = vecs[i, rng.permutation(nslot)]
                cs = [pear(vp[i], vp[j]) for i in range(nd) for j in range(i + 1, nd)]
                null[t] = np.nanmean(cs)
            p99 = float(np.nanpercentile(null, 99))
            dbar = np.nanmean(vecs, axis=0)
            xs = np.array([slots[d][0] for d in piv.columns])
            ys = np.array([slots[d][1] for d in piv.columns])
            xk = (xs - xs.mean()) / 1000.0  # karcsec
            yk = (ys - ys.mean()) / 1000.0
            A = np.column_stack([np.ones(len(dbar)), xk, yk])
            coef, *_ = np.linalg.lstsq(A, dbar, rcond=None)
            resid = dbar - A @ coef
            grad_kas = float(np.hypot(coef[1], coef[2]))         # per karcsec
            grad_deg_1e3 = grad_kas * 3.6 * 1e3                  # per degree, 1e-3 units
            rms_fp = float(np.sqrt(np.mean(resid ** 2)))
            gnull = np.empty(N_FP_PERM)
            for t in range(N_FP_PERM):
                db = dbar[rng.permutation(len(dbar))]
                c2, *_ = np.linalg.lstsq(A, db, rcond=None)
                gnull[t] = float(np.hypot(c2[1], c2[2])) * 3.6 * 1e3
            fp_rows.append(dict(prog=prog, filt=filt, n_dates=len(vecs), C_fp=c_fp,
                                C_fp_null_p99=p99,
                                grad_fp_1e3_per_deg=grad_deg_1e3,
                                grad_null_p95_1e3_per_deg=float(np.nanpercentile(gnull, 95)),
                                rms_about_plane_1e3=rms_fp * 1e3,
                                fp_pattern=bool(c_fp > p99)))
            fp_store[f"{prog}_{filt}"] = dict(dbar=dbar, xs=xs, ys=ys, dates=dates)
    FP = pd.DataFrame(fp_rows)

    # ---------- outputs
    M = M.sort_values(["prog", "filt", "det"])
    M.to_csv(f"{W}/maps_summary.csv", index=False)
    FP.to_csv(f"{W}/focalplane_summary.csv", index=False)
    LOO.to_csv(f"{W}/leave_one_det_out.csv", index=False)
    pd.DataFrame(xdet_rows).to_csv(f"{W}/xdet_rows.csv", index=False)
    pd.DataFrame(xfilt_rows).to_csv(f"{W}/xfilt_rows.csv", index=False)
    sh_rows = []
    for gk, (a8sh, rsh) in S.items():
        for i in range(len(a8sh)):
            sh_rows.append(dict(prog=gk[0], filt=gk[1], det=gk[2], real=i,
                                A8_sh_1e3=a8sh[i] * 1e3 if np.isfinite(a8sh[i]) else np.nan,
                                r_sh=rsh[i]))
    pd.DataFrame(sh_rows).to_csv(f"{W}/shuffle_dists.csv", index=False)
    np.savez_compressed(f"{W}/maps_store.npz", **maps_store)
    fpflat = {}
    for k, v in fp_store.items():
        fpflat[f"{k}_dbar"] = v["dbar"]
        fpflat[f"{k}_xy"] = np.stack([v["xs"], v["ys"]])
    np.savez_compressed(f"{W}/focalplane_store.npz", **fpflat)

    lines = [f"muse_skyflat 03_analyze {pd.Timestamp.utcnow().isoformat()}",
             "grid units: data*SB (skyslope convention, RULES Amendment M1); analysis quantities fractional",
             f"frames OK non-BADQ with grids: {len(G_map)} of {len(f)} rows total",
             f"(prog,filt,det) groups: {len(R)}; measurable: {sum(1 for d in R.values() if d.get('measurable'))}",
             f"REPRODUCIBLE-PATTERN maps: {int((M.verdict == 'REPRODUCIBLE-PATTERN').sum())}",
             f"verdict counts: {M.verdict.value_counts().to_dict()}",
             f"classifications: { {k: int(v) for k, v in M.classification.value_counts().items()} }",
             f"flags: symmetric {int(M.flag_symmetric.sum())}, filter_common {int(M.flag_filter_common.sum())}",
             f"focal-plane FP-PATTERN (prog,filt): {int(FP.fp_pattern.sum()) if len(FP) else 0} of {len(FP)}"]
    open(f"{W}/controls_summary.txt", "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
