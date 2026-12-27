"""Two more checks of the seven stars in the results table. usage: uv run --with numpy python extra_checks.py   (needs gcc; downloads the stars from OGLE; some minutes)

quiet_years.csv  Did the eclipses only move? In the years without eclipses a window of 1.4 half widths is slid over the whole orbit: share of the orbit with data, mean light lost at the two old places, and the deepest window anywhere (the one that stands out most).
all_periods.csv  Could another period, with constant eclipses, explain it? Gain in chi-square over a star without eclipses for (changing) two eclipses at OGLE's period with one shape each and a depth for every two years, and for (constant) two eclipses of any shape at every period up to 150 days."""
import csv, os, struct, subprocess
import numpy as np
from depth_test import download, wrap, year
#      star, period, places of the two eclipses in phase of HJD-2450000, half width in phase, then (years without eclipses, the two places when first or last seen; they drift a little)
STARS = [('114214', 6.0092034, .8496, .3203, .0155, [(1997, 2000, .8482, .3300)]), ('223737', 20.6520014, .6871, .2998, .0220, [(1997, 2004, .6944, .2945), (2022, 2026, .6860, .3020)]),
         ('248114', 5.6858421, .9997, .4937, .0100, [(2001, 2012, .0007, .4927), (2021, 2026, .9987, .4927)]), ('183782', 7.2502005, .0140, .5107, .0105, [(2018, 2026, .0060, .5080)]),
         ('226535', 16.1707394, .8390, .3350, .0165, [(2022, 2026, .8370, .3310)]), ('280867', 45.1162172, .6060, .1273, .0085, [(2022, 2026, .6020, .1260)]), ('141689', 4.7749841, .6778, .1792, .0135, [(1997, 2000, .6805, .1785)])]


def loss(t, m, g, out):
    """light lost against the median of the same year and OGLE phase outside the eclipses, and the scatter"""
    s = np.floor(year(t)) * 10 + g; D = np.full(len(t), np.nan); E = np.ones(len(t))
    for q in np.unique(s):
        i = s == q; j = i & out
        if j.sum() < 5: continue
        D[i] = 1 - 10 ** (-.4 * (m[i] - np.median(m[j]))); E[i] = max(1.4826 * np.median(np.abs(D[j] - np.median(D[j]))), .003)
    return D, E


def slide(t, D, E, P, h, places):
    c = np.arange(0, 1, h / 3); ph = t / P % 1; r = []
    for x in list(places) + list(c):
        i = np.abs(wrap(ph - x)) < .7 * h
        if i.any(): w = 1 / E[i] ** 2; r.append((x, (w * D[i]).sum() / w.sum(), w.sum() ** -.5, i.sum()))
        else: r.append((x, np.nan, np.nan, 0))
    a = np.array(r[2:]); z = a[:, 1] / a[:, 2]; k = int(np.nanargmax(z)); return r[:2], np.mean(a[:, 3] > 0), a[k]


def changing(t, D, w, P, places, h):
    """one shape (7 bins) per eclipse and a depth for every two years; gain in chi-square, less 2 for every number"""
    b = ((year(t) - 1996) // 2).astype(int); total = 0
    for c in places:
        x = wrap(t / P - c) / h; i = np.abs(x) < 1.17; k = ((x[i] + 1.17) / 2.34 * 7).astype(int).clip(0, 6); q, y, v = b[i], D[i], w[i]; a = np.ones(b.max() + 1)
        for _ in range(40):
            s = np.bincount(k, v * y * a[q], 7) / np.maximum(np.bincount(k, v * a[q] ** 2, 7), 1e-9)
            a = np.clip(np.bincount(q, v * y * s[k], len(a)) / np.maximum(np.bincount(q, v * s[k] ** 2, len(a)), 1e-9), 0, None)
        f = a[q] * s[k]; total += (v * (2 * y * f - f * f)).sum() - 2 * (7 + len(np.unique(q)))
    return total


if __name__ == '__main__':
    subprocess.run(['gcc', '-O3', '-march=native', '-ffast-math', '-o', 'all_periods', 'all_periods.c', '-lm'], check=True); A = []; B = []
    for n, P, c1, c2, h, quiet in STARS:
        star = 'OGLE-BLG-ECL-' + n; t, m, g = download(star); o = np.argsort(t); t, m, g = t[o], m[o], g[o]; ph = t / P % 1
        D, E = loss(t, m, g, (np.abs(wrap(ph - c1)) > 1.6 * h) & (np.abs(wrap(ph - c2)) > 1.6 * h)); k = np.isfinite(D); t, D, E = t[k], D[k], E[k]; y = year(t)
        for a, b, p1, p2 in quiet:
            i = (y > a) & (y < b); old, share, top = slide(t[i], D[i], E[i], P, h, (p1, p2))
            A.append([star, f'{y[i].min():.1f}', f'{y[i].max():.1f}', i.sum(), f'{share:.2f}'] + [z for q in old for z in (f'{q[1]:.3f}', f'{q[2]:.3f}', int(q[3]))] + [f'{top[0]:.3f}', f'{top[1]:.3f}', f'{top[2]:.3f}', int(top[3])]); print(*A[-1], flush=True)
        with open('tmp.bin', 'wb') as f: f.write(struct.pack('q', len(t)) + t.tobytes() + D.tobytes() + (1 / E ** 2).tobytes())
        short = max(6 * h * P, .5); R = [tuple(map(float, l.split())) for l in subprocess.run(['./all_periods', 'tmp.bin', str(short), '150', str(h * P)], capture_output=True, text=True, check=True).stdout.splitlines()]; os.remove('tmp.bin')
        same = [r for r in R if abs(r[0] / P - 1) < 3e-4] or [(P, np.nan)]; other = [r for r in R if abs(r[0] / P - 1) >= 3e-4]
        B.append([star, f'{P:.7f}', f'{changing(t, D, 1 / E ** 2, P, (c1, c2), h):.0f}', f'{same[0][1]:.0f}', f'{other[0][0]:.5f}', f'{other[0][1]:.0f}', f'{short:.2f}']); print(*B[-1], flush=True)
    for f, head, rows in (('quiet_years.csv', 'star first_year last_year points share_of_orbit_covered main_light_lost error points_main other_light_lost error_other points_other phase_of_most_significant_dip its_light_lost its_error its_points', A), ('all_periods.csv', 'star period_d gain_changing_depth gain_constant_depth_same_period best_other_period_d gain_constant_depth_best_other_period shortest_period_tried_d', B)):
        with open(f, 'w', newline='') as z: w = csv.writer(z); w.writerow(head.split()); w.writerows(rows)
