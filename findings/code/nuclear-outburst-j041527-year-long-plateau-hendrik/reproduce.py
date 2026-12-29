"""Recomputes the numbers of this entry from the CSV files in this folder (numpy only)."""
import csv, math, os
import numpy as np
D = os.path.dirname(os.path.abspath(__file__))
def col(f, *n):
    r = list(csv.DictReader(open(os.path.join(D, f)))); return [np.array([float(x[k]) for x in r]) for k in n]
def dl(z):
    x = np.linspace(0, z, 2001); y = 1 / np.sqrt(0.3097 * (1 + x) ** 3 + 0.6903)
    return 299792.458 / 67.66 * float(((y[1:] + y[:-1]) / 2 * np.diff(x)).sum()) * (1 + z)
t, G = col("gaia.csv", "mjd", "G"); b = t < 57900
print("quiet level 2014 to March 2017: G %.2f, scatter %.2f, %d visits" % (np.median(G[b]), G[b].std(), b.sum()))
i = G.argmin(); print("peak: G %.2f at MJD %.0f, factor %.0f above the quiet level" % (G[i], t[i], 10 ** (.4 * (np.median(G[b]) - G[i]))))
p = t > 58300; print("plateau: %d visits over %.0f days, mean G %.2f, scatter %.2f, trend %.3f mag per 100 days" % (p.sum(), t[p][-1] - t[p][0], G[p].mean(), G[p].std(), 100 * np.polyfit(t[p], G[p], 1)[0]))
m, w1, w2 = col("neowise.csv", "mjd", "w1", "w2"); q = m < 58000
for n, w, z0, nu in (("3.4 um", w1, 309.5, 8.94e13), ("4.6 um", w2, 171.8, 6.51e13)):
    o = np.median(w[q]); print("NEOWISE %s: %.2f before, %.2f at peak (factor %.1f), %.2f in January 2024 (factor %.1f)" % (n, o, w.min(), 10 ** (.4 * (o - w.min())), w[-1], 10 ** (.4 * (o - w[-1]))))
# infrared energy: blackbody through the two excess fluxes at each visit, summed over time
h, c, k = 6.626e-27, 2.998e10, 1.381e-16
f1 = 309.5e-23 * (10 ** (-.4 * w1) - 10 ** (-.4 * np.median(w1[q]))); f2 = 171.8e-23 * (10 ** (-.4 * w2) - 10 ** (-.4 * np.median(w2[q])))
B = lambda nu, T: 2 * h * nu ** 3 / c ** 2 / (np.exp(h * nu / k / T) - 1)
T = np.linspace(300, 2500, 4401)
for z in (0.117, 0.18):
    a1, a2 = 8.94e13 * (1 + z), 6.51e13 * (1 + z); L = []; TT = []
    for x, y in zip(f1[~q], f2[~q]):
        j = np.argmin(abs(B(a1, T) / B(a2, T) - x / y)); TT.append(T[j]); d = dl(z) * 3.0857e24
        L.append(4 * d ** 2 * y / (1 + z) * 5.6704e-5 * T[j] ** 4 / B(a2, T[j]))
    s = m[~q] * 86400 / (1 + z); E = float(((np.array(L)[1:] + np.array(L)[:-1]) / 2 * np.diff(s)).sum())
    print("z = %.3f: dust temperature %.0f K falling to %.0f K, infrared energy %.1e erg, absolute G at peak %.1f" % (z, TT[0], TT[-1], E, G.min() - 5 * math.log10(dl(z) * 1e5)))
w, F = col("gaia_spectrum.csv", "wavelength_nm", "flux_1e-18_W_m2_nm"); j = (w > 715) & (w < 755)
print("strongest line at %.0f nm; as H-alpha this is redshift %.3f" % (w[j][F[j].argmax()], w[j][F[j].argmax()] / 656.3 - 1))
