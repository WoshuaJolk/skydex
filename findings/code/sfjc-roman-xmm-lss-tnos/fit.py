"""Which bound orbits fit the Roman positions of these slow bodies?  Python 3 with numpy; reads astrometry.csv beside this file.

For every distance from Roman and every line-of-sight speed below escape speed, the place and the motion across the sky are fitted
to the positions (two-body motion about the barycentre, Roman's own position from the image headers).  Orbits with chi-square within
4 of the best (scaled up when the best fit is poor) give the ranges: about 95 per cent for one quantity.  Then the held-out positions
are left out, and predicted from the others.     python3 fit.py [--quick] [object ...]
"""
import csv, math, os, sys
import numpy as np

GM = 0.01720209895 ** 2 * 1.00134   # Sun and planets, au^3/day^2
AS = 206264.806
EPS = math.radians(23.4392911)
POLE = np.array([0.0, -math.sin(EPS), math.cos(EPS)])


def load(path):
    objects = {}
    with open(path, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            objects.setdefault(r["object"], []).append(
                [float(r[k]) for k in ("mjd_utc", "ra_deg", "dec_deg", "sigma_arcsec", "held_out", "roman_x_au", "roman_y_au", "roman_z_au")])
    return {k: np.array(v) for k, v in objects.items()}


class Track:
    def __init__(self, a):
        self.t0 = a[:, 0].mean()
        self.t = a[:, 0] - self.t0
        ra, de = np.radians(a[:, 1]), np.radians(a[:, 2])
        r0, d0 = ra.mean(), de.mean()
        self.l = np.array([math.cos(d0) * math.cos(r0), math.cos(d0) * math.sin(r0), math.sin(d0)])
        self.e = np.array([-math.sin(r0), math.cos(r0), 0.0])
        self.n = np.cross(self.l, self.e)
        self.obs = a[:, 5:8]
        self.coef = [np.polyfit(self.t, self.obs[:, k], min(4, len(self.t) - 2)) for k in range(3)]
        self.xy = self.plane(ra, de)
        self.w = 1 / np.r_[a[:, 3], a[:, 3]]

    def plane(self, ra, de):
        u = np.stack([np.cos(de) * np.cos(ra), np.cos(de) * np.sin(ra), np.sin(de)], 1)
        return np.r_[u @ self.e / (u @ self.l), u @ self.n / (u @ self.l)] * AS

    def state(self, p, rho, v_los):
        o0 = np.array([np.polyval(c, 0.0) for c in self.coef])
        return (o0 + rho * (self.l + p[0] / AS * self.e + p[1] / AS * self.n), (p[2] * self.e + p[3] * self.n) * 1e-3 + v_los * self.l)

    def predict(self, p, rho, v_los, t, obs):
        x, v = self.state(p, rho, v_los)
        r = np.linalg.norm(x)
        acc = -GM * x / r ** 3
        jerk = -GM * (v / r ** 3 - 3 * x * (x @ v) / r ** 5)
        d = x + v * t[:, None] + acc * t[:, None] ** 2 / 2 + jerk * t[:, None] ** 3 / 6 - obs
        z = d @ self.l
        return np.r_[d @ self.e / z, d @ self.n / z] * AS

    def jacobian(self, p, rho):
        f = self.predict(p, rho, 0.0, self.t, self.obs)
        return np.stack([(self.predict(p + h, rho, 0.0, self.t, self.obs) - f) / 0.01 for h in np.eye(4) * 0.01], 1)

    def fit(self, rho, v_los, p, solve):
        for _ in range(3):   # nearly linear, so one Jacobian per distance is enough
            p = p + solve @ ((self.xy - self.predict(p, rho, v_los, self.t, self.obs)) * self.w)
        return p, float((((self.xy - self.predict(p, rho, v_los, self.t, self.obs)) * self.w) ** 2).sum())


def grid(track, step, n_v):
    rows, p = [], np.zeros(4)
    for rho in np.r_[np.arange(12.0, 24.0, step / 8), np.arange(24.0, 62.0, step)]:
        solve = np.linalg.pinv(track.jacobian(p, rho) * track.w[:, None])
        for v_los in np.linspace(-1, 1, n_v) * math.sqrt(2 * GM / rho):
            p, chi = track.fit(rho, v_los, p, solve)
            x, v = track.state(p, rho, v_los)
            r = np.linalg.norm(x)
            energy = v @ v / 2 - GM / r
            if energy >= 0:
                continue
            a = -GM / 2 / energy
            h = np.cross(x, v)
            e = math.sqrt(max(0.0, 1 - h @ h / GM / a))
            rows.append((chi, r, a, a * (1 - e), math.degrees(math.acos(h @ POLE / np.linalg.norm(h))), rho, v_los, *p))
    return np.array(rows)


def main():
    quick = "--quick" in sys.argv
    data = load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "astrometry.csv"))
    print("object   positions  arc_d  chi2/dof    R_sun_au     a_au (bound)      q_au         incl_deg    held-out: offset from prediction (arcsec)")
    wanted = [x for x in sys.argv[1:] if not x.startswith("--")]
    for name, a in data.items():
        if wanted and name not in wanted:
            continue
        track = Track(a)
        g = grid(track, 0.5 if quick else 0.2, 15 if quick else 31)
        dof = 2 * len(a) - 6
        best = g[:, 0].min()
        ok = g[g[:, 0] < best + 4 * max(1.0, best / dof)]
        lo, hi = ok.min(0), ok.max(0)
        kept, held = a[a[:, 4] == 0], a[a[:, 4] == 1]
        part = Track(kept)
        gp = grid(part, 0.5, 15)
        b = gp[gp[:, 0].argmin()]
        ra, de = np.radians(held[:, 1]), np.radians(held[:, 2])
        d = part.plane(ra, de) - part.predict(b[7:11], b[5], b[6], held[:, 0] - part.t0, held[:, 5:8])
        off = np.hypot(d[:len(held)], d[len(held):])
        top = f"{hi[2]:.0f}" if hi[2] < 300 else "open"
        print(f"{name}  {len(a):6d}  {np.ptp(a[:, 0]):7.2f}  {best:5.1f}/{dof:<3d}  {lo[1]:5.1f}-{hi[1]:4.1f}  {lo[2]:6.0f} - {top:5s}  {lo[3]:6.1f}-{hi[3]:4.1f}  "
              f"{lo[4]:7.1f}-{hi[4]:4.1f}    {', '.join(f'{x:.2f}' for x in off)}")


if __name__ == "__main__":
    main()
