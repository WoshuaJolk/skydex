"""Is the brightness scale of make_light_curve.py right? The steady image of every sector is compared with all stars of the TESS Input Catalog (stars.csv), drawn as Gaussian spots of 0.75 pixels like the dwarf itself.
scale = light found / light expected; a dip depth divided by it no longer depends on the assumed spot shape or zero point. Writes flux_scale.json.
usage: python3 flux_scale.py <folder with the TESScut files used by make_light_curve.py>"""
import sys, glob, re, json, warnings; import numpy as np, pandas as pd; from astropy.io import fits; from astropy.wcs import WCS; from scipy.optimize import minimize
warnings.filterwarnings("ignore"); RA, DEC, ZERO = 128.754674, 12.485578, 20.44; N = pd.read_csv("stars.csv"); D = json.load(open("results.json"))["depth"]["by_sector"]; F = 10**(-.4 * (N.tmag.values - ZERO)); rows = []
for f in sorted(glob.glob(sys.argv[1] + "/*_s*.fits")):
    H = fits.open(f); d = H[1].data; g = (d["QUALITY"] == 0) & np.isfinite(d["TIME"]); I = np.nanmedian(d["FLUX"][g].astype(float), 0); w = WCS(H[2].header); yr = (np.median(d["TIME"][g]) + 2457000 - 2451545) / 365.25; yd = yr - 16; s = str(int(re.search(r"_s(\d+)", f)[1]))
    xs, ys = w.all_world2pix(N.ra + N.pmra * yr / 3.6e6 / np.cos(np.radians(DEC)), N.dec + N.pmdec * yr / 3.6e6, 0); x, y = [float(v) for v in w.all_world2pix(RA - 106.26 * yd / 3.6e6 / np.cos(np.radians(DEC)), DEC - 13.61 * yd / 3.6e6, 0)]; Y, X = np.mgrid[:I.shape[0], :I.shape[1]]
    def fit(p, sig=None, full=False, rmax=4.2):
        sg = sig or p[2]; M = (F * np.exp(-((X[..., None] - xs - p[0])**2 + (Y[..., None] - ys - p[1])**2) / (2 * sg**2))).sum(2) / (2 * np.pi * sg**2); q = np.hypot(X - x, Y - y) < rmax; B = np.c_[M[q], np.ones(q.sum()), X[q] - x, Y[q] - y]; k = np.linalg.lstsq(B, I[q], rcond=None)[0]; r = I[q] - B @ k; return (k[0], r.std() / I[q].std()) if full else (r**2).sum()
    a = minimize(fit, (0, 0), args=(.75,), method="Nelder-Mead"); b = minimize(fit, (0, 0, .75), method="Nelder-Mead"); A, bad = fit(a.x, .75, True); A2 = fit(a.x, .75, True, 3.2)[0]; A3 = fit(a.x, .75, True, 5.2)[0]
    rows.append(dict(sector=int(s), scale=round(A, 3), scale_smaller_area=round(A2, 3), scale_larger_area=round(A3, 3), shift_pixels=[round(float(v), 2) for v in a.x], unexplained_share=round(float(bad), 3), best_spot_size=round(float(b.x[2]), 2), depth=D[s][0], error=D[s][1], depth_rescaled=round(D[s][0] / A, 3), error_rescaled=round(D[s][1] / A, 3)))
r = pd.DataFrame(rows); print(r.to_string(index=False)); out = dict(sectors=rows)
for n, (a, e) in dict(as_measured=("depth", "error"), rescaled=("depth_rescaled", "error_rescaled")).items(): w = 1 / r[e]**2; m = (w * r[a]).sum() / w.sum(); out[n] = dict(mean_depth=round(m, 3), error=round(w.sum()**-.5, 3), chi2_one_depth=round((w * (r[a] - m)**2).sum(), 1), degrees_of_freedom=len(r) - 1)
json.dump(out, open("flux_scale.json", "w"), indent=1); print({k: v for k, v in out.items() if k != "sectors"})
