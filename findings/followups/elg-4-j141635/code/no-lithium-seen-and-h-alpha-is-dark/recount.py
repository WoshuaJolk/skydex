"""Counts the numbers of the follow-up again. Plain Python, no packages.

    python3 recount.py
    python3 recount.py --chart     (also writes chart.csv)

stretches.csv holds the light around H-alpha and lithium in three public ESPaDOnS spectra,
ztf-light.csv the star's light in green (g) and red (r) from the Zwicky Transient Facility.
The way of measuring is that of li.py, li2.py and li3.py."""
import csv
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
C = 299792.458  # speed of light, km/s
LITHIUM, H_ALPHA, CALCIUM, IRON = 6707.84, 6562.80, 6717.681, 6705.102
STARS = [("3107545i", "ELG-4, 20 January 2025", 2.0), ("3107546i", "4404112795931977984, 20 January 2025", -10.0),
         ("3107103i", "4404112795931977984, 17 January 2025, at dawn", -10.0)]


def median(v):
    v = sorted(v)
    n = len(v)
    return (v[(n - 1) // 2] + v[n // 2]) / 2


def percentile(v, p):
    v = sorted(v)
    x = (len(v) - 1) * p / 100
    i = int(x)
    return v[i] + (x - i) * (v[min(i + 1, len(v) - 1)] - v[i])


def scatter(v):
    m = sum(v) / len(v)
    return math.sqrt(sum((a - m) ** 2 for a in v) / len(v))


def line(x, y):
    mx, my = sum(x) / len(x), sum(y) / len(y)
    b = sum((p - mx) * (q - my) for p, q in zip(x, y)) / sum((p - mx) ** 2 for p in x)
    return my - b * mx, b


def steps(w):
    return [w[1] - w[0]] + [(b - a) / 2 for a, b in zip(w, w[2:])] + [w[-1] - w[-2]]


def level(spec, speed, rest, half, beside):
    """The light around a line, divided by the level beside it: distance, missing light, error, step."""
    at = rest * (1 + speed / C)
    q = [p for p in spec if at - beside - half < p[0] < at + beside + half]
    x, m = [p[0] - at for p in q], median([p[1] for p in q])
    r = [p[1] / m for p in q]
    out = [i for i, a in enumerate(x) if abs(a) > half + 0.2]
    a, b = line([x[i] for i in out], [r[i] for i in out])
    s = scatter([r[i] for i in out])
    up = [i for i in out if r[i] - (a + b * x[i]) > -0.5 * s]
    a, b = line([x[i] for i in up], [r[i] for i in up])
    dark = [1 - v / (a + b * u) for u, v in zip(x, r)]
    base = scatter([dark[i] for i in out])
    err = [max(p[2] / m, 0.5 * base) for p in q]
    return x, dark, err, steps([p[0] for p in q])


def width(spec, speed, rest, half, beside):
    """Missing light in milliangstroms (plus: a dark line) within half angstroms of the line, and its error."""
    x, dark, err, dw = level(spec, speed, rest, half, beside)
    k = [i for i, u in enumerate(x) if abs(u) <= half]
    return 1e3 * sum(dark[i] * dw[i] for i in k), 1e3 * math.sqrt(sum((err[i] * dw[i]) ** 2 for i in k))


def plant(spec, speed, rest, strength, broad=0.35):
    """The same spectrum with a made-up dark line of that many milliangstroms."""
    at, deep = rest * (1 + speed / C), strength / 1e3 / (broad * 1.0645)
    return [(w, s * (1 - deep * math.exp(-4 * math.log(2) * ((w - at) / broad) ** 2)), e) for w, s, e in spec]


def middle(spec, rest, near):
    """Speed from the center of a dark line."""
    q = [p for p in spec if abs(p[0] - near) < 3]
    top = percentile([p[1] for p in q], 80)
    k = [(p[0], max(0.0, top - p[1])) for p in q if abs(p[0] - near) < 0.4]
    return (sum(a * b for a, b in k) / sum(b for _, b in k) / rest - 1) * C


# Lithium by age and temperature: Jeffries and others 2023 (arXiv 2304.12197), equations 2 to 4 and Table 3
def lithium_width(temp, myr):
    x = math.log10(temp) - 3.524
    a, b = 291.3 - 20687 * x * x / (2 * 3.524), 0.111 + 164.7 * x * x / (2 * 3.524)
    c = 7.131 + (-6.44 if x < 0 else 4.040) * x
    return a * (1 - math.tanh((math.log10(myr * 1e6) - c) / b))


def star_to_star(temp, myr):
    y = math.log10(myr * 1e6)
    slope = abs(lithium_width(temp, 10 ** (y - 6 + 1e-4)) - lithium_width(temp, 10 ** (y - 6 - 1e-4))) / 2e-4
    f = 0.079 + (0.219 * math.exp(-(y - 8) ** 2 / 0.08) if 4200 < temp < 5200 else 0)
    return math.hypot(84.3 * math.exp(-0.47 * (y - 6)) + 1.8, f * slope)


def chart(spec, speed):
    """ELG-4's two lines on one scale, in steps of 0.1 angstrom, and a drawn line as in a very young star."""
    a, b = (level(spec, speed, rest, half, 6)[:2] for rest, half in ((H_ALPHA, 3.0), (LITHIUM, 0.35)))
    deep = 0.565 / (0.7 * 1.0645)  # 565 milliangstroms, 0.7 angstroms broad
    with open(HERE / "chart.csv", "w", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["distance_angstrom", "h_alpha", "lithium", "lithium_at_10_million_years_drawn"])
        for i in range(-20, 21):
            m = i / 10
            row = [sum(v) / len(v) for v in ([1 - d for u, d in zip(x, dark) if m - 0.05 <= u < m + 0.05] for x, dark in (a, b))]
            out.writerow([m, *("%.3f" % v for v in row), "%.3f" % (1 - deep * math.exp(-4 * math.log(2) * (m / 0.7) ** 2))])


def main():
    spectra = {}
    with open(HERE / "stretches.csv", newline="") as f:
        for r in csv.DictReader(f):
            spectra.setdefault(r["file"], []).append(tuple(float(r[k]) for k in ("wavelength_angstrom", "light", "error")))
    found = {}
    for name, label, v in STARS:
        s = spectra[name]
        print(f"\n{name}: {label}")
        for word, rest, half, beside in (("calcium 6717.7", CALCIUM, 0.4, 3), ("iron 6705.1", IRON, 0.3, 3), ("lithium 6707.8", LITHIUM, 0.35, 3)):
            print("  %-15s %4.0f ± %.0f milliangstroms" % (word, *width(s, v, rest, half, beside)))
        a, b = width(s, v, H_ALPHA, 3.0, 6)
        print("  %-15s %.2f ± %.2f angstroms (plus: dark)" % ("H-alpha", a / 1e3, b / 1e3))
        li, err = width(s, v, LITHIUM, 0.35, 3)
        back = [width(plant(s, v, LITHIUM, m), v, LITHIUM, 0.35, 3)[0] for m in (50, 100)]
        print("  made-up lithium of 50 and 100 adds %.0f and %.0f" % (back[0] - li, back[1] - li))
        places = [6690 + 0.7 * i for i in range(65) if 6690 + 0.7 * i < 6735]
        others = [width(s, v, p, 0.35, 3)[0] for p in places if min(abs(p - 6717.68), abs(p - 6705.1), abs(p - 6707.84)) > 1.1]
        q1, mid, q3 = (percentile(others, p) for p in (25, 50, 75))
        rough = 1.4826 * median([abs(o - mid) for o in others])
        print("  %d other places nearby: median %.0f, middle half %.0f to %.0f, highest %.0f, usual scatter %.0f" % (len(others), mid, q1, q3, max(others), rough))
        print("  %d of them read at least as much as the lithium place, %d as much as with a made-up 50 (%.0f)" % (sum(o >= li for o in others), sum(o >= back[0] for o in others), back[0]))
        print("  limit: %.0f by three errors of the light alone, %.0f by three times that scatter with the median taken off, %.0f without taking it off" % (li + 3 * err, li - mid + 3 * rough, li + 3 * rough))
        print("  speed from calcium and iron: %.1f and %.1f km/s" % tuple(middle(s, r, r * (1 + v / C)) for r in (CALCIUM, IRON)))
        found[name] = (li, err, rough)

    li, err, rough = found["3107545i"]
    strict = li + 3 * rough
    print("\nAge by lithium (million years), after Jeffries and others 2023")
    print("  temperature  at 10  at 20  at 50 (usual width in milliangstroms) | usual width below %.0f from | below %.0f from | youngest age within 2 errors of our reading" % (strict, li))
    for temp in (3481, 3500, 3600, 3700, 3800, 4000, 4190):
        below = [next(a for a in range(5, 3000) if lithium_width(temp, a) < w) for w in (strict, li)]
        young = next(a for a in range(5, 3000) if abs(lithium_width(temp, a) - li) < 2 * math.hypot(star_to_star(temp, a), err))
        rougher = next(a for a in range(5, 3000) if abs(lithium_width(temp, a) - li) < 2 * math.hypot(star_to_star(temp, a), rough))
        print("  %d K  %5.0f  %5.0f  %5.0f | %d | %d | %d (%d with the larger scatter)" % (temp, *(lithium_width(temp, a) for a in (10, 20, 50)), *below, young, rougher))


    print("\nThe star's light (magnitudes, smaller is brighter) around the spectrum of day 60695.612")
    with open(HERE / "ztf-light.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    for band in "gr":
        v = [(float(r["day_mjd"]), float(r["magnitude"])) for r in rows if r["band"] == band]
        day, mag = min(v, key=lambda p: abs(p[0] - 60695.612))
        m = [p[1] for p in v]
        print("  %s: %d measurements, the middle 90 of 100 between %.2f and %.2f. Nearest, %.1f hours away: %.2f. %.0f of 100 are brighter"
              % (band, len(v), percentile(m, 5), percentile(m, 95), abs(day - 60695.612) * 24, mag, 100 * sum(a < mag for a in m) / len(m)))

    if "--chart" in sys.argv:
        chart(spectra["3107545i"], 2.0)


if __name__ == "__main__":
    main()
