"""Recomputes the numbers of this entry from the CSV files in this folder (numpy only)."""
import csv, math, os
import numpy as np
D = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: list(csv.DictReader(open(os.path.join(D, f))))
col = lambda r, k: np.array([float(x[k]) for x in r])
s = rd("lamost.csv"); W = col(s, "wavelength_A"); F = col(s, "flux")
def ew(name, l, half, lo, hi):
    k = abs(W - l) < half; c = np.zeros(len(W), bool)
    for a, b in (lo, hi): c |= (W > a) & (W < b)
    R = F / np.polyval(np.polyfit(W[c], F[c], 1), W); dl = np.gradient(W)
    print("LAMOST %-22s %6.1f +- %.1f angstroms (positive = emission)" % (name, ((R - 1) * dl)[k].sum(), R[c].std() * math.sqrt(k.sum()) * dl[k].mean()))
for l in (8500.35, 8544.44, 8664.52): ew("Ca II %.0f" % l, l, 14, (8450, 8482), (8575, 8640))
ew("Mg I + Fe II 5172", 5173, 18, (5110, 5148), (5200, 5240))
ew("Fe II 5318", 5318, 8, (5285, 5306), (5330, 5375))
ew("H-alpha", 6564.6, 12, (6500, 6545), (6585, 6630))
g = rd("gaia_rvs.csv"); w = col(g, "wavelength_A"); f = col(g, "flux"); f = np.convolve(f, np.ones(5) / 5, "same"); cont = np.median(f)
for l in (8500.35, 8544.44, 8664.52):
    b = (w > l - 7) & (w < l); r = (w > l) & (w < l + 7)
    x, y = w[b][f[b].argmax()], w[r][f[r].argmax()]
    print("Gaia Ca II %.0f: peaks %.0f km/s apart, height %.1f and %.1f times the continuum" % (l, (y - x) / l * 299792.458, f[b].max() / cont, f[r].max() / cont))
p = rd("photometry.csv"); fr = np.arange(1 / 200, 1 / 3, 2e-5)
for n in ("ztf_g", "ztf_r", "ztf_i", "gaia"):
    q = [x for x in p if x["source"] == n]; t = col(q, "mjd"); m = col(q, "mag"); y = m - np.polyval(np.polyfit(t - t.mean(), m, 3), t - t.mean())
    a = 2 * np.pi * np.outer(fr, t); P = ((np.cos(a) @ y) ** 2 + (np.sin(a) @ y) ** 2) * 2 / len(t) / (y ** 2).sum()
    print("%s: %d nights or visits, %.2f to %.2f mag, strongest period %.1f days (power %.2f)" % (n, len(t), m.min(), m.max(), 1 / fr[P.argmax()], P.max()))
d = 1000 / 4.36; print("distance %.0f pc, absolute G %.2f, tangential speed %.0f km/s" % (d, 14.54 - 5 * math.log10(d / 10), 4.74047 * math.hypot(93.61, 29.27) / 4.36))
