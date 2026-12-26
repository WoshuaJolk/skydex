"""Looks for the 221-second clock in light.csv again and recalculates numbers of the entry. Python 3, nothing to install, some seconds."""
import csv
import math
import pathlib
import random

HERE = pathlib.Path(__file__).parent
CLOCK = 221.4457                                    # seconds, on 16 May 2021 (the study's page)
MIDDLE = (2459350.959 - 2458000) * 86400            # 16 May 2021, in the seconds of light.csv
ORBIT = 3.18681 * 3600                              # the slow wave, from the study's file tests/kind.md
RATIO = math.log(10) / 2.5                          # magnitudes into shares of the light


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
    """The light of one survey. Every filter gets its own mean and its own two slow waves, which are taken out."""

    def __init__(self, name, groups):
        self.groups = []
        slow_a, slow_v = [[0.0] * 2 for _ in range(2)], [0.0] * 2
        for rows in groups:
            t = [float(r["seconds"]) - MIDDLE for r in rows]
            value, error = [float(r["value"]) for r in rows], [float(r["error"]) for r in rows]
            if name == "ztf":                       # magnitudes into light, in units of the filter's middle value
                usual = sorted(value)[len(value) // 2]
                value = [10 ** (-0.4 * (m - usual)) for m in value]
                error = [e * RATIO * v for e, v in zip(error, value)]
            w = [1 / e for e in error]
            y = [v * a for v, a in zip(value, w)]
            o = [2 * math.pi * x / ORBIT for x in t]
            basis = []
            for k, c in enumerate(([1.0] * len(t), [math.cos(x) for x in o], [math.sin(x) for x in o],
                                   [math.cos(2 * x) for x in o], [math.sin(2 * x) for x in o])):
                c = self.clean([a * b for a, b in zip(c, w)], basis)
                size = math.sqrt(sum(a * a for a in c))
                basis.append([a / size for a in c])
                if k == 0:                          # the slow wave of the whole survey: when is it brightest?
                    z = self.clean(y, basis)
                    col = [self.clean([g(x) * q for x, q in zip(o, w)], basis) for g in (math.cos, math.sin)]
                    for i in range(2):
                        slow_v[i] += sum(p * q for p, q in zip(col[i], z))
                        for j in range(2):
                            slow_a[i][j] += sum(p * q for p, q in zip(col[i], col[j]))
            self.groups.append((t, w, basis, self.clean(y, basis)))
        h = solve(slow_a, slow_v)
        self.brightest = math.atan2(h[1], h[0])
        self.count = sum(len(g[0]) for g in self.groups)
        self.scale = sum(a * a for g in self.groups for a in g[3]) / self.count

    @staticmethod
    def clean(c, basis):
        for b in basis:
            s = sum(p * q for p, q in zip(c, b))
            c = [p - s * q for p, q in zip(c, b)]
        return c

    def fit(self, f, d, waves=(1, 2), part=None):
        """Strength of a clock and the heights of its waves; part = only a quarter of the slow wave around this turn."""
        n = 2 * len(waves)
        a, v = [[0.0] * n for _ in range(n)], [0.0] * n
        for t, w, basis, y in self.groups:
            turn = [2 * math.pi * ((f * x) % 1 + d / 2 * x * x) for x in t]
            col = [[g(k * p) * q for p, q in zip(turn, w)] for k in waves for g in (math.cos, math.sin)]
            if part is None:
                col = [self.clean(c, basis) for c in col]
                pick = range(len(t))
            else:
                pick = [i for i, x in enumerate(t) if abs((x / ORBIT - self.brightest / 2 / math.pi - part + 0.5) % 1 - 0.5) < 0.125]
            for i in range(n):
                v[i] += sum(col[i][m] * y[m] for m in pick)
                for j in range(n):
                    a[i][j] += sum(col[i][m] * col[j][m] for m in pick)
        h = solve(a, v)
        return sum(p * q for p, q in zip(h, v)) / 2 / self.scale, h


light, filters = table("light.csv"), table("filters.csv")
print(f"1. {len(light)} measurements in the table")
surveys = {}
for name in ("atlas", "ztf"):
    numbers = [r["filter_number"] for r in filters if r["survey"] == name and int(r["pictures"]) >= 20]
    groups = [[r for r in light if r["survey"] == name and r["filter_number"] == n and not (r["chi_n"] and float(r["chi_n"]) >= 10)] for n in numbers]
    surveys[name] = Survey(name, groups)
    print(f"   {name}: {surveys[name].count} used here")

both = lambda f, d: sum(s.fit(f, d)[0] for s in surveys.values())
f, d = 1 / CLOCK, -2e-17
df, dd = 2e-10, 2e-18
for _ in range(5):                                  # climbs to the best clock near the published one: parabola through nine places
    g = [[both(f + i * df, d + j * dd) for j in (-1, 0, 1)] for i in (-1, 0, 1)]
    rise = [(g[2][1] - g[0][1]) / 2, (g[1][2] - g[1][0]) / 2]
    bend = [[g[2][1] - 2 * g[1][1] + g[0][1], (g[2][2] - g[2][0] - g[0][2] + g[0][0]) / 4], [0, g[1][2] - 2 * g[1][1] + g[1][0]]]
    bend[1][0] = bend[0][1]
    step = solve(bend, [-r for r in rise])
    f, d = f + max(-2, min(2, step[0])) * df, d + max(-2, min(2, step[1])) * dd
print(f"2. Best clock near the published one, on 16 May 2021: {1 / f:.4f} s, longer by {-d / f ** 2:.2e} s every second (page: 221.4457 and 1.3e-12 +- 0.1e-12)")

random.seed(1)
tries = [random.uniform(1 / 600, 1 / 60) for _ in range(200)]
for name, s in surveys.items():
    print(f"3. {name}: strength {s.fit(f, d)[0]:.0f} at the clock, at most {max(s.fit(x, 0.0)[0] for x in tries):.0f} at {len(tries)} random clocks from 60 to 600 s")
print("   Strengths are worked out more simply here than in the study (231 in ATLAS, 209 in ZTF, mark 32), so the numbers differ")

heights = {n: s.fit(f, d)[1] for n, s in surveys.items()}
at = [math.atan2(h[1], h[0]) / 2 / math.pi for h in (heights["ztf"], heights["atlas"])]
print(f"4. The flashes come at the same moment: ZTF minus ATLAS {((at[0] - at[1] + 0.5) % 1 - 0.5) * CLOCK:+.1f} s (page: within 1.5 +- 2.7 s)")

for name, s in surveys.items():
    high, low = (math.hypot(*s.fit(f, d, (1,), part)[1]) for part in (0.0, 0.5))
    side = [s.fit(f + k / ORBIT, d, (1,))[0] for k in (-1, 1)]
    print(f"5. {name}: flashes {high / low:.1f} times as high while the slow wave of 3.187 hours is brightest as while it is faintest; "
          f"strength of the clock minus and plus one orbit {side[0]:.0f} and {side[1]:.0f}")
print("   This link was seen only in a look after the result")

for name in ("ATLAS", "ZTF"):
    v = [float(r["light_change"]) for r in table("clock.csv") if r["survey"] == name]
    n = [int(r["pictures"]) for r in table("clock.csv") if r["survey"] == name]
    print(f"6. Plot, {name}: from {100 * min(v):.0f}% to {100 * max(v):+.0f}% of the usual light, {min(n)} to {max(n)} pictures in an average, {sum(n)} in all")
print(f"7. Infrared color W1-W2 (CatWISE): 16.57 - 16.17 = {16.57 - 16.17:.2f}; the earlier search asked for more than 0.5")
