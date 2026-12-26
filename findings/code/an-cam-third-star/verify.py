"""Fit the best steady clock (weighted) to each eclipse type and print how far it misses. Standard library only."""
import csv, os, math
H = os.path.dirname(os.path.abspath(__file__))
E = [{k: float(v) for k, v in r.items()} for r in csv.DictReader(open(os.path.join(H, "eclipse_times.csv")))]
for k, n in ((0, "main"), (1, "second")):
    q = [e for e in E if e["kind_0main_1second"] == k and e["used_in_fit"]]
    x, y, w = [e["cycle"] for e in q], [e["mid_btjd_tdb"] for e in q], [e["error_min"] ** -2 for e in q]
    mx, my = sum(a * c for a, c in zip(x, w)) / sum(w), sum(b * c for b, c in zip(y, w)) / sum(w)
    p = sum(c * (a - mx) * (b - my) for a, b, c in zip(x, y, w)) / sum(c * (a - mx) ** 2 for a, c in zip(x, w))
    r = [(b - my - p * (a - mx)) * 1440 for a, b in zip(x, y)]
    s = [e for e in E if e["kind_0main_1second"] == k and not e["used_in_fit"]][0]
    print("%s: %d eclipses, best steady period %.5f d, misses %+.1f to %+.1f min; late 2024 eclipse: that clock says %.0f s late on the reference clock, seen %.0f s"
          % (n, len(q), p, min(r), max(r), s["minutes_late"] * 60 - (s["mid_btjd_tdb"] - my - p * (s["cycle"] - mx)) * 86400, s["minutes_late"] * 60))
