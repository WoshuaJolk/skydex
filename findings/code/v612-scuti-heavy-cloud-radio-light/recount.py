"""Weighs the cloud of nova V612 Scuti again from the seven values in values.csv. Plain Python 3, no packages, no network, a few seconds.
python3 recount.py

The cloud: a round shell of hot hydrogen that grows evenly. Speed grows with radius, the density falls as 1/r^2 between 0.55 and 1 times the top speed, one temperature. Its glow is free-free radiation (opacity: Rybicki and Lightman, equation 5.18, with the radio Gaunt factor)."""
import csv, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
SUN, ATOM, BOLTZ, PLANCK, LIGHT, PARSEC, YEAR = 1.989e33, 1.6735e-24, 1.380649e-16, 6.62607e-27, 2.99792458e10, 3.0857e18, 3.15576e7
INNER = .55      # inner edge of the gas, as a share of the top speed

def glow(mass, years, ghz, kpc, top, kelvin=1.5e4, n=60):
    """millijansky of a cloud of this mass (Suns) and top speed (km/s) at this age"""
    nu = ghz * 1e9; r1, r2 = INNER * top * 1e5 * years * YEAR, top * 1e5 * years * YEAR
    per_r2 = mass * SUN / (4 * math.pi * (r2 - r1)) / ATOM
    gaunt = math.sqrt(3) / math.pi * (17.7 + math.log(kelvin ** 1.5 / nu))
    a = 3.7e8 * kelvin ** -.5 * nu ** -3 * (1 - math.exp(-PLANCK * nu / BOLTZ / kelvin)) * gaunt * per_r2 ** 2
    total = 0.
    for i in range(n):
        b = (i + .5) / n * r2; path = 0.
        for r, sign in ((r2, 1), (r1, -1)):
            if r > b:
                z = math.sqrt(r * r - b * b); path += sign * .5 * (z / (b * b * r * r) + math.atan(z / b) / b ** 3)
        total += (1 - math.exp(-2 * a * path)) * b
    return 2 * BOLTZ * kelvin * nu * nu / LIGHT ** 2 * 2 * math.pi * total * (r2 / n) / (kpc * 1e3 * PARSEC) ** 2 / 1e-26

def steps(a, b, n): return [a * (b / a) ** (i / (n - 1)) for i in range(n)]

MASSES, SPEEDS = steps(1e-4, 8e-3, 40), steps(400, 4500, 34)
rows = list(csv.DictReader(open(os.path.join(HERE, "values.csv"), encoding="utf-8")))
V = [(float(r["years_since_eruption"]), float(r["ghz"]), float(r["mjy"] or r["limit_5_errors_mjy"]), float(r["error_used_mjy"]), r["seen"] == "no") for r in rows]
others = list(csv.DictReader(open(os.path.join(HERE, "weights-17.csv"), encoding="utf-8")))

def grid(speeds=SPEEDS, kelvin=1.5e4, late=0.):
    """glow at one kiloparsec for every mass, speed and value; a distance only divides it"""
    return [[[glow(m, v[0] - late, v[1], 1., s, kelvin) for v in V] for s in speeds] for m in MASSES]

def fit(G, kpc, speeds=SPEEDS, rough=.2, values=None):
    """best mass, its 90% range, best speed, misfit. rough: 20 in 100 for the rough picture of one round cloud"""
    q = values or V; best = []
    for i, line in enumerate(G):
        for j, cell in enumerate(line):
            x = 0.
            for g, (_, _, s, e, limit) in zip(cell, q):
                m = g / kpc ** 2
                x += (max(m - s, 0) / e) ** 2 if limit else (m - s) ** 2 / (e * e + (rough * s) ** 2)
            best.append((x, i, j))
    x, i, j = min(best); room = 2.7 * max(1, x / max(len(q) - 2, 1)); ok = [k for y, k, _ in best if y < x + room]
    return MASSES[i], MASSES[min(ok)], MASSES[max(ok)], speeds[j], x

G = grid(); kpc = 8.06; m, lo, hi, top, x = fit(G, kpc)
print(f"1. ONE HOT CLOUD at {kpc} kiloparsecs: {m:.1e} of the Sun's mass ({lo:.1e} to {hi:.1e}), top speed {top:.0f} km/s, misfit {x:.1f} for {len(V)} values")
known = sorted((v[0], v[2]) for v in V if v[1] == 3)
def at3(t):
    """brightness at 3 GHz at this age, a straight line in logarithms between the VLASS values"""
    t = min(max(t, known[0][0]), known[-1][0])
    for (a, f), (b, g) in zip(known, known[1:]):
        if a <= t <= b: return math.exp(math.log(f) + math.log(t / a) / math.log(b / a) * math.log(g / f))
for r, v in zip(rows, V):
    s = "" if v[1] == 3 else f", light from shocks {at3(v[0]) * (3 / v[1]) ** .5:.1f} to {at3(v[0]) * (3 / v[1]) ** .8:.1f}"
    print(f"  {r['survey']:10s} {r['date']} {v[1]:.2f} GHz: seen {'below ' if v[4] else ''}{v[2]:.2f}, cloud {glow(m, v[0], v[1], kpc, top):.2f}{s}")
a, b, c = known; print(f"  fall at 3 GHz from {b[0]} to {c[0]} years: with the power {math.log(b[1] / c[1]) / math.log(c[0] / b[0]):.1f} of the time (a cloud that grows evenly: at most 3)")

print("\n2. THE DISTANCE")
for d in (8.5, 8.06, 7.6, 7, 6, 5, 4, 3):
    q = fit(G, d); print(f"  {d:.2f} kiloparsecs = {d * 3261.6:6.0f} light-years: {q[0]:.1e} ({q[1]:.1e} to {q[2]:.1e}), {q[3]:.0f} km/s | lower end above the best values of {sum(float(o['mass_solar']) < q[1] for o in others)} and the upper ends of {sum(float(o['mass_high']) < q[1] for o in others)} of the {len(others)} others")

print("\n3. OTHER WAYS")
print(f"  gas in clumps that fill 0.09 of the space: {m * math.sqrt(.09):.1e}")
y = fit(G, kpc, rough=0.)[4]; print(f"  measured errors alone: misfit {y:.1f} for {len(V) - 2} free values, chance {math.erfc(math.sqrt(y / 2)) + math.sqrt(2 * y / math.pi) * math.exp(-y / 2) * (1 + y / 3):.3f}")
point = [(v[0], v[1], 2.013, math.hypot(.2219 * 1.2, .2013), v[4]) if abs(v[1] - 1.6555) < .01 else v for v in V]
q = fit(G, kpc, values=point); print(f"  RACS-high taken as a point, 2.01 mJy: {q[0]:.1e} ({q[1]:.1e} to {q[2]:.1e})")
for late in (.5, 1.): q = fit(grid(late=late), kpc); print(f"  gas left {late} years later: {q[0]:.1e} ({q[1]:.1e} to {q[2]:.1e}), {q[3]:.0f} km/s, misfit {q[4]:.1f}")
for kelvin in (1e4, 1.5e4, 2e4):
    H = grid([1500.], kelvin); D = [4 + .25 * i for i in range(35)]; X = [fit(H, d, [1500.])[4] for d in D]; ok = [d for d, x in zip(D, X) if x < min(X) + 2.7]
    print(f"  top speed held at 1,500 km/s, {kelvin:.0f} degrees: best distance {D[X.index(min(X))]:.2f} kiloparsecs ({min(ok):.2f} to {max(ok):.2f})")

print("\n4. TO BE TESTED")
print("  0.89 GHz, this cloud: " + ", ".join(f"{glow(m, t, .8875, kpc, top):.1f} mJy in {name}" for t, name in ((5.4, "late 2022"), (9., "mid-2026"))))
print("  width of the shell at the end of 2026, 1,500 km/s: " + ", ".join(f"{2 * 1500e5 * 9.5 * YEAR / (d * 1e3 * PARSEC) * 206265:.1f} arcseconds at {d * 3261.6:.0f} light-years" for d in (8.06, 4.)))

print("\n5. THE 17 OTHERS (from weights-17.csv, not weighed again here)")
w = sorted((float(o["mass_solar"]), o["nova"]) for o in others); print(f"  middle {w[len(w) // 2][0]:.1e}, heaviest {w[-1][1]} {w[-1][0]:.1e}; V612 Scuti at {kpc} kiloparsecs: {m / w[-1][0]:.1f} times the heaviest")
