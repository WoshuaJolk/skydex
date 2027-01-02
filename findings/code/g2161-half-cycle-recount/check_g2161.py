#!/usr/bin/env python3
"""G2161 (Gaia DR3/DR4 2161226688650387200): is there a 4.79-year cycle in its eclipse times?

Needs numpy; no network; a few seconds.
eclipse_times.csv         87 eclipse times measured for this entry (ZTF, ASAS-SN, TESS)
published_times_3day.csv  times of arXiv:2608.27601 (PASP supplement), one middle value per 3 days and eclipse type
gaia_visits.csv           one mean position per Gaia DR4 visit
"""
import csv, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
P, T0 = 0.298145, 2460796.3742                     # starting period and epoch of arXiv:2608.27601, Table 5
P3, A3, A_AU, PLX = 4.79, 62.58, 7.53, 1.5816      # published cycle (yr), its size (min), orbit (au); Gaia DR4 parallax (mas)
RATE = 365.25 / 1440 / P * 1e7                     # min per cycle^2 to 1e-7 days per year
rows = lambda n: list(csv.DictReader(open(os.path.join(HERE, n))))


def design(E, p3=None):
    A = [np.ones(len(E)), E, E * E / 2]
    if p3:
        w = 2 * np.pi * P / (p3 * 365.25); A += [np.sin(w * E), np.cos(w * E)]
    return np.array(A).T


def fit(E, oc, err, p3=None):
    """Weighted fit; an extra scatter is added to the errors until chi2 per free number is 1."""
    A = design(E, p3)
    def go(j):
        s = np.hypot(err, j); C = np.linalg.inv((A / s[:, None]).T @ (A / s[:, None])); c = C @ ((A / s[:, None]).T @ (oc / s))
        return c, C, (((oc - A @ c) / s) ** 2).sum() / (len(E) - A.shape[1]), s
    lo, hi = 0.0, 500.0
    for _ in range(60):
        m = (lo + hi) / 2; lo, hi = (m, hi) if go(m)[2] > 1 else (lo, m)
    c, C, _, s = go(hi); r = oc - A @ c
    bic = ((r / s) ** 2).sum() + 2 * np.log(s).sum() + (A.shape[1] + 1) * math.log(len(E))
    out = [c[2] * RATE, math.sqrt(C[2, 2]) * RATE, math.sqrt(np.mean(r ** 2)), bic, hi]
    if p3:
        a = math.hypot(c[3], c[4]); g = c[3:] / a; out += [a, math.sqrt(g @ C[3:, 3:] @ g)]
    return out


def show(name, E, oc, err):
    a, b = fit(E, oc, err), fit(E, oc, err, P3)
    print(f"{name:34s} n={len(E):3d}  steady: {a[0]:7.1f} +- {a[1]:4.1f}, scatter {a[2]:5.1f} min | with {P3} yr cycle: {b[0]:7.1f} +- {b[1]:4.1f}, size {b[5]:5.1f} +- {b[6]:4.1f} min, scatter {b[2]:5.1f}")


r = rows("eclipse_times.csv"); sv = np.array([x["survey"] for x in r])
t, e, E = (np.array([float(x[k]) for x in r]) for k in ("t_min_bjd_tdb", "err_min", "cycle")); oc = (t - T0 - P * E) * 1440
print("1. Our eclipse times. Period change in 1e-7 days per year")
show("all", E, oc, e)
for n, m in (("ZTF and ASAS-SN only", sv != "TESS"), ("ZTF only", sv == "ZTF"), ("TESS only", sv == "TESS"), ("2018 and later", t > 2458100)):
    show(n, E[m], oc[m], e[m])
A = design(E); w = 1 / e; c, *_ = np.linalg.lstsq(A * w[:, None], oc * w, rcond=None); x = ((oc - A @ c) * w); f = math.sqrt(x @ x / (len(E) - 3))
print(f"   same, errors multiplied by {f:.1f} instead of extra scatter: {c[2] * RATE:.1f} +- {math.sqrt(np.linalg.inv((A * w[:, None]).T @ (A * w[:, None]))[2, 2]) * f * RATE:.1f}; largest miss {abs(oc - A @ c).max():.0f} min")
b0 = fit(E, oc, e)[3]; G = min((fit(E, oc, e, p)[3], p) for p in np.arange(0.6, 20, 0.05)); g = fit(E, oc, e, G[1])
print(f"   best cycle of any length 0.6 to 20 yr: {G[1]:.1f} yr, size {g[5]:.1f} +- {g[6]:.1f} min, BIC better by {b0 - G[0]:.0f} than no cycle")
plant = oc + A3 * np.sin(2 * np.pi * E * P / (P3 * 365.25) - 1.29); q = fit(E, plant, e, P3)
print(f"   published cycle added to our times: recovered {q[5]:.1f} +- {q[6]:.1f} min")

r = rows("published_times_3day.csv"); tp, Ep, n = (np.array([float(x[k]) for x in r]) for k in ("t_min_bjd_tdb", "published_cycle", "n_times"))
old = tp < 2459500; one = np.sqrt(np.full(len(tp), 1.0))
print(f"\n2. The published times: {n.sum():.0f}, of which {n[old].sum():.0f} before October 2021")
o = (tp - T0 - P * Ep) * 1440; k = np.argsort(tp); j = np.searchsorted(tp[k], 2459500)
print(f"   jump between {o[k][j - 1]:.0f} and {o[k][j]:.0f} min in {tp[k][j] - tp[k][j - 1]:.0f} days; half a cycle is {P * 720:.1f} min")
for name, sh in (("as numbered", 0), ("before Oct 2021: half a cycle less", -0.5), ("before Oct 2021: half a cycle more", 0.5)):
    E2 = Ep + sh * old; show(name, E2, (tp - T0 - P * E2) * 1440, one)
c = np.linalg.lstsq(A / np.hypot(e, fit(E, oc, e)[4])[:, None], oc / np.hypot(e, fit(E, oc, e)[4]), rcond=None)[0]
for name, sh in (("as numbered", 0), ("half a cycle less", -0.5)):
    E2 = Ep[old] + sh; d = (tp[old] - T0 - P * E2) * 1440 - design(E2) @ c; print(f"   times before October 2021, {name}: {np.median(d):6.0f} min from the curve fitted to our own times (middle value)")

t, psi, pf, y, sig = np.loadtxt(os.path.join(HERE, "gaia_visits.csv"), delimiter=",", skiprows=1).T
s, c, w = np.sin(psi), np.cos(psi), 1 / sig; yr = t / 365.25
Q = np.linalg.qr(np.column_stack([s, c, yr * s, yr * c, pf]) * w[:, None])[0]; clean = lambda M: M - Q @ (Q.T @ M)
X, Y = np.cos(2 * np.pi * yr / P3), np.sin(2 * np.pi * yr / P3); B = np.column_stack([X * c, X * s, Y * c, Y * s])


def orbit_fit(z):
    r = clean(z * w); D = clean(B * w[:, None]); q = np.linalg.lstsq(D, r, rcond=None)[0]; a, b, f, g = q; u, v = q @ q / 2, a * g - b * f
    return r @ r, float(((r - D @ q) ** 2).sum()), math.sqrt(u + math.sqrt(max(u * u - v * v, 0)))


def orbit(size, rng):
    i, (O, o), C, S = math.acos(rng.uniform(-1, 1)), rng.uniform(0, 2 * np.pi, 2), math.cos, math.sin
    return size * np.array([C(o) * C(O) - S(o) * S(O) * C(i), C(o) * S(O) + S(o) * C(O) * C(i), -S(o) * C(O) - C(o) * S(O) * C(i), -S(o) * S(O) + C(o) * C(O) * C(i)])


a, b, size = orbit_fit(y); need = A_AU * PLX; rng = np.random.default_rng(7)
print(f"\n3. Gaia DR4: {len(t)} visits over {np.ptp(t) / 365.25:.2f} yr; chi2 {a:.0f} for straight motion, {b:.0f} with a {P3} yr orbit of {size:.3f} mas")
k = [orbit_fit(y + B @ orbit(need, rng)) for _ in range(500)]
print(f"   orbit needed for the published cycle: {need:.1f} mas or more; planted 500 times, size found at least {min(z[2] for z in k):.1f} mas, chi2 for straight motion at least {min(z[0] for z in k):.0f}")
