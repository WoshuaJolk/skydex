"""Trail estimator for muse_satbleed. Stamp conventions (frozen in RULES.md):
stamp is 521x521, centre index 260, values are sky-subtracted nJy/pix,
mask True = masked pixel (other catalogue source). Profiles sum 3 pixels
across, offsets 9..260 px from centre (252 steps)."""
import numpy as np

C = 260
OFF0 = 9
OFF1 = 260  # inclusive

def _prof_lines(stamp, mask, rows, cols, axis=1):
    sub = stamp[np.ix_(rows, cols)].astype(float)
    m = mask[np.ix_(rows, cols)]
    sub = np.where(m, np.nan, sub)
    return np.sum(sub, axis=axis)

def profiles(stamp, mask):
    """Return dict direction -> 3-pixel profile at offsets 9..260 (len 252).
    Keys: yp, ym, xp, xm, yp_shift41, ym_shift41. NaN where any pixel masked."""
    out = {}
    r = np.arange(C + OFF0, C + OFF1 + 1); c3 = np.arange(C - 1, C + 2)
    rm_ = np.arange(C - OFF0, C - OFF1 - 1, -1)
    out["yp"] = _prof_lines(stamp, mask, r, c3)
    out["ym"] = _prof_lines(stamp, mask, rm_, c3)
    out["xp"] = _prof_lines(stamp, mask, c3, r, axis=0)
    out["xm"] = _prof_lines(stamp, mask, c3, rm_, axis=0)
    cs = np.arange(C + 41 - 1, C + 41 + 2)
    out["yp_shift41"] = _prof_lines(stamp, mask, r, cs)
    out["ym_shift41"] = _prof_lines(stamp, mask, r[::-1], cs)
    return out

def length_beyond8(prof, threshold):
    """Last offset above threshold, minus 8 (0 if none). Gaps of <=3
    consecutive at/below (or NaN) steps are bridged; run ends at 4th gap."""
    last = -1  # index in prof of last above-threshold step
    gap = 0
    for i, v in enumerate(prof):
        if np.isfinite(v) and v > threshold:
            last = i; gap = 0
        else:
            gap += 1
            if last >= 0 and gap > 3:
                break
            if last < 0 and gap > 3:
                # no above-threshold step seen yet in first 4 steps: keep
                # scanning is pointless only if we require contiguity from
                # offset 9; frozen rule walks from offset 9, so a run that
                # never starts within the first 4 steps has length 0 unless
                # a later step is above (bleed must be contiguous from core).
                break
    if last < 0:
        return 0
    return int((OFF0 + last) - 8)

def corridor(stamp, mask, direction):
    """5-pix-wide corridor sum, offsets 9..260. Returns (sum, masked_frac)."""
    if direction == "yp":
        rows = np.arange(C + OFF0, C + OFF1 + 1); cols = np.arange(C - 2, C + 3)
    elif direction == "ym":
        rows = np.arange(C - OFF1, C - OFF0 + 1); cols = np.arange(C - 2, C + 3)
    elif direction == "xp":
        rows = np.arange(C - 2, C + 3); cols = np.arange(C + OFF0, C + OFF1 + 1)
    elif direction == "xm":
        rows = np.arange(C - 2, C + 3); cols = np.arange(C - OFF1, C - OFF0 + 1)
    else:
        raise ValueError(direction)
    sub = stamp[np.ix_(rows, cols)].astype(float)
    m = mask[np.ix_(rows, cols)]
    frac = float(m.mean()) if m.size else 1.0
    s = float(np.nansum(np.where(m, np.nan, sub))) if np.isfinite(sub).any() else np.nan
    return s, frac

def all_lengths(profs, sigma_pix_njy):
    """Lengths at 5/20/100 x sigma_3 for every profile key."""
    s3 = np.sqrt(3.0) * sigma_pix_njy
    out = {}
    for k, p in profs.items():
        for lab, mult in (("5", 5.0), ("20", 20.0), ("100", 100.0)):
            out[f"len_{k}_{lab}"] = length_beyond8(p, mult * s3)
    return out
