import os
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(k, "1")
import sys
import numpy as np, pandas as pd
sys.path.insert(0, "./code/muse_gaiadr4brightflux")
from calio import read_cal

W = "./work/muse_gaiadr4brightflux"
meas = pd.read_csv(f"{W}/measurements_ratio.csv")
bright = meas[(meas.kind == "bright") & meas.quality].copy()
stamps = {}
info = []
for filt, g in bright.groupby("filt"):
    r = g.sort_values("G").iloc[0]
    prog, exp, det = int(r.prog), str(r.exp), int(r.det)
    cx, cy = int(round(r.x_psf)), int(round(r.y_psf))
    lkey = "roman/public/%s/L2/%s_wfi%02d_%s_cal.asdf" % (prog, exp, det, filt)
    arr, meta = read_cal(lkey, names=("data", "dq"), nchunk=3)
    img = arr["data"].astype(float) * meta["njy_per_pix"]
    sky = float(np.nanmedian(img[np.isfinite(img)]))
    stamp = (img[cy - 200:cy + 201, cx - 200:cx + 201] - sky).astype(np.float32)
    stamps[filt] = stamp
    info.append(f"{filt} prog={prog} exp={exp} det=wfi{det:02d} G={r.G:.2f} bp_rp={r.bp_rp:.2f} R_corr={r.R_corr:.3f} source_id={int(r.source_id)}")
    print(info[-1], stamp.shape, flush=True)
np.savez_compressed(f"{W}/example_stamps.npz", **stamps)
open(f"{W}/example_stamps_info.txt", "w").write("\n".join(info) + "\n")
print("saved", list(stamps))
