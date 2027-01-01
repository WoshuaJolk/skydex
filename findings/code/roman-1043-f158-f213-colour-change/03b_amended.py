import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""AMENDMENT 1 (see RULES.md): A9 second-range gate + A10 epoch-systematic floor
in significances + C2b displaced-source population control. Tightening only.
Reads parent_stats.csv (original A1-A7, split-half columns) and
epoch_colours.parquet. Outputs: sysfloor.json, amended_stats.csv,
finalists_amended.csv, counts_amended.json"""
import sys, json, warnings
sys.path.insert(0, "code"); sys.path.insert(0, "code/muse_1043colvar213")
warnings.simplefilter("ignore")
import numpy as np, pandas as pd
from colvarlib import evaluate_gates, robust_sigma

W = "work/muse_1043colvar213"
st = pd.read_csv(f"{W}/parent_stats.csv")
ec = pd.read_parquet(f"{W}/epoch_colours.parquet")
print("parent stats", len(st), "epoch rows", len(ec), flush=True)

# sigma_sys(mag): robust scatter of (C_d - source median C) pooled by 1-mag bin
# of source mean mag (mag_f158+mag_f213)/2 from parent_stats.
st["meanmag"] = 0.5 * (st.mag_f158 + st.mag_f213)
ec = ec.merge(st[["sid", "meanmag"]], on="sid", how="left")
ec["Cdev"] = ec.C - ec.groupby("sid").C.transform("median")
ec["Cadev"] = ec.Ca - ec.groupby("sid").Ca.transform("median")
bins = []
edges = list(range(int(np.floor(st.meanmag.min())), int(np.ceil(st.meanmag.max())) + 1))
for lo, hi in zip(edges[:-1], edges[1:]):
    s = ec[(ec.meanmag >= lo) & (ec.meanmag < hi)]
    if len(s) >= 200:
        bins.append(dict(lo=float(lo), hi=float(hi), sigma_C=robust_sigma(s.Cdev.values),
                         sigma_Ca=robust_sigma(s.Cadev.values), n=int(len(s))))
print("sys bins:", [(b["lo"], round(b["sigma_C"], 4), b["n"]) for b in bins], flush=True)
json.dump(dict(bins=bins, note="A10 epoch-systematic floor: robust sigma of within-source epoch colour deviations pooled by 1-mag mean-mag bin (03b_amended.py, Amendment 1)"),
          open(f"{W}/sysfloor.json", "w"), indent=1)

def sys_lookup(mag, kind="sigma_C"):
    for b in bins:
        if b["lo"] <= mag < b["hi"]: return float(b[kind])
    if not bins: return 0.05
    c = np.array([0.5 * (b["lo"] + b["hi"]) for b in bins]); v = np.array([b[kind] for b in bins])
    return float(v[int(np.argmin(np.abs(c - mag)))])

ec_by_sid = {sid: g.sort_values("date").reset_index(drop=True) for sid, g in ec.groupby("sid")}
st_by_sid = st.set_index("sid")

def amended_eval(sid, C=None, sC=None, Ca=None, sCa=None, g=None):
    g = ec_by_sid[sid] if g is None else g
    if C is None:
        C, sC, Ca, sCa = g.C.values, g.sigma_C.values, g.Ca.values, g.sigma_Ca.values
    prow = st_by_sid.loc[sid]
    ssys = sys_lookup(float(prow.meanmag), "sigma_C"); ssysa = sys_lookup(float(prow.meanmag), "sigma_Ca")
    sC2 = np.sqrt(np.asarray(sC, float) ** 2 + ssys ** 2)
    sCa2 = np.sqrt(np.asarray(sCa, float) ** 2 + ssysa ** 2)
    ev = evaluate_gates(C, sC2, Ca, sCa2, sigma_csrc=float(prow.sigma_csrc))
    # A9 second range
    C = np.asarray(C, float)
    if len(C) >= 5 and np.all(np.isfinite(C)):
        imax = int(np.argmax(C)); imin = int(np.argmin(C))
        keep = np.array([i for i in range(len(C)) if i not in (imax, imin)])
        D2 = float(C[keep].max() - C[keep].min())
        jmax = keep[int(np.argmax(C[keep]))]; jmin = keep[int(np.argmin(C[keep]))]
        sigD2 = float(np.hypot(sC2[jmax], sC2[jmin]))
        ev.update(D2=D2, sigD2=sigD2, A9=bool(D2 >= 0.15 and D2 >= 5 * sigD2),
                  sigma_sys=ssys)
    else:
        ev.update(D2=np.nan, sigD2=np.nan, A9=False, sigma_sys=ssys)
    # original A6/A7 flags from 03_gates (split halves / aper at psf extremes, psf sigmas)
    ev["A6_orig"] = bool(prow.A6) if "A6" in prow else False
    ev["A7_orig"] = bool(prow.A7) if "A7" in prow else False
    ev["pixel_note"] = ""
    return ev

rows = []
for sid in st.sid.values:
    if sid not in ec_by_sid: continue
    ev = amended_eval(int(sid))
    prow = st_by_sid.loc[sid]
    rec = dict(sid=int(sid), ra=float(prow.ra), dec=float(prow.dec),
               mag_f158=float(prow.mag_f158), mag_f213=float(prow.mag_f213),
               nn_med=float(prow.nn_med), sat_frac_f158=float(prow.sat_frac_f158),
               sat_frac_f213=float(prow.sat_frac_f213), sigma_csrc=float(prow.sigma_csrc),
               D_orig=float(prow.D) if np.isfinite(prow.D) else np.nan,
               date_minC=str(prow.date_minC), date_maxC=str(prow.date_maxC),
               A6_orig=ev["A6_orig"], A7_orig=ev["A7_orig"])
    rec.update({k: ev.get(k, np.nan) for k in ("n_epochs", "D", "sigD", "chi2red", "top2bot2", "Da", "t2b2_a_at_psf",
                                   "A1", "A2", "A3", "A4", "A5", "A6", "D2", "sigD2", "A9", "sigma_sys")})
    rec["sig_significance_amended"] = float(rec["D"] / rec["sigD"]) if np.isfinite(rec.get("D", np.nan)) and rec.get("sigD", 0) > 0 else np.nan
    rows.append(rec)
am = pd.DataFrame(rows)
am.to_csv(f"{W}/amended_stats.csv", index=False)

def cnt(df, cols):
    m = np.ones(len(df), bool)
    for c in cols: m &= df[c].fillna(False).values.astype(bool)
    return int(m.sum())

real_A1A5A9 = cnt(am, ["A1", "A2", "A3", "A4", "A5", "A9"])
real_full = cnt(am[am.A6_orig & am.A7_orig], ["A1", "A2", "A3", "A4", "A5", "A9"]) if len(am) else 0
print("real amended A1-A5+A9:", real_A1A5A9, " +A6/A7orig:", real_full, flush=True)

# C2b displaced-source control: sid i F158 series paired with sid j=i+1 (sid order) F213 series
sids_sorted = sorted(ec_by_sid.keys())
series = {}
for sidv, g in ec_by_sid.items():
    series[sidv] = {str(d): (float(r.m158), float(r.m213), float(r.m158a), float(r.m213a),
                             float(r.sigma_C), float(r.sigma_Ca))
                    for d, r in zip(g.date.values, g.itertuples())}
c2b = 0; c2b_tried = 0
for ii in range(len(sids_sorted) - 1):
    sid_i = sids_sorted[ii]; sid_j = sids_sorted[ii + 1]
    si = series[sid_i]; sj = series[sid_j]
    common = sorted(set(si) & set(sj))
    if len(common) < 5: continue
    c2b_tried += 1
    C = np.array([si[d][0] - sj[d][1] for d in common])
    Ca = np.array([si[d][2] - sj[d][3] for d in common])
    ev = amended_eval(sid_i, C=C, sC=np.array([si[d][4] for d in common]),
                      Ca=Ca, sCa=np.array([si[d][5] for d in common]))
    if ev.get("A1") and ev.get("A2") and ev.get("A3") and ev.get("A4") and ev.get("A5") and ev.get("A9"):
        c2b += 1
    if c2b_tried % 20000 == 0: print("C2b tried", c2b_tried, "pass", c2b, flush=True)
print("C2b displaced passes:", c2b, "of tried", c2b_tried, flush=True)

fin = am[am.A6_orig & am.A7_orig].copy()
fin = fin[fin.A1 & fin.A2 & fin.A3 & fin.A4 & fin.A5 & fin.A9].copy()
fin = fin.sort_values(["sig_significance_amended", "sid"], ascending=[False, True]).reset_index(drop=True)
fin["rank"] = np.arange(1, len(fin) + 1); fin["pixel_cap"] = fin["rank"] <= 12
fin.to_csv(f"{W}/finalists_amended.csv", index=False)

counts = dict(sigma_sys_bins=bins,
              funnel_amended=dict(parent=int(len(am)), A1=cnt(am, ["A1"]),
                                  A1A5_A9=real_A1A5A9, full_A1A7A9=int(len(fin))),
              C2b_displaced_A1A5A9=int(c2b), C2b_tried=int(c2b_tried),
              population_statement_holds=bool(real_A1A5A9 > c2b),
              n_finalists_amended=int(len(fin)), n_pixel_cap=int(fin.pixel_cap.sum()) if len(fin) else 0)
json.dump(counts, open(f"{W}/counts_amended.json", "w"), indent=1)
print(json.dumps({k: v for k, v in counts.items() if k != "sigma_sys_bins"}, indent=1), flush=True)
if len(fin):
    print(fin[["sid", "mag_f158", "mag_f213", "D", "D2", "sig_significance_amended", "date_minC", "date_maxC", "nn_med"]].head(20).round(3).to_string(), flush=True)
