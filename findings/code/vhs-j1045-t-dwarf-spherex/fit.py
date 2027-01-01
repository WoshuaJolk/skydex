"""Fit the 286 SPHEREx measurements with each comparison spectrum and with smooth shapes. Needs numpy.

Every model is scale * shape + constant. The error of each measurement is its own error, 3 uJy and 6% of its
flux added in quadrature, and no single measurement adds more than 16 to chi-squared. The fit is then repeated
without the two added errors, and with a free second source 4 or 3 arcsec south fitted in every exposure.
"""
import csv, pathlib
import numpy as np
here = pathlib.Path(__file__).parent
lib = {}
for r in csv.DictReader(open(here / "templates.csv")):
    lib.setdefault((r["type"], r["source"]), []).append((float(r["wavelength_um"]), float(r["relative_flux"])))
def run(title, name, added=True, col=1):
    d = np.array([[float(v) for v in r.values()] for r in csv.DictReader(open(here / name))]).T
    w, f, e = d[0], d[col], d[col + 1]
    s = np.hypot(e, 0.06 * abs(f)) if added else np.sqrt(e ** 2 - 9)      # the files already include the 3 uJy term
    def chi2(shapes):
        a = np.array(shapes).T / s[:, None]
        p = np.linalg.lstsq(a, f / s, rcond=None)[0]
        return np.minimum((f / s - a @ p) ** 2, 16).sum()
    one, out = np.ones_like(f), {}
    for (t, src), pts in lib.items():
        x, y = np.array(sorted(pts)).T
        out[t] = min(out.get(t, 1e9), chi2([np.interp(w, x, y), one]))
    u = np.log(w / 2)
    out["smooth curve (5 terms)"] = chi2([u ** i for i in range(5)])
    bb = [w ** -3 / np.expm1(14388 / (w * T)) for T in np.geomspace(300, 5000, 40)]
    out["black body (300 to 5000 K)"] = min(chi2([m / m.max(), one]) for m in bb)
    print("\n%s: %d measurements, no light at all: %.1f" % (title, len(f), np.minimum((f / s) ** 2, 16).sum()))
    for k, c in sorted(out.items(), key=lambda q: q[1]): print("  %-28s chi2 %6.1f" % (k, c))
run("Main fit", "measurements.csv")
run("Without the added errors", "measurements.csv", added=False)
run("With a free second source 4 arcsec south", "measurements-second-source.csv")
run("With a free second source 3 arcsec south", "measurements-second-source.csv", col=3)
