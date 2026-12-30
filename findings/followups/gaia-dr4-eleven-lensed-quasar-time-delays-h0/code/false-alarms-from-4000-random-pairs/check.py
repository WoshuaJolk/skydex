"""Counts the numbers of the follow-up again from the tables here. Plain Python, no network, a few seconds."""
import csv
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))


def rows(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


pairs, invented, known, eleven = rows("pairs.csv"), rows("invented.csv"), rows("known.csv"), rows("delays.csv")
SYSTEMS = 134   # fitted by the page: 11 chosen, 123 turned down after the fit (its selection table)


def passes(p):
    d = abs(float(p["delay_days"]))
    return (float(p["gain"]) >= 9.5 and float(p["over_no_delay"]) >= 7 and float(p["weight_near_peak"]) >= 0.9
            and d / float(p["error_days"]) >= 2.8 and min(abs(d - 182.625), abs(d - 365.25)) >= 12)


print("RANDOM PAIRS")
good = [p for p in pairs if passes(p)]
assert all(p["first_lens"] != p["second_lens"] for p in pairs)
assert [p["pair"] for p in good] == [p["pair"] for p in pairs if p["passes"] == "yes"]
print(len(pairs), "pairs,", len(good), "pass:", [(p["pair"], p["delay_days"], p["gain"]) for p in good],
      "| gain of 9.5 or more:", sum(float(p["gain"]) >= 9.5 for p in pairs))
a = sum(float(r["gain_same_lens_dates"]) >= 5 for r in invented)
b = sum(float(r["gain_two_lens_dates"]) >= 5 for r in invented)
E = SYSTEMS * len(good) / len(pairs) * a / b
print("dates: %d against %d of %d invented pairs with a gain of 5 or more, factor %.2f" % (a, b, len(invented), a / b))
rnd = random.Random(1)
names = sorted({p["first_lens"] for p in pairs} | {p["second_lens"] for p in pairs})
out = []
for _ in range(1000):
    w = dict.fromkeys(names, 0)
    for x in rnd.choices(names, k=len(names)):
        w[x] += 1
    total = sum(w[p["first_lens"]] * w[p["second_lens"]] for p in pairs)
    hits = sum(w[p["first_lens"]] * w[p["second_lens"]] for p in good)
    out.append(SYSTEMS * hits / total * a / b * math.exp(rnd.gauss(0, math.sqrt(1 / a + 1 / b))))
out.sort()
print("false delays in %d systems: at most %.2f, range (95 in 100) %.1f to %.1f" % (SYSTEMS, E, out[25], out[974]))
none = 1 - 0.05 ** (1 / 52)
print("none of 52 still allows %.1f in 100, that is %.1f of %d systems. Now: %.2f in 100"
      % (100 * none, SYSTEMS * none, SYSTEMS, 100 * E / SYSTEMS))

print("\nDELAYS KNOWN BEFORE")
ok = [r for r in known if r["passes"] == "yes"]
near = lambda r: abs(float(r["rewrite_days"]) - float(r["printed_days"]))
print(len(known), "printed up to 450 days,", len(ok), "pass, within 25 days:", sum(near(r) <= 25 for r in ok),
      "| largest difference %.0f" % max(map(near, ok)), "| not among the page's 11 controls:",
      sum(r["among_the_pages_11_controls"] == "no" for r in ok))
ground = sorted((abs(float(r["rewrite_days"]) - float(r["ground_days"]))
                 / math.hypot(float(r["rewrite_error"]), float(r["ground_error"])), r["name"] + " " + r["pair"])
                for r in ok if r["ground_days"])
print("with a delay from the ground:", len(ground), "| within 1.5 errors:", sum(x <= 1.5 for x, _ in ground),
      "| the others:", ["%s %.1f" % (n, x) for x, n in ground if x > 1.5])

print("\nTHE ELEVEN")
for r in eleven:
    print("%-4s%-16s page %5s +- %-5s other model %5s, stopped after %s of its 6 rules" % (
        r["id"], r["name"], r["printed_days"], r["printed_error"], r["other_model_days"], r["other_model_rules_passed"]))
d = {r["id"]: abs(float(r["printed_days"]) - float(r["other_model_days"])) for r in eleven}
print("other model within %.0f days for all but" % max(v for v in d.values() if v <= 25), [k for k, v in d.items() if v > 25])


def match(r, first, second):
    "the image farther from the galaxy should come first; delay positive: the second image comes later"
    return (float(r["printed_days"]) > 0) == (float(r[first]) > float(r[second]))


page = [r["id"] for r in eleven if match(r, "page_first_from_galaxy", "page_second_from_galaxy")]
seen = [r["id"] for r in eleven if float(r["page_dbic_galaxy"]) > 0]
hubble = [r for r in eleven if r["kadlec_first_from_galaxy"]]
print("order matches", len(page), "of 11, by chance %.1f in 100" % (100 * (55 + 11 + 1) / 2 ** 11),
      "| not:", [r["id"] for r in eleven if r["id"] not in page])
print("galaxy seen by the page's fit:", seen, "match:", [i for i in seen if i in page], "| by Kadlec:",
      [(r["id"], match(r, "kadlec_first_from_galaxy", "kadlec_second_from_galaxy")) for r in hubble],
      "| six of six by chance: 1 in", 2 ** 6)
faint = [r["id"] for r in eleven if (float(r["printed_days"]) > 0) != (float(r["second_minus_first_mag"]) > 0)]
print("fainter image first:", faint, "of", len(eleven))

print("\nCLOSE PAIRS THAT CAN'T BE LENSES")
moving, fitted = rows("moving.csv"), rows("fitted.csv")
good = [p for p in moving if float(p["gain"]) >= 9.5 and passes(p)]
strong = [p for p in moving if float(p["gain"]) >= 9.5]
print(len(moving), "pairs,", len(good), "pass | gain of 9.5 or more:", len(strong), "of them less than 7 better than no delay:",
      sum(float(p["over_no_delay"]) < 7 for p in strong), "| by plain count %.2f false delays" % (SYSTEMS * len(good) / len(moving)))
middle = lambda L, k: sorted(float(p[k]) for p in L)[len(L) // 2]
print("middle of the moving pairs against the page's systems:",
      [(k, middle(moving, k), middle(fitted, k)) for k in ("separation_arcsec", "brighter_mag", "fainter_mag")])


def weighted(limits, title):
    "share that passes in each class of separation and brightness, weighted with the page's systems"
    def kind(p):
        return sum(float(p["separation_arcsec"]) >= x for x in (1, 3)), sum(float(p["brighter_mag"]) >= x for x in limits)
    total, draws = 0, [0.0] * 4000
    for k in sorted({kind(p) for p in moving}):
        n, hits = sum(kind(p) == k for p in moving), sum(kind(p) == k for p in good)
        w = SYSTEMS * sum(kind(p) == k for p in fitted) / len(fitted) / n
        total += w * hits
        draws = [d + w * rnd.gammavariate(hits + 0.5, 1) for d in draws]
    draws.sort()
    print("weighted by %s: %.2f false delays, range (95 in 100) %.1f to %.1f" % (title, total, draws[100], draws[3899]))


weighted((), "separation")
weighted((19,), "separation and brightness")
weighted((18, 19), "separation and brightness, finer")
near = [p for p in moving if 1 <= float(p["separation_arcsec"]) < 3]
print("1 to 3 arcseconds:", len(near), "pairs,", sum(p in good for p in near), "pass | of the eleven there:",
      sum(p["page_status"].startswith("SELECTED") and 1 <= float(p["separation_arcsec"]) < 3 for p in fitted),
      "| under 1 arcsecond:", sum(float(p["separation_arcsec"]) < 1 for p in moving), "pairs,",
      sum(float(p["separation_arcsec"]) < 1 for p in good), "pass, of the eleven there:",
      sum(p["page_status"].startswith("SELECTED") and float(p["separation_arcsec"]) < 1 for p in fitted))
