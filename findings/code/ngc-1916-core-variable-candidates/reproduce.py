"""Recounts the numbers of this entry from stars.csv (Python 3, nothing else needed)."""
import csv, math, os
from collections import Counter
R = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "stars.csv"), encoding="utf-8-sig")))
M = [r for r in R if r["grade"] == "firm"]; new = [r for r in M if not r["ogle_id"]]; P = [float(r["period_days"]) for r in M]
def distance(r, ra0=79.65669, dec0=-69.40710):
    """arcsec on the sky from the centre, from the star's own position"""
    a, d, a0, d0 = (math.radians(float(x)) for x in (r["ra_deg"], r["dec_deg"], ra0, dec0))
    return math.degrees(2 * math.asin(math.sqrt(math.sin((d - d0) / 2) ** 2 + math.cos(d) * math.cos(d0) * math.sin((a - a0) / 2) ** 2))) * 3600
D = {r["id"]: distance(r) for r in R}
print(f"main list {len(M)}, known from OGLE {len(M) - len(new)}, others {len(new)}; weaker candidates {len(R) - len(M)}")
print(f"periods {min(P) * 24:.1f} to {max(P) * 24:.1f} h; farthest of the main list from the centre {max(D[r['id']] for r in M):.1f} arcsec")
print("distances from the positions:", ", ".join(f"star {i} {D[i]:.2f}" for i in ("30", "44", "46", "69")), f"arcsec; the column r_arcsec agrees for {sum(abs(D[r['id']] - float(r['r_arcsec'])) < 0.0051 for r in R)} of {len(R)}")
print("types of the others:", dict(Counter(r["kind"] for r in new)))
print("the others on 9-10 November:", {r["id"]: r["roman_9_10_nov_timing"].split(" with")[0] for r in new if r["roman_9_10_nov_timing"]})
for i in ("30", "28"): r = next(r for r in M if r["id"] == i); print(f"star {i}: {r['ra_deg']} {r['dec_deg']}, period {r['period_days']} +- {r['period_error_days']} d, F146 {r['f146_ab_mean']}, swing {r['amplitude_mag']} mag, neighbours' light {r['neighbour_light_ratio_0p27']} times its own")
