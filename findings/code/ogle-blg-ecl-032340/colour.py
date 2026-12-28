"""DECam: light left in the dip, the neighbour, r against z, and dip lengths of 2024-25. Reads decam_nights.csv (four separate measurements of the same public images). Needs numpy."""
import csv, numpy as np
from dip_lengths import phase, relative, dips
R = list(csv.DictReader(open('decam_nights.csv'))); rng = np.random.default_rng(3)
for prog in '1234':
    X = {}; print('== program', prog)
    for b in 'rz':
        q = [r for r in R if r['program'] == prog and r['band'] == b]
        t, f, n = (np.array([float(r[k]) for r in q]) for k in ('jd', 'star', 'neighbour'))
        g, _, _ = relative(t, f, np.zeros(len(t))); X[b] = dict(zip(np.floor(t).astype(int), zip(t, g))); p = phase(t); low = abs(p - .02) < .065; out = abs(p - .02) > .27
        print('  %s: %d nights; light left at mid-dip: median %.3f, nights from %.3f to %.3f (%d nights); neighbour: scatter %.1f%%, mid-dip minus outside %+.1f%%'
              % (b, len(t), np.median(g[low]), g[low].min(), g[low].max(), low.sum(), 100 * 1.4826 * np.median(abs(n / np.median(n) - 1)), 100 * (np.median(n[low]) / np.median(n[out]) - 1)))
    c = sorted(set(X['r']) & set(X['z'])); p = phase(np.array([X['z'][k][0] for k in c])); fr = np.array([X['r'][k][1] for k in c]); fz = np.array([X['z'][k][1] for k in c])
    for name, side in (('light going', (p < -.02) & (p > -.25)), ('light coming back', (p > .04) & (p < .32))):
        k = side & (fz > .2) & (fz < .85) & (fr > .02); a, z = -np.log(fr[k]), -np.log(fz[k]); B = [a[i].sum() / z[i].sum() for i in (rng.integers(0, k.sum(), k.sum()) for _ in range(1000))]
        print('  %-17s loss in r / loss in z (magnitudes): %.2f +- %.2f, %d nights' % (name, a.sum() / z.sum(), np.std(B), k.sum()))
    tz, gz = np.array(sorted(X['z'].values())).T
    for r in dips(tz, gz): print('  dip %d (%.2f) length in z %.1f d, gaps %.1f and %.1f d' % (r[0], r[1], r[6], r[3], r[5]))
