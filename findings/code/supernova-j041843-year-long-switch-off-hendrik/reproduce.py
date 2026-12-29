"""Recomputes the numbers of this entry from the CSV files in this folder (numpy only)."""
import csv, math, os
import numpy as np
D = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: list(csv.DictReader(open(os.path.join(D, f))))
Z = 0.038
x = np.linspace(0, Z, 2001); y = 1 / np.sqrt(0.3097 * (1 + x) ** 3 + 0.6903)
dl = 299792.458 / 67.66 * float(((y[1:] + y[:-1]) / 2 * np.diff(x)).sum()) * (1 + Z); DM = 5 * math.log10(dl * 1e5)
print("luminosity distance %.0f Mpc, distance modulus %.2f" % (dl, DM))
g = [r for r in rd("gaia.csv") if r["use_g"] == "True"]
t = np.array([float(r["mjd"]) for r in g]); G = np.array([float(r["g_mag"]) for r in g]); F = np.array([float(r["g_flux"]) for r in g])
print("%d usable Gaia transits, MJD %.1f to %.1f, G %.2f to %.2f" % (len(t), t[0], t[-1], G[0], G[-1]))
q = (t > 56960) & (t < 57130)
print("November 2014 to April 2015: %.2f mag per 100 days" % (np.polyfit(t[q], G[q], 1)[0] * 100))
k = t < 57350
print("first %.0f days: G %.2f to %.2f, factor %.1f" % (t[k][-1] - t[0], G[k].min(), G[k].max(), 10 ** (0.4 * (G[k].max() - G[k].min()))))
q = t > 57340; a, b = np.polyfit(t[q], F[q], 1)
print("from November 2015 the flux falls on a straight line; it would reach zero at MJD %.0f, scatter %.1f%% of the starting flux" % (-b / a, 100 * np.std(F[q] - a * t[q] - b) / F[q][0]))
print("absolute magnitude (G, no dust or colour correction): %.1f at the first Gaia visit" % (G[0] - DM))
for r in rd("decam.csv"):
    print("DECam MJD %s %s: 3-sigma limit %s %s" % (r["mjd"], r["filter"], r["limit_3sigma"], r["note"]))
s = rd("gaia_spectrum.csv"); w = np.array([float(r["wavelength_nm"]) for r in s]); f = np.array([float(r["flux_W_m2_nm"]) for r in s])
for n, l in (("H-alpha", 656.3), ("Ca II triplet", 857)):
    j = abs(w / (1 + Z) - l) < 20; print("%s: peak at %.0f nm observed, redshift %.3f" % (n, w[j][np.argmax(f[j])], w[j][np.argmax(f[j])] / l - 1))
