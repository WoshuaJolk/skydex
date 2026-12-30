"""Do Gaia's single velocities follow the dips? Velocities of velocities.csv against the period and phase of the TESS dips. Needs numpy.
Sign: positive when the bright star moves as it must if the body that causes the dip is in front of it at the time of the dip."""
import csv, math, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import whose_dips as w

JITTER = np.arange(0, 40.1, .5)


def load(star):
    q = [r for r in w.table("velocities.csv") if r["star"] == star]
    t, v, e = [np.array([float(r[k]) for r in q]) for k in ("time_btjd", "velocity_km_s", "error_km_s")]
    m = np.median(v)
    good = abs(v - m) < 5 * max(np.median(e), 1.4826 * np.median(abs(v - m)))
    return t[good], v[good], e[good]


def fit(t, v, e, columns, js=JITTER):
    """straight least squares with extra noise added to the errors; returns ln likelihood, extra noise, values, errors"""
    X, best = np.column_stack([np.ones(len(t))] + columns), None
    for j in js:
        s2 = e * e + j * j
        C = np.linalg.inv((X / s2[:, None]).T @ X); p = C @ (X / s2[:, None]).T @ v
        r = v - X @ p; L = -.5 * float((r * r / s2 + np.log(2 * np.pi * s2)).sum())
        if best is None or L > best[0]:
            best = (L, j, p, np.sqrt(np.diag(C)))
    return best


def ephemeris(star):
    r = [x for x in w.table("stars.csv") if x["star"] == star][0]
    return float(r["period_d"]), float(r["dip_time_btjd"])


def swing(t, P, T0):
    x = 2 * np.pi * (t - T0) / P
    return -np.sin(x), np.cos(x)


def outer(star, t):
    a = [x for x in w.table("gaia_orbits.csv") if x["star"] == star and x["solution"] == "Orbital"][0]
    e, om = float(a["eccentricity"]), math.radians(float(a["arg_periastron_deg"]))
    f = w.anomaly(t, float(a["period_d"]), w.J20175 + float(a["periastron_days_from_J2017.5"]), e)
    return np.cos(f + om) + e * math.cos(om)


def mass(K, P, M1, e=0.0):
    f, m = 1.0361e-7 * abs(K) ** 3 * P * (1 - e * e) ** 1.5, .2
    for _ in range(400):
        m = (f * (M1 + m) ** 2) ** (1 / 3)
    return m
