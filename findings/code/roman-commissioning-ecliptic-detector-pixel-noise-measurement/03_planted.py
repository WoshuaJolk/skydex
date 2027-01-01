import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import sys, importlib.util
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
spec = importlib.util.spec_from_file_location("meas", os.path.join(os.path.dirname(os.path.abspath(__file__)), "02_measure.py"))
meas = importlib.util.module_from_spec(spec); spec.loader.exec_module(meas)

def smooth(f):
    k = np.array([1.0, 2.0, 1.0]) / 4.0
    out = f.copy()
    for _ in range(2):
        out = np.apply_along_axis(lambda m: np.convolve(m, k, mode="same"), 0, out)
        out = np.apply_along_axis(lambda m: np.convolve(m, k, mode="same"), 1, out)
    return out.astype(np.float32)

def run(field, label):
    usable = np.ones(field.shape, dtype=bool)
    resid, kept, bsig = meas.block_residuals(field, usable)
    est = meas.lag_estimators(resid, kept)
    # shuffled residuals
    rng = np.random.default_rng(7)
    vals = resid[kept].astype(np.float64).copy(); rng.shuffle(vals)
    arr = np.zeros(resid.shape, dtype=np.float32); arr[kept] = vals.astype(np.float32)
    rho_r, sd_r, _ = meas.pair_stats(arr, kept, "row", 1)
    rho_c, sd_c, _ = meas.pair_stats(arr, kept, "col", 1)
    row = dict(case=label, sigma_hp=est["sigma_hp"], rho1_row=est["rho1_row"], rho1_col=est["rho1_col"],
               sigma_diff1_row=est["sigma_diff1_row"], sigma_diff1_col=est["sigma_diff1_col"],
               ratio_diff_row=est["sigma_diff1_row"]/est["sigma_hp"], ratio_diff_col=est["sigma_diff1_col"]/est["sigma_hp"],
               shuf_rho1_row=rho_r, shuf_rho1_col=rho_c)
    return row

rng = np.random.default_rng(42)
N = 1024
white = rng.normal(1000.0, 300.0, size=(N, N)).astype(np.float32)
corr = smooth(white)
rows = [run(white, "white300"), run(corr, "smoothed")]
df = pd.DataFrame(rows)
os.makedirs("work/muse_eclipticreadnoise", exist_ok=True)
df.to_csv("work/muse_eclipticreadnoise/planted.csv", index=False)
print(df.to_string(index=False))
w = df[df["case"]=="white300"].iloc[0]; c = df[df["case"]=="smoothed"].iloc[0]
crit_i = bool(abs(w["rho1_row"]) <= 0.05 and abs(w["rho1_col"]) <= 0.05 and 0.9 <= w["ratio_diff_row"] <= 1.1 and 0.9 <= w["ratio_diff_col"] <= 1.1)
crit_ii = bool(c["rho1_row"] > 0.25 and c["rho1_col"] > 0.25 and c["ratio_diff_row"] < 0.9 and c["ratio_diff_col"] < 0.9 and abs(c["shuf_rho1_row"]) <= 0.05 and abs(c["shuf_rho1_col"]) <= 0.05)
print(f"PLANTED (i) white pass={crit_i}; (ii) correlated pass={crit_ii}")
print("PLANTED_PASS" if (crit_i and crit_ii) else "PLANTED_FAIL")
sys.exit(0 if (crit_i and crit_ii) else 1)
