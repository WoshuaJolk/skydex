#!/usr/bin/env python3
"""Print the brightness change per object and station, and the light measured beside the core. Python 3 standard library only."""
import csv, os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pipeline"); G = {}
for r in csv.DictReader(open(os.path.join(P, "mpc_brightness.csv"))):
    G.setdefault((r["object"], r["station"]), []).append((int(r["days_from_perihelion"]), float(r["H"]), r["band"]))
for k in sorted(G):
    a, b = min(G[k]), max(G[k])
    if b[0] - a[0] > 30: print(f"{k[0]} station {k[1]}: H {a[1]} ({a[2]}, day {a[0]:+d}) to {b[1]} ({b[2]}, day {b[0]:+d}), {a[1]-b[1]:+.2f} mag brighter")
for r in csv.DictReader(open(os.path.join(P, "tail_result.csv"))):
    s = [float(r[f"sigma_pa{p}"]) for p in range(0, 360, 45)]
    print(f"{r['object']} {r['sample']:4s} {r['frames']} frames: position angle {r['position_angle_deg']} +- {r['pa_err']} deg, strongest sector {max(s)} sigma at {45*s.index(max(s))} deg, opposite sector {s[(s.index(max(s))+4)%8]} sigma")
