#!/usr/bin/env python3
"""Print the brightness change per passage and station, and the tail measurement. Python 3 standard library only."""
import csv, os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "pipeline"); G = {}
for r in csv.DictReader(open(os.path.join(P, "mpc_brightness.csv"))):
    G.setdefault(("2013" if float(r["jd"]) < 2459000 else "2026", r["station"]), []).append((float(r["H"]), int(r["days_from_perihelion"]), r["band"]))
for k in sorted(G):
    a, b = max(G[k]), min(G[k])
    if len(G[k]) > 1: print(f"{k[0]} station {k[1]}: H {a[0]} ({a[2]}, day {a[1]:+d}) to {b[0]} ({b[2]}, day {b[1]:+d}), {a[0]-b[0]:.2f} mag")
for r in csv.DictReader(open(os.path.join(P, "tail_result.csv"))):
    s = [float(r[f"sigma_pa{p}"]) for p in range(0, 360, 45)]
    print(f"{r['sample']:6s} {r['frames']} frames: light beside the core {r['extra_light_3_9_arcsec']} +- {r['err']} of the core flux, position angle {r['position_angle_deg']} +- {r['pa_err']} deg, strongest sector {max(s)} sigma at {45*s.index(max(s))} deg")
