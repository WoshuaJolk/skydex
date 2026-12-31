#!/usr/bin/env python3
"""Where in the lens-galaxy aperture does the 1.604-micron line come from?

A slitless spectrum shifts in wavelength with position along the dispersion direction, and the shift flips sign when the grism is
turned by 180 degrees. Each model puts the line in the lens-galaxy extraction at one place: the outer image B (light leaking in),
the inner image A, or the galaxy centre G. Needs numpy and scipy. Writes line_position.json."""
import json, os
import numpy as np
from scipy.optimize import minimize

HERE = os.path.dirname(os.path.abspath(__file__))
raw = [l.rstrip("\n").split(",") for l in open(os.path.join(HERE, "euclid_exposures_near_line.csv"))][2:]
key = sorted({(r[0], r[1], r[2], r[3]) for r in raw}); E = []
for s, p, d, a in key:
    x = np.array([[float(v) for v in r[4:]] for r in raw if (r[0], r[1], r[2], r[3]) == (s, p, d, a)]).T; E.append((s, d, float(a), *x))
# arcsec east, north of the catalogue position of each extraction's own object (from the VIS fit)
POS = dict(A=(0.55, 0.02), G=(-0.21, -0.03), B=(-1.83, -0.18)); REF = dict(target=(0.0, 0.0), b=POS["B"]); APP = 13.4 / 0.3  # Angstrom per arcsec
SCALE = {}


def shift(src, e, turn, sign):
    s, d, a = e[:3]; a = np.radians(a + turn); (x, y), (u, v) = POS[src], REF[s]
    return sign * (1 if d == "000" else -1) * APP * ((x - u) * np.sin(a) + (y - v) * np.cos(a))


def solve(l0, sg, src, turn, sign):
    """Shared line flux per spectrum type, separate quadratic continuum per exposure."""
    N = sum(len(e[3]) for e in E); M = np.zeros((N, 1 + len(src) + 3 * len(E))); y = np.zeros(N); i = 0
    for j, e in enumerate(E):
        w, f, er = e[3], e[4], e[5] * SCALE.get(j, 1); k = slice(i, i + len(w)); i += len(w); t = (w - 16040) / 600
        prof = lambda q: np.exp(-0.5 * ((w - l0 - shift(q, e, turn, sign)) / sg) ** 2) / sg / 2.5066
        for c, q in ([(0, "B")] if e[0] == "b" else [(1 + n, q) for n, q in enumerate(src)]): M[k, c] = prof(q) / er
        for n in range(3): M[k, 1 + len(src) + 3 * j + n] = t**n / er
        y[k] = f / er
    c = np.linalg.lstsq(M, y, rcond=None)[0]; return ((y - M @ c) ** 2), c, N


def best(src, turn=0.0, sign=1):
    z = min((minimize(lambda v: solve(v[0], abs(v[1]) + 5, src, turn, sign)[0].sum(), [l, 40], method="Nelder-Mead", options=dict(xatol=.5, fatol=.1)) for l in (16025, 16045)), key=lambda q: q.fun)
    r, c, N = solve(z.x[0], abs(z.x[1]) + 5, src, turn, sign); return r, dict(chi2=round(float(r.sum()), 1), n=N, line_A=round(float(z.x[0]), 1), sigma_A=round(float(abs(z.x[1]) + 5), 1), flux_ratio_to_B=[round(float(v / c[0]), 2) for v in c[1:1 + len(src)]])


r, _ = best(["A", "G"]); i = 0
for j, e in enumerate(E):                               # raise errors to the measured scatter in each exposure
    SCALE[j] = max(1.0, float(np.sqrt(r[i:i + len(e[3])].mean()))); i += len(e[3])
out = dict(exposures=[dict(spectrum=e[0], direction=e[1], angle_deg=round(e[2], 1)) for e in E], models={})
for name, src in dict(no_line_in_target=[], leak_from_B_only=["B"], inner_image_A_only=["A"], galaxy_centre_only=["G"]).items():
    out["models"][name] = {("sign_plus" if s > 0 else "sign_minus"): best(src, 0, s)[1] for s in (1, -1)}
out["leak_from_B_if_angles_were_wrong"] = {str(t): min(best(["B"], t - 27, s)[1]["chi2"] for s in (1, -1)) for t in (0, 27, 60, 90)}
json.dump(out, open(os.path.join(HERE, "line_position.json"), "w"), indent=1); print(json.dumps(out["models"], indent=1), out["leak_from_B_if_angles_were_wrong"])
