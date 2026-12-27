#!/usr/bin/env python3
# Three eclipses in Gaia BP and ZTF g. Standard library only.
import csv, os
from datetime import date, timedelta
from statistics import median
H = os.path.dirname(os.path.abspath(__file__)); R = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
day = lambda m: (date(1858, 11, 17) + timedelta(days=int(m))).isoformat()
B = sorted((float(r["mjd"]), float(r["bp_mag"])) for r in R("gaia.csv") if r["bp_mag"]); G = sorted((float(r["mjd"]), float(r["g"])) for r in R("ztf_g.csv"))
E = []
for name, v, a, b in (("2016, Gaia BP", B, 57000, 57900), ("2021, ZTF g", G, 59000, 59700), ("2026, ZTF g", G, 61000, 61400)):
    f = [k for k, (t, m) in enumerate(v) if a < t < b and m > 15.7]
    e = dict(before=v[f[0] - 1][0], first=v[f[0]][0], last=v[f[-1]][0], after=v[f[-1] + 1][0] if f[-1] + 1 < len(v) else None); E.append(e)
    print(f"{name}: last bright {day(e['before'])}, faint from {day(e['first'])} to {day(e['last'])}, next bright {day(e['after']) if e['after'] else 'not observed yet'}, median {median(v[k][1] for k in f):.2f}")
print(f"Outside the eclipses: BP {median(m for t, m in B if m < 15.7):.2f}, g {median(m for t, m in G if m < 15.7):.2f}")
s = (E[2]["before"] + E[2]["first"]) / 2; print(f"Start of the 2026 eclipse: {day(s)}")
lo = max((s - E[0]["first"]) / 2, s - E[1]["first"]); hi = min((s - E[0]["before"]) / 2, s - E[1]["before"]); lo2 = (E[1]["last"] - E[0]["after"]); hi2 = E[1]["after"] - E[0]["last"]
lo, hi = max(lo, lo2), min(hi, hi2); print(f"Period from starts and ends: {lo:.0f} to {hi:.0f} days ({lo / 365.25:.2f} to {hi / 365.25:.2f} years)")
print(f"End of the 2026 eclipse: between {day(max(E[0]['last'] + 2 * lo, E[1]['last'] + lo))} and {day(min(E[0]['after'] + 2 * hi, E[1]['after'] + hi))}")
