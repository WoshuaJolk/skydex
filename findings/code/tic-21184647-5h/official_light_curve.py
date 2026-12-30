"""The same images as reduced by NASA's TESS-SPOC team (Caldwell et al. 2020), as an independent check of make_light_curve.py.
Input: the six public files hlsp_tess-spoc_tess_phot_0000000021184647-sNNNN_tess_v1_lc.fits from MAST (doi 10.17909/t9-wpz1-8s54). usage: python3 official_light_curve.py <folder with these files>
Column PDCSAP_FLUX, readings with quality flag 0, divided by the sector's median; the 200-second readings of sector 72 are averaged to 10 minutes; a running median of 0.7 days is subtracted; single points more than 4 times the scatter above or 8 below go out. Writes official_sNNN.csv."""
import sys, glob, re, numpy as np, pandas as pd; from astropy.io import fits
mad = lambda x: 1.4826 * np.median(np.abs(x - np.median(x)))
for f in sorted(glob.glob(sys.argv[1] + "/*_lc.fits")):
    s = int(re.search(r"-s(\d{4})", f)[1]); d = fits.open(f)[1].data; t, y = d["TIME"] + 0., d["PDCSAP_FLUX"] + 0.; k = np.isfinite(t) & np.isfinite(y) & (d["QUALITY"] == 0); t, y = t[k], y[k] / np.median(y[k]) - 1; c = np.median(np.diff(t)) * 1440
    if c < 9: b = np.floor((t - t[0]) / (10 / 1440) + .02).astype(int); u, j, n = np.unique(b, return_inverse=True, return_counts=True); t, y = (np.bincount(j, t) / n)[n > 1], (np.bincount(j, y) / n)[n > 1]; c = 10.
    g = np.arange(t[0], t[-1] + .05, .05); a, b = np.searchsorted(t, g - .35), np.searchsorted(t, g + .35); m = np.array([np.median(y[i:j]) if j - i > 5 else np.nan for i, j in zip(a, b)]); o = np.isfinite(m); r = y - np.interp(t, g[o], m[o]); sd = mad(r); k = (r < 4 * sd) & (r > -8 * sd)
    pd.DataFrame(dict(bjd_tdb=np.round(t[k] + 2457000, 6), flux=np.round(1 + r[k], 6), error=round(sd, 6), minutes=round(c, 2), sector=s)).to_csv(f"official_s{s:03d}.csv", index=False); print("sector", s, k.sum(), "points, scatter %.2f %%, one per %.1f minutes" % (100 * sd, c))
