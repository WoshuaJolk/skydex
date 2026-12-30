"""Does a signal of one campaign return in another?   second_test.py GAIA CAMPA TARGETA CAMPB TARGETB P T0 [HALFRANGE_P] [NSCR]
Rule (SUMMARY.md section 4): all (P, T0) within delta chi2 9 of the best in A; strongest S of B alone for these; chance = the same with B scrambled."""
import sys, numpy as np; H = './'; sys.path[:0] = [H + 'faint', H]; import phot
G = 'data/grids_extra/'; gaia, ca, ta, cb, tb = sys.argv[1], int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), sys.argv[5]; P0, T0 = float(sys.argv[6]), float(sys.argv[7]); dP = float(sys.argv[8]) if len(sys.argv) > 8 else .3; NS = int(sys.argv[9]) if len(sys.argv) > 9 else 1000
def grid(c, t):
    with np.load(G + f'{gaia}_{c:02d}_{t}.npz') as z: return [(float(z[f'm{i}'][0]), float(z[f'm{i}'][1]), float(z[f'm{i}'][2]), z[f'x{i}'].astype(float)) for i in range(4)]
def fold(m, P, T):
    """sum n, sum e, number of watched dips for arrays P, T (same shape)"""
    d, st, lo, X = m; hi = lo + st * (X.shape[1] - 1); k0, k1 = int(np.floor((lo - T.max()) / P.min() - 1)) if lo < T.min() else int(np.floor((lo - T.max()) / P.max() - 1)), int(np.ceil((hi - T.min()) / P.min() + 1)); n = np.zeros(P.shape); e = np.zeros(P.shape); w = np.zeros(P.shape, int)
    for k in range(k0, k1 + 1):
        i = np.rint((T + k * P - lo) / st).astype(int); g = (i >= 0) & (i < X.shape[1]); i = np.clip(i, 0, X.shape[1] - 1); n += np.where(g, X[0, i], 0); e += np.where(g, X[1, i], 0); w += g & (X[1, i] > 0)
    return n, e, w
A, B = grid(ca, ta), grid(cb, tb); best = None; p = np.arange(P0 - dP, P0 + dP, .002); t = np.arange(T0 - .25, T0 + .25, .01); PP, TT = np.meshgrid(p, t, indexing='ij')
for i, m in enumerate(A):
    n, e, w = fold(m, PP, TT); S = np.where(e > 0, n / np.sqrt(np.maximum(e, 1e-9)), 0); j = np.unravel_index(np.argmax(S), S.shape)
    if best is None or S[j] > best[0]: best = (S[j], i, j, n[j] / e[j], 1 / np.sqrt(e[j]), w[j], S)
s, i, j, dep, err, w, S = best; ok = (S > 0) & (S ** 2 >= s ** 2 - 9); print(f'campaign {ca}: S {s:.2f}, P {PP[j]:.3f} ({PP[ok].min():.3f}-{PP[ok].max():.3f}), T0 {TT[j]:.3f}, {24 * A[i][0]:.1f} h, {1e6 * dep:.0f} +- {1e6 * err:.0f} ppm, {w} watched dips')
P, T = PP[ok], TT[ok]; mb = B[i]
def top(m):
    n, e, w = fold(m, P, T); S = np.where(e > 0, n / np.sqrt(np.maximum(e, 1e-9)), 0); k = int(np.argmax(S)); return S[k], k, n, e, w
x, k, n, e, w = top(mb); D, E = n / np.maximum(e, 1e-9), 1 / np.sqrt(np.maximum(e, 1e-9)); tt, nn, ee = phot.dips([mb], P[k], T[k], mb[0]); print(f'campaign {cb}: strongest S in the allowed window {x:.2f} at P {P[k]:.4f}, T0 {T[k]:.3f}; depth {1e6 * D[k]:.0f} +- {1e6 * E[k]:.0f} ppm; watched dips {w[k]}; expected S for the same depth {dep / E[k]:.1f}; difference of depth {(D[k] - dep) / np.hypot(E[k], err):.1f} sigma'); print('   single dips (day, ppm, +-):', [(round(a, 2), int(1e6 * b / c), int(1e6 / np.sqrt(c))) for a, b, c in zip(tt, nn, ee)])
z = (w >= 2) & (e > 0); print(f'   allowed places with two or more watched dips: {z.sum()} of {len(z)}; of these less than half the depth at 3 sigma: {((.5 * dep - D[z]) / E[z] > 3).mean() if z.any() else float("nan"):.3f}')
q = np.array([top(phot.scr([mb], 1000 + r)[0])[0] for r in range(NS)]); u = np.array([top(phot.scr([(mb[0], mb[1], mb[2], np.stack([-mb[3][0], mb[3][1]]))], 5000 + r)[0])[0] for r in range(NS // 4)]); print(f'   chance: {(q >= x).mean():.4f} of {NS} scrambles as strong (99% point {np.quantile(q, .99):.2f}, strongest {q.max():.2f}); of upside-down scrambles {(u >= x).mean():.4f}')
