"""Counts the signs of a second star again, from reports.csv and known-pairs.csv. Plain Python, no packages, about ten seconds.

One set is one report and its own comparison stars. The excess is E = (a - c) / (1 - c): a is the share of
reports with the sign, c the share of comparison stars with it. The range in brackets holds in 95 of 100
lists that are drawn again from whole sets."""
import csv, os, random
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
def read(name):
    with open(os.path.join(HERE, name), newline="") as f: return list(csv.DictReader(f))
R = read("reports.csv"); JUDGED = [r for r in R if r["sign"]]
for r in R:
    r["y"] = int(r["year"]); r["n"] = int(r["name"].split()[1]); r["yes"] = r["sign"] == "yes"; r["two"] = "second star" in r["why"]
random.seed(29)
def excess(rows, kind="ordinary", tries=5000):
    s = [(r["yes"], int(r[kind + "_with_sign"]), int(r[kind])) for r in rows if int(r[kind])]
    def e(q):
        a = sum(x[0] for x in q) / len(q); c = sum(x[1] for x in q) / sum(x[2] for x in q); return 100 * (a - c) / (1 - c)
    d = sorted(e(random.choices(s, k=len(s))) for _ in range(tries))
    return f"{sum(x[0] for x in s)} of {len(s)} | {sum(x[1] for x in s)} of {sum(x[2] for x in s)} | {e(s):.1f} ({d[int(.025 * tries)]:.1f} to {d[int(.975 * tries)]:.1f})"
old = [r for r in JUDGED if r["y"] < 2000]; new = [r for r in JUDGED if r["y"] >= 2000]
print(len(R), "reports asked,", len(JUDGED), "with a source in Gaia's list,", sum(int(r["ordinary"]) > 0 for r in JUDGED), "of them with a comparison star")
print("\nReports with the sign | comparison stars with the sign | excess in 100")
for name, rows in (("All reports", JUDGED), ("Before 1950", [r for r in old if r["y"] < 1950]), ("1950 to 1999", [r for r in old if r["y"] >= 1950]),
                   ("Both older groups", old), ("Since 2000", new)): print(f"  {name}: {excess(rows)}")
print("  All, second comparison:", excess(JUDGED, "timed"))
wide = [r for r in JUDGED if r["listed_arcsec"] and float(r["listed_arcsec"]) >= .1]
print("  Listed at 0.1 arcseconds or wider:", excess(wide)); print("  The same, second comparison:", excess(wide, "timed"))
print("\nA check of the year. The catalog can give the year of a later measurement, but keeps the old number.")
low = [r for r in new if r["n"] < 1028]; print("  Since 2000 with a number below 1028:", ", ".join(r["name"] for r in low), "| sign at", sum(r["yes"] for r in low))
print("  Numbers from 1028 to 8999 with a year before 2000:", sum(1028 <= r["n"] < 9000 for r in R if r["y"] < 2000), "| with a year since 2000:", sum(1028 <= r["n"] < 9000 for r in new), "| numbers from 9000 on since 2000:", sum(r["n"] >= 9000 for r in new), "| sign at", sum(r["yes"] for r in new if r["n"] >= 9000))
print("  With a full measurement:", sum(r["full_measurements"] == "1" for r in low), "of", len(low), "| other numbers below 1028:", sum(r["n"] < 1028 for r in R) - len(low), "with", sum(r["n"] < 1028 and r["full_measurements"] == "1" for r in old), "full measurements")
print("  Both older groups with these:", excess(old + low)); print("  Since 2000 without these:", excess([r for r in new if r not in low]))
print("  Since 2000, one full measurement:", excess([r for r in new if r["full_measurements"] == "1"])); print("  Since 2000, none:", excess([r for r in new if r["full_measurements"] == "0"]))
print("\nTiming at the Moon in the year of the report: sign before 2000 | since 2000")
for m in ("eye", "light meter", "video", "none in the archive", "not said"):
    print(f"  {m}:", " | ".join(f"{sum(r['yes'] for r in q)} of {len(q)}" for q in ([r for r in g if r["timed_by"] == m] for g in (old, new))))
print("\nSecond star listed by Gaia: reports | ordinary stars")
for name, rows in (("before 2000", old), ("since 2000", new)):
    print(f"  {name}: {sum(r['two'] for r in rows)} of {len(rows)} | {sum(int(r['ordinary_with_second_star']) for r in rows)} of {sum(int(r['ordinary']) for r in rows)}")
dm = [float(r["second_star_fainter_by_report"]) for r in R if r["y"] < 2000 and r["second_star_fainter_by_report"]]
print("\nReported second star at most 2.5 magnitudes fainter, before 2000:", sum(x <= 2.5 for x in dm), "of", len(dm))
print("Listed at exactly 0.1 arcseconds:", sum(r["listed_arcsec"] == "0.1" for r in R), "of", len(R))
q = [r for r in new if r["y"] < 2018]; print("2000 to 2017:", sum(r["yes"] for r in q), "of", len(q), "with the sign")
K = [r for r in read("known-pairs.csv") if r["sign"]]
print("\nKnown pairs with the sign, by distance in arcseconds")
for kind, a, b in (("measured five times or more", .1, .3), ("measured five times or more", .3, 1.01), ("known orbit", .03, .06), ("known orbit", .06, .1), ("known orbit", .03, .1), ("known orbit", .1, .3)):
    q = [r for r in K if r["kind"] == kind and a <= float(r["distance_arcsec"]) < b]; print(f"  {kind}, {a} to {min(b, 1)}: {sum(r['sign'] == 'yes' for r in q)} of {len(q)}")
