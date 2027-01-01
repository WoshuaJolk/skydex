"""Refit all 36 candidates and print the fit and control results quoted in the entry. Needs numpy. Writes fits.csv.

Every model is scale * shape + constant. The error of each measurement is its own error (3 uJy already included)
and 6% of its flux in quadrature, and no single measurement adds more than 16 to chi-squared. The margin is the
best non-T shape's chi-squared minus the best T or Y average's. Other shapes: M8 to L8 dwarfs, a smooth 5-term
curve, black bodies. L9 is left out of "other" because it already shows some methane; its own margin is listed.
For candidates with a catalogued neighbour within 5 arcsec the fit is repeated twice: with the neighbour's light
(estimated from its z, W1 and W2 brightness) taken away, and with the neighbour's light left completely free.
"""
import csv, pathlib
import numpy as np
here = pathlib.Path(__file__).parent
read = lambda n: list(csv.DictReader(open(here / n)))
lib, data = {}, {}
for r in read("templates.csv"): lib.setdefault((r["type"], r["source"]), []).append((float(r["wavelength_um"]), float(r["relative_flux"])))
lib = {k: np.array(sorted(v)).T for k, v in lib.items()}
near = {}
for n, d in (("measurements.csv", data), ("measurements_neighbours.csv", near)):
    for r in read(n): d.setdefault(r["object"], []).append([float(v) if v else np.nan for v in list(r.values())[1:]])
def fit(w, f, e):
    ok = np.isfinite(f) & np.isfinite(e); w, f, e = w[ok], f[ok], e[ok]; s = np.hypot(e, 0.06 * abs(f)); one = np.ones_like(f); u = np.log(w / 2); out = {}
    def chi2(shapes):
        a = np.array(shapes).T / s[:, None]; p = np.linalg.lstsq(a, f / s, rcond=None)[0]
        return np.minimum((f / s - a @ p) ** 2, 16).sum()
    for (t, _), (x, y) in lib.items(): out[t] = min(out.get(t, 1e9), chi2([np.interp(w, x, y), one]))
    out["smooth"] = chi2([u ** i for i in range(5)])
    bb = [w ** -3 / np.expm1(14388 / (w * T)) for T in np.geomspace(300, 5000, 40)]; out["black body"] = min(chi2([m / m.max(), one]) for m in bb)
    cold = {t: c for t, c in out.items() if t[0] in "TY"}; rest = {t: c for t, c in out.items() if t[0] not in "TY" and t != "L9"}
    b, o = min(cold, key=cold.get), min(rest, key=rest.get)
    return dict(measurements=len(f), type=b, chi2=cold[b], best_other=o, margin=rest[o] - cold[b], margin_over_L9=out["L9"] - cold[b], similar=" ".join(t for t in cold if cold[t] < cold[b] + 4))
rows = []
for n, d in data.items():
    r = dict(object=n, **fit(*np.array(d).T), margin_neighbour_removed="", margin_neighbour_free="")
    if n in near: w, rem, e, free, efree = np.array(near[n]).T; a, b = fit(w, rem, e), fit(w, free, efree); r["margin_neighbour_removed"], r["margin_neighbour_free"] = round(a["margin"], 1), round(b["margin"], 1); r["type_neighbour_removed"] = a["type"]
    rows.append({k: round(v, 1) if isinstance(v, float) else v for k, v in r.items()}); 
keys = list(dict.fromkeys(k for r in rows for k in r))
with open(here / "fits.csv", "w", newline="") as g: q = csv.DictWriter(g, keys, restval="", lineterminator="\n"); q.writeheader(); q.writerows(rows)
for r in rows: print("%-11s %4d  %-5s margin %7.1f over %-10s L9 %7.1f  removed %6s  free %6s" % (r["object"], r["measurements"], r["type"], r["margin"], r["best_other"], r["margin_over_L9"], r["margin_neighbour_removed"], r["margin_neighbour_free"]))
m = [r["margin"] for r in rows]; c = [r for r in rows if r["margin_neighbour_free"] != ""]
print("\n%d candidates, margins %.0f to %.0f, median %.0f" % (len(m), min(m), max(m), np.median(m)))
print("%d with a close neighbour; margin under 20 with it removed: %d; left free: %s" % (len(c), sum(r["margin_neighbour_removed"] < 20 for r in c), ", ".join(r["object"] for r in c if r["margin_neighbour_free"] < 20)))
ch = [r for r in c if r["type_neighbour_removed"] != r["type"]]; print("best type changes with the neighbour removed: %d of %d (%s)" % (len(ch), len(c), ", ".join("%s %s to %s" % (r["object"], r["type"], r["type_neighbour_removed"]) for r in ch)))  # subtype changes
print("types:", {t: [r["type"] for r in rows].count(t) for t in sorted({r["type"] for r in rows})})
k = [r for r in read("controls.csv") if not r["kind"].startswith("unid")]
for kind in ("T dwarf", "L dwarf", "galaxy"): v = [float(r["chi2_advantage_over_best_other"]) for r in k if r["kind"] == kind]; print("controls: %s, %d of %d pass 20 (lowest %.1f, highest %.1f)" % (kind, sum(x >= 20 for x in v), len(v), min(v), max(v)))
for kind in ("T dwarf", "L dwarf"): v = [float(r["spherex_over_wise_w2"]) for r in k if r["kind"] == kind]; print("known %ss: SPHEREx over WISE W2 from %.2f to %.2f; %d of %d at 0.5 or less" % (kind, min(v), max(v), sum(x <= 0.5 for x in v), len(v)))
