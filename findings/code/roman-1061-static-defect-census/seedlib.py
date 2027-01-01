import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[v] = '1'
import numpy as np

# Frozen DQ-blind sharp seed, identical to the seed arm of the mirrored
# PR923/kepcosmic detector (detect_fast.detect_both).
# Copied verbatim from code/muse_kephotpix/seedlib.py (read-only sibling)
# for muse_1061hotpixels; definition unchanged:
#   valid = finite SCI & finite ERR & ERR>0 (centre pixel)
#   non-finite SCI filled with the 128x128 block median for neighbour maps
#   seed  = 3x3 local maximum AND (SCI - median-of-8-neighbours)/ERR >= 10
#   2 px border excluded. DQ is NOT used. Inverted arm mirrors with a
#   local minimum and the negated significance (detect_both inverted maps).

def _pad(a):
    p = np.empty((a.shape[0] + 2, a.shape[1] + 2), dtype=a.dtype)
    p[1:-1, 1:-1] = a
    p[0, :] = p[1, :]; p[-1, :] = p[-2, :]
    p[:, 0] = p[:, 1]; p[:, -1] = p[:, -2]
    return p

def block_median(a, bs=128):
    h, w = a.shape
    ph = ((h + bs - 1) // bs) * bs; pw = ((w + bs - 1) // bs) * bs
    ap = np.pad(a, ((0, ph - h), (0, pw - w)), mode='edge')
    r = ap.reshape(ph // bs, bs, pw // bs, bs)
    med = np.nanmedian(r, axis=(1, 3))
    return np.repeat(np.repeat(med, bs, axis=0), bs, axis=1)[:h, :w]

def seeds(sci, err, sig_thresh=10.0, border=2):
    a32 = np.asarray(sci, dtype=np.float32)
    e = np.asarray(err, dtype=np.float32)
    valid = np.isfinite(a32) & np.isfinite(e) & (e > 0)
    bg = block_median(a32, 128)
    af = np.where(np.isfinite(a32), a32, bg).astype(np.float64)
    p = _pad(af)
    neigh = [p[:-2, :-2], p[:-2, 1:-1], p[:-2, 2:], p[1:-1, :-2],
             p[1:-1, 2:], p[2:, :-2], p[2:, 1:-1], p[2:, 2:]]
    neigh_med = np.median(np.stack(neigh), axis=0)
    neigh_max = np.maximum.reduce(neigh)
    neigh_min = np.minimum.reduce(neigh)
    del neigh, p
    e64 = e.astype(np.float64)
    with np.errstate(invalid='ignore', divide='ignore'):
        sigN = (af - neigh_med) / e64
    b = border
    seed_r = valid & (af >= neigh_max - 1e-9) & (sigN >= sig_thresh)
    seed_i = valid & (af <= neigh_min + 1e-9) & (sigN <= -sig_thresh)
    for s in (seed_r, seed_i):
        s[:b, :] = False; s[-b:, :] = False; s[:, :b] = False; s[:, -b:] = False
    ry, rx = np.nonzero(seed_r)
    iy, ix = np.nonzero(seed_i)
    return dict(
        valid_count=int(valid.sum()),
        ry=ry.astype(np.int32), rx=rx.astype(np.int32),
        rsig=sigN[ry, rx].astype(np.float32),
        iy=iy.astype(np.int32), ix=ix.astype(np.int32),
        isig=(-sigN[iy, ix]).astype(np.float32),
    )
