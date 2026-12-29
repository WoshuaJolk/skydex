"""Counts the numbers of the entry again from the tables here. Plain Python 3, no packages, no network, a second.
python3 recount.py"""
import csv, math, os
HERE = os.path.dirname(os.path.abspath(__file__))

def read(name):
    with open(os.path.join(HERE, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def slope(days, light, error, per=70.0):
    """straight line through the logarithm of the light; each picture counts by its own error and 3 in 100 of scatter. Returns the gain in 70 days and its error"""
    w = [1 / ((e / l) ** 2 + .03 ** 2) for l, e in zip(light, error)]
    m = sum(a * t for a, t in zip(w, days)) / sum(w)
    q = sum(a * (t - m) ** 2 for a, t in zip(w, days))
    return per * sum(a * (t - m) * math.log(l) for a, t, l in zip(w, days, light)) / q, per / math.sqrt(q)

light, winter, line, ground, published = (read(n + ".csv") for n in ("light", "winter-test", "hydrogen", "ground", "published"))
limit = {r["name"]: float(r["value"]) for r in read("limits.csv")}
LY = 35e6 / 206265   # light-years in one arcsecond at 35 million light-years

print("1. THE LIGHT (microjansky)")
for band in ("F555W", "F814W"):
    q = sorted((r for r in light if r["filter"] == band), key=lambda r: float(r["mjd"]))
    for r in q:
        ab = 23.9 - 2.5 * math.log10(float(r["ujy"]))
        assert abs(ab - float(r["ab_mag"])) < .006, r
    a = next(r for r in q if r["date"] == "2020-12-02"); b = q[-1]
    g = float(b["ujy"]) / float(a["ujy"]); e = g * math.hypot(float(a["error"]) / float(a["ujy"]), float(b["error"]) / float(b["ujy"]))
    ways = [float(r["growth"]) for r in ground if r["filter"] == band]
    print(f"  {band}: {a['ujy']} +- {a['error']} on {a['date']}, {b['ujy']} +- {b['error']} on {b['date']}: grew {g:.1f} +- {e:.1f} times; with {len(ways)} ways to take away the ground {min(ways):.1f} to {max(ways):.1f}")
    for p in published:
        if p["filter"] == band and p["ujy"]:
            o = next(r for r in q if r["date"] == p["date"])
            print(f"     {p['date']}: published {p['magnitude']} magnitudes (Vega) = {p['ujy']}; ours {o['ujy']}, {100 * (1 - float(o['ujy']) / float(p['ujy'])):.0f} in 100 lower")
later = max(float(r["distance_from_place_arcsec"]) for r in light if r["date"] > "2020"); first = max(float(r["distance_from_place_arcsec"]) for r in light if r["date"] < "2020")
print(f"  place: later pictures within {later:.4f} arcseconds = {later * LY:.1f} light-years; yellow-green picture of 2019 {first:.4f} = {first * LY:.1f} light-years")

print("\n2. THE TEST: ten pictures of one winter")
t = [float(r["day"]) for r in winter]; c = [float(r["core_ujy"]) / math.exp(float(r["common_shift_ln"])) for r in winter]
assert all(abs(x - float(r["corrected_core_ujy"])) < .002 for x, r in zip(c, winter))
s, e = slope(t, c, [float(r["core_error"]) / math.exp(float(r["common_shift_ln"])) for r in winter])
print(f"  gain in 70 days {s:.3f} +- {e:.3f} in the logarithm = {100 * math.expm1(s):.0f} in 100; limit {limit['gain_70_days_ln']:.3f}: {'BRIGHTER' if s > limit['gain_70_days_ln'] else 'no change shown'}")

print("\n3. THE HYDROGEN FILTER (core of the point)")
L = {r["picture"]: (float(r["core_ujy"]), float(r["core_error"])) for r in line}; W = {r["picture"]: float(r["width_angstrom"] or 0) for r in line}
n, a, b = (L[k][0] for k in ("ifab38020", "ifab01070", "ifab01030"))
y = math.log(n) - .55 * math.log(a) - .45 * math.log(b) - limit["line_color_a"] - limit["line_color_b"] * math.log(a / b)
print(f"  {n:.0f} in the filter, {a:.1f} and {b:.1f} beside it: {math.exp(y):.0f} times (color taken into account); 99 of 100 ordinary points stay below {math.exp(limit['line_excess_ln']):.1f}")
now = (n - math.sqrt(a * b)) * W["ifab38020"]; k = W["j8mx02010"] / limit["f658n_over_f657n"]; old, err = L["j8mx02010"][0] * k, L["j8mx02010"][1] * k
print(f"  line light (microjansky x angstrom): 2003 {old:.0f} +- {err:.0f}, 2024 {now:.0f}; 2003 plus twice its error is {100 * (old + 2 * err) / now:.1f} in 100 of 2024 (mark: below 25)")

print("\n4. THE SECOND MEASUREMENT, WITHOUT NAMES")
G = read("nameless-growth.csv"); num = lambda r, k: float(r[k]) if r[k] else float("nan")
grew = lambda r, band: num(r, f"measured_{band}_sep2024") / num(r, f"measured_{band}_2020"); true = lambda r, band: num(r, f"planted_{band}_sep2024") / num(r, f"planted_{band}_2020")
q = [r for r in G if r["what_it_was"] in ("planted, steady", "planted, doubles", "planted, grows sixfold")]
ok = sum(all(abs(grew(r, x) / true(r, x) - 1) <= .2 for x in ("f555w", "f814w")) for r in q)
print(f"  planted growths within 20 in 100, both colors: {ok} of {len(q)} (8 needed)")
sn = next(r for r in G if r["what_it_was"] == "the supernova")
for x in ("f555w", "f814w"):
    six = [true(r, x) / grew(r, x) for r in G if r["what_it_was"] == "planted, grows sixfold"]
    first = [num(r, f"measured_{x}_2020") - num(r, f"planted_{x}_2020") for r in G if r[f"planted_{x}_2020"]]
    print(f"  {x.upper()}: December 2020 {num(sn, f'measured_{x}_2020'):.1f} +- {num(sn, f'error_{x}_2020'):.1f}, September 2024 {num(sn, f'measured_{x}_sep2024'):.1f} +- {num(sn, f'error_{x}_sep2024'):.1f}: grew {grew(sn, x):.1f} times (more than 3 needed); planted sixfold points really grew {min(six):.2f} to {max(six):.2f} times what it found, so about {grew(sn, x) * sum(six) / len(six):.1f}; planted points in 2020 came out {min(first):+.1f} to {max(first):+.1f} off")
Q = {}
for r in read("nameless-winter.csv"):
    Q.setdefault(r["what_it_was"], []).append(slope(t, [float(r[f"ujy_{i}"]) for i in range(1, 11)], [float(r[f"error_{i}"]) for i in range(1, 11)])[0])
z = Q["planted, steady"] + Q["ordinary point"]; m = sum(z) / len(z); bar = m + 2 * math.sqrt(sum((x - m) ** 2 for x in z) / (len(z) - 1))
up = lambda k: sum(x > bar for x in Q[k]); mid = lambda v: (sorted(v)[(len(v) - 1) // 2] + sorted(v)[len(v) // 2]) / 2
print(f"  winter: bar {bar:.3f}; planted +25 in 100 above it {up('planted, +25 in 100')} of 10 (8 needed), +12 in 100 {up('planted, +12 in 100')} of 10, steady points {sum(x > bar for x in z)} of {len(z)} (highest {max(z):.3f})")
print(f"  the supernova {Q['the supernova'][0]:.3f}; planted +25 in 100 (0.223) comes out as {mid(Q['planted, +25 in 100']):.2f}, so it gained about {100 * math.expm1(Q['the supernova'][0] * math.log(1.25) / mid(Q['planted, +25 in 100'])):.0f} in 100")

print("\n5. OTHER WAVELENGTHS, told without a test")
O = {r["filter"]: r for r in read("other-wavelengths.csv")}
print("  " + ", ".join(f"{r['microns']} microns {r['all_light_ujy']}" for r in O.values()))
print(f"  Webb, core of the point: 1.87 over 1.5 microns = {float(O['F187N']['core_ujy']) / float(O['F150W']['core_ujy']):.1f}")

print("\n6. SLOW GAS: the spectra (light at the place, less the galaxy's light beside it)")
H0, C = 6562.80 * 1.003793, 299792.0   # hydrogen's line as Messier 77's speed shifts it, in angstrom; speed of light in km/s
rule = read("spectrum-rule.csv"); S = read("spectra.csv"); mean = lambda v: sum(v) / len(v)
for r in rule[:3]:
    p = [(float(x["angstrom"]), float(x["ujy_" + r["date"].replace("-", "_")])) for x in S]
    q = [(a - H0, y) for a, y in p if 6405 <= a < 6450 or 6790 <= a < 6850]           # beside the lines
    mx, my = mean([a for a, _ in q]), mean([y for _, y in q]); k = sum((a - mx) * (y - my) for a, y in q) / sum((a - mx) ** 2 for a, _ in q)
    e = [((a / H0 - 1) * C, y - my - k * (a - H0 - mx)) for a, y in p]
    blue, red = mean([y for v, y in e if -5000 < v < -1800]), mean([y for v, y in e if 2200 < v < 4650])
    print(f"  {r['date']}: wings {blue:.1f} blue, {red:.1f} red; in the table {float(r['wing_blue_ujy']):.1f} and {float(r['wing_red_ujy']):.1f}, limits {float(r['limit_blue_ujy']):.1f} and {float(r['limit_red_ujy']):.1f} (largest of {r['other_places']} other places): {r['word']}")
for r in rule[3:]:
    print(f"  {r['date']}, afterwards, starlight and skirt taken off: {float(r['wing_blue_ujy']):.1f} and {float(r['wing_red_ujy']):.1f}, largest elsewhere {float(r['limit_blue_ujy']):.1f} and {float(r['limit_red_ujy']):.1f}")
Z = read("spectrum-lines.csv"); ours = [r for r in Z if not r["way"].startswith("second")]; ratio = [float(r["nitrogen_over_hydrogen"]) for r in ours]
share = lambda r: 1 / (1 + float(r["hydrogen_6563"]) / (float(r["nitrogen_6583"]) * 4 / 3))    # the weaker nitrogen line always has a third of the stronger one's light
own = [float(r["hydrogen_width_kms"]) for r in ours if r["way"].startswith("hydrogen with")]
print(f"  October 2022, {len(ours)} fits: nitrogen (6583) over hydrogen {min(ratio):.1f} to {max(ratio):.1f}, second measurement {float(Z[-1]['nitrogen_over_hydrogen']):.1f}; both nitrogen lines give {100 * min(map(share, ours)):.0f} to {100 * max(map(share, ours)):.0f} in 100 of the light of the three")
print(f"  hydrogen's width {min(own):.0f} to {max(own):.0f} km/s, second measurement {Z[-1]['hydrogen_width_kms']}")
Q = {(r["gas"], r["line_angstrom"]): [float(r[x]) for x in ("at_the_place", "scatter_at_other_places", "galaxy_beside_it_same_area")] for r in read("other-lines-2022.csv")}
s1, s2, h = Q["sulfur", "6716"], Q["sulfur", "6731"], Q["hydrogen", "6563"]; a, da = (s1[0] + s2[0]) / h[0], math.hypot(s1[1], s2[1]) / h[0]
print(f"  sulfur over hydrogen: {a:.2f} +- {da:.2f} at the place, {(s1[2] + s2[2]) / h[2]:.2f} beside it; stronger nitrogen line over hydrogen beside it {Q['nitrogen', '6583'][2] / h[2]:.1f}")
for r in read("cloud-2003.csv"):
    v, e, x = (float(r[k]) for k in ("ujy_at_the_place", "error", "expected_from_a_steady_cloud"))
    print(f"  October 2003, circle of {r['circle_arcsec']} arcseconds: {v:.0f} +- {e:.0f}, a steady cloud would give {x:.0f}: {'out' if v + 2 * e < x / 3 else 'not out'}")

print("\n7. THE SPECTRA WITHOUT NAMES")
N = read("nameless-spectra.csv"); word = lambda k, w: sum(r["word"] == w for r in N if r["what_it_was"] == k); many = lambda k: sum(r["what_it_was"] == k for r in N)
print(f"  {len(N)} sheets; slow ones called slow {word('planted, slow', 'slow')} of {many('planted, slow')}, fast ones called fast {word('planted, fast', 'fast')} of {many('planted, fast')} (15 of the 18 needed); empty ones called a source {sum(r['source'] == 'yes' for r in N if r['what_it_was'] == 'empty place')} of {many('empty place')} (at most 2)")
print(f"  a wide part under narrow lines was seen in {sum(r['wide_part_seen'] == 'yes' for r in N if r['planted_wide_part_ujy'])} of {sum(bool(r['planted_wide_part_ujy']) for r in N)}")
for r in N:
    if r["what_it_was"] == "the supernova":
        print(f"  the supernova on {r['spectrum_of']}: source {r['source']}, {r['word']}, at most {r['width_highest']} km/s, wide part: {r['wide_part_seen']}")
