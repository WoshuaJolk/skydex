"""T2: plates taken one after the other across 0h UT. Does the listed time run backwards?"""
from common import *
import collections
P = plates("ESO100"); g = np.isfinite(P["mjd"]); o = np.where(g)[0]; o = o[np.argsort(P["n"][o], kind="stable")]; c = collections.defaultdict(collections.Counter); rows = []
for i, j in zip(o, o[1:]):
    if P["n"][j] != P["n"][i] + 1 or not (P["hour"][i] >= 21 and P["hour"][j] < 12): continue
    d = P["mjd"][j] - P["mjd"][i]; y = int(P["epoch"][i])
    if abs(d) >= 1: c[y]["gap of a day or more, not used"] += 1; continue
    e = d + P["h1"][j]; k = "back as listed, forward when corrected" if d < 0 and 0 < e < 1 else "forward as listed" if d >= 0 else "other"; c[y][k] += 1; rows.append(dict(plate=P["id"][i], next=P["id"][j], listed_gap_days=round(d, 4), corrected_gap_days=round(e, 4), verdict=k))
T = sum(c.values(), collections.Counter()); used = T["back as listed, forward when corrected"] + T["forward as listed"] + T["other"]; f = T["back as listed, forward when corrected"] / max(used, 1)
print(dict(T), "share %.3f of %d" % (f, used), "PASS" if f >= .9 and used else "FAIL"); print({y: dict(v) for y, v in sorted(c.items())}); save("t2_order.json", dict(total=T, used=used, share=f, passed=bool(f >= .9), by_year={y: c[y] for y in sorted(c)})); write("t2_pairs.csv", rows)
