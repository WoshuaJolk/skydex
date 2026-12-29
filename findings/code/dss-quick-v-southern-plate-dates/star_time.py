"""How did the list turn star time into UT? Recompute every UK Schmidt time from the telescope's log in three ways and compare to the minute. Writes star_time.csv.

The log gives the star time at the beginning and the length of the exposure. x is the star time of the middle at Greenwich, minus the star time at 0 h UT, in hours:
  right:  UT = x / 1.0027379, and if x is negative, x + 24 first
  slip:   UT = x / 1.0027379, and if that is negative, + 24 hours (a star day is only 23 h 56 min long, so the result is 3 min 56 s too late).
          Half the exposure is added to the star time as it stands
  old:    UT = 14 h + 1.0027379 * (star time since 14 h UT, local midnight): the factor stands on the wrong side. For 1988 the star time of the next day
          is taken, too: only so do the 16 times of that year come out
All three are cut to the full minute, as in the list."""
import csv, math, os
from collections import Counter
from plates import *

K = 1.00273790935; log = ukst_log(); log[14347]["exp"] = 180.0; out = []      # here the log is taken as written, slips included
cut = lambda h: math.floor(h * 60 + 1e-6) % 1440; hhmm = lambda m: f"{m // 60:02d}:{m % 60:02d}"; left = []
for r in southern(stsci()):
    l = r["plateLabel"]; u = log.get(r["number"]); t = parse(r["UTobservation"])               # the 2008 list: before the update that changed 14 rows
    if l.startswith(("PJ", "GPO")) or "JM" in l or t is None: continue
    if abs(t - log_middle(u)) * 1440 > 15: left.append(l); continue                            # wrong day or hour in the list: see corrections.csv
    g = gmst(jd(u["date"])) + SIDING_SPRING[0] / 15; half = u["exp"] / 120                     # local star time at 0 h UT; half the exposure in hours
    x = (u["lst"] + half * K - g) % 24; slipped = g - SIDING_SPRING[0] / 15 + x >= 24          # did Greenwich star time pass 0 h on the way?
    right = x / K; z = (u["lst"] - SIDING_SPRING[0] / 15 + half) % 24 - gmst(jd(u["date"])); slip = z / K + (24 if z < 0 else 0)
    y = (u["lst"] + half * K - (gmst(jd(u["date"]) + (u["date"].year == 1988)) + SIDING_SPRING[0] / 15) - 14 * K + 12) % 24 - 12; old = 14 + y * K
    h = int(r["UTobservation"][11:13]) * 60 + int(r["UTobservation"][14:16]); new = len(r["UTobservation"]) > 16
    out.append(dict(survey=r["Survey"], plate_label=l, listing="with seconds" if new else "without seconds", date=u["date"], star_time_begin=hhmm(round(u["lst"] * 60)), exposure_min=u["exp"], passes_0h="yes" if slipped else "no", listed=hhmm(h), right=hhmm(cut(right)), slip=hhmm(cut(slip)), old=hhmm(cut(old % 24))))
with open(os.path.join(HERE, "star_time.csv"), "w", newline="") as f: w = csv.DictWriter(f, out[0].keys()); w.writeheader(); w.writerows(out)
print(len(out), "times recomputed; left out because the list has another day or hour than the log:", left)
mins = lambda s: int(s[:2]) * 60 + int(s[3:])
for kind in ("with seconds", "without seconds"):
    x = [o for o in out if o["listing"] == kind]; print(kind, len(x), {k: (sum(o[k] == o["listed"] for o in x), sum(abs(mins(o[k]) - mins(o["listed"])) <= 1 for o in x)) for k in ("right", "slip", "old")}, "(same minute, within one)")
    for p in ("yes", "no"): y = [o for o in x if o["passes_0h"] == p]; print("   passes 0 h:", p, len(y), {k: sum(o[k] == o["listed"] for o in y) for k in ("right", "slip", "old")})
    print("   not reproduced:", [(o["plate_label"], o["listed"], o["slip" if kind == "with seconds" else "old"]) for o in x if abs(mins(o["slip" if kind == "with seconds" else "old"]) - mins(o["listed"])) > (0 if kind == "with seconds" else 1)][:30])
