"""Orbit of 2026 DA94 from the 17 public MPC rows: N-body fit, then the orbit long before and long after the planets.

  python3 orbit.py            needs numpy, astropy, rebound; less than a minute; writes chart.csv and ephemeris.csv

Gravity of the Sun and eight planets only. Each row has an error of 0.05 arcsec.
Quoted errors are 1 sigma times 1.2, the factor found on 31 known objects with similar arcs."""
import csv, os
import numpy as np
import rebound
from astropy.coordinates import EarthLocation, get_body_barycentric_posvel
from astropy.time import Time
from astropy.utils import iers

iers.conf.auto_download = False
iers.conf.iers_degraded_accuracy = "ignore"
HERE = os.path.dirname(os.path.abspath(__file__))
K2, C, EPS = 0.01720209895**2, 173.1446326847, np.radians(84381.448 / 3600)  # au^3/day^2, au/day, obliquity
MASS = dict(sun=1, mercury=1 / 6023600, venus=1 / 408523.72, earth=1 / 328900.56, mars=1 / 3098703.6,
            jupiter=1 / 1047.3486, saturn=1 / 3497.898, uranus=1 / 22902.98, neptune=1 / 19412.24)
EPOCH, SIGMA, SCALE = 61198.0, 0.05, 1.2
RUBIN = EarthLocation.from_geodetic(-70.74942, -30.24464, 2663)
START = [-3.3016, -0.1817, -4.1064, 1.00696e-2, -0.24961e-2, -0.21488e-2]  # rough, heliocentric, equatorial


def body(name, t):
    return [x.xyz.to(u).value.T for x, u in zip(get_body_barycentric_posvel(name, t, ephemeris="builtin"), ("au", "au/day"))]


T0 = Time(EPOCH, format="mjd", scale="tdb")
PLANETS = [(m, *body(n, T0)) for n, m in MASS.items()]


def system(z):
    s = rebound.Simulation()
    s.G, s.integrator = K2, "ias15"
    for m, r, v in PLANETS:
        s.add(m=m, x=r[0], y=r[1], z=r[2], vx=v[0], vy=v[1], vz=v[2])
    r, v = z[:3] + PLANETS[0][1], z[3:] + PLANETS[0][2]
    s.N_active = 9
    s.add(x=r[0], y=r[1], z=r[2], vx=v[0], vy=v[1], vz=v[2])
    return s


def state(s, center=None):
    """position and velocity from the Sun (center=0) or the barycentre (None)"""
    p, c = s.particles[9], s.com(0, 9) if center is None else s.particles[center]
    return np.array([p.x - c.x, p.y - c.y, p.z - c.z]), np.array([p.vx - c.vx, p.vy - c.vy, p.vz - c.vz])


def elements(r, v, mu):
    """1/a, e, q, i, node, argument of perihelion (ecliptic J2000)"""
    c, s = np.cos(EPS), np.sin(EPS)
    R = np.array([[1, 0, 0], [0, c, s], [0, -s, c]])
    r, v = R @ r, R @ v
    h, d = np.cross(r, v), np.linalg.norm(r)
    k = h / np.linalg.norm(h)
    ev = np.cross(v, h) / mu - r / d
    e, n = np.linalg.norm(ev), np.cross([0, 0, 1], k)
    n /= np.linalg.norm(n)
    return np.array([2 / d - v @ v / mu, e, h @ h / mu / (1 + e), np.degrees(np.arccos(k[2])),
                     np.degrees(np.arctan2(n[1], n[0])) % 360, np.degrees(np.arctan2(ev @ np.cross(k, n), ev @ n)) % 360])


MU = K2 * sum(MASS.values())


def sky(z, t, obs):
    """RA and Dec, deg, with light time; t is TDB, obs the barycentric place of the telescope"""
    out = np.empty((len(t), 2))
    s = system(z)
    for j in np.argsort(-t):
        lt = 0.03
        for _ in range(4):
            s.integrate(t[j] - lt - EPOCH)
            p = s.particles[9]
            d = np.array([p.x, p.y, p.z]) - obs[j]
            lt = np.linalg.norm(d) / C
        out[j] = np.degrees(np.arctan2(d[1], d[0])) % 360, np.degrees(np.arcsin(d[2] / lt / C))
    return out


def fit(rows):
    t = Time(rows[:, 0], format="mjd", scale="utc")
    obs = body("earth", t)[0] + RUBIN.get_gcrs_posvel(t)[0].xyz.to("au").value.T
    step, z = np.array([1e-5] * 3 + [1e-7] * 3), np.array(START)

    def miss(z):
        d = sky(z, t.tdb.mjd, obs) - rows[:, 1:3]
        d[:, 0] = ((d[:, 0] + 180) % 360 - 180) * np.cos(np.radians(rows[:, 2]))
        return d.ravel() * 3600 / SIGMA

    for _ in range(12):
        y = miss(z)
        A = np.array([(miss(z + step * u) - y) / step[k] for k, u in enumerate(np.eye(6))]).T
        w = np.linalg.norm(A, axis=0)
        dz = np.linalg.lstsq(A / w, -y, rcond=1e-14)[0] / w
        z = z + dz
        if np.all(np.abs(dz) < step * 1e-4):
            break
    return z, np.linalg.inv(A.T @ A), miss(z)


def far(z, sign, rmax=250.0):
    """barycentric elements at rmax au, before (sign -1) or after (sign +1) the planets"""
    s, t = system(z), 0
    s.dt = sign
    while True:
        t += 20 * sign
        s.integrate(t)
        r, v = state(s)
        if r @ r > rmax**2 and sign * (r @ v) > 0:
            return elements(r, v, MU)


def perihelion(z):
    s, a, b = system(z), 200.0, 600.0
    while b - a > 1e-5:
        m = (a + b) / 2
        s.integrate(m)
        r, v = state(s, 0)
        a, b = (m, b) if r @ v < 0 else (a, m)
    return EPOCH + a, np.linalg.norm(r)


if __name__ == "__main__":
    rows = np.array([[float(r[k]) for k in ("mjd_utc", "ra_deg", "dec_deg")] for r in csv.DictReader(open(os.path.join(HERE, "rows.csv")))])
    z, cov, y = fit(rows)
    print("rows %d, rms %.3f arcsec, chi2 %.1f for %d" % (len(rows), SIGMA * np.sqrt((y**2).sum() / len(rows)), y @ y, len(y) - 6))
    Z = np.vstack([z, z + np.linalg.cholesky(cov).T])  # the fit, and one step along each of six independent errors
    err = lambda A: SCALE * np.sqrt(((A[1:] - A[0])**2).sum(0))
    names = "1/a (1e-6 per au)", "e", "q (au)", "i (deg)", "node (deg)", "peri (deg)"
    for title, A in (("original, barycentric, 250 au before", [far(x, -1) for x in Z]),
                     ("now, heliocentric, MJD %.0f TDB" % EPOCH, [elements(x[:3], x[3:], K2) for x in Z]),
                     ("future, barycentric, 250 au after", [far(x, 1) for x in Z])):
        A = np.array(A) * [1e6, 1, 1, 1, 1, 1]
        print(title)
        for k, n in enumerate(names):
            print("  %-18s %.6f +- %.6f" % (n, A[0, k], err(A)[k]))
        if "original" in title:
            assert A[0, 0] > 3 * err(A)[0], "bound before"
        if "future" in title:
            assert A[0, 0] < -10 * err(A)[0], "unbound after"
    P = np.array([perihelion(x) for x in Z])
    print("perihelion", Time(P[0, 0], format="mjd", scale="tdb").iso, "TDB +- %.4f d, %.5f au" % (err(P)[0], P[0, 1]))

    t = Time(["2027-%02d-01" % m for m in range(1, 13)] + ["2028-01-01"], scale="utc")
    earth, sun = body("earth", t)[0], body("sun", t)[0]
    P = np.array([sky(x, t.tdb.mjd, earth) for x in Z])
    D = P - P[0]
    D[:, :, 0] *= np.cos(np.radians(P[0, :, 1]))
    err2 = SCALE * 3600 * np.sqrt(np.linalg.eigvalsh(np.einsum("kti,ktj->tij", D, D))[:, 1])  # long axis of the error ellipse
    s = system(z)
    with open(os.path.join(HERE, "ephemeris.csv"), "w") as f:
        f.write("date_0h_utc,ra_deg,dec_deg,error_arcsec,sun_distance_au,earth_distance_au,elongation_deg,phase_deg\n")
        for k in range(len(t)):
            s.integrate(t.tdb.mjd[k] - EPOCH)  # distances without light time
            p = s.particles[9]
            x = np.array([p.x, p.y, p.z])
            a, b, c = x - sun[k], x - earth[k], sun[k] - earth[k]
            r, d, R = (np.linalg.norm(u) for u in (a, b, c))
            f.write("%s,%.4f,%.4f,%.1f,%.3f,%.3f,%.0f,%.1f\n" % (t[k].iso[:10], *P[0, k], err2[k], r, d, np.degrees(np.arccos(b @ c / d / R)),
                                                              np.degrees(np.arccos(a @ b / r / d))))

    days = np.arange(-9000, 9001, 60.0)
    table = np.empty((len(Z), len(days)))
    dist = np.empty(len(days))
    for j, x in enumerate(Z):
        for half in (np.flatnonzero(days < 0)[::-1], np.flatnonzero(days >= 0)):
            s = system(x)
            for k in half:
                s.integrate(days[k])
                table[j, k] = elements(*state(s), MU)[0] * 1e6
                if j == 0:
                    dist[k] = np.linalg.norm(state(s, 0)[0])
    with open(os.path.join(HERE, "chart.csv"), "w") as f:
        f.write("year,inverse_a,error,sun_distance_au\n")
        for k, d in enumerate(days):
            f.write("%.3f,%.1f,%.1f,%.2f\n" % (Time(EPOCH + d, format="mjd").jyear, table[0, k], err(table)[k], dist[k]))
