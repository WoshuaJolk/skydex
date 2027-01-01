"""Counts the numbers of the entry again. Plain Python 3, no packages, no network:   python3 check.py   (some seconds)

first-measurement.csv  light of Kondojiro in 51 pictures of SPHEREx, as the find was made
recount.csv            the same pictures and 17 more, measured by another agent with another program
pictures.json          small pictures with the body and of the same places without it
visits.csv             all looks at all bodies of the search, without names
planted.csv            invented glows that were put into real pictures
The last lines compare the results with the numbers printed in the entry."""
import csv, json, math, os
from statistics import median

HERE = os.path.dirname(os.path.abspath(__file__))
KM, AU, HC, C = 725.27, 1.496e13, 1.98645e-16, 2.99792458e14      # km per arcsecond at the Earth's distance; cm; erg cm; micrometers/s
table = lambda name: list(csv.DictReader(open(os.path.join(HERE, name))))
trapezoid = lambda y, x: sum((y[i] + y[i + 1]) * (x[i + 1] - x[i]) / 2 for i in range(len(x) - 1))
TEST = []


def say(text, value, printed, off):
    ok = abs(value - printed) <= off
    TEST.append(ok)
    print(f"  {text}: {value:.3g} (entry {printed:g}){'' if ok else '   <-- DIFFERS'}")


# --- warm rock: a dark ball in sunlight, 32.9 km wide, reflects 4.4 in 100 (Licandro and others 2016), every spot as warm as its sunlight makes it
def planck(color, T):
    n = C / color
    return 2 * 6.62607e-34 * n ** 3 / 2.99792458e8 ** 2 / math.expm1(14387.77 / (color * T))


def rock(color, sun, earth, wide=32900.0, white=0.044):
    "millijansky"
    top = (1361 / sun ** 2 * 0.98 / (0.95 * 0.9 * 5.6704e-8)) ** 0.25
    heat = sum(planck(color, max(20.0, top * math.cos(math.radians(a)) ** 0.25)) * math.cos(math.radians(a)) * math.sin(math.radians(a)) for a in [i + 0.5 for i in range(90)]) * math.radians(1)
    heat *= 0.95 * 2 * math.pi * (wide / 2 / (earth * 1.496e11)) ** 2 * 1e29
    sunlight = math.pi * planck(color, 5772.0) * (6.957e8 / 1.496e11) ** 2 * 1e29
    return heat + 1.5 * white * 0.5 * sunlight * (wide / 2 / 1.496e11 / sun / earth) ** 2


# --- carbon dioxide and carbon monoxide: rows of lines at T kelvin, seen through a color filter with this full width
def lines(gas, T):
    n0, up, low, step = {"CO2": (2349.143, 0.38714, 0.39022, 2), "CO": (2143.27, 1.9050, 1.9225, 1)}[gas]
    lifted, L = {}, []
    for J in range(0, 100, step):                                 # sunlight lifts a molecule from level J to J + 1 or J - 1 ...
        w = math.exp(-1.4388 * low * J * (J + 1) / T)
        lifted[J + 1] = lifted.get(J + 1, 0.0) + w * (J + 1)
        if J:
            lifted[J - 1] = lifted.get(J - 1, 0.0) + w * J
    for u, w in lifted.items():                                   # ... and from there, level u, it glows, falling to u + 1 or u - 1 (corrected on 1 January 2027)
        L.append((1e4 / (n0 + up * u * (u + 1) - low * (u + 1) * (u + 2)), w * (u + 1) / (2 * u + 1)))
        if u:
            L.append((1e4 / (n0 + up * u * (u + 1) - low * (u - 1) * u), w * u / (2 * u + 1)))
    s = sum(w for _, w in L)
    return [(l, w / s) for l, w in L]


def shown(gas, T, color, width):
    "millijansky in a picture for a band light of 1 erg/s/cm2"
    s = width / 2.3548
    x = [color + (i - 200) / 200 * 5 * s for i in range(401)]
    seen = [math.exp(-0.5 * ((q - color) / s) ** 2) for q in x]
    nu = [C / q for q in x]
    under = abs(trapezoid([a * b for a, b in zip(seen, x)], nu))
    return sum(w * l * math.exp(-0.5 * ((l - color) / s) ** 2) for l, w in lines(gas, T)) / under / 1e-26


# --- how much gas: even outflow, 0.8 km/s / sqrt(sun); a molecule lives 5.0e5 s * sun^2 and sends 2.6e-3 / sun^2 photons a second (as in Mommert and others 2014)
def cloud_in_circle(sun, earth, held=0.788):
    """molecules in the circle of 12.3 arcseconds for a leak of one a second. held: what is left after the telescope's blur and
    after the cloud's own light in the sky ring is taken off (from the telescope's star shape; not calculated here)"""
    v, rho = 0.8 / math.sqrt(sun), 12.3 * KM * earth
    return held * 2 * math.pi * rho / (4 * v)


def leak(light, sun, earth):
    "molecules a second for a band light in erg/s/cm2"
    return light * 4 * math.pi * (earth * AU) ** 2 / (2.6e-3 / sun ** 2 * HC / 4.26e-4) / cloud_in_circle(sun, earth)


KG = 44 * 1.66054e-27


def above_rock(P, lo, hi, beside):
    "P: (color, light, error, rock). -> height of the rock, its error, misfit, light above it at lo to hi, its error"
    side = [p for p in P if beside(p[0])]
    s = sum(r * r / e ** 2 for _, _, e, r in side)
    h = sum(l * r / e ** 2 for _, l, e, r in side) / s
    chi = sum(((l - h * r) / e) ** 2 for _, l, e, r in side)
    on = [p for p in P if lo < p[0] < hi]
    w = sum(1 / e ** 2 for _, _, e, _ in on)
    x = sum((l - h * r) / e ** 2 for _, l, e, r in on) / w
    return h, s ** -0.5, chi, len(side), x, math.hypot(w ** -0.5, s ** -0.5 * sum(r / e ** 2 for _, _, e, r in on) / w), len(on)


def main():
    side = lambda c: 4.0 < c < 4.19 or 4.33 < c < 4.43
    visits = {"June 2025": (60830, 60880), "April 2026": (61140, 61180), "September 2026": (61280, 61300)}
    print("1. The find: first measurement, light above warm rock at 4.23 to 4.29 micrometers (millijansky)")
    F = [r for r in table("first-measurement.csv") if r["light_mJy"]]
    for v, x, e in (("June 2025", 2.50, 0.11), ("April 2026", 3.69, 0.34), ("September 2026", 3.08, 1.15)):
        a, b = visits[v]
        q = above_rock([(float(r["color_um"]), float(r["light_mJy"]), float(r["error_mJy"]), float(r["rock_model_mJy"])) for r in F if a < float(r["day_MJD"]) < b], 4.23, 4.29, side)
        print(f"  {v}: {q[4]:.2f} +- {q[5]:.2f}, {q[4] / q[5]:.1f} errors, {q[6]} in the band, {q[3]} beside it")
        say("light", q[4], x, 0.006), say("error", q[5], e, 0.006)

    print("2. The recount by another agent, with a rock of known size")
    R = [r for r in table("recount.csv")]
    D = {}
    for r in R:
        if not r["bad_pixel"]:
            sky, es = float(r["same_place_without_mjy"] or 0), float(r["its_error_mjy"] or 0)
            c, s, d = float(r["color_um"]), float(r["sun_au"]), float(r["earth_au"])
            D.setdefault("June 2025" if r["visit"] == "July 2025" else r["visit"], []).append((c, float(r["light_mjy"]) - sky, math.hypot(float(r["error_mjy"]), es), rock(c, s, d), float(r["width_um"]), r["visit"]))
    for v, x, e in (("June 2025", 2.32, 0.13), ("April 2026", 3.68, 0.24)):
        q = above_rock([p[:4] for p in D[v]], 4.23, 4.29, side)
        print(f"  {v}: {q[4]:.2f} +- {q[5]:.2f}, {q[4] / q[5]:.1f} errors; rock {q[0]:.2f} +- {q[1]:.2f} times the calculated one, misfit {q[2]:.1f} for {q[3] - 1}")
        say("light", q[4], x, 0.015), say("error", q[5], e, 0.015)

    print("3. The whole curve of June 2025, 4.0 to 4.94 micrometers")
    J = [(c, l, math.hypot(e, 0.08 * r), r, w) for c, l, e, r, w, v in D["June 2025"] if v == "June 2025"]          # 8 in 100: the body turns
    free = lambda c: not 4.2 < c < 4.32 and not 4.59 < c < 4.73
    h, eh, chi, n, _, _, _ = above_rock([p[:4] for p in J], 4.23, 4.29, free)
    print(f"  {len(J)} pictures; rock {h:.2f} times the calculated one, misfit {chi:.1f} for {n - 1}")
    say("pictures", len(J), 28, 0)
    for c, l, e, r, w in J:
        if 4.2 < c < 4.32:
            print(f"    {c:.3f}: {l - h * r:+.2f} +- {e:.2f} above the rock")
    best = {}
    for T in range(20, 205, 5):
        p = [(shown("CO2", T, c, w), l - h * r, e) for c, l, e, r, w in J if c < 4.33]
        A = sum(a * y / e ** 2 for a, y, e in p) / sum(a * a / e ** 2 for a, y, e in p)
        best[T] = (sum(((y - A * a) / e) ** 2 for a, y, e in p), A)
    T = min(best, key=best.get)
    near = [t for t in best if best[t][0] < best[T][0] + 4]
    print(f"  the glow fits carbon dioxide of {T} kelvin (within two errors {min(near)} to {max(near)}), misfit {best[T][0]:.1f} for {len(p) - 2}")
    say("temperature", T, 90, 10)
    band = best[T][1]
    p = [(shown("CO", 50, c, w), l - h * r, e) for c, l, e, r, w in J if 4.59 < c < 4.73]
    s = sum(a * a / e ** 2 for a, y, e in p)
    co = sum(a * y / e ** 2 for a, y, e in p) / s
    print(f"  carbon monoxide: {100 * co / band:.0f} +- {100 * s ** -0.5 / band:.0f} in 100 of the light of carbon dioxide")
    say("carbon monoxide, percent", 100 * co / band, -3, 2.5), say("its error", 100 * s ** -0.5 / band, 7, 1.5)

    print("4. How much gas")
    Q = leak(band, 3.058, 2.484)
    print(f"  June 2025: {Q:.1e} molecules a second = {Q * KG:.1f} kilograms a second")
    say("kilograms, June 2025", Q * KG, 5, 0.6)
    row = {r["color_um"]: r for r in R}
    for v, c, light, printed in (("April 2026", "4.2752", 3.68, 11), ("September 2026", "4.2637", 4.26, 13)):
        r = row[c]
        q = leak(light / shown("CO2", 50, float(c), float(r["width_um"])), float(r["sun_au"]), float(r["earth_au"]))
        print(f"  {v}: {q:.1e} molecules a second = {q * KG:.0f} kilograms a second")
        say("kilograms, " + v, q * KG, printed, 1.5)
    sun = 1361 / 3.058 ** 2
    lo, hi = 60.0, 200.0
    for _ in range(60):
        t = (lo + hi) / 2
        z = 1.0e5 * math.exp(26200 / 8.314 * (1 / 194.7 - 1 / t)) * math.sqrt(0.044 / (2 * math.pi * 8.314 * t))
        lo, hi = (t, hi) if 0.96 * sun > 0.95 * 5.67e-8 * t ** 4 + z * 26200 / 0.044 else (lo, t)
    say("width of a patch of bare ice in full sunlight, meters", math.sqrt(5 / z), 150, 10)

    print("5. Is the glow wider than a point? Light between 15 and 37 arcseconds, the same place without the body taken off")
    G = {}
    for q in json.load(open(os.path.join(HERE, "pictures.json")))["pictures"]:
        if q["visit"] != "June 2025":
            continue
        cells = [(math.hypot(i - q["x"], j - q["y"]), a - b) for j, (A, B) in enumerate(zip(q["with_body"], q["without_body"])) for i, (a, b) in enumerate(zip(A, B)) if a is not None and b is not None]
        far = [v for r, v in cells if 6.5 < r < 9.5]
        zero = median(far)
        noise = 1.4826 * median([abs(v - zero) for v in far])
        for a, b in ((2.5, 6), (2.5, 3.5), (3.5, 4.5), (4.5, 6)):
            v = [z for r, z in cells if a <= r < b]
            area = math.pi * (b * b - a * a)
            G.setdefault((a, b, 4.23 < q["color_um"] < 4.29), []).append(((sum(v) / len(v) - zero) * area, noise * area * math.hypot(len(v) ** -0.5, 1.25 * len(far) ** -0.5)))
    def mean(L):
        w = [1 / e ** 2 for _, e in L]
        return sum(x * k for (x, _), k in zip(L, w)) / sum(w), sum(w) ** -0.5
    for (a, b, on), L in sorted(G.items()):
        x, e = mean(L)
        print(f"  {a * 6.15:.0f} to {b * 6.15:.0f} arcseconds, {'in the band   ' if on else 'beside the band'}: {x:.2f} +- {e:.2f} ({len(L)} pictures)")
    say("ring in the band", mean(G[2.5, 6, True])[0], 2.3, 0.06), say("its error", mean(G[2.5, 6, True])[1], 0.35, 0.03)
    say("28 arcseconds in kilometers", 28 * KM * 2.484, 50000, 1000)

    print("6. September 2026, looked at again afterwards: light less the same place without the body, against empty places of the same picture")
    for c, x in (("4.25", 3.7), ("4.2637", 4.8), ("4.2768", 3.3)):
        r = row[c]
        d = float(r["difference_mjy"]) - float(r["empty_middle_mjy"])
        print(f"  {c}: {d:.2f}, {d / float(r['empty_scatter_mjy']):.0f} times the scatter; {r['empty_places_brighter']} of {r['empty_places']} empty places are brighter{'; bad pixel' if r['bad_pixel'] else ''}")
        say("light", d, x, 0.06)

    print("7. The search")
    V = table("visits.csv")
    U = [r for r in V if r["leak_over_error"]]
    say("bodies", len({r["body"] for r in V}), 4474, 0), say("bodies with a usable look", len({r["body"] for r in U}), 4250, 0)
    say("looks", len(V), 9731, 0), say("usable looks", len(U), 7961, 0)
    calls = [r["called_and_then"] for r in U if r["called_and_then"]]
    say("calls", len(calls), 6, 0), say("calls at an empty place in the sky", calls.count("free"), 3, 0)
    P = [(float(r["strength_in_errors"]), r["found_again"] == "yes", r["part"], r["light_found_over_planted"]) for r in table("planted.csv")]
    strong = [p for p in P if p[2] == "exam" and p[0] >= 8]
    say("invented glows in the exam", sum(p[2] == "exam" for p in P), 300, 0), say("strong ones", len(strong), 202, 0), say("of these found", sum(p[1] for p in strong), 190, 0)
    say("light found over light planted, middle value", median([float(p[3]) for p in P if p[2] == "exam" and p[3]]), 0.99, 0.01)
    steps = [(4, 5), (5, 6), (6, 7), (7, 8), (8, 10), (10, 99)]
    chance = {s: sum(p[1] for p in P if s[0] <= p[0] < s[1]) / sum(1 for p in P if s[0] <= p[0] < s[1]) for s in steps}
    print("  bodies that would have shown a leak: a rough count here (chance by strength only) and the full one of the entry")
    for q, full, seen, share in ((3, 103, 4, 8.9), (10, 1158, 3, 0.67), (30, 3636, 2, 0.17), (100, 4176, 1, 0.11)):
        miss = {}
        for r in U:
            z = q / float(r["error_1e24_per_s"])
            miss[r["body"]] = miss.get(r["body"], 1.0) * (1 - next((chance[s] for s in steps if s[0] <= z < s[1]), 0.0))
        lo, hi = 0.0, 40.0
        for _ in range(60):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if sum(math.exp(-m) * m ** i / math.factorial(i) for i in range(seen + 1)) > 0.05 else (lo, m)
        print(f"  {q}e24 molecules a second: {sum(1 - m for m in miss.values()):.0f} (entry {full}); with {seen} calls that strong at most {100 * lo / full:.2f} in 100")
        say("limit, in 100", 100 * lo / full, share, 0.05 if q == 3 else 0.006)
    print(f"\n{sum(TEST)} of {len(TEST)} numbers agree with the entry")
    raise SystemExit(0 if all(TEST) else 1)


main()
