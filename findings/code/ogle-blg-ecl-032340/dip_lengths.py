"""Length of every dip of OGLE-BLG-ECL-032340 at half light.
Downloads one small file (31 KB) from the OGLE server; needs numpy only. Writes dips.csv and prints the numbers of the page."""
import os, csv, urllib.request, numpy as np
URL = 'https://www.astrouw.edu.pl/ogle/ogle4/OCVS/blg/ecl/phot_ogle4/I/OGLE-BLG-ECL-032340.dat'
P, T0 = 64.9067420, 2460042.1861            # OGLE's period (days) and time of minimum (HJD)
phase = lambda t: ((t - T0) / P + .5) % 1 - .5
cycle = lambda t: np.round((t - T0) / P).astype(int)
year = lambda t: 2000 + (t - 2451545) / 365.25

def ogle():
    if not os.path.exists('ogle_I.dat'):
        q = urllib.request.Request(URL, headers={'User-Agent': 'generic-astro-client/1.0'})
        open('ogle_I.dat', 'wb').write(urllib.request.urlopen(q, timeout=60).read())
    t, m, _ = np.loadtxt('ogle_I.dat').T
    return t, 10 ** (-.4 * (m - 16.85))

def relative(t, f, group):
    """light divided by the light outside the dip: one level per group, times a wave with two maxima per cycle"""
    p = phase(t); G = np.unique(group); out = abs(p - .02) > .27
    A = np.hstack([np.stack([(group == g) * 1. for g in G], 1), np.cos(4*np.pi*p)[:, None], np.sin(4*np.pi*p)[:, None]])
    y = np.log(np.maximum(f, 1e-3)); k = out.copy()
    for _ in range(8):
        c = np.linalg.lstsq(A[k], y[k], rcond=None)[0]; r = y - A @ c; s = 1.4826 * np.median(abs(r[k])); k = out & (abs(r) < 3 * max(s, .02))
    return f / np.exp(A @ c), dict(zip(G.tolist(), np.exp(c[:len(G)]))), c[len(G):]

def crossing(x, y, level):
    """x = distance from mid-dip outwards. Splits the points into dim (inside) and bright (outside) with the least misfit; returns the place of the level and the gap between the two points around it"""
    o = np.argsort(x); x = x[o]; g = y[o] - level
    if len(x) < 2 or not (g < 0).any() or not (g > 0).any(): return np.nan, np.nan
    c = np.r_[0, np.cumsum(np.maximum(g, 0))] + np.r_[np.cumsum(np.maximum(-g, 0)[::-1])[::-1], 0]; i = np.argmin(c)
    if i in (0, len(x)): return np.nan, np.nan
    a, b = x[i-1], x[i]; w = np.clip(-g[i-1] / (g[i] - g[i-1]), 0, 1) if g[i-1] < 0 < g[i] else .5
    return a + w * (b - a), b - a

def dips(t, f, level=.5):
    p, c, R = phase(t), cycle(t), []
    for q in np.unique(c):
        k = (c == q) & (abs(p) < .42)
        a, ga = crossing(-p[k & (p < 0)], f[k & (p < 0)], level); b, gb = crossing(p[k & (p > 0)], f[k & (p > 0)], level)
        if np.isfinite(a + b): R.append((int(q), year(T0 + q * P), a * P, ga * P, b * P, gb * P, (a + b) * P))
    return R

if __name__ == '__main__':
    t, F = ogle(); yr = np.floor(year(t)).astype(int); ALL = {}
    print(len(t), 'OGLE images, %.1f to %.1f' % (year(t).min(), year(t).max()))
    for Z in (0, .10, .16, .22):                                   # light added because OGLE's zero is too low for this star
        f, lev, wave = relative(t, F + Z, yr); ALL[Z] = {r[0]: r for r in dips(t, f)}
        if Z == .16: main, L, W = f, lev, wave
    print('\nDips with both sides seen (gap of at most 7 days on each side). Days before / after OGLE\'s time of minimum')
    rows = []
    for q, r in ALL[.16].items():
        if max(r[3], r[5]) > 7: continue
        z = [ALL[Z][q][6] for Z in ALL if q in ALL[Z]]; rows.append([q, '%.2f' % r[1]] + ['%.1f' % v for v in r[2:]] + ['%.1f' % min(z), '%.1f' % max(z)])
        print('dip %4d  %.2f  -%.1f (gap %.1f) +%.1f (gap %.1f)  length %.1f d (%.1f to %.1f for zero shifts 0 to 0.22)' % (*r, min(z), max(z)))
    with open('dips.csv', 'w') as o: w = csv.writer(o, lineterminator='\n'); w.writerow('dip,year,start_days_before,start_gap,end_days_after,end_gap,length_days,length_min,length_max'.split(',')); w.writerows(rows)
    p = phase(t); print('\nLight 8.4 to 12.3 days after OGLE\'s minimum (phase 0.13 to 0.19), as a share of the light outside the dip:')
    for a, b in ((2010, 2011), (2012, 2013), (2014, 2014), (2015, 2015), (2016, 2016), (2017, 2017), (2018, 2019), (2022, 2023), (2024, 2024)):
        k = (yr >= a) & (yr <= b) & (p > .13) & (p < .19); print('  %s: %.2f (%d images)' % (a if a == b else '%d-%d' % (a, b), np.median(main[k]), k.sum()))
    print('\nLengths at other levels (days):')
    for v in (.4, .5, .6, .7):
        D = {r[0]: '%.1f' % r[6] for r in dips(t, main, v) if max(r[3], r[5]) <= 7}
        print('  %d%% of the light: 2010-11 %s | 2015 %s | 2016 %s | 2017 %s | 2022-23 %s | 2024 %s' % (round(100 * v), *(' '.join(D.get(q, '-') for q in g) for g in ((-73, -68, -67, -65), (-45, -44), (-40, -38, -37), (-34, -33, -32), (-3, 0), (6,)))))
    print('\nLight left within 4.5 days of mid-dip:', {(a, b): round(float(np.median(main[(yr >= a) & (yr <= b) & (abs(p - .02) < .07)])), 2) for a, b in ((2010, 2011), (2012, 2013), (2015, 2015), (2016, 2016), (2018, 2019))})
    mid = [(r[4] - r[2]) / 2 for r in ALL[.16].values() if max(r[3], r[5]) <= 7]; print('Middle of the dip against OGLE\'s time of minimum: %+.1f to %+.1f days' % (min(mid), max(mid)))
    print('\nLevel between dips, magnitudes fainter than 2010-11:', {y: round(float(-2.5 * np.log10(v / np.sqrt(L[2010] * L[2011]))), 2) for y, v in L.items()})
    print('Wave between dips: %.2f mag from lowest to highest' % (2 * 1.0857 * np.hypot(*W)))
