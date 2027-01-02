"""Declination signs just south of the celestial equator in VizieR III/21, II/169, III/148A (appendix 2) and III/42.
rows.csv: every row of the catalogue files within 2 deg of the equator whose star number SIMBAD resolves. ra, dec, star_ra, star_dec, hd_ra and hd_dec
(degrees) are in the catalogue's own equinox (III/21, III/148A B1950; II/169, III/42 B1900), the *2000 columns in J2000. star_* is SIMBAD, hd_* the
Henry Draper Catalogue, ext1983_* the 1983 edition of Kennedy's list (III/78). dec is read from the byte each ReadMe calls the declination sign.
raw00.csv: every row of the 00 degree zone with the characters that carry the sign. Python standard library, offline."""
import collections, csv, math, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
NAMES = ("III/21", "II/169", "III/148A", "III/42")
TOL = {"III/21": 3.0, "II/169": 3.0, "III/148A": 3.0, "III/42": 3.7}  # arcmin


def load(name):
    return list(csv.DictReader(open(os.path.join(HERE, name), encoding="utf-8")))


def sep(a, b, c, d):
    return 60 * math.hypot(((a - c + 180) % 360 - 180) * math.cos(math.radians((b + d) / 2)), b - d)


def num(s):
    return float(s) if s else None


rows = load("rows.csv")
for r in rows:
    t = r["t"] = TOL[r["catalogue"]]
    old = [float(r[k]) for k in ("ra", "dec", "star_ra", "star_dec")]
    new = [float(r[k]) for k in ("ra2000", "dec2000", "star_ra2000", "star_dec2000")]
    r["far"] = sep(*old) > 2 * t
    r["strip"] = abs(old[1]) < 1
    r["own"] = r["far"] and sep(old[0], -old[1], old[2], old[3]) <= t
    r["j"] = r["far"] and sep(new[0], -new[1], new[2], new[3]) <= t
    # III/21, II/169 and III/148A are tested in their own equinox only, III/42 in both, separately
    r["rev"] = r["j"] if r["catalogue"] == "III/42" else r["own"]
    r["shift_own"], r["shift_own2"] = (r["far"] and sep(old[0], -old[1] + s, old[2], old[3]) <= t for s in (1 / 6, -1 / 6))
    r["shift_j"], r["shift_j2"] = (r["far"] and sep(new[0], -new[1] + s, new[2], new[3]) <= t for s in (1 / 6, -1 / 6))
    r["south"], r["south2000"] = old[3] < 0, new[3] < 0


def magfit(r, v):
    return abs(float(r["mag"]) - v) < (1.0 if r["mag_kind"] == "photographic" else 0.5)


def support(rev):
    m = [r for r in rev if r["mag"] and r["simbad_mag"]]
    vs = [float(r["simbad_mag"]) for r in m]
    good, total = sum(magfit(r, v) for r, v in zip(m, vs)), 0
    for _ in range(500):
        random.shuffle(vs)
        total += sum(magfit(r, v) for r, v in zip(m, vs))
    print("  magnitude agrees in %d of %d; shuffled mean %.0f" % (good, len(m), total / 500))
    h = [r for r in rev if r["hd_dec"]]
    print("  in the Henry Draper Catalogue %d, its position south of the equator %d, within 4 arcmin of SIMBAD's %d" %
          (len(h), sum(float(r["hd_dec"]) < 0 for r in h), sum(sep(float(r["hd_ra"]), float(r["hd_dec"]), float(r["star_ra"]), float(r["star_dec"])) < 4 for r in h)))
    g = [r for r in rev if r["glat_listed"] and abs(float(r["glat_of_listed_position"]) - float(r["glat_of_star"])) > (0.15 if r["catalogue"] == "III/21" else 0.5)]
    if g:
        near = sum(abs(float(r["glat_listed"]) - float(r["glat_of_star"])) < abs(float(r["glat_listed"]) - float(r["glat_of_listed_position"])) for r in g)
        print("  the row's own galactic latitude fits the star in %d of %d rows where the two differ enough" % (near, len(g)))


random.seed(1)
for c in NAMES:
    R = [r for r in rows if r["catalogue"] == c]
    s, k = [r for r in R if r["strip"]], [r for r in R if not r["strip"]]
    rev = [r for r in R if r["rev"]]
    print("\n%s: %d rows compared; reversed %d, stars %d" % (c, len(R), len(rev), len({r["simbad_name"] for r in rev})))
    print("  within 1 deg %d of %d, 1 to 2 deg %d of %d" % (sum(r["rev"] for r in s), len(s), sum(r["rev"] for r in k), len(k)))
    print("  reversed rows with the star south in the catalogue's equinox %d, in J2000 %d; listed north in J2000 %d" %
          (sum(r["south"] for r in rev), sum(r["south2000"] for r in rev), sum(float(r["dec2000"]) > 0 for r in rev)))
    frame = ("own equinox", "shift_own", "shift_own2") if c != "III/42" else ("J2000", "shift_j", "shift_j2")
    print("  rows that fit a flip moved 10 arcmin north %d, south %d (%s)" % (sum(r[frame[1]] for r in R), sum(r[frame[2]] for r in R), frame[0]))
    print("  far from the star for another reason: %d" % sum(r["far"] and not r["rev"] for r in R))
    support(rev)
    if c != "III/42":
        q = [r for r in s if float(r["star_dec"]) < -0.05]
        print("  northern stars listed south within 1 deg: %d" % sum(not r["south"] and float(r["dec"]) < 0 for r in s))
        print("  stars more than 3 arcmin south of the equator: %d, listed south %d" % (len(q), sum(float(r["dec"]) < 0 for r in q)))

print("\nIII/42 in detail")
q = [r for r in rows if r["catalogue"] == "III/42"]
print("  flip fits in B1900 %d (all within the J2000 set: %s)" % (sum(r["own"] for r in q), all(r["j"] for r in q if r["own"])))
z = collections.defaultdict(lambda: [0, 0])
for r in q:
    d = float(r["star_dec2000"])
    if abs(d) < 2:
        key = (r["part"], "south" if d < 0 else "north", int(abs(d)))
        z[key][0] += 1
        z[key][1] += r["rev"]
for key in sorted(z):
    print("  source %s, star %s of the equator, zone %02d (J2000): reversed %d of %d" % (key + (z[key][1], z[key][0])))
e = [r for r in q if r["rev"] and r["ext1983_dec2000"]]
d = [[sep(float(r["ra2000"]), f * float(r["dec2000"]), float(r["ext1983_ra2000"]), float(r["ext1983_dec2000"])) for f in (1, -1)] for r in e]
print("  reversed rows of source K found in the 1983 edition near the equator %d: same place %d, mirrored place %d" %
      (len(e), sum(a <= 3.7 for a, b in d), sum(b <= 3.7 for a, b in d)))
print("  rows where a 10 arcmin shift in B1900 also fits: %d" % sum(r["shift_own"] for r in q), "; moved the other way: %d" % sum(r["shift_own2"] for r in q))
for r in q:
    if r["shift_own"]:
        print("    row %s %s, star %.1f arcmin, listed %.1f (J2000); fits the J2000 flip: %s" % (r["row"], r["listed_name"], 60 * float(r["star_dec2000"]), 60 * float(r["dec2000"]), r["j"]))

raw = load("raw00.csv")
g = [r for r in raw if r["catalogue"] == "III/21"]
print("\nIII/21 file, 00 degree rows %d: minus in byte 25 only %d, blank in both %d" %
      (len(g), sum(not r["sign_byte"] and r["second_byte"] == "-" for r in g), sum(not r["sign_byte"] and not r["second_byte"] for r in g)))
s = [r for r in rows if r["catalogue"] == "III/21" and r["strip"]]
print("  compared rows with the minus in byte 25: %d, star south %d; without: %d, star south %d" %
      (sum(r["second_sign"] == "-" for r in s), sum(r["second_sign"] == "-" and r["south"] for r in s), sum(r["second_sign"] != "-" for r in s), sum(r["second_sign"] != "-" and r["south"] for r in s)))
minus = {r["number"]: r["second_byte"] == "-" for r in g}
a = [r for r in raw if r["catalogue"] == "III/148A"]
print("III/148A appendix 2 file, 00 degree rows %d, with no sign %d, minus in III/21 under the same number %d" %
      (len(a), sum(not r["sign_byte"] for r in a), sum(bool(minus.get(r["number"])) for r in a)))
p = [r for r in raw if r["catalogue"] == "II/169"]
print("II/169 file, 00 degree rows %d: plus %d, minus %d; plus with a BD number of zone -00 %d" %
      (len(p), sum(r["sign_byte"] == "+" for r in p), sum(r["sign_byte"] == "-" for r in p), sum(r["sign_byte"] == "+" and r["dm"].startswith("-00") for r in p)))

three = [r for r in rows if r["rev"] and r["catalogue"] != "III/42"]
print("\nIII/21, II/169 and III/148A: rows %d, stars %d" % (len(three), len({r["simbad_name"] for r in three})))
both = [r for r in rows if r["rev"]]
print("with III/42: rows %d, stars %d" % (len(both), len({r["simbad_name"] for r in both})))
with open(os.path.join(HERE, "chart.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["catalogue", "star", "listed_dec_arcmin", "simbad_dec_arcmin", "group"])
    for r in rows:
        if r["catalogue"] != "III/42" and r["strip"] and (r["rev"] or not r["far"]):
            w.writerow([r["catalogue"], r["simbad_name"], "%.0f" % (60 * float(r["dec"])), "%.1f" % (60 * float(r["star_dec"])), "sign reversed" if r["rev"] else "agrees"])
