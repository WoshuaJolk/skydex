"""Counts the numbers of this follow-up again from the tables beside it. Plain Python, no network, a second or two.

python3 check.py   compares every number with the text; ends with an error if one differs
"""
import csv, json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
wrong = 0


def say(what, value, text):
    """text: the number as the page or the README gives it, as a string; compared with as many digits as it has"""
    global wrong
    digits = len(text.split(".")[1]) if "." in text else 0
    got = f"{value:.{digits}f}"
    good = float(got) == float(text)
    wrong += not good
    print(f"  {what}: {got}", "as in the text" if good else f"TEXT SAYS {text}")


def yes(what, good):
    global wrong
    wrong += not good
    print(f"  {what}:", "yes, as in the text" if good else "NO, BUT THE TEXT SAYS SO")


def table(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


def words(name):
    with open(os.path.join(HERE, name)) as f:
        return f.read()


magnitude = lambda njy: 31.4 - 2.5 * math.log10(njy)      # nJy to AB magnitudes
light = lambda mag: 10 ** ((31.4 - mag) / 2.5)

print("The dot of December")
D = {(r["picture"], r["filter"]): {k: float(v) for k, v in r.items() if k not in ("picture", "filter")} for r in table("dot.csv")}
OLD, NOV2, NOV, DEC = [D[k] for k in (("January 2024", "F200W"), ("29 November 2025", "F200W"), ("29 November 2025", "F210M"), ("3 December 2026", "F210M"))]
log = words("dot.txt")
for r, name, row in ((OLD, "January 2024, F200W", "5 2 27 2"), (NOV2, "November 2025, F200W", "3 2 19 2"), (NOV, "November 2025, F210M", "3 5 47 5"), (DEC, "December 2026, F210M", "16 3 49 3")):
    for key, text in zip(("explosion_nJy", "explosion_error", "dot_nJy", "dot_error"), row.split()):
        say(f"{name}, {key}", r[key], text)
for key, r in ((("f200w", "2024-01"), OLD), (("f200w", "2025-11"), NOV2), (("f210m", "2025-11"), NOV), (("f210m", "2026-12"), DEC)):
    m = re.search(r"\('%s', '%s'\) covered [\d.]+ \| explosion (\S+) \+- (\S+) nJy \| older dot (\S+) \+- (\S+)" % key, log)
    yes(f"dot.csv has what light.py printed for {key[0].upper()} {key[1]}", [float(v) for v in m.groups()] == [r[k] for k in ("explosion_nJy", "explosion_error", "dot_nJy", "dot_error")])
far = [math.hypot(r[a + "west_arcsec"], r[a + "north_arcsec"]) for r in D.values() for a in ("", "second_")]
say("dot, nearest to the explosion (arcseconds)", min(far), "0.10")
say("dot, farthest from the explosion", max(far), "0.12")
yes("always to the northwest", all(r[a + b] > 0 for r in D.values() for a in ("", "second_") for b in ("west_arcsec", "north_arcsec")))
yes("the two programs agree within the errors", all(abs(r[k] - r["second_" + k]) <= math.hypot(r[e], r["second_" + e]) for r in D.values() for k, e in (("explosion_nJy", "explosion_error"), ("dot_nJy", "dot_error"))))
say("dot, F210M against F200W (times)", (NOV["dot_nJy"] + DEC["dot_nJy"]) / (OLD["dot_nJy"] + NOV2["dot_nJy"]), "2")
JAN = 61056.957                                              # middle of the F200W pictures of 16 January 2026
say("days from January to December 2026", DEC["day_mjd"] - JAN, "321")
say("weeks from November to January", (JAN - NOV["day_mjd"]) / 7, "7")
say("years from January 2024", (JAN - OLD["day_mjd"]) / 365.25, "2")
m = re.search(r"at the explosion: (\d+) \+- (\d+) nJy \((\d+) empty places\)", log)
left, places = float(m[1]), int(m[3])
say("December minus November at the explosion's place (nJy)", left, "13")
say("random places", places, "1014")
yes("none of them at 39 nJy or more", "at or above 39: 0 ;" in log)
say("27.41 magnitudes in nJy", light(27.41), "39")
say("so many errors above ours", (light(27.41) - left) / 7, "3.8")
limit = left + 2 * 7
say("limit (nJy)", limit, "27")
say("limit (magnitudes)", magnitude(limit), "27.8")

print("The explosion in January")
P = {r["filter"].split()[0]: r for r in table("brightness.csv")}
M, fainter = {}, []
for f, r in P.items():
    if f == "F090W":
        continue
    M[f] = magnitude(float(r["light_16_or_17_January_2026_minus_29_November_2025_nJy_in_0.16_arcsec"]) / float(r["share_of_a_star_in_the_circle"]))
    yes(f"{f}: {M[f]:.2f} from the light, {r['AB_magnitude']} in the table, the same within rounding", abs(M[f] - float(r["AB_magnitude"])) < 0.011)
    fainter.append(float(r["AB_magnitude"]) - float(r["AB_magnitude_on_the_page"]))
say("fainter than on the page, least", min(fainter), "0.04")
say("fainter than on the page, most", max(fainter), "0.21")
say("fade in magnitudes, at least", magnitude(limit) - M["F200W"], "2.7")

print("The hint at 3.0 micrometers")
L = {r["filter"]: {k: float(v) for k, v in r.items() if k not in ("filter", "day")} for r in table("leftover.csv")}
for f, row in (("F300M", "16.6 4.0 4.2 4.0"), ("F277W", "0.4 2.8 7.2 2.7"), ("F356W", "-0.7 3.0 7.4 2.9"), ("F300M minus the mean of F277W and F356W", "16.7 3.9 -3.1 3.7")):
    for key, text in zip(("explosion_nJy", "explosion_error", "older_dot_nJy", "older_dot_error"), row.split()):
        say(f"{f}, {key}", L[f][key], text)
H = L["F300M minus the mean of F277W and F356W"]
say("light left on the page (nJy)", H["explosion_nJy"], "17")
say("its error", H["explosion_error"], "4")
say("the same in magnitudes", magnitude(H["explosion_nJy"]), "28.3")
say("random places as high, in 100", 100 * H["places_as_high"] / H["random_places"], "1")

print("Lens models")
G = {}
for r in table("lens.csv"):
    G.setdefault(r["model"], []).append((int(r["images"]), float(r["times_brighter"])))
small = [v for k, w in G.items() if "small galaxies" in k for v in w]
for name, v, n, lo, hi in (("rebuilt", G["Furtak and others 2024, rebuilt from the printed tables"], 1, "3.0", "3.2"), ("fitted again", G["fitted again to 52 images"], 1, "4.0", "4.5"),
                           ("with small galaxies", small, 1, "2.8", "3.9"), ("glafic v3", G["RELICS, glafic v3"], 1, "5.0", "5.9"), ("lenstool v1", G["RELICS, lenstool v1"], 3, "15", "30")):
    yes(f"{name}: {n} image{'s' * (n > 1)}", all(a == n for a, _ in v))
    say(f"{name}: times brighter, least", min(b for _, b in v), lo)
    say(f"{name}: times brighter, most", max(b for _, b in v), hi)
first = [(1, float(v)) for v in re.findall(r"angle sign 1 turn 0 z \S+ \| west \S+ north \S+ times (\S+) delay \S+ years$", words("rebuilt.txt"), re.M)]
yes("lens.csv has the values of rebuilt.txt", first == G["Furtak and others 2024, rebuilt from the printed tables"])
every = [float(v) for v in re.findall(r"rebuilt, angle .* times (\S+) delay \S+ years$", words("rebuilt.txt"), re.M)]
say("other readings of the angles, least", min(every), "2.65")
say("other readings of the angles, most", max(every), "4.17")
S = json.loads(words("small.json"))
yes("lens.csv has the values of small.json", all([b for _, b in G[k]] == S[j]["mu"] and [a for a, _ in G[k]] == S[j]["images"] for k, j in (
    ("fitted again to 52 images", "none"), ("fitted again, 31 small galaxies with half the mass", "without spirals, half the mass"),
    ("fitted again, 31 small galaxies", "all, without the three spirals"), ("fitted again, 31 small galaxies with 1.5 times the mass", "without spirals, 1.5 times the mass"))))
log = words("models.txt")
three = [[tuple(float(v) for v in q) for q in re.findall(r"west (\S+) north (\S+) from the place, times (\S+), (\S+) years", l)] for l in log.splitlines() if re.match(r"lenstool z (2\.4|2\.9|3\.1) ", l)]
yes("lenstool v1 has three images at each redshift", [len(q) for q in three] == [3, 3, 3])
one = [re.search(r"z (\S+) (\d+) images: .* times (\S+),", l).groups() for l in log.splitlines() if re.match(r"glafic z (2\.4|2\.9|3\.1) ", l)]
yes("lens.csv has the values of models.txt", [(int(a), float(b)) for _, a, b in one] == G["RELICS, glafic v3"] and [q[1][2] for q in three] == [b for _, b in G["RELICS, lenstool v1"]])
say("partner to the west, least (arcseconds)", min(q[2][0] for q in three), "3")
say("partner to the west, most", max(q[2][0] for q in three), "6")
say("third image, years earlier, least", -max(q[0][3] for q in three), "386")
say("third image, years earlier, most", -min(q[0][3] for q in three), "439")
say("partner, weeks later, least", min(q[2][3] for q in three) * 365.25 / 7, "1")
say("partner, weeks later, most", max(q[2][3] for q in three) * 365.25 / 7, "7")
part = [abs(q[2][2] / q[1][2]) for q in three]
say("partner, brightness against the explosion, least", min(part), "0.8")
say("partner, brightness against the explosion, most", max(part), "0.9")
new = [(float(a), float(b)) for a, b in re.findall(r"at the explosion (\d+) nJy; highest in the box (\d+) nJy", words("partner.txt"))]
say("new light of January at the explosion, F200W (nJy)", new[0][0], "225")
for (_, b), text in zip(new, ("18", "14", "8")):
    say("highest where the partner should be (nJy)", b, text)
step = [float(v) for v in re.findall(r"until the place lies \((\S+),", log)]
say("second image if this much nearer, least (arcseconds)", min(step), "13")
say("second image if this much nearer, most", max(step), "16")
line = [abs(float(v)) for v in re.findall(r"^fitted z .*straight north at \[(\S+)\]", log, re.M)]
say("critical line north of the explosion, least", min(line), "23.5")
say("critical line north of the explosion, most", max(line), "25.9")
F = table("families.csv")
say("images with known distance", len(F), "52")
say("families", len({r["family"] for r in F}), "20")
c = math.cos(math.radians(-20.1358))                         # the tables count from the southern main galaxy
place = (-(90.035729 - 90.0340448) * 3600 * c, (-20.149158 + 20.1358) * 3600)
say("nearest of them (arcseconds)", min(math.hypot(float(r["west_arcsec"]) - place[0], float(r["north_arcsec"]) - place[1]) for r in F), "19")
say("the explosion from that galaxy (arcseconds)", math.hypot(*place), "48")

print("True brightness")
MICRO = {"F115W": 1.154, "F150W": 1.501, "F200W": 1.989, "F277W": 2.762, "F356W": 3.568, "F410M": 4.082, "F444W": 4.408}


def comoving(z, n=4000):
    """in megaparsec; flat universe, 70 km/s/Mpc, 0.3 matter"""
    return 299792.458 / 70 * sum(1 / math.sqrt(0.3 * (1 + (i + 0.5) * z / n) ** 3 + 0.7) for i in range(n)) * z / n


def true(z, at_source, times):
    x = math.log(at_source * (1 + z)); pts = sorted((math.log(MICRO[f]), M[f]) for f in M)
    seen = next(a + (b - a) * (x - p) / (q - p) for (p, a), (q, b) in zip(pts, pts[1:]) if p <= x <= q)
    return seen - 5 * math.log10(comoving(z) * (1 + z) * 1e5) + 2.5 * math.log10(1 + z) + 2.5 * math.log10(times)


for color, um, lo, hi in (("blue", 0.44, "-17.4", "-19.0"), ("green", 0.55, "-17.9", "-19.2")):
    say(f"{color} light, least", true(2.4, um, 6), lo)
    say(f"{color} light, most", true(3.1, um, 3), hi)

print("Kinds")
K = table("kinds.csv")
groups = {"without hydrogen": [r for r in K if r["kind"] in ("SN Ib", "SN Ic", "SN Ic-BL", "SN IIb")], "with hydrogen": [r for r in K if r["kind"] in ("SN II", "SN IIn")]}
fits = lambda rows, key: sum(r[key] == "yes" if r[key] in ("yes", "no") else r[key] != "" and float(r[key]) < 1 for r in rows)
for name, n, a, b, lo, hi in (("without hydrogen", "37", "14", "9", "9", "13"), ("with hydrogen", "29", "8", "0", "0", "1")):
    say(name, len(groups[name]), n)
    say(f"{name}, fit at any redshift", fits(groups[name], "first_count_misfit_any_redshift"), a)
    say(f"{name}, fit at 2.4 to 3.1", fits(groups[name], "first_count_misfit_redshift_2.4_to_3.1"), b)
    second = [fits(groups[name], f"second_count_{p}_in_range") for p in (5, 7, 8)]
    say(f"{name}, second count, least", min(second), lo)
    say(f"{name}, second count, most", max(second), hi)
say("hours of spectra planned", 22.15 + 22.19 + 11.79, "56")

print("\nEvery number is as in the text." if not wrong else f"\n{wrong} numbers differ from the text.")
sys.exit(bool(wrong))
