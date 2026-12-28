"""Slopes of the radio spectra in spectra.csv: S ~ frequency ** slope.
For each find it takes the slope from LOFAR's point at 144 MHz to every other point and averages them with weights.
The 10 percent uncertainty of LOFAR's light scale is common to all pairs, so it is added once at the end.
Run: python3 slopes.py"""
import csv, math, os
rows = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spectra.csv'))))
for find in dict.fromkeys(r['find'] for r in rows):
    p = [(float(r['frequency_MHz']), float(r['light_mJy']), float(r['error_mJy']), r['survey']) for r in rows if r['find'] == find]
    f0, s0, e0, _ = p[0]; pairs = []
    for f, s, e, name in p[1:]:
        L = math.log(f / f0); a = math.log(s / s0) / L; pairs.append((a, e / s / L, L, name))
        print(f'{find}: 144 MHz to {f:.0f} MHz ({name}): {a:.2f} +/- {e / s / L:.2f}')
    w = [1 / q[1] ** 2 for q in pairs]; a = sum(v * q[0] for v, q in zip(w, pairs)) / sum(w)
    common = e0 / s0 * sum(v / q[2] for v, q in zip(w, pairs)) / sum(w)
    print(f'{find}: together {a:.2f} +/- {math.hypot(sum(w) ** -.5, common):.2f}\n')
