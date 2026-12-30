"""Did a star change within one visit of SPHEREx?  Needs numpy.

ln(light) between 3.0 and 5.02 micrometers =
    one spectrum for all visits (spline, a knot every 0.1 micrometers)
  + for every visit its own level, tilt and bend over the color
  + in the tested visit a change over time: a smooth curve (second degree), or a sudden step.
gain   = how much better the fit gets by the change over time (fall of chi square over the scatter that is left)
change = first to last day of the visit, in ln(light)."""
import csv, math
import numpy as np

KNOTS = np.log(np.linspace(3.0, 5.02, 21) / 3.9)


def spectrum(x):
    d = lambda j: (np.clip(x - KNOTS[j], 0, None)**3 - np.clip(x - KNOTS[-1], 0, None)**3) / (KNOTS[-1] - KNOTS[j])
    return np.array([d(j) - d(19) for j in range(19)]).T * 50


def near(v, u):
    "visits with at least 12 pictures, at most the five nearest"
    V = [q for q in np.unique(v) if (v == q).sum() >= 12]
    return sorted(sorted(V, key=lambda q: abs(q - u))[:5])


def test(t, l, y, e, v, u, step=None, extra=None):
    """u: tested visit.  step: day (MJD) of a sudden change instead of a smooth one.
    extra: columns for a spectrum that is different in this visit but steady."""
    V = near(v, u); i = v == u; x = np.log(l / 3.9)
    a, b = t[i].min(), t[i].max()
    T = np.where(i, (t - a) / (b - a) - .5, 0)
    B = np.column_stack([np.where(v == q, x**p, 0) for p in range(3) for q in V] + [spectrum(x)] + ([extra] if extra is not None else []))
    time = [np.where(i & (t >= step), 1., 0.)] if step else [T, np.where(i, T**2 - 1/12, 0)]
    F = np.column_stack([B] + time); m = len(time)
    all0 = np.isin(v, V); ok = all0.copy(); n0 = ok.sum()
    solve = lambda M, k: np.linalg.lstsq((M / e[:, None])[k], (y / e)[k], rcond=1e-9)[0]
    for turn in range(4):                       # pictures more than 5 scatters off are left out, at most 1 in 10
        q = solve(F, ok); r = (y - F @ q) / e; s = max(1., 1.4826 * np.median(abs(r[ok])))
        new = all0 & (abs(r) < 5 * s)
        if new.sum() < .9 * n0: new = all0 & (abs(r) <= np.sort(abs(r[all0]))[math.ceil(.9 * n0) - 1])
        if (new == ok).all(): break
        ok = new
    r1 = ((y - F @ q) / e)[ok]; r0 = ((y - B @ solve(B, ok)) / e)[ok]
    s2 = max(1., r1 @ r1 / max(ok.sum() - F.shape[1], 5))
    j = i & ok; c = F[j][:, -m:] @ q[-m:]; o = np.argsort(t[j])
    return dict(gain=(r0 @ r0 - r1 @ r1) / s2, change=c[o][-1] - c[o][0], pictures=int(j.sum()))


def light(name):
    "object -> columns mjd, wavelength, light, error, detector, visit, neighbors"
    D = {}
    for r in csv.DictReader(open(name)):
        D.setdefault(r['object'], []).append([float(r[k] or -1) for k in ('mjd', 'wavelength_um', 'light_mjy', 'error_mjy', 'detector', 'visit', 'neighbors_mjy')])
    return {k: np.array(sorted(q)) for k, q in D.items()}


def long_light(A):
    A = A[(A[:, 1] >= 3.0) & (A[:, 1] <= 5.02) & (A[:, 4] > 3) & (A[:, 5] >= 0)]
    return A[:, 0], A[:, 1], np.log(A[:, 2]), np.hypot(A[:, 3] / A[:, 2], .02), A[:, 5].astype(int)


def percent(x):
    return 100 * (math.exp(x) - 1)


def common(D, me, u, others):
    "what the other quiet stars show together in each picture of `me`: middle of their leftovers against their own steady spectrum (nan: fewer than two)"
    L = []
    for s in others:
        t, l, y, e, v = long_light(D[s]); V = near(v, u); x = np.log(l / 3.9)
        B = np.column_stack([np.where(v == q, x**p, 0) for p in range(3) for q in V] + [spectrum(x)]); ok = np.isin(v, V)
        for turn in range(4):
            q = np.linalg.lstsq((B / e[:, None])[ok], (y / e)[ok], rcond=1e-9)[0]; r = y - B @ q; z = abs(r / e)
            ok = np.isin(v, V) & (z < max(5 * 1.4826 * np.median(z[ok]), 3))
        d = D[s][(D[s][:, 1] >= 3.0) & (D[s][:, 1] <= 5.02) & (D[s][:, 4] > 3) & (D[s][:, 5] >= 0)][:, 4]
        L.append({(round(a, 4), round(b, 1)): c for a, b, c in zip(t, d, r)})
    A = D[me]; A = A[(A[:, 1] >= 3.0) & (A[:, 1] <= 5.02) & (A[:, 4] > 3) & (A[:, 5] >= 0)]
    return np.array([np.median(q) if len(q) >= 2 else np.nan for k in [(round(a, 4), round(b, 1)) for a, b in zip(A[:, 0], A[:, 4])] for q in [[d[k] for d in L if k in d]]])


def without_common(D, me, u, others, extra_error=.02, **how):
    "the same test after the common part is taken off; it gets an error of its own (2 in 100)"
    c = common(D, me, u, others); t, l, y, e, v = long_light(D[me]); i = np.isfinite(c)
    return test(t[i], l[i], (y - c)[i], np.hypot(e, extra_error)[i], v[i], u, **how)
