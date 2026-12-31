"""Counts the numbers of the entry again from the four tables beside this file. Plain Python 3: python3 numbers.py"""
import csv
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
IA, CC, GLOW = "type Ia", "collapsed star", "smooth glow"
good = bad = 0


def read(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


def head(text):
    print("\n" + text)


def show(what, got, printed):
    """one line: what was counted, the value from the tables, the value the entry prints"""
    global good, bad
    ok = got == printed
    good, bad = good + ok, bad + (not ok)
    print(f"  {'ok ' if ok else 'NOT'}  {what}: {got}" + ("" if ok else f"   (printed: {printed})"))


def tail(n, p, k):
    """chance of at most k hits in n tries"""
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1))


def most(k, n):
    """k wrong among n: the largest true share, in 100, that still gives so few in 5 of 100 cases"""
    low, high = 0.0, 1.0
    for _ in range(60):
        mid = (low + high) / 2
        low, high = (mid, high) if tail(n, mid, k) > .05 else (low, mid)
    return round(100 * high, 1)


def middle(values):
    v = sorted(values)
    return (v[(len(v) - 1) // 2] + v[len(v) // 2]) / 2


def light_years(z, n=400):
    """redshift to million light-years (Hubble constant 70, matter 0.3, flat)"""
    return sum(1 / (.3 * (1 + z * (k + .5) / n) ** 3 + .7) ** .5 for k in range(n)) * z / n * 299792.458 / 70 * 3.26156


def fit(rows, limit):
    """how many distances agree, and how many would if the galaxies were dealt out at random (average over all ways)"""
    a = [float(r["redshift_from_the_spectra"]) for r in rows]
    b = [float(r["galaxy_redshift_measured"]) for r in rows]
    near = lambda x, y: abs(x - y) <= limit + 1e-9
    return sum(map(near, a, b)), len(a), round(sum(near(x, y) for x in a for y in b) / len(a))


table, known = read("kinds.csv"), read("known.csv")
ours = [r for r in table if r["kind"] != GLOW]
word = [r for r in known if r["our_word"] in (IA, CC)]
G = lambda r: float(r["brightest_G"])
lead = lambda r: float(r["lead"])
right = lambda r: r["known_kind"] == r["our_word"]
suspect = lambda r: bool(r["suspected_in_the_star_list_VSX"])
count = lambda rows, test: sum(map(bool, map(test, rows)))
DOUBTFUL = ["AT 2016hff", "AT 2017fzj", "AT 2017fzp", "AT 2017ier", "AT 2018agf", "AT 2018cby", "AT 2019ccf"]

head("The 556")
show("candidate kinds", len(ours), 556)
show("type Ia, collapsed stars, smooth glow", [count(table, lambda r: r["kind"] == k) for k in (IA, CC, GLOW)], [471, 85, 12])
show("no light twice, none among the known ones", (len({r["name"] for r in table}), len({r["name"] for r in table} & {r["name"] for r in known})), (568, 0))
show("least lead", min(map(lead, ours)) >= 20, True)
show("first and last report", (min(r["reported_on"] for r in ours), max(r["reported_on"] for r in ours)), ("2015-12-29", "2020-01-01"))
show("reported by Gaia, ATLAS, Pan-STARRS", [count(ours, lambda r: r["reported_by"] == s) for s in ("GaiaAlerts", "ATLAS", "Pan-STARRS")], [382, 96, 27])
for k, printed in ((IA, (170, 1100)), (CC, (100, 730))):
    z = [float(r["redshift_from_the_spectra"]) for r in ours if r["kind"] == k]
    show(f"{k}: distances in million light-years", tuple(int(round(light_years(x), -1)) for x in (min(z), max(z))), printed)
show("type Ia at the end of the scale (redshift 0.079 and more)", count(ours, lambda r: r["kind"] == IA and float(r["redshift_from_the_spectra"]) >= .079), 24)

head("Who had a kind before")
show("Brandon Lang", count(ours, lambda r: r["kind_given_before_by"].startswith("Brandon Lang")), 22)
show("others", [r["name"] for r in ours if r["kind_given_before_by"] and not r["kind_given_before_by"].startswith("Brandon Lang")], ["AT 2017jg"])
show("in the register with a kind since 28 December 2026", count(ours, lambda r: r["typed_in_the_register_since"]), 15)
guess = [r for r in ours if r["guess_of_Gaias_own_program_in_the_alert"]]
same = lambda r: ("Ia" in r["guess_of_Gaias_own_program_in_the_alert"]) == (r["kind"] == IA)
show("guesses of Gaia's own program, and how many agree", (len(guess), count(guess, same)), (144, 141))
show("without a kind from others and without such a guess", count(ours, lambda r: not r["kind_given_before_by"] and not r["guess_of_Gaias_own_program_in_the_alert"]), 393)

head("The test on known lights")
kinds = lambda k: count(known, lambda r: r["known_kind"] == k)
show("known lights: all, type Ia, collapsed", (len(known), kinds(IA), kinds(CC)), (1193, 699, 410))
show("with a kind from us, and right", (len(word), count(word, right)), (467, 465))
for low, high, name, printed in ((0, 18, "up to magnitude 18", (198, 198, 1.5, 68, 70, 8.7)), (18, 19, "18 to 19", (145, 145, 2.0, 54, 54, 5.4)), (18.5, 19, "18.5 to 19", (54, 54, 5.4, 15, 15, 18.1))):
    got = []
    for k in (IA, CC):
        q = [r for r in word if r["our_word"] == k and low < G(r) <= high]
        got += [count(q, right), len(q), most(len(q) - count(q, right), len(q))]
    show(f"{name}: type Ia right, of, at most wrong in 100; the same for collapsed", tuple(got), printed)
two = [r for r in word if r["nights_used"] == "2"]
show("two nights only", (count(two, right), len(two), most(len(two) - count(two, right), len(two))), (212, 213, 2.2))
show("the two wrong ones", [(r["name"], r["known_kind"], r["our_word"], round(lead(r))) for r in word if not right(r)], [("SN 2017byb", IA, CC, 67), ("SN 2018kbe", IA, CC, 30)])
none = [r for r in known if r["known_kind"] not in (IA, CC, "rare kind")]
show("no supernovae: called one, of", (count(none, lambda r: r["our_word"] in (IA, CC)), len(none)), (0, 67))
show("0 of 57 readable ones: at most in 100", most(0, 57), 5.1)
rare = [r for r in known if r["known_kind"] == "rare kind"]
show("rare kinds that got a supernova's word, of", (count(rare, lambda r: r["our_word"] in (IA, CC)), len(rare)), (0, 17))
show("share of the known type Ia and collapsed stars that got a kind (in 100)", tuple(round(100 * count(word, lambda r: r["known_kind"] == k) / kinds(k)) for k in (IA, CC)), (49, 30))
rate = {k: count(word, lambda r: r["known_kind"] == k and right(r)) / kinds(k) for k in (IA, CC)}
show("type Ia for each collapsed star, after that is taken into account", round(471 / rate[IA] / (85 / rate[CC]), 1), 3.4)

head("The same brightness")
steps = ((0, 17), (17, 18), (18, 18.5), (18.5, 19))
cut = lambda rows: [[r for r in rows if a < G(r) <= b] for a, b in steps]
show("the 556 in four steps of brightness", [len(q) for q in cut(ours)], [19, 132, 209, 196])
show("known lights with a kind", [len(q) for q in cut(word)], [96, 172, 130, 69])
show("  of these right", [count(q, right) for q in cut(word)], [96, 170, 130, 69])
show("fainter than 18: the 556, the known, of these right", (count(ours, lambda r: G(r) > 18), count(word, lambda r: G(r) > 18), count(word, lambda r: G(r) > 18 and right(r))), (405, 199, 199))
mix = []  # for each kind and step: how many of the 556, how many of the known ones wrong, of how many
for k in (IA, CC):
    for a, b in zip(cut([r for r in ours if r["kind"] == k]), cut([r for r in word if r["our_word"] == k])):
        mix.append((len(a), len(b) - count(b, right), len(b)))
wrong = sum(m * k / n for m, k, n in mix)
show("right in 100, weighted to the brightness and kinds of the 556", round(100 - 100 * wrong / 556, 1), 99.8)
random.seed(556)
share = lambda k, n: random.betavariate(k + .5, n - k + .5)  # a true share that fits k of n
drawn = [(sum(m * share(k, n) for m, k, n in mix), 1889 / 4 * share(0, 57), 1889 / 4 * share(7, 173)) for _ in range(20000)]
top95 = lambda values: sorted(values)[int(.95 * len(drawn))]
show("  kinds mixed up among the 556: at most (95 of 100)", round(top95([d[0] for d in drawn])), 12)
show("lead in the middle: the 556, the known", (round(middle(map(lead, ours))), round(middle(map(lead, word)))), (46, 73))
show("two nights only, in 100: the 556, the known", tuple(round(100 * count(q, lambda r: r["nights_used"] == "2") / len(q)) for q in (ours, word)), (62, 46))

head("The distance test (fits: redshifts within 0.015)")
gal = lambda rows, k, key: [r for r in rows if r[key] == k and r["galaxy_redshift_measured"]]
show("type Ia: fit, of, by chance", fit(gal(ours, IA, "kind"), .015), (77, 80, 37))
show("collapsed stars", fit(gal(ours, CC, "kind"), .015), (10, 10, 7))
show("within half of that: type Ia", fit(gal(ours, IA, "kind"), .0075), (71, 80, 20))
show("within half of that: collapsed stars", fit(gal(ours, CC, "kind"), .0075), (10, 10, 5))
show("known type Ia, known collapsed stars (fit, of)", [fit(gal(word, k, "our_word"), .015)[:2] for k in (IA, CC)], [(78, 79), (29, 29)])
apart = lambda r: abs(float(r["redshift_from_the_spectra"]) - float(r["galaxy_redshift_measured"])) > .015 + 1e-9
show("the three that don't fit", sorted(r["name"] for r in ours if r["galaxy_redshift_measured"] and apart(r)), ["AT 2016rr", "AT 2019mo", "AT 2019vnr"])

head("Suspected stars")
sus = [r for r in ours if suspect(r)]
show("marked: all, type Ia, collapsed", (len(sus), count(sus, lambda r: r["kind"] == IA), count(sus, lambda r: r["kind"] == CC)), (36, 33, 3))
show("the list itself says 'star or supernova'", count(sus, lambda r: "SN" in r["suspected_in_the_star_list_VSX"]), 14)
show("with a measured galaxy beside them", count(sus, lambda r: r["galaxy_redshift_measured"]), 0)
show("wrong in 100 of the 556 if all 36 were stars", round(100 * len(sus) / 556, 1), 6.5)
show("highest lead among them", round(max(map(lead, sus))), 468)

head("How many could be wrong")
quarter = 1889 / 4
show("exam alone, a quarter being no supernovae: at most", round(most(0, 57) / 100 * quarter), 24)
show("0 of 57 and 7 of 116 doubtful together: in 100, and at most", (round(100 * 7 / 173, 1), most(7, 173)), (4.0, 7.5))
show("so at most", round(most(7, 173) / 100 * quarter), 35)
careful = top95([d[0] + d[2] for d in drawn])
show("  together with mixed-up kinds: at most about, and in 100", (5 * round(careful / 5), round(100 * careful / 556)), (40, 7))
show("0 of 57 if 36 of 242 readable suspected stars were the true share: chance below 1 in 1,000", (1 - 36 / 242) ** 57 < .001, True)

head("The surest")
clean = [r for r in ours if not suspect(r)]
near = [r for r in ours if r["galaxy_redshift_measured"] and not apart(r)]
top = [r for r in clean if lead(r) >= 80]
show("without the 36", len(clean), 520)
show("distance fits a measured galaxy: all, type Ia, collapsed", (len(near), count(near, lambda r: r["kind"] == IA), count(near, lambda r: r["kind"] == CC)), (87, 77, 10))
q = [r for r in word if r["galaxy_redshift_measured"] and not apart(r)]
show("  known lights with the same mark: right, of", (count(q, right), len(q)), (106, 107))
show("lead of 80 or more, not suspected: all, type Ia, collapsed", (len(top), count(top, lambda r: r["kind"] == IA), count(top, lambda r: r["kind"] == CC)), (117, 91, 26))
q = [r for r in word if lead(r) >= 80]
show("  known lights with the same mark: right, of, at most wrong in 100", (count(q, right), len(q), most(0, len(q))), (210, 210, 1.4))
show("one of the two marks, both marks", (len({r["name"] for r in near} | {r["name"] for r in top}), len({r["name"] for r in near} & {r["name"] for r in top})), (183, 21))

head("The pictures")
pics = read("pictures.csv")
yes = lambda n, g, s="": tuple(count([p for p in pics if p["round"] == n and p["group"] == g and s in p["survey"]], t) for t in (lambda p: p["galaxy"] == "yes", lambda p: True))
show("round 1: lights near the Milky Way, places beside them, known supernovae, others", [yes("1", g) for g in ("light near the Milky Way", "empty place beside", "known supernova", "known, no supernova")], [(33, 35), (3, 35), (19, 20), (0, 20)])
show("round 2: suspected stars, empty places, known supernovae, others, doubtful stars", [yes("2", g) for g in ("suspected star", "empty place beside", "known supernova", "known, no supernova", "doubtful star")], [(20, 33), (14, 40), (18, 20), (10, 20), (5, 7)])
show("  empty places in the deep pictures", yes("2", "empty place beside", "deep"), (14, 30))
a, b = yes("2", "suspected star"), yes("2", "known supernova")
n, m = a[1] + b[1], a[0] + b[0]
chance = [math.comb(a[1], i) * math.comb(b[1], m - i) / math.comb(n, m) for i in range(max(0, m - b[1]), min(m, a[1]) + 1)]
seen = math.comb(a[1], a[0]) * math.comb(b[1], b[0]) / math.comb(n, m)
show("  chance of such a gap between suspected stars and supernovae, in 100", round(100 * sum(c for c in chance if c <= seen * 1.000001)), 3)

head("Later flares (at least two alerts with new light)")
late = read("later-flares.csv")
group = lambda *g: [r for r in late if r["group"] in g]
again = lambda q: (count(q, lambda r: int(r["alerts_with_new_light_then"]) >= 2), len(q))
show("the 556: new light later, of the places far enough north", again(group("candidate kind", "candidate kind, suspected star")), (0, 373))
show("  suspected stars among them", again(group("candidate kind, suspected star")), (0, 14))
q = group("known, erupting star")
show("known erupting stars, and about as bright as before", again(q) + (count(q, lambda r: int(r["of_these_about_as_bright"]) >= 2),), (8, 34, 6))
show("known supernovae", again(group("known supernova")), (0, 60))
names = {r["name"] for r in table} | {r["name"] for r in known}
show("lights in the two last tables that are in neither of the first two", sorted({r["light"] for r in late + pics if r["light"]} - names), DOUBTFUL)

print(f"\n{good} of {good + bad} numbers as printed.")
raise SystemExit(bad > 0)
