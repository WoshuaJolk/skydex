import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Planted test (frozen): synthetic Gaussian+bled star and pure Gaussian into an empty region of a real L2 image."""
import json, numpy as np, pandas as pd
import calio, measlib

W = "work/muse_kepbrightflux"
targets = pd.read_csv(f"{W}/targets.csv")
t0 = targets[targets["kind"] == "control"].iloc[0]
exp, det = str(t0["exp"]), int(t0["det"])
key = measlib.l2_key(exp, det)
arr, meta = calio.read_cal(key, names=("data", "dq"))
data0 = arr["data"].astype(np.float64) * float(meta["njy_per_pix"])
dq = arr["dq"]
sky = measlib.sky_median_sample(data0)
nb = measlib.neighbours_for(exp, det)
print("image", key, meta.get("detector"), meta.get("element"), "sky", sky, "n_nb", len(nb), flush=True)

# plant centre: grid point (step 125) MAXIMISING distance to any catalogue neighbour,
# margin 450; require >=60 px (crowded Kepler detectors have no 400-px-empty spot).
# Neighbour pixels are masked in the estimator, so distant neighbours only add masked wings.
H, Wd = data0.shape
centre = None; best_d = -1.0
nb_arr = np.array(nb) if nb else np.zeros((0, 2))
for cy in range(450, H - 450, 125):
    for cx in range(450, Wd - 450, 125):
        dmin = float(np.min(np.hypot(nb_arr[:, 0] - cx, nb_arr[:, 1] - cy))) if len(nb_arr) else 9999.0
        if dmin > best_d:
            best_d = dmin; centre = (float(cx), float(cy))
print("plant centre", centre, "min neighbour dist px", best_d, flush=True)
assert centre is not None and best_d >= 60.0, f"no plant centre with >=60px clearance (best {best_d})"
cx, cy = centre
cxi, cyi = int(round(cx)), int(round(cy))

def plant(F_in, bleed_frac):
    d = data0.copy()
    sig = 1.5
    yy, xx = np.mgrid[cyi - 25:cyi + 26, cxi - 25:cxi + 26]
    g = F_in * (1.0 - bleed_frac) * np.exp(-((xx - cx) ** 2 + (yy - cy) ** 2) / (2 * sig ** 2)) / (2 * np.pi * sig ** 2)
    d[cyi - 25:cyi + 26, cxi - 25:cxi + 26] += g
    tot = F_in * (1.0 - bleed_frac)
    if bleed_frac > 0:
        # bleed along +x (satbleed prior axis; Amendment A1)
        amp = bleed_frac * F_in / (5 * 250)
        d[cyi - 2:cyi + 3, cxi + 1:cxi + 251] += amp
        tot += amp * 5 * 250
    return d, float(tot)

res = {}
for name, F_in, bf in [("gauss_plus_bleed", 2.0e8, 0.30), ("pure_gauss", 2.0e8, 0.0)]:
    d, tot = plant(F_in, bf)
    m = measlib.measure_stamp(d, dq, nb, cx, cy, sky)
    rec = m["F_rec"] / tot
    res[name] = dict(F_injected_total=tot, F_rec=m["F_rec"], ratio=rec, disk100=m["disk100"],
                     corr_plus=m["corr_plus"], corr_minus=m["corr_minus"], rowcorr=m["rowcorr"],
                     rowcorr_plus=m.get("rowcorr_plus", float("nan")))
    print(name, res[name], flush=True)

passed = (abs(res["gauss_plus_bleed"]["ratio"] - 1.0) <= 0.10
          and res["gauss_plus_bleed"]["disk100"] < res["gauss_plus_bleed"]["F_rec"]
          and res["pure_gauss"]["ratio"] >= 0.99)
res["planted_centre"] = [cx, cy]; res["exp"] = exp; res["det"] = det; res["sky_njy_pix"] = sky
res["PASS"] = bool(passed)
print("PLANTED PASS:", passed, flush=True)
json.dump(res, open(f"{W}/planted.json", "w"), indent=1)
if not passed:
    raise SystemExit("planted test FAILED - estimator not trusted (see RULES amendment path)")
