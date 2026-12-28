"""Edge-on galaxies with narrow hydrogen lines: relation, outliers and image check.
Needs numpy and scipy. Widths are rest frame (km/s), masses in solar masses."""
import csv, os
import numpy as np
from scipy.stats import fisher_exact
R = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'galaxies.csv'))))
f = lambda c: np.array([float(r[c]) if r[c] else np.nan for r in R])
role, cls = (np.array([r[c] for r in R]) for c in ('role', 'visual_class'))
x = np.log10(1.4*10**f('log_mhi') + 10**f('log_mstar')) - 10
def residual(w):
    y = np.log10(w); ok = np.isfinite(y) & np.isfinite(x); m = ok.copy()
    for _ in range(12):          # curved relation, clipped at 2.5 sigma
        b = np.polyfit(x[m], y[m], 2); d = y - np.polyval(b, x); s = 1.4826*np.median(abs(d[ok])); m = ok & (abs(d) < 2.5*s)
    return d, s, b
d, s, b = residual(np.sqrt(f('w50_arecibo')*f('w50_fast')))
print(f'{len(R)} edge-on galaxies, scatter {s:.3f} dex, coefficients {b.round(3)}')
for t in (.22, .30): print(f'  more than {t} dex: {(d < -t).sum()} too narrow, {(d > t).sum()} too wide')
print('selected outliers agree with column "role":', set(np.where(d < -.22)[0]) == set(np.where(role == 'slow')[0]))
bad = (cls == 'bar_in_round_disc') | (cls == 'disturbed'); seen = cls != ''; sl = role == 'slow'
def zeile(n, m): print(f'  {n:22s} {m.sum():3d} galaxies: {(m & (cls == "bar_in_round_disc")).sum()} bar in round disc, {(m & (cls == "disturbed")).sum()} disturbed, {(m & (cls == "regular")).sum()} regular')
print('Visual classes'); zeile('all slow', seen & sl); zeile('slow, below -0.30', seen & sl & (d < -.3)); zeile('slow, -0.30 to -0.22', seen & sl & (d >= -.3)); zeile('comparison', seen & ~sl)
def fisher(n, a, m): t = [[(m & g & a).sum(), (m & g & ~a).sum()] for g in (sl, ~sl)]; print(f'  {n}: {t}  p = {fisher_exact(t)[1]:.1e}')
fisher('not regular', bad, seen); q = f('deep_axis_ratio'); fisher('deep axis ratio above 0.5', q > .5, np.isfinite(q))
d2, s2, _ = residual(np.sqrt(f('w20_arecibo')*f('w20_fast'))); m = seen & sl & ~bad
print(f'Regular slow galaxies: median offset {np.median(d[m]):.2f} dex in W50, {np.nanmedian(d2[m]):.2f} dex in W20 (scatter {s2:.3f}); below -0.22 in W20: {(d2[m] < -.22).sum()} of {m.sum()}')
print('Regular, W50 below -0.30:', [f"AGC {R[i]['agc']} {d[i]:.2f}/{d2[i]:.2f}" for i in np.where(m & (d < -.3))[0]])
print('Bars in round discs:', [f"AGC {R[i]['agc']} {R[i]['ra']} {R[i]['dec']} {R[i]['sdss_axis_ratio']} {d[i]:.2f}" for i in np.where(sl & (cls == 'bar_in_round_disc'))[0]])
if __name__ == '__main__' and os.environ.get('PLOT'):
    y = np.log10(np.sqrt(f('w50_arecibo')*f('w50_fast')))
    for c, g in (('bar_in_round_disc', sl), ('disturbed', sl), ('regular', sl), ('', None)):
        g = (cls == c) & sl if c else seen & ~sl; print('PLOT', [[round(10+a, 2), round(e, 2)] for a, e in zip(x[g], y[g])])
