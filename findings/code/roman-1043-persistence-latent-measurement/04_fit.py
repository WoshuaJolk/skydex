import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[v] = "1"
"""Bracket fits (frozen RULES.md): diff-of-medians and paired-difference
estimators with bootstrap errors, symmetric-clean subset, detection gate,
per-detector/per-pair/per-filter splits, positive control, shifted controls,
and the frozen outlier gates. Also writes inventory_tables.txt (astrometry
diagnostics) and lag1_paired.csv/outliers_amended.csv for 05_outliers.py."""
import sys, json, warnings
warnings.simplefilter("ignore")
import numpy as np, pandas as pd
from scipy.spatial import cKDTree
ROOT = "the project root"; W = ROOT + "/work/muse_1043persistence/"
rng = np.random.default_rng(20261213)
M = pd.read_csv(W + "measurements.csv", dtype={"pair_id": str, "succ_exp": str})
T = pd.read_csv(W + "targets.csv", dtype={"pair_id": str, "succ1_exp": str, "succ2_exp": str})
T["target_row"] = np.arange(len(T))
for c in ("sat", "contam1", "contam_mid1", "contam2"):
    if T[c].dtype != bool:
        T[c] = T[c].astype(str).str.lower().isin(["true", "1", "1.0"])
D = M.merge(T, on=["target_row", "pair_id", "det"], suffixes=("", "_t"))

def piv(lag, pos):
    g = D[(D["lag"] == lag) & (D["pos"] == pos)].set_index("target_row")
    return g

c1 = piv(1, "centre"); sA = piv(1, "shiftA"); sB = piv(1, "shiftB"); c2 = piv(2, "centre")
rows = []
for tid in T["target_row"].values:
    if tid not in c1.index: continue
    r = T.loc[T.target_row == tid].iloc[0]
    a = c1.loc[tid]; sa = sA.loc[tid] if tid in sA.index else None; sb = sB.loc[tid] if tid in sB.index else None
    if sa is None or sb is None: continue
    S = 0.5 * (float(sa["flux02"]) + float(sb["flux02"]))
    Serr = 0.5 * float(np.hypot(float(sa["err02"]), float(sb["err02"])))
    pdflux = float(a["flux02"]) - S
    pderr = float(np.hypot(float(a["err02"]), Serr))
    rec = dict(target_row=int(tid), samp=r["samp"], pair_id=r["pair_id"], epoch_block=r["epoch_block"], det=int(r["det"]),
               pred_exp=r["pred_exp"], pred_filt=r["pred_filt"], succ1_exp=r["succ1_exp"], succ1_filt=r["succ1_filt"],
               succ2_exp=r["succ2_exp"], ab=float(r["ab"]), ab_bin=r["ab_bin"], sat=bool(r["sat"]),
               psf_flux=float(r["psf_flux"]), x=float(r["x"]), y=float(r["y"]), ra=float(r["ra"]), dec=float(r["dec"]),
               contam1=bool(r["contam1"]), contam_mid1=bool(r["contam_mid1"]), contam2=bool(r["contam2"]),
               disp_px=float(r["disp_px"]) if np.isfinite(r["disp_px"]) else np.nan,
               succ1_dist=float(r["succ1_dist"]), succ1_aper02=float(r["succ1_aper02"]), succ1_aper02_err=float(r["succ1_aper02_err"]),
               centre02=float(a["flux02"]), centre02_err=float(a["err02"]), centre04=float(a["flux04"]),
               shiftA02=float(sa["flux02"]), shiftB02=float(sb["flux02"]), shiftmean02=S, shiftmean_err=Serr,
               pdflux02=pdflux, pderr02=pderr, ndq_centre=int(a["ndq"]), edge=int(a["edge"]),
               R1=pdflux / float(r["psf_flux"]) if float(r["psf_flux"]) > 0 else np.nan)
    if tid in c2.index:
        b = c2.loc[tid]
        rec.update(centre2_02=float(b["flux02"]), centre2_02_err=float(b["err02"]), ndq2_centre=int(b["ndq"]))
    else:
        rec.update(centre2_02=np.nan, centre2_02_err=np.nan, ndq2_centre=-1)
    rows.append(rec)
L = pd.DataFrame(rows)
# symmetric-clean flag from cached successor catalogue positions
def symflag(row):
    f = f"{W}catxy/{row.succ1_exp}_{row.succ1_filt}_wfi{int(row.det):02d}.npy"
    if not os.path.exists(f): return False
    xy = np.load(f).astype(float)
    if len(xy) == 0: return False
    key = (row.succ1_exp, row.succ1_filt, int(row.det))
    if key not in symflag.cache: symflag.cache[key] = cKDTree(xy)
    tr = symflag.cache[key]
    for (px, py) in [(row.x, row.y), (row.x + 37, row.y - 29), (row.x - 29, row.y + 41)]:
        if tr.query([px, py], k=1)[0] <= 3.0: return False
    return True
symflag.cache = {}
L["symclean"] = [symflag(r) for r in L.itertuples()]
L["disp_ok"] = L["disp_px"].isna() | (L["disp_px"] >= 20)
L["clean1"] = (~L["contam1"]) & (L["ndq_centre"] == 0) & (L["edge"] == 0) & np.isfinite(L["centre02"]) & np.isfinite(L["pdflux02"]) & L["disp_ok"]
L["clean2"] = (~L["contam_mid1"]) & (~L["contam2"]) & (L["ndq2_centre"] == 0) & np.isfinite(L["centre2_02"]) & L["disp_ok"]
L.to_csv(W + "lag1_paired.csv", index=False)

def boot_dom(centre, S, nboot=400):
    centre = np.asarray(centre, float); S = np.asarray(S, float)
    n = len(centre); vals = []
    for _ in range(nboot):
        idx = rng.integers(0, n, n)
        vals.append(np.median(centre[idx]) - np.median(S[idx]))
    return float(np.std(vals))

def bracket(df):
    """df clean lag1 rows -> dict"""
    c = df["centre02"].to_numpy(); S = df["shiftmean02"].to_numpy()
    dom = float(np.median(c) - np.median(S)); pdm = float(np.median(c - S))
    se = boot_dom(c, S) if len(df) >= 5 else np.nan
    sym = df[df["symclean"]]
    if len(sym):
        dom_sym = float(np.median(sym["centre02"]) - np.median(sym["shiftmean02"])); nsym = int(len(sym))
    else:
        dom_sym = np.nan; nsym = 0
    det = bool((len(df) >= 30) and (dom > 0) and (pdm > 0) and np.isfinite(se) and (dom > 2 * se) and (dom_sym > 0))
    return dict(n=int(len(df)), centre_med=float(np.median(c)), shift_med=float(np.median(S)),
                diff_of_medians=dom, se_dom=se, paired_diff_med=pdm,
                sym_diff_of_medians=dom_sym, sym_n=nsym, detected=det)

summary = {"bracket": {}, "counts": {}, "per_detector_A": {}, "per_pair_A": {}, "per_filter_B": {}, "decay_A": {}}
clean = L[L["clean1"]]
summary["counts"] = dict(n_targets=int(len(T)), n_lag1_rows=int(len(L)), n_clean1=int(len(clean)),
                         n_A=int((T.samp == "A").sum()), n_B=int((T.samp == "B").sum()))
lines = []
lines.append("Program 1043 persistence bracket tables (frozen RULES.md; clipped-mean sky; psf_flux/aper02 estimators)")
lines.append(f"targets={len(T)} lag1 rows={len(L)} clean1={len(clean)}  (A targets={int((T.samp=='A').sum())}, B targets={int((T.samp=='B').sum())})")
pairs = pd.read_csv(W + "pairs.csv", dtype={"pair_id": str})
lines.append("\n### pairs (elapsed times)")
lines.append(pairs.to_string(index=False))
lines.append("\n### Lag-1 brackets by (sample x saturation x AB bin), clean rows")
lines.append("key | n | centre_med | shift_med | DOM | SE_DOM | PDmed | DOM_sym(n_sym) | detected")
for samp in ("A", "B"):
    for sat in (True, False):
        for b in ["<15", "15-16", "16-17", "17-18", "18-19", "19-20", "20-21"]:
            g = clean[(clean.samp == samp) & (clean.sat == sat) & (clean.ab_bin == b)]
            if len(g) == 0: continue
            br = bracket(g); key = f"{samp}|{sat}|{b}"; summary["bracket"][key] = br
            lines.append(f"{key} | n={br['n']} | {br['centre_med']:.1f} | {br['shift_med']:.1f} | DOM={br['diff_of_medians']:.1f} | SE={br['se_dom']:.1f} | PD={br['paired_diff_med']:.1f} | DOMsym={br['sym_diff_of_medians']:.1f} (n={br['sym_n']}) | det={br['detected']}")
            print(key, br, flush=True)
lines.append("\n### Sample A decay (centre medians by lag, clean rows; lag-1 shift median subtracted in ratio only for detected groups)")
for sat in (True, False):
    for b in ["<15", "15-16", "16-17", "17-18", "18-19"]:
        g1 = clean[(clean.samp == "A") & (clean.sat == sat) & (clean.ab_bin == b)]
        g2 = L[(L.samp == "A") & (L.sat == sat) & (L.ab_bin == b) & (L.clean2)]
        if len(g1) == 0 or len(g2) == 0: continue
        br = summary["bracket"].get(f"A|{sat}|{b}", {})
        sh = br.get("shift_med", np.nan)
        lm1 = float(g1.centre02.median()); lm2 = float(g2.centre2_02.median())
        ratio = float((lm2 - sh) / (lm1 - sh)) if (br.get("detected") and np.isfinite(sh) and (lm1 - sh) != 0) else np.nan
        summary["decay_A"][f"A|{sat}|{b}"] = dict(n1=int(len(g1)), n2=int(len(g2)), centre_med_lag1=lm1, centre_med_lag2=lm2,
                                                  shift_med_lag1=float(sh) if np.isfinite(sh) else None, ratio_lag2_lag1=ratio,
                                                  detected=bool(br.get("detected", False)))
        lines.append(f"A|{sat}|{b} lag1 centre_med={lm1:.1f} (n={len(g1)}) lag2 centre_med={lm2:.1f} (n={len(g2)}) shift_med={sh:.1f} ratio={ratio}")
lines.append("\n### Per-detector Sample A (saturated AB<18, clean1)")
Asat = clean[(clean.samp == "A") & (clean.sat) & (clean.ab < 18)]
for det in range(1, 19):
    g = Asat[Asat.det == det]
    if len(g) < 5: continue
    br = bracket(g); summary["per_detector_A"][f"wfi{det:02d}"] = br
    lines.append(f"wfi{det:02d} n={br['n']} DOM={br['diff_of_medians']:.1f} +/- {br['se_dom']:.1f} PD={br['paired_diff_med']:.1f} symDOM={br['sym_diff_of_medians']:.1f} (n={br['sym_n']})")
lines.append("\n### Per-pair Sample A (saturated AB<18, clean1) and per-filter Sample B (saturated AB<18, clean1)")
for pid in ("A1", "A2", "A3"):
    g = Asat[Asat.pair_id == pid]
    br = bracket(g); summary["per_pair_A"][pid] = br
    lines.append(f"{pid} n={br['n']} DOM={br['diff_of_medians']:.1f} +/- {br['se_dom']:.1f} PD={br['paired_diff_med']:.1f} symDOM={br['sym_diff_of_medians']:.1f} det={br['detected']}")
Bsat = clean[(clean.samp == "B") & (clean.sat) & (clean.ab < 18)]
for f in sorted(Bsat.pred_filt.unique()):
    g = Bsat[Bsat.pred_filt == f]
    br = bracket(g); summary["per_filter_B"][f] = br
    lines.append(f"B {f} n={br['n']} DOM={br['diff_of_medians']:.1f} +/- {br['se_dom']:.1f} PD={br['paired_diff_med']:.1f} symDOM={br['sym_diff_of_medians']:.1f} det={br['detected']}")
for pid in sorted(Bsat.pair_id.unique()):
    g = Bsat[Bsat.pair_id == pid]
    br = bracket(g); summary["per_filter_B"][pid] = br
    lines.append(f"B {pid} n={br['n']} DOM={br['diff_of_medians']:.1f} +/- {br['se_dom']:.1f} PD={br['paired_diff_med']:.1f} symDOM={br['sym_diff_of_medians']:.1f} det={br['detected']}")
lines.append("\n### Shifted controls (clean1 targets, lag1): median shiftA / shiftB flux02 by sample x AB bin")
shrows = {}
for samp in ("A", "B"):
    for b in ["<15", "15-16", "16-17", "17-18", "18-19", "19-20", "20-21"]:
        g = clean[(clean.samp == samp) & (clean.ab_bin == b)]
        if len(g) == 0: continue
        shrows[f"{samp}|{b}"] = dict(n=int(len(g)), shiftA_med=float(g.shiftA02.median()), shiftB_med=float(g.shiftB02.median()))
        lines.append(f"{samp}|{b} n={len(g)} shiftA_med={g.shiftA02.median():.1f} shiftB_med={g.shiftB02.median():.1f}")
summary["shifted"] = shrows
lines.append("\n### Positive control (lag1 successor catalogue source within 1.5 px, aper02 S/N>5, aper02/pred<0.005, not contaminated)")
pc = {}
for samp in ("A", "B"):
    g = L[(L.samp == samp) & (L.succ1_dist <= 1.5) & (L.succ1_aper02 > 5 * L.succ1_aper02_err) &
          (L.succ1_aper02 < 0.005 * L.psf_flux) & (~L.contam1) & np.isfinite(L.pdflux02)]
    if len(g):
        rec = int((g.pdflux02 > 3 * g.pderr02).sum())
        ratio = g.pdflux02 / g.succ1_aper02
        pc[samp] = dict(n=int(len(g)), n_rec=rec, med_ratio=float(np.median(ratio[np.isfinite(ratio)])) if np.isfinite(ratio).any() else None)
        lines.append(f"{samp}: candidates={len(g)} recovered>3sigma={rec} median PD/cat_ratio={pc[samp]['med_ratio']}")
    else:
        pc[samp] = dict(n=0, n_rec=0, med_ratio=None); lines.append(f"{samp}: candidates=0")
summary["poscontrol"] = pc
PL = pd.read_csv(W + "planted_proof.csv")
ratio = PL.measured_nJy / PL.expected_nJy
summary["planted"] = dict(n=int(len(PL)), med_ratio=float(np.median(ratio)), p16=float(np.percentile(ratio, 16)), p84=float(np.percentile(ratio, 84)))
lines.append(f"\n### Planted stamps: n={len(PL)} median ratio={summary['planted']['med_ratio']:.3f} (16-84%: {summary['planted']['p16']:.3f}-{summary['planted']['p84']:.3f})")
open(W + "bracket_tables.txt", "w").write("\n".join(lines) + "\n")
# outliers (frozen gates)
cand = clean[clean.symclean & (clean.pdflux02 > 5 * clean.pderr02) & (clean.pdflux02 > 0)].copy()
keep = []
for (samp, sat, b), g in cand.groupby(["samp", "sat", "ab_bin"]):
    grp = clean[(clean.samp == samp) & (clean.sat == sat) & (clean.ab_bin == b)]
    if len(grp) < 50: continue
    med = float(np.median(grp.R1))
    sel = g[g.R1 > 8 * med]
    for _, r in sel.iterrows():
        rr = r.to_dict(); rr["group_med_R1"] = med; rr["ratio_to_median"] = float(r.R1 / med) if med != 0 else np.nan
        keep.append(rr)
O = pd.DataFrame(keep)
if len(O):
    O = O.sort_values("pdflux02", ascending=False)
O.to_csv(W + "outliers_amended.csv", index=False)
summary["outliers_amended_count"] = int(len(O))
json.dump(summary, open(W + "summary.json", "w"), indent=1, default=str)
print("outliers amended count", len(O), flush=True)
# inventory tables (astrometry diagnostics for the entry bundle)
it = []
try:
    D145 = pd.read_csv(W + "consecutive_displacements.csv")
    it.append("### Within-date consecutive repeat displacements (145 same-filter pairs; astrometry only)")
    it.append(f"median displacement {D145.med_disp_px.median():.2f} px; max {D145.med_disp_px.max():.2f} px; pairs>5px: {(D145.med_disp_px>5).sum()}; dt median {D145.dt_min.median():.2f} min")
    it.append(D145[["exp_a", "exp_b", "filt", "date", "dt_min", "med_disp_px"]].to_string(index=False))
except Exception as e:
    it.append(f"consecutive displacements unavailable ({e})")
try:
    P = pd.read_csv(W + "pair_displacements.csv", dtype={"exp_a": str})
    it.append("\n### Pair displacements (cross-filter within tile, same-date tile steps, cross-date jumps; astrometry only)")
    it.append(P.to_string(index=False))
except Exception as e:
    it.append(f"pair displacements unavailable ({e})")
try:
    LP = pd.read_csv(W + "longpairs.csv", dtype={"exp_a": str})
    it.append("\n### Time-consecutive pairs with 30 min <= gap < 48 h (astrometry only)")
    it.append(LP.to_string(index=False))
except Exception as e:
    it.append(f"longpairs unavailable ({e})")
try:
    TT = pd.read_csv(W + "tile_exposure_times.csv", dtype={"exp": str})
    it.append("\n### Predecessor-tile exposure times (all filters, wfi01 schema metadata)")
    it.append(TT.to_string(index=False))
except Exception as e:
    it.append(f"tile times unavailable ({e})")
open(W + "inventory_tables.txt", "w").write("\n".join(it) + "\n")
print("DONE fit", flush=True)
