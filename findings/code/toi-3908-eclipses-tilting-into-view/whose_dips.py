"""Do the dips belong to the bright star? Their arrival times (dips.csv) against the orbit of the bright star that Gaia DR4 measured.
Dips of the bright star itself would come early and late with its own motion (scale +1), dips of an unrelated star would not follow it (0),
dips of the companion on the other side of the orbit go the other way (below 0). Light travel only: the pull of the third star, a few minutes, is not included. Needs numpy. Used by check_all.py."""
import csv, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
J20175 = 2457936.875 - 2457000.0          # zero point of the periastron times in Gaia DR4, as BJD - 2457000
AU_MIN, C = 8.31675, 299792.458           # light minutes per au; km/s
HOST = {"TOI-3908": (.95, .115)}                 # mass of the bright star in the TESS input catalogue


def table(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


def num(r, k):
    return float(r[k]) if r[k] else float("nan")


def anomaly(t, P, tp, e):
    M = 2 * np.pi * (((np.asarray(t) - tp) / P) % 1)
    E = M + e * np.sin(M)
    for _ in range(60):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    return 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2))


def companion(f, m1):
    m = 1.0
    for _ in range(300):
        m = (f * (m1 + m) ** 2) ** (1 / 3)
    return m


def star(name):
    O = {r["solution"]: r for r in table("gaia_orbits.csv") if r["star"] == name}
    a = O["Orbital"]
    P, e, tp, w = num(a, "period_d"), num(a, "eccentricity"), J20175 + num(a, "periastron_days_from_J2017.5"), num(a, "arg_periastron_deg")
    si = math.sin(math.radians(num(a, "inclination_deg")))
    photo = num(a, "photocentre_mas") / num(a, "parallax_mas")       # au
    res = {}
    if "SB1" in O:
        v = O["SB1"]; w = num(v, "arg_periastron_deg"); K = num(v, "velocity_km_s")
        a1 = K * P * 86400 * math.sqrt(1 - e * e) / (2 * math.pi) / 1.495978707e8 / si                      # au, orbit of the bright star
        res["photocentre_over_star_orbit"] = photo / a1
    else:
        a1 = photo                                                    # no velocities: orbit of the light centre, a lower limit
    f = a1 ** 3 / (P / 365.25) ** 2
    m1, em = HOST[name]
    m2 = companion(f, m1)
    res.update(companion_mass=m2, companion_mass_low=companion(f, m1 - em), companion_mass_high=companion(f, m1 + em), delay_star_min=a1 * si * AU_MIN)
    if "SB1" in O:                                                    # light of the companion that pulls the light centre back
        res["companion_light"] = m2 / (m1 + m2) * (1 - photo / a1)
    q = [r for r in table("dips.csv") if r["star"] == name and float(r["depth_ppm"]) > 2.8 * float(r["depth_error"]) and float(r["time_error_min"]) < 6]
    t, n = np.array([float(r["dip_time_btjd"]) for r in q]), np.array([float(r["dip_number"]) for r in q])
    W = 1440 / np.hypot([float(r["time_error_min"]) for r in q], .5)

    def delay(shift=0.0):
        g = anomaly(t, P, tp + shift * P, e)
        return a1 * si * AU_MIN * (1 - e * e) / (1 + e * np.cos(g)) * np.sin(g + math.radians(w))

    def solve(*extra):
        X = np.c_[(np.ones(len(t)), n) + extra] * W[:, None]
        C = np.linalg.pinv(X.T @ X); b = C @ (X.T @ (t * W))
        return b, np.sqrt(np.diag(C)), float((((t * W) - X @ b) ** 2).sum())
    b0, _, c0 = solve()
    b, eb, c1 = solve(delay() / 1440)
    other = [solve(delay(s) / 1440)[2] for s in np.linspace(.04, .96, 24)]
    res.update(times=len(t), scale=b[2], scale_error=eb[2], chi2_steady=c0, chi2_orbit=c1, chi2_other_phases_best=min(other), chi2_other_phases_median=float(np.median(other)),
               years=[float(r["year"]) for r in q], late_min=[float(v) for v in (t - b[0] - b[1] * n) * 1440], late_error=[1440 / v for v in W], t=t.tolist(),
               a=b[0], P=b[1], curve=lambda T: b[2] * a1 * si * AU_MIN * (1 - e * e) / (1 + e * np.cos(anomaly(T, P, tp, e))) * np.sin(anomaly(T, P, tp, e) + math.radians(w)),
               starcurve=lambda T: a1 * si * AU_MIN * (1 - e * e) / (1 + e * np.cos(anomaly(T, P, tp, e))) * np.sin(anomaly(T, P, tp, e) + math.radians(w)))
    return res


if __name__ == "__main__":
    for s in HOST:
        r = star(s)
        print(s, {k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items() if not callable(v) and k not in ("t", "late_error")})
