"""muse_1007skyflat 03_analyze: frozen per-(filter,detector) statistics.

Implements RULES.md exactly for program 1007 (single night, 17 pointings
x 4 co-pointed repeats; sample = 4 pointings x repeats 2,3 per filter).
Group validity: bin valid in >= ceil(2n/3) exposures; half-mean bin valid
in >=2 exposures of the half. Primary split = chronological halves =
pointing halves ([0,5] vs [11,16]); secondary repeat-split (repeat2 vs
repeat3) reported descriptively as r_repeat. C1 shuffle permutes kept G
values per frame, refits plane, reruns the identical aggregation.
Focal-plane C_fp per filter over exposures with label-permutation null;
slot geometry from frames_new det medians of the first selected
exposure. No network access."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np, pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT)
W = "work/muse_1007skyflat"
DET_ORDER = [f"wfi{d:02d}" for d in range(1, 19)]
SEED = 20261213
N_SHUF = 20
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


def need(n):
    return int(np.ceil(2 * n / 3))


def aggregate(A8s):
    """A8s: (n,8,8) per-exposure arcmin maps. Returns dict with group/full
    validity masks, mean map, half means, split r, A8 rms."""
    n = A8s.shape[0]
    cnt = np.isfinite(A8s).sum(axis=0)
    valid = cnt >= need(n)
    mean8 = np.full((8, 8), np.nan)
    if valid.any():
        mean8 = np.nanmean(A8s, axis=0)
        mean8[~valid] = np.nan
    ne = int(np.ceil(n / 2))
    halves = []
    hvalids = []
    for sl in (slice(0, ne), slice(ne, n)):
        h = A8s[sl]
        hv = np.isfinite(h).sum(axis=0) >= min(2, h.shape[0])
        hm = np.full((8, 8), np.nan)
        if hv.any():
            hm = np.nanmean(h, axis=0)
            hm[~hv] = np.nan
        halves.append(hm); hvalids.append(hv)
    both = hvalids[0] & hvalids[1] & valid
    r_split = pear(halves[0][both], halves[1][both]) if both.sum() >= 8 else np.nan
    return dict(valid=valid, mean8=mean8, early8=halves[0], late8=halves[1],
                r_split=r_split, A8=rms(mean8), n_valid=int(valid.sum()),
                n_both=int(both.sum()))


def main():
    fn = pd.read_csv(f"{W}/frames_new.csv", dtype={"exp": str})
    fn["prog"] = fn["prog"].astype(int)
    f = fn.sort_values(["filt", "det", "start", "exp"]).reset_index(drop=True)
    f["fidx"] = np.arange(len(f))
    F = f[f["status"] == "OK"].copy()
    F["badq_s"] = F["badq"].fillna("").astype(str).str.strip()
    F = F[F["badq_s"] != "BADQ"].copy()

    G_map, Gb_map, meta_map, C_map = {}, {}, {}, {}
    for r in F.itertuples():
        fl = str(r.filt).lower()
        p = f"{W}/grids/{r.exp}_{r.det}_{fl}.npz"
        if not os.path.exists(p):
            continue
        z = np.load(p)
        k = (r.filt, r.det, r.exp)
        G_map[k] = z["G"]; Gb_map[k] = z["Gb"]; C_map[k] = z["C"]
        meta_map[k] = r.fidx

    groups = {}
    for k in G_map:
        groups.setdefault((k[0], k[1]), []).append(k)
    # chronological order within group via frames table
    start_of = {(r.filt, r.det, r.exp): r.start for r in F.itertuples()}
    roll_of = {(r.filt, r.det, r.exp): r.roll_ref for r in F.itertuples()}
    repeat_of = {(r.filt, r.det, r.exp): int(r.repeat) for r in F.itertuples()}
    for gk in groups:
        groups[gk] = sorted(groups[gk], key=lambda k: (start_of.get(k, ""), k[2]))

    R, Rb = {}, {}
    for gk, ks in groups.items():
        nd = len(ks)
        A8s = np.stack([arcmin_map(fgrid(G_map[k])) for k in ks])
        agg = aggregate(A8s)
        F32 = np.stack([fgrid(G_map[k]) for k in ks])
        cnt32 = np.isfinite(F32).sum(axis=0)
        valid32 = cnt32 >= need(nd)
        mean32 = np.full((32, 32), np.nan)
        if valid32.any():
            mean32 = np.nanmean(F32, axis=0); mean32[~valid32] = np.nan
        # secondary repeat-split (descriptive): repeat2 mean vs repeat3 mean
        reps = np.array([repeat_of.get(k, -1) for k in ks])
        r_repeat = np.nan
        try:
            halves_r = []
            for rr in (2, 3):
                sel_r = np.where(reps == rr)[0]
                if len(sel_r) >= 2:
                    sub = A8s[sel_r]
                    hv = np.isfinite(sub).sum(axis=0) >= 2
                    hm = np.full((8, 8), np.nan)
                    if hv.any():
                        hm = np.nanmean(sub, axis=0); hm[~hv] = np.nan
                    halves_r.append(hm)
                else:
                    halves_r.append(None)
            if halves_r[0] is not None and halves_r[1] is not None:
                both_r = np.isfinite(halves_r[0]) & np.isfinite(halves_r[1]) & agg["valid"]
                if both_r.sum() >= 8:
                    r_repeat = pear(halves_r[0][both_r], halves_r[1][both_r])
        except Exception:
            r_repeat = np.nan
        meas = nd >= 4 and agg["n_valid"] >= 40
        R[gk] = dict(n_exp=nd, n_valid=agg["n_valid"], measurable=bool(meas), r_repeat=r_repeat,
                     ks=ks, A8s=A8s, Gs=np.stack([G_map[k] for k in ks]),
                     mean8=agg["mean8"], valid=agg["valid"], mean32=mean32,
                     valid32=valid32, r_split=agg["r_split"], A8=agg["A8"],
                     A32=rms(mean32), rolls=np.array([roll_of[k] for k in ks]),
                     early8=agg["early8"], late8=agg["late8"])
        A8b = np.stack([arcmin_map(fgrid(Gb_map[k])) for k in ks])
        aggb = aggregate(A8b)
        Rb[gk] = dict(measurable=bool(nd >= 4 and aggb["n_valid"] >= 40),
                      mean8=aggb["mean8"], r_split=aggb["r_split"], A8=aggb["A8"])

    # ---------- C1 shuffle
    S = {}
    for gk, d in R.items():
        if not d["measurable"]:
            continue
        nd = d["n_exp"]
        a8sh, rsh = [], []
        for real in range(N_SHUF):
            maps = []
            for di, k in enumerate(d["ks"]):
                rng = np.random.default_rng(SEED + 1000 * int(meta_map[k]) + real)
                G = d["Gs"][di]
                vals = G[np.isfinite(G)]
                Gsh = np.full_like(G, np.nan)
                Gsh[np.isfinite(G)] = vals[rng.permutation(len(vals))]
                maps.append(arcmin_map(fgrid(Gsh)))
            agg = aggregate(np.stack(maps))
            a8sh.append(agg["A8"] if agg["n_valid"] >= 40 else np.nan)
            rsh.append(agg["r_split"])
        S[gk] = (np.array(a8sh, dtype=float), np.array(rsh, dtype=float))

    rows = []
    maps_store = {}
    for gk, d in sorted(R.items()):
        filt, det = gk
        row = dict(prog=1007, filt=filt, det=det, n_exp=d["n_exp"], n_dates_exp=d["n_exp"],
                   n_valid_bins=d["n_valid"], r_repeat=d.get("r_repeat", np.nan))
        if not d["measurable"]:
            row.update(measurable=False, verdict="UNMEASURABLE",
                       roll_spread_deg=float(np.nanmax(d["rolls"]) - np.nanmin(d["rolls"])) if len(d["rolls"]) else np.nan)
            rows.append(row)
            continue
        A8 = d["A8"] * 1e3; A32 = d["A32"] * 1e3; r_split = d["r_split"]
        a8sh, rsh = S[gk]
        a8sh_med = float(np.nanmedian(a8sh)) * 1e3
        fin = rsh[np.isfinite(rsh)]
        rsh_p95 = float(np.nanpercentile(fin, 95)) if len(fin) else np.nan
        db = Rb[gk]
        A8b = db["A8"] * 1e3 if db["measurable"] else np.nan
        r_split_b = db["r_split"] if db["measurable"] else np.nan
        r_rot = pear(d["mean8"], np.rot90(d["mean8"], 2))
        g_noise = A8 > 2 * a8sh_med
        g_repro = bool(np.isfinite(r_split) and r_split >= 0.5 and np.isfinite(rsh_p95) and r_split > rsh_p95)
        g_dil = bool(np.isfinite(A8b) and A8 > 0 and A8b / A8 >= 0.5 and np.isfinite(r_split_b) and r_split_b >= 0.5)
        verdict = "REPRODUCIBLE-PATTERN" if (g_noise and g_repro and g_dil) else "NO-REPRODUCIBLE-PATTERN"
        row.update(measurable=True,
                   roll_spread_deg=float(np.nanmax(d["rolls"]) - np.nanmin(d["rolls"])),
                   A8_1e3=A8, A32_1e3=A32, A8_shuffle_med_1e3=a8sh_med,
                   r_split=r_split, r_shuffle_p95=rsh_p95,
                   A8_bright_1e3=A8b, r_split_bright=r_split_b, r_rot=r_rot,
                   gate_noise=bool(g_noise), gate_repro=g_repro, gate_dilation=g_dil,
                   verdict=verdict)
        rows.append(row)
        maps_store[f"{filt}_{det}"] = d["mean8"]
    M = pd.DataFrame(rows)

    def mv(gk):
        d = R.get(gk, {})
        if d.get("measurable"):
            return d["mean8"], d["valid"]
        return None, None

    xdet_rows, xfilt_rows = [], []
    for gk, d in sorted(R.items()):
        if not d["measurable"]:
            continue
        filt, det = gk
        mi, vi = mv(gk)
        cors = []
        for detj in DET_ORDER:
            if detj == det:
                continue
            mj, vj = mv((filt, detj))
            if mj is None:
                continue
            both = vi & vj
            if both.sum() >= 20:
                cors.append(pear(mi[both], mj[both]))
        r_xdet = float(np.nanmedian(cors)) if cors else np.nan
        cf = []
        for gk2 in R:
            if gk2[1] != det or gk2[0] == filt:
                continue
            mj, vj = mv(gk2)
            if mj is None:
                continue
            both = vi & vj
            if both.sum() >= 20:
                cf.append(pear(mi[both], mj[both]))
        r_xfilt = float(np.nanmedian(cf)) if cf else np.nan
        M.loc[(M.filt == filt) & (M.det == det), "r_xdet"] = r_xdet
        M.loc[(M.filt == filt) & (M.det == det), "r_xfilt"] = r_xfilt
        xdet_rows.append(dict(filt=filt, det=det, r_xdet=r_xdet, n_pairs=len(cors)))
        xfilt_rows.append(dict(filt=filt, det=det, r_xfilt=r_xfilt, n_pairs=len(cf)))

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
        lambda r: bool(r["verdict"] == "REPRODUCIBLE-PATTERN" and np.isfinite(r["r_rot"]) and r["r_rot"] >= r["r_split"]), axis=1)
    M["flag_filter_common"] = M.apply(
        lambda r: bool(r["verdict"] == "REPRODUCIBLE-PATTERN" and np.isfinite(r.get("r_xfilt", np.nan)) and r["r_xfilt"] >= 0.5), axis=1)

    loo = []
    for filt in sorted(M.filt.unique()):
        sub = M[(M.filt == filt) & (M.verdict == "REPRODUCIBLE-PATTERN")]
        for det in DET_ORDER:
            s2 = sub[sub.det != det]
            loo.append(dict(filt=filt, left_out=det,
                            med_A8_1e3=float(s2["A8_1e3"].median()) if len(s2) else np.nan,
                            n_repro=int(len(s2))))
    LOO = pd.DataFrame(loo)

    # ---------- focal plane
    # Amendment F1: delta = fractional plane-intercept level offset vs
    # the exposure median over detectors (mean-of-residuals is identically
    # ~0 for an intercept plane fit and is NOT used).
    F = F.copy()
    F["level_asb"] = F["plane_a_njy_as2"].astype(float) * F["conversion_megajanskys"].astype(float)
    _med = F.groupby("exp")["level_asb"].transform("median")
    F["delta_level"] = F["level_asb"] / _med - 1.0
    deltas = []
    for r in F.itertuples():
        k = (r.filt, r.det, r.exp)
        if k not in G_map:
            continue
        deltas.append(dict(filt=r.filt, det=r.det, exp=r.exp, start=r.start,
                           delta=float(r.delta_level) if np.isfinite(r.delta_level) else np.nan))
    D = pd.DataFrame(deltas)
    D.to_csv(f"{W}/exp_deltas.csv", index=False)

    # slot geometry from first selected exposure overall (frames_new det medians)
    man = pd.read_csv(f"{W}/sample.csv", dtype={"exp": str}).sort_values("start")
    exp0 = str(man.iloc[0]["exp"])
    slot_rows = F[F.exp == exp0]
    slots = {r.det: (float(r.det_ra_med), float(r.det_dec_med)) for r in slot_rows.itertuples()
             if np.isfinite(r.det_ra_med) and np.isfinite(r.det_dec_med)}
    fp_rows = []
    fp_store = {}
    for filt in sorted(D.filt.unique()):
        g = D[D.filt == filt]
        piv = g.pivot_table(index="exp", columns="det", values="delta")
        piv = piv[[c for c in DET_ORDER if c in piv.columns]]
        vecs = piv.to_numpy(dtype=float)
        vecs = vecs[np.all(np.isfinite(vecs), axis=1)]
        if len(vecs) < 2 or vecs.shape[1] < 10:
            continue
        cors = [pear(vecs[i], vecs[j]) for i in range(len(vecs)) for j in range(i + 1, len(vecs))]
        c_fp = float(np.nanmean(cors))
        seed = SEED + (int(filt[1:]) if filt.startswith("F") else 0)
        rng = np.random.default_rng(seed)
        nd_, nslot = vecs.shape
        null = np.empty(N_FP_PERM)
        for t in range(N_FP_PERM):
            vp = np.empty_like(vecs)
            for i in range(nd_):
                vp[i] = vecs[i, rng.permutation(nslot)]
            cs = [pear(vp[i], vp[j]) for i in range(nd_) for j in range(i + 1, nd_)]
            null[t] = np.nanmean(cs)
        p99 = float(np.nanpercentile(null, 99))
        dbar = np.nanmean(vecs, axis=0)
        dets_used = list(piv.columns)
        if all(dt in slots for dt in dets_used):
            ra0 = float(np.median([slots[dt][0] for dt in dets_used]))
            dec0 = float(np.median([slots[dt][1] for dt in dets_used]))
            xs = np.array([((slots[dt][0] - ra0 + 180) % 360 - 180) * np.cos(np.radians(dec0)) * 3600 for dt in dets_used])
            ys = np.array([(slots[dt][1] - dec0) * 3600 for dt in dets_used])
            xk = (xs - xs.mean()) / 1000.0; yk = (ys - ys.mean()) / 1000.0
            A = np.column_stack([np.ones(len(dbar)), xk, yk])
            coef, *_ = np.linalg.lstsq(A, dbar, rcond=None)
            resid = dbar - A @ coef
            grad_deg = float(np.hypot(coef[1], coef[2])) * 3.6 * 1e3
            rms_fp = float(np.sqrt(np.mean(resid ** 2))) * 1e3
            xs_out, ys_out = xs, ys
        else:
            grad_deg = np.nan; rms_fp = float(np.sqrt(np.nanmean(dbar ** 2))) * 1e3
            xs_out = np.arange(len(dbar), dtype=float); ys_out = np.zeros(len(dbar))
        fp_rows.append(dict(filt=filt, n_exp=len(vecs), C_fp=c_fp, C_fp_null_p99=p99,
                            grad_fp_1e3_per_deg=grad_deg, rms_dbar_1e3=rms_fp,
                            fp_pattern=bool(c_fp > p99)))
        fp_store[f"{filt}_dbar"] = dbar
        fp_store[f"{filt}_xy"] = np.stack([xs_out, ys_out])
        fp_store[f"{filt}_dets"] = np.array(dets_used)
    FP = pd.DataFrame(fp_rows)

    # coverage / usable summary (crowded-field stated limit)
    cov = F[["frac_usable0", "nblocks", "ncat"]].describe().to_string() if len(F) else "no frames"

    M = M.sort_values(["filt", "det"])
    M.to_csv(f"{W}/maps_summary.csv", index=False)
    FP.to_csv(f"{W}/focalplane_summary.csv", index=False)
    LOO.to_csv(f"{W}/leave_one_det_out.csv", index=False)
    pd.DataFrame(xdet_rows).to_csv(f"{W}/xdet_rows.csv", index=False)
    pd.DataFrame(xfilt_rows).to_csv(f"{W}/xfilt_rows.csv", index=False)
    sh_rows = []
    for gk, (a8sh, rsh) in S.items():
        for i in range(len(a8sh)):
            sh_rows.append(dict(filt=gk[0], det=gk[1], real=i,
                                A8_sh_1e3=a8sh[i] * 1e3 if np.isfinite(a8sh[i]) else np.nan, r_sh=rsh[i]))
    pd.DataFrame(sh_rows).to_csv(f"{W}/shuffle_dists.csv", index=False)
    np.savez_compressed(f"{W}/maps_store.npz", **maps_store)
    np.savez_compressed(f"{W}/focalplane_store.npz", **fp_store)

    lines = [f"muse_1007skyflat 03_analyze {pd.Timestamp.utcnow().isoformat()}",
             "analysis quantities fractional (per-frame plane removed)",
             f"frames OK non-BADQ with grids: {len(G_map)} rows total frames: {len(f)}",
             f"(filt,det) groups: {len(R)}; measurable: {sum(1 for d in R.values() if d['measurable'])}",
             f"REPRODUCIBLE-PATTERN maps: {int((M.verdict == 'REPRODUCIBLE-PATTERN').sum())}",
             f"verdict counts: {M.verdict.value_counts().to_dict()}",
             f"classifications: {dict(M.classification.value_counts())}",
             f"flags: symmetric {int(M.flag_symmetric.sum())}, filter_common {int(M.flag_filter_common.sum())}",
             f"focal-plane FP-PATTERN (filt): {int(FP.fp_pattern.sum()) if len(FP) else 0} of {len(FP)}",
             "coverage (frac_usable0/nblocks/ncat over OK non-BADQ frames):",
             cov]
    open(f"{W}/controls_summary.txt", "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
