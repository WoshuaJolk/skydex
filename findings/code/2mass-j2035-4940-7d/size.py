"""Size of the companion: a dark disc crossing a limb-darkened dwarf (linear law, coefficient 0.55) on a circular orbit, sampled with an ensemble MCMC.
The dwarf's radius is held to 0.108 +- 0.010 solar radii, from its K magnitude, distance and temperature. Reads the light_curve_sNNN.csv files and results.json, writes size.json. About 50 s on four cores."""
import json, time, glob, numpy as np, pandas as pd
from concurrent.futures import ProcessPoolExecutor
from scipy.optimize import minimize
R = json.load(open("results.json")); P, T = R["fit"]["period_days"], R["fit"]["mid_dip_bjd_tdb"]; L = pd.concat([pd.read_csv(f) for f in sorted(glob.glob("light_curve_s*.csv"))]); h = ((L.bjd_tdb.values - T + P / 2) % P - P / 2) * 24; q = np.abs(h) < 1.5; h = h[q]; y = 1 - L.flux.values[q]; W = 1 / L.error.values[q]**2; c = L.minutes.values[q] / 60; S = np.unique(L.sector.values[q], return_inverse=True)[1]
rr = (np.arange(60) + .5) / 60; wt = rr * (1 - .55 * (1 - np.sqrt(1 - rr**2))); wt /= wt.sum(); Z = np.linspace(0, 4, 401); K = np.linspace(.3, 3, 181); SUB = np.linspace(-.4, .4, 5)[:, None]; RJ = 9.731      # Jupiter's equatorial radii in one solar radius
def grid():                            # share of the dwarf's light hidden, for separation Z and size ratio K
    z = np.maximum(Z, 1e-6)[:, None, None]; k = K[None, :, None]; x = np.clip((z**2 + rr**2 - k**2) / (2 * z * rr), -1, 1); return (np.where(rr + z <= k, 1, np.where(np.abs(rr - z) >= k, 0, np.arccos(x) / np.pi)) * wt).sum(2)
G = grid()
def hidden(z, k): i = np.minimum(z / .01, 399.99); j = (k - .3) / .015; a, b = i.astype(int), int(j); u, v = i - a, j - b; return (G[a, b] * (1 - u) + G[a + 1, b] * u) * (1 - v) + (G[a, b + 1] * (1 - u) + G[a + 1, b + 1] * u) * v
def speed(M): return 2 * np.pi * (M * (P / 365.25)**2)**(1 / 3) * 215.032 / (P * 24)       # orbital speed in solar radii per hour for a total mass M in solar masses
def lnp(p, M, rad=(.108, .010)):
    k, b, tau, dt, hg = p                 # size ratio, closest approach, hours per dwarf radius, shift, time of the Gaia reading
    if not (.3 < k < 2.98 and 0 <= b < 1 + k and .05 < tau < 2): return -1e99
    m = hidden(np.hypot((h + SUB * c - dt) / tau, b), k).mean(0); g = hidden(np.array([np.hypot((hg - dt) / tau, b)]), k)[0]; A = np.bincount(S, W * m * m) + 1 / .12**2; B = np.bincount(S, W * m * y) + 1 / .12**2      # brightness scale of each sector free within 12%, integrated out
    return .5 * (B**2 / A - np.log(A)).sum() - .5 * (dt / .02)**2 - .5 * ((hg + .13) / .07)**2 - .5 * ((g - .52) / .02)**2 - (.5 * ((speed(M) * tau - rad[0]) / rad[1])**2 if rad else 0)       # Gaia: 51% (G) and 57% (RP) hidden
def chain(a, seconds=40, nw=48):
    seed, M = a; r = np.random.default_rng(seed); X = np.array([[r.uniform(.5, 1.5), r.uniform(0, .9), r.uniform(.25, .45), r.normal(0, .01), r.normal(-.13, .03)] for _ in range(nw)]); l = np.array([lnp(w, M) for w in X]); C = []; t0 = time.time()
    while time.time() - t0 < seconds:
        for a in (0, 1):
            for i in range(a, nw, 2): j = r.integers(nw // 2) * 2 + 1 - a; z = (r.uniform() * (2**.5 - 2**-.5) + 2**-.5)**2; w = X[j] + z * (X[i] - X[j]); n = lnp(w, M); X[i], l[i] = (w, n) if np.log(r.uniform()) < 4 * np.log(z) + n - l[i] else (X[i], l[i])
        C.append(X.copy())
    return np.array(C[len(C) // 4:])
if __name__ == "__main__":
    CASES = (("light companion (total 0.085 solar masses)", .085), ("heavy companion (total 0.15 solar masses)", .15)); pc = lambda v: [round(float(x), 3) for x in np.percentile(v, [2.5, 16, 50, 84, 97.5])]
    with ProcessPoolExecutor(4) as ex: C = list(ex.map(chain, [(0, .085), (1, .085), (2, .15), (3, .15)]))
    out = dict(note="percentiles 2.5, 16, 50, 84, 97.5; circular orbit"); 
    for n, (name, M) in enumerate(CASES):
        two = [c.reshape(-1, 5) for c in C[2 * n:2 * n + 2]]; X = np.concatenate(two); rs = X[:, 2] * speed(M); best = lambda rad: -min(minimize(lambda p: -lnp(p, M, rad), X[i], method="Nelder-Mead", options=dict(maxiter=900)).fun for i in (0, len(X) // 2, len(X) - 1))
        touch = 2 * X[:, 2] * np.sqrt(np.maximum(0, (1 + X[:, 0])**2 - X[:, 1]**2))
        out[name] = dict(steps=[len(c) for c in C[2 * n:2 * n + 2]], companion_radius_in_each_chain=[pc(t[:, 0] * t[:, 2] * speed(M) * RJ)[1:4] for t in two], size_ratio=pc(X[:, 0]), closest_approach=pc(X[:, 1]), dwarf_radius_sun=pc(rs), companion_radius_jupiter=pc(rs * X[:, 0] * RJ), first_to_last_contact_hours=pc(touch), sigma_too_short_for_this_dwarf=round(float(np.sqrt(max(0, 2 * (best(None) - best((.108, .001)))))), 1))
    json.dump(out, open("size.json", "w"), indent=1); print(json.dumps(out))
