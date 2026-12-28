"""Does a star move the way its Gaia DR4 astrometric orbit demands?

Usage: python3 velocity_check.py <Gaia DR4 source_id> [...]      (needs numpy, pandas, requests)

Fetches the orbit and the single-visit velocities from the Gaia archive and applies the rule of this entry:
  REAL   the velocities follow the orbit (chi-square gain > 30, more than 70% of the excess scatter, speed above half the low-end prediction)
  FALSE  the speed is below half the low-end prediction, by more than 4 sigma
The 128 draws come from the orbit's published covariance. The low-end prediction is the 10th percentile of the predicted amplitude.
"""
import io, sys, time
import numpy as np

T0 = 2457936.875                           # reference epoch of the orbits, J2017.5
AU = 4.740470463533349 * 2 * np.pi         # km/s for 1 au per year, times 2 pi
PAR = ["parallax", "semi_major_axis", "arg_periastron", "inclination", "eccentricity", "period", "t_periastron"]
# size of the correlation matrix and the rows that hold the seven parameters above, per solution type
IDX = {"Orbital": (12, 2, 5, 6, 8, 9, 10, 11), "OrbitalPoorlyConstrained": (12, 2, 5, 6, 8, 9, 10, 11),
       "OrbitalAlternative": (17, 2, 12, 13, 15, 9, 10, 11), "AstroSpectroSB1": (14, 2, 5, 6, 8, 11, 12, 13)}


def correlation_root(corr, kind):
    """Square root of the 7x7 correlation matrix (upper triangle stored column by column)."""
    n = IDX[kind][0]; k = list(IDX[kind][1:]); m = np.eye(n)
    i, j = np.triu_indices(n, 1); o = np.lexsort((i, j)); m[i[o], j[o]] = np.nan_to_num(corr); m = m + m.T - np.eye(n)
    w, v = np.linalg.eigh(m[np.ix_(k, k)])
    return v * np.sqrt(np.clip(w, 0, None))


def draws(mu, sd, root, z, n):
    """n orbits drawn from the covariance; the first is the catalogue orbit, impossible ones are dropped."""
    sd = np.where(np.isfinite(sd) & (sd < 1e5), sd, 0.0); sd[2] = min(sd[2], 180)
    x = mu + (z @ root.T) * sd
    ok = (x[:, 4] >= 0) & (x[:, 4] < 0.97) & (x[:, 0] > 0) & (x[:, 1] > 0) & (x[:, 5] > 0)
    return np.vstack([mu, x[ok][: n - 1]])


def curve(x, t):
    """Velocity curves (km/s, zero at rest) and amplitudes for orbits x at times t (days after T0), dark companion."""
    p, a, w, i, e, P, T = [c[:, None] for c in np.atleast_2d(x).T]
    e = np.clip(e, 0, 0.97); w = np.radians(w)
    m = (2 * np.pi * (t[None] - T) / P + np.pi) % (2 * np.pi) - np.pi; E = m + e * np.sin(m)
    for _ in range(15):
        E -= np.clip((E - e * np.sin(E) - m) / (1 - e * np.cos(E)), -1, 1)
    nu = 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2))
    K = AU * (a / p) * np.abs(np.sin(np.radians(i))) / (P / 365.25) / np.sqrt(1 - e * e)
    return K * (np.cos(nu + w) + e * np.cos(w)), K[:, 0]


def clean(t, v, s):
    """Keep valid visits within 6 robust sigma (or 5 of their own errors) of the median."""
    md = np.median(v); mad = 1.4826 * np.median(np.abs(v - md)); k = np.abs(v - md) < np.maximum(6 * mad, 5 * s)
    return t[k], v[k], s[k]


def step(x, t, v, s):
    m, K = curve(x, t); w = 1 / s ** 2; W = w.sum()
    dm = m - ((m * w).sum(1) / W)[:, None]; dv = v - (v * w).sum() / W
    a = np.maximum((dm ** 2 * w).sum(1), 1e-30); b = (dm * dv * w).sum(1); none = (dv ** 2 * w).sum(); c = none - b * b / a
    k = np.argmin(c); n = len(v); q = np.sqrt(max(1.0, c[k] / max(1, n - 2))); order = np.sort(K); excess = none - (n - 1)
    return dict(n=n, s0=1 / np.sqrt(a[0]), u=abs(b[k]) / a[k] * K[k], e=K[k] / np.sqrt(a[k]) * q, q=q, cnone=none, cbest=c[k],
                K10=order[int(0.1 * (len(K) - 1))], K50=order[int(0.5 * (len(K) - 1))],
                rho=1 - max(0.0, c[k] - (n - 2)) / excess if excess > 0 else 0.0)


def verdict(r):
    gain = (r["cnone"] - r["cbest"]) / r["q"] ** 2
    real = (gain > 30) & (r["rho"] > 0.7) & (r["u"] > 0.5 * r["K10"])
    false = (r["u"] < 0.5 * r["K10"]) & ((r["K10"] - r["u"]) / r["e"] > 4)
    return real, false


def archive(url, data=None, tries=12):
    import requests
    for _ in range(tries):
        try:
            r = requests.post(url, data=data, timeout=90) if data else requests.get(url, timeout=90)
            if r.ok:
                return r.text
        except requests.RequestException:
            pass
        time.sleep(5)
    raise SystemExit("The Gaia archive did not answer; try again later.")


def main(ids):
    import pandas as pd
    cols = ",".join(["source_id", "solution_type", "correlations"] + PAR + [p + "_error" for p in PAR])
    orbits = pd.read_csv(io.StringIO(archive("https://gea.esac.esa.int/tap-server/tap/sync", dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv",
        QUERY=f"SELECT {cols} FROM gaiadr4.nss_two_body_orbit WHERE source_id IN ({','.join(ids)})"))))
    z = np.random.default_rng(2).standard_normal((512, 7))
    for _, o in orbits[orbits.solution_type.isin(IDX)].iterrows():
        f = pd.read_csv(io.StringIO(archive(f"https://gea.esac.esa.int/data-server/data?ID=Gaia+DR4+{o.source_id}"
            "&RETRIEVAL_TYPE=EPOCH_PARAMETERS_RVS_SINGLE&FORMAT=csv&DATA_STRUCTURE=DATAMODEL_GAIA&RELEASE=Gaia+DR4")), comment="#")
        f = f[(f.rv_validity_flag.astype(str).str.lower() == "true") & (f.radial_velocity_error > 0)]
        if len(f) < 8:
            print(o.source_id, o.solution_type, "fewer than 8 valid velocities"); continue
        t, v, s = clean(f.obs_time_rv.values + 2455197.5 - T0, f.radial_velocity.values, f.radial_velocity_error.values)
        corr = np.array([float(c) for c in str(o.correlations).strip("()[]{}").replace('"', "").split(",")])
        x = draws(o[PAR].values.astype(float), o[[p + "_error" for p in PAR]].values.astype(float), correlation_root(corr, o.solution_type), z, 128)
        r = step(x, t, v, s); real, false = verdict(r)
        word = "REAL" if real else "FALSE" if false else "undecided"
        print(f"{o.source_id} {o.solution_type}: period {o.period:.2f} d, demanded speed {r['K50']:.2f} km/s (low end {r['K10']:.2f}), "
              f"measured {r['u']:.2f} +- {r['e']:.2f} from {r['n']} visits: {word}" + ("" if r["s0"] < 0.12 else " (velocities too coarse for this entry's sample)"))


if __name__ == "__main__":
    main(sys.argv[1:] or ["6752708562445074560", "4373465352415301632"])
