"""Counts the numbers of the entry again from the tables in this folder. Plain Python 3, nothing to install.

python3 recount.py             all numbers, each beside the one in the entry
python3 recount.py RA DEC      is one of the 69 moving places within 5 arcseconds? (degrees)
python3 recount.py NUMBER      the same by a DESI target number or a Gaia DR4 number
python3 recount.py "RZ Leo"    the same by name, for the ten stars
"""
import csv, math, os, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))


def read(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


def halve(test, low, high):
    """The place between low and high where test(x) turns from true to false."""
    for _ in range(200):
        middle = (low + high) / 2
        if test(middle):
            low = middle
        else:
            high = middle
    return low


def poisson_range(k):
    """95 in 100 range of the true number when k were counted (exact)."""
    def at_most(m, j):
        return sum(math.exp(-m + i * math.log(m) - math.lgamma(i + 1)) for i in range(j + 1))
    return (halve(lambda m: 1 - at_most(m, k - 1) < 0.025, 1e-9, 500.0),
            halve(lambda m: at_most(m, k) > 0.025, 1e-9, 500.0))


def share_range(k, n, z=1.96):
    """95 in 100 range of a share, Wilson's formula."""
    p = k / n
    middle = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return middle - half, middle + half


movers, stars = read("movers-69.csv"), read("stars-10.csv")

if len(sys.argv) == 2:
    plain = lambda text: text.lower().replace(" ", "").replace("\u2212", "-")
    name = plain(sys.argv[1])
    named = {s["gaia_dr4_source_id"] for s in stars if len(name) > 3 and not name.isdigit()
             and (name in plain(s["star"]) or name in plain(s["other_name"]))}
    hits = [r for r in movers if name in (r["desi_targetid"], r["gaia_dr4_source_id"]) or r["gaia_dr4_source_id"] in named]
elif len(sys.argv) == 3:
    ra, dec, hits = float(sys.argv[1]), float(sys.argv[2]), []
    for r in movers:
        east = ((float(r["ra_deg"]) - ra + 180) % 360 - 180) * math.cos(math.radians(dec))
        if math.hypot(east, float(r["dec_deg"]) - dec) * 3600 < 5:
            hits.append(r)
if len(sys.argv) in (2, 3):
    for r in hits:
        print("\n".join("%-32s %s" % (k, v) for k, v in r.items() if v))
    print("%d of the 69 moving places found." % len(hits), "" if hits else "That doesn't mean that the object is a quasar.")
    sys.exit()

wrong = []


def show(text, value, entry):
    good = value == entry
    if not good:
        wrong.append(text)
    print("%-78s %s%s" % (text, value, "" if good else "   ENTRY SAYS %s" % (entry,)))


print("THE LIST AND THE MOVERS")
counts = read("counts-425.csv")
total = lambda column: sum(int(r[column]) for r in counts)
places, clean, ring = total("places"), total("with_a_clean_one"), total("fast_sources_0.5_to_1.5_arcsec_away")
show("Entries used", places, 848865)
show("With a clean Gaia source within half an arcsecond", clean, 561305)
show("Without one", places - clean, 287560)
show("Places where something moves", (total("moving"), len(movers)), (69, 69))
kinds = Counter(r["kind"] for r in movers)
show("Stars, one taken back, both, second source, one source, not judged",
     tuple(kinds[k] for k in ("star", "taken back", "both", "second source", "one source", "not judged")),
     (10, 1, 20, 20, 9, 9))

print("\nTHE TEN STARS")
same = {r["gaia_dr4_source_id"]: r for r in movers if r["kind"] == "star"}
show("Both tables hold the same ten, with the same numbers",
     len(same) == 10 and all(same[s["gaia_dr4_source_id"]][k] == s[k] for s in stars
                             for k in ("desi_targetid", "motion_mas_yr", "parallax_mas", "listed_redshift", "star")), True)
show("DESI's main program says galaxy, quasar",
     tuple(sum(s["desi_spectype"] == c for s in stars) for c in ("GALAXY", "QSO")), (6, 4))
errors = [int(s["motion_in_errors"]) for s in stars]
show("Motion in errors, least and most", (min(errors), max(errors)), (16, 1255))
show("Named as a kind of star: yes, half, in none of the lists",
     tuple(sum(s["named_as_a_kind_of_star"].startswith(w) for s in stars) for w in ("yes", "half", "in none")), (4, 1, 5))
show("In the DESI list of Inight and others 2026", sum(bool(s["name_in_inight_2026"]) for s in stars), 3)
show("Parallax in errors, the two with a brighter star beside them",
     tuple(sorted(round(float(s["parallax_in_errors"])) for s in stars if s["brighter_star_beside_it"])), (10, 15))

print("\nHOW MANY AMONG ALL 69")
drawn = len(movers) - kinds["not judged"]
low, high = poisson_range(10)
show("Stars among all 69: middle, least, most",
     tuple(round(v * 69 / drawn) for v in (10, low, high)), (12, 6, 21))
show("1 in how many thousand: middle, most stars, fewest stars",
     tuple(round(clean / (v * 69 / drawn) / 1000) for v in (10, high, low)), (49, 27, 102))
low, high = poisson_range(11)
show("With the judge's eleven, as planned",
     tuple(round(v * 69 / drawn) for v in (11, low, high)), (13, 6, 23))
show("Of 41 ordinary faint stars the rule catches 24: range in 100",
     tuple(round(100 * v) for v in share_range(24, 41)), (43, 72))

print("\nACCIDENT")
half = 1.96 * math.sqrt(ring)
show("Fast stars 0.5 to 1.5 arcseconds beside the same quasars", ring, 708)
show("So within 0.5 arcseconds, an eighth of the area: middle, least, most",
     tuple(int(v / 8) for v in (ring, ring - half + 1, ring + half + 2)), (88, 82, 95))
beside = kinds["both"] + kinds["second source"]
show("Seen: among the 60 judged, scaled to all 69", (beside, round(beside * 69 / drawn)), (40, 46))
row = [r for r in read("accident.csv") if r["where"].startswith("places picked")][0]
near = int(row["moving_within_0.5_arcsec"]) + int(row["fast_sources_0.5_to_1.5_arcsec_away"])
low, high = poisson_range(near)
show("From 20,000 random places beside the quasars",
     tuple(round(v / 9 * places / int(row["places"])) for v in (near, low, high)), (307, 237, 391))

print("\nTHE WORDS WITHOUT NAMES")
words = read("words-150.csv")
box = Counter((r["what_it_was"], r["word"]) for r in words)
show("Known stars called star, sums called both, quasars called quasar, quasars called star",
     (box["star", "star"], box["sum of a star and a quasar", "both"], box["quasar", "quasar"], box["quasar", "star"]),
     (20, 16, 40, 0))
show("White dwarfs without lines: star, can't tell",
     (box["white dwarf without lines", "star"], box["white dwarf without lines", "can't tell"]), (3, 2))
show("Quasars without a sure line called quasar", box["quasar without a sure line", "quasar"], 5)
show("The 60 that move: star, both, quasar",
     tuple(box["one of the 69 that move", w] for w in ("star", "both", "quasar")), (11, 20, 29))
by_number = {r["spectrum_number"]: r["word"] for r in words}
show("Both tables give the same words", all(by_number[r["spectrum_number"]] == r["word"] for r in movers if r["word"]), True)
show("DESI's main program calls so many of the 20 'both' star",
     sum(r["desi_spectype"] == "STAR" for r in movers if r["kind"] == "both"), 8)

weak = {r["spectrum_number"] for r in words if "not much above the noise" in r["note"]}
show("Of the 20 'both', so many rest on lines hardly above the noise",
     sum(r["spectrum_number"] in weak for r in movers if r["kind"] == "both"), 5)

print("\nTHE MOTION MEASURED A SECOND TIME")
second = read("second-measurement-39.csv")
moves = Counter(r["what_it_is"] for r in second if r["word"] == "moves")
show("'Moves': ordinary stars, resting quasars, blazar places",
     (moves["ordinary star"], moves["resting quasar"], moves["star at the listed place of a blazar"]), (8, 0, 0))
ten = {s["star"] for s in stars}
agree = {r["object"] for r in second if r["object"] in ten and r["word"] == "moves"
         and max(abs(float(r["off_east_in_errors"])), abs(float(r["off_north_in_errors"]))) <= 3.5}
show("Of the ten: 'moves' and both numbers within 3.5 errors of Gaia's", len(agree), 7)
show("Without J1123-0254, where the pictures show mostly its neighbor", len(agree - {"J1123-0254"}), 6)
show("Of the ten: 'rests'", sum(r["object"] in ten and r["word"] == "rests" for r in second), 0)

print("\nWHY MOTION ALONE PROVES NOTHING")
false = sorted(int(r["motion_in_errors"]) for r in movers if r["kind"] == "one source")[-3:]
show("Quasars with one source: the largest motions in errors", tuple(false), (42, 46, 74))
second_sources = [r for r in movers if r["kind"] == "second source"]
show("Second sources beside quasars: the largest", max(int(r["motion_in_errors"]) for r in second_sources), 408)
show("Second sources with a parallax more than 5 errors below zero",
     sum(float(r["parallax_in_errors"]) < -5 for r in second_sources), 5)

print("\n" + ("WRONG: " + "; ".join(wrong) if wrong else "Every number agrees with the entry."))
sys.exit(bool(wrong))
