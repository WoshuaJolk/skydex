"""Recalculates the main numbers of the entry from the tables beside this file. Python 3, nothing to install, about a second."""
import csv
import math
import pathlib

F = 0.01084789977807714        # flashes per second on 27 January 2022 (paper, equation 1)
D = -3.535423550858145e-17     # change of that rate, Hz per second (paper, equation 1)
YEAR = 365.25 * 86400
ORBIT = 1 / (3.4939461 * 3600)  # orbits per second
DAY = 1 / 86400                # one flash a day, in hertz


def table(name):
    """The rows of a table that lies beside this file."""
    return list(csv.DictReader(open(pathlib.Path(__file__).with_name(name), encoding="utf-8")))


ROWS = table("pulse_times.csv")


def chance(misfit, free):
    """How often chance alone gives a misfit (chi-square) at least this large."""
    x = misfit / 2
    if free % 2 == 0:
        return math.exp(-x) * sum(x ** k / math.factorial(k) for k in range(free // 2))
    return math.erfc(math.sqrt(x)) + math.exp(-x) * sum(x ** (k + 0.5) / math.gamma(k + 1.5) for k in range(free // 2))


def wrap(x):
    """An offset in turns, moved to between -0.5 and +0.5."""
    return (x + 0.5) % 1 - 0.5


def solve(a, b):
    """Solves a small set of linear equations; also returns the inverse of a."""
    n = len(b)
    m = [list(map(float, a[i])) + [float(b[i])] + [float(i == j) for j in range(n)] for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(m[r][i]))
        m[i], m[p] = m[p], m[i]
        m[i] = [v / m[i][i] for v in m[i]]
        for r in range(n):
            if r != i:
                m[r] = [v - m[r][i] * w for v, w in zip(m[r], m[i])]
    return [r[n] for r in m], [r[n + 1:] for r in m]


def parabola(rows, choice, bend=True):
    """Best rate (and change of the rate) through the flash times; every survey may have its own fixed offset."""
    names = sorted({r["series"] for r in rows})
    t = [float(r["seconds_from_T0"]) / 1e8 for r in rows]
    mid = (max(t) + min(t)) / 2
    base = [[float(r["series"] == n) for n in names] + [x - mid] + ([(x - mid) ** 2 / 2] if bend else []) for r, x in zip(rows, t)]
    w = [float(r["error_turns"]) ** -2 for r in rows]
    k = len(base[0])
    a = [[sum(wi * b[i] * b[j] for wi, b in zip(w, base)) for j in range(k)] for i in range(k)]
    v = [sum(wi * b[i] * y for wi, b, y in zip(w, base, choice)) for i in range(k)]
    z, inverse = solve(a, v)
    chi2 = sum(wi * (y - sum(p * q for p, q in zip(z, b))) ** 2 for wi, b, y in zip(w, base, choice))
    return z[-1], math.sqrt(inverse[-1][-1]), chi2, len(rows) - k


def times(rows):
    """For each piece the time nearer to the common clock; some pieces allow a second one about half a turn away."""
    out = []
    for r in rows:
        v = [wrap(float(r["offset_turns"]))]
        if r["second_offset_turns"] and float(r["second_worse_by"]) < 9:
            v.append(wrap(float(r["second_offset_turns"])))
        out.append(min(v, key=abs))
    return out


def delay(seconds):
    """How late the flashes are, in seconds, against a clock that keeps its rate of January 2022."""
    return -D / 2 * seconds ** 2 / F


used = [r for r in ROWS if r["used"] == "yes"]
fitted = [r for r in used if r["in_common_fit"] == "yes"]
gaia = [r for r in used if r["series"] == "Gaia"]

print(f"1. Clock on 27 January 2022: one flash every {1 / F:.5f} s. It grows by {-D / F ** 2:.2e} s per second, "
      f"or {-D / F ** 2 * 10 * YEAR * 1000:.2f} thousandths of a second in ten years")
span = 11.2 * YEAR
print(f"2. Against a clock that keeps its rate of October 2015, the flashes of December 2026 come {-D / 2 * span ** 2 / F / 60:.1f} minutes late")

for name, rows in ((f"{len(fitted)} flash times of ZTF, ATLAS and infrared light", fitted), (f"the same and {len(gaia)} of Gaia", used)):
    s, e, chi2, free = parabola(rows, times(rows))
    print(f"3. {name}: change of the rate {D * 1e17 + s * 10:.2f} +- {e * 10:.2f} (1e-17 Hz per second), misfit {chi2:.1f} for {free}")
print("   This +- takes for granted that the clock doesn't wander. The entry quotes the wider range of the paper, -4.18 to -3.26")

late = [abs(o) / F for o in times(gaia)]
print(f"4. Gaia's {len(gaia)} flash times weren't used for the clock. The farthest is {max(late):.1f} s away from it")

early, last = (2013.5 + 2016.5) / 2, (2022.5 + 2025.5) / 2
print(f"5. What this clock expects between the middles of 2013.5-2016.5 and 2022.5-2025.5: a rate lower by {-D * (last - early) * YEAR * 1e9:.1f} nHz "
      "(the paper gives 9.2 for the real dates, and 8.7 +- 0.7 as measured)")

published = 92.28
other = 1 / (F - DAY)
print(f"6. One flash a day fewer: {other:.4f} s. Published {published} +- 0.03 s, ours is {(published - 1 / F) / 0.03:.1f} of these errors away; "
      f"in the published rate, 10.836 +- 0.003 mHz, it is {(F * 1e3 - 10.836) / 0.003:.1f}")

# --- the rate in blocks of years: no flash is counted from one block to the next ---
seven = [r for r in table("rates.csv") if r["light"] == "all light"]
x = [float(r["mean_year"]) for r in seven]
y = [float(r["nHz_beside_10.8479_mHz"]) for r in seven]
w = [float(r["error_nHz"]) ** -2 for r in seven]
total = sum(w)
mx, my = (sum(a * b for a, b in zip(w, v)) / total for v in (x, y))
sxx = sum(a * (b - mx) ** 2 for a, b in zip(w, x))
slope = sum(a * (b - mx) * (c - my) for a, b, c in zip(w, x, y)) / sxx
line = sum(a * (c - my - slope * (b - mx)) ** 2 for a, b, c in zip(w, x, y))
steady = sum(a * (c - my) ** 2 for a, c in zip(w, y))
unit = 1e-9 / YEAR * 1e17
print(f"7. {len(seven)} blocks of two years: a straight line falls by {-slope * unit:.2f} +- {unit / math.sqrt(sxx):.2f} (1e-17 Hz per second), "
      f"misfit {line:.1f} for {len(seven) - 2}; a steady rate {steady:.0f} for {len(seven) - 1}")

cuts = [(r["light"], -float(r["change_1e-17_Hz_per_s"]), float(r["error"]), float(r["misfit_line"]), int(r["rates_used"]) - 2) for r in table("rate_cuts.csv")]
for light in ("all light", "without Gaia"):
    v = [c[1] for c in cuts if c[0] == light]
    mean = sum(v) / len(v)
    scatter = math.sqrt(sum((a - mean) ** 2 for a in v) / (len(v) - 1))
    print(f"8. {light}, {len(v)} cuts: the fall lies between {min(v):.2f} and {max(v):.2f}, mean {mean:.2f}, scatter {scatter:.2f}")
poor = sum(chance(m, free) < 0.05 for _, _, _, m, free in cuts)
wide = [v / e / max(1, math.sqrt(m / free)) for _, v, e, m, free in cuts]
print(f"   All {len(cuts)} cuts: at least {min(v / e for _, v, e, _, _ in cuts):.1f} errors from zero; a straight line fits poorly in {poor} "
      f"(chance below 5 in 100); with errors widened to match, {min(wide):.1f} to {max(wide):.0f} errors")

# --- the four published rhythms: (times the clock, orbits beside it, mHz, error) ---
LINES = ((1, 0, 10.836, 0.003), (2, 0, 21.685, 0.004), (2, 2, 21.853, 0.005), (3, 1, 32.62, 0.02))


def misfit(f, wider=1):
    """Misfit of the published rhythms to one clock with the rate f (mHz)."""
    return sum(((p - k * ORBIT * 1e3 - m * f) / (wider * e)) ** 2 for m, k, p, e in LINES)


a = sum((m / e) ** 2 for m, k, p, e in LINES)
free = sum(m * (p - k * ORBIT * 1e3) / e ** 2 for m, k, p, e in LINES) / a
ours, lower = F * 1e3, (F - DAY) * 1e3
print(f"9. Four published rhythms: one free clock runs at {free:.4f} +- {a ** -0.5:.4f} mHz, misfit {misfit(free):.1f} for 3 (chance {100 * chance(misfit(free), 3):.0f} in 100), "
      f"{(ours - free) * a ** 0.5:.1f} errors from ours and {(free - lower) * a ** 0.5:.1f} from one flash a day fewer")
print(f"   At our rate {misfit(ours):.0f} for 4, at one flash a day fewer {misfit(lower):.0f}; with errors twice as large {misfit(ours, 2):.1f} at ours")

# --- side waves ---
gain = {(int(r["times_clock"]), int(r["orbits_beside"])): float(r["gain"]) for r in table("side_waves.csv")}
fast, slow = (sum(gain[k] for k in ((1, s), (2, s), (2, 2 * s))) for s in (1, -1))
print(f"10. Side waves: the three on the faster side gain {fast:.0f} together, the three on the slower side {slow:.0f}. "
      f"If the clock is the beat, the white dwarf turns once in {1 / (F + ORBIT):.2f} s")
test = table("nameless_test.csv")
made = [r for r in test if r["planted_side"] != "real star"]
real = [r for r in test if r["planted_side"] == "real star"][0]
right = sum(r["planted_side"].split(",")[0] == r["answer"] for r in made)
print(f"    Nameless test: {right} of {len(made)} made-up series named right; the real star was called \"{real['answer']}\", {float(real['difference_in_errors']):.1f} errors, "
      f"slower side {float(real['gain_slower_side']):.0f} (chance reaches {float(real['limit_of_chance']):.0f})")
