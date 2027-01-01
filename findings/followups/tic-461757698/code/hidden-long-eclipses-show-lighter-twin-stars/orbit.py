"""Orbit of TIC 461757698 from the TESS eclipse light curves in tess.csv.

Two spherical limb-darkened stars on a Kepler orbit (Agol et al. 2020 occultation formula from exoplanet-core).
Angles follow the earlier follow-up: star 1 is the one hidden in the short eclipse (A)."""
import csv, os, sys
import numpy as np
from exoplanet_core import quad_limbdark_light_curve
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
SEC = [12, 38, 65, 102, 103]
NAMES = ["tA", "P", "r1", "r2", "cosi", "ecosw", "esinw", "J", "u1", "u2"] + [f"F{s}" for s in SEC]
X0 = np.array([3080.8787, 33.05277, .0265, .0265, .011, -.1056, .552, 1.1, .25, .28, 930, 950, 990, 930, 800.])
XS = np.array([.001, 1e-4, .001, .001, .001, .001, .01, .05, .05, .05, 30, 30, 30, 30, 30.])
LO = np.array([3080.8, 33.0, .005, .005, 0, -.6, -.2, .1, 0, -.2] + [300] * 5)
HI = np.array([3080.95, 33.1, .08, .08, .08, .6, .9, 10, .9, .9] + [3000] * 5)
U_PRIOR = (.25, .28, .08)          # TESS band, F stars (Claret 2017, about 6300-7000 K), broad
F_ERR = .05                        # fractional trust in the star flux measured from the images


def occult(sep, rs, ro, u1, u2):
    """Fraction of a star (radius rs) hidden by a disc of radius ro at separation sep."""
    return -quad_limbdark_light_curve(u1, u2, np.ascontiguousarray(sep / rs), np.full(len(sep), ro / rs))


def orbit(t, tA, P, cosi, ec, es, tA_cycle=0):
    e, w = min(np.hypot(ec, es), .95), np.arctan2(es, ec)
    nu = np.pi / 2 - w
    E = 2 * np.arctan(np.sqrt((1 - e) / (1 + e)) * np.tan(nu / 2))
    M = E - e * np.sin(E) + 2 * np.pi * (t - tA) / P
    M = (M + np.pi) % (2 * np.pi) - np.pi
    E = M + e * np.sin(M)
    for _ in range(12):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    v = 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2))
    s = np.sin(v + w)
    return (1 - e * np.cos(E)) * np.sqrt(np.maximum(1 - s * s * (1 - cosi ** 2), 0)), s


def lost(p, t, J=None):
    """Fraction of the total light missing at time t."""
    J = p[7] if J is None else J
    sep, s = orbit(t, p[0], p[1], p[4], p[5], p[6])
    L1 = p[2] ** 2 / (p[2] ** 2 + J * p[3] ** 2)
    out = np.zeros(len(t))
    k = sep < p[2] + p[3]
    a, b = k & (s > 0), k & (s <= 0)
    if a.any():
        out[a] = L1 * occult(sep[a], p[2], p[3], p[8], p[9])
    if b.any():
        out[b] = (1 - L1) * occult(sep[b], p[3], p[2], p[8], p[9])
    return out


def smeared(p, t, width, J=None, n=5):
    g = (np.arange(n) - (n - 1) / 2) / n * width
    return lost(p, (t[:, None] + g).ravel(), J).reshape(len(t), n).mean(1)


def read(drop=(), max_hours={"A": 12, "B": 24}, clean_only=False, column="loss"):
    D = {}
    flux = {}
    for r in csv.DictReader(open(os.path.join(HERE, "events.csv"))):
        flux.setdefault(int(r["sector"]), []).append(float(r["star_flux"]))
    for r in csv.DictReader(open(os.path.join(HERE, "tess.csv"))):
        key = (int(r["sector"]), r["eclipse"], int(r["cycle"]))
        if key[:2] in drop or abs(float(r["hours"])) > max_hours[r["eclipse"]] or (clean_only and float(r["stray"]) > 0):
            continue
        D.setdefault(key, []).append([float(r[k]) for k in ("btjd", column, "err", "bin_min", "sky")])
    return [dict(key=k, t=v[:, 0], y=v[:, 1], e=np.full(len(v), np.median(v[:, 2])), w=np.median(v[:, 3]) / 1440, sky=v[:, 4]) for k, v in
            ((k, np.array(v)) for k, v in D.items())], np.array([np.mean(flux[s]) for s in SEC])


def residuals(p, D, F, split=False, fprior=True, smear=True, dts=None, uprior=True):
    o = []
    for i, d in enumerate(D):
        t = d["t"] - (0 if dts is None else dts[i])
        m = (smeared(p, t, d["w"]) if smear else lost(p, t)) * p[10 + SEC.index(d["key"][0])]
        r = (d["y"] - m) / d["e"]
        B = np.stack([np.ones(len(t)), (d["t"] - d["t"].mean())], -1) / d["e"][:, None]     # free level and drift
        r = r - B @ np.linalg.lstsq(B, r, rcond=None)[0]
        o.append(r)
    if split:
        return o
    pr = []
    if uprior:
        pr += [(p[8] - U_PRIOR[0]) / U_PRIOR[2], (p[9] - U_PRIOR[1]) / U_PRIOR[2]]
    if fprior:
        pr += list((p[10:] / F - 1) / F_ERR)
    return np.concatenate(o + [np.array(pr)])


def fit(D, F, p0=X0, loss="soft_l1", **kw):
    f = lambda p: residuals(p, D, F, **kw)
    s = least_squares(f, np.clip(p0, LO + 1e-9, HI - 1e-9), bounds=(LO, HI), x_scale=XS, loss=loss, f_scale=3, max_nfev=200)
    return 2 * s.cost, s.x


def scale_errors(D, F, p, **kw):
    """Inflate each event's error until its residuals scatter as expected, including 1-hour correlated noise."""
    for d, r in zip(D, residuals(p, D, F, split=True, **kw)):
        rms = 1.4826 * np.median(np.abs(r - np.median(r)))
        n = max(2, int(round(1 / 24 / d["w"])))
        b = r[: len(r) // n * n].reshape(-1, n).mean(1)
        beta = max(1.0, np.std(b) * np.sqrt(n) / np.std(r)) if len(b) > 4 else 1.0
        d["beta"], d["rms"] = beta, rms * d["e"][0]
        d["e"] = d["e"] * max(rms, .5) * beta


def describe(p):
    e, w = np.hypot(p[5], p[6]), np.degrees(np.arctan2(p[6], p[5]))
    k = p[3] / p[2]
    return dict(e=e, w=w, r1=p[2], r2=p[3], rsum=p[2] + p[3], k=k, incl=np.degrees(np.arccos(p[4])), J=p[7], light=p[7] * k * k,
                P=p[1], tA=p[0])


def phases(p):
    """Middle of B after A (days), full widths of A and B (hours), deepest losses."""
    t = p[0] + np.linspace(-.25, .75, 200001) * p[1]
    h = lost(p, t)
    f = np.flatnonzero(h > 1e-5)
    g = np.split(f, np.flatnonzero(np.diff(f) > 1) + 1)
    x = [(t[i[0]], t[i[-1]], h[i].max()) for i in g]
    return dict(dB=(x[1][0] + x[1][1]) / 2 - p[0], wA=(x[0][1] - x[0][0]) * 24, wB=(x[1][1] - x[1][0]) * 24, depthA=x[0][2], depthB=x[1][2])
