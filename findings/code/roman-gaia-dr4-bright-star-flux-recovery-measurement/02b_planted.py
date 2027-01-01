import os
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(k, "1")
import sys
import numpy as np, pandas as pd
sys.path.insert(0, "./code/muse_gaiadr4brightflux")
from calio import read_cal
from est import measure_stamp, C

ROOT = "."
W = f"{ROOT}/work/muse_gaiadr4brightflux"
# saturation clip level: median peak_njy of catalogue-saturated stars in prior satbleed measurements (read-only)
sat = pd.read_csv(f"{ROOT}/work/muse_satbleed/measurements.csv", usecols=["sat", "peak_njy"])
clip = float(np.nanmedian(sat.loc[sat.sat == True, "peak_njy"]))
print("clip level (median saturated peak_njy, prior) =", clip, flush=True)

def neighbour_mask(cx, cy, nx, ny):
    mask = np.zeros((401, 401), bool)
    sel = np.where((np.abs(nx - cx) <= C + 5) & (np.abs(ny - cy) <= C + 5))[0]
    for i in sel:
        dx = int(round(nx[i] - cx)); dy = int(round(ny[i] - cy))
        if abs(dx) < 9 and abs(dy) < 9:
            continue
        y0, y1 = max(0, C + dy - 4), min(401, C + dy + 5)
        x0, x1 = max(0, C + dx - 4), min(401, C + dx + 5)
        yy, xx = np.mgrid[y0:y1, x0:x1]
        mask[y0:y1, x0:x1] |= (xx - (C + dx)) ** 2 + (yy - (C + dy)) ** 2 <= 16
    mask[C - 8:C + 9, C - 8:C + 9] = False
    return mask

exps = pd.read_csv(f"{W}/exposures_selected.csv")
rows = []
yy, xx = np.mgrid[-200:201, -200:201]
gauss = np.exp(-(xx ** 2 + yy ** 2) / (2 * 1.6 ** 2))
gauss *= 1e7 / gauss.sum()
rng = np.random.default_rng(20261213)
for filt, g in exps.groupby("filt"):
    e = g.iloc[0]
    prog, exp, det = int(e.prog), str(e.exp), 5
    lkey = "roman/public/%s/L2/%s_wfi%02d_%s_cal.asdf" % (prog, exp, det, filt)
    arr, meta = read_cal(lkey, names=("data", "dq"), nchunk=3)
    img = arr["data"].astype(float) * meta["njy_per_pix"]
    sky = float(np.nanmedian(img[np.isfinite(img)]))
    cat = pd.read_parquet(f"{ROOT}/work/transients/cat/{prog}/{exp}_{filt}.parquet")
    c = cat[cat.det.astype(int) == det]
    nx, ny = c.x_psf.to_numpy(float), c.y_psf.to_numpy(float)
    cx, cy = int(rng.integers(400, 3688)), int(rng.integers(400, 3688))
    mask = neighbour_mask(cx, cy, nx, ny)
    base = img[cy - 200:cy + 201, cx - 200:cx + 201]
    m0 = measure_stamp(base - sky, mask)
    exp_masked = measure_stamp(gauss * 1.0, mask)  # pure planted stamp through identical mask/estimator
    for lab, clipped in (("unsat", False), ("clipped", True)):
        planted = base + gauss
        if clipped:
            planted = np.minimum(planted, sky + clip)
        m1 = measure_stamp(planted - sky, mask)
        recovered = m1["F_tot"] - m0["F_tot"]
        rows.append(dict(filt=filt, prog=prog, exp=exp, det=det, case=lab, cx=cx, cy=cy,
                         injected=1e7, expected_masked_Ftot=float(exp_masked["F_tot"]),
                         recovered=float(recovered), clip_level=clip,
                         F_tot=float(m1["F_tot"])))
        print(filt, lab, "recovered/expected_masked=", recovered / exp_masked["F_tot"], flush=True)
out = pd.DataFrame(rows)
out["frac_of_expected"] = out.recovered / out.expected_masked_Ftot
out["frac_of_injected"] = out.recovered / out.injected
out.to_csv(f"{W}/planted_proof.csv", index=False)
with open(f"{W}/planted_summary.txt", "w") as f:
    f.write(f"clip level={clip:.1f} nJy/pix (median saturated peak, muse_satbleed measurements)\n")
    f.write("Method (amended 2026-12-13): Gaussian planted into a real stamp, identical neighbour mask;\n")
    f.write("recovered = F_tot(planted)-F_tot(baseline same stamp); expected = F_tot(pure Gaussian, same mask).\n")
    f.write(out.to_string(index=False) + "\n")
    u = out[out.case == "unsat"].frac_of_expected
    cl = out[out.case == "clipped"].frac_of_expected
    f.write(f"unsat frac-of-expected median={u.median():.4f} range={u.min():.4f}-{u.max():.4f} (pass if within 10% of 1)\n")
    f.write(f"clipped frac-of-expected median={cl.median():.4f} range={cl.min():.4f}-{cl.max():.4f} (expect < unsat)\n")
print(open(f"{W}/planted_summary.txt").read())
