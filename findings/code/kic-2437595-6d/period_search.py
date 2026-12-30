"""period_search.py <shortest period> <longest period> : searches the light curve from the images for repeating dips and, in the same way, for repeating brightenings (light upside down). Lengths tried: about 1.5, 2, 3.5 and 5 hours. Used for 0.8 to 4.9 and 4.9 to 30 days. Writes period_search_<shortest>.json."""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); lo, hi = float(sys.argv[1]), float(sys.argv[2])
D = np.concatenate([np.genfromtxt(os.path.join(HERE, 'light_curve_%d.csv' % k), delimiter=',', names=True) for k in (1, 2, 3, 4)]); t, y, q = D['bjd_tdb_minus_2454833'], D['relative_flux'], D['quarter']; T, V, W = [], [], []
for k in np.unique(q):      # slow changes removed with a running median of 1.5 days, single points held within 4 errors
    a, f = t[q == k], y[q == k]; g = f - np.array([np.median(f[np.searchsorted(a, x - .75):np.searchsorted(a, x + .75)]) for x in a]); s = 1.4826 * np.median(np.abs(g)); T.append(a); V.append(np.clip(g, -4 * s, 4 * s)); W.append(np.full(len(a), s**-2.))
T, V, W = map(np.concatenate, (T, V, W)); j = ((T - T[0]) / .0409).astype(int); w = np.bincount(j, W); i = w > 0; V = np.bincount(j, W * V)[i] / w[i]; T = np.bincount(j, W * (T - T[0]))[i] / w[i]; W = w[i]; WV = W * V      # steps of one hour
f, S = 1 / hi, []
while f < 1 / lo:
    p = 1 / f; n = int(p / .03); j = ((T * f) % 1 * n).astype(np.int32); A = np.cumsum(np.concatenate([[0], a := np.bincount(j, WV, n), a[:7]])); C = np.cumsum(np.concatenate([[0], c := np.bincount(j, W, n), c[:7]])); u = v = 0
    for d in (2, 3, 5, 7):
        if d <= n / 4: x = (A[d:n + d] - A[:n]) / np.sqrt(np.maximum(C[d:n + d] - C[:n], 1)); u = max(u, -x.min()); v = max(v, x.max())
    S.append((p, u, v)); f += .045 / 1470 * f
S = np.array(S); out = dict(periods_tried=len(S))
for name, col in (('dip', 1), ('brightening', 2)):
    keep = []
    for i in np.argsort(-S[:, col])[:4000]:
        if all(abs(S[i, 0] / x[1] - 1) > .002 for x in keep): keep.append((round(float(S[i, col]), 1), round(float(S[i, 0]), 4)))
        if len(keep) == 5: break
    out[name] = keep
json.dump(out, open(os.path.join(HERE, 'period_search_%s.json' % sys.argv[1]), 'w')); print(json.dumps(out))
