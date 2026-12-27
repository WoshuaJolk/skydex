#!/usr/bin/env python3
"""Print how much light is left of each star, from two separate measurements. Python 3 standard library only."""
import csv, os
H = os.path.dirname(os.path.abspath(__file__)); B = {}
for r in csv.DictReader(open(os.path.join(H, "photometry.csv"))): B.setdefault((r["object"], r["band"]), []).append((float(r["year"]), float(r["value"]), float(r["err"])))
for k, v in B.items():
    a, b = min(v), max(v); print(f"{k[0]} {k[1]}: {a[1]} +- {a[2]} microJy ({a[0]:.1f}) -> {b[1]} +- {b[2]} microJy ({b[0]:.1f}), change {(a[1] - b[1]) / (a[2] ** 2 + b[2] ** 2) ** .5:.1f} sigma")
print("Second measurement (CFHT only, relative to the first epoch):")
for r in csv.DictReader(open(os.path.join(H, "pipeline", "cfht_relative.csv"))): print(f"{r['galaxy']} {r['band']} {r['year']}: target {r['target_relative_to_first']}, similar stars {r['neighbours_median']} +- {r['neighbours_scatter']} (n = {r['n_neighbours']})")
