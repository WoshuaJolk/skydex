"""Measures the line at 5.658 micrometers again in two public spectra and recalculates the amounts. Python 3, nothing to install, a few seconds.

The fit is simpler than the one of the study, so the numbers differ a little. The study's numbers stand behind them in brackets."""
import csv
import math
import pathlib
import random

HERE = pathlib.Path(__file__).parent
C = 299792.458                 # km/s
SHARPNESS = 3400               # wavelength divided by the width of a line in this instrument
GERMANIUM = 5.65817            # micrometers, from the lists of NIST


def level_step(low, high, charge, mass):
    """Wavelength of light from an atom with one electron left (hydrogen, or helium that has lost one)."""
    rydberg = 109737.31568 / (1 + 1 / (1836.15 * mass))
    return 1e4 / (charge ** 2 * rydberg * (1 / low ** 2 - 1 / high ** 2))


HYDROGEN = level_step(7, 15, 1, 1.0)
HELIUM = level_step(13, 23, 2, 3.973)
SISTER = level_step(9, 11, 2, 3.973)
OTHERS = [level_step(7, k, 1, 1.0) for k in (16, 17, 18)] + [5.34017, 5.3775, 5.51116, 5.5738, 5.5806, 5.5961, 5.7091]
LINES = [GERMANIUM, HYDROGEN, SISTER] + OTHERS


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


def height(light, place):
    """Height of a line at this wavelength on a smooth curve, known neighbours fitted along."""
    width, reach = place / SHARPNESS / 2.3548, 8 * place / SHARPNESS
    part = [p for p in light if abs(p[0] - place) < reach]
    if len(part) < 12 or part[0][0] > place - reach * 0.6 or part[-1][0] < place + reach * 0.6:
        return None
    near = [k for k in LINES if abs(k / place - 1) * C > 60 and abs(k - place) < reach * 1.25]
    rows = []
    for x, _ in part:
        u = (x - place) / reach
        rows.append([math.exp(-0.5 * ((x - k) / width) ** 2) for k in [place] + near] + [1.0, u, u * u])
    n = len(rows[0])
    a = [[sum(r[i] * r[j] for r in rows) for j in range(n)] for i in range(n)]
    return solve(a, [sum(r[i] * p[1] for r, p in zip(rows, part)) for i in range(n)])[0]


def measure(light, low, high):
    random.seed(4)
    empty = []
    while len(empty) < 300:
        place = random.uniform(low, high)
        if min(abs(k / place - 1) for k in LINES) * SHARPNESS >= 2:
            value = height(light, place)
            if value is not None:
                empty.append(value)
    empty.sort()
    middle = empty[len(empty) // 2]
    noise = 1.4826 * sorted(abs(v - middle) for v in empty)[len(empty) // 2]
    return [height(light, k) - middle for k in (GERMANIUM, HYDROGEN)], middle, noise


print(f"1. Helium's line lies {(HELIUM / GERMANIUM - 1) * C:.1f} km/s from germanium's [6]. Helium's sister line: {SISTER:.4f} micrometers")

light = [(float(r["wavelength_at_rest_micrometers"]), float(r["light_any_scale"])) for r in csv.DictReader(open(HERE / "ic418_spectrum.csv"))]
(line, hydrogen), middle, noise = measure(light, 5.41, 5.70)
sister = height(light, SISTER) - middle
speed = max(range(-60, 61), key=lambda v: height(light, GERMANIUM * (1 + v / C)))
print(f"2. IC 418: {line / noise:.0f} times the noise [62], {line / hydrogen:.3f} of hydrogen's line at 5.7115 [0.385], {speed:+d} km/s from germanium's place [-4]")
print(f"   helium's sister line {sister / hydrogen:.3f} of hydrogen [0.022], so helium gives at most {100 * 0.058 * max(sister + 2 * noise, 0) / line:.1f} percent [0.5, written as 1]")

runs = {}
for r in csv.DictReader(open(HERE / "smp_lmc_058_spectrum.csv")):
    if r["run"] in "12":
        runs.setdefault(float(r["wavelength_at_rest_micrometers"]), []).append(float(r["light_above_smooth_part_mJy"]))
light = sorted((k, sum(v) / len(v)) for k, v in runs.items())
(line, hydrogen), middle, noise = measure(light, 5.585, 5.70)
print(f"3. SMP LMC 058, runs 1 and 2: {line / noise:.0f} times the noise [12], {line / hydrogen:.2f} +- {noise / hydrogen:.2f} of hydrogen [0.49 +- 0.05]")


def shine(place, upper, lower, strength, kelvin, electrons):
    """Light of one ion with two levels."""
    down = electrons * 8.63e-6 * strength / (upper * math.sqrt(kelvin))
    up = down * upper / lower * math.exp(-14387.77 / place / kelvin)
    fall = 2.697e13 / (place * 1e4) ** 3 * (4 / 3) / upper
    return up / (fall + down + up) * fall / place


SUN = 10 ** (3.65 - 6.40)      # germanium atoms for one argon atom
print("4. Germanium against argon, the Sun = 1, if both shine from the same gas and all germanium and argon there have lost one electron:")
for name, ratio, gas, page in (("IC 418", 4.30e-5 / 6.35e-3, ((1.0e4, 1e3), (1.0e4, 1e4)), "0.5 to 1.2"),
                               ("NGC 7027", 9.05e-4 / 1.00e-2, ((1.0e4, 1e4), (1.2e4, 5e4), (1.4e4, 1e5)), "7 to 17")):
    need = [ratio / (shine(GERMANIUM, 4, 2, guess, t, n) / shine(6.98527, 2, 4, 2.9, t, n)) / SUN for t, n in gas for guess in (4, 6, 10)]
    print(f"   {name}: {min(need):.1f} to {max(need):.1f} [{page}]. How easily electrons excite germanium is a guess (4, 6 or 10)")
