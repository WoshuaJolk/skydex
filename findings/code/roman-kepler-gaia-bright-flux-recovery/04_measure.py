import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Measure all selected targets (bright + controls) with identical L2 estimator. Checkpoint after each (exp,det) group."""
import numpy as np, pandas as pd
import measlib

W = "work/muse_kepbrightflux"
targets = pd.read_csv(f"{W}/targets.csv")
out_path = f"{W}/measurements.csv"
all_rows = []
groups = list(targets.groupby(["exp", "det"], sort=True))
for gi, ((exp, det), g) in enumerate(groups):
    res = measlib.measure_rows(g.to_dict("records"), label=f"measure g{gi+1}/{len(groups)}")
    all_rows.extend(res)
    pd.DataFrame(all_rows).to_csv(out_path, index=False)
    print(f"checkpoint {gi+1}/{len(groups)} rows={len(all_rows)}", flush=True)
df = pd.DataFrame(all_rows)
ok = pd.to_numeric(df.get("F_rec"), errors="coerce")
print("rows:", len(df), "with F_rec:", int(np.isfinite(ok).sum()), flush=True)
print(df.groupby("kind")["F_rec"].apply(lambda s: int(np.isfinite(pd.to_numeric(s, errors='coerce')).sum())), flush=True)
if "error" in df:
    errs = df["error"].dropna()
    if len(errs):
        print("errors:", errs.unique()[:10], flush=True)
