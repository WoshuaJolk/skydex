"""TIC 167692429. Newtonian Jacobi model and limb-darkened light losses."""

import csv
import math
from datetime import datetime, timedelta

import numpy as np
import rebound
from numba import njit
from scipy.special import roots_legendre

EPOCH = 58309.5  # BJD 2458310, in MJD_TDB
G = 1.3271244e20 * 86400**2 / 695700000**3  # R_sun^3/day^2/M_sun
C = 299792458 * 86400 / 695700000
TIC = 167692429
PARENT = "tic-167692429-eclipses-ending"


def rows(folder, filename):
    with (folder / filename).open(newline="") as f:
        return list(csv.DictReader(f))


def data(folder):
    tab = sorted(
        rows(folder, "tess_eclipses.csv"), key=lambda row: float(row["mjd_bary"])
    )
    t = np.array([float(row["mjd_bary"]) for row in tab])
    second = np.array([row["eclipse"] == "second" for row in tab])
    sectors = np.array([int(row["sector"]) for row in tab])
    mag = np.array([float(row["depth_mag"] or "nan") for row in tab])
    bins = rows(folder, "tess_light_curve.csv")
    t0 = np.array([float(row["mjd_mid"]) for row in bins])
    j = np.searchsorted(t, t0)
    h = np.array([float(row["hours_from_mid"]) for row in bins])
    loss = 1 - 10 ** (-0.4 * np.array([float(row["fainter_mag"]) for row in bins]))
    assert (len(t), len(j), len(np.unique(j))) == (158, 9815, 154)
    assert np.array_equal(t[j], t0) and np.isfinite(mag[j]).all()
    return t, second, sectors, mag, j, h, loss


def write(folder, filename, records):
    with (folder / filename).open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(records[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)


def date(t):
    return (datetime(1858, 11, 17) + timedelta(days=float(t), seconds=30)).isoformat(
        timespec="minutes"
    )


def start(y, epsilon):
    p, e, w, i, t, P, E, W, inc2, T, node2, q, Q, m = y[:14]
    s = rebound.Simulation()
    s.integrator = "ias15"
    s.integrator.epsilon = epsilon
    s.G = G
    s.add(m=m / (1 + q))
    # REBOUND default primary is the barycenter of previously added bodies.
    for M, period, ecc, arg, inc, tau, node in [
        (m * q / (1 + q), p, e, w, i, t, 0.0),
        (m * Q, P, E, W, inc2, T, node2),
    ]:
        s.add(
            m=M,
            P=period,
            e=ecc,
            omega=math.radians(arg),
            inc=math.radians(inc),
            Omega=math.radians(node),
            M=2 * math.pi * (EPOCH + 0.5 - tau) / period,
        )
    s.move_to_com()
    a = (G * m * (p / (2 * math.pi)) ** 2) ** (1 / 3)
    return s, a


def predict(y, times, *, exact=False, delay="stars", epsilon=None):
    """Apparent center time, sky separation/a, speed/a, line-of-sight z/a.

    Observer on -z. To first order in v/c, A and B appear at x - vx*z/c.
    The coarse mode takes one Newton step from each observation. For reports
    solve to convergence, also recomputing the state at the refined epoch.
    """
    if epsilon is None:
        epsilon = 1e-9 if exact else 1e-6
    s, a = start(y, epsilon)
    p, q, r = s.particles
    results = np.empty((len(times), 4))
    gm = G * y[13]
    for j, t in enumerate(times):
        t0 = t - EPOCH
        for _ in range(8 if exact else 1):
            s.integrate(t0)
            x = q.x - p.x
            yy = q.y - p.y
            z = q.z - p.z
            u = q.vx - p.vx
            v = q.vy - p.vy
            w = q.vz - p.vz
            mu = gm / (x * x + yy * yy + z * z) ** 1.5
            ax = -mu * x
            ay = -mu * yy
            if delay == "stars":
                # Acceleration correction retains the dominant internal term.
                zeta = (q.z + y[11] * p.z) / (1 + y[11])
                x -= (q.vx * q.z - p.vx * p.z) / C
                yy -= (q.vy * q.z - p.vy * p.z) / C
                u -= (q.vx * q.vz - p.vx * p.vz + ax * zeta) / C
                v -= (q.vy * q.vz - p.vy * p.vz + ay * zeta) / C
            elif delay == "outer":
                d = -y[12] * r.z / C
                x -= u * d
                yy -= v * d
                u -= ax * d
                v -= ay * d
            else:
                assert delay == "none"
            dt = -(x * u + yy * v) / (u * u + v * v + x * ax + yy * ay)
            t0 += dt
            if abs(dt) < 1e-9:
                break
        if exact and abs(dt) > 1e-8:
            raise ValueError("Bad starting epoch")
        x += u * dt + 0.5 * ax * dt**2
        yy += v * dt + 0.5 * ay * dt**2
        results[j] = (
            t0 + EPOCH,
            math.hypot(x, yy) / a,
            math.hypot(u + ax * dt, v + ay * dt) / a,
            (z + w * dt) / a,
        )
    return results


# Integrate in the squared radius of the occulted disk. The sine substitution
# clusters points at the boundaries of the partially covered annulus.
X, WG = roots_legendre(28)
A = (X + 1) * math.pi / 2
X = (1 - np.cos(A)) / 2
WG = WG * math.pi / 4 * np.sin(A)


@njit
def block(d, r1, r2, u, v):
    """Fraction of the light of radius r1 covered by foreground radius r2."""
    if d >= r1 + r2:
        return 0.0
    if d + r1 <= r2:
        return 1.0
    d /= r1
    r2 /= r1
    lo = abs(d - r2) ** 2
    hi = min(1.0, (d + r2) ** 2)
    b = 0.0
    if d < r2:
        a = 1 - lo
        b = (
            (1 - u - v) * lo
            + (u + 2 * v) * 2 / 3 * (1 - a**1.5)
            - v * 0.5 * (1 - a * a)
        )
    s = 0.0
    for k in range(len(X)):
        rr = lo + (hi - lo) * X[k]
        c = (rr + d * d - r2 * r2) / (2 * d * math.sqrt(rr)) if d else 0.0
        b1 = 1 - math.sqrt(max(0.0, 1 - rr))
        s += math.acos(max(-1.0, min(1.0, c))) * WG[k] * (1 - u * b1 - v * b1 * b1)
    return (b + s * (hi - lo) / math.pi) / (1 - u / 3 - v / 6)


@njit
def model(pred, second, j, h, y, minutes=20.0, samples=3):
    """Flux losses at offsets h in hours from the center of event j.

    Local projected harmonic arc uses acceleration at the conjunction.
    All lengths in units of the initial Jacobi semimajor axis.
    """
    out = np.empty(len(j))
    for k, row in enumerate(j):
        delta = h[k] / 24
        if abs(delta) > 0.30:
            out[k] = 0.0
            continue
        d0 = pred[row, 1]
        speed = pred[row, 2]
        z = pred[row, 3]
        mu = (2 * math.pi / y[0]) ** 2 / (d0 * d0 + z * z) ** 1.5
        loss = 0.0
        for n in range(samples):
            dt = delta + ((n + 0.5) / samples - 0.5) * minutes / 1440
            sn = math.sin(math.sqrt(mu) * dt)
            d = math.sqrt(d0 * d0 * (1 - sn * sn) + speed * speed / mu * sn * sn)
            if second[row]:
                loss += y[19] * block(d, y[15], y[14], y[17], y[20])
            else:
                loss += y[18] * block(d, y[14], y[15], y[16], y[20])
        out[k] = loss / samples
    return out


def depth(pred, y):
    idx = np.arange(len(pred))
    loss = model(pred, pred[:, 3] > 0, idx, np.zeros(len(pred)), y, 0.0, 1)
    return -2500 * np.log10(1 - loss)


def impact(pred, y):
    return pred[:, 1] / sum(y[14:16])
