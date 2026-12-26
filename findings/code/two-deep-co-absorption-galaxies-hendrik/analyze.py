#!/usr/bin/env python3
# Depth of the CO band at 4.6 to 4.8 micron (rest frame) in SPHEREx data. Standard library only.
import csv, math, os
R = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "spherex.csv"))))
med = lambda v: sorted(v)[len(v) // 2]
def get(o, a, b, z, half=None):
    v = [(float(r["mjd"]), float(r["flux_mjy"])) for r in R if r["object"] == o and a <= float(r["wavelength_um"]) / (1 + z) < b]
    return v
for o, z, red in (("IRAS 12585+4317", .0592, None), ("IRAS 07449-5446", .0311, (4.82, 4.88)), ("comparison star", .0311, (4.82, 4.88))):
    blue = [y for _, y in get(o, 4.38, 4.45, z)]; inn = get(o, 4.57, 4.63, z); c = med(blue)
    f = med([y for _, y in inn])
    print(f"{o}: {c:.2f} mJy next to the band, {f:.2f} mJy inside, {100 * (1 - f / c):.0f}% missing, depth {math.log(c / f):.2f}")
    if red: print(f"  long side of the band: {med([y for _, y in get(o, *red, z)]):.2f} mJy")
    t = sorted(x[0] for x in inn); g = max(range(1, len(t)), key=lambda i: t[i] - t[i - 1]); cut = (t[g] + t[g - 1]) / 2
    print("  inside, first and second pass:", ", ".join(f"{med([y for s, y in inn if (s < cut) == k]):.2f}" for k in (True, False)), "mJy")
