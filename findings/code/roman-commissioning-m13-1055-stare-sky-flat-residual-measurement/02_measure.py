"""muse_m13skyflat 02_measure: L2 1055 frames -> 128-px block grids (frozen estimator).

Estimator semantics follow muse_skyflat as amended by RULES Amendment A1
(crowded field): bbox-union mask (expand 1px; AB<19 discs 1.0 arcsec,
bright variant 6px/2.0 arcsec), two 5-sigma MAD clips, 128-px block
MEDIAN kept at >=1000px and >=25% of block, plane removal, fractional
f=R/a. Discs by EDT on rounded centres; bbox union via 2-D difference
array. Also stores Ncat grid
(catalogue rows per block) and Core grid (block centre within 1.5 arcmin
of M13 centre (250.42342,+36.46154) via _wcs.asdf wcs_l2).
Range reads only; nothing retained except grids. Resumable.
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import sys, io, time, traceback, csv as csvm, warnings, math
warnings.filterwarnings("ignore")
sys.path.insert(0, "code/muse_m13skyflat")
import numpy as np, pandas as pd, requests, pyarrow.parquet as pq
from scipy import ndimage
import asdf
import l3io

SB = 1e15 / 206264.806 ** 2
ARCSEC_PER_PIX = 0.1092
BUCKET = "https://stpubdata.s3.amazonaws.com/"
_s = requests.Session()
_s.headers["User-Agent"] = "python-requests"
GRIDS = "work/muse_m13skyflat/grids"
RA0, DEC0 = 250.42342, 36.46154
CORE_RAD_ARCMIN = 1.5
EDGES = list(range(0, 4088, 128)) + [4088]
CENTRES = np.array([e + 64.0 for e in EDGES[:-1]])


def radius_arcsec(mag, bright=False):
    mag = np.asarray(mag, dtype=float)
    r = np.full(mag.shape, 0.8)
    r = np.where(np.isfinite(mag) & (mag < 24), 1.2, r)
    r = np.where(np.isfinite(mag) & (mag < 22), 2.0, r)
    r = np.where(np.isfinite(mag) & (mag < 21), 3.0, r)
    r = np.where(np.isfinite(mag) & (mag < 20), 5.0, r)
    r = np.where(np.isfinite(mag) & (mag < 19), 8.0, r)
    r = np.where(np.isfinite(mag) & (mag < 18), 12.0, r)
    r = np.where(np.isfinite(mag) & (mag < 17), 20.0, r)
    if bright:
        r = np.where(np.isfinite(mag) & (mag < 19), r * 2.0, r)
    return r


def catalogue_mask(shape, cat, bright=False):
    """Amendment A1 mask (RULES.md): bbox union (expand 1 px all sources;
    bright variant AB<19 expand 6 px) PLUS discs for AB<19 only
    (radius 1.0 arcsec primary, 2.0 arcsec bright variant). No faint discs."""
    H, W = shape
    mask = np.zeros(shape, dtype=bool)
    if cat is None or cat.num_rows == 0:
        return mask

    def col(n, default=np.nan):
        return cat.column(n).to_numpy() if n in cat.column_names else np.full(cat.num_rows, default)

    x = col("x_psf").astype(float)
    y = col("y_psf").astype(float)
    pf = col("psf_flux").astype(float)
    with np.errstate(invalid="ignore", divide="ignore"):
        mag = np.where(pf > 0, 31.4 - 2.5 * np.log10(np.where(pf > 0, pf, 1.0)), np.inf)
    isbright = np.isfinite(mag) & (mag < 19)
    expand = np.where(isbright & bright, 6, 1).astype(int)
    xmin = col("bbox_xmin"); xmax = col("bbox_xmax")
    ymin = col("bbox_ymin"); ymax = col("bbox_ymax")
    okb = np.isfinite(xmin) & np.isfinite(xmax) & np.isfinite(ymin) & np.isfinite(ymax)
    if okb.any():
        ex = expand[okb]
        x0 = np.clip(np.floor(xmin[okb]).astype(int) - ex, 0, W)
        x1 = np.clip(np.ceil(xmax[okb]).astype(int) + ex + 1, 0, W)
        y0 = np.clip(np.floor(ymin[okb]).astype(int) - ex, 0, H)
        y1 = np.clip(np.ceil(ymax[okb]).astype(int) + ex + 1, 0, H)
        good = (x1 > x0) & (y1 > y0)
        x0, x1, y0, y1 = x0[good], x1[good], y0[good], y1[good]
        if len(x0):
            diff = np.zeros((H + 1, W + 1), dtype=np.int32)
            np.add.at(diff, (y0, x0), 1)
            np.add.at(diff, (y1, x0), -1)
            np.add.at(diff, (y0, x1), -1)
            np.add.at(diff, (y1, x1), 1)
            mask |= np.cumsum(np.cumsum(diff, axis=0), axis=1)[:H, :W] > 0
    # discs for AB<19 only, single EDT group
    r_px = (2.0 if bright else 1.0) / ARCSEC_PER_PIX
    sel = isbright & np.isfinite(x) & np.isfinite(y)
    if sel.any():
        cen = np.zeros(shape, dtype=bool)
        xi = np.clip(np.round(x[sel]).astype(int), 0, W - 1)
        yi = np.clip(np.round(y[sel]).astype(int), 0, H - 1)
        cen[yi, xi] = True
        dist = ndimage.distance_transform_edt(~cen)
        mask |= dist <= float(r_px)
    return mask


def ncat_grid(cat):
    if cat is None or cat.num_rows == 0:
        return np.zeros((32, 32), dtype=int)
    x = cat.column("x_psf").to_numpy().astype(float) if "x_psf" in cat.column_names else np.array([])
    y = cat.column("y_psf").to_numpy().astype(float) if "y_psf" in cat.column_names else np.array([])
    m = np.isfinite(x) & np.isfinite(y) & (x >= 0) & (x < 4088) & (y >= 0) & (y < 4088)
    H, _, _ = np.histogram2d(y[m], x[m], bins=32, range=[[0, 4088], [0, 4088]])
    return H.astype(int)


def core_grid(exp, det, fl):
    """(Core 32x32 bool, status str). Block centre within CORE_RAD_ARCMIN of M13 centre."""
    key = f"roman/public/1055/L2/{exp}_{det}_{fl}_wcs.asdf"
    resp = _s.get(BUCKET + key, timeout=180)
    if resp.status_code != 200:
        return np.zeros((32, 32), dtype=bool), f"wcs HTTP {resp.status_code}"
    try:
        with asdf.open(io.BytesIO(resp.content)) as af:
            w = af["roman"].wcs_l2
            X, Y = np.meshgrid(CENTRES, CENTRES)
            ra, dec = w.pixel_to_world_values(X.astype(float), Y.astype(float))
            ra = np.asarray(ra, dtype=float); dec = np.asarray(dec, dtype=float)
        dra = (ra - RA0) * math.pi / 180.0
        ddec = (dec - DEC0) * math.pi / 180.0
        sep = np.sqrt((dra * np.cos(math.radians(DEC0))) ** 2 + ddec ** 2) * 180.0 / math.pi * 60.0
        sep = np.where(np.isfinite(sep), sep, 1e9)
        return sep < CORE_RAD_ARCMIN, "OK"
    except Exception as e:
        return np.zeros((32, 32), dtype=bool), f"wcs FAIL {type(e).__name__}: {str(e)[:100]}"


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
            if cnt >= 1000 and cnt >= 0.25 * u.size:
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


def measure_one(r, save=True):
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
    resp = _s.get(BUCKET + ckey, timeout=300)
    resp.raise_for_status()
    cat = pq.read_table(io.BytesIO(resp.content))
    ncat = int(cat.num_rows)
    Ncat = ncat_grid(cat)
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
    Core, core_status = core_grid(exp, det, fl)
    del data, dq, dq2, cmask, cmask_b, usable, usable_b
    conv = float(meta.get("conversion_megajanskys", np.nan))
    G = Gcal * SB
    Gb = Gb_cal * SB
    a, bx, by, nb = plane_from_grid(G)
    ab, bxb, byb, nbb = plane_from_grid(Gb)
    if save:
        os.makedirs(GRIDS, exist_ok=True)
        np.savez_compressed(f"{GRIDS}/{exp}_{det}_{fl}.npz", G=G, Gb=Gb, C=C, Cb=Cb, Ncat=Ncat, Core=Core)
    badq = "BADQ" if (frac0 < 0.20 or nb < 100 or not np.isfinite(conv)) else ""
    row = dict(prog=prog, filt=filt, tier="new", date=str(r["date"]), exp=exp, det=det,
               start=str(r["start"]), mjd_mid=float(r["mjd_mid"]), exptime=float(r["exptime"]),
               roll_ref=float(r["roll_ref"]), dither=str(r["dither"]),
               conversion_megajanskys=conv, ncat=ncat, frac_usable0=frac0, nblocks=nb,
               nblocks_bright=nbb, plane_a_njy_as2=a, bx_njy_as2=bx, by_njy_as2=by,
               grad_mag=float(np.hypot(bx, by)) if np.isfinite(bx) else np.nan,
               bx_bright_njy_as2=bxb, by_bright_njy_as2=byb,
               n_core_blocks=int(Core.sum()), core_status=core_status,
               badq=badq, status="OK", source="new")
    return row, (G, Gb, C, Cb, Ncat, Core)


def main():
    man = pd.read_csv("work/muse_m13skyflat/sample.csv", dtype={"exp": str})
    tasks = []
    for r in man.itertuples():
        for d in range(1, 19):
            tasks.append(dict(prog=r.prog, filt=r.filt, date=r.date, exp=r.exp,
                              start=r.start, mjd_mid=r.mjd_mid, exptime=r.exptime,
                              roll_ref=r.roll_ref, dither=r.dither, det=f"wfi{d:02d}"))
    outp = "work/muse_m13skyflat/frames.csv"
    done = set()
    if os.path.exists(outp) and os.path.getsize(outp) > 0:
        old = pd.read_csv(outp, dtype={"exp": str})
        okold = old[old["status"] == "OK"]
        done = set(zip(okold["prog"].astype(int), okold["exp"], okold["det"], okold["filt"]))
        print(f"resume: {len(done)} already done OK", flush=True)
    cols = None
    fout = open(outp, "a", buffering=1)
    t0 = time.time()
    for i, r in enumerate(tasks):
        kk = (int(r["prog"]), str(r["exp"]), str(r["det"]), str(r["filt"]))
        if kk in done:
            continue
        try:
            row, _ = measure_one(r, save=True)
            st = "OK"
        except Exception as e:
            row = dict(prog=int(r["prog"]), filt=str(r["filt"]), tier="new", date=str(r["date"]),
                       exp=str(r["exp"]), det=str(r["det"]), start=str(r["start"]),
                       mjd_mid=float(r["mjd_mid"]), exptime=float(r["exptime"]),
                       roll_ref=float(r["roll_ref"]), dither=str(r["dither"]),
                       status="ERROR", badq=f"{type(e).__name__}: {str(e)[:180]}", source="new")
            st = "ERROR"
            traceback.print_exc()
        if cols is None:
            cols = pd.read_csv(outp, nrows=0).columns.tolist() if os.path.getsize(outp) > 0 else list(row.keys())
        w = csvm.DictWriter(fout, fieldnames=cols, extrasaction="ignore")
        if fout.tell() == 0:
            w.writeheader()
        w.writerow({c: row.get(c, "") for c in cols})
        if (i + 1) % 10 == 0 or st == "ERROR":
            print(f"[{i+1}/{len(tasks)}] {kk} {st} {round(time.time()-t0)}s", flush=True)
    fout.close()
    print("DONE", round(time.time() - t0), flush=True)


if __name__ == "__main__":
    main()
