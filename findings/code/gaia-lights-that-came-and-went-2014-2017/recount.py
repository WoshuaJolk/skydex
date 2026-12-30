"""Counts the numbers of the entry again from the tables here. Plain Python 3, no packages, no network, a few seconds.
python3 recount.py              all numbers
python3 recount.py RA DEC       which of the 754 lights stand within 10 arcseconds of a place (degrees)
python3 recount.py NUMBER       looks up a Gaia DR4 number"""
import csv, math, os, random, statistics, sys
HERE = os.path.dirname(os.path.abspath(__file__))

def read(name):
    with open(os.path.join(HERE, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

LIGHTS = read("lights-754.csv"); show = lambda r: ", ".join(f"{k} {v}" for k, v in r.items() if v)
if len(sys.argv) == 2 and sys.argv[1].isdigit():
    q = [r for r in LIGHTS if r["gaia_dr4_source_id"] == sys.argv[1]]; print(show(q[0]) if q else "This number is not among the 754 lights."); sys.exit()
if len(sys.argv) > 1:
    try: ra, dec = map(float, sys.argv[1:])
    except ValueError: sys.exit(__doc__)
    hits = 0
    for r in LIGHTS:
        x = ((float(r["ra"]) - ra + 180) % 360 - 180) * math.cos(math.radians(dec)); d = 3600 * math.hypot(x, float(r["dec"]) - dec)
        if d <= 10:
            hits += 1; print(f"{d:.1f} arcseconds away:", show(r))
    print(hits, "of the 754 lights within 10 arcseconds"); sys.exit()

# ---- the rule, applied to Gaia's measurements ----
def visits(points):
    """passes at most 1.5 days apart are one visit: mean day, middle brightness"""
    groups = []
    for t, g in sorted(points):
        if groups and t - groups[-1][-1][0] <= 1.5: groups[-1].append((t, g))
        else: groups.append([(t, g)])
    return [(statistics.fmean(t for t, _ in q), statistics.median(g for _, g in q)) for q in groups]

def line(t, seen):
    """straight line between the sightings"""
    for (a, x), (b, y) in zip(seen, seen[1:]):
        if a <= t <= b: return x + (y - x) * (t - a) / (b - a)

def fading(points, empty, before, after, strict=False):
    """True if the light curve fits the rule 'one fading light'. The search rounded before it compared; strict: without rounding"""
    r = (lambda x, n: x) if strict else round
    seen = sorted(points); days = seen[-1][0] - seen[0][0]; V = visits(points)
    hit = sum(g < 20.5 for _, g in seen); missed = sum(line(t, seen) < 20.5 for t in empty)      # fainter light Gaia misses now and then
    share = hit / (hit + missed) if hit + missed >= 4 else len(seen) / (len(seen) + len(empty))
    if before + after < 10 or len(V) < 3 or r(share, 2) < .55 or r(days, 1) > 400: return False
    top = min(range(len(V)), key=lambda i: V[i][1]); down, up = [g for _, g in V[top:]], [g for _, g in V[:top + 1]][::-1]
    again = max(max(max(q[:i + 1]) - g for i, g in enumerate(q)) for q in (down, up))      # brighter again on the way down, fainter on the way up
    q = V[top:]
    if len(q) < 2 or q[-1][0] - q[0][0] <= 5: return False
    mt, mg = statistics.fmean(t for t, _ in q), statistics.fmean(g for _, g in q)
    slope = sum((t - mt) * (g - mg) for t, g in q) / sum((t - mt) ** 2 for t, _ in q)
    return r(again, 2) <= .2 and .003 <= r(slope, 4) <= .060

seen, empty = {}, {}
for r in read("measurements.csv"):
    if r["g"]: seen.setdefault(r["light"], []).append((float(r["day"]), float(r["g"])))
    else: empty.setdefault(r["light"], []).append(float(r["day"]))
way, exact, dropped = {}, {}, []
word = lambda f, back: "only forward" if f and not back else "only backward" if back and not f else "both ways" if f else "neither"
for r in read("empty-looks.csv"):
    n = r["light"]; b, a = int(r["passes_before"]), int(r["passes_after"]); p, e = seen[n], empty.get(n, [])
    turned = [(-t, g) for t, g in p], [-t for t in e], a, b; f = fading(p, e, b, a); way[n] = word(f, fading(*turned))
    s = fading(p, e, b, a, True); exact[n] = word(s, fading(*turned, True)); dropped += [n] * (f and not s)
    assert f == (r["word"] == "one fading light"), n      # the table says the same

print("1. THE LIGHTS")
n = len(LIGHTS); lists = [r["stands_in"] for r in LIGHTS]; none = lists.count("none of the lists asked")
print(f"  one fading light: {n}, in a table compared on 29 December 2026: {n - none}, in none of the lists asked: {none}")
for name in ("Fazal", "Gathright", "Lang"): print(f"    in {name}'s: {sum(name in x for x in lists)}")
print(f"    in two: {sum('Fazal' in x and 'Lang' in x for x in lists)}")
peak = [float(r["peak_g"]) for r in LIGHTS]; box = lambda g: 0 if g < 18.5 else 1 if g < 19.5 else 2; BOX = ["brighter than 18.5", "18.5 to 19.5", "fainter than 19.5"]
print(f"  brightest measurement: middle {statistics.median(peak):.1f}, " + ", ".join(f"{BOX[b]}: {sum(box(g) == b for g in peak)}" for b in range(3)))
print(f"  first seen {min(r['first_seen'] for r in LIGHTS)} to {max(r['first_seen'] for r in LIGHTS)}, days between first and last sighting: middle {statistics.median(float(r['days']) for r in LIGHTS):.1f}")
gal = [float(r["galaxy_arcsec"]) if r["galaxy_arcsec"] else 99 for r in LIGHTS]; ring, inner = sum(2 < g <= 15 for g in gal), sum(g <= 2 for g in gal)
print(f"  galaxy 2 to 15 arcseconds away: {ring} = {100 * ring / n:.0f} in 100, within 2 arcseconds of a galaxy's middle: {inner} = {100 * inner / n:.0f} in 100")
print(f"  three visits only: {sum(r['visits'] == '3' for r in LIGHTS)}")
for text in ("known quasar or radio source here", "perhaps a known quasar", "Gaia's computers: erupting double star (CV)", "Gaia's computers lean to a quasar", "three visits only", "near a galaxy's center", "fits with time turned around too", "color is a fault"): print(f"    caution '{text}': {sum(text in r['caution'] for r in LIGHTS)}")
print(f"    without any caution: {sum(not r['caution'] for r in LIGHTS)}, of these in none of the lists asked: {sum(not r['caution'] and r['stands_in'].startswith('none') for r in LIGHTS)}")
print(f"  asked with the Dark Energy Camera by others: {sum(bool(r['dark_energy_camera']) for r in LIGHTS)}, light seen: {sum('seen' in r['dark_energy_camera'] for r in LIGHTS)}")

print("\n2. TIME TURNED AROUND (the missed test), from Gaia's measurements")
count = {w: sum(x == w for x in way.values()) for w in ("only forward", "both ways", "only backward", "neither")}; F, B = count["only forward"], count["only backward"]
print("  " + ", ".join(f"{k}: {v}" for k, v in count.items()) + f"; only forward and both ways together: {F + count['both ways']}")
print(f"  seven times the backward ones: {7 * B}, allowed: a quarter of {F} = {F // 4}. " + ("Passed" if 7 * B <= F / 4 else "Missed: we can't tell how many are false"))
span = {m: max(t for t, _ in p) - min(t for t, _ in p) for m, p in seen.items()}
for w in ("only forward", "both ways", "only backward"): print(f"    {w}: middle length {statistics.median(span[m] for m in way if way[m] == w):.0f} days")

x = {w: sum(v == w for v in exact.values()) for w in count}
print(f"  without rounding before the comparison: {len(dropped)} of {n} drop out; " + ", ".join(f"{k}: {v}" for k, v in x.items()) + f"; 7 x {x['only backward']} = {7 * x['only backward']}, allowed {x['only forward'] // 4}: " + ("passed" if 7 * x["only backward"] <= x["only forward"] / 4 else "missed, too"))

print("\n3. BESIDE GALAXIES")
G = {}
for r in read("groups.csv"): G.setdefault(r["group"], []).append([int(r[k]) for k in ("lights", "galaxy_2_to_15_arcsec", "galaxy_within_2_arcsec")])
for k, v in G.items(): print(f"  {k}: " + ", ".join(f"{100 * x[1] / x[0]:.0f} in 100 ({x[1]} of {x[0]})" for x in v) + f"; within 2 arcseconds {100 * sum(x[2] for x in v) / sum(x[0] for x in v):.0f} in 100")
ours, known, listed, moved = (next(v for k, v in G.items() if k.startswith(t)) for t in ("one fading", "known", "lights of this search", "the 1,692"))
assert [[sum(box(g) == b for g in peak), sum(box(g) == b and 2 < d <= 15 for g, d in zip(peak, gal)), sum(box(g) == b and d <= 2 for g, d in zip(peak, gal))] for b in range(3)] == ours

def share(u, k, m):
    """in each brightness group: (ours beside a galaxy - by chance - centers measured badly) / (known ones beside a galaxy - by chance)"""
    c = m[1] / m[0]; return sum(x[0] * (x[1] / x[0] - c - .23 * x[2] / x[0]) / (y[1] / y[0] - c) for x, y in zip(u, k)) / sum(x[0] for x in u)

def draw(x):
    """the same number of lights, drawn again by lot"""
    n, r, i = x; q = [random.random() * n for _ in range(n)]; return [n, sum(v < r for v in q), sum(r <= v < r + i for v in q)]
random.seed(1)
print(f"  known exploding stars, weighted to our brightnesses: {100 * sum(x[0] * y[1] / y[0] for x, y in zip(ours, known)) / n:.0f} in 100")
for name, k in (("known exploding stars", known), ("listed lights of this search", listed)):
    s = share(ours, k, moved[0]); z = sorted(share([draw(x) for x in ours], [draw(x) for x in k], draw(moved[0])) for _ in range(2000)); a, b = z[50], z[1949]
    print(f"  behave like {name}: {100 * s:.0f} in 100 ({100 * a:.0f} to {100 * b:.0f}) = {s * n:.0f} of {n} (about {a * n:.0f} to {b * n:.0f}, drawn by lot)")

print("\n4. THE TESTS AND WHAT THE SEARCH FINDS")
T = [(r["part"], r["what"], int(r["count"]), int(r["of"]), r["mark"]) for r in read("counts.csv")]
for part, what, k, m, mark in T: print(f"  {part}: {what}: " + (f"{k} on {m} pieces = {k / m:.2f} a piece" if part.startswith("pieces") else f"{k} of {m} = {100 * k / m:.1f} in 100") + (f" (mark: {mark})" if mark else ""))
assert sum(k for p, _, k, _, _ in T if p == "sorting") == 1692 and 1495 - 307 == 1188
print(f"  found in all: 86 of 1188 = {100 * 86 / 1188:.0f} in 100")
C = read("reading-90.csv"); real = {"one fading light": "real", "came and went": "real", "false": "false"}; D = [r for r in C if r["answer_of_the_reader"] in ("real", "false")]
O = [r for r in C if r["what_it_is"].startswith("in no list") and r["word_of_the_rule"] == "one fading light"]
print(f"  reading without names: {len(D)} of {len(C)} decided, {sum(real.get(r['word_of_the_rule']) == r['answer_of_the_reader'] for r in D)} of {len(D)} agree with the rule, ours read as real: {sum(r['answer_of_the_reader'] == 'real' for r in O)} of {len(O)}")
