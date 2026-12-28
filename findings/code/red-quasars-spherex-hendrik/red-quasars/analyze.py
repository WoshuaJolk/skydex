#!/usr/bin/env python3
# Strength of the H alpha line of the five plotted quasars, and an overview of the list. Standard library only.
import csv, os
from statistics import median
H = os.path.dirname(os.path.abspath(__file__)); R = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
T = R("redshifts.csv"); S = R("spherex.csv"); Z = {r["name"]: float(r["z"]) for r in T}
z = [float(r["z"]) for r in T]; print(f"{len(T)} redshifts from {min(z):.2f} to {max(z):.2f}, median {median(z):.2f}; " + ", ".join(f"{sum(r['confidence'] == c for r in T)} {c}" for c in ("very likely", "likely", "possible")))
def mean(q):
    w = [1 / (r[2] ** 2 + (.02 * r[1]) ** 2) for r in q]; return sum(a * r[1] for a, r in zip(w, q)) / sum(w), sum(w) ** -.5
for n in dict.fromkeys(r["name"] for r in S):
    q = [(float(r["wavelength_um"]) / (1 + Z[n]), float(r["flux_mjy"]), float(r["err_mjy"])) for r in S if r["name"] == n]
    a, b = mean([r for r in q if .645 < r[0] < .668]), mean([r for r in q if .59 < r[0] < .63 or .69 < r[0] < .74])
    print(f"{n}, z {Z[n]:.2f}: {a[0]:.3f} +- {a[1]:.3f} mJy at H alpha, {b[0]:.3f} +- {b[1]:.3f} mJy beside it")
