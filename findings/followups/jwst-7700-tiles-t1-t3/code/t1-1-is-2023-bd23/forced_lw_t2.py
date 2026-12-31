"""Secondary measurement: forced photometry of the accepted links in the F322W2 images taken at the same time on the long-wave detectors.

usage: forced_lw.py <lw_dir> <out.json>      lw_dir: strips of the _cal SCI arrays, <i>_<k>.npy (48 exposures), and <i>.json (orbit position per exposure)
Background: mean of the same dither in the other two epochs (the pointings repeat to a hundredth of a pixel). PSF: a Gaussian whose width is fitted to the most compact sources in
the strips (seen in two dithers); its flux is corrected to a 10-pixel (0.63 arcsec) radius on the same stars. Chance level: 300 displaced copies of the path.
"""
import glob
import json
import sys

import numpy as np
from scipy import ndimage as ndi


def row_clean(d):
    d = d.copy()
    for a in range(4):
        s = slice(512 * a, 512 * (a + 1)); d[:, s] -= np.nanmedian(d[:, s], axis=1)[:, None]
    return d


def gauss(dx, dy, sig, tx=0.0, ty=0.0):
    return np.mean([np.exp(-((dx - s * tx) ** 2 + (dy - s * ty) ** 2) / 2 / sig ** 2) for s in (-.4, -.2, 0, .2, .4)], axis=0) / (2 * np.pi * sig ** 2)


def phot(d, x, y, sig, tx=0.0, ty=0.0, r=3):
    x0, y0 = int(round(x)), int(round(y))
    if not (r < x0 < d.shape[1] - r - 1 and r < y0 < d.shape[0] - r - 1):
        return 0.0, 0.0
    c = d[y0 - r:y0 + r + 1, x0 - r:x0 + r + 1].astype(float); g = np.mgrid[-r:r + 1, -r:r + 1]; ok = np.isfinite(c); P = gauss(g[1] - (x - x0), g[0] - (y - y0), sig, tx, ty)
    if P[ok].sum() < 0.8 * P.sum():
        return 0.0, 0.0
    p = P[ok] - P[ok].mean(); return float((p * c[ok]).sum()), float((p ** 2).sum())


def same_star(a, b):
    """Sources of image a that are also in image b at the dither offset (found by cross-correlation): removes hot pixels and cosmic rays."""
    from scipy.signal import fftconvolve
    f = lambda q: np.clip(ndi.gaussian_filter(np.nan_to_num(q - np.nanmedian(q)), 1.0), -0.02, 0.2); A, B = f(a), f(b); c = fftconvolve(B, A[::-1, ::-1], mode="same"); cy, cx = np.array(c.shape) // 2; w = c[cy - 12:cy + 13, cx - 90:cx + 91].copy(); w[7:18, 85:96] = -np.inf
    dy, dx = np.unravel_index(np.argmax(w), w.shape); dy, dx = dy - 12 + (0 if c.shape[0] % 2 else 1), dx - 90 + (0 if c.shape[1] % 2 else 1); return ndi.maximum_filter(np.roll(B, (-dy, -dx), (0, 1)), 3), (int(dx), int(dy)), A


def stars(im, im2):
    """Width and aperture correction from compact isolated sources seen at the same sky position in two dithers."""
    B2, shift, A2 = same_star(im, im2); assert abs(abs(shift[0]) - 48) <= 2 and abs(shift[1]) <= 3, shift
    b = im - np.nanmedian(im); s = 1.4826 * np.nanmedian(np.abs(b)); sm = ndi.gaussian_filter(np.nan_to_num(b), 0.8); pk = np.argwhere((sm == ndi.maximum_filter(sm, 25)) & (sm > 30 * s)); out = []; g = np.mgrid[-12:13, -12:13]; R = np.hypot(*g)
    for y, x in pk:
        if not (14 < y < im.shape[0] - 15 and 14 < x < im.shape[1] - 15):
            continue
        if B2[y, x] < 0.5 * A2[y, x]:
            continue
        c = b[y - 12:y + 13, x - 12:x + 13]
        if not np.isfinite(c[R < 4]).all() or np.isfinite(c).mean() < 0.95:
            continue
        c = np.nan_to_num(c - np.nanmedian(c[R > 10])); best = None
        for sig in np.arange(0.6, 1.61, 0.05):
            for ox in np.arange(-.5, .51, .125):
                for oy in np.arange(-.5, .51, .125):
                    p = gauss(g[1] - ox, g[0] - oy, sig); m = R < 3.6; q = p[m] - p[m].mean(); f = (q * c[m]).sum() / (q ** 2).sum(); e = ((c[m] - c[m].mean() - f * q) ** 2).sum()
                    if best is None or e < best[0]:
                        best = (e, sig, f)
        if best[2] > 0:
            out.append((best[1], 2.5 * np.log10(c[R < 10].sum() / best[2]) if c[R < 10].sum() > 0 else np.nan))
    return out


def main():
    lw, out = sys.argv[1:3]; R = []; J = sorted(glob.glob(f"{lw}/[0-9]*.json"), key=lambda f: int(f.replace("\\", "/").split("/")[-1][:-5])); S = []; data = []
    for f in J:
        i = int(f.replace("\\", "/").split("/")[-1][:-5]); m = json.load(open(f)); I = np.array([np.load(f"{lw}/{i}_{k}.npy") for k in range(48)]); S += stars(I[0], I[8]); D = np.array([row_clean(I[k] - 0.5 * (I[(k + 16) % 48] + I[(k + 32) % 48])) for k in range(48)]); data.append((i, m, D))
    w = np.array([a for a, _ in S]); lo = np.percentile(w, 5); sel = [(a, b) for a, b in S if a <= lo + 0.1]; sig = float(np.median([a for a, _ in sel])); ap = float(np.nanmedian([b for _, b in sel])); print("widths found", np.percentile(w, [5, 25, 50]).round(2).tolist()); print("stars", len(sel), "of", len(S), "width px", round(sig, 2), "aperture correction", round(ap, 3))
    for i, m, D in data:
        x, y, mj = np.array(m["x"]), np.array(m["y"]), np.array(m["mjd"]); ep = np.repeat([0, 1, 2], 16)
        v = np.array([(1.4826 * np.nanmedian(np.abs(d - np.nanmedian(d)))) ** 2 for d in D])
        def sums(dx, dy):
            M = np.array([phot(D[k], x[k] + dx, y[k] + dy, sig) for k in range(48)]) / v[:, None]; a = [M[:, 0].sum() / np.sqrt(max(M[:, 1].sum(), 1e-9))]; f = M[:, 0].sum() / max(M[:, 1].sum(), 1e-9)
            return a + [M[ep == j, 0].sum() / np.sqrt(max(M[ep == j, 1].sum(), 1e-9)) for j in range(3)], f, M[:, 1].sum(), int((M[:, 1] > 0).sum())
        s, f, wt, n = sums(0, 0); rng = np.random.default_rng(7); off = np.array([sums(r * np.cos(a), r * np.sin(a))[0] for r, a in zip(rng.uniform(6, 30, 300), rng.uniform(0, 2 * np.pi, 300))]); sc = 1.4826 * np.median(np.abs(off - np.median(off, 0)), 0)
        e = sc[0] / np.sqrt(wt); sn = np.array(s) / sc; mx = float((off[:, 0] / sc[0]).max()); R.append(dict(link=i + 1, module=m["module"], sn=float(sn[0]), sn_epoch=sn[1:].tolist(), displaced_max=mx, exposures=n, mag=float(m["zp"] - 2.5 * np.log10(f) - ap) if f > 0 else None, limit_3sigma=float(m["zp"] - 2.5 * np.log10(3 * e) - ap), detected=bool(sn[0] >= 4 and sn[0] > mx)))
        print(i + 1, m["module"], "S/N", round(R[-1]["sn"], 1), np.round(sn[1:], 1).tolist(), "displaced max", round(mx, 1), "AB F322W2", R[-1]["mag"] and round(R[-1]["mag"], 2), "3-sigma limit", round(R[-1]["limit_3sigma"], 2), "detected", R[-1]["detected"])
    json.dump(dict(width_px=sig, aperture_corr=ap, n_stars=len(sel), links=R), open(out, "w"), indent=1)


if __name__ == "__main__":
    main()
