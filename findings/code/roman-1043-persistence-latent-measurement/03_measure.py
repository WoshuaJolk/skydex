import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[v] = "1"
# Forced L2 aperture photometry at predecessor pixels (frozen RULES.md).
# Header above the jobs-dict line is reused by 03b_planted.py.
import sys, time, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from calio import read_cal
from scipy.spatial import cKDTree
ROOT = "the project root"; W = ROOT + "/work/muse_1043persistence/"
TARG = pd.read_csv(W + "targets.csv", dtype={"pair_id": str, "succ1_exp": str, "succ2_exp": str})
OUT = W + "measurements.csv"

def load1():
    try: return float(open("/proc/loadavg").read().split()[0])
    except Exception: return float(os.getloadavg()[0])

def gate():
    while True:
        L = load1()
        if L >= 48.0:
            print("ABORT load>=48 at gate", L, flush=True); sys.exit(3)
        if L < 40.0:
            return L
        print("GATE WAIT load", L, flush=True); time.sleep(15)

def catxy(exp, filt, det):
    f = "%scatxy/%s_%s_wfi%02d.npy" % (W, exp, filt, det)
    if not os.path.exists(f): return np.empty((0, 2))
    return np.load(f).astype(float)

def measure(data, dq, x, y, njy, cat_tree):
    H, Wd = data.shape
    if not (16 < x < Wd - 17 and 16 < y < H - 17):
        return dict(flux02=np.nan, err02=np.nan, flux04=np.nan, err04=np.nan, ndq=-1, edge=1, sky=np.nan, nsig_pix=np.nan, npix02=0, npix04=0)
    ix, iy = int(round(x)), int(round(y))
    ys, xs = np.mgrid[iy - 16:iy + 17, ix - 16:ix + 17]
    rr = np.hypot(xs - ix, ys - iy); ann = (rr >= 10) & (rr < 16)
    excl = np.zeros(ann.shape, bool)
    if cat_tree is not None and len(cat_tree.data):
        near = cat_tree.query_ball_point([x, y], 19.0)
        for j in near:
            cx, cy = cat_tree.data[j]; excl |= np.hypot(xs - cx, ys - cy) < 3.0
    vals = data[iy - 16:iy + 17, ix - 16:ix + 17][ann & ~excl].astype(float); vals = vals[np.isfinite(vals)]
    if len(vals) < 50:
        return dict(flux02=np.nan, err02=np.nan, flux04=np.nan, err04=np.nan, ndq=-1, edge=0, sky=np.nan, nsig_pix=np.nan, npix02=0, npix04=0)
    med = np.median(vals)
    for _ in range(2):
        mad = np.median(np.abs(vals - med)); keep = np.abs(vals - med) < 3 * max(1.4826 * mad, 1e-9); vals = vals[keep]; med = np.median(vals)
    sig = 1.4826 * np.median(np.abs(vals - med))
    sky = float(np.mean(vals)); nann = len(vals)  # clipped MEAN sky frozen in RULES.md
    out = {}
    for lab, r in (("02", 1.818), ("04", 3.636)):
        m = np.hypot(xs - x, ys - y) <= r
        s = np.nansum((data[iy - 16:iy + 17, ix - 16:ix + 17][m] - sky))
        npix = int(m.sum()); err = sig * np.sqrt(npix + npix * npix / max(nann, 1))
        out["flux" + lab] = float(s * njy); out["err" + lab] = float(err * njy); out["npix" + lab] = npix
    m2 = np.hypot(xs - x, ys - y) <= 1.818
    out["ndq"] = int((dq[iy - 16:iy + 17, ix - 16:ix + 17][m2] != 0).sum()); out["edge"] = 0
    out["sky"] = sky * njy; out["nsig_pix"] = float(sig * njy)
    return out

jobs = {}
def add(key, row): jobs.setdefault(key, []).append(row)
for tid, r in TARG.iterrows():
    for lag, ecol, fcol in [(1, "succ1_exp", "succ1_filt"), (2, "succ2_exp", "succ2_filt")]:
        exp = r[ecol]
        if pd.isna(exp) or exp == "": continue
        shifts = [("centre", (0, 0))]
        if lag == 1: shifts += [("shiftA", (37, -29)), ("shiftB", (-29, 41))]
        for lab, (dx, dy) in shifts:
            add((str(exp), str(r[fcol]), int(r["det"])),
                dict(samp=str(r["samp"]), pair_id=str(r["pair_id"]), target_row=int(tid), lag=lag, pos=lab,
                     x=float(r["x"] + dx), y=float(r["y"] + dy)))
done = set()
if os.path.exists(OUT):
    d = pd.read_csv(OUT, usecols=["succ_exp", "succ_filt", "det"])
    done = set(zip(d.succ_exp.astype(str), d.succ_filt.astype(str), d.det.astype(int)))
    print("resume: %d images already done" % len(done), flush=True)
keys = sorted([k for k in jobs if k not in done])
print("images todo", len(keys), "measurements todo", sum(len(jobs[k]) for k in keys), flush=True)
for ik, key in enumerate(keys):
    L = gate()
    exp, filt, det = key
    lkey = "roman/public/1043/L2/%s_wfi%02d_%s_cal.asdf" % (exp, det, filt)
    t0 = time.time()
    try:
        arr, meta = read_cal(lkey, names=("data", "dq"), nchunk=3)
    except Exception as e:
        print("FAILED", key, repr(e)[:160], flush=True); continue
    data = arr["data"].astype(float); dq = arr["dq"]; njy = float(meta["njy_per_pix"])
    cxy = catxy(exp, filt, det); tree = cKDTree(cxy) if len(cxy) else None
    rows = []
    for r in jobs[key]:
        mm = measure(data, dq, r["x"], r["y"], njy, tree)
        rows.append(dict(succ_exp=exp, succ_filt=filt, det=det, samp=r["samp"], pair_id=r["pair_id"],
                         target_row=r["target_row"], lag=r["lag"], pos=r["pos"], x=r["x"], y=r["y"],
                         njy_per_pix=njy, **mm))
    pd.DataFrame(rows).to_csv(OUT, mode="a", header=not os.path.exists(OUT), index=False)
    print("%d/%d %s %s wfi%02d n=%d %.1fs load=%s gate_load=%.1f" % (ik + 1, len(keys), exp, filt, det, len(rows), time.time() - t0, load1(), L), flush=True)
    del data, dq, arr
print("DONE measure", flush=True)
