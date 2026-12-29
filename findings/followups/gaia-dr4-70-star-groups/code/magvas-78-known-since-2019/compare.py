# Copyright (c) 2026 Mars Projects LLC. MIT License.
"""Compares Magvas 78 with the 2019 sub-cluster and with the two published groups around it.
Reads catalog.csv and members.csv of the main entry, subcluster9.csv and known_groups.csv.
usage: python3 compare.py   (no other packages needed)"""
import csv, math, pathlib

here = pathlib.Path(__file__).resolve().parent
main = here.parents[3] / "code" / "gaia-dr4-70-star-groups"


def rows(path):
    return list(csv.DictReader(line for line in open(path, encoding="utf-8") if not line.startswith("#")))


def apart(a1, d1, a2, d2):
    """distance on the sky in degrees"""
    a1, d1, a2, d2 = map(math.radians, (a1, d1, a2, d2))
    return math.degrees(math.acos(min(1, math.sin(d1) * math.sin(d2) + math.cos(d1) * math.cos(d2) * math.cos(a1 - a2))))


m = next(r for r in rows(main / "catalog.csv") if r["proposed_name"] == "Magvas 78")
likely = {r["source_id"]: float(r["probability"]) for r in rows(main / "members.csv") if r["name"] == m["name"] and float(r["probability"]) >= 0.5}
print("Magvas 78:", len(likely), "likely members")
for s in rows(here / "subcluster9.csv"):
    d = 60 * apart(float(m["ra_deg"]), float(m["dec_deg"]), float(s["ra_deg"]), float(s["dec_deg"]))
    print("  %s  %.2f arcmin away  %s" % (s["source"], d, "likely member, probability %.2f" % likely[s["gaia_dr4"]] if s["gaia_dr4"] in likely else ""))

# turn the motion from right ascension and declination to Galactic l and b (pole: 192.85948, +27.12825)
ra, dec, pmra, pmdec = (float(m[k]) for k in ("ra_deg", "dec_deg", "pmra", "pmdec"))
a, d, ap, dp = map(math.radians, (ra, dec, 192.85948, 27.12825))
c1 = math.sin(dp) * math.cos(d) - math.cos(dp) * math.sin(d) * math.cos(a - ap)
c2 = math.cos(dp) * math.sin(a - ap)
n = math.hypot(c1, c2)
pml, pmb = (c1 * pmra + c2 * pmdec) / n, (c1 * pmdec - c2 * pmra) / n
print("motion of Magvas 78 along l and b: %.2f, %.2f mas/yr; distance %s to %s kpc" % (pml, pmb, m["distance_low_kpc"], m["distance_high_kpc"]))
for g in rows(here / "known_groups.csv"):
    s = apart(float(m["l_deg"]), float(m["b_deg"]), float(g["l_deg"]), float(g["b_deg"]))
    print("%s (%s): Magvas 78 lies %.2f deg from its center%s" % (g["name"], g["source"], s, ", inside its radius of %s deg" % g["radius_deg"] if g["radius_deg"] and s < float(g["radius_deg"]) else ""))
    if g["pm_l"]:
        print("  its motion: %s +- %s, %s +- %s; difference %.2f, %.2f mas/yr" % (g["pm_l"], g["pm_l_err"], g["pm_b"], g["pm_b_err"], pml - float(g["pm_l"]), pmb - float(g["pm_b"])))
