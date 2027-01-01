import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[v] = '1'
import numpy as np
from scipy import ndimage

# PR1055 verbatim sharp-seed detector (muse_hotpix 01_census.seed_list,
# with PR1055 Amendment A2 NaN-fill fix). DQ-blind: no DQ input at all.

def _neigh_max(d):
    p = np.pad(d, 1, mode="edge")
    return np.maximum.reduce([p[:-2,:-2],p[:-2,1:-1],p[:-2,2:],p[1:-1,:-2],
                              p[1:-1,2:],p[2:,:-2],p[2:,1:-1],p[2:,2:]])

def seed_list(data, err, sigmin=5.0):
    """Return loose-or-stricter sharp seeds at sigmin: y,x,sig,exc,valid_count.
    Non-finite pixels are median-filled ONLY for filter arithmetic; the
    candidate valid mask still requires original finite data/err."""
    data = np.asarray(data, dtype=np.float32)
    err = np.asarray(err, dtype=np.float32)
    valid0 = np.isfinite(data) & np.isfinite(err) & (err > 0)
    fin = np.isfinite(data)
    d = np.where(fin, data, float(np.nanmedian(data)) if fin.any() else 0.0).astype(np.float32)
    ef = np.isfinite(err) & (err > 0)
    e = np.where(ef, err, float(np.nanmedian(err[ef])) if ef.any() else 1.0).astype(np.float32)
    med = ndimage.median_filter(d, size=3, mode="nearest")
    exc = d - med
    with np.errstate(divide="ignore", invalid="ignore"):
        sig = np.where(e > 0, exc / np.where(e > 0, e, 1), 0).astype(np.float32)
    mx = ndimage.maximum_filter(d, size=3, mode="nearest")
    nmax = _neigh_max(d)
    s3 = ndimage.uniform_filter(exc, size=3, mode="nearest") * 9.0
    denom = np.where(exc > 0, exc, 1)
    mask = (valid0 & (d >= mx) & (sig >= sigmin) & (exc > 0)
            & (((nmax - med) / denom) <= 0.35) & ((s3 / denom) <= 1.90))
    mask[:2, :] = False; mask[-2:, :] = False; mask[:, :2] = False; mask[:, -2:] = False
    y, x = np.nonzero(mask)
    return (y.astype(np.int32), x.astype(np.int32),
            sig[y, x].astype(np.float32), exc[y, x].astype(np.float32),
            int(valid0[2:-2, 2:-2].sum()))
