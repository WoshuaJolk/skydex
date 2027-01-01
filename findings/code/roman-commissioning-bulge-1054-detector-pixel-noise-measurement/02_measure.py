import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import sys, io, time, traceback, csv as csvm
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd, requests, pyarrow.parquet as pq
import l3io

SBUNIT = 1e15 / 206264.806**2
BUCKET = "https://stpubdata.s3.amazonaws.com/"
_s = requests.Session(); _s.headers["User-Agent"] = "python-requests"
TRIM = 3968
B = 128
INDEX = {}

def halo_radius_px(mag):
    # Frozen 2026-12-14 primary pixel halo table (RULES.md).
    if not np.isfinite(mag): return 3.0
    if mag < 15: return 40.0
    if mag < 16: return 25.0
    if mag < 17: return 15.0
    if mag < 18: return 9.0
    if mag < 19: return 5.0
    return 3.0

def fetch_cat(prog, exp, det, filt):
    key = f"roman/public/{prog}/L4/{exp}_{det}_{str(filt).lower()}_cat.parquet"
    r = _s.get(BUCKET + key, timeout=180); r.raise_for_status()
    return pq.read_table(io.BytesIO(r.content))

def cat_cols(cat):
    def col(n):
        return cat.column(n).to_numpy() if n in cat.column_names else np.full(cat.num_rows, np.nan)
    return col

def mags_from_flux(pf):
    pf = np.asarray(pf, dtype=float)
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.where(pf > 0, 31.4 - 2.5*np.log10(np.where(pf > 0, pf, 1.0)), np.inf)

def catalogue_masks(shape, cat):
    H, W = shape
    pmask = np.zeros(shape, dtype=bool)
    cmask = np.zeros(shape, dtype=bool)
    if cat is None or cat.num_rows == 0:
        return pmask, cmask
    col = cat_cols(cat)
    x = col("x_psf").astype(float); y = col("y_psf").astype(float)
    mag = mags_from_flux(col("psf_flux").astype(float))
    xmin = col("bbox_xmin").astype(float); xmax = col("bbox_xmax").astype(float)
    ymin = col("bbox_ymin").astype(float); ymax = col("bbox_ymax").astype(float)
    for i in range(len(x)):
        if np.isfinite(xmin[i]) and np.isfinite(xmax[i]) and np.isfinite(ymin[i]) and np.isfinite(ymax[i]):
            x0 = max(0, int(xmin[i]) - 1); x1 = min(W, int(xmax[i]) + 2)
            y0 = max(0, int(ymin[i]) - 1); y1 = min(H, int(ymax[i]) + 2)
            if x1 > x0 and y1 > y0:
                pmask[y0:y1, x0:x1] = True
                cmask[y0:y1, x0:x1] = True
        if not (np.isfinite(x[i]) and np.isfinite(y[i])):
            continue
        xi = float(x[i]); yi = float(y[i])
        rad_p = halo_radius_px(float(mag[i]))
        # primary disc
        x0 = max(0, int(np.floor(xi - rad_p))); x1 = min(W, int(np.ceil(xi + rad_p)) + 1)
        y0 = max(0, int(np.floor(yi - rad_p))); y1 = min(H, int(np.ceil(yi + rad_p)) + 1)
        disc_p = None
        if x1 > x0 and y1 > y0:
            dx = np.arange(x0, x1, dtype=np.float32) - np.float32(xi)
            dy = np.arange(y0, y1, dtype=np.float32) - np.float32(yi)
            disc_p = (dy[:, None]**2 + dx[None, :]**2) <= np.float32(rad_p*rad_p)
            pmask[y0:y1, x0:x1] |= disc_p
        if rad_p == 3.0:
            if disc_p is not None:
                cmask[y0:y1, x0:x1] |= disc_p
        else:
            rad = 3.0
            x0 = max(0, int(np.floor(xi - rad))); x1 = min(W, int(np.ceil(xi + rad)) + 1)
            y0 = max(0, int(np.floor(yi - rad))); y1 = min(H, int(np.ceil(yi + rad)) + 1)
            if x1 > x0 and y1 > y0:
                dx = np.arange(x0, x1, dtype=np.float32) - np.float32(xi)
                dy = np.arange(y0, y1, dtype=np.float32) - np.float32(yi)
                cmask[y0:y1, x0:x1] |= (dy[:, None]**2 + dx[None, :]**2) <= np.float32(rad*rad)
    return pmask, cmask


def load_index(prog):
    if prog not in INDEX:
        d = pd.read_csv(f"data/index/exposures_{prog}.csv", dtype={"exp": str})
        INDEX[prog] = d.sort_values("start").reset_index(drop=True)
    return INDEX[prog]

def persistence_mask(shape, prog, curr_start, curr_mjd, det):
    # Frozen adaptation: 9 px discs m<17, 5 px discs 17<=m<19, preceding
    # same-detector catalogue (any filter).
    H, W = shape
    mask = np.zeros(shape, dtype=bool)
    info = dict(persist_ok=False, persist_prev_exp="", persist_prev_filt="", persist_gap_h=np.nan,
                persist_nsrc=0)
    try:
        d = load_index(prog)
        prev = d[d["start"] < curr_start]
        if len(prev) == 0:
            return mask, info
        pr = prev.iloc[-1]
        info["persist_prev_exp"] = str(pr["exp"]); info["persist_prev_filt"] = str(pr["filt"])
        info["persist_gap_h"] = float((curr_mjd - float(pr["mjd_mid"])) * 24.0)
        cat = fetch_cat(prog, str(pr["exp"]), det, str(pr["filt"]))
        col = cat_cols(cat)
        x = col("x_psf").astype(float); y = col("y_psf").astype(float)
        mag = mags_from_flux(col("psf_flux").astype(float))
        n = 0
        for i in range(len(x)):
            if not (np.isfinite(x[i]) and np.isfinite(y[i]) and np.isfinite(mag[i]) and mag[i] < 19.0):
                continue
            n += 1
            rad = 9.0 if mag[i] < 17.0 else 5.0
            xi = float(x[i]); yi = float(y[i])
            x0 = max(0, int(np.floor(xi - rad))); x1 = min(W, int(np.ceil(xi + rad)) + 1)
            y0 = max(0, int(np.floor(yi - rad))); y1 = min(H, int(np.ceil(yi + rad)) + 1)
            if x1 <= x0 or y1 <= y0:
                continue
            dx = np.arange(x0, x1, dtype=np.float32) - np.float32(xi)
            dy = np.arange(y0, y1, dtype=np.float32) - np.float32(yi)
            mask[y0:y1, x0:x1] |= (dy[:, None]**2 + dx[None, :]**2) <= np.float32(rad*rad)
        info["persist_ok"] = True; info["persist_nsrc"] = int(n)
    except Exception:
        traceback.print_exc()
    return mask, info

def robust_sigma(vals):
    v = np.asarray(vals)
    if v.size == 0:
        return np.nan, np.nan
    med = float(np.median(v))
    return med, float(1.4826 * np.median(np.abs(v - med)))

def pair_stats(r, mask, axis, offset):
    # axis "row": neighbours along x. axis "col": neighbours along y.
    # Even-start stride-2 pair sample (muse_readnoise Amendment 1).
    if axis == "row":
        a = r[::2, :-offset:2]; b = r[::2, offset::2]
        m = mask[::2, :-offset:2] & mask[::2, offset::2]
    else:
        a = r[:-offset:2, ::2]; b = r[offset::2, ::2]
        m = mask[:-offset:2, ::2] & mask[offset::2, ::2]
    n = int(m.sum())
    if n < 100:
        return np.nan, np.nan, n
    av = a[m].astype(np.float64); bv = b[m].astype(np.float64)
    am = float(av.mean()); bm = float(bv.mean())
    da = av - am; db = bv - bm
    denom = float(np.sqrt(np.sum(da*da) * np.sum(db*db)))
    rho = float(np.sum(da*db) / denom) if denom > 0 else np.nan
    diff = bv - av
    dmed = float(np.median(diff))
    sig_diff = float(1.4826 * np.median(np.abs(diff - dmed)) / np.sqrt(2.0))
    del av, bv, diff, da, db
    return rho, sig_diff, n

def block_residuals(data_t, usable_t):
    nb_y = usable_t.shape[0] // B; nb_x = usable_t.shape[1] // B
    r = np.zeros(data_t.shape, dtype=np.float32)
    kept = np.zeros(usable_t.shape, dtype=bool)
    block_sig = []
    for iy in range(nb_y):
        for ix in range(nb_x):
            ys, ye = iy*B, (iy+1)*B; xs, xe = ix*B, (ix+1)*B
            um = usable_t[ys:ye, xs:xe]
            cnt = int(um.sum())
            if cnt >= 1000 and cnt >= 0.25 * B * B:  # Amendment 1 (2026-12-14): coverage 0.25
                blk = data_t[ys:ye, xs:xe]
                vals = blk[um]
                med = float(np.median(vals))
                block_sig.append(float(1.4826 * np.median(np.abs(vals - med))))
                r[ys:ye, xs:xe] = blk - np.float32(med)
                kept[ys:ye, xs:xe] = um
    return r, kept, block_sig

def residual_clip(data_t, usable_t):
    # Frozen adaptation: two 5-sigma robust passes on 128-px block residuals,
    # then the clipped usable set is returned (trimmed grid).
    resid, kept, _ = block_residuals(data_t, usable_t)
    cur = kept.copy()
    for _ in range(2):
        vals = resid[cur]
        if vals.size == 0:
            break
        med = float(np.median(vals)); mad = float(np.median(np.abs(vals - med)))
        sig = 1.4826 * mad
        if sig <= 0 or not np.isfinite(sig):
            break
        new = cur & (np.abs(resid - med) <= 5.0 * sig)
        if int(new.sum()) == int(cur.sum()):
            cur = new; break
        cur = new
    clipped = usable_t.copy()
    clipped[kept & (~cur)] = False
    return clipped

def lag_estimators(r, mask):
    out = {}
    _, out["sigma_hp"] = robust_sigma(r[mask]) if int(mask.sum()) else (np.nan, np.nan)
    for axis in ("row", "col"):
        for off, tag in ((1, "1"), (2, "2")):
            rho, sd, n = pair_stats(r, mask, axis, off)
            out[f"rho{tag}_{axis}"] = rho
            out[f"sigma_diff{tag}_{axis}"] = sd
            out[f"npair{tag}_{axis}"] = n
    return out

def tier_estimators(data_t, base_t):
    # clip on residuals, then recompute block medians (frozen two-stage).
    clipped = residual_clip(data_t, base_t)
    resid, kept, block_sig = block_residuals(data_t, clipped)
    est = lag_estimators(resid, kept)
    return resid, kept, block_sig, clipped, est

def load_frame(r):
    prog = int(r["prog"]); filt = str(r["filt"]); det = str(r["det"]); exp = str(r["exp"])
    fl = filt.lower()
    key = f"roman/public/{prog}/L2/{exp}_{det}_{fl}_cal.asdf"
    hdr = l3io.header(key)
    meta = l3io.meta_bits(hdr[0])
    conv = float(meta.get("conversion_megajanskys", np.nan))
    factor = conv * SBUNIT
    data_cal = l3io.read_array(key, "data", hdr=hdr).astype(np.float32)
    dq = l3io.read_array(key, "dq", hdr=hdr)
    try:
        dq2 = l3io.read_array(key, "dq2", hdr=hdr)
    except Exception:
        dq2 = np.zeros_like(dq)
    cat = fetch_cat(prog, exp, det, filt)
    ncat = int(cat.num_rows)
    cmask_p, cmask_c = catalogue_masks(data_cal.shape, cat)
    del cat
    pmask, pinfo = persistence_mask(data_cal.shape, prog, str(r["start"]), float(r["mjd_mid"]), det)
    finite_dq = np.isfinite(data_cal) & (dq == 0) & (dq2 == 0)
    base_p = finite_dq & (~cmask_p) & (~pmask)
    base_c = finite_dq & (~cmask_c) & (~pmask)
    npersist_added = int((pmask & finite_dq & (~cmask_p)).sum())
    del dq, dq2, cmask_p, cmask_c, pmask, finite_dq
    data = data_cal * np.float32(factor) if np.isfinite(factor) else data_cal
    del data_cal
    # primary clipped usable (full grid; trimmed region replaced by clipped set)
    usable_p = base_p.copy()
    try:
        clipped_t = residual_clip(data[:TRIM, :TRIM], base_p[:TRIM, :TRIM])
        usable_p[:TRIM, :TRIM] = clipped_t
    except Exception:
        traceback.print_exc()
    # pipeline err/var_poisson medians over primary usable (secondary, frozen)
    err_med_sb = np.nan; varpois_sig_sb = np.nan; excess_var_sb2 = np.nan
    try:
        err = l3io.read_array(key, "err", hdr=hdr)
        varp = l3io.read_array(key, "var_poisson", hdr=hdr)
        if np.isfinite(factor):
            us4 = usable_p[::4, ::4]
            ev = err[::4, ::4][us4].astype(np.float64); vv = varp[::4, ::4][us4].astype(np.float64)
            err_med_sb = float(np.median(ev) * factor)
            varpois_sig_sb = float(np.sqrt(max(float(np.median(vv)), 0.0)) * factor)
            excess_var_sb2 = float(np.median(ev*ev - vv) * factor * factor)
            del ev, vv
        del err, varp
    except Exception:
        traceback.print_exc()
    fr = dict(prog=prog, filt=filt, tier=str(r["tier"]), date=str(r["date"]), exp=exp, det=det,
              start=str(r["start"]), mjd_mid=float(r["mjd_mid"]), exptime=float(r["exptime"]),
              header_exptime=float(meta.get("exposure_time", np.nan)),
              conversion_megajanskys=conv, ncat=ncat, n_pix=int(data.shape[0]*data.shape[1]),
              frac_base=float(base_p.sum()) / data.size,
              frac_base_core=float(base_c.sum()) / data.size,
              npersist_pix_added=npersist_added,
              err_med_sb=err_med_sb, varpois_sig_sb=varpois_sig_sb, excess_var_sb2=excess_var_sb2,
              implied_excess_sigma_sb=float(np.sqrt(max(excess_var_sb2, 0.0))) if np.isfinite(excess_var_sb2) else np.nan)
    fr.update(pinfo)
    return dict(data=data, base=base_p, base_core=base_c, usable=usable_p, frame=fr)

FRAME_FIELDS = ["prog","filt","tier","date","exp","det","start","mjd_mid","exptime","header_exptime",
  "conversion_megajanskys","ncat","n_pix","frac_base","frac_base_core","npersist_pix_added","persist_ok","persist_prev_exp",
  "persist_prev_filt","persist_gap_h","persist_nsrc","n_usable_clip","clip_frac","median_sb","sigma_global_sb",
  "sigma_hp_sb","sigma_blockmed_sb","nblocks_kept","rho1_row","rho1_col","rho2_row","rho2_col",
  "sigma_diff1_row_sb","sigma_diff1_col_sb","sigma_diff2_row_sb","sigma_diff2_col_sb",
  "rho_fromdiff1_row","rho_fromdiff1_col","npair1_row","npair1_col",
  "sigma_global_core_sb","sigma_hp_core_sb","sigma_blockmed_core_sb","nblocks_kept_core",
  "rho1_row_core","rho1_col_core","rho2_row_core","rho2_col_core",
  "sigma_diff1_row_core_sb","sigma_diff1_col_core_sb","sigma_diff2_row_core_sb","sigma_diff2_col_core_sb",
  "rho_fromdiff1_row_core","rho_fromdiff1_col_core",
  "err_med_sb","varpois_sig_sb","excess_var_sb2","implied_excess_sigma_sb",
  "shuf_rho1_row","shuf_rho1_col","shuf_sigma_diff1_row_sb","shuf_sigma_diff1_col_sb","shuf_sigma_hp_sb",
  "synth_rho1_row","synth_rho1_col","synth_sigma_diff1_row_sb","synth_sigma_diff1_col_sb","synth_sigma_hp_sb",
  "badq","status"]
BAND_FIELDS = ["prog","filt","tier","exp","det","axis","band","n_usable","sigma_hp_sb",
  "rho1_row","rho1_col","sigma_diff1_row_sb","sigma_diff1_col_sb"]

def main():
    sample = pd.read_csv("work/muse_bulgereadnoise/sample.csv", dtype={"exp": str})
    fout_p = "work/muse_bulgereadnoise/frames.csv"; bout_p = "work/muse_bulgereadnoise/bands.csv"
    done_frames = set(); done_bands = set()
    if os.path.exists(fout_p) and os.path.getsize(fout_p) > 0:
        old = pd.read_csv(fout_p, dtype={"exp": str})
        ok = old[old["status"]=="OK"]
        done_frames = set(zip(ok["prog"].astype(int), ok["exp"], ok["det"]))
        print(f"resume: {len(done_frames)} frames done", flush=True)
    if os.path.exists(bout_p) and os.path.getsize(bout_p) > 0:
        oldb = pd.read_csv(bout_p, dtype={"exp": str, "det": str})
        done_bands = set(zip(oldb["prog"].astype(int), oldb["exp"], oldb["det"], oldb["axis"], oldb["band"].astype(int)))
    fnew = not (os.path.exists(fout_p) and os.path.getsize(fout_p) > 0)
    bnew = not (os.path.exists(bout_p) and os.path.getsize(bout_p) > 0)
    fout = open(fout_p, "a", newline=""); bout = open(bout_p, "a", newline="")
    fw = csvm.DictWriter(fout, fieldnames=FRAME_FIELDS); bw = csvm.DictWriter(bout, fieldnames=BAND_FIELDS)
    if fnew: fw.writeheader(); fout.flush()
    if bnew: bw.writeheader(); bout.flush()
    t0 = time.time(); nproc = 0
    for fidx, (i, r) in enumerate(sample.iterrows()):
        prog = int(r["prog"]); exp = str(r["exp"]); det = str(r["det"])
        if (prog, exp, det) in done_frames:
            continue
        try:
            obj = load_frame(r)
            data = obj["data"]; usable = obj["usable"]; fr = obj["frame"]
            n_base = int(obj["base"].sum())
            vals_all = data[usable] if int(usable.sum()) else np.array([], dtype=np.float32)
            median_sb, sigma_global = robust_sigma(vals_all) if vals_all.size else (np.nan, np.nan)
            data_t = data[:TRIM, :TRIM]
            # primary tier: clipped usable already computed in load_frame at
            # full-grid level; recompute block medians on its trimmed part.
            resid, kept, block_sig = block_residuals(data_t, usable[:TRIM, :TRIM])
            est = lag_estimators(resid, kept)
            sigma_hp = est["sigma_hp"]
            # core sensitivity tier (own clipping path)
            resid_c, kept_c, block_sig_c, _clip_c, est_c = tier_estimators(data_t, obj["base_core"][:TRIM, :TRIM])
            _med_c, sigma_global_c = robust_sigma(data[obj["base_core"]]) if int(obj["base_core"].sum()) else (np.nan, np.nan)
            ctrl = {}
            if np.isfinite(sigma_hp) and sigma_hp > 0 and int(kept.sum()) > 1000:
                vals_r = resid[kept]
                rng = np.random.default_rng(20261214 + int(fidx)*17 + 1)
                sh = vals_r.copy(); rng.shuffle(sh)
                arr = np.zeros(resid.shape, dtype=np.float32); arr[kept] = sh.astype(np.float32); del sh
                _, ctrl["shuf_sigma_hp_sb"] = robust_sigma(arr[kept])
                for axis in ("row", "col"):
                    rho, sd, _n = pair_stats(arr, kept, axis, 1)
                    ctrl[f"shuf_rho1_{axis}"] = rho; ctrl[f"shuf_sigma_diff1_{axis}_sb"] = sd
                del arr
                rng = np.random.default_rng(20261214 + int(fidx)*17 + 2)
                arr = np.zeros(resid.shape, dtype=np.float32)
                arr[kept] = rng.normal(0.0, sigma_hp, size=int(vals_r.size)).astype(np.float32)
                _, ctrl["synth_sigma_hp_sb"] = robust_sigma(arr[kept])
                for axis in ("row", "col"):
                    rho, sd, _n = pair_stats(arr, kept, axis, 1)
                    ctrl[f"synth_rho1_{axis}"] = rho; ctrl[f"synth_sigma_diff1_{axis}_sb"] = sd
                del arr, vals_r
            badq = ""
            if (not np.isfinite(fr["frac_base"])) or fr["frac_base"] < 0.20 or len(block_sig) < 100 or not np.isfinite(sigma_hp):
                badq = "BADQ"
            def clip01(x):
                return float(min(1.0, max(-1.0, x))) if np.isfinite(x) else np.nan
            def fromdiff(sd_, hp_):
                return clip01(1.0 - (sd_/hp_)**2) if np.isfinite(hp_) and hp_ > 0 and np.isfinite(sd_) else np.nan
            row = dict(fr)
            row.update(dict(
                n_usable_clip=int(usable.sum()),
                clip_frac=float(1.0 - usable.sum()/max(n_base, 1)),
                median_sb=median_sb, sigma_global_sb=sigma_global,
                sigma_hp_sb=sigma_hp,
                sigma_blockmed_sb=float(np.median(block_sig)) if block_sig else np.nan,
                nblocks_kept=len(block_sig),
                rho1_row=est["rho1_row"], rho1_col=est["rho1_col"],
                rho2_row=est["rho2_row"], rho2_col=est["rho2_col"],
                sigma_diff1_row_sb=est["sigma_diff1_row"], sigma_diff1_col_sb=est["sigma_diff1_col"],
                sigma_diff2_row_sb=est["sigma_diff2_row"], sigma_diff2_col_sb=est["sigma_diff2_col"],
                rho_fromdiff1_row=fromdiff(est["sigma_diff1_row"], sigma_hp),
                rho_fromdiff1_col=fromdiff(est["sigma_diff1_col"], sigma_hp),
                npair1_row=est["npair1_row"], npair1_col=est["npair1_col"],
                sigma_global_core_sb=sigma_global_c,
                sigma_hp_core_sb=est_c["sigma_hp"],
                sigma_blockmed_core_sb=float(np.median(block_sig_c)) if block_sig_c else np.nan,
                nblocks_kept_core=len(block_sig_c),
                rho1_row_core=est_c["rho1_row"], rho1_col_core=est_c["rho1_col"],
                rho2_row_core=est_c["rho2_row"], rho2_col_core=est_c["rho2_col"],
                sigma_diff1_row_core_sb=est_c["sigma_diff1_row"], sigma_diff1_col_core_sb=est_c["sigma_diff1_col"],
                sigma_diff2_row_core_sb=est_c["sigma_diff2_row"], sigma_diff2_col_core_sb=est_c["sigma_diff2_col"],
                rho_fromdiff1_row_core=fromdiff(est_c["sigma_diff1_row"], est_c["sigma_hp"]),
                rho_fromdiff1_col_core=fromdiff(est_c["sigma_diff1_col"], est_c["sigma_hp"]),
                badq=badq, status="OK"))
            row.update(ctrl)
            fw.writerow({c: row.get(c, "") for c in FRAME_FIELDS}); fout.flush()
            bw_band = TRIM // 8
            for axis in ("row", "col"):
                for band in range(8):
                    bkey = (prog, exp, det, axis, band)
                    if bkey in done_bands:
                        continue
                    if axis == "row":
                        rs = resid[band*bw_band:(band+1)*bw_band, :]; ms = kept[band*bw_band:(band+1)*bw_band, :]
                    else:
                        rs = resid[:, band*bw_band:(band+1)*bw_band]; ms = kept[:, band*bw_band:(band+1)*bw_band]
                    if int(ms.sum()) >= 1000:
                        _m, s_hp = robust_sigma(rs[ms])
                        rho_r, sd_r, _n = pair_stats(rs, ms, "row", 1)
                        rho_c, sd_c, _n = pair_stats(rs, ms, "col", 1)
                    else:
                        s_hp = np.nan; rho_r = rho_c = sd_r = sd_c = np.nan
                    bw.writerow(dict(prog=prog, filt=str(r["filt"]), tier=str(r["tier"]), exp=exp, det=det,
                        axis=axis, band=band, n_usable=int(ms.sum()), sigma_hp_sb=s_hp,
                        rho1_row=rho_r, rho1_col=rho_c, sigma_diff1_row_sb=sd_r, sigma_diff1_col_sb=sd_c))
                    done_bands.add(bkey)
            bout.flush()
            del obj, data, usable, resid, kept, resid_c, kept_c, vals_all
            done_frames.add((prog, exp, det))
            nproc += 1
            print("frame done", nproc, prog, exp, det, "elapsed", round(time.time()-t0,1), flush=True)
        except Exception:
            traceback.print_exc()
            try:
                fw.writerow({c: {"prog": prog, "filt": str(r["filt"]), "tier": str(r["tier"]), "date": str(r["date"]),
                    "exp": exp, "det": det, "start": str(r["start"]), "mjd_mid": float(r["mjd_mid"]),
                    "exptime": float(r["exptime"]), "status": "ERROR"}.get(c, "") for c in FRAME_FIELDS}); fout.flush()
            except Exception:
                pass
    fout.close(); bout.close()
    print("DONE", time.time()-t0, "processed", nproc, flush=True)

if __name__ == "__main__":
    main()
