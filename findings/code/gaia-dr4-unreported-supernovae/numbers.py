"""Counts the numbers quoted in this entry again from catalog.csv.

Standard Python only, no network. If the files of the entry gaia-dr4-unlisted-transients
lie beside this folder (as they do in the Skydex repository), it also compares the two lists.
"""
import csv
import math
import os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))


def read(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def arcsec(a, b, c, d):
    a, b, c, d = map(math.radians, (a, b, c, d))
    h = math.sin((d - b) / 2) ** 2 + math.cos(b) * math.cos(d) * math.sin((c - a) / 2) ** 2
    return math.degrees(2 * math.asin(math.sqrt(h))) * 3600


rows = read(os.path.join(HERE, "catalog.csv"))
main = [r for r in rows if r["group"].startswith("in no list")]
hidden = [r for r in rows if r["group"].startswith("hidden")]

print("supernovae in the table:", len(rows), "| different Gaia numbers:", len({r["gaia_dr4_source_id"] for r in rows}))
for name, part in (("in no list we checked", main), ("hidden behind another light", hidden), ("together", rows)):
    print(f"{name}: {len(part)}", dict(Counter(r["type"] for r in part)))
print("closer kinds of the 123:", dict(Counter(r["closer_kind"] or "none" for r in main)))

in2022 = [sum(r["supernova_in_gaia_table_of_2022"] == "yes" for r in p) for p in (main, hidden)]
print("already 'supernova' in Gaia's table of June 2022:", in2022[0], "+", in2022[1], "=", sum(in2022))

days = [r["first_seen"] or r["day_of_brightest"] for r in rows]
years = Counter(d[:4] for d in days)
print("by year:", dict(sorted(years.items())))
print("2014 and 2015:", years["2014"] + years["2015"], "| after 2016:", sum(n for y, n in years.items() if y > "2016"))
print("first and last day:", min(days), max(days))

b = min(rows, key=lambda r: float(r["brightest_G"]))
print("brightest:", b["gaia_dr4_source_id"], b["first_seen"], "G", b["brightest_G"], b["type"], "redshift", b["redshift"])
print("marked as doubtful in some way:", sum(bool(r["doubt"]) for r in rows))
print("in the clean list of gaia-dr4-unlisted-transients (column):",
      dict(Counter(r["in_fazal_clean_list"] for r in rows)))

named = [r for r in rows if r["named_since"]]
print("given an official name after 22 December 2026:", len(named), dict(Counter(r["reported_by"] for r in named)),
      "| with an official kind:", sum(r["named_since"].startswith("SN") for r in named))
print("in Brandon Lang's list of 211:", sum(r["in_langs_list"] == "yes" for r in rows))
both = [r for r in rows if r["langs_kind"] in ("Ia", "II", "Ib/c")]
print("kinds by us and by Lang:", len(both), dict(Counter((r["type"], r["langs_kind"]) for r in both)),
      "| same:", sum((r["type"] == "Ia") == (r["langs_kind"] == "Ia") for r in both),
      "| largest difference in redshift:", f'{max(abs(float(r["redshift"]) - float(r["langs_redshift"])) for r in both):.4f}')

other = os.path.join(HERE, "..", "gaia-dr4-unlisted-transients")
if os.path.exists(os.path.join(other, "catalog.csv")):
    cat = read(os.path.join(other, "catalog.csv"))
    ids = {r["designation"].split()[-1] for r in cat}
    print("compared with its catalog.csv,", len(cat), "lights: same number:",
          sum(r["gaia_dr4_source_id"] in ids for r in rows))
    near = min(arcsec(float(r["ra_deg"]), float(r["dec_deg"]), float(c["ra"]), float(c["dec"])) for r in rows for c in cat)
    print(f"  nearest pair of places: {near / 60:.1f} arcminutes")
    clean = {r["source_id"]: r for r in read(os.path.join(other, "clean_list_compact.csv"))}
    both = [r for r in rows if r["gaia_dr4_source_id"] in clean]
    real = sum(clean[r["gaia_dr4_source_id"]]["real_transient"] == "1" for r in both)
    print("compared with its clean_list_compact.csv,", len(clean), "lights: same number:", len(both),
          "| marked there as real short-lived lights:", real)
else:
    print("(gaia-dr4-unlisted-transients is not beside this folder, so the lists were not compared)")
