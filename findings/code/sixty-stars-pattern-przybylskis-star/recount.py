"""Counts the numbers of the entry again from the tables beside it. Python 3, nothing else. Ends with an error if a number doesn't fit."""
import csv
import math
import os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))


def read(name):
    with open(os.path.join(HERE, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check(what, found, expected):
    print(("ok    " if found == expected else "WRONG ") + what + ": " + str(found))
    if found != expected:
        raise SystemExit("expected " + str(expected))


stars, weaker, every = read("stars-60.csv"), read("stars-weaker-199.csv"), read("all-stars.csv")
tests, second = read("tests.csv"), read("second-measurer.csv")
YES, NONE = "yes", "in none of the lists"
magnetic = read("magnetic-lists.csv")

print("The search")
check("stars searched", len(every), 10683)
check("no star twice", len({r["gaia_dr4"] for r in every}), 10683)
check("words", dict(Counter(r["word"] for r in every)), {"no": 10424, "weaker": 199, "like": 60})
for code, stars_in, like, weak, name in (("a", 302, 2, 0, "misread as badly"), ("b", 2421, 47, 155, "a little less, sharp lines"),
                                         ("c", 5911, 0, 3, "a little less, broad lines"), ("d", 2049, 11, 41, "less badly, wider rule")):
    words = Counter(r["word"] for r in every if r["list"] == code)
    check(name + ": stars, like, weaker", (sum(words.values()), words["like"], words["weaker"]), (stars_in, like, weak))
    if code != "c":
        print("       in 100: %.1f" % (100 * like / stars_in))
same60 = {r["gaia_dr4"] for r in stars} == {r["gaia_dr4"] for r in every if r["word"] == "like"}
same199 = {r["gaia_dr4"] for r in weaker} == {r["gaia_dr4"] for r in every if r["word"] == "weaker"}
check("both tables name the same 60 and 199 stars", (same60, same199), (True, True))

print("\nThe 60")
strength = [float(r["strength"]) for r in stars]
likeness = [float(r["likeness"]) for r in stars]
check("all at 0.6 or more, likeness 0.7 or more", min(strength) >= 0.6 and min(likeness) >= 0.7, True)
check("strength at least five times its error", all(float(r["strength"]) >= 5 * float(r["error"]) for r in stars), True)
check("own test stars among them", sum(r["own_test_star"] == "yes" for r in stars), 3)
check("at least as strong as Przybylski's Star", sum(s >= 1 for s in strength), 7)
check("strongest: star, strength, likeness", (stars[0]["star"], strength[0], likeness[0]), ("TYC 1044-474-1", 1.4, 0.732))
light = [float(r["light_years"]) for r in stars]
bright = [float(r["g_magnitude"]) for r in stars]
check("distance in light-years, nearest and farthest", (min(light), max(light)), (707.0, 3325.0))
check("magnitude, brightest and faintest", (min(bright), max(bright)), (8.58, 12.3))

print("\nKnown before")
check("of the 60: listed as odd, in none", (sum(r["known_or_suspected_as_odd"] == YES for r in stars), sum(r["known_or_suspected_as_odd"] == NONE for r in stars)), (21, 39))
check("of the 199: listed as odd, in none", (sum(r["known_or_suspected_as_odd"] == YES for r in weaker), sum(r["known_or_suspected_as_odd"] == NONE for r in weaker)), (111, 87))
check("of the 199: could not be asked", sum(r["known_or_suspected_as_odd"] == "could not be asked" for r in weaker), 1)
check("of those in none: south of -10 degrees", sum(r["known_or_suspected_as_odd"] == NONE and float(r["dec_2000"]) < -10 for r in stars), 14)
lists = read("lists-asked.csv")
asked = [r for r in lists if not r["how_asked"].startswith("not asked")]
check("lists asked, not asked", (len(asked), len(lists) - len(asked)), (38, 1))
BEGINS = {"Gaia DR4": "Gaia DR4's program", "Six papers": "six papers", "Skiff": "Skiff", "Skydex": "Skydex", "VSX": "VSX"}


def holds(row, name):
    return any(part.strip().startswith(name) for part in row["listed_by"].split(";"))


for r in asked:
    begin = next((BEGINS[b] for b in BEGINS if r["list"].startswith(b)), r["list"].split(" (")[0])
    check("in " + begin + ": of the 60, of the 199", (sum(holds(s, begin) for s in stars), sum(holds(s, begin) for s in weaker)), (int(r["of_the_60"]), int(r["of_the_199"])))
for names, number in ((("Ghazaryan",), 2), (("Netopil", "Bernhard"), 3), (("Glagolevskij",), 2), (("Hümmerich", "Labadie"), 0), (("Flanagan", "Ceballos"), 6),
                      (("Rustem", "Bychkov", "Bagnulo", "Kochukhov", "Didelon"), 1), (("Chen and others 2017", "Renson and Catalano"), 1), (("Sikora", "Faltova"), 0)):
    check("of the 60 in " + " or ".join(names), sum(any(holds(s, n) for n in names) for s in stars), number)
check("a list is named for every known star and for no other", all((r["known_or_suspected_as_odd"] == YES) == bool(r["listed_by"]) for r in stars + weaker), True)

print("\nLists of magnetic stars, matched with all stars searched")
words = {r["gaia_dr4"]: r["word"] for r in every}
flanagan = {r["gaia_dr4"] for r in magnetic if r["list"].startswith("Flanagan")}
check("Flanagan's stars among ours, by word", dict(sorted(Counter(words[g] for g in flanagan).items())), {"like": 5, "weaker": 33})
group = {r["gaia_dr4"]: r["list"] for r in every}
size, hit = Counter(group.values()), Counter(group[r["gaia_dr4"]] for r in every if r["word"] != "no")
check("hits expected among them without any link, by the share of hits in each group", round(sum(hit[group[g]] / size[group[g]] for g in flanagan), 1), 3.0)
for name, expected in (("Chen", {"like": 2, "no": 19, "weaker": 9}), ("Shi", {"no": 23, "weaker": 5}), ("Ceballos", {"like": 1, "weaker": 2})):
    these = {r["gaia_dr4"] for r in magnetic if r["list"].startswith(name)}
    check(name + "'s stars among ours, by word", dict(sorted(Counter(words[g] for g in these).items())), expected)

print("\nThe second measurer, without names")
check("the 60", dict(Counter(r["second_measurer"] for r in stars)), {"same": 54, "weaker": 6})
six = sorted(float(r["strength"]) for r in stars if r["second_measurer"] == "weaker")
check("our strength for the six", (six[0], six[-1]), (0.617, 0.665))
key = {(r["gaia_dr4"], r["word"]) for r in second}
check("the same words in both tables", all((r["gaia_dr4"], r["second_measurer"]) in key for r in stars), True)
for part in "123":
    here = [r for r in second if r["part"] == part]
    strong = [r["word"] for r in here if r["what_it_was"] in ("planted 1.00", "planted 0.65")]
    plain = [r["word"] for r in here if r["what_it_was"] == "ordinary"]
    check("part %s: stronger planted ones seen, ordinary ones taken for one" % part, (sum(w != "no" for w in strong), len(strong), sum(w != "no" for w in plain), len(plain)), (10, 10, 0, 10))

print("\nTests with known stars and planted patterns")
for r in tests:
    n = int(r["tried"])
    if n != int(r["like"]) + int(r["weaker"]) + int(r["no"]):
        raise SystemExit("sum wrong: " + r["kind"])
    print("       %-16s %-90s %5d: %s like, %s weaker, %s no" % (r["half"], r["kind"], n, r["like"], r["weaker"], r["no"]))
check("known stars, practice and exam", tuple(sum(int(r["tried"]) for r in tests if r["half"] == h and "laid" not in r["kind"] and "made" not in r["kind"]) for h in ("practice", "exam")), (107, 112))
plain = [r for r in tests if r["half"] == "exam" and r["limit fixed before"] == "none like" and "double" not in r["kind"]]
check("ordinary and other odd stars of the exam, like", (sum(int(r["tried"]) for r in plain), sum(int(r["like"]) for r in plain)), (85, 0))

print("\nHow often an ordinary star would slip in (95 percent)")
judged = 302 + 2421 + 2049
wrong = next(r for r in tests if "wrong places" in r["kind"])
broad = next(r for r in tests if r["kind"].startswith("the same: 593"))
tries = int(wrong["tried"])
check("tries at wrong places: in stars that could be judged, with broad lines", (tries, int(broad["tried"])), (4070, 5930))
share = 1 - 0.05 ** (1 / tries)  # none "like" in so many tries
check("as planned: of %d stars that could be judged, like by chance, at most" % judged, round(share * judged, 1), 3.5)
repeat = next(r for r in tests if "all 4516 stars" in r["kind"])
tries = int(repeat["tried"])
check("afterwards: stars called no that could be judged, tries", (sum(r["word"] == "no" and r["list"] != "c" for r in every), tries), (4516, 45160))
share = 1 - 0.05 ** (1 / tries)
check("afterwards: like by chance, at most; weaker by chance, about", (round(share * judged, 1), round(int(repeat["weaker"]) / tries * judged)), (0.3, 1))
other = 1 - 0.05 ** (1 / 85)  # none "like" among 85 other stars
check("other odd stars: at most in 100, at most among all", (round(100 * other, 1), round(other * judged)), (3.5, 165))

print("\nA second telescope, RAVE")
both, spectra, control = read("rave-13-stars.csv"), read("rave-spectra.csv"), read("rave-tests.csv")
five = [r for r in both if r["group"] == "one of the 60"]
eight = [r for r in both if r["group"] == "one of the 199 weaker"]
check("stars of the 60, of the 199, their spectra", (len(five), len(eight), len(spectra)), (5, 8, 17))
here = {r["gaia_dr4"]: r["strength"] for r in stars + weaker}
check("Gaia's strengths are those of the other tables", all(here[r["gaia_dr4"]] == r["gaia_strength"] for r in both), True)
for r in both:
    mine = [s for s in spectra if s["gaia_dr4"] == r["gaia_dr4"]]
    weight = [1 / float(s["error"]) ** 2 for s in mine]
    mean = sum(w * float(s["strength"]) for w, s in zip(weight, mine)) / sum(weight)
    if abs(mean - float(r["rave_strength"])) > 0.003 or abs(sum(weight) ** -0.5 - float(r["rave_error"])) > 0.001:
        raise SystemExit("average wrong: " + r["star"])
    print("       %-16s Gaia %.2f, RAVE %.2f +- %.2f: %s; second measurer %s" % (r["star"], float(r["gaia_strength"]), mean, float(r["rave_error"]), r["rave_word"], r["second_measurer_strength"]))
apart = [abs(float(r["rave_strength"]) - float(r["gaia_strength"])) for r in five]
check("the five: seen, within 0.25 of Gaia, largest difference", (sum(r["rave_word"] == "seen" for r in five), sum(a <= 0.25 for a in apart), round(max(apart), 2)), (5, 5, 0.22))
check("the five: at 0.6 or more in RAVE", sum(float(r["rave_strength"]) >= 0.6 for r in five), 3)
check("the five: lowest likeness of a spectrum is 0.7 or more", min(float(s["likeness"]) for s in spectra if s["gaia_dr4"] in {r["gaia_dr4"] for r in five}) >= 0.7, True)
check("the eight weaker ones, by word", dict(Counter(r["rave_word"] for r in eight)), {"seen": 4, "can't tell": 1, "not seen": 3})
check("highest at wrong places in the 17 spectra", max(float(s["highest_at_wrong_places"]) for s in spectra), 0.274)
exam, odd = [r for r in control if r["part"] == "exam"], [r for r in control if r["part"] == "practice"]
check("ordinary spectra, seen, highest strength", (len(exam), sum(r["word"] == "seen" for r in exam), max(float(r["strength"]) for r in exam)), (120, 0, 0.321))
check("the pattern laid into them: seen", sum(r["word_with_pattern_laid_in"] == "seen" for r in exam), 119)
check("odd stars: spectra, stars, seen, highest strength", (len(odd), len({r["gaia_dr4"] for r in odd}), sum(r["word"] == "seen" for r in odd), max(float(r["strength"]) for r in odd)), (11, 9, 0, 0.165))
check("second measurer: the five", sum(set(r["second_measurer"].split(" and ")) == {"has it"} for r in five), 5)
check("second measurer: within 0.3 of ours", sum(abs(float(r["second_measurer_strength"]) - float(r["rave_strength"])) <= 0.3 for r in five), 5)
asked2 = [r for r in control if r["second_measurer"]]
check("second measurer: ordinary, odd, back to front, wrongly 'has it'", (sum(r["kind"] == "ordinary" for r in asked2), sum(r["kind"].startswith("odd") for r in asked2), sum(r["kind"].startswith("mirrored") for r in asked2), sum(r["second_measurer"] == "has it" for r in asked2)), (27, 11, 5, 0))
of_five = [s for s in spectra if s["gaia_dr4"] in {r["gaia_dr4"] for r in five}]
for name, expected in (("gaia", (1.0, 1.6)), ("rave", (1.0, 2.2))):
    dip = [float(s["dip_863_%s_times_expected" % name]) for s in of_five]
    check("the five: dip at 863.1 nm, times as deep as the pattern says, " + name, (min(dip), max(dip)), expected)
print("\nCerium in infrared light")
ours, others = read("cerium-28-stars.csv"), read("cerium-other-stars.csv")
known = lambda text: [r for r in ours if r["known_before"].startswith(text)]
printed, elsewhere, unlisted, red = known("in the printed"), known("listed as"), known("in none"), known("much redder")
check("stars, of the 60, of the 199", (len(ours), sum(r["group"] == "one of the 60" for r in ours), sum(r["group"].startswith("one of the 199") for r in ours)), (28, 5, 23))
check("the numbers are those of the other tables", all(here[r["gaia_dr4"]] == r["strength_of_the_pattern"] for r in ours), True)
check("in none of the lists here, too", all(r["known_or_suspected_as_odd"] == NONE for r in stars + weaker if r["gaia_dr4"] in {u["gaia_dr4"] for u in unlisted}), True)
check("in the printed table, listed elsewhere, in no list, told apart", (len(printed), len(elsewhere), len(unlisted), len(red)), (12, 8, 7, 1))
check("the 60's five: cerium, in the printed table, known as odd before", (sum(r["our_word"] == "cerium" for r in ours if r["group"] == "one of the 60"), sum(r["group"] == "one of the 60" for r in printed), sum(r["group"] == "one of the 60" for r in printed + elsewhere)), (5, 3, 5))
check("cerium in the 12 of the table and in the one told apart", (sum(r["our_word"] == "cerium" for r in printed), red[0]["our_word"]), (12, "cerium"))
judged14 = [r for r in elsewhere + unlisted if r["our_word"] in ("cerium", "no cerium seen")]
check("of the 15 others: judged, cerium", (len(judged14), sum(r["our_word"] == "cerium" for r in judged14)), (14, 14))
plain, magnets = [r for r in others if r["kind"].startswith("ordinary")], [r for r in others if r["kind"].startswith("known as magnetic")]
for name, group, expected in (("ordinary stars", plain, (100, 3, 67, 30)), ("known magnetic stars", magnets, (39, 25, 4, 10))):
    check(name + ": looked at, cerium, no cerium seen, can't tell", (len(group),) + tuple(sum(r["our_word"] == w for r in group) for w in ("cerium", "no cerium seen", "can't tell")), expected)
check("in no list: agreed by both, by strength", [r["star"] for r in unlisted if r["word_of_this_page"] == "cerium"], ["TYC 4339-69-1", "TYC 5805-1151-1", "TYC 4091-1404-1", "TYC 2687-229-1"])
check("in no list: can't tell", [r["star"] for r in unlisted if r["word_of_this_page"] == "can't tell"], ["TYC 4822-3057-1", "TYC 4811-778-1"])
both_words = [(r["our_word"], r["second_measurer"]) for r in ours + others if r["second_measurer"]]
check("second measurer: spectra, cerium or not the same, the very same word", (len(both_words), sum((a == "cerium") == (b == "cerium") for a, b in both_words), sum(a == b for a, b in both_words)), (110, 104, 92))
second14 = [r["second_measurer"] for r in judged14]
second_plain = [r["second_measurer"] for r in plain if r["second_measurer"] in ("cerium", "no cerium seen")]
check("second measurer alone: of the 14 cerium, can't tell; ordinary ones judged, cerium", (second14.count("cerium"), second14.count("can't tell"), len(second_plain), second_plain.count("cerium")), (12, 2, 47, 4))


def by_lot(a, n, b, m):
    """chance that all "cerium" words fall so that the first group gets at least a of its n, the second has b of m"""
    k = a + b
    return sum(math.comb(n, i) * math.comb(m, k - i) for i in range(a, min(n, k) + 1)) / math.comb(n + m, k)


for name, numbers, expected in (("14 of 14 against 3 of 70", (14, 14, 3, 70), "2.1e-13"), ("6 of 6 against 3 of 70", (6, 6, 3, 70), "3.8e-07"), ("4 of 4 against 4 of 47", (4, 4, 4, 47), "2.8e-04")):
    check("by lot, " + name, "%.1e" % by_lot(*numbers), expected)
check("both unexplained lines: ours with cerium, known magnetic with cerium", (sum(r["both_unexplained_lines"] == "yes" for r in ours), sum(r["our_word"] == "cerium" for r in ours), sum(r["both_unexplained_lines"] == "yes" and r["our_word"] == "cerium" for r in magnets), sum(r["our_word"] == "cerium" for r in magnets)), (24, 27, 9, 25))
check("measured by Joshua Wolk before us, among the 14", ([r["star"] for r in ours if r["measured_by_joshua_wolk"] == "yes"], sum(r["measured_by_joshua_wolk"] == "yes" for r in judged14)), (["TYC 4664-318-1", "TYC 2977-1620-1", "TYC 8979-339-1"], 1))
print("\nAll numbers fit.")
