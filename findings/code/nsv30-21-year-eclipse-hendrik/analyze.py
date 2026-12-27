#!/usr/bin/env python3
# Eclipses of NSV 30 on Harvard plates, in ZTF and in Gaia. Standard library only.
import csv, os
from statistics import median
H = os.path.dirname(os.path.abspath(__file__)); R = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
yj = lambda jd: 2000 + (float(jd) - 2451545) / 365.25; ym = lambda m: 2000 + (float(m) - 51544.5) / 365.25
D = [(yj(r["jd"]), float(r["mag"]) if r["mag"] else None, float(r["limit"]), r["plate"]) for r in R("dasch.csv")]
Z = [(ym(r["mjd"]), float(r["g"])) for r in R("ztf_g.csv")]; G = [(ym(r["mjd"]), float(r["g_mag"])) for r in R("gaia.csv")]
P, M = 21.25, 2019.75; ph = lambda y: (y - M + P / 2) % P - P / 2
q = median(g for y, g in Z if y > 2021.6); b = median(g for y, g in Z if 2018.95 < y < 2020.6)
print(f"ZTF g: {b:.2f} in eclipse, {q:.2f} after, so {100 * 10 ** (-0.4 * (b - q)):.1f} percent of the light is left")
w = [y for y, g in Z if g > q + 0.5]; print(f"ZTF: more than 0.5 mag below normal from {min(w):.2f} to {max(w):.2f}")
for k in range(6, 0, -1):
    c = M - k * P; n = [p for y, m, l, p in D if abs(y - c) < 1.2 and l > 14.4 and m is None]; s = [(round(y, 2), m) for y, m, l, p in D if abs(y - c) < 1.2 and m]
    print(f"Mid-eclipse {c:.1f}: {len(n)} plates deeper than 14.4 without the star" + (f" ({', '.join(n)})" if 0 < len(n) < 3 else "") + f", {len(s)} detections {s if s else ''}")
deep = [m for y, m, l, p in D if abs(ph(y)) > 1.6 and l > 14.4]; print(f"Outside the eclipses the star is seen on {sum(m is not None for m in deep)} of {len(deep)} plates deeper than 14.4")
for n, f in (("outside", lambda y: y < 2018.3), ("during", lambda y: 2018.8 < y)):
    v = [g for y, g in G if f(y)]; print(f"Gaia G range {n} the eclipse: {max(v) - min(v):.2f} mag")
print("NSVS catalog of red variables, April 1999 to March 2000: amplitude 2.17 mag")
