"""Counts the patches again from the tables here. Plain Python, no packages, a few seconds.
python3 recount.py           everything
python3 recount.py RA DEC    looks up one place, in degrees, for example: python3 recount.py 93.8 15.1"""
import csv, math, os, statistics, sys
HERE = os.path.dirname(os.path.abspath(__file__)); CELL = 41252.96 / 49152; RELEASE = 19035  # square degrees
def read(name):
    with open(os.path.join(HERE, name), newline="") as f: return list(csv.DictReader(f))
def vec(ra, dec): a, d = math.radians(float(ra)), math.radians(float(dec)); return math.cos(d) * math.cos(a), math.cos(d) * math.sin(a), math.sin(d)
def apart(v, w): return math.degrees(math.acos(max(-1, min(1, sum(x * y for x, y in zip(v, w))))))
C = read("cells-south.csv") + read("cells-north.csv"); V = {r["patch"]: r for r in read("verdicts.csv")}; S = {r["patch"]: r for r in read("other-surveys.csv")}
for r in C: r["v"] = vec(r["ra"], r["dec"]); r["x"] = float(r["ratio"])
if len(sys.argv) == 3:
    p = vec(*sys.argv[1:]); r = min(C, key=lambda q: apart(p, q["v"])); d = apart(p, r["v"])
    if d > 1: sys.exit("No cell within 1 degree: outside the compared sky.")
    print(f"Nearest cell: middle {d:.2f} degrees away, LOFAR/TGSS", "unknown, too few sources" if math.isnan(r["x"]) else f"{r['x']:.2f} of the usual")
    q = V.get(r["patch"]); near = sorted({c["patch"] for c in C if c["patch"] and apart(p, c["v"]) < 1.5}, key=int)
    print(f"In patch {q['patch']}: {q['verdict']}, LOFAR/NVSS {q['lofar_nvss'] or 'unknown'}" if q else "In no marked patch." + (f" Marked patches within 1.5 degrees: {', '.join(near)}" if near else "")); sys.exit()
known = [r for r in C if not math.isnan(r["x"])]; low = [r for r in known if float(r["dec"]) < 23]
print(len(C), "cells in both surveys,", len(known), "with a ratio,", len(C) - len(known), "with too few sources")
print("Below 0.6:", sum(r["x"] < .6 for r in known), "| above 1.7:", sum(r["x"] > 1.7 for r in known), "| marked faint and bright in the table:", [sum(r["kind"] == k for r in C) for k in ("faint", "bright")])
print(f"South of +23 degrees: {len(low)} cells with a ratio, {sum(r['kind'] == 'faint' for r in low)} marked faint | cells north of it: {100 * sum(float(r['dec']) >= 23 for r in C) / len(C):.0f} in 100")
# neighboring marked cells (middles closer than 1.45 degrees) make a patch
groups = []
for k in ("faint", "bright"):
    free = [r for r in C if r["kind"] == k]
    while free:
        g = [free.pop()]
        for a in g:
            nb = [r for r in free if apart(a["v"], r["v"]) < 1.45]; g += nb; free = [r for r in free if r not in nb]
        groups.append(g)
same = all(len({r["patch"] for r in g}) == 1 and len(g) == int(V[g[0]["patch"]]["cells"]) and abs(statistics.median(r["x"] for r in g) - float(V[g[0]["patch"]]["lofar_tgss"])) < .0061 for g in groups)
print(len(groups), "patches:", sum(g[0]["kind"] == "faint" for g in groups), "faint and", sum(g[0]["kind"] == "bright" for g in groups), "bright | same cells and ratios as in verdicts.csv:", same)
# the verdict: below 0.6 or above 1.7 in one survey while the other lies between 0.7 and 1.5
def verdict(r):
    if int(r["sources"]) < 10: return "can't tell"
    t, l = float(r["tgss_nvss"]), float(r["lofar_nvss"]); usual = lambda x: .7 < x < 1.5
    for n, a, b in (("LOFAR", l, t), ("TGSS", t, l)):
        if usual(b) and a <= .6: return n + " too faint"   # the table is rounded; the one 0.60 was below 0.6 before
        if usual(b) and a > 1.7: return n + " too bright"
    return "both usual" if usual(t) and usual(l) else "can't tell"
print("Verdicts by the rule equal the table:", all(r["verdict"].startswith(verdict(r)) for r in V.values()))
for k in ("faint", "bright"): print(f"  {k}:", {v: sum(r["kind"] == k and verdict(r) == v for r in V.values()) for v in sorted({verdict(r) for r in V.values() if r["kind"] == k})}, "| fewer than 10 sources:", sum(r["kind"] == k and int(r["sources"]) < 10 for r in V.values()))
F = [r for r in V.values() if r["verdict"] == "LOFAR too faint"]; area = lambda q: sum(int(r["cells"]) for r in q) * CELL; f = [float(r["lofar_nvss"]) for r in F]
print(f"\n{len(F)} patches too faint in LOFAR's list: {sum(int(r['cells']) for r in F)} cells, {area(F):.0f} square degrees, {100 * area(F) / RELEASE:.2f} percent of the release, factors {min(f)} to {max(f)}")
print("Farthest north:", max(float(r["dec"]) for r in F), "| within 5 degrees of the Milky Way's plane:", sum(abs(float(r["gal_lat"])) < 5 for r in F), f"patches, {area([r for r in F if abs(float(r['gal_lat'])) < 5]):.0f} square degrees")
print(f"Shift of the color (spectral index) between 144 and 1400 MHz: {-math.log(max(f)) / math.log(1400 / 144):.2f} to {-math.log(min(f)) / math.log(1400 / 144):.2f}")
def said(p, s):
    r = S[p]; return float(r["lofar_" + s]) if r[s + "_sources"] and int(r[s + "_sources"]) >= 5 else None
print("\nOther surveys on these patches, five sources or more (LOFAR's light, 1 = usual)")
for s in ("gleam", "texas", "vlssr"):
    q = [r["patch"] for r in F if said(r["patch"], s) is not None]; x = sorted(said(p, s) for p in q); t = [float(S[p]["tgss_" + s]) for p in q]; print(f"  {s}: {len(q)} patches, LOFAR {x[0]} to {x[-1]}, TGSS {min(t)} to {max(t)}")
a = [r["patch"] for r in F if said(r["patch"], "texas") or said(r["patch"], "vlssr")]; b = [r["patch"] for r in F if r["patch"] in a or said(r["patch"], "gleam")]
print("  Texas or VLSSr:", len(a), "| any of the three:", len(b), "| NVSS alone:", ", ".join(r["patch"] for r in F if r["patch"] not in b))
w = [p for p in b if min(said(p, s) or 9 for s in ("gleam", "texas", "vlssr")) < .6]; print(f"  At least one of the three below 0.6: {len(w)} of {len(b)} | not:", ", ".join(p for p in b if p not in w), "| Texas or VLSSr below 0.6:", sum(min(said(p, s) or 9 for s in ("texas", "vlssr")) < .6 for p in a), "of", len(a))
U = [r for r in V.values() if r["kind"] == "faint" and r not in F]; print("  Undecided faint patches:", len(U), "| GLEAM finds LOFAR below 0.6 in:", ", ".join(f"{r['patch']} ({said(r['patch'], 'gleam')})" for r in U if (said(r["patch"], "gleam") or 1) < .6))
print(f"  Area of the undecided: {area(U):.0f} square degrees")
