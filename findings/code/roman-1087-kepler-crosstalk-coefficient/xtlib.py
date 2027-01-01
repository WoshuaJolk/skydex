import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[v] = "1"
import numpy as np
from scipy import ndimage

EXPS = ["r0108701001001001001_0001", "r0108702029001001012_0001"]
FAMS_INTRA = ["ALT-A", "ALT-B", "SAME", "MIRR"]
DY_CTRL = [37, -37, 101, -101]
FAMS_INTER = ["SAMEPOS", "XMIRR", "YMIRR", "XYMIRR"]
INTER_SHIFTS = [(37, 101), (-101, 37)]  # CSR-1, CSR-2 applied to aggressor coords
NSTAT = 8  # Savw, Saaw, Svw, Sw, n_use, n_tot, sum_v, sum_v_over_a


def load1():
    try:
        return float(open("/proc/loadavg").read().split()[0])
    except Exception:
        return 0.0


def gate_or_exit(tag):
    L = load1()
    if L >= 48:
        print("GATE load>=48 never-start", tag, L, flush=True)
        raise SystemExit(4)
    if L >= 40:
        print("GATE load>=40 wait", tag, L, "exit3 (rerun resumes)", flush=True)
        raise SystemExit(3)
    return L


def fetch_frame(exp, det):
    import asdf
    key = "roman/public/1087/L2/%s_wfi%02d_f146_cal.asdf" % (exp, det)
    url = "https://stpubdata.s3.amazonaws.com/" + key
    try:
        import calio
        arr, meta = calio.read_cal(key, nchunk=4)
        return (np.asarray(arr["data"], dtype=np.float32).copy(),
                np.asarray(arr["err"], dtype=np.float32).copy(),
                np.asarray(arr["dq"]).copy(),
                float(meta["exptime"]), "calio-range")
    except Exception as e:
        print("calio-range failed", key, type(e).__name__, str(e)[:160], "fallback remote asdf", flush=True)
    try:
        with asdf.open(url) as af:
            r = af.tree["roman"]
            sci = np.asarray(r["data"], dtype=np.float32).copy()
            err = np.asarray(r["err"], dtype=np.float32).copy()
            dq = np.asarray(r["dq"]).copy()
            exptime = float(r["meta"]["exposure"]["effective_exposure_time"])
        return sci, err, dq, exptime, "remote"
    except Exception as e:
        print("remote failed", key, type(e).__name__, str(e)[:160], "fallback full download", flush=True)
        import sys
        sys.path.insert(0, "code")
        from s3util import get
        dest = "work/muse_kepcrosstalk/tmp_cal.asdf"
        if os.path.exists(dest):
            os.remove(dest)
        get(key, dest)
        with asdf.open(dest, memmap=True) as af:
            r = af.tree["roman"]
            sci = np.asarray(r["data"], dtype=np.float32).copy()
            err = np.asarray(r["err"], dtype=np.float32).copy()
            dq = np.asarray(r["dq"]).copy()
            exptime = float(r["meta"]["exposure"]["effective_exposure_time"])
        os.remove(dest)
        return sci, err, dq, exptime, "full"


def block_median(a, bs=128):
    h, w = a.shape
    ph = ((h + bs - 1) // bs) * bs
    pw = ((w + bs - 1) // bs) * bs
    ap = np.pad(np.asarray(a, dtype=np.float64), ((0, ph - h), (0, pw - w)), mode="edge")
    r = ap.reshape(ph // bs, bs, pw // bs, bs)
    med = np.nanmedian(r, axis=(1, 3))
    return np.repeat(np.repeat(med, bs, axis=0), bs, axis=1)[:h, :w]


def sat_dilated(dq, iters=3):
    sat = (dq.astype(np.uint64) & np.uint64(2)) != 0
    return ndimage.binary_dilation(sat, structure=np.ones((3, 3), dtype=bool), iterations=iters)


def extract_aggressors(sci, err, dq, bg):
    sat = (dq.astype(np.uint64) & np.uint64(2)) != 0
    finite = np.isfinite(sci) & np.isfinite(err) & (err > 0)
    exc = np.asarray(sci, dtype=np.float64) - bg
    m = sat & finite & (exc > 0)
    m[:20, :] = False
    m[-20:, :] = False
    m[:, :20] = False
    m[:, -20:] = False
    yy, xx = np.nonzero(m)
    lab, nlab = ndimage.label(sat, structure=np.ones((3, 3), dtype=int))
    clus = lab[yy, xx].astype(np.int32) if len(yy) else np.zeros(0, dtype=np.int32)
    del lab
    return dict(x=xx.astype(np.int32), y=yy.astype(np.int32),
                a=exc[yy, xx].astype(np.float64), clus=clus,
                n_sat_total=int(sat.sum()), n_lab=int(nlab))


def _statsums(a, v, sig, use):
    au = a[use]; vu = v[use]; su = sig[use]
    w = 1.0 / (su * su)
    return (float(np.sum(au * vu * w)), float(np.sum(au * au * w)), float(np.sum(vu * w)),
            float(np.sum(w)), float(int(use.sum())), float(len(a)),
            float(np.sum(vu)), float(np.sum(vu / np.maximum(au, 1e-30))))


def intra_aggregates(sci, err, dq, bg, satdil, ax, ay, aa, parity):
    """agg shape (32,32,4,5,2,NSTAT): [c,ch,fam,ctrl,parity,stat].
    ctrl 0 = real row, 1..4 = DY_CTRL shifts."""
    H, W = sci.shape
    agg = np.zeros((32, 32, 4, 5, 2, NSTAT))
    if len(ax) == 0:
        return agg
    sci64 = sci.astype(np.float64, copy=False)
    err64 = err.astype(np.float64, copy=False)
    dqz = (dq == 0)
    fin = np.isfinite(sci) & np.isfinite(err) & (err > 0)
    c = (ax + 4) // 128
    o = (ax + 4) % 128
    for ch in range(32):
        sel = (c != ch)
        if not np.any(sel):
            continue
        cs = c[sel]; os_ = o[sel]; ys = ay[sel]; av = aa[sel]; par = parity[sel]
        g = (cs * 2 + par).astype(int)  # 0..63
        ntot_g = np.bincount(g, minlength=64).astype(float)
        for fi, fam in enumerate(FAMS_INTRA):
            if fam == "ALT-A":
                off = np.where(((ch - cs) % 2) == 0, os_, 127 - os_)
            elif fam == "ALT-B":
                off = np.where(((ch - cs) % 2) == 0, 127 - os_, os_)
            elif fam == "SAME":
                off = os_
            else:
                off = 127 - os_
            vx0 = 128 * ch + off - 4
            for ci, dy in enumerate([0] + DY_CTRL):
                vy = ys + dy
                vx = vx0
                inb = (vy >= 0) & (vy < H) & (vx >= 0) & (vx < W)
                # default zero contributions; fill in-bounds usable
                Savw = np.zeros(len(av)); Saaw = np.zeros(len(av)); Svw = np.zeros(len(av))
                Sw = np.zeros(len(av)); SV = np.zeros(len(av)); SVOA = np.zeros(len(av)); USE = np.zeros(len(av))
                if np.any(inb):
                    yy2 = vy[inb]; xx2 = vx[inb]
                    v = sci64[yy2, xx2] - bg[yy2, xx2]
                    sg = err64[yy2, xx2]
                    use = fin[yy2, xx2] & dqz[yy2, xx2] & (~satdil[yy2, xx2]) & (sg > 0) & np.isfinite(v)
                    idx = np.nonzero(inb)[0][use]
                    if len(idx):
                        au = av[idx]; vu = v[use]; su = sg[use]; w = 1.0 / (su * su)
                        Savw[idx] = au * vu * w; Saaw[idx] = au * au * w; Svw[idx] = vu * w
                        Sw[idx] = w; SV[idx] = vu; SVOA[idx] = vu / np.maximum(au, 1e-30); USE[idx] = 1.0
                out = np.empty((32, 2, NSTAT))
                out[:, :, 0] = np.bincount(g, weights=Savw, minlength=64).reshape(32, 2)
                out[:, :, 1] = np.bincount(g, weights=Saaw, minlength=64).reshape(32, 2)
                out[:, :, 2] = np.bincount(g, weights=Svw, minlength=64).reshape(32, 2)
                out[:, :, 3] = np.bincount(g, weights=Sw, minlength=64).reshape(32, 2)
                out[:, :, 4] = np.bincount(g, weights=USE, minlength=64).reshape(32, 2)
                out[:, :, 5] = ntot_g.reshape(32, 2)
                out[:, :, 6] = np.bincount(g, weights=SV, minlength=64).reshape(32, 2)
                out[:, :, 7] = np.bincount(g, weights=SVOA, minlength=64).reshape(32, 2)
                agg[:, ch, fi, ci, :, :] = out
    return agg


def inter_transform(fam, x, y, W=4088):
    if fam == "SAMEPOS":
        return x, y
    if fam == "XMIRR":
        return (W - 1 - x), y
    if fam == "YMIRR":
        return x, (W - 1 - y)
    return (W - 1 - x), (W - 1 - y)


def inter_aggregates_vsci(sci, err, dq, bg, satdil, ax, ay, aa):
    """One victim detector image vs aggressors from ONE other detector.
    Returns agg shape (4,3,NSTAT); ctrl0 real, 1..2 shifts."""
    H, W = sci.shape
    agg = np.zeros((4, 3, NSTAT))
    if len(ax) == 0:
        return agg
    sci64 = sci.astype(np.float64, copy=False)
    err64 = err.astype(np.float64, copy=False)
    dqz = (dq == 0)
    fin = np.isfinite(sci) & np.isfinite(err) & (err > 0)
    for fi, fam in enumerate(FAMS_INTER):
        for ci in range(3):
            if ci == 0:
                sx, sy = ax, ay
            else:
                dx, dy = INTER_SHIFTS[ci - 1]
                sx, sy = ax + dx, ay + dy
            vx, vy = inter_transform(fam, sx, sy, W)
            inb = (vy >= 0) & (vy < H) & (vx >= 0) & (vx < W)
            if not np.any(inb):
                agg[fi, ci, 5] += float(len(ax))
                continue
            yy2 = vy[inb]; xx2 = vx[inb]
            v = sci64[yy2, xx2] - bg[yy2, xx2]
            sg = err64[yy2, xx2]
            use = fin[yy2, xx2] & dqz[yy2, xx2] & (~satdil[yy2, xx2]) & (sg > 0) & np.isfinite(v)
            s = _statsums(aa[inb], v, sg, use)
            agg[fi, ci, :] += np.array(s)
            agg[fi, ci, 5] += float(len(ax) - int(inb.sum()))  # out-of-bounds attempts
    return agg


def coef_from_agg(agg):
    Savw = agg[..., 0]; Saaw = agg[..., 1]
    with np.errstate(invalid="ignore", divide="ignore"):
        C = np.where(Saaw > 0, Savw / np.maximum(Saaw, 1e-300), np.nan)
        sig = np.where(Saaw > 0, 1.0 / np.sqrt(np.maximum(Saaw, 1e-300)), np.nan)
    return C, sig, agg[..., 4], agg[..., 5]
