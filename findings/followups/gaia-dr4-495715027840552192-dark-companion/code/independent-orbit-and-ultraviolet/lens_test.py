"""Could a dark lens passing in front of the star imitate the orbit?  Fits a point lens to Gaia's positions and to its G light of the same transits.

Uses gaia_transits.csv and gaia_brightness.csv (G flux of each transit relative to the median).  Needs numpy, scipy and pandas; about a minute.
"""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import minimize
import fit_orbit as F

HERE = Path(__file__).resolve().parent
m = F.Model(F.blocks(("gaia",))); Fr, plx, E, N, y = m.raw; Q = np.linalg.qr(np.column_stack([Fr, plx]))[0]; y, E, N = (v - Q @ (Q.T @ v) for v in (y, E, N))
g = pd.read_csv(HERE / "gaia_brightness.csv"); g = g[np.abs(g.relative_flux - 1) < .1]; T, f, W = g.t_jyear.to_numpy() - F.T0, g.relative_flux.to_numpy(), 1 / (g.error.to_numpy() ** 2 + .003 ** 2)
A = lambda u: (u * u + 2) / (u * np.sqrt(u * u + 4)); steady = np.sum(W * (f - W @ f / W.sum()) ** 2)


def lens(q):
    """chi-squared of positions and of light, and the Einstein radius, for time of closest approach, ln crossing time, impact parameter."""
    t0, l, u0 = q; tau = (m.t - t0) / np.exp(l); k = 1 / (tau ** 2 + u0 ** 2 + 2); X, Z = tau * k, u0 * k; B = np.column_stack([E @ X + N @ Z, N @ X - E @ Z]); x = np.linalg.lstsq(B, y, rcond=None)[0]; r = y - B @ x
    h = A(np.hypot((T - t0) / np.exp(l), u0)); s = np.sum(W * f * h) / np.sum(W * h * h); return r @ r, np.sum(W * (f - s * h) ** 2), np.hypot(*x)


if __name__ == "__main__":
    orbit = m.best()[0]; print("orbit and steady light: positions %.1f, light %.1f (%d transits)" % (orbit, steady, len(T))); rng = np.random.default_rng(1); n = 4000
    S = np.column_stack([rng.uniform(-6, 4, n), rng.uniform(np.log(.05), np.log(40), n), rng.choice([-1, 1], n) * 10 ** rng.uniform(-1.5, 1.2, n)]); L = np.array([lens(s)[:2] for s in S])
    for name, w in (("positions alone", 0), ("positions and light", 1)):
        ok = lambda q: abs(q[2]) > 1e-3 and -4 < q[1] < 5; r = min((minimize(lambda q: np.dot(lens(q)[:2], (1, w)) if ok(q) else 1e9, S[i], method="Nelder-Mead", options=dict(maxiter=1200, xatol=1e-5, fatol=1e-4)) for i in np.argsort(L @ (1, w))[:10]), key=lambda r: r.fun)
        a, b, th = lens(r.x); print("lens fitted to %s: positions %.1f, light %.1f, brightens the star %.2f times, Einstein radius %.1f mas, worse than the orbit by %.1f in all" % (name, a, b, A(abs(r.x[2])), th, a + b - orbit - steady))
