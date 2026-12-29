"""Works out again the numbers of the entry from three small tables.

    python3 findings/code/2mass-j191739-nova-candidate-of-1999/recount.py

Plain Python 3, nothing else is needed. The brightnesses themselves were measured
on pictures; these tables hold the results.
"""
import csv
import math
import os
import statistics

HERE = os.path.dirname(os.path.abspath(__file__))


def table(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


def number(text):
    return float(text) if text else None


print("1. THE LIGHT OF AUGUST 1999, second measurement without names (points.csv)")
OURS = "3"            # the object is point 3
ZERO = {"1.2": 0.025, "1.6": 0.077, "2.2": 0.073}  # middle of the ordinary stars, helper's report
points = table("points.csv")
noise = []
for r in points:
    if r["point"] == OURS:
        noise.append(float(r["light_4_august"]) / float(r["error_4_august"]))
        noise.append(float(r["light_9_august"]) / float(r["error_9_august"]))
print("   light divided by noise, six pictures: %.0f to %.0f (asked: 10)" % (min(noise), max(noise)))
for micron in ("1.2", "1.6", "2.2"):
    r = [x for x in points if x["point"] == OURS and x["microns"] == micron][0]
    change = float(r["change"])
    again = -2.5 * math.log10(float(r["light_9_august"]) / float(r["light_4_august"])) - ZERO[micron]
    assert abs(again - change) < 0.0015  # the table's change follows from its light
    scatter = float(r["scatter_or_error"])
    others = [float(x["change"]) for x in points
              if x["microns"] == micron and x["point"] != OURS and x["change"]]
    ratio = change / scatter
    if micron == "1.6":
        word = "not part of the test"
    else:
        word = "passed" if ratio >= 3 else "missed"
    print("   %s microns: fainter by %.3f mag, scatter %.3f, ratio %.2f (asked: 3): %s"
          % (micron, change, scatter, ratio, word))
    print("      the %d other points with a star: middle %+.2f, scatter %.3f"
          % (len(others), statistics.median(others), statistics.stdev(others)))
    if micron == "1.2":
        print("      with a fair error of 0.05 to 0.07: %.0f to %.0f errors" % (change / 0.07, change / 0.05))

print()
print("2. THE SAME IN THE SURVEY'S OWN LISTS (light.csv)")
light = table("light.csv")
for band in ("J (1.2 microns)", "Ks (2.2 microns)"):
    a, b = [float(r["magnitude"]) for r in light if r["light"] == band]
    print("   %-17s %.3f, then %.3f: fainter by %.2f mag" % (band, a, b, b - a))
j, k = [float(r["magnitude"]) for r in light if r["date"] == "1999-08-04" and r["light"][0] in "JK"]
print("   color on 4 August, 1.2 against 2.2 microns: %.1f mag" % (j - k))

print()
print("3. THE LIGHT OF HYDROGEN, first against last picture (hydrogen.csv)")
rows = table("hydrogen.csv")
MARK = 0.4
nebulae = [r for r in rows if r["kind"] == "planetary nebula"]
novae = [r for r in rows if r["kind"] == "nova"]
changed = [r["name"] for r in nebulae if abs(float(r["ours_line_only"])) >= MARK]
faded = [r["name"] for r in novae if float(r["ours_line_only"]) >= MARK]
print("   planetary nebulae that changed by %.1f or more: %d of %d %s (asked: at most 1): %s"
      % (MARK, len(changed), len(nebulae), changed, "passed" if len(changed) <= 1 else "missed"))
print("   known novae that faded by %.1f or more: %d of %d (asked: at least 4): %s"
      % (MARK, len(faded), len(novae), "passed" if len(faded) >= 4 else "missed"))
for r in novae:
    print("      %-9s ours %+.3f, helper %s" % (r["name"], float(r["ours_line_only"]), r["helper_word"]))
print("   second helper: %d of %d novae and %d of %d nebulae changed; can't tell: %d and %d"
      % (sum(r["helper_word"] == "changed" for r in novae), len(novae),
         sum(r["helper_word"] == "changed" for r in nebulae), len(nebulae),
         sum(r["helper_word"] == "can't tell" for r in novae),
         sum(r["helper_word"] == "can't tell" for r in nebulae)))
worst = max(nebulae, key=lambda r: abs(float(r["ours_fit"]) - float(r["ours_sum"])))
print("   largest gap between our two ways, steady nebulae: %.2f mag (%s)"
      % (abs(float(worst["ours_fit"]) - float(worst["ours_sum"])), worst["name"]))
own = [r for r in rows if r["kind"] == "this object"][0]
for key, label in (("ours_fit", "ours, all stars fitted together"), ("ours_sum", "ours, plain sum of the light"),
                   ("helper", "second helper")):
    fall = float(own[key])
    print("   this object, 2004 to 2012, %-32s %.2f mag, so %.0f percent were left"
          % (label + ":", fall, 100 * 10 ** (-0.4 * fall)))
