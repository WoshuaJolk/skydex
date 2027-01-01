"""Forced aperture photometry on Roman L3 sky-cell coadds read by HTTP range requests.
The 'data' array of a coadd (5000 x 5000 float32, MJy/sr, sky not subtracted) is stored as 24 lz4 sub-blocks of 4 MiB; only the
sub-blocks holding the wanted rows are transferred (the chain of sub-block lengths is walked once per file and cached).
Errors are empirical: the robust scatter of sums in the same aperture placed on a grid of positions around the source.
Generic client name; anonymous; read-only."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import re, json, struct, time, threading, numpy as np, requests, lz4.block
B = "https://stpubdata.s3.amazonaws.com/"
UA = {"User-Agent": "python-requests"}
_tl = threading.local()
SUB = 4194304; NX = 5000; ROWB = NX * 4
PIX_SR = (0.055 / 3600 * np.pi / 180) ** 2          # nominal; the true value is read from each header (pixel_scale)
CHAIN_DIR = "work/muse_cosmcompact/chain"

def _sess():
    if not hasattr(_tl, "s"):
        _tl.s = requests.Session(); _tl.s.headers.update(UA)
    return _tl.s
def _rng(key, a, b, tries=6):
    err = None
    for t in range(tries):
        try:
            r = _sess().get(B + key, headers={"Range": "bytes=%d-%d" % (a, b)}, timeout=120)
            if r.status_code in (200, 206) and len(r.content) == b - a + 1: return r.content
            if r.status_code == 404: raise FileNotFoundError(key)
            err = IOError("HTTP %d" % r.status_code)
        except FileNotFoundError: raise
        except Exception as e: err = e
        time.sleep(0.5 + t)
    raise err

def chain(key):
    """(list of (file offset of lz4 payload, compressed length), nJy per pixel per MJy/sr, shape) for the data block; cached on disk"""
    cp = "%s/%s.json" % (CHAIN_DIR, os.path.basename(key)[:-5])
    if os.path.exists(cp):
        j = json.load(open(cp)); return j["blocks"], j["scale"], j["shape"]
    first = 700000; h = _rng(key, 0, first - 1); i = h.find(b"\n...\n")
    while i < 0:
        first *= 3; h = _rng(key, 0, first - 1); i = h.find(b"\n...\n")
    y = h[:i + 5].decode("utf-8", "replace")
    m = re.search(r"\n  data: !core/ndarray-1\.\d\.\d\n((?:    .*\n)+)", y); blk = m.group(1)
    src = int(re.search(r"source: (\d+)", blk).group(1)); shape = [int(v) for v in re.search(r"shape: \[([\d, ]+)\]", blk).group(1).split(",")]
    assert re.search(r"datatype: (\w+)", blk).group(1) == "float32" and shape == [NX, NX], (key, shape)
    ps = float(re.search(r"\bpixel_scale: ([-+0-9.eE]+)", y).group(1))           # degrees per pixel at the cell
    scale = (ps * np.pi / 180) ** 2 * 1e15
    # block index at the end of the file gives the offset of block <src>; if src == 0 it directly follows the YAML
    if src == 0: off = i + 5
    else:
        size = int(_sess().head(B + key, timeout=60).headers["Content-Length"]); tail = _rng(key, size - 4000, size - 1); j = tail.rfind(b"#ASDF BLOCK INDEX")
        off = [int(v) for v in re.findall(rb"^- (\d+)", tail[j:], re.M)][src]
    hd = _rng(key, off, off + 5); assert hd[:4] == b"\xd3BLK", (key, hd)
    hs = struct.unpack(">H", hd[4:6])[0]; bh = _rng(key, off + 6, off + 6 + hs - 1); flags, comp, alloc, used, dsize = struct.unpack(">I4sQQQ", bh[:32])
    assert comp.rstrip(b"\0") == b"lz4" and dsize == NX * NX * 4, (key, comp, dsize)
    p = off + 6 + hs; end = p + used; blocks = []
    while p < end:
        n = struct.unpack(">I", _rng(key, p, p + 3))[0]; blocks.append([p + 4, n]); p += 4 + n
    assert len(blocks) == -(-dsize // SUB), (key, len(blocks))
    os.makedirs(CHAIN_DIR, exist_ok=True)
    tmp = cp + ".%d.tmp" % threading.get_ident(); json.dump(dict(blocks=blocks, scale=scale, shape=shape), open(tmp, "w")); os.replace(tmp, cp)
    return blocks, scale, shape

def _lit_offset(key, blk, ulen):
    """If the lz4 sub-block is one literal run (incompressible data), return the offset of the raw bytes inside the payload, else -1.
    Verified from the block's own header bytes: size prefix, token 0xF0 and the literal-length bytes summing to the block length."""
    nlen = (ulen - 15) // 255 + 1
    if blk[1] != 4 + 1 + nlen + ulen: return -1
    h = _rng(key, blk[0], blk[0] + 4 + nlen)
    if struct.unpack("<I", h[:4])[0] != ulen or h[4] != 0xF0: return -1
    lb = np.frombuffer(h[5:5 + nlen], dtype=np.uint8)
    if not (lb[:-1] == 255).all() or 15 + int(lb.sum()) != ulen: return -1
    return 5 + nlen

_litcache = {}
def read_rows(key, y0, y1):
    """rows y0..y1 inclusive (clipped to the image) as float32 [nrows, 5000] in nJy per pixel; also returns the first row index.
    Sub-blocks stored as a single literal run are read partially (only the wanted rows); others are fetched whole and decompressed."""
    blocks, scale, shape = chain(key)
    y0 = max(0, int(y0)); y1 = min(NX - 1, int(y1))
    a = y0 * ROWB; e = (y1 + 1) * ROWB; parts = []
    for b in range(a // SUB, (e - 1) // SUB + 1):
        ulen = min(SUB, NX * NX * 4 - b * SUB); lo = max(a, b * SUB) - b * SUB; hi = min(e, b * SUB + ulen) - b * SUB
        if (key, b) not in _litcache: _litcache[(key, b)] = _lit_offset(key, blocks[b], ulen)
        off = _litcache[(key, b)]
        if off >= 0: parts.append(_rng(key, blocks[b][0] + off + lo, blocks[b][0] + off + hi - 1))
        else: parts.append(lz4.block.decompress(_rng(key, blocks[b][0], blocks[b][0] + blocks[b][1] - 1))[lo:hi])
    arr = np.frombuffer(b"".join(parts), dtype="<f4").reshape(y1 - y0 + 1, NX)
    return arr * np.float32(scale), y0

def cutout(key, x, y, half):
    """(2*half+1)^2 cutout centred on the pixel nearest (x, y); nan outside the image.  returns (array nJy/pixel, x0, y0) with x0,y0 the cutout origin"""
    xi, yi = int(round(x)), int(round(y)); arr, ya = read_rows(key, yi - half, yi + half)
    out = np.full((2 * half + 1, 2 * half + 1), np.nan, "f4")
    xa, xb = max(0, xi - half), min(NX - 1, xi + half)
    out[ya - (yi - half):ya - (yi - half) + arr.shape[0], xa - (xi - half):xb - (xi - half) + 1] = arr[:, xa:xb + 1]
    return out, xi - half, yi - half

_masks = {}
def apmask(r, fx, fy, n=None, os_=7):
    """fractional-coverage circular aperture mask of radius r px centred at sub-pixel offset (fx, fy) from the centre pixel of a (2n+1)^2 stamp"""
    if n is None: n = int(np.ceil(r)) + 1
    g = (np.arange((2 * n + 1) * os_) + 0.5) / os_ - 0.5 - n
    xx, yy = np.meshgrid(g - fx, g - fy)
    m = ((xx ** 2 + yy ** 2) <= r * r).reshape(2 * n + 1, os_, 2 * n + 1, os_).mean(axis=(1, 3))
    return m, n

def forced(cut, cx, cy, radii_px, step=None, excl=20.0):
    """aperture sums at (cx, cy) [cutout pixel coordinates] for each radius, with local background and empirical error.
    For each radius: sums of the same aperture on a grid over the cutout (spacing 2r+1 px, none within `excl` px of the source or touching
    a non-finite pixel); background per aperture = median of those sums, sigma = 1.4826 * MAD.
    returns dict r -> (flux, sigma, n_empty, background_sum, frac_valid)"""
    out = {}; ny, nx = cut.shape
    for r in radii_px:
        xi, yi = int(round(cx)), int(round(cy)); m, n = apmask(r, cx - xi, cy - yi)
        if yi - n < 0 or xi - n < 0 or yi + n >= ny or xi + n >= nx:
            out[r] = (np.nan, np.nan, 0, np.nan, 0.0); continue
        st = cut[yi - n:yi + n + 1, xi - n:xi + n + 1]; valid = np.isfinite(st)
        fv = float((m * valid).sum() / m.sum())
        s = float(np.nansum(st * m)) if fv > 0.9 else np.nan
        m0, n0 = apmask(r, 0.0, 0.0); stp = step or (2 * n0 + 1); sums = []
        for gy in range(n0, ny - n0, stp):
            for gx in range(n0, nx - n0, stp):
                if (gx - cx) ** 2 + (gy - cy) ** 2 < excl ** 2: continue
                q = cut[gy - n0:gy + n0 + 1, gx - n0:gx + n0 + 1]
                if not np.isfinite(q).all(): continue
                sums.append(float((q * m0).sum()))
        if len(sums) < 30:
            out[r] = (np.nan, np.nan, len(sums), np.nan, fv); continue
        sums = np.array(sums); med = np.median(sums); sig = 1.4826 * np.median(np.abs(sums - med))
        out[r] = (s - med, sig, len(sums), med, fv)
    return out

def lit(key, b, blocks, ulen):
    """cached _lit_offset"""
    if (key, b) not in _litcache: _litcache[(key, b)] = _lit_offset(key, blocks[b], ulen)
    return _litcache[(key, b)]

def strip_measure(arr, y0, x, y, radii_px, half_rows=9, xhalf=400, excl=20.0):
    """Forced aperture photometry on a full-width strip of rows `arr` (nJy/px; first row = image row y0; non-finite = no data).
    Source aperture at (x, y) (0-indexed image pixels, sub-pixel centred mask); empty apertures of the same radius centred on the source's
    row at integer pixels spaced (2n+1) px along x within +-xhalf px, none within `excl` px of the source or touching a pixel without data.
    background = median of the empty sums, sigma = 1.4826 MAD.  returns dict r -> (flux, sigma, n_empty, background_sum, frac_valid)"""
    xi, yi = int(round(x)), int(round(y)); st = np.full((2 * half_rows + 1, NX), np.nan, "f4")
    st[y0 - (yi - half_rows):y0 - (yi - half_rows) + arr.shape[0]] = arr
    out = {}; cy = half_rows
    for r in radii_px:
        m, n = apmask(r, x - xi, y - yi)
        if n > half_rows or xi - n < 0 or xi + n >= NX:
            out[r] = (np.nan, np.nan, 0, np.nan, 0.0); continue
        q = st[cy - n:cy + n + 1, xi - n:xi + n + 1]; valid = np.isfinite(q); fv = float((m * valid).sum() / m.sum())
        s = float(np.nansum(q * m)) if fv > 0.9 else np.nan
        m0, n0 = apmask(r, 0.0, 0.0); stp = 2 * n0 + 1
        g0 = xi - (min(xhalf, xi - n0) // stp) * stp; gxs = np.arange(g0, min(NX - n0, xi + xhalf + 1), stp); gxs = gxs[np.abs(gxs - xi) >= excl]
        if len(gxs) == 0:
            out[r] = (np.nan, np.nan, 0, np.nan, fv); continue
        idx = gxs[:, None] + np.arange(-n0, n0 + 1)[None, :]                       # [na, 2n0+1]
        w = st[cy - n0:cy + n0 + 1][:, idx]                                          # [2n0+1, na, 2n0+1]
        sums = np.einsum("yax,yx->a", np.nan_to_num(w), m0); good = np.isfinite(w).all(axis=(0, 2)); sums = sums[good]
        if len(sums) < 20:
            out[r] = (np.nan, np.nan, len(sums), np.nan, fv); continue
        med = np.median(sums); sig = 1.4826 * np.median(np.abs(sums - med))
        out[r] = (s - med, sig, len(sums), med, fv)
    return out

def strip_forced(key, x, y, radii_px, half_rows=9, xhalf=400, excl=20.0):
    """strip_measure on rows fetched for one position (read_rows)"""
    yi = int(round(y)); arr, ya = read_rows(key, yi - half_rows, yi + half_rows)
    return strip_measure(arr, ya, x, y, radii_px, half_rows, xhalf, excl)
