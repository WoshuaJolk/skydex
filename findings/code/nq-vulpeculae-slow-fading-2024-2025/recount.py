"""Works out again the numbers of the entry on NQ Vulpeculae, from ZTF's light night by night.

    python3 findings/code/nq-vulpeculae-slow-fading-2024-2025/recount.py

Plain Python 3, nothing else is needed.
"""
import csv
import datetime
import os
from statistics import median

HERE = os.path.dirname(os.path.abspath(__file__))


def table(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


def day(mjd):
    return (datetime.date(1858, 11, 17) + datetime.timedelta(mjd)).isoformat()


light = {}
for r in table("nights.csv"):
    light.setdefault((r["star"], r["band"]), {})[int(r["day_mjd"])] = float(r["part_of_usual_light"])


def spells(nights, line):
    """A window of 30 days starts on a faint night. It counts with at least 3 faint nights, if these
    are at least 70 of 100 nights with a known light. The plan had a third condition: 40 of 100 of all
    nights on which the telescope looked. The nights without a known light aren't in the table, so that
    one isn't asked here. The spells come out the same."""
    days, found = sorted(nights), []
    for start in days:
        if nights[start] >= line:
            continue
        window = [d for d in days if start <= d < start + 30]
        faint = [d for d in window if nights[d] < line]
        if len(faint) >= 3 and len(faint) >= 0.7 * len(window):
            if found and start <= found[-1][1]:
                found[-1][1] = max(found[-1][1], faint[-1])
            else:
                found.append([start, faint[-1]])
    return [(day(a), day(b)) for a, b in found]


print("1. NQ VULPECULAE, part of its usual light: middle of all nights (number of nights)")
for name, a, b in (("February to June 2024", "2024-02-01", "2024-06-30"),
                   ("July to December 2024", "2024-07-01", "2024-12-31"),
                   ("January to June 2025", "2025-01-01", "2025-06-30"),
                   ("July to September 2025", "2025-07-01", "2025-09-30"),
                   ("October 2025", "2025-10-01", "2025-10-31"),
                   ("November 2025", "2025-11-01", "2025-11-30"),
                   ("first days of December 2025", "2025-12-01", "2025-12-31"),
                   ("30 January to 8 February 2026", "2026-01-01", "2026-02-28")):
    out = []
    for band, word in (("r", "red"), ("g", "green")):
        v = [x for d, x in light["NQ Vul", band].items() if a <= day(d) <= b]
        out.append("%s %.1f%% (%d)" % (word, 100 * median(v), len(v)) if v else word + " no data")
    print("   %-30s %s" % (name, ", ".join(out)))

print()
print("2. YEAR BY YEAR, the telescope's star list, strip with the most nights (yearly.csv)")
for color in ("red", "green"):
    v = {int(r["year"]): int(r["percent_of_level"]) for r in table("yearly.csv")
         if r["star"].startswith("NQ") and r["strip_of_sky"] == "590" and r["color"] == color}
    before = [v[y] for y in range(2018, 2024)]
    print("   %-5s 2018 to 2023: %d to %d%%, 2024: %d%%, 2025: %d%%" % (color, min(before), max(before), v[2024], v[2025]))
v = [float(r["median_magnitude"]) for r in table("yearly.csv") if r["star"].startswith("star") and r["strip_of_sky"] == "590"]
print("   steady star 7 arcseconds away, red: magnitude %.2f to %.2f" % (min(v), max(v)))

print()
print("3. FAINT SPELLS IN RED LIGHT, by the rule fixed before")
second = {}
for r in table("second.csv"):
    second.setdefault((r["star"], int(r["line_percent"])), []).append((r["first_night"], r["last_night"]))
for star in ("V1315 Aql", "LV Vul", "NQ Vul"):
    for line in (40, 25) if star == "NQ Vul" else (40,):  # the test stars were judged at 40%
        ours = spells(light[star, "r"], line / 100)
        theirs = second.get((star, line), [])
        print("   %-9s below %d%%: %s" % (star, line, "; ".join("%s to %s" % s for s in ours) or "none"))
        print("      second measurement without names: %s" % ("the same nights" if ours == theirs else theirs or "none"))
november = [x for d, x in light["NQ Vul", "r"].items() if "2025-11-01" <= day(d) <= "2025-11-30"]
print("   November 2025: %d of %d red nights below 25%% (asked: 70 of 100)" % (sum(x < 0.25 for x in november), len(november)))
