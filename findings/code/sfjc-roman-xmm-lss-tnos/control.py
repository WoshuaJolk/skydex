"""How often would an ordinary orbit pass for a wide one?  Orbits with semi-major axis 39-48 au, eccentricity 0.05-0.3 and any
inclination are placed at an object's position and distance (SFJC-R1 if none is named), observed at its times with its errors,
and fitted as in fit.py.
Prints the lower limit of the semi-major axis for each.  Python 3 with numpy; about a minute.     python3 control.py [number] [object low high]
For example: python3 control.py 40 SFJC-R5 36.0 36.6     or     python3 control.py 40 SFJC-R6 38.2 39.0   (distances from the Sun, au)
"""
import math
import os
import sys

import numpy as np

import fit


def main():
    number = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    name, low_r, high_r = (sys.argv[2], float(sys.argv[3]), float(sys.argv[4])) if len(sys.argv) > 4 else ("SFJC-R1", 36.5, 37.5)
    here = os.path.dirname(os.path.abspath(__file__))
    a = fit.load(os.path.join(here, "astrometry.csv"))[name]
    track, n = fit.Track(a), len(a)
    o0 = np.array([np.polyval(c, 0.0) for c in track.coef])
    low = []
    for seed in (100, 101):
        rng, k = np.random.default_rng(seed), 0
        while k < number // 2:
            axis, ecc, r = rng.uniform(39, 48), rng.uniform(0.05, 0.3), rng.uniform(low_r, high_r)
            if not axis * (1 - ecc) < r < axis * (1 + ecc):
                continue
            k += 1
            speed2, across = fit.GM * (2 / r - 1 / axis), math.sqrt(fit.GM * axis * (1 - ecc ** 2)) / r
            radial = rng.choice([-1, 1]) * math.sqrt(max(0.0, speed2 - across ** 2))
            turn, s = rng.uniform(0, 2 * math.pi), track.l @ o0
            rho = -s + math.sqrt(s * s - o0 @ o0 + r * r)
            u = (o0 + rho * track.l) / r
            east = np.cross([0, 0, 1], u)
            east /= np.linalg.norm(east)
            v = radial * u + across * (math.cos(turn) * east + math.sin(turn) * np.cross(u, east))
            p = np.array([0, 0, v @ track.e * 1e3, v @ track.n * 1e3])
            xy = (track.predict(p, rho, v @ track.l, track.t, track.obs) + rng.normal(size=2 * n) / track.w) / fit.AS
            d = track.l + xy[:n, None] * track.e + xy[n:, None] * track.n
            b = a.copy()
            b[:, 1] = np.degrees(np.arctan2(d[:, 1], d[:, 0])) % 360
            b[:, 2] = np.degrees(np.arcsin(d[:, 2] / np.linalg.norm(d, axis=1)))
            g = fit.grid(fit.Track(b), 0.5, 15)
            best = g[:, 0].min()
            low.append(g[g[:, 0] < best + 4 * max(1.0, best / (2 * n - 6))][:, 2].min())
            print(f"true {axis:5.1f} au   lower limit {low[-1]:5.0f} au", flush=True)
    low = np.array(low)
    print(f"{len(low)} ordinary orbits: lower limit above 60 au for {(low > 60).sum()}, above 100 au for {(low > 100).sum()}")


if __name__ == "__main__":
    main()
