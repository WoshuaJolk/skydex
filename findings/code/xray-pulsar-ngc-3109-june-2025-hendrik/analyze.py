"""Pulse period search and earlier Chandra counts."""
import csv, os
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
T = {n: np.loadtxt(os.path.join(here, f"arrival_times_{n}.txt")) for n in ("mos1", "mos2", "pn")}
def z2(t, f, n=2):
    return 2 / len(t) * sum(abs(np.exp(2j * np.pi * k * f * t).sum()) ** 2 for k in range(1, n + 1))
al = np.concatenate(list(T.values()))
span = al.max() - al.min()
f = np.arange(1 / 47.2, 1 / 46.2, 0.05 / span)
def best(t):
    z = [z2(t, x) for x in f]
    i = int(np.argmax(z))
    return 1 / f[i], z[i]
p, z = best(al)
print(f"All cameras: {len(al)} photons in {span:.0f} s, period {p:.3f} s, Z2 with two harmonics {z:.0f}, {span / p:.0f} rotations")
for n, t in T.items():
    print("%s alone: %d photons, period %.2f s, Z2 %.0f" % (n, len(t), *best(t)))
for i in range(3):
    t = al[(al >= i * span / 3) & (al < (i + 1) * span / 3)]
    print("Part %d of 3: %d photons, Z2 at the same period %.0f" % (i + 1, len(t), z2(t, 1 / p)))
print(f"Power at the full period {z2(al, 1 / p, 1):.0f}, at half the period {z2(al, 2 / p, 1):.0f}")
c = list(csv.DictReader(open(os.path.join(here, "chandra_counts.csv"))))
print("Chandra 2022 to 2024: %d photons in %d s, %.1f expected from the background" % (sum(int(x["counts_3arcsec"]) for x in c), sum(int(x["exposure_s"]) for x in c), sum(float(x["background_expected"]) for x in c)))
