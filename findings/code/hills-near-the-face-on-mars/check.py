"""Do twelve small hills near the "Face on Mars" form more related triangles than natural hills do? Counts the main numbers again.

  python3 check.py        plain Python, no packages, no network, about ten seconds

1. Shares: how many natural groups do as well (natural-groups.csv, second-count.csv).
2. The triangles, found from the places of the twelve hills alone (hills.csv), at four leeways, and of one natural group, at two.
README.md explains the words and says what isn't counted again here."""
import cmath, csv, math, os, random, time

HERE = os.path.dirname(os.path.abspath(__file__))
T = math.degrees(math.asin(1 / 3))        # 19.47 degrees, the angle of the claim
EXACT = 0.2                               # degrees: a triangle counts if each of its angles is as near as this
SHAPES = ((90, 45 + T / 2, 45 - T / 2), (90 - T, 45 + T / 2, 45 + T / 2))      # right, two equal sides


def table(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


# ---------- shares ----------
def tail(k, n, p):
    """chance for k or fewer of n when each has the chance p"""
    return sum(math.exp(math.lgamma(n + 1) - math.lgamma(i + 1) - math.lgamma(n - i + 1)
                        + i * math.log(p) + (n - i) * math.log(1 - p)) for i in range(k + 1))


def limits(k, n):
    """range of the true share, 95 in 100 sure (Clopper and Pearson)"""
    def solve(high):
        lo, hi = 1e-9, 1 - 1e-9
        for _ in range(60):
            p = (lo + hi) / 2
            lo, hi = (p, hi) if high(p) else (lo, p)
        return lo
    return (solve(lambda p: 1 - tail(k - 1, n, p) < .025) if k else 0), solve(lambda p: tail(k, n, p) > .025)


def share(words, k, n):
    lo, hi = limits(k, n)
    print("  %-62s %4d of %5d = 1 in %-5.3g (1 in %.3g to 1 in %.3g)" % (words, k, n, n / k, 1 / hi, 1 / lo))


# ---------- triangles ----------
def shape(a, b, c):
    """0 neither, 1 right, 2 with two equal sides"""
    x = sorted(abs(math.degrees(cmath.phase((q - p) / (r - p)))) for p, q, r in ((a, b, c), (b, c, a), (c, a, b)))
    for kind, s in enumerate(SHAPES):
        if all(abs(u - v) <= EXACT for u, v in zip(x, sorted(s))):
            return kind + 1
    return 0


class Search:
    """One point inside each square, so that as many triangles as possible become exact at once. A triangle with given corners is
    one equation between three points. Take equations in one by one, in random order, as long as points can still be found inside
    all squares. Then throw some out and try again. What counts in the end are the angles of the points themselves."""

    def __init__(self, middles, half):
        self.m, self.h, n = middles, half, len(middles)
        self.n, self.eq = n, []
        self.tri = [(i, j, k) for i in range(n) for j in range(i + 1, n) for k in range(j + 1, n)]
        for number, t in enumerate(self.tri):
            for kind, (a, b, c) in enumerate(SHAPES):
                for turn in range(3):
                    x, y, z = t[turn], t[(turn + 1) % 3], t[(turn + 2) % 3]
                    for y, z in ((y, z),) if kind else ((y, z), (z, y)):
                        for side in (1, -1):
                            w = math.sin(math.radians(b)) / math.sin(math.radians(c)) * cmath.exp(side * 1j * math.radians(a))
                            f = (1 - w, w, -1)                       # f times the three points gives 0
                            size = math.sqrt(sum(abs(q) ** 2 for q in f))
                            f = [q / size for q in f]
                            d = -sum(q * middles[i] for q, i in zip(f, (x, y, z))) / half
                            if all(abs((d * cmath.exp(-1j * g)).real) <= sum(abs((q * cmath.exp(-1j * g)).real) + abs((q * cmath.exp(-1j * g)).imag) for q in f)
                                   for g in (0, math.pi / 4, math.pi / 2, 3 * math.pi / 4)):
                                self.eq.append(((x, y, z), f, d, number))

    def place(self, v):
        return [m + self.h * q for m, q in zip(self.m, v)]

    def fits(self, e, v):
        i, j, k = self.eq[e][0]
        return shape(self.m[i] + self.h * v[i], self.m[j] + self.h * v[j], self.m[k] + self.h * v[k]) > 0

    def add(self, chosen, basis, e):
        """the chosen equations and an orthonormal basis of them"""
        corners, f, d, _ = self.eq[e]
        a = [0j] * self.n
        for i, q in zip(corners, f):
            a[i] = q
        for b, c in basis:
            z = sum(x * y.conjugate() for x, y in zip(a, b) if x)
            a = [x - z * y for x, y in zip(a, b)]
            d -= z * c
        size = math.sqrt(sum(abs(q) ** 2 for q in a))
        return chosen + [e], basis + [([q / size for q in a], d / size)] if size > .03 and len(basis) < self.n else basis

    def settle(self, chosen, basis, v, rounds=48):
        """to the exact places, back into the squares, and again"""
        for k in range(rounds):
            old = v
            for b, c in basis:
                z = sum(x * y for x, y in zip(b, v)) - c
                v = [y - z * x.conjugate() for x, y in zip(b, v)]
            v = [complex(max(-1, min(1, q.real)), max(-1, min(1, q.imag))) for q in v]
            if k % 4 == 3:
                if all(self.fits(e, v) for e in reversed(chosen)):
                    return v
                if sum(abs(p - q) for p, q in zip(v, old)) < 1e-3:
                    return None
        return None

    def grow(self, chosen, basis, v, rng):
        have = {self.eq[e][3] for e in chosen}
        order = sorted((e for e in range(len(self.eq)) if self.eq[e][3] not in have),
                       key=lambda e: abs(sum(f * v[i] for f, i in zip(self.eq[e][1], self.eq[e][0])) - self.eq[e][2]) * math.exp(1.2 * rng.uniform(-1, 1)))
        for e in order:
            if self.eq[e][3] in have:
                continue
            c, b = self.add(chosen, basis, e)
            u = v if self.fits(e, v) else self.settle(c, b, v)
            if u:
                chosen, basis, v = c, b, u
                have.add(self.eq[e][3])
        return chosen, basis, v

    def run(self, starts, again, seed):
        rng = random.Random(seed)
        best, points = 0, None
        for _ in range(starts):
            v = [complex(rng.uniform(-.8, .8), rng.uniform(-.8, .8)) for _ in range(self.n)]
            top = self.grow([], [], v, rng)
            for _ in range(again):
                keep = rng.sample(top[0], len(top[0]) - 1 - int(rng.random() * len(top[0]) / 2)) if top[0] else []
                chosen, basis = [], []
                for e in keep:
                    chosen, basis = self.add(chosen, basis, e)
                u = [.6 * q + .6 * complex(rng.uniform(-1, 1), rng.uniform(-1, 1)) for q in top[2]]
                new = self.grow(chosen, basis, self.settle(chosen, basis, u) or top[2], rng)
                if len(new[0]) >= len(top[0]):
                    top = new
            p = self.place(top[2])
            n = sum(shape(p[i], p[j], p[k]) > 0 for i, j, k in self.tri)
            if n > best:
                best, points = n, p
        return best, points


def look(words, middles, leeway, starts, again, names=None):
    """prints the most triangles found and how far the chosen points lie from the middles (root mean square)"""
    s = Search(middles, leeway / 1000)
    n, p = s.run(starts, again, 7)
    off = 1000 * math.sqrt(sum(abs(a - b) ** 2 for a, b in zip(p, middles)) / len(p))
    print("  %-34s %2d triangles, points %.0f m from the middles" % (words, n, off))
    if names:
        kinds = [(shape(*(p[i] for i in t)), "".join(names[i] for i in t)) for t in s.tri]
        print("      right: %s | two equal sides: %s" % tuple(" ".join(t for k, t in kinds if k == kind) for kind in (1, 2)))


if __name__ == "__main__":
    start = time.time()
    rows = table("natural-groups.csv")
    count = {}
    for r in rows:
        count.setdefault(r["count"], []).append(int(r["as_near"]))
    print("Natural groups with as many triangles as the hills near the Face, and points as near (range: 95 in 100 sure)")
    b = count["255"]
    for words, x in (("205 m, fixed beforehand", count["205"]), ("255 m, by the plan (list ran out)", b), ("255 m, only the first 5,000", b[:5000]), ("255 m, those after them", b[5000:]),
                     ("255 m, late places drawn anew from the full list", count["255-late-anew"]), ("255 m, spread as evenly as near the Face, full list", count["255-even"])):
        share(words, sum(x), len(x))
    print("Second program, every group searched as hard as the hills near the Face")
    for leeway, most, near in (("205", 11, 178), ("205", 11, 166), ("255", 20, 258)):
        x = [r for r in table("second-count.csv") if r["leeway_m"] == leeway]
        share("%s m: %d triangles or more, points within %d m" % (leeway, most, near), sum(int(r["most_triangles"]) >= most and r["nearest_m"] != "" and int(r["nearest_m"]) <= near for r in x), len(x))
    x = [(int(r["at_19_47_205m"]), int(r["at_19_47_255m"])) for r in table("second-count.csv") if r["at_19_47_255m"]]
    share("19.47 degrees alone: 11 or more at 205 m, 20 or more at 255 m", sum(a >= 11 and b >= 20 for a, b in x), len(x))
    share("19.47 degrees alone: more than 11 and more than 20", sum(a > 11 and b > 20 for a, b in x), len(x))
    print("Triangles of the angle %.2f degrees, each corner angle within %.1f degrees, found from the places alone" % (T, EXACT))
    hills = table("hills.csv")
    near_face = [complex(float(h["east_km"]), float(h["north_km"])) for h in hills if h["group"] == "Face"]
    names = [h["hill"] for h in hills if h["group"] == "Face"]
    for leeway, starts, again in ((205, 6, 12), (255, 8, 16), (102, 6, 12), (51, 6, 12)):
        look("near the Face, leeway %d m" % leeway, near_face, leeway, starts, again, names)
    other = [complex(float(h["east_km"]), float(h["north_km"])) for h in hills if h["group"] == "natural"]
    size = lambda p: math.sqrt(sum(abs(q - sum(p) / len(p)) ** 2 for q in p) / len(p))
    other = [q * size(near_face) / size(other) for q in other]          # brought to the size of the group near the Face
    for leeway in (205, 255):
        look("a natural group, leeway %d m" % leeway, other, leeway, 6, 12)
    print("%.0f seconds" % (time.time() - start))
