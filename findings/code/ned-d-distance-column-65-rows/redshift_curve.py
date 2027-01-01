"""Builds sources_z01.csv: how closely each source paper's moduli follow a redshift curve. Standard library, about a minute.
usage: python redshift_curve.py <NED30.5.1-D-17.1.2-20200415.csv>
For each paper with five or more rows above z = 0.1 the best of seven flat models is used, with a free constant offset."""
import collections, csv, math, statistics as st, sys
from pathlib import Path


def mu(z, om, h=70.0, n=300):
    return 5 * math.log10((1 + z) * 299792.458 / h * sum((om * (1 + (i + .5) * z / n) ** 3 + 1 - om) ** -.5 for i in range(n)) * z / n) + 25


R = collections.defaultdict(list)
for r in list(csv.reader(open(sys.argv[1], encoding="utf8", errors="replace")))[13:]:
    try:
        z, m = float(r[10]), float(r[4])
    except (ValueError, IndexError):
        continue
    if z > .1:
        R[r[8]].append((z, m))
out = []
for ref, x in R.items():
    if len(x) < 5:
        continue
    best = None
    for om in (.2, .25, .27, .28, .3, .315, 1):
        d = [m - mu(z, om) for z, m in x]
        c = st.median(d)
        a = [abs(v - c) for v in d]
        if best is None or st.median(a) < best[0]:
            best = (st.median(a), max(a))
    out.append([ref, len(x), round(best[0], 3), round(best[1], 3)])
out.sort(key=lambda a: a[2])
with open(Path(__file__).parent / "sources_z01.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["refcode", "rows_z_above_0.1", "median_deviation_mag", "largest_deviation_mag"])
    w.writerows(out)
