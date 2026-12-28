#!/usr/bin/env python3
# Blind period search, eclipse depth, check against ZTF, double-peaked H-alpha. Needs numpy.
import csv, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
r = rd("rubin_photometry.csv"); t, F, S = (np.array([float(x[k]) for x in r]) for k in ("bjd_tdb_minus_2400000_5", "relative_flux", "relative_err")); b = np.array([x["band"] for x in r])
lo = F < 0.35; N, K = len(t), int(lo.sum())
def score(P, tt, w=0.045):
    # log likelihood gain when the faint points crowd into one window of 4.5 percent of the period
    d = np.sort((tt[lo] / P) % 1); a = np.sort((tt / P) % 1); s = d - 1e-9; d2, a2 = np.r_[d, d + 1], np.r_[a, a + 1]
    k = np.searchsorted(d2, s + w) - np.searchsorted(d2, s); n = np.searchsorted(a2, s + w) - np.searchsorted(a2, s)
    L = lambda k, n: k * np.log(np.clip(k / np.maximum(n, 1), 1e-9, 1)) + (n - k) * np.log(np.clip(1 - k / np.maximum(n, 1), 1e-9, 1))
    return (L(k, n) + L(K - k, N - n)).max() - L(np.array(K), np.array(N))
base = np.ptp(t); fr = np.arange(1 / 0.12, 1 / 0.045, 0.02 / base); s = np.array([score(1 / x, t) for x in fr]); f0 = fr[s.argmax()]
fi = np.linspace(f0 - 0.03 / base, f0 + 0.03 / base, 600); s2 = np.array([score(1 / x, t) for x in fi]); P = 1 / np.median(fi[s2 > s2.max() - 1e-6])
print(f"Rubin: {N} measurements, {K} below 35 percent; best period {P:.7f} days = {P * 1440:.3f} minutes, score {s2.max():.0f} ({len(fr)} trial periods from 65 to 173 minutes)")
nights = np.floor(t); un = np.unique(nights); rg = np.random.default_rng(1); sh = {x: rg.uniform(0, 0.2) for x in un}; ts = t + np.array([sh[x] for x in nights])
print(f"Same search with randomly shifted nights: best score {max(score(1 / x, ts) for x in fr):.0f}")
t0 = np.angle(np.exp(2j * np.pi * t[lo] / P).mean()) / 2 / np.pi * P; m = (((t - t0) / P + 0.5) % 1 - 0.5) * P * 86400
print(f"Faint points fall into {len(np.unique(np.round((t[lo & (abs(m) < 140)] - t0) / P)))} different orbits; {int((lo & (abs(m) > 140)).sum())} faint points lie outside the eclipse")
for c in "griz":
    g = (b == c) & (abs(m) < 60) & (S < 0.15); print(f"{c} band, within 60 seconds of mid-eclipse: median {np.median(F[g]):.2f} of normal, lowest {F[g].min():.2f} (n={int(g.sum())})")
import math
z = rd("ztf_photometry.csv"); zt = np.array([float(x["mjd_utc_start"]) for x in z]) + 15 / 86400 + 69.184 / 86400
# light travel time to the Solar System barycenter, approximate (Earth on a circular orbit, error below 20 seconds)
lam = np.radians(280.46 + 0.9856474 * (zt - 51544.5)); lam = lam + np.radians(1.915) * np.sin(np.radians(357.53 + 0.98560028 * (zt - 51544.5))); ra, de, e = math.radians(151.69036), math.radians(2.22614), math.radians(23.44)
zt = zt - 499 / 86400 * (np.cos(lam) * math.cos(de) * math.cos(ra) + np.sin(lam) * (math.cos(e) * math.cos(de) * math.sin(ra) + math.sin(e) * math.sin(de)))
zm = (((zt - t0) / P + 0.5) % 1 - 0.5) * P * 86400; inn = abs(zm) < 90
print(f"ZTF 2018 to 2025: {int(inn.sum())} of {len(zt)} detections within 90 seconds of predicted mid-eclipse, {len(zt) * 180 / P / 86400:.0f} expected by chance")
d = rd("desi_spectrum.csv"); w, f = (np.array([float(x[k]) for x in d]) for k in ("wavelength_angstrom", "flux_1e-17")); cont = np.median(f[((w > 6350) & (w < 6480)) | ((w > 6640) & (w < 6780))])
g = (w > 6500) & (w < 6566); h = (w >= 6566) & (w < 6630); a, c = w[g][f[g].argmax()], w[h][f[h].argmax()]
print(f"DESI H-alpha: peaks at {a:.0f} and {c:.0f} angstrom, {(c - a) / 6564.6 * 299792:.0f} km/s apart, {f[g].max() / cont:.1f} and {f[h].max() / cont:.1f} times the continuum")
