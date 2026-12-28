"""Recounts the numbers of this follow-up that rest on slow-events.csv (Python 3, nothing else needed)."""
import csv, os
from collections import Counter
from statistics import median
R = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "slow-events.csv"), encoding="utf-8-sig")))
M = [r for r in R if r["colour_status"] == "measured"]; c = [float(r["residual_colour"]) for r in M]
print(f"slow brightenings {len(R)}, with a usable host colour {len(M)}; bluer than like field stars {sum(x < 0 for x in c)}, middle {median(c):.3f} mag")
print("widths", min(float(r["width_h"]) for r in R), "to", max(float(r["width_h"]) for r in R), "h; inside / bluer / redder than the hosts' own strip", dict(Counter(r["strip_position"] for r in M)))
L = [r for r in R if r["listed_earlier_by"] != "none found"]
print("in others' public lists by 12 December:", len(L)); [print("  event", r["event"], r["ra_deg"], r["dec_deg"], "|", r["listed_earlier_by"]) for r in L]
print("candidates 2, 3, 8 of Rubin & Szapudi are events", {r["rubin_szapudi_candidate"]: r["event"] for r in R if r["rubin_szapudi_candidate"]})
