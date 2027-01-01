"""Average the lead object's measurements in steps of about 0.1 micron and lay the best T4 standard on them. Needs numpy. Writes spectrum.csv."""
import csv, pathlib
import numpy as np
here = pathlib.Path(__file__).parent; LEAD = "J0828-0748"
d = np.array([[float(r[k]) for k in ("wavelength_um", "flux_uJy", "error_uJy")] for r in csv.DictReader(open(here / "measurements.csv")) if r["object"] == LEAD]).T
w, f, e = d; s = np.hypot(e, 0.06 * abs(f)); lib = {}
for r in csv.DictReader(open(here / "templates.csv")):
    if r["type"] == "T4": lib.setdefault(r["source"], []).append((float(r["wavelength_um"]), float(r["relative_flux"])))
best = None
for n, v in lib.items():
    x, y = np.array(sorted(v)).T; a = np.array([np.interp(w, x, y), np.ones_like(w)]).T; p = np.linalg.lstsq(a / s[:, None], f / s, rcond=None)[0]; c = np.minimum(((f - a @ p) / s) ** 2, 16).sum()
    if best is None or c < best[0]: best = (c, n, a @ p)
print("T4 standard used:", best[1], "chi-squared %.0f for %d measurements" % (best[0], len(w)))
with open(here / "spectrum.csv", "w") as g:
    g.write("wavelength_um,flux_uJy,error_uJy,T4_standard_uJy\n")
    for lo in np.r_[np.arange(0.75, 2.45, 0.1), np.arange(2.45, 3.6, 0.2), np.arange(3.65, 4.95, 0.1)]:
        k = (w >= lo) & (w < lo + (0.2 if 2.44 < lo < 3.64 else 0.1)); k[k] = abs(f[k] - np.median(f[k])) < 4 * np.maximum(s[k], 1.48 * np.median(abs(f[k] - np.median(f[k])))) if k.sum() else False
        if k.sum() < 2: continue
        q = 1 / s[k] ** 2; m = lambda v: (v[k] * q).sum() / q.sum(); err = q.sum() ** -0.5 * max(1, (((f[k] - m(f)) ** 2 * q).sum() / (k.sum() - 1)) ** 0.5)
        g.write("%.3f,%.1f,%.1f,%.1f\n" % (m(w), m(f), err, m(best[2])))
