"""Counts the numbers of the entry again from the tables beside this file. Plain Python 3, no packages, a few seconds.
python3 recount.py               all numbers
python3 recount.py RA DEC        our stars within 10 arcseconds of a place (degrees, year 2000 grid, today's place)"""
import csv
import math
import os
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
read = lambda name: list(csv.DictReader(open(os.path.join(HERE, name), newline="")))
num = lambda row, key: float(row[key])
stars = read("stars.csv")
N = len(stars)

if len(sys.argv) == 3:
    ra, dec = map(float, sys.argv[1:])
    hits = []
    for s in stars:
        east = ((num(s, "ra") - ra + 180) % 360 - 180) * math.cos(math.radians(dec)) * 3600
        away = math.hypot(east, (num(s, "dec") - dec) * 3600)
        if away < 10:
            hits.append((away, s))
    for away, s in sorted(hits, key=lambda h: h[0]):
        print("%.1f arcsec" % away, {k: v for k, v in s.items() if v})
    print(len(hits), "of our stars within 10 arcseconds")
    sys.exit()

assert len({s["name"] for s in stars}) == N
print("Candidates:", N)

print("\nGaia (DR3 and DR4):", dict(Counter(s["gaia"] for s in stars)))
third = [s for s in stars if s["pan_starrs"] == "on its way"]
rest = [s for s in stars if s["pan_starrs"] != "on its way"]
place = [s for s in stars if s["gaia_place"] == "on its way"]
print("Pan-STARRS:", dict(Counter(s["pan_starrs"] for s in stars)))
print("Gaia's place fits the motion:", len(place), "| of these not judged by Pan-STARRS:", sum(s in rest for s in place))
print("seen on the way by three telescopes or more:", sum(s in third or s in place for s in stars),
      "| by two only:", sum(s not in third and s not in place for s in stars))

print("Legacy Surveys' list: at today's place or farther on, nothing left behind:", sum(s["legacy_surveys"] == "moved" for s in stars))
print("Odd color in the far red:", [s["name"] for s in stars if s["note"]])

red = sorted(num(s, "red_magnitude") for s in stars)
print("\nRed magnitude: %.2f to %.2f, middle %.2f" % (red[0], red[-1], red[N // 2]))
print("Motion: %.0f to %.0f thousandths of an arcsecond a year" % (min(num(s, "motion_mas_per_year") for s in stars), max(num(s, "motion_mas_per_year") for s in stars)))
print("Sloan calls it extended:", sum(s["sloan_calls_it"] == "extended" for s in stars))
print("Known before:", sum(s["known"] != "" for s in stars), dict(Counter(s["known_as"] or "in Wentao Li's list" for s in stars if s["known"])))
print("Right ascension 0 to 64 degrees:", sum(num(s, "ra") <= 64 for s in stars))

# The drift. The Sun moves against the stars near it: 11.1 km/s toward the middle of the Milky Way, 12.2 along its turn
# and 7.3 up (Schoenrich and others 2010). Old stars lag behind; 20 more are taken for that.
TURN = ((-.0548755604, -.8734370902, -.4838350155), (.4941094279, -.4448296300, .7469822445), (-.8676661490, -.1980763734, .4559837762))


def expected_half(s, along):
    sun = (11.1, along, 7.3)
    v = [sum(TURN[k][j] * sun[k] for k in range(3)) for j in range(3)]
    a, d = math.radians(num(s, "ra")), math.radians(num(s, "dec"))
    east = -math.sin(a) * v[0] + math.cos(a) * v[1]
    north = -math.sin(d) * math.cos(a) * v[0] - math.sin(d) * math.sin(a) * v[1] + math.cos(d) * v[2]
    return -(east * num(s, "motion_east") + north * num(s, "motion_north")) > 0


def at_least(k, n):
    """the lowest share that gives k or more of n in 5 of 100 cases"""
    low, high = 0.0, k / n
    for _ in range(60):
        p = (low + high) / 2
        tail = sum(math.exp(math.lgamma(n + 1) - math.lgamma(j + 1) - math.lgamma(n - j + 1) + j * math.log(p) + (n - j) * math.log(1 - p)) for j in range(k, n))
        tail += p ** n
        low, high = (p, high) if tail < .05 else (low, p)
    return low


print("\nDrift into the expected half of the sky's directions:")
for along in (12.2, 32.2):
    k = sum(expected_half(s, along) for s in stars)
    print("  Sun %.1f km/s along the turn: %d of %d (Pan-STARRS can't judge: %d of %d); real movers at least %.1f in 100, if false motions point anywhere"
          % (along, k, N, sum(expected_half(s, along) for s in rest), len(rest), 100 * (2 * at_least(k, N) - 1)))


# Could they be ordinary stars? Brightness of a star that burns hydrogen, from its color and its share of metals (Ivezic and others 2008).
def speed_needed(s, metals, fainter=0.0, motion=None):
    x = max(num(s, "green_minus_infrared"), .2)
    true = -5.06 + 14.32 * x - 12.97 * x ** 2 + 6.127 * x ** 3 - 1.267 * x ** 4 + .0967 * x ** 5 + 4.5 - 1.11 * metals - .18 * metals ** 2 + fainter
    parsec = 10 ** ((num(s, "red_magnitude") - true) / 5 + 1)
    return 4.74 * (motion or num(s, "motion_mas_per_year")) / 1000 * parsec


print("\nSpeed across the sky that an ordinary star would need (km/s; the Milky Way holds stars up to about 550):")
print("  very few metals: at least %.0f" % min(speed_needed(s, -2.5) for s in stars))
print("  the same, half a magnitude fainter, motion two errors lower: at least %.0f" % min(speed_needed(s, -2.5, .5, num(s, "motion_mas_per_year") - 2 * num(s, "motion_error")) for s in stars))

spectra = read("spectra.csv")
ours = [s for s in spectra if s["what_it_was"] == "one of ours"]
known = [s for s in spectra if s["what_it_was"] != "one of ours"]
word = Counter(s["word_without_names"] for s in ours)
print("\nSpectra of our stars:", len(ours), dict(word))
judged = [s for s in ours if s["word_without_names"] != "too faint to tell"]
wd = sum("white dwarf" in s["word_without_names"] for s in judged)
print("  with a clear spectrum:", len(judged), "| white dwarfs:", wd, "| still possible for something else: %.0f in 100" % (100 * (1 - .05 ** (1 / len(judged)))))
faint = [s for s in ours if s["word_without_names"] == "too faint to tell"]
print("  the surveys' own programs on the", len(faint), "too faint ones:", dict(Counter(s["word_of_the_surveys_own_program"] for s in faint)))
kind = {"known white dwarf": "white dwarf", "known ordinary star": "ordinary star", "known quasar": "galaxy or quasar"}
told = [s for s in known if s["word_without_names"] != "too faint to tell"]
print("  known objects mixed in:", len(known), "| given a word:", len(told), "| right:", sum(kind[s["what_it_was"]] in s["word_without_names"] for s in told))

again = read("measured-again.csv")
for what in ("one of ours", "ordinary star"):
    rows = [r for r in again if r["what_it_was"] == what]
    got = [r for r in rows if r["measured_east"]]
    moved, near, ratio = 0, 0, []
    for r in got:
        e, n = num(r, "measured_east"), num(r, "measured_north")
        if math.hypot(e / num(r, "error_east"), n / num(r, "error_north")) >= 3:
            moved += 1
        if what == "one of ours":
            a, b = num(r, "listed_motion_east"), num(r, "listed_motion_north")
            turn = abs(math.degrees(math.atan2(e * b - n * a, e * a + n * b)))
            near += turn < 30
            ratio.append(math.hypot(e, n) / num(r, "listed_way_arcsec"))
    print("\nMeasured again, %s: %d, measured %d, moved %d" % (what, len(rows), len(got), moved), end="")
    if ratio:
        print(", within 30 degrees of the listed direction %d, way against the listed one %.2f (middle)" % (near, sorted(ratio)[len(ratio) // 2]), end="")

light = read("brightness.csv")
gaia, no = sum(int(r["motion_in_gaia_dr4"]) for r in light), sum(int(r["no_motion_in_gaia"]) for r in light)
assert no == N
out = Counter(r["why"] for r in read("taken-out.csv"))
other = sum(k for why, k in out.items() if "has its motion" not in why)
print("\n\nTaken out:", dict(out))
print("Seen by Sloan on their way: %d with a motion in Gaia DR4 + 1 in DR3 only + %d taken out + %d = %d" % (gaia, other, no, gaia + 1 + other + no))
