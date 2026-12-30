"""Recomputes the numbers quoted in the entry from the tables in this folder. Standard library only. Usage: python3 verify.py"""
import csv, os
from statistics import median, mean, stdev
from datetime import datetime, timedelta
D = os.path.dirname(os.path.abspath(__file__)); bad = 0
def tab(n, s=None): return [r for r in csv.DictReader(open(os.path.join(D, n))) if s is None or r['star'] == s]
def ser(n, s, k, **w): return [(float(r['mjd']), float(r[k])) for r in tab(n, s) if all(r[a] == b for a, b in w.items())]
def day(t): return (datetime(1858, 11, 17) + timedelta(days=t)).strftime('%Y-%m-%d')
def say(what, got, want, tol):
    global bad; ok = got == want if isinstance(want, str) else abs(got - want) <= tol; bad += not ok; print('ok ' if ok else 'BAD', what, got if isinstance(got, str) else round(got, 3), '| quoted', want)
left = lambda d: 10 ** (-.4 * d)
def interp(x, t):
    for (a, p), (b, q) in zip(x, x[1:]):
        if a <= t <= b: return p + (q - p) * (t - a) / (b - a)
S = {r['star']: r for r in tab('stars.csv')}
def visits(s):
    V = {}
    for r in tab('neowise.csv', s): V.setdefault(int(r['visit']), []).append(r)
    return [(mean(float(r['mjd']) for r in v), median(float(r['w1mpro']) for r in v), median(float(r['w2mpro']) for r in v), median(float(r['w1sat']) for r in v)) for _, v in sorted(V.items())]
print('ATLAS images', len(tab('atlas.csv'))); say('ATLAS images', len(tab('atlas.csv')), 694, 0)
print('--- Gaia19edi'); s = 'Gaia19edi'; G = ser('gaia.csv', s, 'G'); A = ser('atlas.csv', s, 'mag'); V = visits(s); n = median(m for t, m in G if t < 58119); F = [m for t, m in G if 58713 < t < 58958]
say('G, normal (2015 to 2017)', n, 13.49, .006); say('G, faintest', max(F), 17.16, .005); say('G depth, smallest', min(F) - n, 3.4, .05); say('G depth, largest', max(F) - n, 3.7, .05); say('light lost, percent', 100 * (1 - left(median(F) - n)), 96, .5)
fl = [t for t, m in A if m > 16.05]; say('ATLAS bottom, first image', day(fl[0]), '2019-08-18', 0); say('ATLAS bottom, last image', day(fl[-1]), '2020-04-18', 0); say('months at the bottom', (fl[-1] - fl[0]) / 30.44, 8, .1); say('ATLAS images inside the bottom that are brighter', sum(m <= 16.05 for t, m in A if fl[0] <= t <= fl[-1]), 0, 0)
f1, f2 = [v for v in V if 58700 < v[0] < 58960]; up = [v for v in V if 59000 < v[0] < 59150][0]; say('NEOWISE visit after the bottom', day(up[0])[:7], '2020-08', 0); say('share of saturated pixels in the three visits', max(f1[3], f2[3], up[3]), 0, 0)
W = [v[1] for v in V if v[0] < 58119]; q = [f1[1], f2[1]]; ref = [float(S[s]['w1_allwise']), median(W)]; print('3.4 um normal: AllWISE', ref[0], 'Spitzer 3.6 um', S[s]['spitzer_3p6'], 'NEOWISE (saturated)', round(ref[1], 2), '| faint', [round(x, 2) for x in q])
say('3.4 um depth, smallest', min(q) - ref[0], 2.9, .05); say('3.4 um depth, largest', max(q) - ref[1], 3.5, .05); ref2 = [float(S[s]['w2_allwise']), median(v[2] for v in V if v[0] < 58119)]; say('4.6 um depth, smallest', f1[2] - ref2[0], 2.1, .05); say('4.6 um depth, largest', f2[2] - ref2[1], 2.6, .05)
say('light left at 4.6 um, percent, mean of the two visits', 50 * (left(f1[2] - ref2[0]) + left(f2[2] - ref2[0])), 12, 1.5)
t1 = max(t for t, m in G if t < 58600); t2 = min(t for t, m in G if t > 59200)
for t, w in ((t1, 58), (t2, 57)): say('light in G on ' + day(t) + ', percent', 100 * left(dict(G)[t] - n), w, .6)
say('days from there to the bottom', fl[0] - t1, 160, 1); say('days from the bottom back to there', t2 - fl[-1], 303, 1)
glow = lambda T: 1 / (2.718281828 ** (14388 / 3.35 / T) - 1); say('light left at 3.4 um if a body of 1,300 K covered the giant, percent', 100 * glow(1300) / glow(float(S[s]['gaia_teff_k'])), 9, .1); say('light left at 3.4 um, percent, at most', 100 * left(min(q) - ref[0]), 6.8, .1)
for v, w, g in ((f1, 1.51, 1.79), (f2, 1.77, 1.76)): say('brightening at 3.4 um to August 2020', v[1] - up[1], w, .006); say('brightening in G at the same times', interp(G, v[0]) - interp(G, up[0]), g, .006)
say('interstellar dust: 3.4 um for 3.5 mag in G (0.039 / 0.789, Wang & Chen 2019)', 3.5 * .039 / .789, .2, .05)
an = median(m for t, m in A if t < 58119 or t > 59400); say('ATLAS within 0.2 mag of normal again', day(min(t for t, m in A if t > 59200 and m - an < .2))[:7], '2021-04', 0); o = [m - an for t, m in A if t < 58420 or t > 59400]; print('ATLAS outside the event: images', len(o), ', faintest', round(max(o), 2), 'mag below normal'); say('second events in ATLAS (over 0.6 mag)', sum(x > .6 for x in o), 0, 0); say('last ATLAS image', day(A[-1][0])[:7], '2026-10', 0)
print('--- Gaia20ees'); s = 'Gaia20ees'; G = ser('gaia.csv', s, 'G'); A = ser('atlas.csv', s, 'mag'); V = visits(s); quiet = lambda t: t < 58700 or t > 59400
n = median(m for t, m in G if t < 58700); F = [m for t, m in G if 58947 < t < 59112]; say('G, normal', n, 15.08, .005); say('G, faintest', max(F), 16.27, .005); say('visible light lost', 1 - left(median(F) - n), 2 / 3, .03)
an = median(m for t, m in A if quiet(t)); B = [(t, m) for t, m in A if 58947 < t < 59112]; say('ATLAS bottom, first image', day(B[0][0]), '2020-04-08', 0); say('ATLAS bottom, last image', day(B[-1][0]), '2020-09-19', 0); say('days at the bottom, at least', B[-1][0] - B[0][0], 163.7, .1); print('ATLAS depth', round(median(m for _, m in B) - an, 2), ', least', round(min(m for _, m in B) - an, 2)); say('back to normal in Gaia', day(min(t for t, m in G if t > 59112 and m - n < .1))[:7], '2021-02', 0)
o1 = [v[1] for v in V if v[0] < 58800 or v[0] > 59200]; o2 = [v[2] for v in V if v[0] < 58800 or v[0] > 59200]; f = [v for v in V if 59000 < v[0] < 59200][0]
say('3.4 um depth', f[1] - median(o1), .84, .006); say('its error (scatter of the other visits)', stdev(o1), .04, .005); say('4.6 um depth', f[2] - median(o2), .74, .006); say('its error', stdev(o2), .05, .005); say('infrared light lost', 1 - (left(f[1] - median(o1)) + left(f[2] - median(o2))) / 2, .5, .03)
for b, w in (('g', 1.18), ('r', 1.04)):
    z = ser('ztf.csv', s, 'mag', filter=b); N = {}
    for t, m in z:
        if quiet(t): N.setdefault(int(t), []).append(m)
    q = [m for t, m in z if 58947 < t < 59112]; say(f'ZTF {b} depth ({len(q)} images)', median(q) - median(median(v) for v in N.values()), w, .006)
Y = {}
for t, m in A:
    if quiet(t): Y.setdefault(day(t)[:4], []).append(m)
r = {y: stdev(v) for y, v in Y.items() if len(v) > 15 and y != '2020'}; rb = stdev([m for _, m in B]); print('ATLAS scatter by year', {y: round(v, 3) for y, v in r.items()}, 'at the bottom', round(rb, 3)); say('scatter at the bottom lies within that of other years', float(min(r.values()) <= rb <= max(r.values())), 1, 0)
ZR = [x for x in ser('ztf.csv', s, 'mag', filter='r') if B[0][0] < x[0] < B[-1][0]]
c = [(m, interp(B, t)) for t, m in ZR]; a, b = zip(*c); k = sum((x - mean(a)) * (y - mean(b)) for x, y in c) / (len(c) - 1) / stdev(a) / stdev(b); print('ZTF r against ATLAS (interpolated) at the bottom: correlation', round(k, 2), 'from', len(c), 'images'); say('both see the same pulse at the bottom (correlation over 0.6)', float(k > .6), 1, 0)
for name, (p, q), rest in (('late May 2020', (58975, 58995), (59009, 59046)), ('August 2020', (59055, 59070), (59075, 59100))):
    for lab, x in (('ATLAS', B), ('ZTF r', ZR)):
        hi = [m for t, m in x if p < t < q]; lo = [m for t, m in x if rest[0] < t < rest[1]]; e = (stdev(lo) ** 2 / len(lo) + stdev(lo + hi) ** 2 / len(hi)) ** .5; dm = mean(lo) - mean(hi); print('  brightening of', name, lab, round(dm, 2), '+-', round(e, 2), 'mag,', len(hi), 'and', len(lo), 'images'); say('  it is there, 0.05 to 0.25 mag', float(.05 < dm < .25), 1, 0)
say('second events in ATLAS (over 0.6 mag)', sum(m - an > .6 for t, m in A if t < 58780 or t > 59200), 0, 0); say('last ATLAS image', day(A[-1][0])[:7], '2026-10', 0)
print('ALL QUOTED NUMBERS REPRODUCED' if not bad else f'{bad} NUMBERS DO NOT MATCH')
