#!/usr/bin/env python3
"""Absolute brightness of the four objects at every dated MPC measurement (mpc_brightness.csv). Needs numpy.
Observations: MPC API. Distances and phase angle: JPL Horizons. H from the IAU H-G system with G = 0.15; small fixed shifts bring each band to V."""
import csv, json, os, re, urllib.parse, urllib.request
import numpy as np
SHIFT = dict(V=0, R=.4, G=.2, w=.15, g=-.35, r=.2, i=.4, o=.3, c=0)
# perihelion dates (JPL Small-Body Database) and the span used around each
OBJ = {"2022 AB8": (2459723.1, 200), "2017 EM4": (2457787.1, 250), "2010 CA54": (2460805.8, 200), "2020 SO28": (2459232.7, 200)}
rows = []
for name, (peri, span) in OBJ.items():
    req = urllib.request.Request("https://data.minorplanetcenter.net/api/get-obs", data=json.dumps(dict(desigs=[name], output_format=["OBS80"])).encode(), headers={"Content-Type": "application/json"}, method="GET")
    G = {}
    for l in json.loads(urllib.request.urlopen(req, timeout=60).read())[0]["OBS80"].split("\n"):
        if len(l) < 80 or not l[65:70].strip() or l[70] not in SHIFT: continue
        y, m, d = l[15:19], l[20:22], float(l[23:32]); a = (14 - int(m)) // 12; Y = int(y) + 4800 - a; M = int(m) + 12 * a - 3
        jd = d + (153 * M + 2) // 5 + 365 * Y + Y // 4 - Y // 100 + Y // 400 - 32045 - .5
        G.setdefault((round(jd), l[70], l[77:80]), []).append((jd, float(l[65:70])))
    K = sorted(G, key=lambda k: np.mean([a for a, _ in G[k]])); T = [np.mean([a for a, _ in G[k]]) for k in K]; out = []
    for i in range(0, len(T), 25):
        q = dict(format="text", COMMAND=f"'DES={name};'", EPHEM_TYPE="OBSERVER", CENTER="'500'", TLIST=" ".join("%.4f" % t for t in T[i:i+25]), QUANTITIES="'19,20,24'", CSV_FORMAT="YES", CAL_FORMAT="JD")
        t = urllib.request.urlopen("https://ssd.jpl.nasa.gov/api/horizons.api?" + urllib.parse.urlencode(q), timeout=60).read().decode()
        out += [[float(v) for v in re.findall(r"-?\d+\.\d+", l)] for l in t.split("$$SOE")[1].split("$$EOE")[0].strip().split("\n")]
    for k, t, e in zip(K, T, out):
        if abs(t - peri) > span: continue
        r, dl, al = e[1], e[3], np.radians(e[5]); p = [np.exp(-A * np.tan(al / 2) ** B) for A, B in ((3.33, .63), (1.87, 1.22))]
        mag = float(np.median([m for _, m in G[k]])); H = mag + SHIFT[k[1]] - 5 * np.log10(r * dl) + 2.5 * np.log10(.85 * p[0] + .15 * p[1])
        rows.append([name, round(t, 3), round(t - peri), k[2], k[1], len(G[k]), round(mag, 2), round(r, 3), round(dl, 3), round(e[5], 1), round(H, 2)])
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "mpc_brightness.csv"), "w", newline="") as o:
    w = csv.writer(o); w.writerow("object jd days_from_perihelion station band n mag r_au delta_au phase_deg H".split()); w.writerows(rows)
