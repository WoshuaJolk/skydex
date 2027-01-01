import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
"""Eligible source list + cut-flow. Frozen RULES 2026-12-14 (no residuals here)."""
import json
import numpy as np, pandas as pd

W = "work/muse_kepnonlin"
m = pd.read_parquet("work/muse_kepgaia4new/match_1087.parquet")
flow = []
def step(name, mask):
    flow.append({"step": name, "n": int(mask.sum())})
    return mask
n0 = len(m); flow.append({"step": "sample+match joined (rid)", "n": int(n0)})
c1 = step("dr4_matched1", (m["dr4_matched1"] == True).to_numpy())
c2 = step("dr4_d_prop<=1.0as", c1 & (m["dr4_d_prop"] <= 1.0).to_numpy())
c3 = step("finite G and bp_rp", c2 & np.isfinite(m["dr4_gmag"]) & np.isfinite(m["dr4_bp_rp"]))
c4 = step("nn_arcsec>=3", c3 & (m["nn_arcsec"] >= 3.0).to_numpy())
c5 = step("sample mag_f146 in [15,20]", c4 & (m["mag_f146"] >= 15.0) & (m["mag_f146"] <= 20.0))
cols = ["rid", "ra", "dec", "mag_f146", "nn_arcsec", "n_det", "n_dates", "n_detectors",
        "dr4_id", "dr4_gmag", "dr4_bp_rp", "dr4_d_prop", "best_det", "best_exp", "best_x", "best_y"]
S = m.loc[c5, cols].reset_index(drop=True)
S.to_parquet(f"{W}/sources.parquet", index=False)
pd.DataFrame(flow).to_csv(f"{W}/cutflow.csv", index=False)
print(pd.DataFrame(flow).to_string())
print("eligible sources:", len(S))
print("DONE 01_build")
