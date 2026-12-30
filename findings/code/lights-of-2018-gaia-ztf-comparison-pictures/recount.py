"""Counts the numbers of the entry again from the tables here. Plain Python, no packages, a few seconds.
python3 recount.py                    everything
python3 recount.py 194.40 35.61       is there one of the 298 lights within 10 arcseconds of this place (degrees)?"""
import csv, math, os, random, sys
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))

def read(name):
    with open(os.path.join(HERE, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def tail(k, n, p):
    """chance of at most k hits in n tries"""
    if p <= 0: return 1.0
    if p >= 1: return 0.0 if k < n else 1.0
    return min(1.0, math.fsum(math.exp(math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1) + i * math.log(p) + (n - i) * math.log1p(-p)) for i in range(k + 1)))

def solve(f):
    """the place between 0 and 1 where f falls through zero"""
    a, b = 0.0, 1.0
    for _ in range(50):
        m = (a + b) / 2
        if f(m) > 0: a = m
        else: b = m
    return a

def share(k, n):
    """k of n in parts of 100, with the range that holds in 95 of 100 cases (Clopper and Pearson)"""
    low = 0.0 if k == 0 else solve(lambda p: tail(k - 1, n, p) - 0.975)
    high = 1.0 if k == n else solve(lambda p: tail(k, n, p) - 0.025)
    return f"{k} of {n} = {100 * k / n:.0f} in 100 ({100 * low:.0f} to {100 * high:.0f})"

lights, others, controls, look, kinds, second, brighter, photos, tests = (read(n + ".csv") for n in ("lights-298", "other-places", "controls", "nameless-look", "kinds-298", "second-measurement-101", "brighter-alerts", "third-telescope-74", "third-telescope-tests"))
kind = {r["ztf_name"]: r for r in kinds}; photo = {r["ztf_name"]: r for r in photos}

if len(sys.argv) == 3:
    a, d = float(sys.argv[1]), float(sys.argv[2])
    far = lambda r: 3600 * math.hypot(((float(r["ra_deg"]) - a + 180) % 360 - 180) * math.cos(math.radians(d)), float(r["dec_deg"]) - d)
    hit = [r for r in lights if far(r) <= 10]
    for r in hit: print(f"{far(r):.1f} arcseconds away:", ", ".join(f"{k} {v}" for k, v in {**r, **kind[r["ztf_name"]], "photo_of_the_third_telescope": photo.get(r["ztf_name"], {}).get("answer", "none")}.items() if v))
    if not hit: print("None of the 298 lights. That doesn't mean that nothing shone there.")
    sys.exit()

NONE = "none of the lists asked"
in_l = [r for r in lights if r["lang_grade"]]; in_w = [r for r in lights if "Wasserbaech" in r["listed_in"]]; in_m = [r for r in lights if "Meneguzzo" in r["listed_in"]]
new = [r for r in lights if r["listed_in"] == NONE]
only_lang = lambda r: r["listed_in"] in ("Lang", "Lang + name service")      # in no other list; Lang had them named on 28 December 2026
first = [r for r in lights if r["listed_in"] == NONE or only_lang(r)]      # what we called "none of the lists asked" before we knew Lang's list
older = [r for r in lights if "Meneguzzo" not in r["listed_in"] and "variable" not in r["listed_in"]]      # the plan's own count: Lang's and Wasserbaech's tables, and what they name, weren't known yet
print("THE LIGHTS")
print("places in no list of 22 December 2026 where Gaia lists a source:", len(lights) + sum(r["group"] == "not reported" for r in others))
print("  a light came and went at the time of the comparison picture:", len(lights), "| other answers:", dict(Counter(r["what_gaia_saw"] for r in others if r["group"] == "not reported")))
print("  in Lang's tables:", len(in_l), dict(Counter(r["lang_grade"] for r in in_l)), "| in no other list", sum(map(only_lang, lights)), "| named on 28 December 2026", sum("name service" in r["listed_in"] for r in in_l), "| also in Wasserbaech's", sum(r in in_w for r in in_l), "| also in Meneguzzo's", sum(r in in_m for r in in_l))
print("     Lang's tables use a sighting by Gaia at", sum(r["lang_gaia"] == "yes" for r in in_l), "of them")
print("  in neither Lang's nor Wasserbaech's tables:", sum(r not in in_l and r not in in_w for r in lights))
print("  in Wasserbaech's table:", len(in_w), "(in no other list", str(sum(r["listed_in"] == "Wasserbaech" for r in lights)) + ")", "| in Meneguzzo's list:", len(in_m), "| in both:", sum(r in in_m for r in in_w), "| variable star index:", sum("variable" in r["listed_in"] for r in lights))
print("  in all combinations:", dict(Counter(r["listed_in"] for r in lights).most_common()))
print("  in none of the lists asked:", len(new), "| before we knew Lang's list:", len(first), "| as the plan counted, before we knew Lang's and Wasserbaech's tables:", len(older))
one = lambda R: sum(r["gaia_days_seen"] == "1" for r in R)
print("  of the", len(new), ": seen by Gaia on one day", one(new), "| on two or more", len(new) - one(new), "| time says less", sum(r["time_says_less"] == "yes" for r in new), "(of all 298:", str(sum(r["time_says_less"] == "yes" for r in lights)) + ")")

print("     one look only", sum(r["gaia_looks_seen"] == "1" for r in new), "| two or more days and no caution", sum(r["gaia_days_seen"] != "1" and not r["caution"] for r in new), "| SIMBAD has something within 10 arcseconds:", dict(Counter(r["simbad_nearest"].split("(")[-1].split(",")[0] for r in new if "(" in r["simbad_nearest"])))
two_names = [r for r in lights if r["other_ztf_name"]]; of_2018 = [r for r in two_names if int(r["other_name_alerts_2018"])]
print("  with a second ZTF name:", len(two_names), "| of the", len(new), ":", sum(r in new for r in two_names), "| second name has alerts from 2018:", len(of_2018), "| of the", len(new), ":", sum(r in new for r in of_2018))
shown = lambda y: sorted({a["ztf_name"] for a in brighter if (a["day"][:4] == "2018") == y})
print("  ZTF's alerts called the light new in 2018:", shown(True), "| of the", len(new), ":", sum(r["ztf_name"] in shown(True) for r in new), "| only later:", [n for n in shown(False) if n not in shown(True)])
print("  year of Gaia's brightest day, all 298:", dict(Counter(r["gaia_brightest_day"][:4] for r in lights)))

print("\nTHE RULE, RUN AGAIN on the days in gaia-days-298.csv and gaia-days-other.csv")
def spells(t):
    """how many separate days: gaps of more than a day"""
    t = sorted(t); return sum(1 for i, x in enumerate(t) if i == 0 or x - t[i - 1] > 1)
def rule(r):
    seen = [(float(a), float(b or 99)) for a, b in (x.split(":") for x in r["seen"].split())]; empty = [float(x) for x in r["empty"].split()]
    if not seen: return "no measurements"
    days = [a for a, _ in seen]; best = min(seen, key=lambda x: x[1])[0]
    if max(days) - min(days) > 400: return "more than 400 days"
    if spells([x for x in empty if x < min(days) - 1]) < 3: return "too few looks before"
    if spells([x for x in empty if x > max(days) + 1]) < 3: return "too few looks after"
    return "then" if float(r["comparison_first_mjd"]) - 120 <= best <= float(r["comparison_last_mjd"]) + 60 else "other time"
listed = {r["gaia_dr4_source_id"]: r.get("what_gaia_saw", "then") for r in lights + others}; again = read("gaia-days-298.csv") + read("gaia-days-other.csv")
print("  the same answer as in the tables:", sum(rule(r) == listed[r["gaia_dr4_source_id"]] for r in again), "of", len(again))
def away(r):
    """days from the photos of the comparison picture to the nearest sighting"""
    a, b = float(r["comparison_first_mjd"]), float(r["comparison_last_mjd"]); return min(max(a - t, t - b, 0) for t in (float(x.split(":")[0]) for x in r["seen"].split()))
for t, R in ((f"the {len(new)}", new), ("the reported ones", [r for r in others if r["group"] == "reported" and r["what_gaia_saw"] == "then"])):
    n = {r["gaia_dr4_source_id"] for r in R}; d = [away(r) for r in again if r["gaia_dr4_source_id"] in n]; print(f"  {t}: no sighting between first and last photo at", sum(x > 0 for x in d), "of", len(d), f"| farthest {int(max(d))} days")

print("\nTHE SEARCHES COMPARED: what Gaia saw at the places of Lang and of Wasserbaech where it lists a source")
for who, column, grades in (("Lang", "lang_grade", ("list", "less certain", "filed as stars")), ("Wasserbaech", "wasserbaech_grade", ("clear", "weaker", "known"))):
    for g in grades:
        k = sum(r[column] == g for r in lights); print(f"  {who}, {g}:", share(k, k + sum(r[column] == g for r in others)), "at the right time")

print("\nPHOTOS OF A THIRD TELESCOPE (third-telescope-74.csv, third-telescope-tests.csv)")
there = lambda R: [r for r in R if photo.get(r["ztf_name"], {}).get("answer") == "seen"]; asked = lambda R: [r for r in R if r["ztf_name"] in photo]
word_of = lambda r: kind[r["ztf_name"]]["word"]
for t, R in [("all", lights), ("in none of the lists asked", new), ("in another list", [r for r in lights if r not in new]), ("one day with Gaia", [r for r in lights if r["gaia_days_seen"] == "1"]), ("one day with Gaia, in none of the lists", [r for r in new if r["gaia_days_seen"] == "1"]), ("a single look, in none of the lists", [r for r in new if r["gaia_looks_seen"] == "1"])] + [(w, [r for r in lights if word_of(r) == w]) for w in dict.fromkeys(r["word"] for r in kinds)] + [("the twelve", [r for r in new if word_of(r) == "probably an exploding star"])]:
    print(f"  {t}: {len(R)} lights, {len(asked(R))} with a photo, {len(there(R))} seen, {len(asked(R)) - len(there(R))} can't tell")
print("  the twelve:", {r["ztf_name"]: photo.get(r["ztf_name"], {}).get("answer", "no photo") for r in new if word_of(r) == "probably an exploding star"})
num = lambda r, *k: [float(r[x]) for x in k if r[x]]
on = [r for r in photos if r["answer"] == "seen"]; off = [r for r in photos if r["answer"] != "seen"]; far_off = sorted(float(r["arcsec_from_gaia"]) for r in on); known = [r for r in tests if r["what"].startswith("known")]; bare = [r for r in tests if r["what"].startswith("empty")]
print(f"  arcseconds from Gaia's place: middle {far_off[len(far_off) // 2]:.2f}, largest {far_off[-1]:.2f} | weakest {min(min(num(r, 'times_noise_1', 'times_noise_2')) for r in on)} times the noise | other years: highest {max(float(r['other_years_times_noise']) for r in on)}")
best = [max(num(r, "times_noise_1", "times_noise_2"), default=None) for r in off]
print("  can't tell:", len(off), "| 5 or more against one photo", sum(x is not None and x >= 5 for x in best), "| 3 to 5", sum(x is not None and 3 <= x < 5 for x in best), "| below 3", sum(x is not None and x < 3 for x in best), "| not measured", sum(x is None for x in best))
for t, R in (("our lights", photos), ("known exploding stars", known)):
    both = [r for r in R if len(num(r, "times_noise_1", "times_noise_2")) == 2]
    print(f"  {t}: seen", share(sum(r["answer"] == "seen" for r in R), len(R)), "| measured against both photos:", share(sum(r["answer"] == "seen" for r in both), len(both)))
    for m in (1, 1.5, 2):
        D = [r for r in R if r["deeper_than_gaia_mag"] and float(r["deeper_than_gaia_mag"]) >= m]; print(f"     photo reaches at least {m} magnitudes fainter than Gaia's brightest look: seen {sum(r['answer'] == 'seen' for r in D)} of {len(D)} | not seen:", {r.get("ztf_name") or r["name"]: num(r, "times_noise_1", "times_noise_2") for r in D if r["answer"] != "seen"})
top = {r["ztf_name"]: float(r["gaia_brightest_mag"]) for r in lights}; mid = lambda x: (sorted(x)[(len(x) - 1) // 2] + sorted(x)[len(x) // 2]) / 2; print(f"  Gaia's brightest look, middle: our {len(photos)} {mid([top[r['ztf_name']] for r in photos]):.2f}, known exploding stars {mid([float(r['gaia_brightest_mag']) for r in known]):.2f}")
deep = lambda R, a, b: [r["answer"] == "seen" for r in R if len(num(r, "times_noise_1", "times_noise_2")) == 2 and a <= float(r["deeper_than_gaia_mag"]) < b]
depths = [(deep(photos, *b), deep(known, *b)) for b in ((-9, 1), (1, 2), (2, 99))]; ways = {0: 1.0}
for o, k in depths:      # how often chance alone gives so few of ours, if the answers are dealt out by lot among photos of like depth
    n, s, m = len(o) + len(k), sum(o) + sum(k), len(o); more = Counter()
    for a, p in ways.items():
        for x in range(max(0, s - len(k)), min(s, m) + 1): more[a + x] += p * math.comb(s, x) * math.comb(n - s, m - x) / math.comb(n, m)
    ways = more
got = sum(sum(o) for o, k in depths); print("  at like depth (reaching less than 1, 1 to 2, 2 or more magnitudes fainter), measured against both photos: ours", [f"{sum(o)} of {len(o)}" for o, k in depths], "| known", [f"{sum(k)} of {len(k)}" for o, k in depths], f"| expected of ours {sum(len(o) * sum(k) / len(k) for o, k in depths):.0f} of {sum(len(o) for o, k in depths)}, seen {got}; chance alone gives so few in {100 * sum(p for a, p in ways.items() if a <= got):.0f} of 100 cases")
print(f"  empty places: {len(bare)}, decided {sum(bool(r['answer'] in ('seen', 'nothing seen')) for r in bare)}, seen", sum(r["answer"] == "seen" for r in bare), "| with only the photos of other years:", sum("two other years" in r["kind"] and r["answer"] != "can't tell" for r in bare))
k = [r for r in on if r["magnitude_second_measurement"]]; gap = sorted(float(r["magnitude_second_measurement"]) - float(r["magnitude"]) for r in k)
print(f"  second measurement: a light in {len(k)} of {len(on)}, within 0.3 magnitudes {sum(abs(x) <= .3 for x in gap)}, farther {sum(abs(x) > .3 for x in gap)}, of these brighter {sum(x < -.3 for x in gap)}, by up to {-gap[0]:.2f}")
from datetime import date
apart = [abs((date.fromisoformat(r["other_year_1"]) - date.fromisoformat(r["other_year_2"])).days) for r in on]; print("  the two photos of other years less than 60 days apart:", sum(x < 60 for x in apart), "| less than 100:", sum(x < 100 for x in apart))
days = {r["gaia_dr4_source_id"]: r for r in again}; quiet = []
for r in there(lights):
    d = days[r["gaia_dr4_source_id"]]; s = [float(x.split(":")[0]) for x in d["seen"].split()]; quiet.append(spells([x for x in map(float, d["empty"].split()) if x < min(s) - 100 or x > max(s) + 100]))
print("  days on which Gaia looked at the", len(quiet), "places more than 100 days from the light and listed nothing:", sum(quiet), "| middle", sorted(quiet)[len(quiet) // 2])
v = kind["ZTF18acvwayv"]; M = float(v["true_brightness"]) - float(v["light_mag"]) + float(photo["ZTF18acvwayv"]["magnitude"]); print(f"  ZTF18acvwayv on the photo: absolute {M:.1f}, {10 ** ((4.65 - M) / 2.5) / 1e6:.0f} million Suns; before, {10 ** ((4.65 - float(v['true_brightness'])) / 2.5) / 1e6:.0f}")

print("\nHOW MANY STOOD IN NO OLDER LIST, among lights that Gaia saw at the right time")
reported = [r for r in others if r["group"] == "reported" and r["what_gaia_saw"] == "then"]
BINS = (("19 or brighter", 0, 19.0001), ("19 to 20", 19.0001, 20), ("fainter than 20", 20, 99), ("all", 0, 99))
def rows(column, full=True, unlisted=lambda r: r["listed_in"] == NONE):
    for t, a, b in BINS:
        box = lambda R: [r for r in R if a <= float(r[column]) < b]
        L, R = box(lights), box(reported); n = len(L) + len(R); before = len(R) + sum("variable" in r["listed_in"] or "Myers" in r["listed_in"] for r in L); none = sum(map(unlisted, L))
        print(f"  {t}: {n} lights, {len(L)} of the {len(lights)} and {len(R)} of the {len(reported)} reported ones | in a list before December 2026 {before} | first listed in December 2026 {n - before - none} | in none {none}")
        if not full: continue
        print("     in no list before December 2026:", share(n - before, n), "| in none of the lists asked:", share(none, n))
        p = len(box(older)); print("     the way the plan counts:", share(p, p + len(R)))
print(" by the light missing in ZTF's later pictures (missing_mag):"); rows("missing_mag")
print(" the same before we knew Lang's list:"); rows("missing_mag", False, lambda r: r in first)
print(" the wrong table before the first correction of 29 December 2026, by ZTF's star list (comparison_mag):"); rows("comparison_mag", False, lambda r: r in first)
def middle(x): x = sorted(x); n = len(x); return (x[(n - 1) // 2] + x[n // 2]) / 2
print(" how much fainter the missing light is than the listed one, in magnitudes:")
for t, a, b in (("no galaxy within 10 arcseconds", 99, 100), ("a galaxy within 2", 0, 2), ("at 2 to 4", 2, 4), ("at 4 to 10", 4, 99), ("all", 0, 100)):
    x = [float(r["missing_mag"]) - float(r["comparison_mag"]) for r in lights if a <= float(r["galaxy_arcsec"] or 99) < b]; print(f"  {t}: {len(x)} lights, middle {middle(x):.2f}, from {min(x):.2f} to {max(x):.2f}, more than 0.5 at {sum(v > .5 for v in x)}")

print("\nGALAXIES WITHIN 10 ARCSECONDS")
rng = random.Random(5); draw = lambda x: sum(rng.choices(x, k=len(x))) / len(x)
def sides(R): return [int(r[s] == "galaxy") for r in R for s in ("beside_north", "beside_east") if r[s] in ("galaxy", "none")]
K = [r for r in controls if r["used_for"].startswith("galaxies")]; k, km = [int(bool(r["galaxy_arcsec"])) for r in K], sides(K)
print("  known supernovae:", share(sum(k), len(k)), "| places 1 arcminute beside them:", share(sum(km), len(km)))
for t, R in ((f"the {len(older)}", older), (f"the {len(first)} before we knew Lang's list", first), (f"the {len(new)}", new)):
    h, m = [int(bool(r["galaxy_arcsec"])) for r in R], sides(R); ds, qs = [], []
    for _ in range(10000):
        d = draw(h) - draw(m); ds.append(d); qs.append(d / (draw(k) - draw(km)))
    ds.sort(); qs.sort(); d = sum(h) / len(h) - sum(m) / len(m)
    print(f"  {t}:", share(sum(h), len(h)), "| 1 arcminute beside them:", share(sum(m), len(m)))
    print(f"     difference {100 * d:.0f} in 100 ({100 * ds[250]:.0f} to {100 * ds[9749]:.0f}) | share that stands beside galaxies as known supernovae do: {100 * d / (sum(k) / len(k) - sum(km) / len(km)):.0f} in 100 ({100 * qs[250]:.0f} to {100 * qs[9749]:.0f}); the ends come from a lottery and can differ by a point")

print("\nWHAT WERE THEY? (kinds-298.csv)")
WORDS = ("probably an exploding star", "probably in that galaxy, distance unknown", "in that galaxy, but faint", "can't tell")
CHANCE = {WORDS[0]: 5, WORDS[1]: 24, WORDS[2]: 1}      # places with nothing, beside the lights, that get the same word: so many of 2,644
word = lambda r: kind[r["ztf_name"]]["word"]
for w in WORDS:
    a, b = sum(word(r) == w for r in new), sum(word(r) == w for r in lights)
    print(f"  {w}: {a} in none of the lists asked, {b - a} in another, {b} of all", f"| expected wrong by chance {CHANCE[w] / 2644 * len(lights):.1f}" if w in CHANCE else "")
def way(z, steps=2000):
    """millions of years that the light traveled, and light-years on the sky for one arcsecond (flat universe, H0 = 70, matter 0.3)"""
    e = [(1 + x, math.sqrt(0.3 * (1 + x) ** 3 + 0.7)) for x in ((i + 0.5) * z / steps for i in range(steps))]
    far = 299792.458 / 70 * math.fsum(1 / b for a, b in e) * z / steps * 3.2616e6      # light-years
    return 977800 / 70 * math.fsum(1 / a / b for a, b in e) * z / steps, far / (1 + z) / 206265
two = lambda x: f"{float(f'{x:.1e}'):,.0f}"
suns = lambda k: 10 ** ((4.65 - float(k["true_brightness"])) / 2.5) / 1e6
twelve = [r for r in new if word(r) == WORDS[0]]
for t, R in (("the twelve", twelve), ("in Lang's tables and in no other list", [r for r in lights if only_lang(r) and word(r) == WORDS[0]]), ("faint", [r for r in new if word(r) == WORDS[2]])):
    print(f"  {t}:")
    for r in sorted(R, key=lambda r: float(kind[r["ztf_name"]]["chance_number"])):
        k = kind[r["ztf_name"]]; years, one_arcsec = way(float(k["redshift"]))
        print(f"     {r['ztf_name']} {r['name_there']}: light travels {round(years, -1):,.0f} million years | {two(suns(k))} million Suns | {round(one_arcsec * float(k['arcsec_from_galaxy']), -3):,.0f} light-years from the middle | days with Gaia {r['gaia_days_seen']} | {r['caution']} | chance number {k['chance_number']}")
print("  of the twelve: one day with Gaia", one(twelve), "| a single look", sum("one look only" in r["caution"] for r in twelve))
peak = min((a for a in brighter if a["ztf_name"] == "ZTF18adofatc"), key=lambda a: float(a["magnitude"])); k = kind["ZTF18adofatc"]; M = float(k["true_brightness"]) - float(k["light_mag"]) + float(peak["magnitude"])
print(f"  ZTF18adofatc in ZTF's alerts, as {peak['name_of_the_alert']}: magnitude {peak['magnitude']} on {peak['day']}, absolute {M:.1f}, {two(suns({'true_brightness': M}))} million Suns")
far = [kind[r["ztf_name"]] for r in new if word(r) == WORDS[1]]
print("  of the", len(far), "without a distance: galaxy brighter than magnitude 18.6 at", sum(float(k["galaxy_i_mag"]) < 18.6 for k in far), "| second measurement:", dict(Counter(k["second_measurement"] for k in far)))
ours = [r for r in second if r["our_word"] in WORDS[:3]]; doubt = [r for r in second if r["our_word"] == WORDS[3]]; empty = [r for r in second if r["what_it_is"].startswith("place")]
seen = lambda R: [r for r in R if r["second_word"] != "not covered"]
tied = lambda R: sum(r["second_word"].startswith("galaxy") for r in R)
print(f"  second measurement: {len(second)} places, not covered {len(second) - len(seen(second))} | with a word {tied(seen(ours))} of {len(seen(ours))} (of {len(ours)}) tied to a galaxy | can't tell {tied(seen(doubt))} of {len(seen(doubt))} | empty places {tied(seen(empty))} of {len(seen(empty))}")
both = [r for r in ours if r["our_redshift"] and r["second_redshift"]]
star = [r for r in seen(ours) if r["our_word"] == WORDS[0]]
print("     same redshift within 0.003:", sum(abs(float(r["our_redshift"]) - float(r["second_redshift"])) <= 0.003 for r in both), "of", len(both), "| probably an exploding star, found so, too:", sum(r["second_word"] == "galaxy, distance known" and -21 <= float(r["second_absolute_mag"]) <= -15.5 for r in star), "of", len(star))

print("\nTESTS OF THE RULE")
for t in ("rule on known supernovae", "rule on restless stars"):
    R = [r for r in controls if r["used_for"] == t]; print(f"  {t}:", sum(r["what_gaia_saw"] == "then" for r in R), "of", len(R), "at the right time |", dict(Counter(r["what_gaia_saw"] for r in R)))
print("  could the time fit by accident?")
for t, T, X in (("the 298", lights, [r for r in others if r["group"] == "not reported"]), ("the reported ones", reported, [r for r in others if r["group"] == "reported"])):
    T = [r for r in T if r["time_says_less"] == "no"]; X = [r for r in X if r["what_gaia_saw"] == "other time" and r["time_says_less"] == "no"]
    c = [float(r["share_of_days_in_window"]) for r in T + X]; mean = sum(x / (1 - x) for x in c) / len(c)
    low, high = 0.0, 100.0      # upper end of the range for the count of lights at another time (Poisson)
    for _ in range(60):
        m = (low + high) / 2
        if math.exp(-m) * math.fsum(m ** i / math.factorial(i) for i in range(len(X) + 1)) > 0.025: low = m
        else: high = m
    print(f"     {t}: {len(T)} at the right time, {len(X)} at another time (those where the time says less left out): at most {low * mean:.1f} accidents; the mark was a tenth, {len(T) / 10:.1f}")
print("  look without names:")
for t in dict.fromkeys(r["was"] for r in sorted(look, key=lambda r: r["was"])):
    R = [r for r in look if r["was"] == t]; print(f"     {t}:", dict(Counter(r["answer"] for r in R)), "| brightest day agrees:", sum(r["brightest_day_agrees"] == "yes" for r in R))
