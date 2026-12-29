"""Counts the numbers of the entry again from the tables here. Plain Python, no packages, a second.
python3 recount.py                 everything
python3 recount.py J/AJ/150/58     one of the 18 tables: which rows belong south of the equator, and where to get the sign"""
import csv, math, os, sys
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

catalogs, rows, tables, names, check = (read(n + ".csv") for n in ("catalogs", "rows", "all-tables", "signs-in-names", "nameless-check"))
shown = [c for c in catalogs if c["state"] == "shown"]

if len(sys.argv) > 1:
    hit = [c for c in catalogs if (c["table"] + "/").startswith(sys.argv[1].strip("/") + "/")]
    if not hit: sys.exit("Not one of the 18 tables. That doesn't mean that it is right: see all-tables.csv for what was asked.")
    for c in hit:
        t = c["table"]; n = [r for r in names if r["table"] == t]; r = [r for r in rows if r["table"] == t]
        print(f"{t}: {c['paper']}, {c['what_it_lists']} ({c['state']})\nWhere to get the sign: {c['where_to_get_the_sign']}")
        if n: print("By the sign in their own names these rows belong in the south:"); [print("  ", x["name"], x["right_ascension"], "listed", x["listed_declination"]) for x in n if x["sign_in_the_name"] == "-"]
        else: print("A star stands only on the southern side for these rows. There may be more:"); [print("  ", x["object"], x["ra_deg"], "listed", x["listed_declination"], "star at", x["star_stands_at_deg"]) for x in r]
    sys.exit()

for places, title in (("with the paper", "Places delivered with the paper's table"), ("from Simbad", "Places from Simbad")):
    T = [t for t in tables if t["places"] == places]; seen = [t for t in T if t["rule_would_see_lost_signs"] == "yes"]
    lost = {c["table"] for c in shown if c["places"] == places}; suspects = [t for t in seen if t["suspect"] == "yes"]
    print(f"{title}: {len(T)} tables with two places or more within a degree of the equator")
    count = wilson if places == "with the paper" else lambda k, n: f"{k} of {n}"   # all tables with places from Simbad were asked, so there the plain count is the answer
    print("  lost signs, shown:", count(len(lost), len(seen)))
    if len(suspects) > len(lost): print("  with the suspect that isn't shown:", count(len(suspects), len(seen)))
    for form in ("minutes and seconds", "decimal degrees"):
        q = [t for t in seen if t["places_written_in"] == form]; a = sum(t["table"] in lost for t in q); b = sum(t["suspect"] == "yes" for t in q)
        print(f"  {form}:", count(a, len(q)), "| with the suspect " + count(b, len(q)) if b > a else "")

print("\nThe", len(shown), "tables")
print("  rows within a degree of the equator:", sum(int(c["rows_north_0_to_1_deg"]) for c in shown), "listed in the north,", sum(int(c["rows_south_0_to_1_deg"]) for c in shown), "in the south")
R = [r for r in rows if r["table"] in {c["table"] for c in shown}]
print("  rows with a star only on the other side:", len(R), "| places:", sum(int(c["star_only_on_the_other_side"]) for c in shown), "(two rows of J/MNRAS/486/5785 give the same place)")
same = all(len({(r["ra_deg"], r["listed_declination"]) for r in rows if r["table"] == c["table"]}) == int(c["star_only_on_the_other_side"]) for c in catalogs)
print("  the same number in rows.csv for each table:", same, "| each star stands at the listed place with a minus sign:", all(degrees(r["listed_declination"]) >= 0 and abs(degrees(r["listed_declination"]) + float(r["star_stands_at_deg"])) < 2e-5 for r in rows))
print("  the sign is missing in the paper, too:", sum(c["sign_in_the_paper"] == "missing there already" for c in shown), "of the 18, and in the suspect's:", [c["sign_in_the_paper"] for c in catalogs if c not in shown])

print("\nTables whose own names carry the sign")
for t in dict.fromkeys(n["table"] for n in names):
    N = [n for n in names if n["table"] == t]; print(f"  {t}: minus sign in the name for {sum(n['sign_in_the_name'] == '-' for n in N)} of {len(N)} rows ({len({n['name'] for n in N})} objects), in the declination for {sum(n['listed_declination'][0] == '-' for n in N)}")
N = [n for n in names if n["sign_in_the_original_list"]]
print(f"  ICRF2: {sum(n['sign_in_the_original_list'] == '-' for n in N)} of {len(N)} in the south by the original list, the same rows as by name: {all(n['sign_in_the_original_list'] == n['sign_in_the_name'] for n in N)}")
old = [("-" if "-" in n["name_of_1950"] else "+") + n["sign_in_the_original_list"] for n in N]
print("  names of 1950 there with another sign than the place of 2000:", old.count("-+") + old.count("+-"), "| a minus, but in the north:", old.count("-+"), "| a plus, but in the south:", old.count("+-"))

print("\nThe check without knowledge")
for kind in ("a table with lost signs", "a good table"):
    K = [k for k in check if k["was"] == kind]; print(f"  {kind}: {len(K)} groups, listed", {s: sum(k["side_in_the_table"] == s for k in K) for s in ("north", "south")}, "| found", {s: sum(k["side_found"] == s for k in K) for s in ("north", "south", "can't tell")}, "| same side as listed:", sum(k["side_found"] == k["side_in_the_table"] for k in K))
