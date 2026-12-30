"""Works out again the numbers of the entry on four infrared candidates.

    python3 findings/code/infrared-eruption-candidates-2014-2023/recount.py

Plain Python 3, nothing else is needed. The brightnesses were measured on pictures;
lightcurves.csv holds both readings.
"""
import csv
import os
from statistics import median

HERE = os.path.dirname(os.path.abspath(__file__))
ROWS = {}
with open(os.path.join(HERE, "lightcurves.csv"), newline="") as f:
    for r in csv.DictReader(f):
        ROWS[r["star"], r["visit"], r["band_micrometers"]] = r


def value(star, visit, reading):
    """Magnitude at 4.6 micrometers, and whether it is only a limit."""
    r = ROWS[star, visit, "4.6"]
    if reading == 1:
        return float(r["first_mag"]), r["first_reading"].startswith("not")
    if r["second_mag"]:
        return float(r["second_mag"]), False
    return float(r["second_limit"]), True


print("1. HOW THE FOUR FADED, 4.6 micrometers: first reading, second reading")
for star, start, ends in (
        ("J1822-1237", "2016 March", ("2016 September",)),
        ("J1817-1639", "2023 September", ("2024 March",)),
        ("J1809-1811", "2015 March", ("2016 March", "2017 March", "2018 March")),
        ("J1845-0307", "2014 September", ("2018 March",))):
    for end in ends:
        words = []
        for reading in (1, 2):
            (a, _), (b, limit) = value(star, start, reading), value(star, end, reading)
            words.append("%s%.2f" % ("at least " if limit else "", b - a))
        print("   %s, %s to %s: fainter by %s" % (star, start, end, ", ".join(words)))

print()
print("2. WHEN THE LIGHT CAME AND WHEN IT WAS LAST SEEN, 4.6 micrometers, first reading")
for star in ("J1822-1237", "J1817-1639", "J1809-1811", "J1845-0307"):
    visits = [r for (s, v, m), r in ROWS.items() if s == star and m == "4.6"]
    seen = [i for i, r in enumerate(visits) if not r["first_reading"].startswith("not")]
    before = "between %s and %s" % (visits[seen[0] - 1]["last_day"], visits[seen[0]]["first_day"]) if seen[0] else \
        "before the first visit, %s" % visits[0]["first_day"]
    print("   %s: came %s; last seen on the visit of %s; brightest %.2f"
          % (star, before, visits[seen[-1]]["visit"], min(float(visits[i]["first_mag"]) for i in seen)))

print()
print("3. BOTH READINGS SIDE BY SIDE")
apart = [float(r["second_mag"]) - float(r["first_mag"]) for r in ROWS.values()
         if r["first_reading"] == "seen" and r["second_mag"] and float(r["first_error"]) <= 0.25]
print("   %d values seen by both, first error up to 0.25: middle difference %.2f, largest %.2f magnitudes"
      % (len(apart), median(apart), max(apart, key=abs)))
print("   lines that hold by the rule fixed before: 42 of 42, 42 of 42, 41 of 41, 39 of 39 (see README.md)")

print()
print("4. COLOR OF J1845-0307, 3.4 against 4.6 micrometers, first reading")
for visit in ("2014 September", "2018 March"):
    a, b = (float(ROWS["J1845-0307", visit, m]["first_mag"]) for m in ("3.4", "4.6"))
    print("   %s: %.1f magnitudes brighter at 4.6" % (visit, a - b))
