"""muse_kepskyflat 02_measure: 1087 F146 L2 frames -> 128-px block grids (frozen estimator, RULES.md).

Identical estimator to muse_skyslope 02_measure.py (RULES.md), writing to
muse_kepskyflat folders only. Range reads only; nothing retained except the
32x32 grids (G, Gb in nJy/arcsec^2; C, Cb coverage) and the frames CSV row.
Resumable on (prog, exp, det, filt).
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import sys, io, time, traceback, csv as csvm, re
sys.path.insert(0, "code/muse_kepskyflat")
import numpy as np, pandas as pd, requests, pyarrow.parquet as pq
import l3io

SB = 1e15 / 206264.806 ** 2
ARCSEC_PER_PIX = 0.1092
BUCKET = "https://stpubdata.s3.amazonaws.com/"
_s = requests.Session()
_s.headers["User-Agent"] = "python-requests"
GRIDS = "work/muse_kepskyflat/grids"


def radius_arcsec(mag, bright=False):
    if not np.isfinite(mag):
        base = 0.4
    elif mag < 17:
        base = 8.0
    elif mag < 18:
        base = 5.0
    elif mag < 19:
        base = 3.0
    elif mag < 20:
        base = 2.0
    elif mag < 21:
        base = 1.2
    elif mag < 22:
        base = 0.8
    elif mag < 24:
        base = 0.5
    else:
        base = 0.4
    if bright and np.isfinite(mag) and mag < 19:
        base *= 1.5
    return base


def catalogue_mask(shape, cat, bright=False):
    H, W = shape
    mask = np.zeros(shape, dtype=bool)
    if cat is None or cat.num_rows == 0:
        return mask

    def col(n):
        return cat.column(n).to_numpy() if n in cat.column_names else np.full(cat.num_rows, np.nan)

    x = col("x_psf").astype(float)
    y = col("y_psf").astype(float)
    pf = col("psf_flux").astype(float)
    with np.errstate(invalid="ignore", divide="ignore"):
        mag = np.where(pf > 0, 31.4 - 2.5 * np.log10(np.where(pf > 0, pf, 1.0)), np.inf)
    xmin = col("bbox_xmin").astype(float)
    xmax = col("bbox_xmax").astype(float)
    ymin = col("bbox_ymin").astype(float)
    ymax = col("bbox_ymax").astype(float)
    for i in range(len(x)):
        if (not np.isfinite(mag[i]) or mag[i] < 22) and np.isfinite(xmin[i]) and np.isfinite(xmax[i]) and np.isfinite(ymin[i]) and np.isfinite(ymax[i]):
            x0 = max(0, int(xmin[i]) - 2); x1 = min(W, int(xmax[i]) + 3)
            y0 = max(0, int(ymin[i]) - 2); y1 = min(H, int(ymax[i]) + 3)
            if x1 > x0 and y1 > y0:
                mask[y0:y1, x0:x1] = True
        if not (np.isfinite(x[i]) and np.isfinite(y[i])):
            continue
        rad = radius_arcsec(float(mag[i]), bright) / ARCSEC_PER_PIX
        x0 = max(0, int(np.floor(x[i] - rad))); x1 = min(W, int(np.ceil(x[i] + rad)) + 1)
        y0 = max(0, int(np.floor(y[i] - rad))); y1 = min(H, int(np.ceil(y[i] + rad)) + 1)
        if x1 <= x0 or y1 <= y0:
            continue
        dx = np.arange(x0, x1, dtype=np.float32) - np.float32(x[i])
        dy = np.arange(y0, y1, dtype=np.float32) - np.float32(y[i])
        mask[y0:y1, x0:x1] |= (dy[:, None] ** 2 + dx[None, :] ** 2) <= np.float32(rad * rad)
    return mask


EDGES = list(range(0, 4088, 128)) + [4088]


def block_grid(data, usable):
    G = np.full((32, 32), np.nan)
    C = np.zeros((32, 32), dtype=int)
    for iy in range(32):
        for ix in range(32):
            ys, ye = EDGES[iy], EDGES[iy + 1]
            xs, xe = EDGES[ix], EDGES[ix + 1]
            u = usable[ys:ye, xs:xe]
            cnt = int(u.sum())
            C[iy, ix] = cnt
            if cnt >= 1000 and cnt >= 0.2 * u.size:
                G[iy, ix] = float(np.median(data[ys:ye, xs:xe][u]))
    return G, C


def plane_from_grid(G):
    ys, xs = np.where(np.isfinite(G))
    vals = G[ys, xs]
    if len(vals) < 50:
        return (np.nan, np.nan, np.nan, 0)
    u = (xs * 128.0 + 64.0 - 2043.5) / 2043.5
    v = (ys * 128.0 + 64.0 - 2043.5) / 2043.5
    A = np.column_stack([np.ones_like(u), u, v])
    coef, *_ = np.linalg.lstsq(A, vals, rcond=None)
    return float(coef[0]), float(coef[1]), float(coef[2]), len(vals)


def clipped(data, usable0):
    usable = usable0.copy()
    for _ in range(2):
        if int(usable.sum()) == 0:
            break
        vals = data[usable]
        med = float(np.median(vals))
        mad = float(np.median(np.abs(vals - med)))
        sig = 1.4826 * mad
        if sig <= 0 or not np.isfinite(sig):
            break
        new = usable & (data >= med - 5 * sig) & (data <= med + 5 * sig)
        if int(new.sum()) == int(usable.sum()):
            usable = new
            break
        usable = new
    return usable


def measure_one(r):
    prog = int(r["prog"]); filt = str(r["filt"]); det = str(r["det"]); exp = str(r["exp"]); fl = filt.lower()
    key = f"roman/public/{prog}/L2/{exp}_{det}_{fl}_cal.asdf"
    hdr = l3io.header(key)
    meta = l3io.meta_bits(hdr[0])
    data = l3io.read_array(key, "data", hdr=hdr).astype(np.float32)
    dq = l3io.read_array(key, "dq", hdr=hdr)
    try:
        dq2 = l3io.read_array(key, "dq2", hdr=hdr)
    except Exception:
        dq2 = np.zeros_like(dq)
    ckey = f"roman/public/{prog}/L4/{exp}_{det}_{fl}_cat.parquet"
    resp = _s.get(BUCKET + ckey, timeout=180)
    resp.raise_for_status()
    cat = pq.read_table(io.BytesIO(resp.content))
    ncat = int(cat.num_rows)
    def _medcol(nms):
        for _n in nms:
            if _n in cat.column_names:
                _v = cat.column(_n).to_numpy(zero_copy_only=False).astype(float)
                _v = _v[np.isfinite(_v)]
                return float(np.median(_v)) if len(_v) else np.nan
        return np.nan
    det_ra_med = _medcol(["ra_psf", "ra"])
    det_dec_med = _medcol(["dec_psf", "dec"])
    _mroll = re.search(r"roll_ref: ([-+0-9.eE]+)", hdr[0])
    roll_hdr = float(_mroll.group(1)) if _mroll else np.nan
    base = np.isfinite(data) & (dq == 0) & (dq2 == 0)
    cmask = catalogue_mask(data.shape, cat, bright=False)
    usable0 = base & (~cmask)
    n0 = int(usable0.sum()); frac0 = n0 / data.size
    usable = clipped(data, usable0)
    Gcal, C = block_grid(data.astype(np.float64), usable)
    cmask_b = catalogue_mask(data.shape, cat, bright=True)
    del cat
    usable_b = clipped(data, base & (~cmask_b))
    Gb_cal, Cb = block_grid(data.astype(np.float64), usable_b)
    del data, dq, dq2, cmask, cmask_b, usable, usable_b
    conv = float(meta.get("conversion_megajanskys", np.nan))
    # skyslope grid convention (RULES Amendment M1): G = data*SB, per-frame
    # conversion_megajanskys recorded but NOT applied, exactly matching the
    # reused muse_skyslope grids. All analysis quantities are per-frame
    # fractional (f = R/a), so a per-frame scalar cancels; conv is applied
    # only where absolute surface brightness is quoted.
    G = Gcal * SB
    Gb = Gb_cal * SB
    a, bx, by, nb = plane_from_grid(G)
    ab, bxb, byb, nbb = plane_from_grid(Gb)
    os.makedirs(GRIDS, exist_ok=True)
    np.savez_compressed(f"{GRIDS}/{exp}_{det}_{fl}.npz", G=G, Gb=Gb, C=C, Cb=Cb)
    badq = "BADQ" if (frac0 < 0.10 or nb < 100 or not np.isfinite(conv)) else ""
    return dict(prog=prog, filt=filt, tier="new", date=str(r["date"]), epoch=str(r.get("epoch", "")), exp=exp, det=det,
                start=str(r["start"]), mjd_mid=float(r["mjd_mid"]), exptime=float(r["exptime"]),
                roll_ref=(roll_hdr if np.isfinite(roll_hdr) else float(r["roll_ref"])), dither=str(r["dither"]),
                det_ra_med=det_ra_med, det_dec_med=det_dec_med,
                conversion_megajanskys=conv, ncat=ncat, frac_usable0=frac0, nblocks=nb,
                nblocks_bright=nbb, plane_a_njy_as2=a, bx_njy_as2=bx, by_njy_as2=by,
                grad_mag=float(np.hypot(bx, by)) if np.isfinite(bx) else np.nan,
                grad_pa_deg=float(np.degrees(np.arctan2(by, bx))) if np.isfinite(bx) else np.nan,
                bx_bright_njy_as2=bxb, by_bright_njy_as2=byb,
                grad_mag_bright=float(np.hypot(bxb, byb)) if np.isfinite(bxb) else np.nan,
                dbx_bright=float(bx - bxb) if np.isfinite(bx) and np.isfinite(bxb) else np.nan,
                dby_bright=float(by - byb) if np.isfinite(by) and np.isfinite(byb) else np.nan,
                badq=badq, status="OK", source="new")


def main():
    man = pd.read_csv("work/muse_kepskyflat/sample.csv", dtype={"exp": str})
    if "source" in man.columns:
        man = man[man["source"] == "new"]
    if "epoch" not in man.columns:
        man["epoch"] = "" 
    tasks = []
    for r in man.itertuples():
        for d in range(1, 19):
            tasks.append(dict(prog=r.prog, filt=r.filt, date=r.date, epoch=getattr(r, "epoch", ""), exp=r.exp,
                              start=r.start, mjd_mid=r.mjd_mid, exptime=r.exptime,
                              roll_ref=r.roll_ref, dither=r.dither, det=f"wfi{d:02d}"))
    outp = "work/muse_kepskyflat/frames_new.csv"
    done = set()
    if os.path.exists(outp):
        old = pd.read_csv(outp, dtype={"exp": str})
        done = set(zip(old["prog"].astype(int), old["exp"], old["det"], old["filt"]))
        print(f"resume: {len(done)} already done", flush=True)
    cols = None
    fout = open(outp, "a", buffering=1)
    t0 = time.time()
    for i, r in enumerate(tasks):
        kk = (int(r["prog"]), str(r["exp"]), str(r["det"]), str(r["filt"]))
        if kk in done:
            continue
        try:
            row = measure_one(r)
            st = "OK"
        except Exception as e:
            row = dict(prog=int(r["prog"]), filt=str(r["filt"]), tier="new", date=str(r["date"]), epoch=str(getattr(r, "epoch", "")),
                       exp=str(r["exp"]), det=str(r["det"]), start=str(r["start"]),
                       mjd_mid=float(r["mjd_mid"]), exptime=float(r["exptime"]),
                       roll_ref=float(r["roll_ref"]), dither=str(r["dither"]),
                       status="ERROR", badq=f"{type(e).__name__}: {str(e)[:180]}", source="new")
            st = "ERROR"
            traceback.print_exc()
        if cols is None:
            cols = pd.read_csv(outp, nrows=0).columns.tolist() if os.path.exists(outp) and os.path.getsize(outp) > 0 else list(row.keys())
        w = csvm.DictWriter(fout, fieldnames=cols, extrasaction="ignore")
        if fout.tell() == 0:
            w.writeheader()
        w.writerow({c: row.get(c, "") for c in cols})
        print(f"[{i}/{len(tasks)}] {kk} {st} {round(time.time() - t0)}s", flush=True)
    fout.close()
    print("DONE", round(time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
