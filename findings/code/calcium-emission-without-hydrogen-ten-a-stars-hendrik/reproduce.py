"""Measure the calcium triplet, H-alpha and the LAMOST lines from the tables in this folder."""
import csv, os
import numpy as np
D = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(D, "gaia_rvs.csv"))))
print("Calcium triplet emission in the Gaia RVS mean spectra (angstroms, positive = emission)")
stars = list(dict.fromkeys(r["star"] for r in rows))
for s in stars:
    q = [r for r in rows if r["star"] == s and r["flux"] not in ("", "nan")]
    w = np.array([float(r["wavelength_vacuum_A"]) for r in q]); f = np.array([float(r["flux"]) for r in q]); e = np.array([float(r["error"] or "nan") for r in q])
    out = []
    for x in (8500.35, 8544.44, 8664.52):
        c = (abs(w - x) > 12) & (abs(w - x) < 25); b = abs(w - x) < 8
        m = np.polyval(np.polyfit(w[c] - x, f[c], 1), w - x); d = 0.25
        out.append("%.1f+-%.1f" % (((f / m - 1) * d)[b].sum(), np.nanmean((e / m)[b]) * d * np.sqrt(b.sum())))
    print("  %-12s %s" % (s, "  ".join(out)))
x = list(csv.DictReader(open(os.path.join(D, "gaia_xp.csv")))); w = np.array([float(r["wavelength_nm"]) for r in x])
print("H-alpha in the Gaia XP spectra (angstroms, positive = absorption)")
for s in x[0]:
    if s == "wavelength_nm": continue
    f = np.array([float(r[s]) for r in x]); m = (abs(w - 656.5) < 45) & (abs(w - 656.5) > 22); b = abs(w - 656.5) <= 18
    k = np.polyval(np.polyfit(w[m] - 656.5, f[m], 2), w - 656.5); print("  %-12s %.1f" % (s, (1 - f / k)[b].sum() * 10))
q = np.loadtxt(os.path.join(D, "lamost.csv"), delimiter=",", skiprows=1); w, f = q.T
print("LAMOST spectrum 171113244 of Gaia DR4 424540616522460800 (angstroms, positive = emission)")
for n, l, h in (("H-alpha", 6564.6, 25), ("[Ca II] 7293", 7293.5, 6), ("Ca II 8544", 8544.4, 10), ("Ca II 8664", 8664.5, 10), ("Mg I 8809", 8809.2, 7)):
    b = abs(w - l) < h; c = (abs(w - l) > max(h, 10) + 5) & (abs(w - l) < max(h, 10) + 45)
    r = f / np.polyval(np.polyfit(w[c] - l, f[c], 1), w - l); d = np.gradient(w); print("  %-13s %.1f +- %.1f" % (n, ((r - 1) * d)[b].sum(), r[c].std() * np.sqrt(b.sum()) * d[b].mean()))
