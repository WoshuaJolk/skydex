"""Works out the numbers of the entry again from the attached tables: the counts of Duran and Loeb, the surplus by speed,
how often luck makes a surplus as large, what steady engines would give, the shares of the look for heat,
and the limits from the photographs of the 1950s.
Plain Python 3, no packages.   usage: python3 recount.py [trials for luck, usually 1000]   (about half a minute)"""
import csv
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TRIALS = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
R = random.Random(29)


def read(name):
    with open(os.path.join(HERE, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check(what, found, expected):
    print(("ok    " if found == expected else "WRONG ") + what + ": " + str(found))
    if found != expected:
        raise SystemExit("expected " + str(expected))


STARS = [tuple(int(r[k]) for k in ("speed_kms", "angle_deg", "forward", "backward")) for r in read("counts.csv")]


def count(low, high, degrees):
    use = [(f, b) for v, a, f, b in STARS if low <= v < high and a < degrees]
    return sum(f for f, _ in use), sum(b for _, b in use)


print("1. THE PAPER'S COUNTS, stars whose change of motion is at least 8 times its error")
for degrees, expected in ((1, (630, 591)), (2, (1272, 1154)), (5, (3176, 2921)), (10, (6180, 5963)), (20, (12259, 12032)), (45, (27569, 27255)), (90, (55027, 54639))):
    f, b = count(80, 9999, degrees)
    check("above 80 km/s, within %d degrees, forward and backward" % degrees, (f, b), expected)
    print("         surplus %+d, error %.0f, that is %.2f errors" % (f - b, math.sqrt(f + b), (f - b) / math.sqrt(f + b)))
check("all stars above 80 km/s", sum(count(80, 9999, 90)), 109666)
check("above 10 km/s, within 5 degrees", count(10, 9999, 5), (37860, 37754))
check("above 10 km/s, within 90 degrees", count(10, 9999, 90), (680967, 680966))
low = [r for r in read("counts-by-score.csv") if int(r["score_from"]) < 8]
f, b = (sum(int(r[k + "_5_degrees"]) for r in low) for k in ("forward", "backward"))
check("change of motion 5 to 8 times its error, surplus and error", (f - b, round(math.sqrt(f + b))), (-18, 60))

print("\n2. SURPLUS BY SPEED, within 5 degrees")
for r in read("surplus-by-speed.csv"):
    f, b = count(int(r["from_kms"]), int(r["to_kms"] or 9999), 5)
    check("%s km/s, surplus and error" % (r["from_kms"] + (" to " + r["to_kms"] if r["to_kms"] else " and more")), (f - b, round(math.sqrt(f + b))), (int(r["surplus"]), int(r["error"])))
f, b = count(80, 150, 5)
SURPLUS = f - b
check("80 to 150 km/s, surplus and error", (f - b, round(math.sqrt(f + b))), (245, 74))
print("         as a share of the stars in both cones: %.1f in 100, error %.1f" % (100 * (f - b) / (f + b), 100 / math.sqrt(f + b)))
f, b = count(150, 300, 5)
print("      150 to 300 km/s, the same share: %.1f in 100, error %.1f" % (100 * (f - b) / (f + b), 100 / math.sqrt(f + b)))
f, b = count(60, 80, 5)
check("60 to 80 km/s, surplus and error", (f - b, round(math.sqrt(f + b))), (-65, 87))

print("\n3. LUCK: forward and backward dealt out anew in every cell of 1 km/s and 1 degree, %d trials" % TRIALS)
CELLS = [[[0, 0] for _ in range(90)] for _ in range(191)]  # 10 to 199 km/s, and one row for all faster ones
for v, a, f, b in STARS:
    CELLS[min(v, 200) - 10][a][0] += f
    CELLS[min(v, 200) - 10][a][1] += b
TOTAL = [[f + b for f, b in row] for row in CELLS]


def summed(cells):
    "for every speed limit and angle: sum over all faster stars nearer to the line of flight"
    out, below = [None] * 191, [0] * 90
    for v in range(190, -1, -1):
        run, new = 0, []
        for a, x in enumerate(cells[v]):
            run += x
            new.append(below[a] + run)
        out[v] = below = new
    return out


ROOT = [[1 / math.sqrt(max(n, 1)) for n in row] for row in summed(TOTAL)]


def peak(difference):
    return max((max(abs(d) * r for d, r in zip(x, y)), v) for v, (x, y) in enumerate(zip(summed(difference), ROOT)))


largest, at = peak([[f - b for f, b in row] for row in CELLS])
check("largest deviation of the real counts, in errors, and its speed limit", (round(largest, 2), at + 10), (3.49, 81))
ones = (lambda n: R.getrandbits(n).bit_count() if n else 0) if hasattr(int, "bit_count") else (lambda n: bin(R.getrandbits(n)).count("1") if n else 0)
hits = sum(peak([[2 * ones(n) - n for n in row] for row in TOTAL])[0] >= largest - 1e-9 for _ in range(TRIALS))
share = hits / max(TRIALS, 1)
print("      luck makes one at least as large in %.1f of 100 trials, give or take %.1f; the paper has 14.9 from a million trials" % (100 * share, 100 * math.sqrt(share * (1 - share) / max(TRIALS, 1))))

print("\n4. WHAT STEADY ENGINES WOULD GIVE between 150 and 300 km/s, if they made the %d extra stars between 80 and 150" % SURPLUS)
print("   An engine starts at any time, at 0 to 60 km/s, adds 1.33 km/s a year (middle; 0.3 to 3.1) and stops as the line says.")
PUSH = 1.32  # km/s a year, the middle star of the paper
print("   years from rest to 80 km/s: %.0f; to 150 km/s: %.0f; years until a star like the Sun is used up, jet of the least power: %.0f" % (80 / PUSH, 150 / PUSH, 618 / PUSH))
f, b = count(150, 300, 5)
found, error = f - b, math.sqrt(f + b)
CASES = read("engine-cases.csv")
for r in CASES:
    kind, amount = ("speed", float(r["engines_stop"].split()[4])) if "faster" in r["engines_stop"] else ("years", float(r["engines_stop"].split()[1]))
    slow = fast = 0.0
    for _ in range(100000):
        rate = min(max(math.exp(R.gauss(math.log(1.33), 0.65)), 0.3), 3.1)
        g = amount if kind == "speed" else amount * rate  # km/s won when the engine stops
        v = R.uniform(0, 60) + R.random() * g
        if r["seen"] == "at any angle":
            v *= math.sqrt(1 - R.uniform(-1, 1) ** 2)
        if 80 < v <= 150:
            slow += g / rate  # as many stars seen running as the engine has years
        elif 150 < v <= 300:
            fast += g / rate
    expected, most = SURPLUS * fast / slow, min(SURPLUS, (found + 1.645 * error) * slow / fast)
    print("   stop %-39s seen %-14s %3.0f extra stars expected; at most %3.0f of the %d can be such engines" % (r["engines_stop"] + ",", r["seen"] + ":", expected, most, SURPLUS))
    for now, table in ((expected, r["extra_stars_expected_150_to_300_kms"]), (most, r["engines_allowed_among_the_245"])):
        if abs(now - float(table)) > 2 + 0.05 * float(table):
            raise SystemExit("this doesn't fit engine-cases.csv: " + table)
eight = [r for r in CASES if r["one_of_the_eight_cases"] == "yes"]
print("   found: %+d, error %.0f. The eight cases of the entry: %s to %s expected, at most %s allowed (95 in 100 sure)" % (found, error, min(int(r["extra_stars_expected_150_to_300_kms"]) for r in eight), max(int(r["extra_stars_expected_150_to_300_kms"]) for r in eight), max(int(r["engines_allowed_among_the_245"]) for r in eight)))

print("\n5. THE PAPER'S OWN ARGUMENTS, from its printed numbers")
check("extra stars whose push changes little, if all 255 were steady engines (found: 93)", round(0.95 * 255), 242)
check("surplus within 20 degrees, if engines pushed in a fixed direction (found: 227, error 156)", round(255 * 0.7159 / 0.2544), 718)
print("   its own sum for a star like the Sun: power of %.0f suns" % (1.989e30 * 4.18e-5 * 618e3 / 3.828e26))
check("largest number of steady forward engines, 95 in 100 sure", round((93 + 1.645 * math.sqrt(1047 + 954)) / (0.95 * 0.766)), 229)
check("largest number of forward engines, 95 in 100 sure", round((255 + 1.645 * math.sqrt(3176 + 2921)) / 0.766), 501)

print("\n6. HEAT: stars where heat of a part of the engine's power can't be ruled out")
HEAT = {r["way_of_counting"]: r for r in read("heat-limits.csv")}
main = HEAT["all light counts as heat (main)"]
for name, r in HEAT.items():
    print("   %-56s" % name, ", ".join("%s: %s (%.2f in 100)" % (k[14:].replace("_", " "), r[k], 100 * int(r[k]) / int(r["looked_at"])) for k in ("not_ruled_out_1_in_100000", "not_ruled_out_1_in_10000", "not_ruled_out_1_in_1000")))
looked, left = int(main["looked_at"]), int(main["not_ruled_out_1_in_100000"])
check("stars not looked at", 109666 - looked, 1402)
check("ruled out at 1 part in 100,000, of 100 stars looked at", round(100 * (looked - left) / looked, 1), 96.5)
print("   fewer than 1 in %.0f stars has such an engine, if every single limit held; 96 of 100 do, so 1 in %.0f" % ((looked - left) / 3, 0.96 * (looked - left) / 3))
second = int(HEAT["second counter, all light counts as heat"]["not_ruled_out_1_in_100000"])
check("second counter apart from us, in 100", round(100 * (left - second) / left, 1), 1.2)

print("\n7. PHOTOGRAPHS OF THE 1950s: stars whose old place fits a steady push")
OLD = {r["side"]: {k: float(v) for k, v in r.items() if k != "side"} for r in read("old-photographs.csv")}
for side, r in OLD.items():
    print("   %-8s asked %d, judged %d (%.0f in 100), fit a steady push %d, by chance %.1f" % (side, r["stars_asked"], r["could_be_judged"], 100 * r["could_be_judged"] / r["stars_asked"], r["fit_a_steady_push"], r["expected_from_bad_old_places"]))
hits = int(OLD["forward"]["fit_a_steady_push"])
low, high = 0.0, 50.0  # largest true number for which so few hits still come in 5 of 100 cases
for _ in range(60):
    x = (low + high) / 2
    if sum(math.exp(-x) * x ** k / math.factorial(k) for k in range(hits + 1)) > 0.05:
        low = x
    else:
        high = x
usable, seen, lost = 0.852, 0.835, 0.96  # forward stars that could be judged; planted pushes seen that began 45 years ago; what test runs lose on top
in_list = 0.906 * 1279 / 5777  # share of the paper's stars in both directions whose shift shows and whose push would pass as steady
check("largest number among the 311 forward stars, 95 in 100 sure", round(x / (usable * seen * lost)), 11)
check("largest number among the 255, if they are like the paper's other stars", round(x / (in_list * usable * seen * lost)), 57)
check("of the 255, stars that would be in the list of 311", round(255 * in_list), 51)
for r in read("old-photographs-engines.csv"):
    n = int(r["engines_among_the_255"])
    now = n * in_list * usable * 0.859 * lost  # 0.859: planted pushes seen that were always steady
    print("   %3d engines among the 255: %s of the forward stars would fit in the test runs (%s to %s); by this simple sum %.0f" % (n, r["stars_that_would_look_steadily_pushed"], r["in_90_of_100_runs_from"], r["in_90_of_100_runs_to"], now))
print("\nAll numbers fit.")
