"""Which bound orbits fit the Roman positions of nine slow bodies?  Python 3 with numpy; reads astrometry.csv beside this file.

Two-body motion about the barycentre, with Roman's own position from the image headers.
Arcs of 8 days: for every distance from Roman and every line-of-sight speed below escape speed, the place and the motion across the
sky are fitted; orbits with chi-square within 4 of the best give the ranges (about 95 per cent for one quantity).
Arcs of 52 days: all six quantities are fitted freely, and the ranges come from 200 repeats with the positions moved by their errors
and each date moved by its own 10 mas; then each date is left out in turn and predicted from the others.
    python3 fit.py [--quick] [object ...]
"""
import csv, math, os, sys
import numpy as np

GM = 0.01720209895 ** 2 * 1.00134   # Sun and planets, au^3/day^2
AS = 206264.806
EPS = math.radians(23.4392911)
POLE = np.array([0.0, -math.sin(EPS), math.cos(EPS)])
FLOOR = 0.010                       # arcsec, added to the catalogue errors


def load(path):
    objects = {}
    with open(path, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            objects.setdefault(r["object"], []).append(
                [float(r[k]) for k in ("mjd_utc", "ra_deg", "dec_deg", "sigma_arcsec", "roman_x_au", "roman_y_au", "roman_z_au")])
    return {k: np.array(v) for k, v in objects.items()}


def elements(x, v):
    r = np.linalg.norm(x)
    energy = v @ v / 2 - GM / r
    if energy >= 0:
        return None
    a = -GM / 2 / energy
    h = np.cross(x, v)
    e = math.sqrt(max(0.0, 1 - h @ h / GM / a))
    return r, a, a * (1 - e), math.degrees(math.acos(h @ POLE / np.linalg.norm(h)))


class Track:
    def __init__(self, a, floor):
        self.t0 = a[:, 0].mean()
        self.t = a[:, 0] - self.t0
        ra, de = np.radians(a[:, 1]), np.radians(a[:, 2])
        r0, d0 = ra.mean(), de.mean()
        self.l = np.array([math.cos(d0) * math.cos(r0), math.cos(d0) * math.sin(r0), math.sin(d0)])
        self.e = np.array([-math.sin(r0), math.cos(r0), 0.0])
        self.n = np.cross(self.l, self.e)
        self.obs = a[:, 4:7]
        self.o0 = self.obs[np.abs(self.t).argmin()]
        self.xy = self.plane(ra, de)
        s = np.hypot(a[:, 3], floor)
        self.w = 1 / np.r_[s, s]

    def plane(self, ra, de):
        u = np.stack([np.cos(de) * np.cos(ra), np.cos(de) * np.sin(ra), np.sin(de)], 1)
        return np.r_[u @ self.e / (u @ self.l), u @ self.n / (u @ self.l)] * AS

    def state(self, z):
        """z = place (2, arcsec), motion across (2, 0.001 au/day), distance (au), line-of-sight speed (0.001 au/day)"""
        return (self.o0 + z[4] * (self.l + z[0] / AS * self.e + z[1] / AS * self.n),
                (z[2] * self.e + z[3] * self.n + z[5] * self.l) * 1e-3)

    def predict(self, z, t, obs):
        x, v = self.state(z)
        r = np.linalg.norm(x)
        acc = -GM * x / r ** 3
        jerk = -GM * (v / r ** 3 - 3 * x * (x @ v) / r ** 5)
        d = x + v * t[:, None] + acc * t[:, None] ** 2 / 2 + jerk * t[:, None] ** 3 / 6 - obs
        k = d @ self.l
        return np.r_[d @ self.e / k, d @ self.n / k] * AS

    def solve(self, z, free, steps, xy=None):
        """least squares over the quantities named in free, from the start z"""
        xy, z = self.xy if xy is None else xy, np.array(z, float)
        for i in range(steps):
            f = self.predict(z, self.t, self.obs)
            if i == 0 or len(free) == 6:
                h = np.array([.01, .01, .001, .001, .01, .001])
                J = np.stack([(self.predict(z + h * (np.arange(6) == k), self.t, self.obs) - f) / h[k] for k in free], 1)
                P = np.linalg.pinv(J * self.w[:, None], rcond=1e-13)
            step = P @ ((xy - f) * self.w)
            if 4 in free:
                step *= min(1.0, 5.0 / max(1e-9, abs(step[free.index(4)])))
            z[list(free)] += step
        return z, float((((xy - self.predict(z, self.t, self.obs)) * self.w) ** 2).sum())


def grid(track, step, n_v):
    rows, z = [], np.zeros(6)
    for rho in np.arange(24.0, 62.0, step):
        for v_los in np.linspace(-1, 1, n_v) * math.sqrt(2 * GM / rho) * 1e3:
            z[4], z[5] = rho, v_los
            z, chi = track.solve(z, (0, 1, 2, 3), 2)
            el = elements(*track.state(z))
            if el:
                rows.append((chi, *el))
    return np.array(rows)


def free_fit(track):
    fits = [track.solve([0, 0, 0, 0, rho, 0], range(6), 25) for rho in (35.0, 45.0, 60.0)]
    return min(fits, key=lambda f: f[1] if np.isfinite(f[1]) else 1e99)


def main():
    quick = "--quick" in sys.argv
    data = load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "astrometry.csv"))
    wanted = [x for x in sys.argv[1:] if not x.startswith("--")]
    rng = np.random.default_rng(1)
    print("object   positions  arc_d  chi2/dof    R_sun_au       a_au (bound)      q_au         incl_deg")
    for name, a in data.items():
        if wanted and name not in wanted:
            continue
        n, arc, dof = len(a), np.ptp(a[:, 0]), 2 * len(a) - 6
        days = np.floor(a[:, 0])
        days[np.isin(days, [61381, 61382])] = 61381.0 + (a[np.isin(days, [61381, 61382]), 0] > 61381.95)
        if arc < 30:
            track = Track(a, FLOOR)
            g = grid(track, 0.6 if quick else 0.2, 15 if quick else 31)
            best = g[:, 0].min()
            ok = g[g[:, 0] < best + 4 * max(1.0, best / dof), 1:]
            lo, hi = ok.min(0), ok.max(0)
        else:
            track = Track(a, 0.0)
            z, best = free_fit(track)
            ok = []
            for _ in range(40 if quick else 200):
                noise = rng.normal(size=2 * n) / track.w
                for d in set(days):
                    k = days == d
                    noise += np.r_[k * rng.normal(0, 0.010), k * rng.normal(0, 0.010)]
                el = elements(*track.state(track.solve(z, range(6), 4, track.xy + noise)[0]))
                if el:
                    ok.append(el)
            lo, hi = np.percentile(ok, [2.5, 97.5], axis=0)
        top = f"{hi[1]:.0f}" if hi[1] < 300 else "open"
        print(f"{name}  {n:6d}  {arc:7.2f}  {best:5.1f}/{dof:<3d}  {lo[0]:6.2f}-{hi[0]:5.2f}  {lo[1]:6.1f} - {top:5s}  {lo[2]:6.1f}-{hi[2]:4.1f}  {lo[3]:7.2f}-{hi[3]:5.2f}")
        if arc > 30:
            for d in sorted(set(days)):
                k = days != d
                part = Track(a[k], 0.0)
                z, _ = free_fit(part)
                held = a[~k]
                off = part.plane(np.radians(held[:, 1]), np.radians(held[:, 2])) - part.predict(z, held[:, 0] - part.t0, held[:, 4:7])
                m = len(held)
                print(f"      without MJD {d:.0f} ({m} positions): predicted to {math.hypot(off[:m].mean(), off[m:].mean()):.3f} arcsec")


if __name__ == "__main__":
    main()
