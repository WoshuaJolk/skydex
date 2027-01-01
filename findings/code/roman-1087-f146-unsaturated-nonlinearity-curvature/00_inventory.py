import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
"""Inventory only (counts/columns/ranges; NO flux ratios). Frozen RULES 2026-12-14."""
import glob, json
import numpy as np, pandas as pd, pyarrow.parquet as pq

W = "work/muse_kepnonlin"
os.makedirs(W, exist_ok=True)
out = {}
# Roman sample + Gaia match (kepgaia4new caches, read-only)
m = pq.read_table("work/muse_kepgaia4new/match_1087.parquet").to_pandas()
out["match_rows"] = int(len(m))
need = ["rid", "ra", "dec", "mag_f146", "best_det", "best_exp", "best_x", "best_y",
        "n_det", "n_dates", "n_detectors", "nn_arcsec", "sharp_med",
        "dr4_id", "dr4_gmag", "dr4_bp_rp", "dr4_d_prop", "dr4_matched1"]
out["match_cols_ok"] = {c: (c in m.columns) for c in need}
fin = m[np.isfinite(m["dr4_gmag"]) & np.isfinite(m["dr4_bp_rp"])]
out["n_dr4_matched1_le1as_finitebp"] = int(((m["dr4_matched1"] == True) & (m["dr4_d_prop"] <= 1.0) &
                                           np.isfinite(m["dr4_gmag"]) & np.isfinite(m["dr4_bp_rp"])).sum()) if "dr4_matched1" in m else None
out["mag_f146_quantiles"] = {str(q): float(m["mag_f146"].quantile(q)) for q in (0.0, 0.01, 0.5, 0.99, 1.0)}
out["nn_ge3"] = int((m["nn_arcsec"] >= 3.0).sum())
out["dr4_d_prop_median_matched"] = float(m.loc[m["dr4_matched1"] == True, "dr4_d_prop"].median()) if "dr4_matched1" in m else None
# per-exposure catalogues
files = sorted(glob.glob("work/pm/kepler1087/roman/*_f146.parquet"))
out["n_exp_catalogues"] = len(files)
f0 = pq.ParquetFile(files[0])
out["exp_cat_cols"] = f0.schema_arrow.names
out["exp_cat_rows_first"] = int(f0.metadata.num_rows)
# footprint
fp = pd.read_csv("work/pm/kepler1087/footprint_det.csv", usecols=["exp", "mjd", "det"])
out["footprint_rows"] = int(len(fp)); out["footprint_exps"] = int(fp["exp"].nunique())
out["mjd_min"] = float(fp["mjd"].min()); out["mjd_max"] = float(fp["mjd"].max())
out["epoch_split_mjd"] = 61340.0
out["n_exp_oct"] = int((fp.groupby("exp")["mjd"].first() < 61340.0).sum())
out["n_exp_nov"] = int((fp.groupby("exp")["mjd"].first() >= 61340.0).sum())
# sample mag-bin counts (inventory only)
bins = [15, 16, 17, 18, 19, 20]
out["sample_mag_bin_counts"] = {f"{a}-{b}": int(((m["mag_f146"] >= a) & (m["mag_f146"] < b)).sum())
                                for a, b in zip(bins[:-1], bins[1:])}
with open(f"{W}/inventory.json", "w") as fh:
    json.dump(out, fh, indent=1, default=str)
print(json.dumps(out, indent=1, default=str)[:3000])
print("DONE 00_inventory")
