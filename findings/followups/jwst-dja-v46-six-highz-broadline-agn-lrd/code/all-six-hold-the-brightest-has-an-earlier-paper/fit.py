"""fit.py : fits the lines in spectra.csv and writes results.csv and chart.csv. Needs numpy and scipy, takes a few seconds.

One shape for all: a straight background, bell curves (Gaussians) for the narrow lines, which share one width and one shift, and one more,
wide bell curve for hydrogen (1,000 to 9,000 km/s, up to 1,500 km/s to either side). Widths are full widths at half maximum with the
instrument's own share taken out. "better by" says how much chi-squared falls when the wide curve is added; we called a line wide from 25 on.
All errors are widened where the shape doesn't fit well (chi-squared per point above 1), and hold for this shape only.
Light is in 1e-18 erg per second and square centimeter, as observed.

The instrument: Webb's handbook gives a sharpness of 1000 (medium gratings) and 2700 (high ones) at the middle of each. A small source fills only
a part of the slit, so its lines come out sharper: we take 1.6 times that. With the plain values the narrow lines were narrower than the
instrument allows. H-beta of GDN-SPURS-9214-2004 in G235M lies at 3.75 micrometers, beyond that grating's usual end near 3.2, in the part that
version 4 of the archive adds. The archive warns that light of other orders can disturb the strength there."""
import csv, os
import numpy as np
from scipy.optimize import least_squares, nnls
HERE = os.path.dirname(os.path.abspath(__file__)); C = 299792.458
HA, N1, N2, HB, O1, O2 = 6564.6, 6549.9, 6585.3, 4862.7, 4960.3, 5008.2        # wavelengths at rest in vacuum, angstroms
ALPHA = [(6380, 6750), [HA, N1, N2], [[(0, 1)], [(1, 1 / 3), (2, 1)]]]         # piece, lines, groups with fixed ratios inside
BETA = [(4780, 4935), [HB], [[(0, 1)]]]
OXYGEN = [(4920, 5080), [O2, O1], [[(0, 1), (1, 1 / 2.98)]]]

objects = list(csv.DictReader(open(os.path.join(HERE, 'objects.csv')))); S = {}
for r in csv.DictReader(open(os.path.join(HERE, 'spectra.csv'))): S.setdefault(r['file'], []).append([float(r[k]) for k in ('micrometers', 'microjansky', 'error')])
S = {k: np.array(v).T for k, v in S.items()}

def piece(o, low, high):
    "wavelength at rest, light and error per angstrom at rest"
    um, f, e = S[o['file']]; z = float(o['redshift']); w = um * 1e4; k = (w > low * (1 + z)) & (w < high * (1 + z)); u = 2.998e7 / w[k] ** 2 * (1 + z)
    return w[k] / (1 + z), f[k] * u, e[k] * u
def sharpness(o, rest):
    n = o['file']; middle = 1.45 if '_g140' in n else 2.42 if '_g235' in n else 4.07
    return 1.6 * (2700 if 'h-f' in n else 1000) * rest * 1e-4 * (1 + float(o['redshift'])) / middle
def bell(w, line, shift, width, R):
    s = np.hypot(line * width / C, line / R) / 2.355; return np.exp(-(w - line * (1 + shift / C)) ** 2 / 2 / s ** 2) / s / np.sqrt(2 * np.pi)
def background(w): return [np.ones(len(w)), (w - w.mean()) / np.ptp(w)]
def narrow(w, lines, groups, R, shift, width): return [sum(a * bell(w, lines[i], shift, width, R) for i, a in g) for g in groups]

def run(w, f, e, shape, starts, low, high, scale):
    "best fit of a shape; strengths of its curves come from linear algebra at each step"
    def solve(p): M = np.array(shape(p)).T; return M, np.linalg.lstsq(M / e[:, None], f / e, rcond=None)[0]
    def miss(p): M, c = solve(p); return (f - M @ c) / e
    q = min((least_squares(miss, p, bounds=(low, high), x_scale=scale) for p in starts), key=lambda q: q.cost)
    M, c = solve(q.x); chi = 2 * q.cost; bad = max(chi / max(len(w) - len(q.x) - M.shape[1], 1), 1)
    error = lambda A: np.sqrt(np.diag(np.linalg.pinv(A.T @ A)) * bad)
    return dict(p=q.x, pe=error(q.jac), c=c, ce=error(M / e[:, None]), chi=chi, n=len(w), bad=bad)
def two(w, f, e, R, lines, groups):
    "narrow curves alone, then with a wide one on the first line"
    a = run(w, f, e, lambda p: narrow(w, lines, groups, R, *p) + background(w), [[0, s] for s in (120, 300, 900)], [-600, 20], [600, 8000], [100, 100])
    b = run(w, f, e, lambda p: narrow(w, lines, groups, R, p[0], p[1]) + [bell(w, lines[0], p[3], p[2], R)] + background(w),
            [[0, min(s, 600), v, 0] for s in (120, 300, 900) for v in (1500, 3500)], [-600, 20, 1000, -1500], [600, 700, 9000, 1500], [100, 100, 1000, 300])
    return b, (a['chi'] - b['chi']) / b['bad']
def same_wide(w, f, e, R, lines, groups, alpha):
    "strength of a wide curve that has H-alpha's width and shift"
    return run(w, f, e, lambda p: narrow(w, lines, groups, R, *p) + [bell(w, lines[0], alpha['p'][3], alpha['p'][2], R)] + background(w),
               [[0, max(alpha['p'][1], 60)]], [-500, 20], [500, 900], [100, 100])
def wide_nitrogen(w, f, e, R):
    "rival: nitrogen may be wide, too (no strength below zero). Gives chi-squared and the wide strengths of H-alpha and nitrogen"
    def solve(p):
        M = [bell(w, HA, p[0], p[1], R), bell(w, N1, p[0], p[1], R) / 3 + bell(w, N2, p[0], p[1], R), bell(w, HA, p[3], p[2], R), bell(w, N1, p[3], p[2], R) / 3 + bell(w, N2, p[3], p[2], R)]
        b = background(w); M = np.array(M + b + [-x for x in b]).T; return M, nnls(M / e[:, None], f / e)[0]
    def miss(p): M, c = solve(p); return (f - M @ c) / e
    q = min((least_squares(miss, [0, 250, v, 0], bounds=([-600, 20, 400, -1500], [600, 700, 9000, 1500]), x_scale=[100, 100, 1000, 300]) for v in (700, 1500, 3000)), key=lambda q: q.cost)
    return 2 * q.cost, solve(q.x)[1][2:4]

out = []
def note(o, what, value, error=''): out.append((o['object'], o['kind'], what, '%.4g' % value, '' if error == '' else '%.3g' % error))
A = {}
for o in objects:
    if o['kind'] in ('coarse', 'second'): continue
    w, f, e = piece(o, *ALPHA[0]); R = sharpness(o, HA); b, better = two(w, f, e, R, *ALPHA[1:]); A[o['object']] = b
    note(o, 'alpha: wide width', b['p'][2], b['pe'][2]); note(o, 'alpha: better by', better); note(o, 'alpha: chi2 per point', b['chi'] / b['n'])
    note(o, 'alpha: narrow light', b['c'][0], b['ce'][0]); note(o, 'alpha: nitrogen light', b['c'][1], b['ce'][1]); note(o, 'alpha: wide light', b['c'][2], b['ce'][2])
    if o['kind'] == 'six':
        chi, (ha, n) = wide_nitrogen(w, f, e, R); note(o, 'rival: better by', (b['chi'] - chi) / b['bad']); note(o, 'rival: wide alpha', ha); note(o, 'rival: wide nitrogen', n)
for o in objects:
    if o['kind'] not in ('six', 'second'): continue
    a = A[o['object']]
    for name, (span, lines, groups) in (('beta', BETA), ('oxygen', OXYGEN)):
        w, f, e = piece(o, *span)
        if len(w) < 20 or np.ptp(w) < .8 * (span[1] - span[0]): continue        # line not covered
        b = same_wide(w, f, e, sharpness(o, sum(span) / 2), lines, groups, a)
        note(o, name + ': wide light at alpha\'s width', b['c'][1], b['ce'][1]); note(o, name + ': narrow light', b['c'][0], b['ce'][0]); note(o, name + ': wide light over wide alpha', b['c'][1] / a['c'][2], b['ce'][1] / a['c'][2])
        if name == 'beta' and '9214' in o['object']:
            b, better = two(w, f, e, sharpness(o, 4862), lines, groups); note(o, 'beta alone: wide width', b['p'][2], b['pe'][2]); note(o, 'beta alone: wide light', b['c'][1], b['ce'][1]); note(o, 'beta alone: better by', better)

# H-alpha over H-beta without a shape: the light between 900 and 2,300 km/s on both sides of each line, above a straight line through both ends
o = objects[0]
def wings(line, low, high, a, b):
    w, f, e = piece(o, low, high); v = (w / line - 1) * C; k = (abs(v) > a) & (abs(v) < b); q = np.polyfit(v[k], f[k], 1, w=1 / e[k])
    m = max(1, np.std((f[k] - np.polyval(q, v[k])) / e[k])); s = (abs(v) > 900) & (abs(v) < 2300); d = np.gradient(w)
    return ((f - np.polyval(q, v)) * d)[s].sum(), m * np.sqrt(((e * d)[s] ** 2).sum())
a, b = wings(HA, 6380, 6750, 4500, 7000), wings(HB, 4780, 5080, 3500, 4800); note(o, 'wings: alpha over beta', a[0] / b[0], a[0] / b[0] * np.hypot(a[1] / a[0], b[1] / b[0]))

# the coarse spectrum: one bell curve, widths as observed; the instrument's sharpness there is 170 in the handbook, times 1.6
o = next(o for o in objects if o['kind'] == 'coarse'); w, f, e = piece(o, 6200, 6950)
b = run(w, f, e, lambda p: [bell(w, HA, p[0], p[1], 1e9)] + background(w), [[0, 2000]], [-1500, 300], [1500, 9000], [100, 1000])
note(o, 'alpha: width as observed', b['p'][1], b['pe'][1]); note(o, 'alpha: width of the instrument', C / 170 / 1.6); note(o, 'alpha: light', b['c'][0], b['ce'][0]); note(o, 'alpha: chi2 per point', b['chi'] / b['n'])
with open(os.path.join(HERE, 'results.csv'), 'w', newline='') as h: x = csv.writer(h, lineterminator='\n'); x.writerow(('object', 'spectrum', 'quantity', 'value', 'error')); x.writerows(out)
print(len(out), 'numbers in results.csv')

# the chart: H-beta of the brightest one in both gratings and its oxygen line, without the background, in steps of 300 km/s; oxygen is divided so that its
# narrow part is as strong as H-beta's, and left out below -1,650 km/s, where the second oxygen line begins
G, table = [o for o in objects if '9214-2004' in o['object']], []
def profile(o, name, line, edge, span, lines, groups, divide=False):
    w, f, e = piece(o, *span); b = same_wide(w, f, e, sharpness(o, sum(span) / 2), lines, groups, A[o['object']]); y = f - np.array(background(w)).T @ b['c'][2:]
    k = 1.0
    if divide: k = b['c'][0] / float(next(r[3] for r in out if r[0] == o['object'] and r[1] == o['kind'] and r[2] == 'beta: narrow light'))
    v = (w / line - 1) * C
    for m in range(edge, 4501, 300):
        s = abs(v - m) <= 150
        if s.any(): table.append((m, '%.4f' % (y[s].mean() / k), '%.4f' % (np.sqrt((e[s] ** 2).sum() * b['bad']) / s.sum() / k), name))
profile(G[0], 'H-beta, G395M', HB, -4500, *BETA); profile(G[1], 'H-beta, G235M', HB, -4500, *BETA); profile(G[0], 'Oxygen, G395M, scaled', O2, -1500, *OXYGEN, divide=True)
with open(os.path.join(HERE, 'chart.csv'), 'w', newline='') as h: x = csv.writer(h, lineterminator='\n'); x.writerow(('speed_kms', 'light', 'error', 'line')); x.writerows(table)
print(len(table), 'points in chart.csv')
