import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import re, warnings
warnings.simplefilter("ignore")
import numpy as np
import sys
sys.path.insert(0, "code/muse_cosmodwarf")  # muse_cosmodwarf: copied from muse_smoothpfsc with provenance
import l3io
from scipy import ndimage

PS = 0.055            # native arcsec/pixel
SPX = 0.55            # superpixel arcsec (10x10 native)
SB_FACTOR = 1e15 / (206265.0 ** 2)
SIGMAS = (1.5, 3.0, 6.0)

# Wave-7 muse_smoothpfsc: identical core functions to wave-6 muse_smoothdwarfs
# sd_lib.py (copied with provenance; only BLOCKS/footprint selection differs).
# muse_cosmodwarf (wave-11): copied verbatim from muse_smoothpfsc/sd_lib.py;
# only the second filter constant differs (F062 for COSMOS 1049, per frozen
# RULES.md). Footprint is read from work/muse_cosmodwarf/results/footprint.csv
# (built by 01_inventory.py per frozen RULES.md), not hardcoded here.
WAVE6_1084_CELLS = [f"261p72x{x}y{y}" for x in range(34, 38) for y in range(64, 68)]
WAVE6_1084_VISIT = "v02002001001001"
SECOND_FILT = "f062"
SECOND_PREFERRED_VISIT = ""  # earliest F062 visit per cell (frozen; see 01_inventory.py)

def key_for(prog, visit, cell, filt):
    return f"roman/public/{prog}/L3/r0{prog}_p_{visit}_{cell}_{filt}_coadd.asdf"

def mask_radius(m):  # amended M1 Amendment 3: icl A4 table
    if m < 17: return 20.0
    if m < 18: return 12.0
    if m < 19: return 8.0
    if m < 20: return 5.0
    if m < 21: return 3.0
    if m < 22: return 2.0
    if m < 24: return 1.2
    return 0.8

def parse_wcsinfo(y):
    i = y.find("\n    wcsinfo:")
    if i < 0: i = y.find("wcsinfo:")
    seg = y[i:i + 4000]
    def f(name): return float(re.search(rf"\b{name}: ([-+0-9.eE]+)", seg).group(1))
    m = re.search(r"rotation_matrix:\s*-\s*\[([^\]]*)\]\s*-\s*\[([^\]]*)\]", seg)
    pc = np.array([[float(v) for v in m.group(1).split(",")], [float(v) for v in m.group(2).split(",")]])
    return (f("ra_ref"), f("dec_ref"), f("x_ref"), f("y_ref"), f("pixel_scale_ref"),
            float(pc[0, 0]), float(pc[0, 1]), float(pc[1, 0]), float(pc[1, 1]))

def pix2world(x, yv, W):
    ra0, dec0, xr, yr, ps, a, b, c, d = W
    pc = np.array([[a, b], [c, d]])
    d0 = np.radians(dec0); cd = np.radians(ps)
    u = pc @ np.vstack([np.atleast_1d(np.asarray(x, float).ravel()) - xr,
                        np.atleast_1d(np.asarray(yv, float).ravel()) - yr])
    xi, eta = cd * u[0], cd * u[1]
    rho = np.hypot(xi, eta); cc = np.arctan(rho)
    dec = np.arcsin(np.cos(cc) * np.sin(d0) + np.where(rho > 0, eta * np.sin(cc) * np.cos(d0) / np.maximum(rho, 1e-30), 0))
    ra = np.radians(ra0) + np.arctan2(xi * np.sin(cc), rho * np.cos(d0) * np.cos(cc) - eta * np.sin(d0) * np.sin(cc))
    return (np.degrees(ra) % 360).reshape(np.shape(x)), np.degrees(dec).reshape(np.shape(x))

def world2pix(ra, dec, W):
    ra0, dec0, xr, yr, ps, a, b, c, d = W
    pc = np.array([[a, b], [c, d]])
    d0 = np.radians(dec0); cd = np.radians(ps)
    r = np.radians(np.atleast_1d(np.asarray(ra, float))); dd = np.radians(np.atleast_1d(np.asarray(dec, float)))
    dra = (r - np.radians(ra0) + np.pi) % (2 * np.pi) - np.pi
    den = np.sin(dd) * np.sin(d0) + np.cos(dd) * np.cos(d0) * np.cos(dra)
    xi = np.cos(dd) * np.sin(dra) / den
    eta = (np.sin(dd) * np.cos(d0) - np.cos(dd) * np.sin(d0) * np.cos(dra)) / den
    u = np.linalg.inv(pc) @ np.vstack([xi / cd, eta / cd])
    return u[0] + xr, u[1] + yr

def fetch_native(key):
    y, offs, fb, size = l3io.header(key)
    W = parse_wcsinfo(y)
    img = l3io.read_array(key, "data", hdr=(y, offs, fb, size)).astype(np.float32)
    return img, W, l3io.meta_bits(y)

def catalogue_mask(shape, W, merged, ra_c, dec_c):
    H, Wd = shape
    dra = (merged.ra.values - ra_c + 180) % 360 - 180
    sel = (np.abs(dra * np.cos(np.radians(dec_c))) < 0.07) & (np.abs(merged.dec.values - dec_c) < 0.07) & (merged.fl158.values > 0)
    src = merged[sel]
    xs, ys = world2pix(src.ra.values, src.dec.values, W)
    mask = np.zeros(shape, dtype=bool)
    radii = np.array([mask_radius(float(m)) for m in src.m158.values]) / PS
    for x0, y0, rad in zip(xs, ys, radii):
        if not np.isfinite(x0): continue
        xi, yi = int(round(x0)), int(round(y0))
        xlo, xhi = max(0, int(xi - rad - 1)), min(Wd, int(xi + rad + 2))
        ylo, yhi = max(0, int(yi - rad - 1)), min(H, int(yi + rad + 2))
        if xlo >= xhi or ylo >= yhi: continue
        yy, xx = np.mgrid[ylo:yhi, xlo:xhi]
        mask[ylo:yhi, xlo:xhi] |= (xx - x0) ** 2 + (yy - y0) ** 2 <= rad ** 2
    # roundtrip check on up to 200 in-bounds sources
    errs = []
    idx = np.where((xs > 5) & (xs < Wd - 5) & (ys > 5) & (ys < H - 5))[0][:200]
    if len(idx):
        r2, d2 = pix2world(xs[idx], ys[idx], W)
        errs = np.hypot((r2 - src.ra.values[idx]) * np.cos(np.radians(dec_c)), d2 - src.dec.values[idx]) * 3600.0
    return mask, float(np.max(errs)) if len(errs) else np.nan, len(src)

def bin_native(img, mask):
    H, Wd = img.shape
    fin = np.isfinite(img)
    unm = fin & (~mask)
    ssum = np.where(unm, img, 0.0).reshape(500, 10, 500, 10).sum(axis=(1, 3))
    ucnt = unm.reshape(500, 10, 500, 10).sum(axis=(1, 3)).astype(np.float32)
    fcnt = fin.reshape(500, 10, 500, 10).sum(axis=(1, 3)).astype(np.float32)
    with np.errstate(invalid="ignore", divide="ignore"):
        mean = np.where(ucnt > 0, ssum / np.maximum(ucnt, 1), np.nan)
    return ((mean * SB_FACTOR).astype(np.float32),
            (ucnt / 100.0).astype(np.float32), (fcnt / 100.0).astype(np.float32))

def background(sb, w):
    usable = np.isfinite(sb) & (w >= 0.3)
    sbn = np.where(usable, sb, np.nan)
    gmed = np.nanmedian(sbn) if usable.any() else 0.0
    core = sbn[:496, :496].reshape(62, 8, 62, 8)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        blk = np.nanmedian(core, axis=(1, 3))
    blk = np.where(np.isfinite(blk), blk, gmed)
    blk = ndimage.median_filter(blk, size=15, mode="nearest")
    yy = (np.arange(500) - 3.5) / 8.0
    Y, X = np.meshgrid(yy, yy, indexing="ij")
    bg = ndimage.map_coordinates(blk, [Y, X], order=1, mode="nearest")
    resid = np.where(usable, sb - bg, 0.0).astype(np.float32)
    resid_nan = np.where(usable, sb - bg, np.nan).astype(np.float32)
    return bg.astype(np.float32), resid, resid_nan

def detect(resid, w):
    kernels = {}
    peaks = []
    edge = np.zeros_like(w, bool); edge[:30, :] = edge[-30:, :] = True; edge[:, :30] = edge[:, -30:] = True
    for sig in SIGMAS:
        sp = sig / SPX
        den = ndimage.gaussian_filter(w, sp, mode="constant")
        num = ndimage.gaussian_filter(resid * w, sp, mode="constant")
        sm = np.where(den > 0.05, num / np.maximum(den, 1e-12), 0.0)
        sel = (w >= 0.5) & (~edge)
        vals = sm[sel]
        med = np.median(vals); mad = np.median(np.abs(vals - med))
        sig_sn = 1.4826 * mad if mad > 0 else np.nan
        sn = sm / sig_sn if sig_sn and np.isfinite(sig_sn) else np.zeros_like(sm)
        fp = int(np.ceil(2 * sp));  fp += (fp % 2 == 0)
        mx = ndimage.maximum_filter(sn, size=fp, mode="nearest")
        ys, xs = np.where((sn >= mx) & (sn >= 4.0))
        for yv, xv in zip(ys, xs):
            peaks.append(dict(sigma=sig, x=float(xv), y=float(yv), sn=float(sn[yv, xv])))
        kernels[sig] = dict(sn=sn.astype(np.float32), sm=sm.astype(np.float32), sigma_sn=float(sig_sn), den=den.astype(np.float32))
    return kernels, peaks

def dedup(peaks, thresh):
    cand = sorted([p for p in peaks if p["sn"] >= thresh], key=lambda p: -p["sn"])
    kept = []
    r2 = (10.0 / SPX) ** 2
    for p in cand:
        if all((p["x"] - q["x"]) ** 2 + (p["y"] - q["y"]) ** 2 > r2 for q in kept):
            kept.append(p)
    return kept

def ring_means(resid_nan, x, y):
    yy, xx = np.mgrid[0:resid_nan.shape[0], 0:resid_nan.shape[1]]
    r = np.hypot(xx - x, yy - y) * SPX
    out = {}
    for name, lo, hi in (("r0_3", 0, 3), ("r3_6", 3, 6), ("r6_12", 6, 12), ("r12_24", 12, 24)):
        m = (r >= lo) & (r < hi) & np.isfinite(resid_nan)
        out[name] = float(np.nanmean(resid_nan[m])) if m.sum() > 3 else np.nan
        out[name + "_n"] = int(m.sum())
    return out

def conn_radius(snmap, x, y, thresh=3.0):
    lab, n = ndimage.label(snmap >= thresh)
    li = lab[int(round(y)), int(round(x))]
    if li == 0: return 0.0
    area = float((lab == li).sum() * SPX ** 2)
    return float(np.sqrt(area / np.pi))
