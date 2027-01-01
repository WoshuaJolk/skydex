import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[v] = "1"
"""Inventory part 2 (astrometry/times only): matched-source displacements and
footprint-centre shifts for (i) cross-filter steps within a visit block,
(ii) same-date later-block steps, (iii) same-filter first-to-first steps
between consecutive dates. No latent flux is measured."""
import sys, time, math, warnings
warnings.simplefilter("ignore")
import numpy as np, pandas as pd
import pyarrow.parquet as pq
from scipy.spatial import cKDTree

ROOT = "the project root"
W = ROOT + "/work/muse_1043persistence/"
CACHE = ROOT + "/work/muse_1043deepvar/cache/catcompact/"

def load1():
    try: return float(open("/proc/loadavg").read().split()[0])
    except Exception: return float(os.getloadavg()[0])

def gate():
    while load1() >= 40.0:
        if load1() >= 48.0:
            print("ABORT load>=48", flush=True); sys.exit(3)
        print("GATE WAIT", load1(), flush=True); time.sleep(15)

I = pd.read_csv(W + "inventory.csv")
I = I.sort_values("mjd_mid").reset_index(drop=True)
# main-pointing filter: exclude the stray 2026-09-21 f062 at ra~270 (footprint centre far from 294.3,46.45)
I["main"] = (np.hypot((I.med_ra - 294.35) * np.cos(np.radians(46.45)), I.med_dec - 46.45) < 0.35)
print("main exposures", int(I.main.sum()), "non-main", int((~I.main).sum()), flush=True)
print(I[~I.main][["exp", "filt", "date", "med_ra", "med_dec"]].to_string(), flush=True)
M = I[I.main].reset_index(drop=True)

def loadxy(exp, filt, det):
    f = f"{CACHE}{exp}_{filt}.parquet"
    t = pq.read_table(f, columns=["ra_psf", "dec_psf", "x_psf", "y_psf", "det"])
    m = t.column("det").to_numpy() == det
    ra = t.column("ra_psf").to_numpy()[m]; dec = t.column("dec_psf").to_numpy()[m]
    x = t.column("x_psf").to_numpy()[m]; y = t.column("y_psf").to_numpy()[m]
    ok = np.isfinite(ra) & np.isfinite(dec) & np.isfinite(x) & np.isfinite(y)
    return ra[ok], dec[ok], x[ok], y[ok]

def pair_disp(a, b):
    """a,b inventory rows. Returns dict with footprint shift and same-detector matched pixel displacement."""
    cosd = math.cos(math.radians(46.45))
    dra = (float(b.med_ra) - float(a.med_ra)) * cosd * 3600.0
    ddec = (float(b.med_dec) - float(a.med_dec)) * 3600.0
    gate()
    dxs, dys = [], []
    nm = 0
    for det in range(1, 19):
        try:
            ra0, dec0, x0, y0 = loadxy(a.exp, a.filt, det)
            ra1, dec1, x1, y1 = loadxy(b.exp, b.filt, det)
        except Exception:
            continue
        if len(ra0) == 0 or len(ra1) == 0:
            continue
        tr = cKDTree(np.c_[ra1 * cosd, dec1])
        d, j = tr.query(np.c_[ra0 * cosd, dec0], distance_upper_bound=0.5 / 3600.0)
        hit = np.isfinite(d)
        if hit.sum():
            dxs.append(x1[j[hit]] - x0[hit]); dys.append(y1[j[hit]] - y0[hit]); nm += int(hit.sum())
    out = dict(foot_dra_arcsec=float(dra), foot_ddec_arcsec=float(ddec),
               foot_shift_arcsec=float(np.hypot(dra, ddec)), nmatch_samedet=nm)
    if dxs:
        dx = np.concatenate(dxs); dy = np.concatenate(dys)
        out.update(med_dx=float(np.median(dx)), med_dy=float(np.median(dy)),
                   med_disp_px=float(np.hypot(np.median(dx), np.median(dy))))
    else:
        out.update(med_dx=np.nan, med_dy=np.nan, med_disp_px=np.nan)
    return out

rows = []
# (i) cross-filter step within visit: consecutive in time, same date, filt f062_0004 -> f158_0001 pattern: use time-consecutive pairs with different filt and gap<30min
for i in range(len(M) - 1):
    a, b = M.iloc[i], M.iloc[i + 1]
    dt = float((b.mjd_mid - a.mjd_mid) * 1440.0)
    if a.date == b.date and a.filt != b.filt and dt < 30:
        r = pair_disp(a, b)
        rows.append(dict(kind="crossfilter_within_visit", exp_a=a.exp, filt_a=a.filt, exp_b=b.exp, filt_b=b.filt,
                         date_a=a.date, date_b=b.date, dt_min=dt, **r))
        print(rows[-1], flush=True)
# (ii) same-date later block: consecutive in time, same date, gap 30min-3h (any filt)
for i in range(len(M) - 1):
    a, b = M.iloc[i], M.iloc[i + 1]
    dt = float((b.mjd_mid - a.mjd_mid) * 1440.0)
    if a.date == b.date and 30 <= dt < 180:
        r = pair_disp(a, b)
        rows.append(dict(kind="samedate_blockstep", exp_a=a.exp, filt_a=a.filt, exp_b=b.exp, filt_b=b.filt,
                         date_a=a.date, date_b=b.date, dt_min=dt, **r))
        print(rows[-1], flush=True)
# (iii) same-filter first-to-first between consecutive dates (main pointing)
dates = sorted(M.date.unique())
for f in ("f062", "f158"):
    firsts = []
    for d in dates:
        g = M[(M.date == d) & (M.filt == f)].sort_values("mjd_mid")
        if len(g):
            firsts.append(g.iloc[0])
    for i in range(len(firsts) - 1):
        a, b = firsts[i], firsts[i + 1]
        dt = float((b.mjd_mid - a.mjd_mid) * 1440.0)
        r = pair_disp(a, b)
        rows.append(dict(kind="crossdate_firstfirst_samefilt", exp_a=a.exp, filt_a=a.filt, exp_b=b.exp, filt_b=b.filt,
                         date_a=a.date, date_b=b.date, dt_min=dt, **r))
        print(rows[-1], flush=True)
# (iv) last-of-date (f158_0004 of last block) -> first-of-next-date (f062_0001): time-consecutive across dates, gap<60h
for i in range(len(M) - 1):
    a, b = M.iloc[i], M.iloc[i + 1]
    dt = float((b.mjd_mid - a.mjd_mid) * 1440.0)
    if a.date != b.date and dt < 60 * 60:
        r = pair_disp(a, b)
        rows.append(dict(kind="crossdate_lastfirst", exp_a=a.exp, filt_a=a.filt, exp_b=b.exp, filt_b=b.filt,
                         date_a=a.date, date_b=b.date, dt_min=dt, **r))
        print(rows[-1], flush=True)

D = pd.DataFrame(rows)
D.to_csv(W + "pair_displacements.csv", index=False)
with open(W + "pair_displacements_summary.txt", "w") as fh:
    fh.write(D.groupby("kind").agg(n=("kind", "size"), dt_min_med=("dt_min", "median"),
                                   foot_med=("foot_shift_arcsec", "median"), foot_min=("foot_shift_arcsec", "min"),
                                   foot_max=("foot_shift_arcsec", "max"), disp_med=("med_disp_px", "median")).to_string() + "\n\n")
    fh.write(D.to_string() + "\n")
print(open(W + "pair_displacements_summary.txt").read()[:4000], flush=True)
print("DONE 00b", flush=True)
