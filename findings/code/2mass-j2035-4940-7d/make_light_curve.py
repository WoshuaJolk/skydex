"""Light curve of 2MASS J20352057+4940276 (TIC 303668402) from public TESS full-frame images, sectors 15, 16, 41, 55, 56, 75, 76, 82, 83.
usage: python3 make_light_curve.py <folder with TESScut files of 11 x 11 pixels named *_sNNN.fits>; writes one light_curve_sNNN.csv per sector
Brightness is measured on images from which the sector's median image is subtracted, so steady neighbours drop out. One unit = the dwarf's own light, from its TESS magnitude of 17.748 (TESS Input Catalog)."""
import sys, glob, re, warnings; import numpy as np, pandas as pd; from astropy.io import fits; from astropy.wcs import WCS
warnings.filterwarnings("ignore"); RA, DEC, TMAG, ZERO = 308.836528, 49.673990, 17.748, 20.44
def measure(path):
    h = fits.open(path); d = h[1].data; good = (d["QUALITY"] == 0) & np.isfinite(d["TIME"]); t = d["TIME"][good] + 2457000; F = d["FLUX"][good].astype(float); sector = int(re.search(r"_s(\d+)", path)[1])
    step = max(1, round(600 / (np.median(np.diff(t)) * 86400))); m = len(t) // step * step; F = F[:m].reshape(-1, step, *F.shape[1:]).mean(1); t = t[:m].reshape(-1, step).mean(1)          # 10-minute averages where the data are faster
    x, y = [float(v) for v in WCS(h[2].header).all_world2pix(RA, DEC, 0)]; Y, X = np.mgrid[:F.shape[1], :F.shape[2]]; r = np.hypot(X - x, Y - y); prf = np.exp(-r**2 / (2 * .75**2)); prf /= prf.sum(); core = r < 1.8; ring = (r > 2.6) & (r < 5.5)
    D = F - np.nanmedian(F, 0); sky = np.nanmedian(D[:, ring], 1); f = ((D - sky[:, None, None])[:, core] * prf[core]).sum(1) / (prf[core]**2).sum() / 10**(-.4 * (TMAG - ZERO))
    s = pd.Series(f); f = (s - s.rolling(int(1 / np.median(np.diff(t))) | 1, center=True, min_periods=20).median()).values                                                                    # slow changes: running median of one day
    ok = np.isfinite(f) & (np.abs(sky - np.nanmedian(sky)) < 6 * 1.4826 * np.nanmedian(np.abs(sky - np.nanmedian(sky)))); C = np.c_[np.ones(len(f)), sky, sky**2]
    for _ in range(4): z = f - C @ np.linalg.lstsq(C[ok], f[ok], rcond=None)[0]; sd = 1.4826 * np.nanmedian(np.abs(z[ok])); ok &= np.abs(z) < 6 * sd
    return pd.DataFrame(dict(bjd_tdb=t[ok].round(6), flux=(1 + z[ok]).round(4), error=round(sd, 4), sector=sector, minutes=round(np.median(np.diff(t)) * 1440)))
if __name__ == "__main__":
    L = pd.concat([measure(p) for p in sorted(glob.glob(sys.argv[1] + "/*_s*.fits"))])
    for k, g in L.groupby("sector"): g.to_csv(f"light_curve_s{k:03d}.csv", index=False)
    print(L.groupby("sector").agg(points=("flux", "size"), error=("error", "first"), minutes=("minutes", "first")).to_string())
