import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import sys, json, numpy as np, pandas as pd
from scipy.spatial import cKDTree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
W = os.path.join(ROOT, "work", "muse_eclipticpersistence") + "/"
rng = np.random.default_rng(20261213)
M = pd.read_csv(W+"measurements.csv", dtype={"prog": str})
T = pd.read_csv(W+"targets.csv", dtype={"prog": str}); T["target_row"] = np.arange(len(T))
# per-target lag-1 shifted mean (paired-difference estimator, frozen)
sh = M[(M.lag == 1) & (M["shift"] != "centre")].groupby("target_row").agg(
    shiftmean=("flux02", "mean"),
    shifterr=("err02", lambda s: float(np.sqrt(np.sum(np.asarray(s, float)**2))/2.0)))
D = M.merge(T, on=["target_row", "prog", "filt", "det"], suffixes=("", "_t"), how="left")
assert D.kron.notna().all(), "merge failed"
D = D.join(sh, on="target_row")
D["flux_corr"] = D.flux02 - D.shiftmean
D["err_corr"] = np.sqrt(D.err02**2 + D.shifterr**2)
D["R"] = D.flux_corr / D.kron
def clean(d, lag):
    base = (d.ndq == 0) & (d.edge == 0) & np.isfinite(d.flux02) & np.isfinite(d.err02) & np.isfinite(d.shiftmean)
    if lag == 1: return base & (~d.contam1.astype(bool))
    if lag == 2: return base & (~d.contam_mid1.astype(bool))
    return base & (~d.contam_mid2.astype(bool))
def meddesc(x):
    x = np.asarray(x, float); x = x[np.isfinite(x)]
    if len(x) == 0: return dict(n=0, med=np.nan, p16=np.nan, p84=np.nan)
    return dict(n=int(len(x)), med=float(np.median(x)), p16=float(np.percentile(x, 16)), p84=float(np.percentile(x, 84)))

# ---- lag-1 paired table J + symmetric-clean distances ----
L1 = M[M.lag == 1]
c = L1[L1["shift"] == "centre"].set_index("target_row")
a = L1[L1["shift"] == "shiftA"].set_index("target_row"); b = L1[L1["shift"] == "shiftB"].set_index("target_row")
J = pd.DataFrame(dict(centre=c.flux02.values, centre_err=c.err02.values,
                      shiftA=a.flux02.reindex(c.index).values, shiftB=b.flux02.reindex(c.index).values,
                      cx=c.x.values, cy=c.y.values,
                      ax=a.x.reindex(c.index).values, ay=a.y.reindex(c.index).values,
                      bx=b.x.reindex(c.index).values, by=b.y.reindex(c.index).values,
                      ndq=c.ndq.values, edge=c.edge.values), index=c.index)
J["shiftmean"] = (J.shiftA + J.shiftB)/2; J["diff"] = J.centre - J.shiftmean
J = J.join(T.set_index("target_row")[["sample", "item_id", "prog", "filt", "det", "sat", "ab", "ab_bin", "kron",
                                      "contam1", "succ1_exp", "succ1_filt"]])
def mindists(sub):
    out_c = np.full(len(sub), np.nan); out_a = np.full(len(sub), np.nan); out_b = np.full(len(sub), np.nan)
    for (prog, exp, filt), idx in sub.groupby(["prog", "succ1_exp", "succ1_filt"]).groups.items():
        for det, gidx in sub.loc[idx].groupby("det").groups.items():
            f = f"{W}catxy/{prog}_{exp}_{filt}_wfi{int(det):02d}.npy"
            if not os.path.exists(f): continue
            tr = cKDTree(np.load(f)); g = sub.loc[gidx]
            pos = sub.index.get_indexer(gidx)
            out_c[pos] = tr.query(np.c_[g.cx, g.cy])[0]
            out_a[pos] = tr.query(np.c_[g.ax, g.ay])[0]
            out_b[pos] = tr.query(np.c_[g.bx, g.by])[0]
    return out_c, out_a, out_b
dc, da, db = mindists(J); J["dc"] = dc; J["da"] = da; J["db"] = db
J["symclean"] = (J.dc > 3) & (J.da > 3) & (J.db > 3)
J.to_csv(W+"lag1_paired.csv", index=False)

def boot(vals_c, vals_s, nrep=400):
    n = len(vals_c)
    if n < 10: return np.nan
    stats = []
    for _ in range(nrep):
        ii = rng.integers(0, n, n)
        stats.append(np.median(vals_c[ii]) - np.median(vals_s[ii]))
    return float(np.std(stats))
def bracket(g):
    g = g[(g.ndq == 0) & (g.edge == 0) & np.isfinite(g.centre) & np.isfinite(g.shiftmean)]
    if len(g) == 0: return dict(n=0)
    dom = float(g.centre.median() - g.shiftmean.median()); se = boot(g.centre.to_numpy(), g.shiftmean.to_numpy())
    return dict(n=int(len(g)), centre_med=float(g.centre.median()), shift_med=float(g.shiftmean.median()),
                diff_of_medians=dom, se_dom=se, paired_diff_med=float(g["diff"].median()))

lines = []; S = {}
def emit(s=""): lines.append(s); print(s)
emit(f"# Ecliptic persistence fits (programs 1020/1083) targets={len(T)} measurements={len(M)}")
emit("Headline per group: bracket = diff-of-medians (bootstrap SE) and median paired difference F_corr; detection gate frozen in RULES.md.")
bracket_rows = {}
for samp in ("S120", "S294", "S307", "S307Q"):
    emit(f"\n### bracket_{samp}_lag1_clean")
    emit("sample sat ab_bin n centre_med shift_med DOM se_DOM paired_med sym_n sym_DOM DETECTION")
    for sat in (True, False):
        for binn in ["<15", "15-16", "16-17", "17-18", "18-19", "19-20", "20-21"]:
            g = J[(J["sample"] == samp) & (J.sat == sat) & (J.ab_bin == binn)]
            g = g[~g.contam1.astype(bool)]
            r = bracket(g); rs = bracket(g[g.symclean])
            det_flag = bool(r.get("diff_of_medians", -1) > 0 and r.get("paired_diff_med", -1) > 0
                            and r.get("diff_of_medians", 0) > 2*(r.get("se_dom") or np.inf)
                            and rs.get("diff_of_medians", -1) > 0)
            r["sym_n"] = rs.get("n", 0); r["sym_diff_of_medians"] = rs.get("diff_of_medians", np.nan); r["detection"] = det_flag
            bracket_rows[f"{samp}|{sat}|{binn}"] = r
            if r["n"]:
                emit(f"{samp} {sat} {binn} {r['n']} {r['centre_med']:.1f} {r['shift_med']:.1f} {r['diff_of_medians']:.1f} {r['se_dom']:.1f} {r['paired_diff_med']:.1f} {r['sym_n']} {r['sym_diff_of_medians']:.1f} {det_flag}")
            else:
                emit(f"{samp} {sat} {binn} 0")
S["bracket"] = bracket_rows

# decay for detected groups only (frozen)
decay = {}
det_groups = [k for k, v in bracket_rows.items() if v.get("detection")]
emit(f"\ndetected groups: {det_groups}")
for k in det_groups:
    samp, sat_s, binn = k.split("|"); sat = sat_s == "True"
    gidx = J[(J["sample"] == samp) & (J.sat == sat) & (J.ab_bin == binn) & (~J.contam1.astype(bool))].index
    shiftmed = float(J.loc[gidx, "shiftmean"].median())
    row = {}
    for lag in (1, 2, 3):
        d = D[(D["shift"] == "centre") & (D.lag == lag) & (D["sample"] == samp) & (D.sat == sat) & (D.ab_bin == binn)]
        d = d[clean(d, lag)]
        med = float(d.flux02.median()) if len(d) else np.nan
        row[f"lag{lag}_centre_med"] = med; row[f"lag{lag}_DOM"] = med - shiftmed; row[f"lag{lag}_n"] = int(len(d))
    if row.get("lag1_DOM") not in (None, 0) and np.isfinite(row.get("lag1_DOM", np.nan)):
        row["ratio2"] = row.get("lag2_DOM", np.nan)/row["lag1_DOM"] if np.isfinite(row.get("lag2_DOM", np.nan)) else np.nan
        row["ratio3"] = row.get("lag3_DOM", np.nan)/row["lag1_DOM"] if np.isfinite(row.get("lag3_DOM", np.nan)) else np.nan
    decay[k] = row; emit(f"decay {k}: {row}")
S["decay_detected"] = decay

# raw centre medians by lag for saturated AB<19 per sample (diagnostic table, not a decay claim unless detected)
emit("\n### raw_centre_medians_by_lag_saturated_ABlt19_by_sample")
rawlag = {}
for samp in ("S120", "S294", "S307", "S307Q"):
    row = {}
    for lag in (1, 2, 3):
        d = D[(D["sample"] == samp) & (D["shift"] == "centre") & (D.lag == lag) & (D.sat) & (D.ab < 19)]
        d = d[clean(d, lag)]
        f = meddesc(d.flux02); row[f"lag{lag}"] = f
        emit(f"{samp} lag{lag} n={f['n']} centre_med={f['med']:.1f} p16={f['p16']:.1f} p84={f['p84']:.1f}")
    rawlag[samp] = row
S["raw_centre_by_lag_sat19"] = rawlag

# per-detector and per-filter, saturated AB<19, per sample
for samp in ("S120", "S294", "S307", "S307Q"):
    emit(f"\n### per_detector_{samp}_satABlt19")
    pd_rows = {}
    for det in range(1, 19):
        g = J[(J["sample"] == samp) & (J.sat) & (J.ab < 19) & (J.det == det) & (~J.contam1.astype(bool))]
        r = bracket(g); pd_rows[str(det)] = r
        emit(f"wfi{det:02d} n={r.get('n',0)} DOM={r.get('diff_of_medians', float('nan')):.1f} se={r.get('se_dom', float('nan')):.1f} paired={r.get('paired_diff_med', float('nan')):.1f} centre={r.get('centre_med', float('nan')):.1f}")
    S[f"per_detector_{samp}_sat19"] = pd_rows
    emit(f"\n### per_filter_{samp}_satABlt19")
    pf_rows = {}
    for filt in sorted(T[T["sample"] == samp].filt.unique()):
        g = J[(J["sample"] == samp) & (J.sat) & (J.ab < 19) & (J.filt == filt) & (~J.contam1.astype(bool))]
        r = bracket(g); pf_rows[str(filt)] = r
        emit(f"{filt} n={r.get('n',0)} DOM={r.get('diff_of_medians', float('nan')):.1f} se={r.get('se_dom', float('nan')):.1f} paired={r.get('paired_diff_med', float('nan')):.1f} centre={r.get('centre_med', float('nan')):.1f}")
    S[f"per_filter_{samp}_sat19"] = pf_rows

# shifted controls raw (lag1) per sample
emit("\n### shifted_controls_lag1_raw_by_sample")
sh_rows = {}
for samp in ("S120", "S294", "S307", "S307Q"):
    for shname in ("shiftA", "shiftB"):
        d = D[(D["sample"] == samp) & (D["shift"] == shname) & (D.lag == 1)]; d = d[d.ndq == 0]
        f = meddesc(d.flux02); sh_rows[f"{samp}|{shname}"] = f
        emit(f"{samp} {shname} n={f['n']} median={f['med']:.1f} p16={f['p16']:.1f} p84={f['p84']:.1f}")
S["shifted"] = sh_rows

# positive control per sample
def poscontrol(samp):
    d1 = D[(D["sample"] == samp) & (D["shift"] == "centre") & (D.lag == 1)].copy()
    pos = d1[(d1.succ1_dist < 1.5) & (d1.succ1_aper04 > 5*d1.succ1_aper04_err) & (d1.succ1_aper04 < 0.005*d1.kron)
             & (~d1.contam1.astype(bool)) & (d1.ndq == 0) & np.isfinite(d1.flux_corr)]
    rec = (pos.flux_corr > 3*pos.err_corr)
    ratio = pos.flux_corr / pos.succ1_aper02
    return dict(n=int(len(pos)), n_rec=int(rec.sum()), frac=float(rec.mean()) if len(pos) else np.nan,
                med_ratio=float(np.nanmedian(ratio)) if len(pos) else np.nan)
emit("\n### positive_control_catalogue_detected_by_sample")
S["poscontrol"] = {}
for samp in ("S120", "S294", "S307", "S307Q"):
    pc = poscontrol(samp); S["poscontrol"][samp] = pc
    emit(f"{samp} n={pc['n']} recovered>3sigma {pc['n_rec']} frac={pc['frac']:.3f} median corr/succ_aper02={pc['med_ratio']:.3f}")

# planted
emit("\n### planted_proof")
pf = W+"planted_proof.csv"
if os.path.exists(pf):
    P = pd.read_csv(pf); rr = P.measured_nJy/P.expected_nJy
    S["planted"] = dict(n=int(len(P)), med_ratio=float(np.median(rr)), p16=float(np.percentile(rr, 16)), p84=float(np.percentile(rr, 84)))
    emit(f"planted n={len(P)} median={S['planted']['med_ratio']:.3f} p16={S['planted']['p16']:.3f} p84={S['planted']['p84']:.3f}")
else:
    S["planted"] = dict(n=0); emit("planted proof missing")

# outliers: part-1 gates on F_corr, then centre symmetric-clean (dc>3) per frozen rules
d1 = D[(D["shift"] == "centre") & (D.lag == 1)].copy()
out = []
group_medR = {}
for (samp, sat, b), g in d1.groupby([d1["sample"], d1.sat, d1.ab_bin]):
    gc = g[clean(g, 1)]
    if len(gc) < 50: continue
    medR = float(np.median(gc.R)); group_medR[f"{samp}|{sat}|{b}"] = medR
    if not np.isfinite(medR) or medR == 0: continue
    sel = gc[(gc.flux_corr > 5*gc.err_corr) & (gc.R > 8*medR)]
    for r in sel.itertuples():
        out.append(dict(target_row=int(r.target_row), sample=r.sample, item_id=r.item_id, prog=str(r.prog), filt=r.filt,
                        det=int(r.det), x=float(r.x), y=float(r.y), kron=float(r.kron), ab=float(r.ab), sat=bool(r.sat),
                        flux_corr=float(r.flux_corr), err_corr=float(r.err_corr), R=float(r.R),
                        group_median_R=medR, ratio_to_median=float(r.R/medR),
                        succ1_ra=float(r.succ1_ra), succ1_dec=float(r.succ1_dec), succ1_dist=float(r.succ1_dist),
                        succ1_aper04=float(r.succ1_aper04)))
O = pd.DataFrame(out)
O.to_csv(W+"outliers_prelim.csv", index=False)
emit(f"\noutliers part-1 gates: {len(O)}")
if len(O):
    JJ = J.reset_index().rename(columns={"index": "target_row"})
    mrg = O.merge(JJ[["target_row", "dc", "da", "db", "symclean"]], on="target_row", how="left")
    keep = mrg[(mrg.dc > 3)]
    keep.to_csv(W+"outliers_amended.csv", index=False)
    S["outliers_part1"] = int(len(O)); S["outliers_amended"] = int(len(keep))
    emit(f"outliers after centre dc>3: {len(keep)}")
else:
    pd.DataFrame(columns=list(O.columns) if len(O) else []).to_csv(W+"outliers_amended.csv", index=False)
    S["outliers_part1"] = 0; S["outliers_amended"] = 0

quads = pd.read_csv(W+"quads.csv", dtype={"prog": str})
S["quads"] = quads.to_dict("records")
S["counts"] = dict(n_targets=int(len(T)), n_measurements=int(len(M)),
                   by_sample={str(k): int(v) for k, v in T["sample"].value_counts().items()})
emit(f"\ncounts {S['counts']}")
open(W+"tables.txt", "w").write("\n".join(lines) + "\n")
json.dump(S, open(W+"summary.json", "w"), indent=1, default=float)
print("WROTE tables.txt summary.json")
