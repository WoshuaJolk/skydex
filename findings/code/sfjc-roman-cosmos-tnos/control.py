"""How often would SFJC-C1's times and errors make an ordinary orbit look as wide as SFJC-C1's?  Python 3 with numpy; uses fit.py and astrometry.csv.

Simulated bodies at SFJC-C1's place and distance (57.46 au), semi-major axis 40-60 au, perihelion beyond 25 au, any tilt, are observed at its
23 times with its errors and a shift of 10 mas for each date, and fitted as in fit.py.     python3 control.py [number]
"""
import math, os, sys
import numpy as np
import fit


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    rng = np.random.default_rng(7)
    a = fit.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "astrometry.csv"))["SFJC-C1"]
    track = fit.Track(a, 0.0)
    z0, _ = fit.free_fit(track)
    x0, _ = track.state(z0)
    r = np.linalg.norm(x0)
    day = np.floor(a[:, 0] + 0.05)
    wide, err, done = 0, [], 0
    while done < n:
        sma = rng.uniform(40, 60)
        speed = math.sqrt(fit.GM * (2 / r - 1 / sma))
        d = rng.normal(size=3)
        v = speed * d / np.linalg.norm(d)
        el = fit.elements(x0, v)
        if el[2] < 25:
            continue
        z = np.r_[z0[:2], np.array([v @ track.e, v @ track.n]) * 1e3, z0[4], (v @ track.l) * 1e3]
        xy = track.predict(z, track.t, track.obs) + rng.normal(size=2 * len(a)) / track.w
        for u in set(day):
            xy += np.r_[(day == u) * rng.normal(0, 0.010), (day == u) * rng.normal(0, 0.010)]
        got = fit.elements(*track.state(track.solve(z, range(6), 5, xy)[0]))
        done += 1
        wide += got is None or got[1] > 67
        err.append(got[1] - sma if got else np.inf)
    lo, mid, hi = np.percentile(err, [2.5, 50, 97.5])
    print(f"{n} ordinary orbits: fitted semi-major axis above 67 au for {wide}; fitted minus true: median {mid:.1f} au, 95 per cent between {lo:.1f} and {hi:.1f}")


if __name__ == "__main__":
    main()
