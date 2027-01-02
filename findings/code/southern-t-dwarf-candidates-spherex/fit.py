"""Refit all nine candidates, and count the saved control and planted results (these are read, not refitted). Needs numpy. Writes fits.csv.

Every model is scale * shape + constant. The error of each measurement is its own error (3 uJy already included)
and 6% of its flux in quadrature, and no single measurement adds more than 16 to chi-squared. The margin is the
best non-T shape's chi-squared minus the best T or Y shape's. Other shapes: M8 to L8 dwarfs, a smooth 5-term
curve, black bodies. L9 is left out of "other" because it already shows some methane; its own margin is listed.
The signal is the fitted scale divided by its error. A source passes with a margin above 20 and a signal above 5.
"""
import csv, pathlib
import numpy as np
here = pathlib.Path(__file__).parent
read = lambda n: list(csv.DictReader(open(here / n)))
lib, data = {}, {}
for r in read("templates.csv"): lib.setdefault((r["type"], r["source"]), []).append((float(r["wavelength_um"]), float(r["relative_flux"])))
lib = {k: np.array(sorted(v)).T for k, v in lib.items()}
for r in read("measurements.csv"): data.setdefault(r["object"], []).append([float(v) for v in list(r.values())[1:]])
def fit(w, f, e):
    s = np.hypot(e, 0.06 * abs(f)); one = np.ones_like(f); u = np.log(w / 2); out = {}
    def chi2(shapes):
        a = np.array(shapes).T / s[:, None]; p = np.linalg.lstsq(a, f / s, rcond=None)[0]
        return np.minimum((f / s - a @ p) ** 2, 16).sum(), p[0] / np.linalg.inv(a.T @ a)[0, 0] ** 0.5
    for (t, _), (x, y) in lib.items(): out[t] = min(out.get(t, (1e9, 0)), chi2([np.interp(w, x, y), one]))
    out["smooth"] = (chi2([u ** i for i in range(5)])[0], 0)
    bb = [w ** -3 / np.expm1(14388 / (w * T)) for T in np.geomspace(300, 5000, 40)]; out["black body"] = (min(chi2([m / m.max(), one])[0] for m in bb), 0)
    cold = {t: c for t, c in out.items() if t[0] in "TY"}; rest = {t: c for t, c in out.items() if t[0] not in "TY" and t != "L9"}
    b, o = min(cold, key=cold.get), min(rest, key=rest.get)
    return dict(measurements=len(f), type=b, chi2=cold[b][0], best_other=o, margin=rest[o][0] - cold[b][0], margin_over_L9=out["L9"][0] - cold[b][0], signal=cold[b][1], similar=" ".join(t for t in cold if cold[t][0] < cold[b][0] + 4))
rows = [{k: round(float(v), 1) if isinstance(v, float) else v for k, v in dict(object=n, **fit(*np.array(d).T)).items()} for n, d in data.items()]
with open(here / "fits.csv", "w", newline="") as g: q = csv.DictWriter(g, list(rows[0]), lineterminator="\n"); q.writeheader(); q.writerows(rows)
for r in rows: print("%-11s %4d  %-3s margin %7.1f over %-10s L9 %7.1f  signal %5.1f  similar: %s" % tuple(r[k] for k in ("object", "measurements", "type", "margin", "best_other", "margin_over_L9", "signal", "similar")))
m = [r["margin"] for r in rows]; print("\n%d candidates, margins %.0f to %.0f, median %.0f" % (len(m), min(m), max(m), np.median(m)))
k = read("controls.csv")
for kind in dict.fromkeys(r["kind"] for r in k): v = [r for r in k if r["kind"] == kind]; print("controls: %s, %d of %d pass; signal 5 or less in %d; highest margin %.1f" % (kind, sum(r["passes"] == "True" for r in v), len(v), sum(float(r["signal"]) <= 5 for r in v), max(float(r["margin"]) for r in v)))
p = read("planted_test.csv")
for kind in sorted({r["planted"] for r in p}): v = [r for r in p if r["planted"] == kind]; print("planted %s: %d of %d pass" % (kind, sum(r["passes"] == "True" for r in v), len(v)))
