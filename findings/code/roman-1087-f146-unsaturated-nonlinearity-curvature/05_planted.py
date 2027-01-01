import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
"""Planted curvature validation (C5). Frozen RULES 2026-12-14 + A2 (delta criterion).
Inject logR_add = -k_inj * x, k_inj=0.005, and null 0; identical OLS fit (04_analyze)."""
import json
import numpy as np, pandas as pd

W = "work/muse_kepnonlin"
U = pd.read_parquet(f"{W}/units_fit.parquet")
M = U[U["meas"] & (U["mag_pred"] >= 15.0)].copy()
print("planted base units:", len(M), flush=True)

def ols_k(x, y):
    """Iterative 3-sigma-clipped OLS (A6), identical to 04_analyze."""
    x = np.asarray(x, float); y = np.asarray(y, float)
    ok = np.isfinite(x) & np.isfinite(y); x, y = x[ok], y[ok]
    keep = np.ones(len(x), bool); coef = np.array([np.nan, np.nan])
    for _ in range(3):
        X = np.column_stack([np.ones(int(keep.sum())), x[keep]])
        coef, *_ = np.linalg.lstsq(X, y[keep], rcond=None)
        r = y - (coef[0] + coef[1] * x)
        med = np.median(r[keep]); sig = 1.4826 * np.median(np.abs(r[keep] - med))
        if not np.isfinite(sig) or sig <= 0:
            break
        nk = np.abs(r - med) <= 3.0 * sig
        if nk.sum() == keep.sum() or nk.sum() < 3:
            keep = nk if nk.sum() >= 3 else keep
            break
        keep = nk
    X = np.column_stack([np.ones(int(keep.sum())), x[keep]])
    coef, *_ = np.linalg.lstsq(X, y[keep], rcond=None)
    r = y[keep] - X @ coef
    s2 = float(r @ r) / max(int(keep.sum()) - 2, 1)
    cov = s2 * np.linalg.inv(X.T @ X)
    return float(-coef[1]), float(np.sqrt(cov[1, 1]))

x = M["x"].to_numpy(float); y0 = M["logR"].to_numpy(float)
k_real, se_real = ols_k(x, y0)
out = {"k_real_pooled": k_real, "se_real": se_real, "n": int(len(M))}
for name, kinj in [("injected", 0.005), ("null", 0.0)]:
    k_rec, se_rec = ols_k(x, y0 - kinj * x)
    out[name] = {"k_inj": kinj, "k_recovered_total": k_rec, "se": se_rec,
                 "delta": k_rec - k_real, "delta_over_se": (k_rec - k_real) / se_rec if se_rec else None}
inj = out["injected"]; nul = out["null"]
out["PASS_injected_30pct"] = bool(abs(inj["delta"] - 0.005) <= 0.30 * 0.005)
out["PASS_null_3sigma"] = bool(abs(nul["delta"]) < 3.0 * nul["se"]) if nul["se"] else False
out["PASS"] = bool(out["PASS_injected_30pct"] and out["PASS_null_3sigma"])
print(json.dumps(out, indent=1), flush=True)
with open(f"{W}/planted.json", "w") as fh:
    json.dump(out, fh, indent=1)
print("DONE 05_planted")
