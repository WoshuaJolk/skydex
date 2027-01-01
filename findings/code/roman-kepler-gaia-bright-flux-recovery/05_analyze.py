import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Flux ratios, frozen gate from unsaturated L2 controls, splits, prelim outliers."""
import json, numpy as np, pandas as pd

W = "work/muse_kepbrightflux"
fit = json.load(open(f"{W}/calib_fit.json"))
m = pd.read_csv(f"{W}/measurements.csv")
sel = json.load(open(f"{W}/select_summary.json")) if os.path.exists(f"{W}/select_summary.json") else {}

def f_pred(df):
    u = df["phot_g_mean_mag"].to_numpy(dtype=float) - 16.0
    c = (df["phot_bp_mean_mag"] - df["phot_rp_mean_mag"]).to_numpy(dtype=float) - 1.0
    mag = fit["a"] + fit["b"] * u + fit["c"] * c + fit["d"] * c * c
    return 10 ** ((31.4 - mag) / 2.5), mag

m["F_pred"], m["mag_pred"] = f_pred(m)
m["logR"] = np.log10(pd.to_numeric(m["F_rec"], errors="coerce") / m["F_pred"])
m["maskbad"] = (pd.to_numeric(m.get("disk100_maskfrac"), errors="coerce") > 0.05) | (pd.to_numeric(m.get("corr_maskfrac"), errors="coerce") > 0.30) | (pd.to_numeric(m.get("nanfrac_r5"), errors="coerce", ) > 0.05)  # A4 NANBAD
m["ok"] = np.isfinite(m["logR"]) & np.isfinite(m["phot_g_mean_mag"])

ctrl = m[(m["kind"] == "control") & m["ok"]]
med_c = float(np.median(ctrl["logR"])); sig_c = float(1.4826 * np.median(np.abs(ctrl["logR"] - med_c)))
thr = float(max(0.25, 4.0 * sig_c))
bright = m[(m["kind"] == "bright") & m["ok"]].copy()
bright["outlier_gate"] = np.abs(bright["logR"] - med_c) > thr
ctrl_gate_n = int((np.abs(ctrl["logR"] - med_c) > thr).sum())

def split_table(df, col):
    rows = []
    for k, g in df.groupby(col, dropna=False):
        rows.append(dict(split=str(k), n=int(len(g)), median_logR=float(np.median(g["logR"])),
                         mad_logR=float(1.4826 * np.median(np.abs(g["logR"] - np.median(g["logR"])))),
                         n_outlier=int(g["outlier_gate"].sum()) if "outlier_gate" in g else 0))
    return pd.DataFrame(rows)

tables = {}
tables["by_detector_bright"] = split_table(bright, "det")
bright["gbin"] = pd.cut(bright["phot_g_mean_mag"], [-99, 11, 12, 13], labels=["lt11", "11-12", "12-13"]).astype(str)
tables["by_G_bright"] = split_table(bright, "gbin")
bright["bprp"] = bright["phot_bp_mean_mag"] - bright["phot_rp_mean_mag"]
try:
    bright["ctert"] = pd.qcut(bright["bprp"], 3, labels=["c1", "c2", "c3"], duplicates="drop").astype(str)
    tables["by_colour_bright"] = split_table(bright, "ctert")
except Exception:
    tables["by_colour_bright"] = pd.DataFrame()
tables["by_detector_control"] = split_table(ctrl.assign(outlier_gate=np.abs(ctrl["logR"] - med_c) > thr), "det")

# growth medians normalised to F_rec
grow_rows = []
for kind in ["bright", "control"]:
    g = m[(m["kind"] == kind) & m["ok"]]
    for R in [3, 5, 8, 12, 20, 35, 60, 100]:
        coln = f"disk{R}"
        if coln in g:
            grow_rows.append(dict(kind=kind, radius=R, median_frac=float(np.median(g[coln] / g["F_rec"])), n=int(len(g))))
    grow_rows.append(dict(kind=kind, radius=100, median_frac=float("nan"), n=int(len(g))))
growth = pd.DataFrame(grow_rows)

outliers = bright[bright["outlier_gate"]].copy()
summ = dict(fit=fit, select=sel, n_control_ok=int(len(ctrl)), control_median_logR=med_c, control_sigma_dex=sig_c,
            gate_thr_dex=thr, control_gate_pass_n=ctrl_gate_n,
            n_bright_ok=int(len(bright)), n_bright_gate_outliers=int(len(outliers)),
            n_bright_maskbad=int(bright["maskbad"].sum()), n_control_maskbad=int(ctrl["maskbad"].sum()))
print(json.dumps(summ, indent=1, default=str), flush=True)
m.to_csv(f"{W}/measurements_with_ratios.csv", index=False)
outliers.to_csv(f"{W}/outliers_prelim.csv", index=False)
for name, t in tables.items():
    t.to_csv(f"{W}/split_{name}.csv", index=False)
    print(name, "\n", t.to_string(), flush=True)
growth.to_csv(f"{W}/growth_summary.csv", index=False)
json.dump(summ, open(f"{W}/analysis_summary.json", "w"), indent=1, default=str)
