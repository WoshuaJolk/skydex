"""02_measure.py — L2 forced photometry of latent positions for program 1062 (EDFS).
Implements the frozen measurement rules (work/muse_edfpersistence/RULES.md, 2026-12-14):
calio HTTP-range reads (nothing written to disk), ap02/ap04-equivalent apertures,
3-sigma-clipped annulus sky excluding catalogue sources, shifted-pixel negative
controls at every target and lag, far-lag nulls (lag=3) on rotating detector blocks,
positive controls at lag-1, finite-stamp planted proof on the first image.
Resumable: images already present in measurements.csv are skipped.
"""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[v] = "1"
import sys, time, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from calio import read_cal
from scipy.spatial import cKDTree

ROOT = os.environ.get("SKY_ROOT", ".")
W = ROOT + "/work/muse_edfpersistence/"
CAT = ROOT + "/work/transients/cat/1062/"
TARG = pd.read_csv(W + "targets.csv")
PAIRS = pd.read_csv(W + "pairs.csv").set_index("pair_id")
CTRL = pd.read_csv(W + "controls_targets.csv")
OUT = W + "measurements.csv"

def catxy(exp, filt, det):
    f = "%s%s_%s.parquet" % (CAT, exp, filt)
    if not os.path.exists(f):
        return np.empty((0, 2))
    t = pd.read_parquet(f, columns=["det", "x_psf", "y_psf"])
    t = t[(t.det == det) & np.isfinite(t.x_psf) & np.isfinite(t.y_psf)]
    return np.c_[t.x_psf, t.y_psf]

def measure(data, dq, x, y, njy, cat_tree):
    H, Wd = data.shape
    if not (16 < x < Wd - 17 and 16 < y < H - 17):
        return dict(flux02=np.nan, err02=np.nan, flux04=np.nan, err04=np.nan, ndq=-1, edge=1,
                    sky=np.nan, nsig_pix=np.nan, npix02=0)
    ix, iy = int(round(x)), int(round(y))
    ys, xs = np.mgrid[iy - 16:iy + 17, ix - 16:ix + 17]
    rr = np.hypot(xs - ix, ys - iy)
    ann = (rr >= 10) & (rr < 16)
    excl = np.zeros(ann.shape, bool)
    if cat_tree is not None and len(cat_tree.data):
        near = cat_tree.query_ball_point([x, y], 19.0)
        for j in near:
            cx, cy = cat_tree.data[j]
            excl |= np.hypot(xs - cx, ys - cy) < 3.0
    vals = data[iy - 16:iy + 17, ix - 16:ix + 17][ann & ~excl].astype(float)
    vals = vals[np.isfinite(vals)]
    if len(vals) < 50:
        return dict(flux02=np.nan, err02=np.nan, flux04=np.nan, err04=np.nan, ndq=-1, edge=0,
                    sky=np.nan, nsig_pix=np.nan, npix02=0)
    med = np.median(vals)
    for _ in range(2):
        mad = np.median(np.abs(vals - med))
        keep = np.abs(vals - med) < 3 * max(1.4826 * mad, 1e-9)
        vals = vals[keep]
        med = np.median(vals)
    sig = 1.4826 * np.median(np.abs(vals - med))
    sky = float(med)
    nann = len(vals)
    out = {}
    for lab, r in (("02", 1.818), ("04", 3.636)):
        m = np.hypot(xs - x, ys - y) <= r
        s = np.nansum((data[iy - 16:iy + 17, ix - 16:ix + 17][m] - sky))
        npix = int(m.sum())
        err = sig * np.sqrt(npix + npix * npix / max(nann, 1))
        out["flux" + lab] = float(s * njy)
        out["err" + lab] = float(err * njy)
        out["npix" + lab] = npix
    m2 = np.hypot(xs - x, ys - y) <= 1.818
    out["ndq"] = int((dq[iy - 16:iy + 17, ix - 16:ix + 17][m2] != 0).sum())
    out["edge"] = 0
    out["sky"] = sky * njy
    out["nsig_pix"] = float(sig * njy)
    return out

# ---------- build jobs grouped by image (exp, det) ----------
jobs = {}
def add(exp, filt, det, row):
    jobs.setdefault((str(exp), str(filt), int(det)), []).append(row)

for tid, r in TARG.iterrows():
    pr = PAIRS.loc[r.pair_id]
    far_dets = [int(x) for x in str(pr.farlag_dets).split(",") if x and x != "nan"]
    for lag, col in [(1, "lag1_exp"), (2, "lag2_exp"), (3, "farlag_exp")]:
        exp = pr[col]
        if lag == 3 and (not r.has_far or int(r.det) not in far_dets):
            continue
        if pd.isna(exp) or str(exp) == "nan" or exp == "":
            continue
        for lab, (dx, dy) in [("centre", (0, 0)), ("shiftA", (37, -29)), ("shiftB", (-29, 41))]:
            add(exp, r.filt, r.det, dict(kind="target", target_row=int(tid), lag=lag, shift=lab,
                                         x=float(r.x + dx), y=float(r.y + dy)))
# positive controls: lag-1 centre
ctrl_lag1 = {}
for tid, r in CTRL.iterrows():
    pr = PAIRS.loc[r.pair_id]
    add(pr.lag1_exp, r.filt, r.det, dict(kind="control", target_row=int(tid), lag=1, shift="centre",
                                         x=float(r.x), y=float(r.y)))

done = set()
if os.path.exists(OUT):
    d = pd.read_csv(OUT, usecols=["succ_exp", "det"])
    done = set(zip(d.succ_exp.astype(str), d.det.astype(int)))
    print("resume: %d images already done" % len(done), flush=True)
keys = sorted([k for k in jobs if (k[0], k[2]) not in done])
print("images todo %d, measurements todo %d" % (len(keys), sum(len(jobs[k]) for k in keys)), flush=True)
MAXIMG = int(os.environ.get("MAXIMG", "0"))  # smoke-test knob: stop after this many images

planted_done = os.path.exists(W + "planted_proof.csv")
planted = []
for ik, (exp, filt, det) in enumerate(keys):
    lkey = "roman/public/1062/L2/%s_wfi%02d_%s_cal.asdf" % (exp, det, filt)
    t0 = time.time()
    try:
        arr, meta = read_cal(lkey, names=("data", "dq"), nchunk=3)
    except Exception as e:
        print("FAILED", exp, det, repr(e)[:120], flush=True)
        continue
    data = arr["data"].astype(float)
    dq = arr["dq"]
    njy = float(meta["njy_per_pix"])
    cxy = catxy(exp, filt, det)
    tree = cKDTree(cxy) if len(cxy) else None
    # planted proof on the first image (finite stamp required)
    if ik == 0 and not planted_done:
        rngp = np.random.default_rng(7)
        if len(cxy):
            cand = cxy[(cxy[:, 0] > 100) & (cxy[:, 0] < 3988) & (cxy[:, 1] > 100) & (cxy[:, 1] < 3988)]
            dd, _ = tree.query(cand, k=2)
            cand = cand[dd[:, 1] > 25]
            si = 0
            while len(planted) < 10 and si < len(cand) and si < 200:
                cx, cy = cand[si]; si += 1
                ix, iy = int(round(cx)), int(round(cy))
                stamp = data[iy - 10:iy + 11, ix - 10:ix + 11].copy()
                if not np.isfinite(stamp).all():
                    continue
                stamp = stamp - np.median(stamp)
                yy, xx = np.mgrid[iy - 10:iy + 11, ix - 10:ix + 11]
                m = np.hypot(xx - cx, yy - cy) <= 1.818
                base_ap = float(np.sum(stamp[m]) * njy)
                if not np.isfinite(base_ap) or base_ap == 0:
                    continue
                tries = 0
                while len(planted) < 10 and tries < 500:
                    tries += 1
                    px, py = rngp.uniform(60, 4028, 2)
                    if tree.query([px, py], k=1)[0] < 30:
                        continue
                    scale = rngp.uniform(0.2, 2.0)
                    inj = data.copy()
                    jx, jy = int(round(px)), int(round(py))
                    inj[jy - 10:jy + 11, jx - 10:jx + 11] += stamp * scale
                    exp_ap = base_ap * scale
                    mm = measure(inj, dq, float(px), float(py), njy, tree)
                    planted.append(dict(x=float(px), y=float(py), expected_nJy=float(exp_ap),
                                        measured_nJy=float(mm["flux02"]), err_nJy=float(mm["err02"])))
            pd.DataFrame(planted).to_csv(W + "planted_proof.csv", index=False)
            if planted:
                rvec = np.array([p["measured_nJy"] / p["expected_nJy"] for p in planted])
                print("planted proof: n=%d median=%.3f 16-84=[%.3f,%.3f] on %s wfi%02d" % (
                    len(planted), float(np.median(rvec)), *np.percentile(rvec, [16, 84]), exp, det), flush=True)
            else:
                print("planted proof: NO VALID STAMP FOUND on first image", flush=True)
    rows = []
    for r in jobs[(exp, filt, det)]:
        mm = measure(data, dq, r["x"], r["y"], njy, tree)
        rows.append(dict(succ_exp=exp, filt=filt, det=det, kind=r["kind"], target_row=r["target_row"],
                         lag=r["lag"], shift=r["shift"], x=r["x"], y=r["y"], njy_per_pix=njy, **mm))
    df = pd.DataFrame(rows)
    df.to_csv(OUT, mode="a", header=not os.path.exists(OUT), index=False)
    print("%d/%d %s wfi%02d n=%d %.1fs load=%s" % (ik + 1, len(keys), exp, det, len(rows),
          time.time() - t0, open("/proc/loadavg").read().split()[0]), flush=True)
    del data, dq, arr
    if MAXIMG and ik + 1 >= MAXIMG:
        print("MAXIMG %d reached, stopping (smoke test)" % MAXIMG, flush=True)
        break
print("DONE", flush=True)
