"""Recompute the methane index and the binned spectrum from the 286 SPHEREx measurements."""
import csv, math, pathlib
here = pathlib.Path(__file__).parent
rows = [tuple(float(v) for v in r.values()) for r in csv.DictReader(open(here / "measurements.csv"))]
def mean(lo, hi):
    s = [(f, e) for w, f, e in rows if lo < w < hi]
    weight = sum(1 / e ** 2 for _, e in s)
    return sum(f / e ** 2 for f, e in s) / weight, weight ** -0.5, len(s)
a, b = mean(3.15, 3.50), mean(3.83, 4.20)
r = a[0] / b[0]
print("measurements:", len(rows))
print("flux 3.15-3.50 um: %.1f +/- %.1f uJy" % a[:2])
print("flux 3.83-4.20 um: %.1f +/- %.1f uJy" % b[:2])
print("methane index: %.3f +/- %.3f" % (r, math.hypot(a[1] / b[0], r * b[1] / b[0])))
edges = [0.75 + 0.1 * i for i in range(17)] + [2.45 + 0.2 * i for i in range(7)] + [3.80 + 0.14 * i for i in range(9)]
print("wavelength_um,flux_uJy,error_uJy")
for lo, hi in zip(edges, edges[1:]):
    f, e, n = mean(lo, hi) if any(lo < w < hi for w, _, _ in rows) else (0, 0, 0)
    if n >= 3:
        w = [x for x, _, _ in rows if lo < x < hi]
        print("%.3f,%.1f,%.1f" % (sum(w) / n, f, e))
