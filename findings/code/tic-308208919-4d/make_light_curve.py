"""Light curve of TIC 308208919 (SSSPM J0030-3427) from public TESS full-frame images, sectors 2, 29, 69, 96, 106, 107.
usage: python3 make_light_curve.py <folder with TESScut files of 11 x 11 pixels named *_sNNN.fits>; writes one light_curve_sNNN.csv per sector
Method (the same as in the blind search that found the signal; it was fixed before this star was looked at):
1. The sector's median image is subtracted, so steady neighbours drop out. 2. In every image the pixels around the star (7 x 7 in sectors 2 and 29, 5 x 5 in the later ones, as in the search) are fitted with the star's spot, a flat sky, a sloping sky and small shifts of the whole image.
3. Slow changes go out with a running median of one day; what still follows the sky or the shifts is taken out. 4. The star's own spin and its overtones go out where they are significant, then a running median of 0.45 day.
One unit = the dwarf's own light, from its TESS magnitude of 16.212 (TESS Input Catalog). Images faster than 10 minutes are averaged to 10 minutes."""
import sys, glob, re, warnings; import numpy as np, pandas as pd; from astropy.io import fits; from astropy.wcs import WCS
warnings.filterwarnings("ignore"); RA, DEC, PMRA, PMDEC, TMAG, ZERO = 7.542088, -34.449942, -105.74, -281.91, 16.212, 20.44      # position of 2016.0, motion in mas per year
mad = lambda a: 1.4826 * np.median(np.abs(a - np.median(a)))
def running_median(t, y, window, step, least):
    g = np.arange(t[0], t[-1] + step, step); m = np.array([np.median(y[a:b]) if b - a >= least else np.nan for a, b in zip(np.searchsorted(t, g - window / 2), np.searchsorted(t, g + window / 2))]); ok = np.isfinite(m); return np.interp(t, g[ok], m[ok])
def star_fit(F, x, y):
    """F: small square images, star at pixel (x, y). Light of the star, sky, image shifts and misfit in every image"""
    M = np.median(F, 0); n = len(M); c = n // 2; Y, X = np.mgrid[:n, :n]; spot = np.exp(-((X - x)**2 + (Y - y)**2) / (2 * .75**2)); spot /= spot.sum(); gy, gx = np.gradient(M)
    A = np.stack([a.ravel() for a in (spot, np.ones((n, n)), X - c, Y - c, gx, gy)], 1); w = 1 / np.sqrt(M - M.min() + 150).ravel(); D = (F - M).reshape(len(F), -1); C = D @ (np.linalg.pinv(A * w[:, None]) * w).T; return C[:, 0], C[:, 1], C[:, 4], C[:, 5], np.sqrt(((D - C @ A.T)**2).mean(1))
def take_out_spin(t, y):
    """up to six waves of 1.7 to 32 hours, each with one overtone, as long as a wave gains more than 30 in chi2"""
    x = t - t[0]; f = np.arange(.75, 14, .25 / x[-1]); f = f[f < .95 * .5 / np.median(np.diff(t))]; r = y - np.median(y); W = []
    for _ in range(6):
        ok = np.abs(r) < 4 * mad(r); j, n = np.unique(np.floor(x[ok] * 72), return_inverse=True, return_counts=True)[1:]; tb, yb, wb = np.bincount(j, x[ok]) / n, np.bincount(j, r[ok]) / n, n / mad(r)**2; yb = yb - (wb * yb).sum() / wb.sum(); p = []
        for v in f: c, s = np.cos(2 * np.pi * v * tb), np.sin(2 * np.pi * v * tb); a, b, cc, cs = (wb * yb * c).sum(), (wb * yb * s).sum(), (wb * c * c).sum(), (wb * c * s).sum(); ss = wb.sum() - cc; p.append((a * a * ss + b * b * cc - 2 * a * b * cs) / (cc * ss - cs * cs))
        if max(p) < 30: break
        W.append(f[int(np.argmax(p))]); B = np.stack([np.ones(len(x))] + [g(2 * np.pi * v * h * x) for v in W for h in (1, 2) if v * h < 18 for g in (np.cos, np.sin)], 1); ok = np.abs(r) < 4 * mad(r)
        for _ in range(3): r = y - B @ np.linalg.lstsq(B[ok], y[ok], rcond=None)[0]; ok = np.abs(r) < 4 * mad(r)
    return r, len(W)
def measure(path):
    h = fits.open(path); d = h[1].data; good = (d["QUALITY"] == 0) & np.isfinite(d["TIME"]); t = d["TIME"][good] + 0.; F = d["FLUX"][good].astype(float); sector = int(re.search(r"_s(\d+)", path)[1])
    step = max(1, round(600 / (np.median(np.diff(t)) * 86400))); m = len(t) // step * step; F = F[:m].reshape(-1, step, *F.shape[1:]).mean(1); t = t[:m].reshape(-1, step).mean(1)
    yr = (t.mean() - 388.5) / 365.25; ra, dec = RA + PMRA * yr / 3.6e6 / np.cos(np.radians(DEC)), DEC + PMDEC * yr / 3.6e6; x, y = [float(v) for v in WCS(h[2].header).all_world2pix(ra, dec, 0)]; i, j = round(y), round(x)       # where the dwarf was at that time
    a = 3 if sector < 56 else 2; star, sky, sx, sy, misfit = star_fit(F[:, i - a:i + a + 1, j - a:j + a + 1], x - j + a, y - i + a); f = star / 10**(-.4 * (TMAG - ZERO)); use = (np.abs(sky - np.median(sky)) < 8 * mad(sky)) & (misfit < np.median(misfit) + 8 * mad(misfit))
    f = f - running_median(t, f, 1., .05, 8); B = np.stack([np.ones(len(f)), sky - np.median(sky), sx - np.median(sx), sy - np.median(sy)], 1); ok = use.copy()
    for _ in range(3): c = np.linalg.lstsq(B[ok], f[ok], rcond=None)[0]; r = f - B @ c; s = mad(r[ok]); ok &= np.abs(r) < 5 * s
    k = use & (r < 4 * s); t, r = t[k], r[k]                                                  # single bright spikes go out, dips stay
    r, waves = take_out_spin(t, r); r = r - running_median(t, r, .45, .04, 6); b = np.floor((t - t[0]) / .5); e = np.array([max(mad(r[np.abs(b - u) <= 1]), .7 * mad(r)) for u in b])      # error from the scatter of the day around
    j, n = np.unique(np.floor(t * 36), return_inverse=True, return_counts=True)[1:]; W = np.bincount(j, 1 / e**2); q = np.bincount(j, r / e**2) / W; q = (q * np.sqrt(W))[n >= max(2, np.median(n) * .6)]; e = e * max(1, mad(q))      # enlarged when 40-minute means scatter more than that
    return pd.DataFrame(dict(bjd_tdb=(t + 2457000).round(6), flux=(1 + r).round(5), error=e.round(5), sector=sector, minutes=round(np.median(np.diff(t)) * 1440))), waves
if __name__ == "__main__":
    for p in sorted(glob.glob(sys.argv[1] + "/*_s*.fits")):
        g, waves = measure(p); g.to_csv(f"light_curve_s{g.sector[0]:03d}.csv", index=False); print("sector", g.sector[0], len(g), "points, error %.2f %%," % (100 * g.error.median()), g.minutes[0], "minutes,", waves, "waves taken out")
