"""Every number on the page, from the tables in this folder. Needs numpy and scipy; a few seconds.
A star "changes" when the strength of its own line pattern differs between single exposures of the same spectrum file with a chance below 1 in 1,000."""
import csv, os
import numpy as np
from scipy.stats import chi2, norm
H = os.path.dirname(os.path.abspath(__file__)) + '/'; read = lambda n: list(csv.DictReader(open(H + n)))
FLOOR = {'SDSS': .007, 'BOSS': .004}; CUT = 1e-3       # floor: repeatability of ordinary hydrogen white dwarfs with each spectrograph

# magnetic stars: straight from the single exposures
E = {}
for r in read('exposures.csv'): E.setdefault(r['star'], {}).setdefault(r['spectrum'], []).append(r)
def scatter(d, e): w = 1 / e ** 2; return (((d - (d * w).sum() / w.sum()) ** 2) * w).sum(), len(d) - 1
P, N = {}, {}
for s, files in E.items():
    a = np.zeros(2); b = np.zeros(2)
    for q in files.values():
        d = np.array([float(r['change']) for r in q]); e = np.hypot([float(r['change_error']) for r in q], FLOOR[q[0]['spectrograph']]); a += scatter(d, e)
        night = np.floor(np.array([float(r['mjd_tai_middle']) for r in q]) + .3)
        for n in np.unique(night):
            if (night == n).sum() > 1: b += scatter(d[night == n], e[night == n])
    P[s] = chi2.sf(*a); N[s] = chi2.sf(*b) if b[1] else 1
M = {r['star']: r for r in read('magnetic_stars.csv')}; assert set(M) == set(P)
yes = [s for s in P if P[s] < CUT]; assert set(yes) == {s for s in M if M[s]['changes'] == '1'}
n, k = len(P), len(yes); z = 1.96; c = (k / n + z * z / 2 / n) / (1 + z * z / n); h = z * np.sqrt(k / n * (1 - k / n) / n + z * z / 4 / n ** 2) / (1 + z * z / n)
print('magnetic: %d of %d change = %.1f%% (95%% range %.0f to %.0f%%)' % (k, n, 100 * k / n, 100 * (c - h), 100 * (c + h)))
print('already within single nights: %d, all among the %d: %s' % (sum(p < CUT for p in N.values()), k, all(P[s] < CUT for s in N if N[s] < CUT)))
print('stricter line, 1 in 100,000: %d' % sum(p < 1e-5 for p in P.values()))
ear = [M[s]['earlier_report'] for s in yes]; print('of the %d: line change already reported %d, only a period or a suspicion reported %d, no earlier report found %d' % (k, sum('line change' in x for x in ear), sum(bool(x) and 'line change' not in x for x in ear), sum(not x for x in ear)))

# all other white dwarfs
O = read('other_stars_1.csv') + read('other_stars_2.csv'); po = chi2.sf([float(r['chi2']) for r in O], [int(r['dof']) for r in O]); vo = po < CUT
print('other white dwarfs: %d of %d change = %.2f%%; stricter line %d' % (vo.sum(), len(O), 100 * vo.mean(), (po < 1e-5).sum()))
A = [M[s] for s in P]; va = np.array([P[s] < CUT for s in P])
cell = lambda R: np.digitize([float(r['sn']) for r in R], [14.5, 19.5, 29.5]) * 100 + np.digitize([float(r['exposures']) for r in R], [3.5, 5.5, 8.5]) * 10 + np.array([int(r['spectrographs']) for r in R])
def expected(ca, co): return sum((ca == u).sum() * vo[co == u].mean() for u in np.unique(ca))
print('expected among the magnetic stars at the rate of the others, equal signal-to-noise, number of exposures and spectrograph: %.1f' % expected(cell(A), cell(O)))
xa, xo = (np.array([float(r['contrast']) for r in R]) for R in (A, O)); ed = np.quantile(xa, [.2, .4, .6, .8]); print('same, for equal strength of the line pattern: %.1f' % expected(np.digitize(xa, ed), np.digitize(xo, ed)))

# steady stand-ins: neighbours' exposures carrying the magnetic star's own lines
S = {}
for r in read('stand_ins.csv'): S.setdefault(r['star'], []).append(chi2.sf(float(r['chi2']), int(r['dof'])) < CUT)
f = np.mean([np.mean(v) for v in S.values()]); print('steady stand-ins: %d for %d stars, %d flagged; mean share per star %.1f%%, that is %.0f of %d stars by chance' % (sum(map(len, S.values())), len(S), sum(map(sum, S.values())), 100 * f, f * n, n))
