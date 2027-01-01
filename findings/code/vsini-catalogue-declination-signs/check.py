"""All rows of VizieR III/244 listed 5 arcmin to 1 deg from the equator, against SIMBAD positions of the named stars,
and the same for the HD-named rows of the older edition III/226. Stdlib, offline."""
import csv, math, os, random

HERE = os.path.dirname(os.path.abspath(__file__))

def sex(s, hours=False):
    v = [float(x) for x in s.split()] + [0.0, 0.0]
    sign = -1 if s.strip().startswith("-") else 1
    return sign * (abs(v[0]) + v[1] / 60 + v[2] / 3600) * (15 if hours else 1)


def arcmin(ra1, de1, ra2, de2):
    a, b, c, d = map(math.radians, (ra1, de1, ra2, de2))
    h = math.sin((b - d) / 2) ** 2 + math.cos(b) * math.cos(d) * math.sin((a - c) / 2) ** 2
    return 60 * math.degrees(2 * math.asin(math.sqrt(h)))


def load(name):
    out = []
    for r in csv.DictReader(open(os.path.join(HERE, name), encoding="utf-8")):
        if not r["ra_simbad_deg"]:
            continue  # name not resolved by SIMBAD
        ra, de = sex(r["ra_listed"], True), sex(r["dec_listed"])
        sra, sde = float(r["ra_simbad_deg"]), float(r["dec_simbad_deg"])
        r["as_listed"] = arcmin(ra, de, sra, sde)
        r["flipped"] = arcmin(ra, -de, sra, sde)
        r["wrong"] = r["as_listed"] > 10 and r["flipped"] < 2
        r["right"] = r["as_listed"] < 2
        r["listed_arcmin"], r["true_arcmin"] = 60 * de, 60 * sde
        out.append(r)
    return out


total = sum(1 for _ in csv.DictReader(open(os.path.join(HERE, "rows.csv"), encoding="utf-8")))
out = load("rows.csv")
print("rows in the strip", total, "with a SIMBAD position", len(out))
wrong = [r for r in out if r["wrong"]]
right = [r for r in out if r["right"]]
fit = [r for r in wrong if r["vmag_listed"] and r["v_simbad"] and abs(float(r["vmag_listed"]) - float(r["v_simbad"])) < 0.5]
print("rows", len(out), "sign reversed", len(wrong), "as SIMBAD", len(right), "neither", len(out) - len(wrong) - len(right))
print("share reversed %.1f%%" % (100 * len(wrong) / len(out)))
stars = {r["star"] for r in wrong}
both = stars & {r["star"] for r in right}
print("stars with a reversed row", len(stars), "of", len({r["star"] for r in out}), "; stars listed with both signs", len(both))
hdw = [r for r in wrong if r["star"].startswith("HD ")]
print("HD-named rows", sum(r["star"].startswith("HD ") for r in out), "reversed", len(hdw))
print("reversed rows with V within 0.5 mag", len(fit))
south_listed_north = sum(r["true_arcmin"] < 0 for r in wrong)
south_right = sum(r["true_arcmin"] < 0 for r in right)
print("southern stars' rows: reversed", south_listed_north, "right", south_right)
print("northern stars' rows: reversed", len(wrong) - south_listed_north, "right", len(right) - south_right)
print("median separation of reversed rows: %.0f arcmin" % sorted(r["as_listed"] for r in wrong)[len(wrong) // 2])
random.seed(1)
shuffled, counts = [r["v_simbad"] for r in wrong], []
for _ in range(500):
    random.shuffle(shuffled)
    counts.append(sum(bool(v) and bool(r["vmag_listed"]) and abs(float(r["vmag_listed"]) - float(v)) < 0.5 for r, v in zip(wrong, shuffled)))
print("control, V magnitudes shuffled among reversed rows: mean %.0f within 0.5 mag (500 shuffles)" % (sum(counts) / 500))

old = load("rows_2000.csv")
old_wrong, old_right = {r["star"] for r in old if r["wrong"]}, {r["star"] for r in old if r["right"]}
print("older edition III/226: HD-named rows", len(old), "reversed", sum(r["wrong"] for r in old), "right", sum(r["right"] for r in old))
print("reversed stars that the older edition also lists:", len(stars & (old_wrong | old_right)), "; always right there:", len((stars & old_right) - old_wrong))

seen = set()
with open(os.path.join(HERE, "chart.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["star", "listed_dec_arcmin", "simbad_dec_arcmin", "group"])
    for r in out:
        if (r["star"], r["dec_listed"]) in seen:
            continue  # one point per star and listed declination
        seen.add((r["star"], r["dec_listed"]))
        w.writerow([r["star"], round(r["listed_arcmin"], 1), round(r["true_arcmin"], 2), "sign reversed" if r["wrong"] else "sign agrees" if r["right"] else "other"])
for r in old:
    if not r["wrong"] and not r["right"]:
        print("older edition, neither:", r["star"], r["ra_listed"], r["dec_listed"], "%.1f %.1f arcmin" % (r["as_listed"], r["flipped"]))
assert len(wrong) >= 15
