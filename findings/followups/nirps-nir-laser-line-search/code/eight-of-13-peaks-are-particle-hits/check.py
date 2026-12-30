"""Counts the numbers of the follow-up again from the tables beside it.   python3 check.py
Plain Python, no network, a second. It says for each number whether it is the one in the text."""
import csv
import json
import os
from collections import Counter

os.chdir(os.path.dirname(os.path.abspath(__file__)))
bad = []


def table(name):
    return list(csv.DictReader(open(name, encoding="utf-8")))


def say(what, value, text):
    ok = value == text
    if not ok:
        bad.append(what)
    print("  %-66s %-22s %s" % (what, value, "as in the text" if ok else "THE TEXT SAYS %s" % (text,)))


peaks = table("peaks.csv")
print("The 13 open peaks")
say("peaks", len(peaks), 13)
say("verdicts", dict(Counter(p["verdict"].split(":")[0] for p in peaks)),
    {"particle": 8, "raw picture not public": 3, "can't tell": 1, "not reproduced": 1})
say("raw pictures public", sum(p["raw_public_since"] != "" for p in peaks), 10)

print("\nThe eight, by the rule: light share 0.4 or more, middle within 2 rows, jump of 5 errors or more")
stamps, info = {}, {p["peak"]: p for p in json.load(open("stamps.json"))}
for r in table("stamps.csv"):
    stamps.setdefault(float(r["peak_A"]), []).append({k: float(v) for k, v in r.items()})
#            pixels, share, after s (the text rounds or gives a span)
TEXT = {10365.51: (6, "4.1", (145, 155)), 12609.76: (9, "0.96", (93, 123)), 16534.98: (15, "1.3", (0, 6)),
        12186.46: (16, "2.9", (62, 68)), 16597.25: (12, "0.69", (300, 451)), 10718.94: (15, "55", (125, 135)),
        11978.01: (18, "5.8", (140, 150)), 16453.05: (7, "0.63", (13, 18))}
widest, edge = 0, []
for lam in sorted(stamps):
    v, i = stamps[lam], info[lam]
    strip = [r for r in v if r["star_light_share"] > .15]
    floor = sorted(r["its_error"] for r in strip)
    n = len(floor)
    floor = (floor[(n - 1) // 2] + floor[n // 2]) / 2
    hit = [r for r in strip if abs(r["rows_from_peak"]) <= 5 and r["excess"] > 4 * max(r["its_error"], floor)]
    light = sum(r["excess"] for r in hit)
    share = light / i["page_light"]
    middle = sum(r["excess"] * r["rows_from_peak"] for r in hit) / light
    ratio = sum(r["start_value_excess"] for r in hit) / light                 # start value / slope, in seconds
    error = i["start_error"] * len(hit) ** .5 / light
    T = i["exposure"]
    after = T * T / (6 * ratio + 3 * T)                                       # for a jump in an even row of readings
    rule = share >= .4 and abs(middle) <= 2 and abs(ratio) >= 5 * error
    pixels, text_share, (a, b) = TEXT[lam]
    say("%.2f by the rule a particle" % lam, rule, True)
    say("%.2f pixels, light share" % lam, (len(hit), "%.*f" % (0 if share > 10 else 2 if share < 1 else 1, share)), (pixels, text_share))
    say("%.2f moment %.0f s of %.0f s (jump of %.0f errors), in the span" % (lam, after, T, abs(ratio) / error), a <= min(after, T) <= b, True)
    widest = max([widest] + list(Counter(r["rows_from_peak"] for r in hit).values()))
    # does the hit go on beyond the strip? pixels more than 6 errors up where less than 15 in 100 of the star's light lands
    out = [r for r in v if r["star_light_share"] <= .15 and abs(r["rows_from_peak"]) <= 7 and r["excess"] > 6 * max(r["its_error"], floor)]
    if any(abs(r["column"] - h["column"]) <= 1 and abs(r["rows_from_peak"] - h["rows_from_peak"]) <= 1.01 for r in out for h in hit):
        edge.append(lam)
say("most pixels of a hit in one row (the strip has about 17)", widest, 4)
say("hits that run over the edge of the strip", sorted(edge), [10718.94, 11978.01, 12186.46, 16453.05])

print("\nWhat is left of the score in the pixels the hit did not touch (threshold of the page: 7)")
score = {p["wavelength_A"]: float(p["page_score"]) for p in peaks}
left, sigma = {}, {}
for r in table("untouched-first.csv"):
    left.setdefault(r["peak_A"], []).append((1 + float(r["against_finished"]) / float(r["page_height"])) * score[r["peak_A"]])
    sigma.setdefault(r["peak_A"], []).append(-float(r["against_finished"]) / float(r["error"]))
for r in table("untouched-second.csv"):
    left.setdefault(r["peak_A"], []).append((1 + float(r["against_finished"]) / float(r["bump_in_finished"])) * score[r["peak_A"]])
    sigma.setdefault(r["peak_A"], []).append(-float(r["against_finished"]) / float(r["error"]))
TEXT = {"10365.51": "0.7", "12609.76": "1.7", "16534.98": "3.6", "12186.46": "0.8", "16597.25": "3.5", "10718.94": "-1.1",
        "11978.01": "0.8", "16453.05": "3.3"}
for p in sorted(left):
    m = sum(left[p]) / len(left[p])
    say("%s: single values %s, light excluded by %s errors, mean" % (p, " ".join("%.1f" % x for x in left[p]),
        " ".join("%.1f" % x for x in sigma[p])), "%.1f" % m, TEXT[p])
say("largest single value", "%.1f" % max(max(x) for x in left.values()), "5.2")

print("\nReal light: night-sky lines measured by the same rule")
sky = table("night-sky-lines.csv")
waves, lines = sorted(float(r["wavelength_telescope_A"]) for r in sky), []
for w in waves:
    if not lines or w - lines[-1] > .35:
        lines.append(w)
timed = [r for r in sky if r["start_value_off_in_errors"]]
say("measurements", len(sky), 194)
say("different lines (the text says about 80)", 75 <= len(lines) <= 85, True)
say("of them from GJ 581", sum(r["star"] == "GJ 581" for r in sky), 171)
say("by shape", dict(Counter(r["verdict_by_shape"] for r in sky)), {"light": 146, "between": 33, "particle": 15})
say("with start values, particle by shape and jump", (len(timed), sum(r["verdict_by_shape"] == "particle" and float(r["start_value_off_in_errors"]) >= 5 for r in timed)), (147, 1))

print("\nUntouched places and the tests of each file")
eight = [p for p in peaks if p["verdict"] == "particle"]
n, a, b = (sum(int(p[k]) for p in eight) for k in ("untouched_places", "of_these_particle_by_shape", "of_these_with_a_jump"))
say("untouched places, particle by shape, by shape and jump", (n, a, b), (2400, 90, 43))
say("made-up hits right, lowest", min(min(float(p["test_hits_right"]), float(p["test_streaks_right"])) for p in eight), 93.0)
say("made-up light right, lowest and highest", (min(float(p["test_light_right"]) for p in eight), max(float(p["test_light_right"]) for p in eight)), (81.5, 89.0))
missed = [p for p in peaks if p["verdict"].startswith("can't")][0]
say("%s: made-up hits called light (2 allowed)" % missed["wavelength_A"], float(missed["test_hits_called_light"]), 3.0)

print("\nGJ 581 14025.87")
w = table("gj581-14025.csv")
mine = [r for r in w if r["exposure_number"] == "78"][0]
say("exposures", len(w), 171)
say("exposure 78, spectrum", mine["finished_spectrum"], "ADP.2025-04-16T12:59:30.403")
say("score at the pixel, largest within 5 pixels", (round(float(mine["score_at_the_pixel"]), 1), round(float(mine["largest_within_5"]), 1)), (0.5, 1.8))
say("largest within 5 pixels in any exposure", round(max(float(r["largest_within_5"]) for r in w), 1), 3.4)
say("exposures at +3 or more, at -3 or less", (sum(float(r["largest_within_5"]) >= 3 for r in w), sum(float(r["lowest_within_5"]) <= -3 for r in w)), (2, 7))

print("\n" + ("everything agrees" if not bad else "DOES NOT AGREE: " + ", ".join(bad)))
