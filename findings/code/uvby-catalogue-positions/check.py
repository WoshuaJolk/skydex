"""Positions in VizieR II/215 (uvby-beta) against SIMBAD positions of the HD star named in the same row.
Positions of the Henry Draper Catalogue (III/135A, turned to B1950) are a second check. SIMBAD J2000 positions are turned back to B1950 (FK4) and compared with the row's own B1950 text. Stdlib, offline."""
import collections, csv, math, os, random

HERE = os.path.dirname(os.path.abspath(__file__))
M = ((0.9999256782, -0.0111820611, -0.0048579477),
     (0.0111820610, 0.9999374784, -0.0000271765),
     (0.0048579479, -0.0000271474, 0.9999881997))  # B1950 -> J2000


def b1950(ra, dec):
    a, d = math.radians(ra), math.radians(dec)
    v = (math.cos(d) * math.cos(a), math.cos(d) * math.sin(a), math.sin(d))
    w = [sum(M[i][j] * v[i] for i in range(3)) for j in range(3)]  # transpose: back to B1950
    return math.degrees(math.atan2(w[1], w[0])) % 360, math.degrees(math.asin(w[2] / math.sqrt(sum(x * x for x in w))))


def sex(s, hours=False):
    p = [abs(float(x)) for x in s.split()] + [0.0, 0.0]
    return (-1 if s.strip().startswith("-") else 1) * (p[0] + p[1] / 60 + p[2] / 3600) * (15 if hours else 1)


def arcmin(a1, d1, a2, d2):
    a, b, c, d = map(math.radians, (a1, d1, a2, d2))
    h = math.sin((b - d) / 2) ** 2 + math.cos(b) * math.cos(d) * math.sin((a - c) / 2) ** 2
    return 60 * math.degrees(2 * math.asin(min(1.0, math.sqrt(h))))


def same_v(r):
    return has_v(r) and abs(float(r["vmag_listed"]) - float(r["v_simbad"])) < 0.3


def has_v(r):
    return bool(r["vmag_listed"] and r["v_simbad"])


SIMBAD_DOUBTFUL = {"10412", "243018"}  # the HD catalogue places these stars where the row does, not where SIMBAD does

rows = list(csv.DictReader(open(os.path.join(HERE, "rows.csv"), encoding="utf-8")))
for r in rows:
    ra, de = sex(r["rab1950"], True), sex(r["deb1950"])
    tra, tde = b1950(float(r["ra_simbad_deg"]), float(r["dec_simbad_deg"]))
    r["off"], r["flip"] = arcmin(ra, de, tra, tde), arcmin(ra, -de, tra, tde)
    r["hdcat"] = arcmin(ra, de, float(r["ra_hdcat_b1950"]), float(r["dec_hdcat_b1950"])) if r["ra_hdcat_b1950"] else None
    r["listed"], r["true"] = 60 * de, 60 * tde
    moved = float(r["pm_masyr"] or 0) * 50 / 60000  # proper motion over 50 years, arcmin
    if r["off"] <= 5:
        r["cat"] = "ok"
    elif r["flip"] <= 2:
        r["cat"] = "sign"
    elif moved > 2:
        r["cat"] = "fast star"
    elif r["hd"] in SIMBAD_DOUBTFUL:
        r["cat"] = "SIMBAD doubtful"
    else:
        r["cat"] = "off"

print("rows attached", len(rows), dict(collections.Counter(r["cat"] for r in rows)))
sign = [r for r in rows if r["cat"] == "sign"]
print("sign reversed rows", len(sign), "stars", len({r["hd"] or r["name"] for r in sign}), "; with HD number", sum(bool(r["hd"]) for r in sign), "; BD only", sum(not r["hd"] for r in sign),
      "; all listed +00:", all(r["deb1950"].startswith("+00") for r in sign), "; all stars south:", all(r["true"] < 0 for r in sign))
south = [r for r in rows if r["deb1950"].startswith("+00") and r["true"] < -5]
print("rows listed +00 whose star is more than 5 arcmin south", len(south), "of them sign reversed", sum(r["cat"] == "sign" for r in south))
minus = [r for r in rows if r["deb1950"].startswith("-00") and abs(r["true"]) > 5]
print("rows listed -00, star more than 5 arcmin from the equator", len(minus), "of them not ok", sum(r["cat"] != "ok" for r in minus))
print("largest offset of a sign row: %.0f arcmin" % max(r["off"] for r in sign))
hdc = [r for r in sign if r["hdcat"] is not None]
print("sign rows in the HD catalogue", len(hdc), "of which its position is south", sum(float(r["dec_hdcat_b1950"]) < 0 for r in hdc),
      "; within 3 arcmin after the flip", sum(arcmin(sex(r["rab1950"], True), -sex(r["deb1950"]), float(r["ra_hdcat_b1950"]), float(r["dec_hdcat_b1950"])) < 3 for r in hdc))
dmn = [r for r in sign if r["dm"]]
print("sign rows with a DM number", len(dmn), "of which the DM number is negative", sum(r["dm"].startswith("-") for r in dmn))
print("sign rows: V within 0.3 mag of SIMBAD", sum(map(same_v, sign)), "of", sum(map(has_v, sign)))
random.seed(1)
vs = [r["v_simbad"] for r in sign]
total = 0
for _ in range(500):
    random.shuffle(vs)
    total += sum(bool(v and r["vmag_listed"]) and abs(float(r["vmag_listed"]) - float(v)) < 0.3 for r, v in zip(sign, vs))
print("control, V shuffled among sign rows: mean %.0f" % (total / 500))
off = [r for r in rows if r["cat"] == "off"]
print("other rows more than 5 arcmin off", len(off), "stars", len({r["hd"] for r in off}), "; in the HD catalogue", sum(r["hdcat"] is not None for r in off),
      "; row also over 4 arcmin from the HD catalogue place", sum(r["hdcat"] is not None and r["hdcat"] > 4 for r in off))
print("  V agrees", sum(map(same_v, off)), "; V differs by 0.3 or more", sum(has_v(r) and not same_v(r) for r in off), "; no V to compare", sum(not has_v(r) for r in off),
      "; over 1 degree", sum(r["off"] > 60.05 for r in off), "; Blanco 1", sum(r["name"].startswith("Bl 1") for r in off))
for r in sorted(off, key=lambda r: -r["off"]):
    print("  HD %-7s %s %s  off %6.0f arcmin  V %s / %s  %s" % (r["hd"], r["rab1950"], r["deb1950"], r["off"], r["vmag_listed"], r["v_simbad"], r["name"]))

with open(os.path.join(HERE, "chart.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["star", "listed_dec_arcmin", "simbad_b1950_dec_arcmin", "group"])
    seen = set()
    for r in rows:
        if r["deb1950"][1:3] == "00" and r["cat"] in ("ok", "sign") and abs(r["true"]) > 5 and (r["hd"] or r["name"]) not in seen:
            seen.add(r["hd"] or r["name"])
            w.writerow([r["hd"] or r["name"], "%.1f" % r["listed"], "%.2f" % r["true"], "sign reversed" if r["cat"] == "sign" else "agrees"])
assert len(sign) == 185 and len(off) == 78
