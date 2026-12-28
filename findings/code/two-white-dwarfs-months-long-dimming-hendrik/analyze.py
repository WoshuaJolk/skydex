#!/usr/bin/env python3
"""Print the dimming of the two white dwarfs in Gaia DR4 and the ZTF check. Python 3 standard library only."""
import csv, os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pipeline"); R = lambda n: list(csv.DictReader(open(os.path.join(P, n))))
W = {"J1808+3855": (2015.85, 2016.25), "J1910+0120": (2019.6, 2019.95)}
g = R("gaia_g.csv")
for k, (a, b) in W.items():
    v = [(float(r["g_rel"]), float(r["err"]), float(r["comparison_median"])) for r in g if r["object"] == k and a <= float(r["year"]) <= b and r["comparison_median"] and r["g_rel"] not in ("", "nan")]
    s = sum(1 / e**2 for _, e, _ in v); print(f"{k}: {len(v)} Gaia points, mean {sum(x / e**2 for x, e, _ in v) / s:.3f}, lowest {min(v)[0]:.3f}, comparison stars {min(c for *_, c in v):.3f} to {max(c for *_, c in v):.3f}")
for n, k in (("ztf.csv", "J1910+0120 ZTF"),):
    r = max((q for q in R(n)), key=lambda q: float(q["dmag"]) / float(q["err"])); print(f"{k}: {r['band']} {float(r['dmag']):+.3f} +- {float(r['err']):.3f} mag at {r['year']} ({float(r['dmag']) / float(r['err']):.1f} sigma)")
