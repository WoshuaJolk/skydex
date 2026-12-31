"""Counts the main numbers of this entry again from the tables in this folder. Plain Python 3, no packages, no internet, a few seconds.
python3 check.py          short output
python3 check.py nights   also prints every night of the sample

An exposure belongs to a position if its field covers the place (within 5.5 degrees of the field's middle) and it was open at the
listed time (2 seconds of play on both sides). "At the start" and "at the middle" mean within 1 second."""
import csv
import math
import os
import random
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
CHANGE = "2021-01-01"


def table(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


def apart(ra1, de1, ra2, de2):
    a, b, c, d = map(math.radians, (ra1, de1, ra2, de2))
    x = math.sin(b) * math.sin(d) + math.cos(b) * math.cos(d) * math.cos(a - c)
    return math.degrees(math.acos(max(-1.0, min(1.0, x))))


exposures = defaultdict(list)
for e in table("exposures.csv"):
    exposures[e["night"]].append(tuple(float(e[k]) for k in ("start_seconds", "length_seconds", "field_ra_deg", "field_dec_deg")))
positions = [(p["night"], float(p["listed_seconds"]), float(p["ra_deg"]), float(p["dec_deg"])) for p in table("positions.csv")]


def sort_positions(move):
    """night -> [positions in an open exposure, at its start, at its middle]"""
    out = defaultdict(lambda: [0, 0, 0])
    for night, t, ra, de in positions:
        t += move()
        for start, length, a, d in exposures[night]:
            if start - 2 <= t <= start + length + 2 and apart(ra, de, a, d) < 5.5:
                n = out[night]
                n[0] += 1
                n[1] += abs(t - start) < 1
                n[2] += abs(t - start - length / 2) < 1
                break
    return out


def both_halves(nights):
    return ("before", [n for n in nights if n < CHANGE]), ("after", [n for n in nights if n >= CHANGE])


print("1. A SAMPLE, up to 30 positions a night by lot (%d in all)" % len(positions))
real = sort_positions(lambda: 0.0)
if "nights" in sys.argv[1:]:
    for n in sorted(real):
        print("   %s  positions %2d  at the start %2d  at the middle %2d" % (n, *real[n]))
for name, nights in both_halves(sorted(real)):
    print("   %-6s %d nights, %d positions: %d at the start, %d at the middle" % (name, len(nights), *(sum(real[n][i] for n in nights) for i in range(3))))
lot = random.Random(1)
moved = sort_positions(lambda: lot.choice((-1, 1)) * lot.uniform(3, 37))
hits = sum(n[1] + n[2] for n in moved.values())
print("   every time moved at random by 3 to 37 seconds: %d of %d hit a start or a middle" % (hits, len(positions)))

print("2. ALL POSITIONS OF THE 94 NIGHTS, added up from nights.csv")
rows = {r["night"]: r for r in table("nights.csv")}
print("   nights %d, positions %d" % (len(rows), sum(int(r["positions"]) for r in rows.values())))
for title, pre, head in (("the study", "", ""), ("other asteroids, counted later", "second_set_", "second_set_")):
    for name, nights in both_halves(sorted(rows)):
        seen, hit = pre + "with_an_exposure", head + ("within_1s_of_start" if name == "before" else "within_1s_of_middle")
        use = [rows[n] for n in nights if int(rows[n][seen]) >= 10]
        good = sum(int(r[hit]) >= 0.95 * int(r[seen]) for r in use)
        print("   %s, %s: %d nights, %d of %d positions at the %s; 95 in 100 or more in %d nights; %s to %s" % (title, name, len(use), sum(int(r[hit]) for r in use), sum(int(r[seen]) for r in use), "start" if name == "before" else "middle", good, use[0]["night"], use[-1]["night"]))

print("3. DOES ZTF'S LIST ALWAYS GIVE THE START? Pairs of exposures of different length, one after the other (pauses.csv)")
print("   shortest pause in seconds, if the listed time is the start / if it is the middle")
pairs = defaultdict(list)
for r in table("pauses.csv"):
    a, b, gap = float(r["first_length"]), float(r["next_length"]), float(r["seconds_from_start_to_start"])
    kind = "30 s, then longer" if a < 35 else "longer, then 30 s" if b < 35 else None
    if kind:
        pairs["before" if r["night"] < CHANGE else "after", kind].append((gap - a, gap - (a + b) / 2))
for name in ("before", "after"):
    for kind in ("30 s, then longer", "longer, then 30 s"):
        v = pairs[name, kind]
        print("   %-6s %s: %3d pairs   %5.1f / %6.1f" % (name, kind, len(v), min(x[0] for x in v), min(x[1] for x in v)))
print("   A pause can't be below zero. So the list gives the start, before and after the change")

print("4. ON THE SKY (sky.csv): seconds by which the listed time is early")
sky = table("sky.csv")
for program in dict.fromkeys(r["program"] for r in sky):
    z = next(r for r in sky if r["program"] == program and r["code"] == "I41")
    others = [float(r["jump"]) for r in sky if r["program"] == program and r["code"] != "I41"]
    spread = math.sqrt(sum(x * x for x in others) / len(others))
    print("   %-23s ZTF before %5.2f, after %.2f, jump %5.2f +- %.2f; largest jump of %d other telescopes %.2f" % (program, float(z["before"]), float(z["after"]), float(z["jump"]), max(spread, float(z["jump_error"])), len(others), max(others, key=abs)))
    if program == "first":
        err = max(spread, float(z["jump_error"]))
        level = math.sqrt(sum(float(r[k]) ** 2 for r in sky if r["program"] == "first" and r["code"] != "I41" for k in ("before", "after")) / 10)
        print("      mark for the jump: |jump - 15| + 2 errors = %.2f (below 1.0 passes)" % (abs(float(z["jump"]) - 15) + 2 * err))
        print("      mark for the level: before %.2f, after %.2f (below 2.0 passes; at first the mark was 1.0 without the errors)" % (abs(float(z["before"]) - 15) + 2 * level, float(z["after"]) + 2 * level))

early = {"T05": -0.017, "T08": 0.051, "G96": -0.005, "F51": 0.465, "F52": 0.503}  # Li, Mohammad, Salunkhe, station_offsets.csv, CC BY 4.0
apart_most = max((abs(float(r["before"]) - early[r["code"]]), r["code"], r["program"]) for r in sky if r["code"] in early)
print("   other telescopes against the table of Li and others, before the change: largest difference %.2f (%s, %s)" % apart_most)

print("5. SINGLE NIGHTS ON THE SKY (sky_nights.csv, error below 1.5 seconds)")
alone = table("sky_nights.csv")
for name, nights in both_halves([r["night"] for r in alone]):
    v = sorted(float(r["seconds_early"]) for r in alone if r["night"] in set(nights))
    print("   %-6s %d nights: %.1f to %.1f seconds, middle value %.1f" % (name, len(v), v[0], v[-1], v[len(v) // 2]))
