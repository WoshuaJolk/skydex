"""Counts the numbers of the entry again from the tables here. Plain Python, no packages, a second.
python3 recount.py"""
import csv, math, os
HERE = os.path.dirname(os.path.abspath(__file__))

def read(name):
    with open(os.path.join(HERE, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def at_least(chances, k):
    """chance that k or more of several independent things happen, each with a chance of its own"""
    q = [1.0]
    for p in chances:
        n = [0.0] * (len(q) + 1)
        for i, a in enumerate(q):
            n[i] += a * (1 - p); n[i + 1] += a * p
        q = n
    return sum(q[k:])

def upper(weights, k):
    """largest share that still gives k or fewer finds in 5 of 100 cases; each place finds a point with its own weight"""
    lo, hi = 0.0, 1.0
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if 1 - at_least([mid * w for w in weights], k + 1) > .05 else (lo, mid)
    return lo

def upper_counted(k, n):
    lo, hi = 0.0, 1.0
    for _ in range(50):
        p = (lo + hi) / 2
        few = sum(math.exp(math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1) + i * math.log(p) + (n - i) * math.log(1 - p)) for i in range(k + 1))
        lo, hi = (p, hi) if few > .05 else (lo, p)
    return lo

def rule(f7, f10, f11, f21, e10=0.0, e21=0.0):
    """the rule for a point of warm dust, light of the core in microjansky"""
    return f10 > 5 and f10 > 5 * e10 and f7 / f10 < 1 and .7 < f11 / f10 < 2.6 and 1.5 < f21 / f10 < 15 and f21 > 5 * e21

places, light, sn, cuts, sets, clusters = (read(n + ".csv") for n in ("places", "brightness", "supernovae-21", "nameless-84", "nameless-14", "clusters"))

print("1. THE PLACES")
for r in places:
    d = float(r["distance_arcsec"]); lim = r["at_the_place_up_to_arcsec"]
    print(f"  {r['supernova']}: {r['from']} -> {r['to']}: {d:.3f} arcseconds" + (f", allowed up to {lim}: {'inside' if d <= float(lim) else 'OUTSIDE'}" if lim else ""))
moved = [(abs(float(s["second_agent_distance_arcsec"]) - float(s["moved_on_purpose_arcsec"]))) for s in sets if s["moved_on_purpose_arcsec"]]
print(f"  second agent, 14 sets without names: {len(moved)} planted points come back within {max(moved):.3f} arcseconds;", "; ".join(f"{s['what_it_was']} {s['second_agent_distance_arcsec']}" for s in sets if s["what_it_was"].startswith("SN")))

print("\n2. THE STAR CLUSTERS (mark: the upper limit had to be below 1 in 100)")
share = []
for c in clusters:
    k, n = int(c["warm_within_0_10"]), int(c["blue_points"]); u = upper_counted(k, n); share += [k / n, u]
    print(f"  {c['galaxy']}: {k} of {n} bright blue points have a warm point within 0.10 arcseconds = {100 * k / n:.1f} in 100, at most {100 * u:.2f}: mark {'passed' if u < .01 else 'MISSED'}; as bright as the supernova's point: {c['warm_and_as_bright_as_the_supernovas_point']}; all blue points moved by 3 arcseconds: {c['moved_3_arcsec_warm']}")
print(f"  if all 13 massive supernovae had stood in such clusters, two or more warm points in {100 * at_least([min(share)] * 13, 2):.1f} to {100 * at_least([max(share)] * 13, 2):.1f} of 100 cases")

print("\n3. THE COUNT")
massive = [r for r in sn if r["counted_as"] == "massive star"]; known = [r for r in sn if r["counted_as"].endswith("known before")]
luck = [max(float(r["luck_near"]), float(r["luck_same_ground"]), .005) for r in massive]; hits = [r["supernova"] for r in massive if r["warm_point"] == "yes"]
print(f"  places: {len(sn)} in {len({r['galaxy'] for r in sn})} galaxies | massive, without SN 1983V and SN 1997bs: {len(massive)} | type Ia: {sum(r['counted_as'] == 'type Ia' for r in sn)}, with a warm point: {sum(r['counted_as'] == 'type Ia' and r['warm_point'] == 'yes' for r in sn)}")
print(f"  warm points among the {len(massive)}: {len(hits)} ({', '.join(hits)}); luck alone gives {sum(luck):.3f}, and {len(hits)} or more in {100 * at_least(luck, len(hits)):.1f} of 100 tries (mark: fewer than 0.27, which took {next(k for k in range(9) if at_least(luck, k) < .0027)})")
back = {r["supernova"]: min(float(r["found_again_near"]), float(r["found_again_same_ground"])) for r in massive + known}; judged = [s for s, b in back.items() if b >= .5]
seen = [r["supernova"] for r in massive + known if r["warm_point"] == "yes" and r["supernova"] in judged]
print(f"  judged, SN 1983V included: {len(judged)} of {len(back)}, with a warm point: {len(seen)} ({', '.join(seen)}); so at most {100 * upper([back[s] for s in judged], len(seen)):.1f} in 100 shine like this (95 in 100 sure)")
print("  the rule on the core light of the first agent:", all(rule(*(float(r[k]) for k in ("core_ujy_7_7", "core_ujy_10", "core_ujy_11_3", "core_ujy_21"))) for r in sn if r["warm_point"] == "yes"))
says = [(r, rule(*(float(r[k]) for k in ("core_ujy_7_7", "core_ujy_10", "core_ujy_11_3", "core_ujy_21", "core_error_10", "core_error_21")))) for r in cuts]
print(f"  second agent, {len(cuts)} pictures without names: warm point at {sum(y and r['what'] == 'place' for r, y in says)} of {sum(r['what'] == 'place' for r in cuts)} places ({', '.join(sorted(r['picture_of'] for r, y in says if y and r['what'] == 'place'))}) and at {sum(y and r['what'] == 'ordinary' for r, y in says)} of {sum(r['what'] == 'ordinary' for r in cuts)} ordinary spots; its own word is the same for all: {all((r['answer'] == 'yes') == y for r, y in says)}")

print("\n4. THE LIGHT, in microjansky (core: the bright middle that our programs fitted; all: the whole point)")
bands = (7.7, 10.0, 11.3, 21.0)
near = lambda x: str(math.floor(x + .5))
def temperatures(F, E):
    """best plain dust of one temperature; every value has its own error, but at least 10 in 100"""
    E = [max(e, .1 * f) for f, e in zip(F, E)]; T = []
    for slope in (0, 1, 2):   # light of the dust falls with wavelength to this power
        best = (9e9, 0)
        for t in range(80, 700, 2):
            m = [r ** -(3 + slope) / math.expm1(14387.8 / (r * t)) for r in bands]
            a = sum(x * y / e ** 2 for x, y, e in zip(m, F, E)) / sum((x / e) ** 2 for x, e in zip(m, E))
            best = min(best, (sum(((y - a * x) / e) ** 2 for x, y, e in zip(m, F, E)), t))
        T.append(best)
    return ", ".join(f"{t} kelvin (misfit {x:.0f} for 4 points)" for x, t in T)
for s in ("SN 1979C", "SN 2009hd", "SN 1983V"):
    L = [r for r in light if r["supernova"] == s and r["core_ujy_second"]]
    core, error, second = ([float(r[k]) for r in L] for k in ("core_ujy_first", "core_error_first", "core_ujy_second"))
    share = [float(r["share_in_core_of_lonely_stars"] or 0) for r in L]
    whole = [c / f if f else float(r["all_ujy"]) for c, f, r in zip(core, share, L)]
    print(f"  {s} at 7.7 / 10 / 11.3 / 21 microns, all: {' / '.join(map(near, whole))}; core: {' / '.join(map(near, core))}; the core holds {' / '.join(near(100 * c / w) for c, w in zip(core, whole))} in 100 of all" + (" (share at lonely stars, so all is an estimate)" if share[0] else ""))
    print("     second agent's core against ours:", " ".join(f"{b / a:.2f}" for a, b in zip(core, second)))
    for name, F, E in (("core", core, error), ("all", whole, [float(r["all_error"] or e * w / c) for r, e, w, c in zip(L, error, whole, core)])):
        print(f"     {name}: against 10 microns, 7.7 has {F[0] / F[1]:.2f}, 11.3 has {F[2] / F[1]:.2f}, 21 has {F[3] / F[1]:.1f}; passes the rule: {rule(*F)}; dust of one temperature, three kinds: {temperatures(F, E)}")
print("  SN 2009hd below 5 microns, all (estimate) and core:", "; ".join(f"{r['microns']} microns in {r['date'][:4]}: {float(r['core_ujy_first']) / float(r['share_in_core_of_lonely_stars']):.1f} and {float(r['core_ujy_first']):.1f}" for r in light if not r["core_ujy_second"]))
