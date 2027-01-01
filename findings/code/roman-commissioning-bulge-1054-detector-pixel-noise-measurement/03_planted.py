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

def run(field, label, mask=None):
    if mask is None:
        usable = np.ones(field.shape, dtype=bool)
        resid, kept, bsig = meas.block_residuals(field, usable)
        est = meas.lag_estimators(resid, kept)
    else:
        resid, kept, bsig, _clip, est = meas.tier_estimators(field, mask)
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

def crowded(base, seed=123):
    # Frozen 2026-12-14 planted crowded cases: 1500 Gaussian stars,
    # sigma 0.9 px, peak fluxes log-uniform 300..30000, on a 1024x1024 field.
    rng = np.random.default_rng(seed)
    N = base.shape[0]
    xs = rng.uniform(20, N-20, size=1500); ys = rng.uniform(20, N-20, size=1500)
    peaks = np.exp(rng.uniform(np.log(300.0), np.log(30000.0), size=1500))
    field = base.copy()
    # add stars in small stamps
    R = 8
    for xi, yi, pk in zip(xs, ys, peaks):
        x0 = max(0, int(xi)-R); x1 = min(N, int(xi)+R+1)
        y0 = max(0, int(yi)-R); y1 = min(N, int(yi)+R+1)
        dx = np.arange(x0, x1) - xi; dy = np.arange(y0, y1) - yi
        field[y0:y1, x0:x1] += (pk * np.exp(-(dy[:, None]**2 + dx[None, :]**2) / (2*0.9**2))).astype(np.float32)
    # primary pixel-halo mask keyed to injected peak tiers (frozen):
    mask = np.zeros(base.shape, dtype=bool)
    for xi, yi, pk in zip(xs, ys, peaks):
        if pk >= 30000: rad = 15.0
        elif pk >= 10000: rad = 9.0
        elif pk >= 3000: rad = 5.0
        else: rad = 3.0
        x0 = max(0, int(np.floor(xi-rad))); x1 = min(N, int(np.ceil(xi+rad))+1)
        y0 = max(0, int(np.floor(yi-rad))); y1 = min(N, int(np.ceil(yi+rad))+1)
        dx = np.arange(x0, x1, dtype=np.float32) - np.float32(xi)
        dy = np.arange(y0, y1, dtype=np.float32) - np.float32(yi)
        mask[y0:y1, x0:x1] |= (dy[:, None]**2 + dx[None, :]**2) <= np.float32(rad*rad)
    return field.astype(np.float32), ~mask

rng = np.random.default_rng(42)
N = 1024
white = rng.normal(1000.0, 300.0, size=(N, N)).astype(np.float32)
corr = smooth(white)
cw_field, cw_mask = crowded(white)
cs_field, cs_mask = crowded(corr)
rows = [run(white, "white300"), run(corr, "smoothed"),
        run(cw_field, "crowded_white300", cw_mask), run(cs_field, "crowded_smoothed", cs_mask)]
df = pd.DataFrame(rows)
os.makedirs("work/muse_bulgereadnoise", exist_ok=True)
df.to_csv("work/muse_bulgereadnoise/planted.csv", index=False)
print(df.to_string(index=False))
def get(c):
    return df[df["case"]==c].iloc[0]
w = get("white300"); c = get("smoothed"); cw = get("crowded_white300"); cs = get("crowded_smoothed")
crit_i = bool(abs(w["rho1_row"]) <= 0.05 and abs(w["rho1_col"]) <= 0.05 and 0.9 <= w["ratio_diff_row"] <= 1.1 and 0.9 <= w["ratio_diff_col"] <= 1.1)
crit_ii = bool(c["rho1_row"] > 0.25 and c["rho1_col"] > 0.25 and c["ratio_diff_row"] < 0.9 and c["ratio_diff_col"] < 0.9 and abs(c["shuf_rho1_row"]) <= 0.05 and abs(c["shuf_rho1_col"]) <= 0.05)
crit_iii = bool(0.8 <= cw["sigma_hp"]/300.0 <= 1.25 and abs(cw["rho1_row"]) <= 0.15 and abs(cw["rho1_col"]) <= 0.15 and cw["ratio_diff_row"] <= 1.1 and cw["ratio_diff_col"] <= 1.1)
crit_iv = bool(cs["rho1_row"] > 0.25 and cs["rho1_col"] > 0.25)
print(f"PLANTED (i) white pass={crit_i}; (ii) correlated pass={crit_ii}; (iii) crowded_white pass={crit_iii}; (iv) crowded_smoothed pass={crit_iv}")
print("PLANTED_PASS" if (crit_i and crit_ii and crit_iii and crit_iv) else "PLANTED_FAIL")
sys.exit(0 if (crit_i and crit_ii and crit_iii and crit_iv) else 1)
