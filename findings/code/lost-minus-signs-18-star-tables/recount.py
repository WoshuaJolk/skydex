"""Counts the numbers of the entry again from the tables here. Plain Python, no packages, a second.
python3 recount.py                 everything
python3 recount.py J/AJ/150/58     one table of the list: which rows to repair, and where to get the sign"""
import csv, math, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))

def read(name):
    with open(os.path.join(HERE, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def wilson(k, n, z=1.959964):
    """range that holds in 95 of 100 cases, in parts of 100"""
    p = k / n; m = (p + z * z / 2 / n) / (1 + z * z / n); w = z * math.sqrt(p * (1 - p) / n + z * z / 4 / n / n) / (1 + z * z / n)
    return f"{k} of {n} = {100 * p:.1f} in 100 ({100 * max(0, m - w):.1f} to {100 * (m + w):.1f})"

def degrees(text):
    """takes the sign from the text first, then the numbers: this is what the lost signs needed"""
    sign = -1 if text.strip()[0] in "-\u2212" else 1
    d, m, s = (text.strip().lstrip("+-\u2212").split() + ["0", "0"])[:3]
    return sign * (float(d) + float(m) / 60 + float(s) / 3600)

def from_galactic(l, b):
    """right ascension and declination of 2000 for a place in Galactic coordinates"""
    l, b, d, a, n = map(math.radians, (l, b, 27.12825, 192.85948, 122.93192))
    x = math.asin(math.sin(d) * math.sin(b) + math.cos(d) * math.cos(b) * math.cos(n - l))
    r = a + math.atan2(math.cos(b) * math.sin(n - l), math.cos(d) * math.sin(b) - math.sin(d) * math.cos(b) * math.cos(n - l))
    return math.degrees(r) % 360, math.degrees(x)

def apart(a, d, r, x):
    a, d, r, x = map(math.radians, (a, d, r, x))
    return math.degrees(2 * math.asin(math.sqrt(math.sin((d - x) / 2) ** 2 + math.cos(d) * math.cos(x) * math.sin((a - r) / 2) ** 2)))

def second_place(r):
    """on which side does the object stand by its Galactic coordinates? A place in a PN G name is cut after one digit, so its middle is taken"""
    cut = r["taken_from"].startswith("column PNG"); l, b = float(r["galactic_longitude"]), float(r["galactic_latitude"]); t = 0.08 if cut else 0.02
    if cut: l += 0.05; b += 0.05 if r["galactic_latitude"][0] == "+" else -0.05
    ra, dec = from_galactic(l, b); here = degrees(r["listed_declination"]); a = 15 * degrees(r["right_ascension"])
    p, q = apart(a, here, ra, dec), apart(a, -here, ra, dec)
    if abs(p - q) < 2 * t or min(p, q) > 4 * t: return "can't tell"
    return "as listed" if p < q else "other side"

catalogs, rows, tables, names, check, places, galaxies = (read(n + ".csv") for n in ("catalogs", "rows", "all-tables", "signs-in-names", "nameless-check", "galactic-places", "galaxies"))
shown = [c for c in catalogs if c["state"] == "shown"]; other = [c for c in catalogs if c["state"].startswith("another")]
G = [g for g in galaxies if g["side"] == "south"]

if len(sys.argv) > 1:
    hit = [c for c in catalogs if (c["table"] + "/").startswith(sys.argv[1].strip("/") + "/")]
    if not hit: sys.exit("Not in the list. That doesn't mean that the table is right: see all-tables.csv for what was asked.")
    for c in hit:
        t = c["table"]; n = [r for r in names if r["table"] == t]; r = [r for r in rows if r["table"] == t]; p = [r for r in places if r["table"] == t]
        print(f"{t}: {c['paper']}, {c['what_it_lists']} ({c['state']})\nWhere to get the sign: {c['where_to_get_the_sign']}")
        if "by place" in c["where_to_get_the_sign"]: print('"By place" means on both sides: at the listed place and at the same place with a minus. If nothing tells the side, leave the row out.')
        if n: print("By the sign in their own names these rows have the wrong sign:"); [print("  ", x["name"], x["right_ascension"], "listed", x["listed_declination"]) for x in n if x["sign_in_the_name"] != x["listed_declination"][0]]
        elif p: print("By their Galactic coordinates these rows belong on the other side:"); [print("  ", x["object"], x["right_ascension"], "listed", x["listed_declination"]) for x in p if second_place(x) == "other side"]
        elif "675/1459" in t: print("These galaxies stand in the south:"); [print("  ", x["galaxy"], x["right_ascension"], "listed", x["listed_declination"], "| told by", x["told_by"]) for x in G]; print("For", sum(g["side"] == "open" for g in galaxies), "more galaxies we can't tell the side. Leave them out: they are the rows with side = open in galaxies.csv.")
        else: print("A star stands only on the other side for these rows. There may be more:"); [print("  ", x["object"], x["ra_deg"], "listed", x["listed_declination"], "star at", x["star_stands_at_deg"]) for x in r]
    sys.exit()

for group in ("drawn by lot", "places from Simbad", "second round"):
    T = [t for t in tables if t["group"] == group]; seen = [t for t in T if t["rule_would_see_lost_signs"] == "yes"]
    lost = {c["table"] for c in shown if c["group"] == group}; suspects = [t for t in seen if t["suspect"] == "yes"]
    print(f"{group}: {len(T)} tables with two places or more within a degree of the equator")
    count = wilson if group == "drawn by lot" else lambda k, n: f"{k} of {n}"   # the other two groups are no samples: all such tables were asked, so there the plain count is the answer
    print("  lost signs, shown:", count(len(lost), len(seen)))
    if len(suspects) > len(lost): print("  suspects by the rule:", count(len(suspects), len(seen)), "| not among the shown:", [t["table"] for t in suspects if t["table"] not in lost])
    for form in ("minutes and seconds", "decimal degrees"):
        q = [t for t in seen if t["places_written_in"] == form]
        if q: a = sum(t["table"] in lost for t in q); b = sum(t["suspect"] == "yes" for t in q); print(f"  {form}:", count(a, len(q)), "| all suspects " + count(b, len(q)) if b > a else "")
print("  to compare the second round with the first: ", wilson(sum(c["group"] == "second round" for c in shown), sum(t["group"] == "second round" and t["rule_would_see_lost_signs"] == "yes" for t in tables)))

print("\nThe", len(shown), "tables with lost signs")
print("  rows within a degree of the equator:", sum(int(c["rows_north_0_to_1_deg"]) for c in shown), "listed in the north,", sum(int(c["rows_south_0_to_1_deg"]) for c in shown), "in the south | tables with any row in the south:", [c["table"] for c in shown if int(c["rows_south_0_to_1_deg"])])
W = {c["table"]: int(c["wrong_side"]) for c in shown}
print("  on the wrong side, at least:", sum(W.values()), "| tables with ten or more:", sum(w >= 10 for w in W.values()), "| the biggest:", sorted(W.items(), key=lambda x: -x[1])[:5])
print("  the sign is missing in the paper, too:", [c["table"] for c in shown if c["sign_in_the_paper"].startswith("missing there already")], "| and in the suspect that isn't shown:", [c["sign_in_the_paper"] for c in catalogs if c["state"] == "not shown"])
R = {c["table"]: [r for r in rows if r["table"] == c["table"]] for c in catalogs}; S = [r for c in shown for r in R[c["table"]]]
print("  rows with a star only on the other side:", len(S), "| all of rows.csv, with the suspect and the two tables with another fault:", len(rows))
print("  each star stands at the listed place with the other sign, to half an arcsecond:", all(abs(degrees(r["listed_declination"]) + float(r["star_stands_at_deg"])) < 0.5 / 3600 for r in rows), "| each shown row is listed in the north:", all(r["listed_declination"][0] != "-" for r in S))

print("\nHow the wrong rows were counted")
for t in dict.fromkeys(n["table"] for n in names):
    N = [n for n in names if n["table"] == t]; w = [n for n in N if n["sign_in_the_name"] != n["listed_declination"][0]]
    print(f"  {t}: another sign in the name than in the declination for {len(w)} of {len(N)} rows | every row found by a star is among them:", {r["listed_declination"] for r in R[t]} <= {n["listed_declination"] for n in w})
for t in dict.fromkeys(p["table"] for p in places):
    k = [second_place(p) for p in places if p["table"] == t]; print(f"  {t}: by Galactic coordinates", {x: k.count(x) for x in dict.fromkeys(k)})
k = [(g["side"], g["told_by"]) for g in galaxies]; print("  J/ApJ/675/1459/table1:", {" | ".join(x): k.count(x) for x in dict.fromkeys(k)})
D = R["J/A+A/376/441/stars"]; print("  J/A+A/376/441/stars, Collinder 70:", sum(r["listed_declination"][0] == "+" for r in D), "with a plus belong in the south,", sum(r["listed_declination"][0] == "-" for r in D), "with a minus in the north")

print("\nNames of 1950 with another sign than the place of 2000")
for t, side in (("J/AJ/150/58/icrf2", "sign_in_the_original_list"), ("J/AJ/142/188/table5", "sign_in_the_name")):
    old = [re.search(r"\d([+-])\d", n["name_of_1950"])[1] + n[side] for n in names if n["table"] == t]
    print(f"  {t}: {old.count('-+') + old.count('+-')} of {len(old)} | a minus, but in the north: {old.count('-+')}, a plus, but in the south: {old.count('+-')}")
N = [n for n in names if n["sign_in_the_original_list"]]
print("  ICRF2, the sign in its names is that of the original list:", all(n["sign_in_the_original_list"] == n["sign_in_the_name"] for n in N), "| in the south:", sum(n["sign_in_the_original_list"] == "-" for n in N), "of", len(N))

print("\nThe check without knowledge, first round only")
for kind in ("a table with lost signs", "a good table"):
    K = [k for k in check if k["was"] == kind]; print(f"  {kind}: {len(K)} groups, listed", {s: sum(k["side_in_the_table"] == s for k in K) for s in ("north", "south")}, "| found", {s: sum(k["side_found"] == s for k in K) for s in ("north", "south", "can't tell")}, "| same side as listed:", sum(k["side_found"] == k["side_in_the_table"] for k in K))
