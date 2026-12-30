"""Does the way of comparing make a difference by itself? One-beat stars against one-beat stars, with the page's own method (one to three minutes).
Run: python null_test.py, or python null_test.py 20 to let each of the 20 nearest take the place.

compare.py sets each two-beat star against its 80 nearest one-beat stars; these differ from it a little in period, colour, swing, dust and brightness.
Here a one-beat star takes the place of the two-beat star (each of the 5 nearest, in turn) and its 80 comparison stars are chosen so that they differ from it
by the same amounts. The answer should be zero, for the stars with the closest matches and for the others.
Errors: every result is a weighted sum of the leads of one-beat stars. Its error comes from how far each of them lies from its own neighbours, and a star that is used many times counts as one."""
import sys, numpy as np, pandas as pd
from compare import place, show, mean, expected, FLOOR, K
STANDINS = int(sys.argv[1]) if len(sys.argv) > 1 else 5
O = pd.concat([pd.read_csv('ordinary_stars_1.csv'), pd.read_csv('ordinary_stars_2.csv')], ignore_index=True); T = pd.read_csv('two_beat_stars.csv'); T = T[T.used == 1].reset_index(drop=True)
X, D, Y, W = place(O), place(T), O.lead_deg.to_numpy(), 1 / (O.lead_err.to_numpy()**2 + FLOOR**2)
L, E, ratio, off = T.lead_deg.to_numpy(), T.lead_err.to_numpy(), (T.size2_mag / T.size_mag).to_numpy(), Y - expected(O, O)

def parts(x, i):
    """how much each comparison star i counts in the straight-line fit of compare.py at the place x"""
    q = ((X[i] - x)**2).sum(1); w = W[i] * (1 - (q / q.max())**1.5).clip(0)**3 + 1e-9; A = np.column_stack([np.ones(len(i)), X[i] - x])
    return np.linalg.solve((A * w[:, None]).T @ A + np.diag([0] + [.3 * w.sum()] * 5), (A * w[:, None]).T)[0]
def moved(x, V, ban=None):
    """the one-beat stars nearest to x + each difference in V, none used twice, never the star itself"""
    M = X - x; Q = (M**2).sum(1) - 2 * V @ M.T; out = []       # squared distance, but for a constant in each row
    if ban is not None: Q[:, ban] = np.inf
    for n in range(len(V)): out.append(int(Q[n].argmin())); Q[n + 1:, out[-1]] = np.inf
    return np.array(out)

V, far, less = [], [], []                          # differences to the 80 nearest, distance of the 8th nearest, shortfall
for x, l in zip(D, L): q = ((X - x)**2).sum(1); i = np.argsort(q)[:K]; V.append(X[i] - x); far.append(np.sqrt(q[i[7]])); less.append(l - parts(x, i) @ Y[i])
far, less = np.array(far), np.array(less); close = far < 1
assert abs(less - (T.lead_deg - expected(T, O))).max() < 1e-6      # the same numbers as compare.py
total, weight = np.zeros((len(D), len(X))), np.zeros(len(D))
for n, x in enumerate(D):
    for s in np.argsort(((X - x)**2).sum(1))[:STANDINS]: i = moved(X[s], V[n], s); total[n, s] += W[s]; total[n, i] -= W[s] * parts(X[s], i); weight[n] += W[s]
def null(k): c = total[k].sum(0) / weight[k].sum(); return c @ Y, np.sqrt(((c * off)**2).sum()), c
print(f'{"":44s} two-beat stars          one-beat stars in their place')
groups = [('all', far > 0), ('closest matches (8th nearest within 1)', close), ('  the closest of these (within 0.75)', far < .75), ('all others', ~close), ('loosest matches (beyond 1.5)', far >= 1.5), ('second beat at least 0.45 of the main one', ratio >= .45), ('second beat below 0.2 of the main one', ratio < .2)]
for n, k in groups: a, b = show(less[k], E[k]), null(k); print(f'{n:44s} {a[0]:+.2f} +- {a[1]:.2f} ({a[2]:3d})   {b[0]:+.2f} +- {b[1]:.2f}')
c = null(~close)[2] - null(close)[2]; print(f'one-beat stars, all others minus closest matches: {c @ Y:+.2f} +- {np.sqrt(((c * off)**2).sum()):.2f}')
if STANDINS != 5: sys.exit()
rng = np.random.default_rng(5); k = np.flatnonzero(close); o = np.flatnonzero(~close); v = []
for n in k: v.append(np.mean([L[n] - parts(D[n], i) @ Y[i] for i in (moved(D[n], V[rng.choice(o)]) for _ in range(4))]))
a = show(v, E[k]); print(f'\nclosest matches made as loose as the others: {a[0]:+.2f} +- {a[1]:.2f}')
