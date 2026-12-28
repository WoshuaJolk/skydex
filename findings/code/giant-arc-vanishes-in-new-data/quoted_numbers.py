"""Every number quoted in the entry, from the small tables in tables/. Needs only numpy.

usage: python3 quoted_numbers.py
"""

import csv, pathlib
import numpy as np

T = pathlib.Path(__file__).resolve().parent / "tables"
read = lambda n: list(csv.DictReader(open(T / n)))
col = lambda rows, k: np.array([float(r[k]) for r in rows])
pick = lambda rows, **w: [r for r in rows if all(r[k] == v for k, v in w.items())][0]
line = lambda s="": print(s)

# ---------------------------------------------------------------- the clouds behind the arc
M = read("members.csv")
line("THE ARC")
line(f"  {len(M)} clouds: {sum(r['part'] == 'main' for r in M)} main, {sum(r['part'] == 'appendage' for r in M)} appendage")
line(
    f"  DESI has a spectrum of {sum(r['desi_spectrum'] == 'yes' for r in M)} of these quasars and shows both magnesium lines in {sum(r['both_lines_seen'] == 'yes' for r in M)}"
)

# ---------------------------------------------------------------- test 1 and 3, gas
line("\nTEST 1, GAS CLOUDS IN QUASAR SIGHTLINES")
gas, places = read("arc_gas.csv"), read("gas_random_places.csv")
for r in read("arc_sightlines.csv"):
    line(
        f"  {r['sample']} sightlines: {r['through_hull']} cross the hull and {r['through_tube']} the tube, out of {r['sightlines']} that set the average"
    )
S = {}
for v in ("hull", "tube"):
    d, g = pick(gas, sample="discovery", volume=v), pick(gas, sample="new", volume=v)
    p = [r for r in places if r["volume"] == v]
    far = [r for r in p if float(r["deg_from_arc"]) > 25]
    x, y = col(p, "found") / col(p, "expected") - 1, col(far, "found") / col(far, "expected") - 1
    n, e = float(g["found"]), float(g["expected"])
    s = S[v] = max(x.std(), y.std())
    nd, ed = float(d["found"]), float(d["expected"])
    line(f"  {v}: discovery {nd:.0f} found, {ed:.1f} expected, excess {nd / ed - 1:+.2f} +- {np.sqrt(nd) / ed:.2f}")
    line(
        f"  {v}: new sightlines {n:.0f} found, {e:.1f} expected, excess {n / e - 1:+.3f}; {len(p)} random places scatter by {s:.3f}, largest {x.max():+.2f}; 95% upper limit {n / e - 1 + 1.645 * s:+.2f}"
    )
    line(
        f"  {v}: an excess of +1.3 would give {2.3 * e:.0f} clouds; share of random places with more than the arc {(x >= n / e - 1).mean():.2f}"
    )
    rng = np.random.default_rng(3)
    k, w = np.repeat(col(far, "found"), 50), np.repeat(col(far, "expected"), 50)
    rec = [(a, ((k + rng.poisson(a * w)) / w - 1 > 3 * s).mean()) for a in (1.3, 1.0, 0.5, 0.2, 0.1)]
    line(f"  {v}: planted arcs recovered at 3 sigma: " + ", ".join(f"{a:+.1f}: {100 * b:.1f}%" for a, b in rec))
    few = ((k + rng.poisson(w)) / w - 1 <= n / e - 1).mean()
    line(
        f"  {v}: an excess of +1.0 would give {2 * e:.0f} clouds, {(1 - n / e + 1) / s:.1f} times the scatter away; planted arcs of that strength that show as few clouds as the real one: {100 * few:.3f}%"
    )

a, b = pick(gas, sample="discovery, lines above 0.6 Angstrom", volume="hull"), pick(
    gas, sample="new, lines above 0.6 Angstrom", volume="hull"
)
line(
    "  strong lines only (above 0.6 Angstrom): "
    + "; ".join(
        f"{n} {r['found']} found, {r['expected']} expected, {float(r['found']) / float(r['expected']) - 1:+.2f}"
        for n, r in (("discovery", a), ("new", b))
    )
)

# ---------------------------------------------------------------- test 2 and 3, galaxies
line("\nTEST 2, DESI RED GALAXIES")
gal, pl = read("arc_galaxies.csv"), read("galaxy_random_places.csv")
for v in ("hull", "tube"):
    b = pick(gal, variant="baseline", volume=v)
    x0 = float(b["weighted"]) / float(b["expected"]) - 1
    ex = lambda rows: col(rows, v) / col(rows, v + "_expected") - 1
    here = [r for r in pl if r["where"].endswith("at the arc")]
    mock = [r for r in pl if r["where"].startswith("mock") and r["where"].endswith("random place")]
    data = [r for r in pl if r["where"].startswith("data") and float(r["deg_from_arc"]) > 25]
    s = max(ex(here).std(ddof=1), ex(mock).std(), ex(data).std())
    line(f"  {v}: {b['galaxies']} galaxies, weighted {b['weighted']}, expected {b['expected']}, excess {x0:+.3f}")
    line(
        f"  {v}: scatter {ex(here).std(ddof=1):.3f} ({len(here)} mock universes, same place), {ex(mock).std():.3f} ({len(mock)} random places in mocks), {ex(data).std():.3f} ({len(data)} random places in the data); largest {max(ex(here).max(), ex(mock).max(), ex(data).max()):+.2f}"
    )
    line(f"  {v}: 95% upper limit {x0 + 1.645 * s:+.2f}; {(1 - x0) / s:.0f} sigma below +1.0, {(1.3 - x0) / s:.0f} sigma below +1.3")
    A = here + mock
    k, w, rng = np.repeat(col(A, v), 20), np.repeat(col(A, v + "_expected"), 20), np.random.default_rng(1)
    rec = [(a, ((k + 1.05 * rng.poisson(a * w / 1.05)) / w - 1 > 3 * s).mean()) for a in (1.3, 1.0, 0.5, 0.2, 0.1)]
    line(f"  {v}: planted arcs recovered at 3 sigma: " + ", ".join(f"{a:+.1f}: {100 * c:.1f}%" for a, c in rec))
line(
    "  variants: "
    + "; ".join(
        f"{r['variant']} {r['volume']} {float(r['weighted']) / float(r['expected']) - 1:+.3f}" for r in gal if r["variant"] != "baseline"
    )
)
line(
    "  tube by radius: "
    + "; ".join(f"{r['volume'][5:]} {float(r['weighted']) / float(r['expected']) - 1:+.2f}" for r in gal if r["volume"].startswith("tube "))
)
for r in read("coverage.csv"):
    line(
        f"  DESI galaxy coverage, {r['what']}: {r['with_any_data']} with any data, {r['with_a_third_of_usual_depth']} with at least a third of the usual depth"
    )
for r in read("gas_by_coverage.csv"):
    line(
        f"  {r['sample']} gas clouds where DESI galaxies cover the hull: {r['found_covered']} found, {r['expected_covered']} expected; in the rest {r['found_rest']} found, {r['expected_rest']} expected"
    )
for r in read("earlier_test.csv"):
    line(
        f"  known check, balls of 60 Mpc around the clouds as in the earlier DESI test, {r['who']}: {r['galaxies']} galaxies, excess {float(r['excess']):+.3f}"
    )
for r in read("arc_other_tracers.csv"):
    line(
        f"  {r['tracer']}: {r['objects']} objects, {float(r['hull']) / float(r['hull_expected']) - 1:+.3f} +- {r['hull_scatter']} (tube {float(r['tube']) / float(r['tube_expected']) - 1:+.2f} +- {r['tube_scatter']})"
    )

# ---------------------------------------------------------------- test 4
line("\nTEST 4, GALAXIES AROUND ORDINARY CLOUDS")
for r in read("galaxies_around_clouds.csv"):
    if r["around"] == "clouds":
        line(
            f"  {r['positions']} clouds, within {r['radius_mpc']} Mpc: {100 * float(r['galaxy_excess']):+.1f} +- {100 * float(r['error']):.1f} % ({float(r['galaxy_excess']) / float(r['error']):.0f} sigma)"
        )

line("\nCONTROL: DOES GAS FOLLOW GALAXIES IN VOLUMES AS LARGE AS THE ARC?")
R = read("gas_follows_galaxies.csv")
x, y = col(R, "galaxies") / col(R, "galaxies_expected") - 1, col(R, "gas") / col(R, "gas_expected") - 1
low, weight, noise = col(R, "z_low"), col(R, "gas_expected"), 1 / col(R, "galaxies_expected")
patch = np.array([f"{r['z_low']} {float(r['ra']) // 20:.0f} {float(r['dec']) // 20:.0f}" for r in R])


def slope(k):  # weighted fit through the mean of each slice; the galaxies' counting noise is taken out of their scatter
    top = bottom = 0
    for q in np.unique(low[k]):
        s = k & (low == q)
        a, b = x[s] - np.average(x[s], weights=weight[s]), y[s] - np.average(y[s], weights=weight[s])
        top, bottom = top + (weight[s] * a * b).sum(), bottom + (weight[s] * (a * a - noise[s])).sum()
    return top / bottom


def left_out(f, k):  # error: one patch of sky and slice left out at a time
    J = np.array([f(k & (patch != p)) for p in np.unique(patch[k])])
    return np.sqrt((len(J) - 1) * J.var())


everywhere = x > -9
line(
    f"  {len(R)} random places in five slices: gas excess = {slope(everywhere):.2f} +- {left_out(slope, everywhere):.2f} times galaxy excess"
)
gas = lambda k: col(R, "gas")[k].sum() / weight[k].sum() - 1
for name, k in (("most", x >= np.quantile(x, 0.75)), ("fewest", x <= np.quantile(x, 0.25))):
    line(f"  quarter with the {name} galaxies ({100 * x[k].mean():+.0f}%): gas {100 * gas(k):+.1f} +- {100 * left_out(gas, k):.1f}%")

line("\nTHE ARC IN THE NEWER SDSS LIST (Anand et al. 2021, limits as in arXiv 2402.07591)")
for r in read("newer_list.csv"):
    n, e = int(r["found_in_arc"]), float(r["expected_in_arc"])
    line(
        f"  {r['quasars']}: {n} found in the arc's volume, {e} expected, {n / e - 1:+.2f} +- {1 / np.sqrt(e):.2f}; largest group in the field: {r['largest_group']} clouds at RA {r['group_ra']}, Dec {r['group_dec']}"
    )

# ---------------------------------------------------------------- test 5
line("\nTEST 5, THE SAME RECIPE ELSEWHERE")
G = read("groups.csv")
rng = np.random.default_rng(1)
I = [rng.integers(len(G), size=len(G)) for _ in range(4000)]
for k, l in (("discovery", "discovery sightlines"), ("new", "new sightlines")):
    a, b = col(G, k + "_found"), col(G, k + "_expected")
    line(
        f"  {len(G)} groups of 20 or more, {l}: {a.sum():.0f} found, {b.sum():.1f} expected, excess {a.sum() / b.sum() - 1:+.3f} +- {np.std([a[i].sum() / b[i].sum() - 1 for i in I]):.3f}"
    )
x, y = col(G, "discovery_found") / col(G, "discovery_expected") - 1, col(G, "new_found") / col(G, "new_expected") - 1
big = col(G, "clouds") >= 40
line(
    f"  {(y > 1).sum()} keep an excess above +1; {(y > 0.5 * x).sum()} keep more than half of theirs ({((y > 0.5 * x) & big).sum()} of the {big.sum()} with 40 or more clouds)"
)
C = [r for r in G if float(r["galaxy_depth"]) > 0.25]
h, t = (col(C, f"galaxies_{v}") / col(C, f"galaxies_{v}_expected") - 1 for v in ("hull", "tube"))
line(
    f"  DESI galaxies in the {len(C)} covered groups: hull {h.mean():+.3f} +- {h.std() / np.sqrt(len(C)):.3f}, tube {t.mean():+.3f} +- {t.std() / np.sqrt(len(C)):.3f}"
)
K = read("chance_skies.csv")
anyof = 1.0
for z in sorted({r["z_low"] for r in K}):
    q, real = [r for r in K if r["z_low"] == z and r["sky"] != "real"], pick(K, z_low=z, sky="real")
    n = col(q, "like_the_arc")
    anyof *= np.exp(-n.mean())
    line(
        f"  slice from {z}: real sky {real['groups_20']} groups of 20+, {real['groups_40']} of 40+; {len(q)} skies of random clouds average {col(q, 'groups_20').mean():.1f} and {col(q, 'groups_40').mean():.1f}; one with as many clouds as the arc and as dense in {100 * (n > 0).mean():.1f}% of them, one that is also as long in {100 * (col(q, 'and_as_long') > 0).mean():.1f}%"
    )
q = [r for r in K if r["sky"] != "real"]
n, l = col(q, "like_the_arc") > 0, col(q, "and_as_long") > 0
line(
    f"  all {len(q)} skies: as many clouds and as dense in {n.sum()} ({100 * n.mean():.1f}%, 1 in {1 / n.mean():.0f}); also as long in {l.sum()} ({100 * l.mean():.1f}%, 1 in {1 / l.mean():.0f})"
)
line(f"  chance of at least one like the arc in the five slices together: {100 * (1 - anyof):.0f}%")

# ---------------------------------------------------------------- older giants
line("\nOLDER GIANTS")
for r in read("older_quasar_groups.csv"):
    line(
        f"  {r['structure']}, {r['test']}: {r['found']} found, {r['expected']} expected, {float(r['found']) / float(r['expected']) - 1:+.3f} +- {r['scatter']}"
    )
for r in read("hercules_corona_borealis.csv"):
    line(
        f"  Hercules-Corona Borealis circle against the rest of the northern sky, {r['test']}: {100 * float(r['excess']):+.1f} +- {100 * float(r['error']):.1f} %"
    )
for r in read("sloan_great_wall.csv"):
    s = f" +- {r['scatter']}" if r["scatter"] else ""
    line(
        f"  control, Sloan Great Wall, {r['volume']}: {r['weighted']} galaxies, {r['expected']} expected, {float(r['weighted']) / float(r['expected']) - 1:+.2f}{s}"
    )

# ---------------------------------------------------------------- the rings in galaxies
line("\nTHE RINGS IN THE SDSS LIST IN WHICH THEY WERE FOUND (Anand et al. 2021, limits as in arXiv 2402.07591)")
for r in read("rings_own_light.csv"):
    n, e = int(r["found"]), float(r["expected"])
    line(f"  {r['quasars']}: {r['region']}: {n} found, {e} expected, {n / e - 1:+.2f} +- {1 / np.sqrt(e):.2f}")

line("\nGIANT RING IN DESI GALAXIES (plan 3)")
D, RG, RP = read("ring_design.csv"), read("ring_galaxies.csv"), read("ring_random_places.csv")
for r in D:
    m = pick(RG, variant="main", region=r["region"])
    x0 = float(m["weighted"]) / float(m["expected"]) - 1
    q = [p for p in RP if p["region"] == r["region"]]
    ex = lambda rows: col(rows, "found") / col(rows, "expected") - 1
    parts = [
        [p for p in q if p["where"].endswith("at the ring")],
        [p for p in q if p["where"].startswith("mock") and p["where"].endswith("random place")],
        [p for p in q if p["where"].startswith("data") and float(p["deg_from_ring"]) > 25],
    ]
    s, claim = max(ex(p).std(ddof=1) for p in parts if p), float(r["clouds"]) / float(r["clouds_expected"]) - 1
    line(
        f"  {r['region']}: {r['clouds']} clouds, {r['clouds_expected']} expected, so {claim:+.2f}; DESI has seen {100 * float(r['share_seen_by_desi']):.0f}%: {m['galaxies']} galaxies, {x0:+.3f} +- {s:.3f}, 95% limit {x0 + 1.645 * s:+.2f}, {(claim - x0) / s:.1f} scatters below the claim"
    )

line("\nSDSS (eBOSS) RED GALAXIES (plan 4)")
SP = read("sdss_random_places.csv")
for r, d in zip(read("sdss_look.csv"), read("sdss_design.csv")):
    q = [p for p in SP if p["volume"] == r["volume"]]
    x0, s = float(r["excess"]), (col(q, "found") / col(q, "expected")).std()
    line(
        f"  {r['volume']}: seen {100 * float(d['share_seen']):.0f}%, {r['galaxies']} galaxies, {100 * x0:+.1f} +- {100 * s:.1f}% ({len(q)} random places), claimed {float(r['claimed']):+.2f}, {(float(r['claimed']) - x0) / s:.1f} scatters below; {'ruled out' if x0 + 3 * s < float(r['claimed']) else 'undecided'}"
    )

line("\nWEIGHED WITH THE COSMIC MICROWAVE BACKGROUND, AND IMAGING GALAXIES (plan 4)")
WP, scatter = read("weigh_random_places.csv"), {}
for r in read("weigh_look.csv"):
    kind = r["map"].replace("_PR3", "")  # the scatter of the main map is used for both
    x, a, c = (
        col([p for p in WP if p["volume"] == r["volume"] and p["map"] == kind], "extra_density"),
        float(r["extra_density"]),
        float(r["claimed"]),
    )
    s = scatter[r["volume"], kind] = x.std()
    word = (
        "control"
        if r["volume"] == "known_matter"
        else (
            "too weak to decide by itself"
            if c < 3 * s and a < 3 * s
            else "ruled out" if a + 3 * s < c else "confirmed" if a > 3 * s and abs(a - c) < 3 * s else "undecided"
        )
    )
    line(
        f"  {r['map']:12s} {r['volume']:27s} {a:+.3f} +- {s:.3f} ({len(x)} places), claimed {c:.2f}: {(c - a) / s:.1f} scatters below, 95% limit {a + 1.645 * s:+.2f}, {a / s:+.1f} from zero, {100 * (x >= a).mean():.1f}% of places higher: {word}"
    )
arc = 1.527e18 * float(
    pick(read("weigh_look.csv"), volume="Giant Arc", map="lensing")["extra_density"]
)  # mean matter in the hull of 4.16e7 Mpc3: 1.527e18 Suns
line(f"  extra mass in the arc's volume: {arc:.1e} +- {1.527e18 * scatter['Giant Arc', 'lensing']:.1e} Suns; claimed 2.1e18")

line("\nIS THE MATTER THAT GRAVITY SHOWS REALLY IN THE GIANTS? (three checks added after the look, lensing_checks.py)")
sight = read("line_of_sight.csv")
parts = [k for k in sight[0] if k.startswith(("galaxies", "quasars"))]
for v in dict.fromkeys(r["volume"] for r in sight):
    own, o = pick(sight, volume=v, place="own"), [r for r in sight if r["volume"] == v and r["place"] == "random"]
    f = lambda R: sum(col(R, k) for k in parts)
    a, p, s = float(own["lensing"]), f([own])[0], (col(o, "lensing") - f(o)).std(ddof=1)
    line(
        f"  {v:27s} lensing {a:+.2f}; galaxies and quasars from redshift 0.3 to 3 along this line of sight forecast {p:+.2f} (random places +- {f(o).std(ddof=1):.2f}); left over {a - p:+.2f} +- {s:.2f}"
    )
for r in read("lensing_channels.csv"):
    if "2018" not in r["channel"]:
        line(f"  {r['volume']:27s} {r['channel']:40s} {float(r['extra_density']):+.2f} +- {float(r['scatter']):.2f}")
for r in read("ring_sizes.csv"):
    line(
        f"  ring {float(r['size']):.2f} times as large: {float(r['extra_density']):+.2f} +- {float(r['error']):.2f}; a real ring, or a chance patch that reads as high at the claimed size, would give {float(r['if_the_ring_were_real']):+.2f}"
    )

# ---------------------------------------------------------------- second round (plan 5)
line("\nSECOND ROUND: OUR OWN SEARCH OF DESI'S RAW SPECTRA")
PURITY = 0.74  # share of its clouds that are real, from their iron lines
for v in ("hull", "tube"):
    for place, name in (("arc", "at the arc"), ("nearer", "nearer slice"), ("farther", "farther slice")):
        r, p = read(f"own_search_{v}_{place}.csv"), [q for q in read(f"own_search_places_{v}_{place}.csv") if float(q["deg_from_arc"]) > 25]
        n, e, x = float(r[0]["found"]), float(r[0]["expected"]), col(p, "found") / col(p, "expected") - 1
        s, a = x.std(), n / e - 1
        line(f"  {v}, {name}: {n:.0f} found, {e:.1f} expected, excess {a:+.3f} +- {s:.3f} ({len(p)} places); in real clouds {a / PURITY:+.2f} +- {s / PURITY:.2f}, 95% limit {(a + 1.645 * s) / PURITY:+.2f}; an excess of 1.0 would give {e * (1 + PURITY):.0f}, 1.3 {e * (1 + 1.3 * PURITY):.0f}; {(PURITY - a) / s:.1f} scatters below 1.0")
        for q in r[1:]:
            line(f"      {q['place']}: {q['found']} found, {float(q['expected']):.1f} expected")
line("  quasars that the discoverers used, behind the arc and behind the same outline elsewhere:")
for r in read("discovery_quasars.csv"):
    line(f"      {r['volume']}, {r['what']}: {float(r['at_the_arc']):.4g} against {float(r['elsewhere']):.4g} +- {float(r['scatter']):.2g}")
r = read("sdss_v.csv")[0]
line(f"  SDSS-V: {r['entries']} quasars, {r['new_quasars_beyond_the_slice']} new ones beyond the slice, {r['behind_hull']} behind the hull")

line("\nSIMULATED UNIVERSES")
for r in read("universes_against_real_groups.csv"):
    line(f"  {r['test']:10s} groups with at least {100 * float(r['covered_from']):.0f}% of their sightlines in DESI's map: real {100 * float(r['real_excess']):+.1f}% ({r['real_groups']}), simulated {100 * float(r['simulated_excess']):+.1f}% ({r['simulated_groups']}), scatter {100 * float(r['scatter']):.1f}%, {float(r['scatters_apart']):+.1f} apart")
for r in read("universes_how_often.csv"):
    line(f"  {r['clouds']}, {r['group']}, {r['where']}: {r['per_100_slice_skies']} +- {r['error']} in 100 slices of the northern sky")

line("\nTHE DISCOVERERS' OWN STATISTICS (own_statistics.py)")
line((T / "discoverers_tests.txt").read_text())

# ---------------------------------------------------------------- third round (plan 6)
line("\nTHIRD ROUND: THE GIANT RING AND THE BIG RING IN CLOUDS THEIR AUTHORS NEVER USED")
for r in read("rings_repaired.csv"):
    line(f"  {r['volume']}: {r['found']} found, {r['expected']} expected, {r['if_real']} if real; excess {float(r['excess']):+.2f} +- {float(r['scatter']):.2f}, claimed {r['claimed']}, {float(r['below_claim']):.1f} scatters below ({float(r['below_claim_if_real']):.1f} with the wider scatter of a real ring); {100 * float(r['share_of_real_rings_as_low']):.2f}% of real rings would show so few: {r['verdict']}")
for r in read("rings_fresh.csv"):
    word = r["verdict"] if r["volume"] == "Big Ring" else "with clouds that the authors had used after all, superseded"
    line(f"  as first counted, {r['volume']}: {r['found']} found, {r['expected']} expected, {r['if_real']} if real, excess {float(r['excess']):+.2f} +- {float(r['scatter']):.2f}: {word}")
for r in read("rings_joint.csv"):
    line(f"  one matter density, {r['set']}: {float(r['matter_excess']):+.2f} +- {float(r['error']):.2f}, 95% limit {float(r['limit_95']):+.2f}, the claim {r['claim']} lies {r['claim_below_by']} errors above it: {r['verdict']}; gravity reads {r['gravity_above_by']} errors higher")
for r in read("rings_turned_skies.csv"):
    line(f"  gravity: the highest of {'six' if r['only'] else 'eight'} readings reaches {r['highest_at_least']} scatters in {100 * float(r['share']):.1f}% of {r['skies']} turned skies")

line("\nTHE CONTROL")
P = read("control_patchworks.csv")
for m in dict.fromkeys(r["map"] for r in P):
    p = [r for r in P if r["map"] == m]
    n, e, s = col(p, "clouds"), col(p, "expected"), float(p[0]["scatter"])
    x = n.sum() / e.sum() - 1
    line(f"  dense balls chosen in {'the real sky' if m == 'real' else 'simulated map ' + m}: {n.sum():.0f} clouds, {e.sum():.0f} expected, {x:+.2f}, {x / s * np.sqrt(len(p)):+.1f} scatters; single patchworks {(n / e - 1).min() / s:+.1f} to {(n / e - 1).max() / s:+.1f}, median {np.median(n / e - 1) / s:+.1f}; galaxies {col(p, 'galaxies').sum() / col(p, 'galaxies_expected').sum() - 1:+.2f}")
p = [r for r in P if r["map"] != "real"]
line(f"  all simulated maps: {col(p, 'clouds').sum():.0f} clouds, {col(p, 'expected').sum():.0f} expected")
for r in read("control_superclusters.csv"):
    line(f"  system {r['system']} at RA {r['ra']}, Dec {r['dec']}, z {r['z']}, {r['length_mpc']} Mpc long, {r['volume']}: {r['found']} DESI galaxies, {r['expected']} expected, {float(r['excess']):+.2f} +- {float(r['scatter']):.2f}, {r['sigmas']} scatters")

line("\nTHE 350 MPC READING, BLIND TO PATCHY COVERAGE")
for r in read("scale350_clouds.csv"):
    line(f"  {r['sample']}: {r['clouds']} clouds, {r['at_350']} at 350 Mpc, as high in {100 * float(r['share_350']):.0f}% of random skies; best of three scales {100 * float(r['best_of_three']):.0f}%")
F = read("scale350_fields.csv")
line(f"  {len(F)} other places: share at 350 Mpc as small as at home in {100 * (col(F, 'share_350') <= 0.0912).mean():.0f}%, best of three as small in {100 * (col(F, 'best_of_three') <= 0.166).mean():.0f}%")
g = read("scale350_galaxies.csv")
line(f"  DESI's galaxies there: power {float(g[0]['power_350']):.2g}, higher in {sum(float(r['power_350']) > float(g[0]['power_350']) for r in g[1:])} of {len(g) - 1} simulated universes; in step with the clouds {float(g[0]['in_step']):.2f}, as much in {100 * float(g[0]['share_random_as_high']):.1f}% of random skies and {100 * float(g[0]['share_simulated_as_high']):.0f}% of simulated ones")
