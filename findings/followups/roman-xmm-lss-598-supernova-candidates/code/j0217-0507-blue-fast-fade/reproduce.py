"""Fade, temperature, luminosity and rate estimate for J021759.24-050749.9.
Reads lightcurve.csv next to this file. Needs numpy, scipy, astropy."""
import csv, os
import numpy as np
from astropy import units as u
from astropy.cosmology import Planck18 as cosmo
from scipy.optimize import curve_fit

rows = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lightcurve.csv"))))
LAM = dict(F087=0.869, F106=1.060, F129=1.293, F146=1.33, F213=2.125)      # micron
APCOR = dict(F087=1.20, F106=1.21, F129=1.23, F146=1.25, F213=1.35)        # aperture to total
HOST = dict(F087=28, F106=34, F129=60, F146=52, F213=88)                   # galaxy light in the aperture, nJy
flt = np.array([r["filter"] for r in rows])
t = np.array([int(s[8:10]) + int(s[11:13]) / 24 + int(s[14:16]) / 1440 for s in (r["utc_2026"] for r in rows)])
raw = np.array([float(r["flux_r0.22arcsec_nJy"]) for r in rows])
err = np.array([float(r["error_nJy"]) for r in rows])
ap, host = (np.array([d[f] for f in flt]) for d in (APCOR, HOST))
flux = raw * ap - host
sig = np.sqrt((err * ap) ** 2 + (0.025 * flux) ** 2 + (0.4 * host) ** 2)

print("1. Fade, magnitudes per day (observed)")
for name, y, s in (("aperture", flux, sig),
                   ("PSF", np.array([float(r["flux_psf_nJy"]) for r in rows]) - 1.0 * host, None)):
    s = sig if s is None else s
    m = flt == "F146"
    b, c = np.polyfit(t[m], -2.5 * np.log10(y[m]), 1, w=y[m] / s[m] / 1.086, cov="unscaled")
    print(f"   F146 {name}: {b[0]:.3f} +- {c[0, 0] ** 0.5:.3f}")

print("2. Black body, fading at one rate (broad F146 left out)")
def bb(x, a, temp, k):
    lam, day = x
    return a * lam ** -3 * np.expm1(14388 / temp) / np.expm1(14388 / (lam * temp)) * np.exp(-k * (day - 25))
m = flt != "F146"
lam = np.array([LAM[f] for f in flt])
p, c = curve_fit(bb, (lam[m], t[m]), flux[m], p0=[2000, 15000, 0.1], sigma=sig[m], absolute_sigma=True)
print(f"   observed temperature {p[1]:.0f} +- {c[1, 1] ** 0.5:.0f} K")
f0 = bb((np.array([0.869]), np.array([23.4])), *p)[0]
col = -2.5 * np.log10(f0 / bb((np.array([2.125]), np.array([23.4])), *p)[0])
print(f"   F087 {31.4 - 2.5 * np.log10(f0):.2f} AB on 23 Dec, F087-F213 {col:.2f} at one time")
for z in (0.19, 1.33, 1.5, 1.83):
    M = 31.4 - 2.5 * np.log10(f0) - cosmo.distmod(z).value + 2.5 * np.log10(1 + z)
    print(f"   z={z}: M={M:.1f}, T={p[1] * (1 + z):.0f} K, fade {b[0] * (1 + z):.2f} mag/day at rest")

print("3. Expected number visible at one moment in 10 square degrees")
omega = 10 * (np.pi / 180) ** 2
# (a) dwarf novae: 4.8e-6 CVs per pc3 (Pala+2020), halo 0.5% locally, n=2.8, q=0.64 (Juric+2008)
gl, gb = np.radians(170), np.radians(-60)
d = np.linspace(20e3, 40e3, 4000)
x, y, zz = 8200 - d * np.cos(gb) * np.cos(gl), d * np.cos(gb) * np.sin(gl), d * np.sin(gb)
halo = 0.005 * (8200 / np.sqrt(x * x + y * y + (zz / 0.64) ** 2)) ** 2.8
thick = 0.12 * np.exp(-(np.hypot(x, y) - 8200) / 3600 - np.abs(zz) / 900)
ncv = np.trapezoid(4.8e-6 * (halo + thick) * d ** 2, d) * omega
dn = [ncv * 25 / (365 * yr) for yr in (30, 5)]                              # 25-day outburst every 30 or 5 years
print(f"   dwarf novae: {ncv:.0f} systems at 20-40 kpc, {dn[0]:.3f} to {dn[1]:.2f} in outburst")
chance = 0.013                                                              # as close to a galaxy as this one
print(f"   ... and by chance this close to a galaxy: {dn[0] * chance:.1e} to {dn[1] * chance:.1e}")
# (b) AT2018cow-like: 0.9-12.5 per yr per Gpc3 nearby, scaled with star formation (Madau & Dickinson 2014)
zg = np.linspace(1, 2, 400)
sfr = lambda z: (1 + z) ** 2.7 / (1 + ((1 + z) / 2.9) ** 5.6)
dV = cosmo.differential_comoving_volume(zg).to(u.Gpc ** 3 / u.sr).value * omega
vis = 5 * (1 + zg) / 365                                                    # visible for about 5 days at rest
n = np.trapezoid(sfr(zg) / sfr(0) * dV / (1 + zg) * vis, zg)
co = [n * 0.9, n * 12.5]
print(f"   AT2018cow-like: {co[0]:.3f} to {co[1]:.2f}")
print(f"   ratio cow-like to dwarf nova: {co[0] / dn[1]:.2f} to {co[1] / dn[0]:.1f} before, "
      f"{co[0] / dn[1] / chance:.0f} to {co[1] / dn[0] / chance:.0f} after counting the galaxy")
