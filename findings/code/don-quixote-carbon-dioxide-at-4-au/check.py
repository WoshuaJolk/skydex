"""Counts the numbers of the entry again. Plain Python 3, no packages:   python3 check.py   (some seconds)
python3 check.py --table   also writes light.csv, the table behind the left half of the picture.

Reads pictures.json (the pictures of both visits), later.json (seven pictures measured later) and spitzer-filter.txt.
The last lines compare the results with the numbers printed in the entry."""
import json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PIXEL, KM, AU, C, HC = 6.15, 725.27, 1.496e13, 2.99792458e14, 1.98645e-16      # arcseconds; km per arcsecond at the Earth's distance; cm; micrometers/s; erg cm
VISITS = {"December 2025": (4.169, 4.046), "May 2026": (3.165, 2.792)}          # distance from the Sun and from the Earth (Earth-Sun = 1)
trapezoid = lambda y, x: sum((y[i] + y[i + 1]) * (x[i + 1] - x[i]) / 2 for i in range(len(x) - 1))
median = lambda v: (lambda s, n: s[n // 2] if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2)(sorted(v), len(v))
geometric = lambda a, b, n: [a * (b / a) ** (i / (n - 1)) for i in range(n)]

# --- the gas: even outflow, 0.8 km/s / sqrt(r); life of a molecule 5.0e5 s * r^2; 2.6e-3 / r^2 photons a second for each molecule
speed = lambda r: 0.8 / math.sqrt(r)
reach = lambda r: speed(r) * 5e5 * r * r


def inside(rho, r):
    "molecules seen within rho kilometers of the body, for a leak of one molecule a second"
    s = [0.0] + [rho * (i + 1) / 2000 for i in range(2000)] + [rho * q for q in geometric(1.0001, 1e5, 20000)]
    f = [math.exp(-q / reach(r)) * (1 - math.sqrt(1 - (rho / q) ** 2) if q > rho else 1.0) for q in s]
    return trapezoid(f, s) / speed(r)


def at_the_rim(rho, r):
    "the same if the column of gas at the circle's edge is taken for the whole circle"
    n = 4000
    column = sum(math.exp(-rho / (reach(r) * math.cos((i + 0.5) / n * math.pi / 2))) for i in range(n)) / n / (4 * speed(r) * rho)
    return column * math.pi * rho ** 2


def band_light(Q, arcsec, r, D):
    "erg/s/cm2 of a leak of Q molecules a second within a circle"
    return Q * inside(arcsec * KM * D, r) * 2.6e-3 / r ** 2 * HC / 4.26e-4 / (4 * math.pi * (D * AU) ** 2)


_seen = {}
def shown(color, T=50.0, width=0.0387):
    "millijansky in a picture of this color, for a band light of 1 erg/s/cm2 of carbon dioxide at T kelvin"
    if (color, T) in _seen: return _seen[color, T]
    up, low, B, lifted = 0.0, 0.0, [], {}
    for J in range(0, 80, 2):                                                  # sunlight lifts a molecule from level J to J + 1 or J - 1 ...
        w = math.exp(-1.4388 * 0.39022 * J * (J + 1) / T)
        lifted[J + 1] = lifted.get(J + 1, 0.0) + w * (J + 1)
        if J: lifted[J - 1] = lifted.get(J - 1, 0.0) + w * J
    for u, w in lifted.items():                                                # ... and from there, level u, it glows, falling to u + 1 or u - 1 (corrected on 1 January 2027)
        B.append((2349.143 + 0.38714 * u * (u + 1) - 0.39022 * (u + 1) * (u + 2), w * (u + 1) / (2 * u + 1)))
        if u: B.append((2349.143 + 0.38714 * u * (u + 1) - 0.39022 * (u - 1) * u, w * u / (2 * u + 1)))
    s = width / 2.3548
    total = sum(w for _, w in B)
    up = sum(w / total * 1e4 / n * math.exp(-0.5 * ((1e4 / n - color) / s) ** 2) for n, w in B)
    x = [color - 4 * s + 8 * s * i / 400 for i in range(401)]
    low = abs(trapezoid([math.exp(-0.5 * ((q - color) / s) ** 2) * q for q in x], [C / q for q in x]))
    _seen[color, T] = up / low / 1e-26
    return _seen[color, T]


# --- pictures
class Picture:
    def __init__(self, p):
        self.p, self.color = p, p["color"]
        self.im, self.bad = p["light"], p["bad"]
        self.r = [[math.hypot(i - p["x"], j - p["y"]) for i in range(41)] for j in range(41)]
        self.bad_inside = any(self.bad[j][i] and self.r[j][i] <= 2.5 for j in range(41) for i in range(41))

    def circle(self, x, y, count_bad=False):
        "light within 2 pixels less the middle value of the ring from 5 to 9 pixels, and whether a bad pixel lies within 2.5 (it counts as sky)"
        good, near, spoiled = [], [], False
        for j in range(max(0, int(y) - 9), min(41, int(y) + 11)):
            for i in range(max(0, int(x) - 9), min(41, int(x) + 11)):
                r = math.hypot(i - x, j - y)
                if r < 2.5:
                    if self.bad[j][i] and not count_bad: spoiled = True
                    else: near.append((min(1.0, 2.5 - r), self.im[j][i]))
                elif 5 <= r < 9 and not self.bad[j][i]: good.append(self.im[j][i])
        sky = median(good)
        return sum(w * (q - sky) for w, q in near), spoiled

    def light(self): return self.circle(self.p["x"], self.p["y"])[0]

    def error(self):
        "scatter of the same circle at empty places"
        v = []
        for a in range(18, 63):
            for b in range(18, 63):
                x, y = a / 2 + 0.21, b / 2 + 0.13
                if math.hypot(x - 20, y - 20) > 6:
                    q, spoiled = self.circle(x, y)
                    if not spoiled: v.append(q)
        m = median(v)
        return 1.4826 * median([abs(q - m) for q in v])

    def shapes(self, r, D):
        "a star and a cloud (1 over distance, blurred with the star shape), for all pixels within 8"
        e = self.p["star_shape"]; O = self.p["steps_per_pixel"]; h = len(e) // 2; total = sum(map(sum, e))
        cells = [((i - h) / O, (j - h) / O, e[j][i] / total) for j in range(len(e)) for i in range(len(e))]
        km = PIXEL * KM * D; least = 0.38 / O
        cloud = lambda g: math.exp(-max(g, least) * km / reach(r)) / (max(g, least) * km)
        n = 2 * O
        norm = sum(cloud(math.hypot(a, b) / O) for a in range(-n, n + 1) for b in range(-n, n + 1) if math.hypot(a, b) <= n) / O ** 2
        star, gas = {}, {}
        for j in range(41):
            for i in range(41):
                if self.r[j][i] > 8: continue
                dx, dy = i - self.p["x"], j - self.p["y"]
                gas[j, i] = sum(w * cloud(math.hypot(dx - a, dy - b)) for a, b, w in cells) / norm
                u, v = dx * O + h, dy * O + h; a, b = math.floor(u), math.floor(v); fu, fv = u - a, v - b
                star[j, i] = 0.0 if not (0 <= a < 2 * h and 0 <= b < 2 * h) else O * O / total * (
                    e[b][a] * (1 - fu) * (1 - fv) + e[b][a + 1] * fu * (1 - fv) + e[b + 1][a] * (1 - fu) * fv + e[b + 1][a + 1] * fu * fv)
        return star, gas

    def fit(self, shape):
        "this shape and a level sky; far pixels that stick out by 5 errors (field stars) are left out with their neighbors. -> light, error, misfit, pixels"
        er = self.p["error"]
        use = {k for k in shape if not self.bad[k[0]][k[1]] and er[k[0]][k[1]] > 0}
        for turn in range(3):
            w = {k: 1 / er[k[0]][k[1]] ** 2 for k in use}
            a = sum(w[k] * shape[k] ** 2 for k in use); b = sum(w[k] * shape[k] for k in use); c = sum(w.values())
            p = sum(w[k] * shape[k] * self.im[k[0]][k[1]] for k in use); q = sum(w[k] * self.im[k[0]][k[1]] for k in use)
            det = a * c - b * b; F = (p * c - q * b) / det; S = (a * q - b * p) / det
            res = {k: (self.im[k[0]][k[1]] - F * shape[k] - S) / er[k[0]][k[1]] for k in use}
            out = [k for k in use if res[k] > 5 and self.r[k[0]][k[1]] > 3]
            if turn == 2 or not out: break
            for j, i in out: use -= {(y, x) for y in range(j - 1, j + 2) for x in range(i - 1, i + 2) if 0 <= y < 41 and 0 <= x < 41 and self.r[y][x] > 3}
        return F, math.sqrt(c / det), sum(q * q for q in res.values()), len(use)


def mean(q):
    "mean weighted by the errors"
    w = sum(1 / e ** 2 for _, e in q)
    return sum(x / e ** 2 for x, e in q) / w, w ** -0.5


# distance from the Sun and from the Earth at the time of each picture of the body (own orbit from Lowell Observatory's list, epoch 26 December 2026)
PLACES = {61035.8141: (4.177, 4.077), 61035.8156: (4.177, 4.077), 61035.8171: (4.177, 4.077), 61037.2398: (4.169, 4.046), 61037.2413: (4.169, 4.046), 61037.2428: (4.169, 4.045), 61037.2443: (4.169, 4.045),
          61038.1908: (4.163, 4.025), 61178.8942: (3.226, 2.734), 61187.1753: (3.165, 2.792), 61187.1768: (3.165, 2.792), 61187.1783: (3.165, 2.792), 61187.1798: (3.165, 2.792)}


def table(P, L):
    "light.csv"
    rows = []
    for p in P + L:
        q = p.p; t = q["mjd"]; visit = q.get("visit") or q["place_of"]; empty_sky = q.get("what", "").startswith("same sky"); n = sum(1 for j in range(41) for i in range(41) if p.bad[j][i] and p.r[j][i] <= 2.5)
        note = ("the same place in the sky, Don Quixote elsewhere" if empty_sky else "measured later" if "place_of" in q else "" if q["usable"] else "star nearby" if q["stars_add"] > 0.05 else "")
        x = p.light()
        if n > 5: x = p.circle(q["x"], q["y"], True)[0]; note = "%d of the middle pixels carry the flag for cosmic rays; their light is counted here" % n
        elif n: note = (note + ", " if note else "") + "%d bad pixel near the place, counted as sky" % n
        sun, earth = ("", "") if empty_sky else PLACES[t]
        rows.append((visit, t, p.color, sun, earth, "%.3f" % x, "%.3f" % p.error(), "yes" if q.get("usable") else "no", note))
    with open(os.path.join(HERE, "light.csv"), "w") as f:
        f.write("visit,mjd,wavelength_um,sun_au,earth_au,light_mjy,error_mjy,used,note\n")
        for r in sorted(rows, key=lambda r: (r[0], r[8].startswith("the same place"), r[1])): f.write(",".join('"%s"' % c if "," in str(c) else str(c) for c in r) + "\n")


def main():
    page = []                                                                  # (what, counted, printed in the entry, allowed difference)
    P = [Picture(p) for p in json.load(open(os.path.join(HERE, "pictures.json")))["pictures"]]
    L = [Picture(p) for p in json.load(open(os.path.join(HERE, "later.json")))["pictures"]]
    if "--table" in sys.argv: table(P, L)
    amount, relative, extra = {}, {}, {}
    for visit, (r, D) in VISITS.items():
        print("%s: %.2f times the Earth's distance from the Sun" % (visit, r)); on, beside, gas = [], [], []
        for p in sorted((p for p in P if p.p["visit"] == visit), key=lambda p: p.color):
            x, e = p.light(), p.error(); line = "  color %.4f: light in the circle %5.2f +- %.2f mJy" % (p.color, x, e)
            if not p.p["usable"]: print(line + "   (not used: bad pixel or star nearby)"); continue
            if 4.23 < p.color < 4.29:
                star, cloud = p.shapes(r, D); m = shown(p.color) * 1e-14
                F, dF, bad_cloud, n = p.fit(cloud); _, _, bad_star, _ = p.fit(star)
                gas.append((F / m, dF / m)); on.append((x, e)); line += " | gas light %.2f +- %.2f e-14 erg/s/cm2 | misfit of a star %.0f, of a cloud %.0f (%d pixels)" % (F / m, dF / m, bad_star, bad_cloud, n)
                page.append(("cloud fits better than a star, %s %.3f" % (visit, p.color), float(bad_star > bad_cloud), 1.0, 0))
            else: beside.append((x, e))
            print(line)
        (x, e), (y, f), (B, dB) = mean(on), mean(beside), mean(gas); extra[visit] = x - y, math.hypot(e, f), y, f
        amount[visit] = B * 1e-14 / band_light(1.0, 12.3, r, D); relative[visit] = dB / B
        print("  extra light %.2f +- %.2f mJy | carbon dioxide %.2fe26 molecules a second = %.1f kilograms" % (x - y, math.hypot(e, f), amount[visit] / 1e26, amount[visit] * 44.01 * 1.66054e-27))
    a, b = "December 2025", "May 2026"
    page += [("extra light, December", extra[a][0], 1.24, 0.02), ("its error", extra[a][1], 0.14, 0.02), ("extra light, May", extra[b][0], 3.56, 0.02), ("its error", extra[b][1], 0.16, 0.02),
             ("gas, December (1e26 a second)", amount[a] / 1e26, 1.0, 0.05), ("gas, May", amount[b] / 1e26, 1.3, 0.05),
             ("kilograms a second, December", amount[a] * 44.01 * 1.66054e-27, 7.5, 0.5), ("kilograms a second, May", amount[b] * 44.01 * 1.66054e-27, 9.5, 0.5)]

    print("\nWeaker farther out?")
    q = amount[a] / amount[b]; square = (VISITS[b][0] / VISITS[a][0]) ** 2; err = q * math.hypot(relative[a], relative[b])
    wide = q * math.hypot(extra[a][1] / extra[a][0], extra[b][1] / extra[b][0]); same = q * math.sqrt(VISITS[a][0] / VISITS[b][0])
    print("  December is weaker than May by %.0f +- %.0f in 100 (with the errors of the pictures beside the band +- %.0f)" % (100 - 100 * q, 100 * err, 100 * wide))
    print("  a fall with the square of the distance would be %.0f in 100: %.1f errors away (%.1f with the wider error)" % (100 - 100 * square, (q - square) / err, (q - square) / wide))
    print("  with the same gas speed at both distances the difference is %.0f in 100" % (100 - 100 * same))
    page += [("weaker by (in 100)", 100 - 100 * q, 22, 1.5), ("its error", 100 * err, 7, 1), ("square law (in 100)", 100 - 100 * square, 42, 0.6), ("errors away, smallest", (q - square) / wide, 2, 0.5), ("errors away, largest", (q - square) / err, 3.5, 0.5), ("with one gas speed (in 100)", 100 - 100 * same, 10, 2)]

    print("\nMeasured later: the body at 4.31 micrometers")
    for p in L[:2]:
        v = p.p["place_of"]; x, e = p.light(), p.error(); y = extra[v][2]; line = "  %s, color %.4f: %.2f +- %.2f mJy%s" % (v, p.color, x, e, " (one bad pixel near the place, left out)" if p.bad_inside else "")
        for T in (50, 100):
            on = [(k.light(), k.error(), shown(k.color, T)) for k in P if k.p["visit"] == v and k.p["usable"] and 4.23 < k.color < 4.29]
            F = sum((s - y) * m / e_ ** 2 for s, e_, m in on) / sum((m / e_) ** 2 for _, e_, m in on); line += " | expected from gas of %d kelvin %.2f" % (T, F * shown(p.color, T) + y)
            page.append(("expected at 4.31, %s, %d kelvin" % (v, T), F * shown(p.color, T) + y, {("December 2025", 50): 0.2, ("December 2025", 100): 0.3, ("May 2026", 50): 0.7, ("May 2026", 100): 1.1}[v, T], 0.05))
        print(line); page.append(("light at 4.31, " + v, x, {"December 2025": 0.29, "May 2026": 0.95}[v], 0.01))
    print("Measured later: the same places in the sky while the body was elsewhere")
    for p in L[2:]:
        x, e = p.light(), p.error(); print("  place of %s on %s, color %.4f: %5.2f +- %.2f mJy" % (p.p["place_of"], p.p["day"], p.color, x, e)); page.append(("empty sky stays below 1.5 errors, " + p.p["day"], float(abs(x) < 1.5 * e and abs(x) < 0.15), 1.0, 0))

    print("\nSpitzer's published light")
    t = sorted(tuple(map(float, s.split()[:2])) for s in open(os.path.join(HERE, "spitzer-filter.txt")) if s.strip() and s.strip()[0].isdigit()); l = [q[0] for q in t]; R = [q[1] for q in t]
    k = next(i for i in range(len(l)) if l[i] >= 4.26); at = R[k - 1] + (R[k] - R[k - 1]) * (4.26 - l[k - 1]) / (l[k] - l[k - 1])
    W = trapezoid([(q / 4.493) ** 2 * s * C / q ** 2 for q, s in t], l)                                # width of the filter in hertz, weighted as Spitzer defines its numbers
    for name, mJy, arcsec, r, D, ours, printed in (("2009, circle 200 arcseconds wide", 58.0, 100.0, 1.23, 0.55, 1.2, None), ("2009, radius 200", 58.0, 200.0, 1.23, 0.55, 0.67, 1.0),
                                                  ("2017", 0.264, 7.5, 2.72, 2.60, 1.07, 0.3), ("2017, less the sixth that dust may add", 0.22, 7.5, 2.72, 2.60, 0.89, 0.24)):
        photons = mJy * 1e-26 * W / at * 4.493 / 4.26 * 4 * math.pi * (D * AU) ** 2 / (HC / 4.26e-4); rho = arcsec * KM * D
        all_in = photons / (2.6e-3 / r ** 2) / inside(rho, r) / 1e26; rim = photons / 2.6e-3 / at_the_rim(rho, r) / 1e26
        print("  %-40s %.2fe26 molecules a second | the papers' formula as printed: %.2fe26" % (name + ":", all_in, rim)); page.append(("Spitzer " + name, all_in, ours, 0.045))
        if printed: page.append(("the same, formula as printed", rim, printed, 0.05))

    wrong = [q for q in page if abs(q[1] - q[2]) > q[3]]
    print("\n%d comparisons with the entry." % len(page))
    for q in wrong: print("  DIFFERENT: %s: counted %.3f, printed %s" % q[:3])
    print("ALL AS IN THE ENTRY" if not wrong else "NOT AS IN THE ENTRY")
    return 1 if wrong else 0


if __name__ == "__main__":
    raise SystemExit(main())
