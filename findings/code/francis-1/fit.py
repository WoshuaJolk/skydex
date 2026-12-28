"""Fit the orbit of Francis-1 to the 17 positions first published (used = 1), predict the
held-out positions of August 2016 (used = 0) and July 2024 (used = 2), leave 2018 out as a
further test, predict July 2024 again from all 19 earlier positions, then fit all 22 for
the adopted orbit.
Needs numpy, pandas, adam_core and adam_assist (all planets, light time)."""
import json
import os
import numpy as np
import pandas as pd
from adam_assist import ASSISTPropagator
from adam_core.coordinates import CartesianCoordinates, Origin
from adam_core.observers import Observers
from adam_core.orbits import Orbits
from adam_core.time import Timestamp

HERE = os.path.dirname(os.path.abspath(__file__))
PROP = ASSISTPropagator()
GM = 0.00029591220828559


def sky(states, t0, mjd, codes):
    n = len(states)
    ids = ["%03d" % i for i in range(n)]
    orbits = Orbits.from_kwargs(orbit_id=ids, object_id=ids, coordinates=CartesianCoordinates.from_kwargs(
        x=states[:, 0], y=states[:, 1], z=states[:, 2], vx=states[:, 3], vy=states[:, 4], vz=states[:, 5],
        time=Timestamp.from_mjd(np.full(n, t0), scale="tdb"), origin=Origin.from_kwargs(code=["SUN"] * n),
        frame="ecliptic"))
    out = np.empty((n, len(mjd), 2))
    for k, (t, c) in enumerate(zip(mjd, codes)):
        e = PROP.generate_ephemeris(orbits, Observers.from_code(c, Timestamp.from_mjd([t], scale="utc")),
                                    max_processes=1).coordinates
        out[:, k] = np.c_[e.lon.to_numpy(), e.lat.to_numpy()]
    return out


def fit(ob, s, t0):
    step = np.array([1e-4] * 3 + [1e-7] * 3)
    cosd = np.cos(np.radians(ob.dec_deg.values))

    def res(p):
        return np.r_[(p[:, 0] - ob.ra_deg) * cosd, p[:, 1] - ob.dec_deg] * 3600
    w = np.r_[ob.sigma_arcsec, ob.sigma_arcsec]
    for _ in range(8):
        P = sky(np.vstack([s] + [s + step * (np.arange(6) == i) for i in range(6)]), t0, ob.mjd_utc.values, ob.code)
        r = res(P[0])
        J = np.array([(res(P[i + 1]) - r) / step[i] / w for i in range(6)]).T
        sc = 1 / np.linalg.norm(J, axis=0)
        U, sv, V = np.linalg.svd(J * sc, full_matrices=False)
        ds = -(V.T @ ((U.T @ (r / w)) / sv)) * sc
        s = s + ds
        if np.abs(ds / step).max() < 1e-3:
            break
    r = res(sky(s[None], t0, ob.mjd_utc.values, ob.code)[0])
    return s, (V.T / sv ** 2) @ V * np.outer(sc, sc), r.reshape(2, -1).T, float(((r / w) ** 2).sum())


def elements(s):
    x, v = s[:3], s[3:]
    r = np.linalg.norm(x)
    h = np.cross(x, v)
    ev = np.cross(v, h) / GM - x / r
    e = np.linalg.norm(ev)
    a = 1 / (2 / r - v @ v / GM)
    node = np.arctan2(h[0], -h[1])
    n = np.array([np.cos(node), np.sin(node), 0])
    m = np.cross(h / np.linalg.norm(h), n)
    peri = np.arctan2(ev @ m, ev @ n)
    E = np.arctan2(x @ v / np.sqrt(GM * a), 1 - r / a)
    return dict(a=a, e=e, i=np.degrees(np.arccos(h[2] / np.linalg.norm(h))), node=np.degrees(node) % 360,
                peri=np.degrees(peri) % 360, M=np.degrees(E - e * np.sin(E)) % 360, q=a * (1 - e))


if __name__ == "__main__":
    A = pd.read_csv(os.path.join(HERE, "astrometry.csv"))
    st = json.load(open(os.path.join(HERE, "start.json")))
    s0, t0 = np.array(st["state"]), st["epoch_mjd_tdb"]
    used = A[A.used == 1].reset_index(drop=True)
    held = A[A.used == 0].reset_index(drop=True)
    late = A[A.used == 2].reset_index(drop=True)

    def summary(ob, s, C, r, chi2):
        G = np.random.default_rng(0).multivariate_normal(s, C, 1000, method="eigh")
        return dict(epoch_mjd_tdb=t0, state=s.tolist(), covariance=C.tolist(), elements=elements(s),
                    sigma=pd.DataFrame([elements(g) for g in G]).std().to_dict(), positions=len(ob),
                    rms_arcsec=float(np.sqrt((r ** 2).sum(1).mean())), chi2=chi2, dof=2 * len(ob) - 6)
    s, C, r, chi2 = fit(used, s0, t0)
    first = summary(used, s, C, r, chi2)

    def predict(state, cov, ob):
        g = np.vstack([state, np.random.default_rng(0).multivariate_normal(state, cov, 60, method="eigh")])
        P = sky(g, t0, ob.mjd_utc.values, ob.code)
        c = np.cos(np.radians(ob.dec_deg.values))
        d = np.c_[(ob.ra_deg - P[0, :, 0]) * c, ob.dec_deg - P[0, :, 1]] * 3600
        return dict(observed_minus_predicted_arcsec=d.round(3).tolist(),
                    prediction_sigma_arcsec=(P[1:].std(0) * 3600).round(3).tolist())
    first["held_out_2016"] = predict(s, C, held)
    first["held_out_2024"] = predict(s, C, late)
    k = used.utc.str[:4] == "2018"
    a, b, _, _ = fit(used[~k].reset_index(drop=True), s, t0)
    first["without_2018"] = predict(a, b, used[k].reset_index(drop=True))
    early = A[A.used != 2].reset_index(drop=True)
    e = fit(early, s, t0)
    second = summary(early, *e)
    second["held_out_2024"] = predict(e[0], e[1], late)
    full = fit(A, s, t0)
    out = summary(A, *full)
    out["residuals_arcsec"] = full[2].round(3).tolist()
    out["fit_first_17"] = first
    out["fit_19_to_2018"] = second
    json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1)
    print(json.dumps(out, indent=1))
