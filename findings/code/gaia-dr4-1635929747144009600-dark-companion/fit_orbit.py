"""Orbit, companion mass and tests for Gaia DR4 1635929747144009600 (J1709+6745).  Needs numpy and scipy; run with no arguments (about five minutes, four processes).

Inputs, in this folder:
  gaia_transits.csv  70 Gaia DR4 transits: position along the scan in mas from RA 257.44349273, Dec 67.76158079
  velocities.csv     40 Gaia DR4 velocities, four APOGEE visits of June 2019 and the SDSS-V night of May 2022, as published; "correction_kms" is added before the fit
  hidden_pairs.csv   stars added to real APOGEE spectra of similar giants, and whether the search found them
Output: results.json and companion_mass.csv (the two curves of the mass figure).

Fitted: ln period, eccentricity, argument of periastron, phase, cos(inclination), node, ln(closest approach of the giant to the centre of mass), parallax, Gaia's parallax zero point, size of the
light's orbit over the giant's orbit (1 for a dark companion), ln(factor on Gaia's position errors), systemic velocity, ln(factor on velocity errors), offset of APOGEE from Gaia.
Priors: flat in ln(period) up to 1,000 years, in eccentricity, phase and orientation.  Transits of one visit share an error of 0.15 of a transit's error."""
import csv, json, os, time
from multiprocessing import Pool
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__)); TP = 2 * np.pi; KMS = 4.740470463533349; T0 = 2017.5; ND = 14
ZERO_POINT = (-.050, .008)         # mas, Gaia's parallax zero point and its error
STAR = (1.03, .08, .155)           # adopted mass of the giant, solar masses: peak, error down, error up (see giant_mass.csv)
WD_MAX = 1.38                      # about the heaviest a white dwarf can be
n_ = lambda v: v[:, None]


def read(name):
    with open(os.path.join(HERE, name)) as f: return list(csv.DictReader(f))


def kepler(M, e):
    M = np.mod(M, TP); far = M > np.pi; m = np.where(far, TP - M, M); E = np.where(m > .4, m + .85 * e, np.minimum(m / np.maximum(1 - e, 1e-3), (6 * m) ** (1 / 3) + .1))
    for _ in range(9): s, c = e * np.sin(E), e * np.cos(E); f = E - s - m; E = E - f / (1 - c - .5 * f * s / (1 - c))
    return np.where(far, TP - E, E)


class Data:
    def __init__(self, transits=lambda t: t > 0, velocities=lambda t, s: True):
        g = sorted(read("gaia_transits.csv"), key=lambda r: float(r["t_yr"])); visit = np.cumsum(np.r_[0, np.diff([float(r["t_yr"]) for r in g]) > 4 / 365.25]); keep = [i for i, r in enumerate(g) if transits(float(r["t_yr"]))]; visit = visit[keep]; g = [g[i] for i in keep]; f = lambda k: np.array([float(r[k]) for r in g])
        a, sig = np.radians(f("scan_angle_deg")), f("error_mas"); self.t, self.n, self.visit, self.sig = f("t_yr") - T0, len(g), visit, sig; sn, cs = np.sin(a), np.cos(a); self.F = np.column_stack([sn, cs, sn * self.t, cs * self.t]); self.pf0, self.y0 = f("parallax_factor"), f("position_mas")
        W = np.linalg.inv(np.linalg.cholesky(np.diag(sig ** 2) + (.15 * np.median(sig)) ** 2 * (visit[:, None] == visit[None]))) if self.n else np.zeros((0, 0)); Q = np.linalg.qr(W @ self.F)[0]; P = (np.eye(self.n) - Q @ Q.T) @ W    # takes out position and proper motion
        self.y, self.pf, self.S, self.C = P @ self.y0, P @ self.pf0, P * sn[None], P * cs[None]
        v = [r for r in read("velocities.csv") if velocities(float(r["t_yr"]), r["source"])]; h = lambda k: np.array([float(r[k]) for r in v]); self.tv, self.v, self.ev, self.ap = h("t_yr") - T0, h("velocity_kms") + h("correction_kms"), h("error_used_kms"), np.array([float(not r["source"].startswith("Gaia")) for r in v])


def a1(q): return np.exp(q[:, 6]) / (1 - q[:, 1])                  # au, the giant's orbit


def sky(q, t, a):
    P, e, w, c, O = np.exp(q[:, 0]), q[:, 1], q[:, 2], q[:, 4], q[:, 5]; E = kepler(TP * (t[None] / n_(P) + n_(q[:, 3])), n_(e)); X, Y = np.cos(E) - n_(e), n_(np.sqrt(1 - e * e)) * np.sin(E); cw, sw, cO, sO = np.cos(w), np.sin(w), np.cos(O), np.sin(O)
    return n_(a * (cw * sO + sw * cO * c)) * X + n_(a * (-sw * sO + cw * cO * c)) * Y, n_(a * (cw * cO - sw * sO * c)) * X + n_(a * (-sw * cO - cw * sO * c)) * Y


def speed(q, t):
    P, e, w = np.exp(q[:, 0]), q[:, 1], q[:, 2]; E = kepler(TP * (t[None] / n_(P) + n_(q[:, 3])), n_(e)); d = TP / n_(P) / (1 - n_(e) * np.cos(E)); return KMS * n_(a1(q) * np.sqrt(np.clip(1 - q[:, 4] ** 2, 0, 1))) * (-n_(np.sin(w)) * np.sin(E) * d + n_(np.cos(w) * np.sqrt(1 - e * e)) * np.cos(E) * d)


def misfit(q, d):
    """Weighted residuals of positions and velocities, before the two error factors."""
    x, y = sky(q, d.t, a1(q) * q[:, 7] * q[:, 9]); return d.y - n_(q[:, 7] + q[:, 8]) * d.pf - x @ d.S.T - y @ d.C.T, (d.v - speed(q, d.tv) - n_(q[:, 11]) - n_(q[:, 13]) * d.ap) / d.ev


def log_post(q, d, dark, zp, pmax):
    P = np.exp(q[:, 0]); ok = (q[:, 1] > 0) & (q[:, 1] < .985) & (abs(q[:, 4]) < 1) & (q[:, 7] > .05) & (abs(q[:, 6]) < 6) & (abs(q[:, 10]) < 1) & (abs(q[:, 12]) < 1) & (P > .5) & (P < pmax) & (abs(q[:, 3]) < .5) & (q[:, 9] > .2) & (q[:, 9] < 1.6)
    l = np.where(ok, -.5 * ((q[:, 8] - zp[0]) / zp[1]) ** 2 - .5 * (q[:, 13] / .3) ** 2, -np.inf)
    if dark: l = l - .5 * ((q[:, 9] - 1) / 1e-4) ** 2
    if ok.any():
        Q = q[ok]; r, v = misfit(Q, d); l[ok] += -.5 * (r * r).sum(1) * np.exp(-2 * Q[:, 10]) - (d.n - 4) * Q[:, 10]
        l[ok] += -.5 * (v * v).sum(1) * np.exp(-2 * Q[:, 12]) - len(d.v) * Q[:, 12] if len(d.v) else -.5 * (Q[:, 12] / .1) ** 2 - .5 * (Q[:, 11] / 50) ** 2
    return l


# the walkers move in the speed at closest approach and its date instead of eccentricity and phase: these hardly depend on the period
def g_of(e): return .5 * np.log1p(e) - 1.5 * np.log1p(-e)


def to_u(q): u = q.copy(); u[:, 1] = g_of(q[:, 1]) - q[:, 0]; u[:, 3] = -q[:, 3] * np.exp(q[:, 0]); return u


def to_q(u):
    q = u.copy(); g = u[:, 1] + u[:, 0]; ok = g > 1e-4; G = np.where(ok, g, .5); e = np.clip(1 - np.exp(-(G - .3) / 1.5), .02, .99)
    for _ in range(12): e = np.clip(e - (g_of(e) - G) / (.5 / (1 + e) + 1.5 / (1 - e)), 1e-6, .9995)
    q[:, 1] = np.where(ok, e, -1.); q[:, 3] = -u[:, 3] * np.exp(-u[:, 0]); return q, np.where(ok, -np.log(.5 / (1 + e) + 1.5 / (1 - e)) - u[:, 0], 0.)


def best(d, period, rng, tries=40):
    """Least-squares orbit at one fixed period, from random starts."""
    use = [1, 2, 3, 4, 5, 6, 7, 8, 11, 13]; top = None
    def full(x): u = np.zeros(ND); u[use] = x; u[0] = np.log(period); u[9] = 1; return u
    def f(x):
        q, _ = to_q(full(x)[None]); q[0, 4] = np.tanh(q[0, 4]); q[0, 1] = np.clip(q[0, 1], .001, .98); r, v = misfit(q, d); return np.r_[r[0], v[0], (x[7] - ZERO_POINT[0]) / ZERO_POINT[1], x[9] / .3]
    for _ in range(tries):
        x = np.r_[g_of(rng.uniform(.5, .93)) - np.log(period), rng.uniform(0, TP), rng.normal(.5, .3), rng.normal(0, .8), rng.uniform(0, TP), np.log(rng.uniform(2, 5)), 1.43, ZERO_POINT[0], -30., 0.]
        try: s = least_squares(f, x, x_scale=[.1, .3, .05, .2, .3, .1, .01, .005, .5, .1], max_nfev=120)
        except ValueError: continue
        if top is None or s.cost < top[0] - 1e-6: u = full(s.x); u[4] = np.tanh(u[4]); top = (s.cost, u)
    return top


def start(seed=0, periods=(45, 70, 110, 180, 300, 500)):
    """Orbits that fit all data at six periods: where the walkers begin."""
    d = Data(); rng = np.random.default_rng(seed); S = [(p, *best(d, p, rng)) for p in periods]; r = S[-1][2].copy()
    for _, _, u in S:
        for j in (2, 5): u[j] = r[j] % TP + np.angle(np.exp(1j * (u[j] - r[j])))         # all on the same turn
    return S


def sample(d, u0, dark=True, zp=ZERO_POINT, pmax=1000., n=84, steps=26000, burn=8000, seed=0):
    rng = np.random.default_rng(seed); pick = rng.integers(0, len(u0), n); u = np.array([u0[i] for i in pick]) + rng.normal(size=(n, ND)) * np.array([.1, .01, .05, .02, .02, .05, .02, .005, .004, 1e-4 if dark else .03, .05, .3, .05, .05]); u[:, 0] = np.minimum(u[:, 0], np.log(pmax * .95) - .05 * rng.random(n)); u[:, 8] += zp[0] - ZERO_POINT[0]
    def f(u): q, j = to_q(u); l = log_post(q, d, dark, zp, pmax); return np.where(np.isfinite(l), l + j, -np.inf)
    lp, out, h = f(u), [], n // 2
    for s in range(steps):
        if s % 50 == 0: k = rng.permutation(n); u, lp = u[k], lp[k]
        for a, b in ((slice(0, h), slice(h, n)), (slice(h, n), slice(0, h))):
            c = u[b]
            if s % 4 == 0: z = ((rng.random(h) + 1) ** 2) / 2; j = rng.integers(0, h, h); p = c[j] + z[:, None] * (u[a] - c[j]); lz = (ND - 1) * np.log(z)
            else: i, j = rng.integers(0, h, h), rng.integers(0, h, h); m = np.ones((h, ND)) if s % 4 == 1 else (rng.random((h, ND)) < .35); g = np.where(rng.random(h) < .1, 1., 2.38 / np.sqrt(2 * np.maximum(m.sum(1), 1)) * np.exp(rng.normal(-.2, .5, h))); p = u[a] + g[:, None] * (c[i] - c[j]) * m + rng.normal(0, 1e-6, (h, ND)); lz = 0.
            l = f(p); m = np.log(rng.random(h)) < l - lp[a] + lz; x, y = u[a].copy(), lp[a].copy(); x[m], y[m] = p[m], l[m]; u[a], lp[a] = x, y
        if s in (burn // 8, burn // 4, burn // 2): bad = lp < np.median(lp) - 20; r = rng.choice(np.flatnonzero(~bad), bad.sum()); u[bad], lp[bad] = u[r], lp[r]
        if s >= burn and s % 30 == 0: out.append(to_q(u)[0])
    return np.array(out).reshape(-1, ND)


def companion(f, M1):
    y = f + 1.5 * M1
    for _ in range(40): y = (f * (M1 + y) ** 2) ** (1 / 3)
    return y


def rng5(v, k=3): return [round(float(x), k) for x in np.percentile(v, [50, 16, 84, 2.5, 97.5])]                 # middle, 68% range, 95% range
def weight(m, star=STAR): return np.exp(-.5 * ((m - star[0]) / np.where(m < star[0], star[1], star[2])) ** 2)
def giants(n, rng, star=STAR): m = rng.uniform(.6, 2., 20 * n + 1000); return m[rng.random(len(m)) < weight(m, star)][:n]


def describe(X):
    P, e, a = np.exp(X[:, 0]), X[:, 1], a1(X); f = a ** 3 / P ** 2; K = KMS * TP * a * np.sqrt(1 - X[:, 4] ** 2) / P / np.sqrt(1 - e * e); m1 = giants(len(X), np.random.default_rng(5)); m2 = companion(f, m1)
    return {"period_yr": rng5(P, 1), "eccentricity": rng5(e), "inclination_deg": rng5(np.degrees(np.arccos(X[:, 4])), 1), "velocity_swing_kms": rng5(K, 2), "closest_approach": rng5(T0 - X[:, 3] * P, 2), "parallax_mas": rng5(X[:, 7], 4), "distance_pc": rng5(1000 / X[:, 7], 1), "mass_function": rng5(f, 4), "light_orbit_over_giants_orbit": rng5(X[:, 9]),
            "companion": rng5(m2), "chance_above_%.2f" % WD_MAX: round(float((m2 > WD_MAX).mean()), 3), "companion_for_a_giant_of": {str(m): rng5(companion(f, m)) for m in (.9, 1., 1.1, 1.24, 1.4)}}


NO22 = lambda t, s: t < 2022; GAIA = lambda t, s: s.startswith("Gaia"); WINDOW = lambda t: not 2017.6 < t < 2018.5
RUNS = {"all data": {}, "without May 2022": dict(velocities=NO22), "Gaia only": dict(velocities=GAIA), "positions only": dict(velocities=lambda t, s: False), "without the two most telling visits": "drop", "without the closest approach": dict(transits=WINDOW, velocities=lambda t, s: WINDOW(t)),
        "May 2022 with twice its error": "soft", "parallax zero point -0.030": dict(zp=(-.030, .003)), "parallax zero point -0.065": dict(zp=(-.065, .003)), "periods up to 5,000 years": dict(pmax=5000.), "light centre free": dict(dark=False), "second run of all data": dict(seed=1)}


def telling(d):
    """The two visits whose removal makes a straight path fit best."""
    A = np.column_stack([d.F, d.pf0]) / d.sig[:, None]; y = d.y0 / d.sig; r = lambda k: float(((y[k] - A[k] @ np.linalg.lstsq(A[k], y[k], rcond=None)[0]) ** 2).sum()); v = d.visit; c = min((r((v != a) & (v != b)), a, b) for a in range(v.max() + 1) for b in range(a)); return [float(d.t[v == x].mean()) + T0 for x in c[1:]]


def job(a):
    name, u0 = a; o = RUNS[name]; k = {}
    if o == "drop": w = telling(Data()); near = lambda t: min(abs(t - x) for x in w) < 5 / 365.25; d = Data(lambda t: not near(t), lambda t, s: not near(t))
    elif o == "soft": d = Data(); d.ev = np.where(d.tv > 4, 2 * d.ev, d.ev)
    else: d = Data(**{x: o[x] for x in ("transits", "velocities") if x in o}); k = {x: o[x] for x in ("dark", "zp", "pmax", "seed") if x in o}
    return name, sample(d, u0, **k)


def main():
    t0 = time.time(); S = start(); out = {"best fit at fixed periods: chi2 of positions and velocities": {str(p): round(float(2 * c), 1) for p, c, u in S}}; print(out, "%.0f s" % (time.time() - t0), flush=True)
    with Pool(4) as pool: X = dict(pool.imap_unordered(job, [(n, [u for _, _, u in S]) for n in RUNS]))
    out["runs"] = {n: describe(X[n]) for n in RUNS}; A, B, G = X["all data"], X["without May 2022"], X["Gaia only"]; d = Data(); rng = np.random.default_rng(2)
    c = min((A[i:i + 4000] for i in range(0, len(A), 4000)), key=lambda q: -log_post(q, d, True, ZERO_POINT, 1000.).max()); q = c[[log_post(c, d, True, ZERO_POINT, 1000.).argmax()]]; r, v = misfit(q, d); L = np.column_stack([d.F, d.pf0]) / d.sig[:, None]; y = d.y0 / d.sig; wv = d.ev ** -2.; flat = d.v - (d.v @ wv) / wv.sum()
    out["fit"] = {"transits": d.n, "velocities": len(d.v), "chi2_positions_single_star": round(float(((y - L @ np.linalg.lstsq(L, y, rcond=None)[0]) ** 2).sum())), "chi2_positions_orbit": round(float((r * r).sum()), 1), "chi2_velocities_constant": round(float((flat ** 2 * wv).sum()), 1), "chi2_velocities_orbit": round(float((v * v).sum()), 1)}
    def ahead(Z, t): return speed(Z, np.array([t - T0]))[:, 0] + Z[:, 11] + Z[:, 13]                    # on APOGEE's scale
    p19 = speed(G, np.array([2019.4566 - T0]))[:, 0] + G[:, 11]; m19 = d.v[(d.ap > 0) & (d.tv < 4)]; p22 = ahead(B, 2022.3564); m22 = d.v[d.tv > 4]
    out["forecasts"] = {"June 2019 from Gaia alone, measured": [round(float(p19.mean()), 2), round(float(p19.std()), 2), round(float(m19.mean()), 2)], "May 2022 from everything before, measured": [round(float(p22.mean()), 2), round(float(p22.std()), 2), round(float(m22[0]), 2)], "May 2022, sigma": round(float((p22.mean() - m22[0]) / np.hypot(p22.std(), .15)), 1), "velocity in mid-2027, all data": rng5(ahead(A, 2027.5), 2), "velocity in mid-2027, without May 2022": rng5(ahead(B, 2027.5), 2)}
    H = {}
    for r in read("hidden_pairs.csv"): k = r["added"]; H.setdefault(k, [0, 0]); H[k][0] += int(r["found"]); H[k][1] += 1
    out["hidden stars found, of"] = H; out["giant mass routes"] = {r["route"]: rng5(companion(a1(A) ** 3 / np.exp(A[:, 0]) ** 2, giants(len(A), rng, (float(r["giant"]), float(r["error_down"]), float(r["error_up"])))), 2) for r in read("giant_mass.csv")}
    bins = np.arange(.9, 2.01, .02); mid = (bins[1:] + bins[:-1]) / 2; m = [companion(a1(Z) ** 3 / np.exp(Z[:, 0]) ** 2, giants(len(Z), np.random.default_rng(5))) for Z in (A, B)]
    with open(os.path.join(HERE, "companion_mass.csv"), "w", newline="") as f: w = csv.writer(f); w.writerow(["companion_solar_masses", "all_data", "without_may_2022"]); w.writerows([round(float(x), 2), round(float(a), 4), round(float(b), 4)] for x, a, b in zip(mid, *[np.histogram(z, bins, density=True)[0] for z in m]))
    out["seconds"] = round(time.time() - t0)
    with open(os.path.join(HERE, "results.json"), "w") as f: json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1)); return X


if __name__ == "__main__": main()
