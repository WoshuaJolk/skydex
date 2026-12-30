"""do the dips follow the thruster firings?  time from each dip's middle to the firing before and after; and the same clock at all other phases, with and against the dip"""
import sys, numpy as np; H = './'; sys.path[:0] = [H + 'faint', H]; import phot
P, T0 = 13.472264, 3379.32219; C = 'data/cubes/extra/3613987041375567232_'; G = 'data/grids_extra/3613987041375567232_'; ph = []
for c, r in ((6, range(-73, -67)), (17, range(-2, 3))):
    with np.load(C + f'{c:02d}_212604839.npz') as z: t, q = z['t'], z['q'].astype(np.int64)
    good = np.isfinite(t) & (t > 0); f = t[good & ((q >> 20 & 1) == 1)]; f = f[np.r_[True, np.diff(f) > .05]]; f = np.r_[t[good][0], f, t[good][-1]]; print(f'C{c}: {len(f)} firings, middle distance {np.median(np.diff(f)):.4f} d')
    for k in r: m = T0 + k * P; a, b = f[f < m].max(), f[f > m].min(); ph.append((m - a) / (b - a)); print(f'   dip {k} at {m:.3f}: firing {24 * (m - a):.1f} h before and {24 * (b - m):.1f} h after')
print('place of the dips between two firings (0-1):', np.round(sorted(ph), 2))
def grid(n):
    with np.load(G + n + '.npz') as z: return [(float(z[f'm{i}'][0]), float(z[f'm{i}'][1]), float(z[f'm{i}'][2]), z[f'x{i}'].astype(float)) for i in range(4)]
A, B = grid('06_212604839'), grid('17_212604839')
for p in (P, 55 * .24517):
    s = []
    for x in np.arange(0, 1, .004): q, u = phot.dips(A, p, T0 + x * p, A[2][0]), phot.dips(B, p, T0 + x * p, B[2][0]); n, e = q[1].sum() + u[1].sum(), q[2].sum() + u[2].sum(); s.append(n / np.sqrt(e))
    s = np.array(s); w = np.r_[np.arange(5, 246)]; print(f'clock {p:.4f} d, 250 phases: on the dip {s[0]:.1f}; elsewhere strongest {s[w].max():.1f}, strongest upside down {-s[w].min():.1f}, scatter {s[w].std():.2f}')
