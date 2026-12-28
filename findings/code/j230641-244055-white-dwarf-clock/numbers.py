"""Recalculates the main numbers of the entry from pulse_times.csv. Python 3, nothing to install, about a second."""
import csv
import math
import pathlib

F = 0.01084789977807714        # flashes per second on 27 January 2022 (paper, equation 1)
D = -3.535423550858145e-17     # change of that rate, Hz per second (paper, equation 1)
YEAR = 365.25 * 86400
ROWS = list(csv.DictReader(open(pathlib.Path(__file__).with_name("pulse_times.csv"), encoding="utf-8")))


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
other = 1 / (F - 1 / 86164.0905)
print(f"6. One flash fewer per turn of the Earth: {other:.4f} s. Published {published} +- 0.03 s, ours is {(published - 1 / F) / 0.03:.1f} of these errors away")

page, page_error = -3.90, 0.33
print(f"7. Visible light only, first fit: {page:.2f} +- {page_error}; the common clock's {D * 1e17:.2f} lies {abs(page - D * 1e17) / page_error:.1f} of its errors away")
