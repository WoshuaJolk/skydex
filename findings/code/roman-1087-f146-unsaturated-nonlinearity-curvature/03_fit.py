import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
"""Gaia->F146 transform + per-unit logR. RULES Amendment A5 (2026-12-14):
frozen faint-slice own fit withdrawn (y-truncation); transform is the
published kepbrightflux fit for this tile/sample, read-only reuse.
Own wide-selection fit recorded as diagnostic only."""
import json
import numpy as np, pandas as pd

W = "work/muse_kepnonlin"
U = pd.read_parquet(f"{W}/units.parquet")
U["headline"] = (U["sat_frac"] == 0)

sib = json.load(open("work/muse_kepbrightflux/calib_fit.json"))
a, b, c, d = sib["a"], sib["b"], sib["c"], sib["d"]
print("sibling transform:", {k: sib[k] for k in ("a", "b", "c", "d", "n_cal", "n_inlier", "resid_mad_mag")}, flush=True)

# own wide-selection diagnostic (cross-check only, not used for logR)
cal = U[U["headline"] & (U["mag_unit"] >= 16.0) & (U["mag_unit"] <= 20.0) &
        (U["dr4_gmag"] >= 14.0) & (U["dr4_gmag"] <= 19.0) &
        (U["dr4_bp_rp"] >= 0.0) & (U["dr4_bp_rp"] <= 3.5)]
y = cal["mag_unit"].to_numpy(float); g = cal["dr4_gmag"].to_numpy(float) - 17.0; cc = cal["dr4_bp_rp"].to_numpy(float) - 1.0
X = np.column_stack([np.ones(len(cal)), g, cc, cc * cc])
keep = np.ones(len(cal), bool)
for _ in range(3):
    coef, *_ = np.linalg.lstsq(X[keep], y[keep], rcond=None)
    r = y - X @ coef; mad = np.median(np.abs(r[keep] - np.median(r[keep]))); sig = 1.4826 * mad
    nk = np.abs(r - np.median(r[keep])) <= 3.0 * sig
    if nk.sum() == keep.sum():
        break
    keep = nk
rr = y - X @ coef
diag = {"a_at_G17": float(coef[0]), "b": float(coef[1]), "c": float(coef[2]), "d": float(coef[3]),
        "n": int(len(cal)), "n_inlier": int(keep.sum()),
        "resid_mad_mag": float(1.4826 * np.median(np.abs(rr[keep] - np.median(rr[keep]))))}
print("own wide diagnostic:", diag, flush=True)

U["mag_pred"] = a + b * (U["dr4_gmag"] - 16.0) + c * (U["dr4_bp_rp"] - 1.0) + d * (U["dr4_bp_rp"] - 1.0) ** 2
U["F_pred"] = 10.0 ** ((31.4 - U["mag_pred"]) / 2.5)
U["F_roman"] = 10.0 ** ((31.4 - U["mag_unit"]) / 2.5)
U["logR"] = np.log10(U["F_roman"] / U["F_pred"])
F_ref = 10.0 ** ((31.4 - 19.5) / 2.5)
U["x"] = U["F_pred"] / F_ref
lo, hi = float(sib["colour_lo"]), float(sib["colour_hi"])
U["in_colour"] = (U["dr4_bp_rp"] >= lo) & (U["dr4_bp_rp"] <= hi)
U["meas"] = U["headline"] & U["in_colour"] & np.isfinite(U["logR"]) & np.isfinite(U["x"])
U.to_parquet(f"{W}/units_fit.parquet", index=False)

calib = {"a": a, "b": b, "c": c, "d": d, "centering_G": 16.0,
         "n_cal": int(sib["n_cal"]), "n_inlier": int(sib["n_inlier"]),
         "resid_mad_mag": float(sib["resid_mad_mag"]),
         "colour_lo_p01": lo, "colour_hi_p99": hi,
         "colour_median": float(U.loc[U["in_colour"], "dr4_bp_rp"].median()),
         "source": "kepbrightflux calib_fit.json (read-only reuse, Amendment A5)",
         "own_wide_diagnostic": diag}
with open(f"{W}/calib.json", "w") as fh:
    json.dump(calib, fh, indent=1)
print("units:", len(U), "headline(sat0):", int(U["headline"].sum()),
      "meas(colour+finite):", int(U["meas"].sum()))
print("meas by pred-mag bin:")
print(pd.cut(U.loc[U["meas"], "mag_pred"], [15, 16, 17, 18, 19, 20]).value_counts().sort_index().to_string())
print("sat_frac>0 units by measured-mag bin:")
sat = U[U["sat_frac"] > 0]
print(pd.cut(sat["mag_unit"], [14, 15, 16, 17, 18, 19, 20]).value_counts().sort_index().to_string())
print("DONE 03_fit")
