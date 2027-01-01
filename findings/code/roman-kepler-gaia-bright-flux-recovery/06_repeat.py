import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Second-exposure repeats for gate outliers (frozen): different exposure, identical estimator."""
import json, numpy as np, pandas as pd
import measlib

W = "work/muse_kepbrightflux"
fit = json.load(open(f"{W}/calib_fit.json"))
summ = json.load(open(f"{W}/analysis_summary.json"))
thr = float(summ["gate_thr_dex"]); med_c = float(summ["control_median_logR"])
outl = pd.read_csv(f"{W}/outliers_prelim.csv")
targets = pd.read_csv(f"{W}/targets.csv").set_index("source_id")
rows = []
for _, r in outl.iterrows():
    sid = r["source_id"]
    t = targets.loc[sid]
    if not isinstance(t.get("exp2"), str) or not t.get("exp2"):
        continue
    rows.append(dict(source_id=sid, kind="bright_repeat", exp=t["exp2"], det=int(t["det2"]),
                     x=float(t["x2"]), y=float(t["y2"]),
                     phot_g_mean_mag=float(r["phot_g_mean_mag"]), phot_bp_mean_mag=float(r["phot_bp_mean_mag"]),
                     phot_rp_mean_mag=float(r["phot_rp_mean_mag"])))
print("repeat targets:", len(rows), "of outliers:", len(outl), flush=True)
res = []
for rec in rows:
    res.extend(measlib.measure_rows([rec], label="repeat"))
rep = pd.DataFrame(res)
if len(rep):
    u = rep["phot_g_mean_mag"] - 16.0
    c = (rep["phot_bp_mean_mag"] - rep["phot_rp_mean_mag"]) - 1.0
    mag = fit["a"] + fit["b"] * u + fit["c"] * c + fit["d"] * c * c
    rep["F_pred"] = 10 ** ((31.4 - mag) / 2.5)
    rep["logR2"] = np.log10(pd.to_numeric(rep["F_rec"], errors="coerce") / rep["F_pred"])
rep.to_csv(f"{W}/repeats.csv", index=False) if len(rep) else pd.DataFrame(columns=["source_id"]).to_csv(f"{W}/repeats.csv", index=False)

# verdicts merged
verdicts = []
rep_idx = rep.set_index("source_id") if len(rep) else None
for _, r in outl.iterrows():
    sid = r["source_id"]
    v = dict(source_id=sid, logR=float(r["logR"]), exp=r["exp"], det=int(r["det"]))
    if rep_idx is not None and sid in rep_idx.index:
        r2 = rep_idx.loc[sid]
        if isinstance(r2, pd.DataFrame):
            r2 = r2.iloc[0]
        v.update(logR2=float(r2["logR2"]) if np.isfinite(r2.get("logR2", np.nan)) else np.nan,
                 exp2=r2.get("exp", ""), det2=int(r2.get("det", -1)) if pd.notna(r2.get("det", np.nan)) else -1,
                 maskbad2=bool((float(r2.get("disk100_maskfrac", 0)) > 0.05) or (float(r2.get("corr_maskfrac", 0)) > 0.30) or (float(r2.get("nanfrac_r5", 0) or 0) > 0.05)))
        agree = np.isfinite(v["logR2"]) and abs(v["logR2"] - med_c) > thr and abs(v["logR2"] - v["logR"]) <= thr
        v["verdict"] = "REPEAT-AGREE" if agree else "REPEAT-FAIL"
    else:
        v.update(logR2=np.nan, exp2="", det2=-1, maskbad2=False, verdict="SINGLE-EXPOSURE")
    verdicts.append(v)
verd = pd.DataFrame(verdicts)
verd.to_csv(f"{W}/repeat_verdicts.csv", index=False)
print(verd.get("verdict", pd.Series(dtype=str)).value_counts().to_dict() if len(verd) else "no outliers", flush=True)
print(verd.to_string() if len(verd) else "(empty)", flush=True)
