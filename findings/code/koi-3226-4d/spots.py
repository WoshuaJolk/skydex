"""Can star spots or other variations of the star make the dip? (python3 spots.py; numpy only; reads settings.json and light_curve_*.csv)
A. The star's waves: strongest period in every quarter, and how much light swings exactly in step with the orbit (1, 1/2, 1/3 ... of the period) compared with 400 neighbouring periods.
B. The clock: a transit keeps its phase for four years, spots do not. Strength of the dip when the assumed period is changed a little, and the moment of the dip in each quarter.
C. The same narrow dip looked for at 1/2, 1/3 and 2/3 of the orbit and at 60 other moments."""
import csv, glob, json, numpy as np
Q = json.load(open('settings.json')); P, T0, D = Q['period_d'], Q['mid_bkjd'], Q['hours'] / 24; DT = 29.4244 / 1440; L = np.array([[float(x) for x in r] for f in sorted(glob.glob('light_curve_*.csv')) for r in list(csv.reader(open(f)))[1:]]); t, y, q = L[:, 0], L[:, 1].copy(), L[:, 2].astype(int); keep = np.ones(len(t), bool)
for p, e, d in Q['other_signals']: keep &= ~(np.abs((t - e + p / 2) % p - p / 2) < .6 * d / 24 + .02)
t, y, q = t[keep], y[keep], q[keep]; ph = np.abs((t - T0 + P / 2) % P - P / 2); out = ph > .75 * D
for k in np.unique(q): u = q == k; x = (t[u] - t[u].mean()) / 50; o = out[u]; y[u] -= np.polyval(np.polyfit(x[o], y[u][o], 5), x); s = 1.4826 * np.median(np.abs(y[u])); y[u] = np.clip(y[u], -6 * s, 6 * s)
def amp(f, u): c, s = np.cos(2 * np.pi * f * t[u]), np.sin(2 * np.pi * f * t[u]); a = np.linalg.lstsq(np.stack([c, s, np.ones(u.sum())], 1), y[u], rcond=None)[0]; return np.hypot(a[0], a[1])
print('A. strongest wave between 0.5 and 10 days, by quarter (days: swing in ppm):'); fr = np.arange(.1, 2, .004)
for k in np.unique(q):
    u = (q == k) & out
    if u.sum() > 800: a = np.array([amp(f, u) for f in fr[::3]]); i = a.argmax(); print(f'  Q{k}: {1 / fr[::3][i]:.2f} d: {a[i]:.0f}', end='')
print(); rng = np.random.default_rng(2)
for n in (1, 2, 3, 4): f0 = n / P; a = amp(f0, out); b = np.array([amp(f0 * (1 + z), out) for z in rng.uniform(-.06, .06, 120)]); print(f'  in step with the orbit, 1/{n} of the period ({P / n:.3f} d): {a:.1f} ppm; 120 neighbouring periods: median {np.median(b):.1f}, highest {b.max():.1f}; {100 * np.mean(b >= a):.0f}% are as high')
from second_test import grid, strength
Z = grid(L[keep], Q); print('B. strength against the assumed period:', '  '.join(f'{x:+.2f} h drift over 4 years: {strength(Z, P * (1 + x / 24 / 1400), T0 + 0)[0]:.1f}' for x in ()) or '')
n = int(1400 / P); print('   ' + ', '.join(f'{h:+d} h: {strength(Z, P + h / 24 / n, T0 + 700 // P * P - (700 // P) * (P + h / 24 / n))[0]:.1f}' for h in (-48, -24, -12, -6, -3, 0, 3, 6, 12, 24, 48)), '(shift between the first and the last year)')
w = []; hh = np.arange(-6, 6.01, .5)
for lo in range(130, 1590, 182): r = [strength(Z, P, T0 + h / 24, (lo, lo + 182)) for h in hh]; i = int(np.argmax([x[0] for x in r])); w.append(f'{hh[i]:+.1f} h ({r[i][0]:.1f} sigma)')
print('   moment of the deepest dip within 6 h, per half year:', ', '.join(w))
z = [strength(Z, P, T0 + x * P)[0] for x in np.linspace(.05, .95, 60)]; print('C. at 1/2, 1/3, 2/3 of the orbit:', ', '.join(f'{a:.1f} sigma ({b:.0f} +- {c:.0f} ppm)' for a, b, c in (strength(Z, P, T0 + x * P) for x in (.5, 1 / 3, 2 / 3))), f'| at 60 other moments: highest {max(z):.1f}, lowest {min(z):.1f} | at the dip: {strength(Z, P, T0)[0]:.1f}')
