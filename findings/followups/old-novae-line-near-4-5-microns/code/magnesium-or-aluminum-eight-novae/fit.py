"""Fits the middle of the line near 4.49 micrometers again, for each of the 14 novae with a strong line.

    python3 fit.py            plain Python 3, no packages, about half a minute

Reads light.csv (the light of each nova in every single picture) and compares with novae.csv.
The model of one visit: a level, a slope, the line, and the argon line beside it. No line may be negative.
The same for all visits of a nova: the middle of the line, the speed of the gas, a small shift of argon.
Errors: the picture's own, 5 in 100 of the light, and 0.002 micrometers in the color of each picture.
"""
import csv
import math
import os
import time

HERE = os.path.dirname(os.path.abspath(__file__))
MAGNESIUM, ALUMINUM, ARGON = 4.4859, 4.4794, 4.5282   # on SPHEREx's own scale, from nebulae
MIDDLES = [4.465 + 0.0005 * i for i in range(91)]
SPEEDS = [500.0 * i for i in range(11)]                # km/s, full width at half height
SHIFTS = [-0.003, -0.0015, 0.0, 0.0015, 0.003]         # of argon
STEP, HALF = 0.00025, 0.18


def color_filter(x):
    """How much of a line gets through SPHEREx's color filter, x micrometers beside its middle."""
    return math.exp(-0.5 * abs(x / 0.0145) ** 3.07)


def make_table(speed):
    """The filter, widened by gas that flies apart."""
    n = int(HALF / STEP)
    if speed < 100:
        return [color_filter(i * STEP) for i in range(-n, n + 1)]
    sigma = speed / 299792.0 * 4.487 / 2.3548
    nodes = [(k * sigma / 10, math.exp(-0.5 * (k / 10) ** 2)) for k in range(-45, 46)]
    total = sum(w for _, w in nodes)
    return [sum(w * color_filter(i * STEP - u) for u, w in nodes) / total for i in range(-n, n + 1)]


TABLES = {s: make_table(s) for s in SPEEDS}


def height(x, speed):
    """The table between its steps."""
    p = (x + HALF) / STEP
    i = int(p)
    if p < 0 or i + 1 >= len(TABLES[speed]):
        return 0.0
    t = TABLES[speed]
    return t[i] + (p - i) * (t[i + 1] - t[i])


def solve(columns, f, e):
    """Weighted least squares; returns the values and the misfit."""
    n = len(columns)
    w = [1 / (x * x) for x in e]
    a = [[sum(p * q * v for p, q, v in zip(columns[i], columns[j], w)) for j in range(n)]
         + [sum(p * q * v for p, q, v in zip(columns[i], f, w))] for i in range(n)]
    for i in range(n):
        p = max(range(i, n), key=lambda k: abs(a[k][i]))
        a[i], a[p] = a[p], a[i]
        if abs(a[i][i]) < 1e-12:
            return None, float('inf')
        for k in range(n):
            if k != i:
                m = a[k][i] / a[i][i]
                if m:
                    a[k] = [x - m * y for x, y in zip(a[k], a[i])]
    x = [a[i][n] / a[i][i] for i in range(n)]
    return x, sum(v * (y - sum(c[k] * q for c, q in zip(columns, x))) ** 2 for k, (y, v) in enumerate(zip(f, w)))


def not_negative(g, h, one, z, f, e):
    """Heights of line and argon not below zero, level and slope free."""
    x, chi = solve([g, h, one, z], f, e)
    if x and x[0] >= 0 and x[1] >= 0:
        return x[0], x[1], chi
    best = None
    for use in ((1, 0), (0, 1), (0, 0)):
        x, chi = solve([c for c, u in zip((g, h), use) if u] + [one, z], f, e)
        if x is None:
            continue
        a, b = (x[0], 0.0) if use == (1, 0) else (0.0, x[0]) if use == (0, 1) else (0.0, 0.0)
        if a >= 0 and b >= 0 and (best is None or chi < best[2]):
            best = (a, b, chi)
    return best


def visit(v, g, dg, h, dh):
    """Misfit of one visit, with the terms for the size of the errors."""
    f, e0 = v['f'], v['e']
    flank = [0.0] * len(f)
    for _ in range(3):
        e = [math.sqrt(a * a + (0.05 * b) ** 2 + c * c) for a, b, c in zip(e0, f, flank)]
        a, b, chi = not_negative(g, h, v['one'], v['z'], f, e)
        flank = [0.002 * math.hypot(a * p, b * q) for p, q in zip(dg, dh)]
    return chi + 2 * sum(math.log(x / math.hypot(y, 0.05 * abs(q))) for x, y, q in zip(e, e0, f)), chi


def curve(v, middle, speed):
    g = [height(w - middle, speed) for w in v['w']]
    return g, [abs(height(w - middle + 1e-4, speed) - y) / 1e-4 for w, y in zip(v['w'], g)]


def middle_of(visits):
    argon = [[[curve(v, ARGON + a, s) for v in visits] for a in SHIFTS] for s in SPEEDS]
    best = []
    for c in MIDDLES:
        row = None
        for j, s in enumerate(SPEEDS):
            line = [curve(v, c, s) for v in visits]
            for k, a in enumerate(SHIFTS):
                q = [visit(v, *line[i], *argon[j][k][i]) for i, v in enumerate(visits)]
                t = sum(x[0] for x in q) + (a / 0.0015) ** 2
                if row is None or t < row[0]:
                    row = (t, sum(x[1] for x in q), s)
        best.append(row)
    i = min(range(len(best)), key=lambda k: best[k][0])
    free = max(sum(len(v['f']) - 4 for v in visits) - 2, 1)
    blow = max(1.0, best[i][1] / free)
    p = [(b[0] - best[i][0]) / blow for b in best]
    near = [k for k in range(len(p)) if p[k] <= 1]
    error = (MIDDLES[min(near[-1] + 1, len(p) - 1)] - MIDDLES[max(near[0] - 1, 0)]) / 2 - 0.00025
    m = MIDDLES[i]
    if 0 < i < len(p) - 1 and p[i - 1] - 2 * p[i] + p[i + 1] > 0:
        m += 0.5 * (p[i - 1] - p[i + 1]) / (p[i - 1] - 2 * p[i] + p[i + 1]) * 0.0005

    def worse(at):
        x = (at - MIDDLES[0]) / 0.0005
        k = int(x)
        return p[k] + (x - k) * (p[k + 1] - p[k])
    return m, error, best[i][2], worse(MAGNESIUM), worse(ALUMINUM)


def main():
    light = {}
    for r in csv.DictReader(open(os.path.join(HERE, 'light.csv'), encoding='utf-8')):
        v = light.setdefault(r['nova'], {}).setdefault(r['visit'], dict(w=[], f=[], e=[]))
        v['w'].append(float(r['color_micrometers']))
        v['f'].append(float(r['light_millijansky']))
        v['e'].append(float(r['error']))
    start, off = time.time(), 0
    print('nova           pictures   middle again     in novae.csv      speed   worse as magnesium / aluminum (again | table)')
    for r in csv.DictReader(open(os.path.join(HERE, 'novae.csv'), encoding='utf-8')):
        visits = list(light[r['nova']].values())
        for v in visits:
            v['one'] = [1.0] * len(v['w'])
            v['z'] = [(w - 4.5) / 0.1 for w in v['w']]
        m, e, s, mg, al = middle_of(visits)
        off = max(off, abs(m - float(r['middle_micrometers'])))
        print('%-13s %5d     %.4f %.4f    %.4f %.4f    %5.0f   %5.1f %5.1f | %5s %5s' % (
            r['nova'], sum(len(v['f']) for v in visits), m, e, float(r['middle_micrometers']), float(r['error']), s, mg, al,
            r['misfit_worse_if_magnesium'], r['misfit_worse_if_aluminum']), flush=True)
    print('largest difference of a middle: %.5f micrometers (%.0f seconds)' % (off, time.time() - start))


if __name__ == '__main__':
    main()
