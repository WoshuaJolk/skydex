import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[v] = "1"
"""Inventory only: times, filters, catalogue footprint centres and matched-source
pixel displacements between consecutive same-filter exposures on the same date,
for program 1043 F062/F158 main-pointing (sibling deepvar) exposure list.
No latent/successor pixel flux is read here. Pointing shifts are measured from
catalogue sky positions of matched sources (astrometry only)."""
import sys, time, math, warnings
warnings.simplefilter("ignore")
import numpy as np, pandas as pd
import pyarrow.parquet as pq
from scipy.spatial import cKDTree

ROOT = "the project root"
W = ROOT + "/work/muse_1043persistence/"
CACHE = ROOT + "/work/muse_1043deepvar/cache/catcompact/"
os.makedirs(W, exist_ok=True)

def load1():
    try:
        return float(open("/proc/loadavg").read().split()[0])
    except Exception:
        return float(os.getloadavg()[0])

def gate():
    while load1() >= 40.0:
        if load1() >= 48.0:
            print("ABORT load>=48", flush=True); sys.exit(3)
        print("GATE WAIT", load1(), flush=True); time.sleep(15)

E = pd.read_csv(ROOT + "/work/muse_1043deepvar/exposures.csv", dtype={"exp": str, "filt": str})
E = E.sort_values(["mjd_mid", "filt"]).reset_index(drop=True)
print("exposures (exp-filter)", len(E), flush=True)

rows = []
for _, r in E.iterrows():
    gate()
    f = f"{CACHE}{r.exp}_{r.filt}.parquet"
    t = pq.read_table(f, columns=["ra_psf", "dec_psf", "x_psf", "y_psf", "det"])
    # exposure time from parquet schema metadata if present
    exptime = np.nan
    md = t.schema.metadata or {}
    for k in md:
        ks = k.decode(errors="ignore")
        if "effective_exposure_time" in ks or ks.endswith("exposure_time"):
            try:
                exptime = float(md[k].decode())
            except Exception:
                pass
    ra = t.column("ra_psf").to_numpy(); dec = t.column("dec_psf").to_numpy()
    ok = np.isfinite(ra) & np.isfinite(dec)
    rows.append(dict(exp=r.exp, filt=r.filt, date=r.date, mjd_mid=float(r.mjd_mid), start=r.start,
                     nrows=int(len(t)), med_ra=float(np.median(ra[ok])), med_dec=float(np.median(dec[ok])),
                     exptime_meta=float(exptime) if np.isfinite(exptime) else np.nan))
inv = pd.DataFrame(rows)
inv.to_csv(W + "inventory.csv", index=False)

# matched-source pixel displacement between consecutive same-filter,same-date exposures (per detector median, then overall median)
def loadxy(exp, filt, det):
    f = f"{CACHE}{exp}_{filt}.parquet"
    t = pq.read_table(f, columns=["ra_psf", "dec_psf", "x_psf", "y_psf", "det"])
    m = t.column("det").to_numpy() == det
    ra = t.column("ra_psf").to_numpy()[m]; dec = t.column("dec_psf").to_numpy()[m]
    x = t.column("x_psf").to_numpy()[m]; y = t.column("y_psf").to_numpy()[m]
    ok = np.isfinite(ra) & np.isfinite(dec) & np.isfinite(x) & np.isfinite(y)
    return ra[ok], dec[ok], x[ok], y[ok]

disp = []
E2 = inv.sort_values("mjd_mid").reset_index(drop=True)
for i in range(len(E2) - 1):
    a, b = E2.iloc[i], E2.iloc[i + 1]
    if a.filt != b.filt or a.date != b.date:
        continue
    dt_min = float((b.mjd_mid - a.mjd_mid) * 1440.0)
    gate()
    dxs, dys = [], []
    nmatch_tot = 0
    for det in range(1, 19):
        try:
            ra0, dec0, x0, y0 = loadxy(a.exp, a.filt, det)
            ra1, dec1, x1, y1 = loadxy(b.exp, b.filt, det)
        except Exception:
            continue
        if len(ra0) == 0 or len(ra1) == 0:
            continue
        cosd = math.cos(math.radians(float(np.median(dec0))))
        tr = cKDTree(np.c_[ra1 * cosd, dec1])
        d, j = tr.query(np.c_[ra0 * cosd, dec0], distance_upper_bound=0.5 / 3600.0)
        hit = np.isfinite(d)
        if hit.sum():
            dxs.append(x1[j[hit]] - x0[hit]); dys.append(y1[j[hit]] - y0[hit]); nmatch_tot += int(hit.sum())
    if dxs:
        dx = np.concatenate(dxs); dy = np.concatenate(dys)
        mdx, mdy = float(np.median(dx)), float(np.median(dy))
        disp.append(dict(exp_a=a.exp, exp_b=b.exp, filt=a.filt, date=a.date, dt_min=dt_min,
                         nmatch=nmatch_tot, med_dx=mdx, med_dy=mdy,
                         med_disp_px=float(np.hypot(mdx, mdy)),
                         p16_disp_px=float(np.percentile(np.hypot(dx, dy), 16)),
                         p84_disp_px=float(np.percentile(np.hypot(dx, dy), 84))))
        print(i, a.exp, "->", b.exp, a.filt, f"dt={dt_min:.2f}min disp=({mdx:.2f},{mdy:.2f}) nmatch={nmatch_tot}", flush=True)
D = pd.DataFrame(disp)
D.to_csv(W + "consecutive_displacements.csv", index=False)

with open(W + "inventory_summary.txt", "w") as fh:
    fh.write(f"exposure-filters: {len(inv)}\n")
    fh.write(f"dates: {sorted(inv.date.unique())}\n")
    fh.write(inv.groupby(["date", "filt"]).size().to_string() + "\n\n")
    fh.write("exptime_meta values: " + str(sorted(inv.exptime_meta.dropna().unique())) + "\n\n")
    if len(D):
        fh.write(D.to_string() + "\n\n")
        fh.write(f"n consecutive same-filter same-date pairs: {len(D)}\n")
        fh.write(f"dt_min: min {D.dt_min.min():.3f} med {D.dt_min.median():.3f} max {D.dt_min.max():.3f}\n")
        fh.write(f"med_disp_px: min {D.med_disp_px.min():.3f} med {D.med_disp_px.median():.3f} max {D.med_disp_px.max():.3f}\n")
        fh.write(f"pairs with med_disp_px>5: {(D.med_disp_px>5).sum()}, >20: {(D.med_disp_px>20).sum()}, <=2: {(D.med_disp_px<=2).sum()}\n")
print(open(W + "inventory_summary.txt").read())
print("DONE inventory", flush=True)
