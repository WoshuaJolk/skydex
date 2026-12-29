"""Looks for the clock in light.csv again and recalculates the numbers of the entry. Python 3, nothing to install, some seconds."""
import bisect
import csv
import math
import pathlib
import random

HERE = pathlib.Path(__file__).parent
CLOCK, ORBIT_HOURS = 160.4226, 3.62      # as in the entry
ORBIT = 3.61926 * 3600                   # the same with more digits, from our table of the three weaker rhythms
RATIO = math.log(10) / 2.5               # magnitudes into shares of the light


def table(name):
    return list(csv.DictReader(open(HERE / name, encoding="utf-8")))


def solve(a, b):
    n = len(b)
    m = [list(a[i]) + [b[i]] for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(m[r][i]))
        m[i], m[p] = m[p], m[i]
        for r in range(i + 1, n):
            q = m[r][i] / m[i][i]
            m[r] = [v - q * w for v, w in zip(m[r], m[i])]
    x = [0.0] * n
    for i in reversed(range(n)):
        x[i] = (m[i][n] - sum(m[i][j] * x[j] for j in range(i + 1, n))) / m[i][i]
    return x


class Survey:
    """The light of one survey. Every filter gets its own mean and its own two waves of the orbit, which are taken out."""

    def __init__(self, name, groups):
        self.groups = []
        for rows in groups:
            t = [float(r["seconds"]) for r in rows]
            sign = 1.0 if name == "atlas" else -RATIO
            w = [1 / (float(r["error"]) * abs(sign)) for r in rows]
            y = [sign * float(r["value"]) * a for r, a in zip(rows, w)]
            o = [2 * math.pi * x / ORBIT for x in t]
            basis = []
            for c in ([1.0] * len(t), [math.cos(x) for x in o], [math.sin(x) for x in o], [math.cos(2 * x) for x in o], [math.sin(2 * x) for x in o]):
                c = self.clean([a * b for a, b in zip(c, w)], basis)
                size = math.sqrt(sum(a * a for a in c))
                basis.append([a / size for a in c])
            self.groups.append((t, w, basis, self.clean(y, basis)))
        self.count = sum(len(g[0]) for g in self.groups)
        self.scale = sum(a * a for g in self.groups for a in g[3]) / self.count

    @staticmethod
    def clean(c, basis):
        for b in basis:
            s = sum(p * q for p, q in zip(c, b))
            c = [p - s * q for p, q in zip(c, b)]
        return c

    def fit(self, f, d):
        """Strength of a clock with two waves, and the heights of the waves."""
        a, v = [[0.0] * 4 for _ in range(4)], [0.0] * 4
        for t, w, basis, y in self.groups:
            turn = [2 * math.pi * ((f * x) % 1 + d / 2 * x * x) for x in t]
            col = [self.clean([g(k * p) * q for p, q in zip(turn, w)], basis) for k in (1, 2) for g in (math.cos, math.sin)]
            for i in range(4):
                v[i] += sum(p * q for p, q in zip(col[i], y))
                for j in range(4):
                    a[i][j] += sum(p * q for p, q in zip(col[i], col[j]))
        h = solve(a, v)
        return sum(p * q for p, q in zip(h, v)) / 2 / self.scale, h


filters = {(r["survey"], r["filter_number"]): r for r in table("filters.csv") if r["used"] == "yes"}
light = table("light.csv")
print(f"1. {len(light)} measurements in the table. Two bad ATLAS pictures with 21 and 47 times the usual light are left out here; our own search left out a third one")
surveys = {}
for name in ("atlas", "ztf"):
    groups = [[r for r in light if r["survey"] == name and r["filter_number"] == n and not (name == "atlas" and abs(float(r["value"])) > 10)] for s, n in filters if s == name]
    surveys[name] = Survey(name, groups)
    print(f"   {name}: {surveys[name].count} used here")

both = lambda f, d: sum(s.fit(f, d)[0] for s in surveys.values())
f, d = 1 / CLOCK, -2.1e-17
df, dd = 2e-10, 2e-18
for _ in range(4):                       # climbs to the best clock near the published one: parabola through nine places
    g = [[both(f + i * df, d + j * dd) for j in (-1, 0, 1)] for i in (-1, 0, 1)]
    rise = [(g[2][1] - g[0][1]) / 2, (g[1][2] - g[1][0]) / 2]
    bend = [[g[2][1] - 2 * g[1][1] + g[0][1], (g[2][2] - g[2][0] - g[0][2] + g[0][0]) / 4], [0, g[1][2] - 2 * g[1][1] + g[1][0]]]
    bend[1][0] = bend[0][1]
    step = solve(bend, [-r for r in rise])
    f, d = f + max(-2, min(2, step[0])) * df, d + max(-2, min(2, step[1])) * dd
print(f"2. Best clock near the published one: {1 / f:.4f} s, longer by {-d / f ** 2:.1e} s every second (entry: 160.4226 and 5.5e-13 +- 0.7e-13)")

random.seed(1)
tries = [random.uniform(1 / 600, 1 / 45) for _ in range(300)]
for name, s in surveys.items():
    other = [s.fit(x, 0.0)[0] for x in tries]
    print(f"3. {name}: strength {s.fit(f, d)[0]:.0f} at the clock, at most {max(other):.0f} at {len(tries)} random clocks from 45 to 600 s")
print("   Strengths are worked out more simply here than in our own search (there 44 in ATLAS, mark 32), so the numbers differ")

heights = {n: s.fit(f, d)[1] for n, s in surveys.items()}
for k in (0, 2):
    at = [math.atan2(h[k + 1], h[k]) / 2 / math.pi for h in (heights["ztf"], heights["atlas"])]
    wave = CLOCK / (k // 2 + 1)
    print(f"4. Wave of {wave:.0f} s: ZTF minus ATLAS {((at[0] - at[1] + 0.5) % 1 - 0.5) * wave:+.1f} s; "
          f"half-height {100 * math.hypot(*heights['atlas'][k:k + 2]):.0f}% in ATLAS, {100 * math.hypot(*heights['ztf'][k:k + 2]):.0f}% in ZTF")

orbit = 1 / (ORBIT_HOURS * 3600)
print(f"5. Clock minus one orbit {1 / (1 / CLOCK - orbit):.2f} s, plus one orbit {1 / (1 / CLOCK + orbit):.2f} s, half of that {0.5 / (1 / CLOCK + orbit):.2f} s")
print(f"6. Distance in the older Gaia data: known {1.4625 / 0.5503:.1f} times better than its error; the search of 2025 asked for 10")

pictures = []                            # survey, day, light in times the usual light. ATLAS gives the change against it, ZTF magnitudes
for key in filters:
    rows = [r for r in light if (r["survey"], r["filter_number"]) == key]
    middle = sorted(float(r["value"]) for r in rows)[len(rows) // 2]
    pictures += [(key[0], float(r["seconds"]) / 86400, 1 + float(r["value"]) if key[0] == "atlas" else 10 ** (0.4 * (middle - float(r["value"])))) for r in rows]
night = lambda day: int(day + 0.75)      # cut at 18 h universal time, when none of the telescopes looked at this star
days = {}
for survey, day, _ in pictures:
    days.setdefault(night(day), []).append(day)
seen = sorted(sum(v) / len(v) for v in days.values() if len(v) > 1)
starts = [seen[0] + (seen[-1] - seen[0] - 2) * i / 20000 for i in range(20000)]
met = sum(bisect.bisect_left(seen, s) < bisect.bisect_right(seen, s + 2) for s in starts) / len(starts)
bright = sorted((p[2] for p in pictures), reverse=True)
print(f"7. Flares: {len({night(p[1]) for p in pictures if p[0] == 'atlas'})} nights of ATLAS, {len({night(p[1]) for p in pictures if p[0] == 'ztf'})} of ZTF. "
      f"Brightest pictures: {bright[0]:.0f} and {bright[1]:.0f} times the usual light (both bad, see README.md), then {bright[2]:.1f}")
print(f"   A flare of two days would have met no night with two pictures or more in {100 * (1 - met):.0f} of 100 cases")
