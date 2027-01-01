import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[v] = "1"
"""Inventory part 3: time-consecutive main-pointing F062/F158 pairs with
30 min <= gap < 48 h (astrometry only), to complete the separated-pair census."""
import sys, time, math, warnings
warnings.simplefilter("ignore")
import numpy as np, pandas as pd
import pyarrow.parquet as pq
from scipy.spatial import cKDTree
ROOT = "the project root"; W = ROOT + "/work/muse_1043persistence/"
CACHE = ROOT + "/work/muse_1043deepvar/cache/catcompact/"
def load1():
    try: return float(open("/proc/loadavg").read().split()[0])
    except Exception: return float(os.getloadavg()[0])
def gate():
    while load1() >= 40.0:
        if load1() >= 48.0: print("ABORT", flush=True); sys.exit(3)
        print("GATE WAIT", load1(), flush=True); time.sleep(15)
I = pd.read_csv(W + "inventory.csv").sort_values("mjd_mid").reset_index(drop=True)
I["main"] = (np.hypot((I.med_ra - 294.35) * np.cos(np.radians(46.45)), I.med_dec - 46.45) < 0.35)
M = I[I.main].reset_index(drop=True)
def loadxy(exp, filt, det):
    t = pq.read_table(f"{CACHE}{exp}_{filt}.parquet", columns=["ra_psf", "dec_psf", "x_psf", "y_psf", "det"])
    m = t.column("det").to_numpy() == det
    ra = t.column("ra_psf").to_numpy()[m]; dec = t.column("dec_psf").to_numpy()[m]
    x = t.column("x_psf").to_numpy()[m]; y = t.column("y_psf").to_numpy()[m]
    ok = np.isfinite(ra) & np.isfinite(dec) & np.isfinite(x) & np.isfinite(y)
    return ra[ok], dec[ok], x[ok], y[ok]
rows = []
for i in range(len(M) - 1):
    a, b = M.iloc[i], M.iloc[i + 1]
    dt = float((b.mjd_mid - a.mjd_mid) * 1440.0)
    if not (30 <= dt < 2880):
        continue
    gate()
    cosd = math.cos(math.radians(46.45)); dxs, dys = [], []; nm = 0
    for det in range(1, 19):
        try:
            ra0, dec0, x0, y0 = loadxy(a.exp, a.filt, det); ra1, dec1, x1, y1 = loadxy(b.exp, b.filt, det)
        except Exception:
            continue
        if len(ra0) == 0 or len(ra1) == 0: continue
        tr = cKDTree(np.c_[ra1 * cosd, dec1])
        d, j = tr.query(np.c_[ra0 * cosd, dec0], distance_upper_bound=0.5 / 3600.0)
        hit = np.isfinite(d)
        if hit.sum():
            dxs.append(x1[j[hit]] - x0[hit]); dys.append(y1[j[hit]] - y0[hit]); nm += int(hit.sum())
    if dxs:
        dx = np.concatenate(dxs); dy = np.concatenate(dys)
        r = dict(exp_a=a.exp, filt_a=a.filt, exp_b=b.exp, filt_b=b.filt, date_a=a.date, date_b=b.date, dt_min=dt,
                 nmatch=nm, med_dx=float(np.median(dx)), med_dy=float(np.median(dy)),
                 med_disp_px=float(np.hypot(np.median(dx), np.median(dy))))
    else:
        r = dict(exp_a=a.exp, filt_a=a.filt, exp_b=b.exp, filt_b=b.filt, date_a=a.date, date_b=b.date, dt_min=dt,
                 nmatch=0, med_dx=np.nan, med_dy=np.nan, med_disp_px=np.nan)
    rows.append(r); print(r, flush=True)
pd.DataFrame(rows).to_csv(W + "longpairs.csv", index=False)
print("DONE 00c n=", len(rows), flush=True)
