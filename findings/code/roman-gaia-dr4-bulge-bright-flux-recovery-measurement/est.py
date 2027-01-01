"""Stamp estimator for muse_gaiadr4brightflux (frozen in RULES.md).
Stamp is 401x401, centre index 200, values sky-subtracted nJy/pix (NaN allowed).
mask True = masked pixel (neighbour). Returns aperture growth, corridors, totals."""
import numpy as np

C = 200
RADII = [5, 10, 20, 40, 70, 100]
_yy, _xx = np.mgrid[-C:C + 1, -C:C + 1]
_R2 = _xx ** 2 + _yy ** 2
_DISCS = {r: (_R2 <= r * r) for r in RADII}
_CORE11 = np.zeros((401, 401), bool); _CORE11[C - 5:C + 6, C - 5:C + 6] = True


def _corr(stamp, mask, rows, cols):
    sub = stamp[np.ix_(rows, cols)]
    m = mask[np.ix_(rows, cols)]
    finite = np.isfinite(sub) & (~m)
    s = float(np.sum(np.where(finite, sub, 0.0)))
    return s, float(m.mean()) if m.size else 1.0


def corridor_slices(direction, lo, hi):
    c = C
    if direction == '+x':
        return np.arange(c - 2, c + 3), np.arange(c + lo, c + hi + 1)
    if direction == '-x':
        return np.arange(c - 2, c + 3), np.arange(c - hi, c - lo + 1)
    if direction == '+y':
        return np.arange(c + lo, c + hi + 1), np.arange(c - 2, c + 3)
    if direction == '-y':
        return np.arange(c - hi, c - lo + 1), np.arange(c - 2, c + 3)
    raise ValueError(direction)


def measure_stamp(stamp, mask):
    out = {}
    vals = np.where(mask, np.nan, stamp.astype(float))
    for r in RADII:
        d = _DISCS[r]
        sub = vals[d]
        out[f'F{r}'] = float(np.nansum(sub)) if np.isfinite(sub).any() else np.nan
        out[f'maskfrac{r}'] = float(mask[d].mean())
        out[f'nanfrac{r}'] = float((~np.isfinite(stamp[d])).mean())
    out['nanfrac_core11'] = float((~np.isfinite(stamp[_CORE11])).mean())
    core = vals[_CORE11]
    out['peak11'] = float(np.nanmax(core)) if np.isfinite(core).any() else np.nan
    for direction in ('+x', '-x', '+y', '-y'):
        s_full, mf_full = _corr(stamp, mask, *corridor_slices(direction, 11, 200))
        s_bey, mf_bey = _corr(stamp, mask, *corridor_slices(direction, 101, 200))
        tag = direction.replace('+', 'p').replace('-', 'm')
        out[f'corr_{tag}'] = s_full
        out[f'corr_{tag}_maskfrac'] = mf_full
        out[f'bey_{tag}'] = s_bey
        out[f'bey_{tag}_maskfrac'] = mf_bey
    bey_all = out['bey_px'] + out['bey_mx'] + out['bey_py'] + out['bey_my']
    out['F_tot'] = out['F100'] + bey_all
    out['F_tot_x'] = out['F100'] + out['bey_px'] + out['bey_mx']
    return out
