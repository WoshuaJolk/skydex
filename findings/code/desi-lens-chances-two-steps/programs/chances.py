"""Rebuilds the listed chances, works out the repaired ones and the steps between. About two minutes.

Writes the last three columns of data/candidates.csv and data/totals.txt.
"""
import csv
import numpy as np
from scipy.ndimage import gaussian_filter
from scipy.stats import spearmanr
from lens import *

rows, c = candidates()
n = len(rows)
P, ring, S = c['chance_listed'], c['ring_arcsec'], c['line_strength']
curve = schechter(*drake(c['z_far']))
log = open(DATA / 'totals.txt', 'w')


def say(*a):
    print(*a, flush=True)
    print(*a, file=log)


# --- the reading that fits the list: a square picture without a fiber -----------------------------------------
STEPS = np.linspace(0, 3, 100)
PIXELS, SIZE, BLUR = 61, 0.05, 1.1            # 61 x 0.05 = 3.05 arcseconds. Found by trying, see README and scan.py
g = (np.arange(PIXELS) - (PIXELS - 1) / 2) * SIZE
X, Y = np.meshgrid(g, g)
R = np.hypot(X, Y) + 1e-9
bright = disk()


def square(ring):
    """Share of the far galaxy's total light in the square picture, for each of the 100 offsets"""
    x, y = X - ring * X / R, Y - ring * Y / R
    im = bright(np.sqrt((x[None] - STEPS[:, None, None])**2 + y[None]**2))
    s = BLUR / 2.354820 / SIZE
    return gaussian_filter(im, (0, s, s), mode='nearest', truncate=5).sum((1, 2)) * SIZE**2


def summed(i, f, extra):
    w = np.log(np.maximum(STEPS, 1e-300)) - extra * np.log(np.maximum(f, 1e-290)) + curve(S[i] / np.maximum(f, 1e-290), i)
    w = np.exp(w - w.max())
    w[0] = 0
    return w[STEPS < ring[i]].sum() / w.sum()


bare = square(0.0)
picture = [square(r) for r in ring]
box = {}
for ratio in (True, False):
    for extra in (1, 0):
        box[ratio, extra] = np.array([summed(i, picture[i] / (bare if ratio else 1.0), extra) for i in range(n)])
again = box[True, 1]
d = again - P
q = np.percentile(d, [16, 50, 84])
say('LISTED: sum %.1f, above 0.9: %d' % (P.sum(), (P > 0.9).sum()))
say('REBUILT (square picture 3.05 arcsec, last row repeated in the blur, no fiber, light with lens / light without at the same offset, extra 1/f):')
say('  correlation %.4f  median difference %+.4f  half of the 16-84%% range %.4f' % (np.corrcoef(again, P)[0, 1], q[1], (q[2] - q[0]) / 2))
say('  within 0.01: %.1f%%  within 0.05: %.1f%%  sum %.0f  above 0.9: %d' % (100 * np.mean(abs(d) < 0.01), 100 * np.mean(abs(d) < 0.05), again.sum(), (again > 0.9).sum()))

# --- the same with a real fiber ------------------------------------------------------------------------------------
spr, catch = spread(), fiber()
bare = light(0.0, catch, spr)
F = [light(r, catch, spr) for r in ring]
fib = {}
for ratio in (True, False):
    for extra in (1, 0):
        fib[ratio, extra] = np.array([chance(ring[i], F[i] / (bare if ratio else 1.0), S[i], curve, i, extra) for i in range(n)])
# DESI scales its spectra to the total light of a point source: light really in the fiber = S * catch[0]
best = np.array([chance(ring[i], F[i], S[i] * catch[0], curve, i) for i in range(n)])
say('\nSUMS OF THE CHANCES of all 4,110 candidates. They say what a formula gives, not how many lenses are real.')
say('     sum     aperture        f                      extra 1/f')
for name, k in (('square 3.05', box), ('fiber 1.5', fib)):
    for ratio in (True, False):
        for extra in (1, 0):
            say('  %6.0f     %-14s  %-22s %s' % (k[ratio, extra].sum(), name, 'ratio at same offset' if ratio else 'share of total light', 'yes' if extra else 'no'))
say('  %6.0f     %-14s  %-22s %s' % (best.sum(), 'fiber 1.5', 'share of total light', 'no, line strength corrected: REPAIRED'))
say('With fiber, ratio and extra 1/f: correlation with the list %.2f, moved by more than 0.1: %d' % (np.corrcoef(fib[True, 1], P)[0, 1], (abs(fib[True, 1] - P) > 0.1).sum()))
say('Repaired against listed: moved by more than 0.1: %d; from below to above 0.5: %d; the other way: %d' % ((abs(best - P) > 0.1).sum(), ((P < 0.5) & (best > 0.5)).sum(), ((P > 0.5) & (best < 0.5)).sum()))
once = ~c['repeat']
say('Rank correlation of listed and repaired: %.3f; from the chances rounded to four digits, as in candidates.csv: %.3f' % (spearmanr(P, best)[0], spearmanr(P, np.round(best, 4))[0]))
say('Each galaxy once (%d): listed %.0f, repaired %.0f' % (once.sum(), P[once].sum(), best[once].sum()))
old = schechter(*hogg(c['z_far']))
older = np.array([chance(ring[i], F[i], S[i] * catch[0], old, i) for i in range(n)])
say('Repaired, with the older curve of Bolton 2004: %.0f' % older.sum())
say('\nring, arcsec    candidates  listed  repaired  repaired with the older curve')
for a, b in ((0, 0.3), (0.3, 0.5), (0.5, 0.75), (0.75, 1), (1, 1.5), (1.5, 5)):
    m = (ring >= a) & (ring < b)
    say('%.2f to %.2f  %8d     %.2f    %.2f      %.2f' % (a, b, m.sum(), P[m].mean(), best[m].mean(), older[m].mean()))
m = (ring >= 0.3) & (ring < 0.75)
say('0.30 to 0.75  %8d     %.2f    %.2f      %.2f' % (m.sum(), P[m].mean(), best[m].mean(), older[m].mean()))

# --- write -----------------------------------------------------------------------------------------------------------
keep = ['row', 'name', 'desi_target_id', 'survey', 'repeat', 'z_near', 'z_far', 'speed_km_s', 'line_strength', 'ring_arcsec', 'chance_listed']
with open(DATA / 'candidates.csv', 'w', newline='') as f:
    w = csv.writer(f, lineterminator='\n')
    w.writerow(keep + ['chance_rebuilt', 'chance_repaired', 'chance_repaired_older_curve'])
    for i, r in enumerate(rows):
        w.writerow([r[k] for k in keep] + ['%.4f' % x[i] for x in (again, best, older)])
