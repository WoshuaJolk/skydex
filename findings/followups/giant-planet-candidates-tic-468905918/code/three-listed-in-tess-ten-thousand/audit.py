"""Which of the 61 candidates are already in the TESS Ten Thousand eclipsing-binary catalogue (Kostov et al. 2025, table 3)?
usage: audit.py candidates.csv   (the table published with the entry)"""
import sys, csv, urllib.request, concurrent.futures as cf
U = "https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/ApJS/279/50/table3&TIC==%s&-out.all"
def row(t):
    L = [l.split("\t") for l in urllib.request.urlopen(U % t, timeout=60).read().decode().splitlines() if l and l[0] != "#"]
    return {k.strip(): v.strip() for k, v in zip(L[0], L[3])} if len(L) > 3 else None
C = list(csv.DictReader(open(sys.argv[1])))
with cf.ThreadPoolExecutor(6) as ex: R = list(ex.map(row, [c["tic"] for c in C]))
out = [["tic", "entry_period_d", "kostov2025_period_d", "cycles_between_epochs", "epoch_offset_min", "entry_depth_ppm", "kostov2025_depth_ppm"]]
for c, r in zip(C, R):
    if not r: continue
    p = float(c["period_d"]); n = (float(c["mid_transit_bjd"]) - 2457000 - float(r["T0-pri"])) / p
    out.append([c["tic"], p, r["Per"], round(n), round((n - round(n)) * p * 1440, 1), c["depth_ppm"], int(float(r["Depth-pri"]) * 1000)])
csv.writer(open("matches.csv", "w")).writerows(out)
print(len(C), "candidates checked,", len(out) - 1, "in Kostov et al. 2025"); [print(*o) for o in out]
