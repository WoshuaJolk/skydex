"""more tests of TIC 187312084 (13.47226 d): 1. three independent light versions of campaign 17 (the earlier effort's) and of the target's own light; 2. blind search of campaign 6 alone (1-34 d); 3. half and double period; 4. star's rotation"""
import os; [os.environ.setdefault(k, '1') for k in ('OMP_NUM_THREADS', 'MKL_NUM_THREADS', 'OPENBLAS_NUM_THREADS')]
import sys, glob, numpy as np; H = './'; sys.path[:0] = [H + 'faint', H]; import phot
P, T0 = 13.472264, 3379.32219; G = 'data/grids_extra/3613987041375567232_'; R = 'data/earlier/'
def grid(n):
    with np.load(G + n + '.npz') as z: return [(float(z[f'm{i}'][0]), float(z[f'm{i}'][1]), float(z[f'm{i}'][2]), z[f'x{i}'].astype(float)) for i in range(4)]
A, B = grid('06_212604839'), grid('17_212604839')
for nm, M in (('campaign 6 alone', A), ('campaign 17 alone', B)): print(nm, 'blind search 1-34 d, two strongest (S, P, t0, h, rest, dips, chi2, ppm):', phot.two(M), '| clean:', [phot.clean(x) for x in phot.two(M)], '| upside down:', phot.two(phot.turn(M))[0][:2])
s = [phot.two(phot.scr(A, 100 + j))[0] for j in range(60)]; print('campaign 6 scrambled 60 times: strongest signals', sorted([round(x[0], 1) for x in s], reverse=True)[:6])
def S(M, p, t0): q = phot.dips(M, p, t0, M[2][0]); return q[1].sum(), q[2].sum(), len(q[0])
for nm, p, t0 in (('at 13.472 d', P, T0), ('half-way between the dips', P, T0 + P / 2), ('6.736 d', P / 2, T0), ('4.491 d', P / 3, T0)): a, b = S(A, p, t0), S(B, p, t0); n, e = a[0] + b[0], a[1] + b[1]; print(nm, f'S {n / np.sqrt(e):.1f}, {1e6 * n / e:.0f} +- {1e6 / np.sqrt(e):.0f} ppm')
V = {}
for m in ('multi', 'multi_ev'):
    for f in glob.glob(R + f'bystander/single/data/k2/{m}/17/block_*.npz'):
        with np.load(f) as z:
            for k in z.files:
                if k.split('_')[0] == '91700042': V[m] = z[k]
for m, v in V.items():
    t, y = v[0], v[1]; g = np.isfinite(t) & np.isfinite(y); t, y = t[g], y[g]; r = []
    for k in range(-2, 3):
        c = T0 + k * P; i = abs(t - c) < .045; o = (abs(t - c) > .075) & (abs(t - c) < .8)
        if i.sum() >= 2 and o.sum() > 15: q = np.polyfit(t[o] - c, y[o], 1); r.append((k, round(1e6 * float(np.mean(np.polyval(q, t[i] - c) - y[i]))), round(1e6 * float(np.std(y[o] - np.polyval(q, t[o] - c)) / np.sqrt(i.sum())))))
    print(m, 'campaign 17 dips (number, ppm, +-):', r)
