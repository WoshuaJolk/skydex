"""Recomputes the numbers of this entry from the CSV files in this folder (numpy only)."""
import csv, math, os
import numpy as np
D = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: list(csv.DictReader(open(os.path.join(D, f))))
Z = 0.0477
c, H0, Om = 299792.458, 67.66, 0.3097
x = np.linspace(0, Z, 2001)
y = 1 / np.sqrt(Om * (1 + x) ** 3 + 1 - Om)
dl = c / H0 * float(((y[1:] + y[:-1]) / 2 * np.diff(x)).sum()) * (1 + Z)
print("luminosity distance %.0f Mpc, distance modulus %.2f" % (dl, 5 * math.log10(dl * 1e5)))
g, p = rd("gaia.csv"), rd("panstarrs.csv")
t = np.array([float(r["mjd"]) for r in g]); G = np.array([float(r["G"]) for r in g])
rp = np.array([float(r["RP"] or "nan") for r in g]) + 0.36  # RP to AB
i0 = p[0]; k = int(np.argmin(abs(t - 57005)))
red = [float(r["mag"]) for r in p] + [m for m, a in zip(rp, t) if a <= 57006 and m == m]
print("first Pan-STARRS point to mid-December 2014: %.0f days; red-light magnitudes %.2f to %.2f, factor %.1f" % (t[k] - float(i0["mjd"]), min(red), max(red), 10 ** (0.4 * (max(red) - min(red)))))
print("brightest measured absolute magnitude %.1f (i, galactic dust 0.03 mag)" % (min(red) - 0.03 - 5 * math.log10(dl * 1e5) + 2.5 * math.log10(1 + Z)))
host = 21.05  # late Gaia level (2016); subtracted completely, which is the cautious case
F0 = 10 ** (-0.4 * G); Fs = F0 - 10 ** (-0.4 * host); early = t < 57390
q = (t > 57100) & (t < 57330)
for n, f in (("as measured", F0), ("galaxy light subtracted", Fs)):
    print("decline March to October 2015, %s: %.2f mag per 100 days in the rest frame (cobalt-56 alone: 0.98)" % (n, np.polyfit(t[q], -2.5 * np.log10(f[q]), 1)[0] * 100 * (1 + Z)))
K = 10 ** (0.4 * (0.03 - 0.1 - 48.6)) * 4.8e14 * 1.5 * 4 * math.pi * (dl * 3.0857e24) ** 2
dt = (t - float(i0["mjd"])) / (1 + Z)
Q = 6.45e43 * np.exp(-dt / 8.8) + 1.45e43 * np.exp(-dt / 111.3)
print("nickel-56 needed if radioactivity alone supplied the light, all of it trapped, explosion at the first detection:")
for a, b, l, l2, k in zip(t[early], dt[early], F0[early] * K, Fs[early] * K, Q[early]):
    print("MJD %.0f  +%3.0f d  L = %.1e erg/s -> %.1f solar masses; galaxy light subtracted: %.1f" % (a, b, l, l / k, l2 / k))
s = rd("gaia_spectrum.csv"); w = np.array([float(r["wavelength_nm"]) for r in s]) / (1 + Z); f = np.array([float(r["flux_1e-18_W_m2_nm"]) for r in s])
for n, l in (("[O I] 630", 630), ("[Ca II] 730", 730), ("O I 777", 777.4), ("Ca II 857", 857)):
    j = abs(w - l) < 20; print("%s nm: highest point at %.0f nm (rest frame)" % (n, w[j][np.argmax(f[j])]))
