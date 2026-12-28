"""Works out the numbers of the follow-up again from galaxies.csv and our-six.csv.
Plain Python 3, no packages. Ends with an error if a number doesn't fit the text."""
import csv
import os
from math import comb, exp, pi, sqrt

HERE = os.path.dirname(os.path.abspath(__file__))
wrong = []


def table(name):
    with open(os.path.join(HERE, name), newline="") as handle:
        return list(csv.DictReader(handle))


def check(what, found, text):
    print(("ok     " if found == text else "WRONG  ") + what + ":", found)
    if found != text:
        wrong.append(what)


def chance_range(hits, n):
    "The shares that chance allows (95 in 100, Clopper and Pearson), in percent."
    def at_most(k, p):
        return sum(comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(k + 1))

    def solve(k, level):
        low, high = 0.0, 1.0
        for _ in range(60):
            p = (low + high) / 2
            low, high = (p, high) if at_most(k, p) > level else (low, p)
        return low

    return round(100 * solve(hits - 1, 0.975)), round(100 * solve(hits, 0.025))


rows = table("galaxies.csv")
judged = [r for r in rows if r["word"] in ("glow", "none", "fall")]
TORN, HEAVY, IA, THICK = "torn star", "supernova, II, Ib, Ic", "supernova, Ia", "supernova, IIn or SLSN"
ACTIVE, DATES = "active center", "invented date"


def glows(some):
    return sum(r["word"] == "glow" for r in some), len(some)


def group(name):
    return [r for r in judged if r["group"] == name]


print("Shares with a glow")
counted = [r for r in group(DATES) if r["half"] == "1"]
for what, some, text, chance in (
    ("torn stars", group(TORN), (22, 39), (40, 72)),
    ("supernovae IIn and SLSN", group(THICK), (6, 12), (21, 79)),
    ("supernovae II, Ib, Ic", group(HEAVY), (15, 69), (13, 33)),
    ("supernovae Ia", group(IA), (20, 333), (4, 9)),
    ("invented dates that count", counted, (14, 347), (2, 7)),
):
    check(what, glows(some), text)
    check("  range in percent", chance_range(*text), chance)
check("active centers", glows(group(ACTIVE)), (10, 12))
check("active centers left out as restless", (sum(r["group"] == ACTIVE and r["word"] == "restless" for r in rows), sum(r["group"] == ACTIVE for r in rows)), (38, 51))
check("listed only as SN I", sum(r["type"] == "SN I" for r in group(HEAVY)), 5)
check("torn stars from the entry", glows([r for r in group(TORN) if r["name"].startswith("J")]), (4, 5))

def times_as_often(a, n, b, m):
    "How many times as often, with the range that chance allows (95 in 100, on a logarithmic scale)."
    ratio = a / n / (b / m)
    error = 1.96 * sqrt(1 / a - 1 / n + 1 / b - 1 / m)
    return tuple(round(ratio * exp(x), 1) for x in (0, -error, error))


check("torn stars against II, Ib, Ic, how many times as often", times_as_often(22, 39, 15, 69), (2.6, 1.5, 4.4))
check("active centers that couldn't be measured", sum(r["group"] == ACTIVE and r["word"] == "not measured" for r in rows), 1)

print("Distance")
near = [r for r in group(HEAVY) if float(r["redshift"]) < 0.03]
far = [r for r in group(HEAVY) if float(r["redshift"]) >= 0.03]
check("II, Ib, Ic nearer than redshift 0.03", glows(near), (11, 37))
check("II, Ib, Ic beyond", glows(far), (4, 32))
check("torn stars beyond", glows([r for r in group(TORN) if r["redshift"] and float(r["redshift"]) >= 0.03]), (18, 31))
check("torn stars without a listed distance", [r["name"] for r in group(TORN) if not r["redshift"]], ["2023clx"])
def middle(some):
    z = sorted(float(r["redshift"]) for r in some if r["redshift"])
    return (z[(len(z) - 1) // 2] + z[len(z) // 2]) / 2
check("torn stars are how many times farther, in the middle", round(middle(group(TORN)) / middle(group(HEAVY)), 1), 2.2)

print("Extra light at 4.6 micrometers, in 10^42 erg per second")
def light(some):
    return [(float(r["extra_light_w2_1e41"]) / 10, r) for r in some if r["extra_light_w2_1e41"]]
def bright(some):
    return sum(x > 1 and r["word"] == "glow" for x, r in light(some)), len(light(some))
ordinary = group(IA) + group(HEAVY)
check("torn stars: glow above 1", bright(group(TORN)), (7, 36))
check("  above 1, but not brighter than the usual scatter", [r["name"] for x, r in light(group(TORN)) if x > 1 and r["word"] != "glow"], ["2021gje"])
check("supernovae Ia, II, Ib, Ic above 1, glow or not", (sum(x > 1 for x, _ in light(ordinary)), len(light(ordinary))), (0, 372))
check("  the brightest of them", round(max(x for x, _ in light(ordinary)), 1), 0.6)
check("  beyond redshift 0.08", sum(float(r["redshift"]) > 0.08 for _, r in light(ordinary)), 39)
check("  redshift of the farthest", max(float(r["redshift"]) for _, r in light(ordinary)), 0.114)
check("supernovae IIn and SLSN", bright(group(THICK)), (1, 12))
check("active centers", bright(group(ACTIVE)), (8, 11))
check("invented dates, both halves", bright(group(DATES)), (1, 638))
left_out = [r for r in rows if r["word"] == "restless" and r["group"] in (IA, HEAVY)]
check("left out as restless, above 1", sorted(r["name"] for x, r in light(left_out) if x > 1), ["2016ezh", "2019lnt", "2019nqr", "2019spg", "2021afzz"])

def light_from(magnitude, rise, z):
    "Extra light at 4.6028 micrometers in 10^42 erg per second; magnitude 0 is 171.787 jansky, Hubble constant 70"
    distance = 299792 * z / 70 * (1 + z / 2) * 3.0857e24
    return 171.787e-23 * 10 ** (-0.4 * magnitude) * rise * (2.998e14 / 4.6028) * 4 * pi * distance**2 / 1e42


gn = [r for r in rows if r["name"] == "2018gn" and r["group"] == HEAVY][0]
check("2018gn at redshift 0.0375 (Masterson and others 2024)", (gn["word"], gn["redshift"], round(light_from(float(gn["w2_2010"]), float(gn["rise_w2"]), 0.0375))), ("restless", "", 15))

print("Our six")
six = {r["galaxy"]: r for r in table("our-six.csv")}
top = max(x for x, _ in light(ordinary))
check("rise in percent", {g: int(r["rise_percent"]) for g, r in six.items()}, {"J0810+4908": 295, "J0347-1828": 49, "J0122+1757": 61, "J1621+2711": 63, "J1344-1658": 34, "J1420+4834": 17})
check("clearly brighter than every one of the 372 (more than 3 errors)", sorted(g for g, r in six.items() if float(r["extra_light_1e42"]) - 3 * float(r["error_1e42"]) > top), ["J0122+1757", "J0347-1828", "J0810+4908", "J1344-1658", "J1621+2711"])
edi = [x for x, r in light(group(THICK)) if r["name"] == "2020edi"][0]
check("supernova 2020edi, in an active center, beside them", (round(edi), edi > max(float(r["extra_light_1e42"]) for r in six.values())), (61, True))
def far_away(z):
    return z * (1 + z / 2)
x = float(six["J1344-1658"]["extra_light_1e42"])
check("J1344-1658 at redshift 0.0713", round(x * (far_away(0.0713) / far_away(0.0571)) ** 2, 1), 2.2)
check("J1621+2711 among the torn stars", [round(x, 1) for x, r in light(group(TORN)) if r["name"] == "J1621+2711"], [1.7])

if wrong:
    raise SystemExit("These don't fit the text: " + ", ".join(wrong))
print("Everything fits.")
