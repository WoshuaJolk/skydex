#!/usr/bin/env python3
"""TIC 60416549: which years are possible? Four of the dips lie 738.8 days apart (sectors 7, 34, 61 and 89: TESS comes back to the same field), so alone they allow every year of 738.8/n days.
For every n this script adds up all moments at which TESS looked and a dip was due, with one common depth. chi2_worse says how much worse that year explains the light than the best one:
it goes up when a predicted dip is missing and when a dip that is there (sector 87) stays unexplained.
usage: python3 years.py   (a few minutes; done twice, the second time with light_curve_clean.csv for sectors 87 and 89; writes years.json; needs numpy and scipy, and uses the noise model of analyze.py)"""
import json, os
from multiprocessing import Pool
import numpy as np
from analyze import HERE, P0, SHAPE, SIZE, T0, amplitude, clock, crossings, filtered, sectors, transit, windows

def ahead(S):
    """Only the dips of sectors 7, 34 and 61 set the clock; then the light of sector 89 is read at the moment they predict (this does not depend on n)."""
    q = clock(windows([s for s in S if s['sector'] in (7, 34, 61)], P0, T0)); W = [w for w in windows([s for s in S if s['sector'] == 89], P0 + q[1], T0 + q[0]) if w[3] == 19]; z = lambda x: (lambda N, D: [round(float(N / D**.5), 2), round(float(1e3 * N / D)), round(float(1e3 / D**.5))])(*amplitude(W, lambda v: transit(v, P0, SHAPE, .3, SIZE), x)); h = np.arange(-180, 181, 5) / 1440
    return dict(predicted_btjd=round(float(T0 + q[0] + 19 * (P0 + q[1])), 4), error_minutes=round(1440 * float(np.sqrt(q[2][0]**2 + 38 * q[3] + (19 * q[2][1])**2))), at_predicted_time_sigma_depth_error=z(0.), best_minutes_late=round(1440 * float(max(h, key=lambda x: z(x)[0]))), best_sigma=max(z(x)[0] for x in h))

def compare(S, long, T, m):
    rows = []
    for n in range(1, 101):
        r = crossings(S, long / n, T, m); N, D = r[:, 2], r[:, 3]; z = N / D**.5; rows.append(dict(n=n, period_d=round(long / n, 3), moments=len(r), strength=round(float(N.sum() / D.sum()**.5), 2), depth_ppm=[round(1e3 * N.sum() / D.sum()), round(1e3 / D.sum()**.5)], weakest_sigma=round(float(z.min()), 1), sectors=[int(v) for v in r[:, 1]] if len(r) < 30 else None))
    best = max(rows, key=lambda q: q['strength'])
    for q in rows: q['chi2_worse'] = round(best['strength']**2 - max(q['strength'], 0)**2, 1)
    rows.sort(key=lambda q: q['chi2_worse']); return rows

def main():
    R = json.load(open(os.path.join(HERE, 'results.json'))); m = int(round(6 * R['official_light']['length_h'])); P, T = R['period_d'][0], R['mid_time_bjd_tdb'][0] - 2457000; T += round((T0 - T) / P) * P; long = 19 * P          # T: the dip of sector 61, one of the four
    off = sectors('light_curve.csv'); J = [('light_curve.csv', s) for s in off] + [('light_curve_pixels.csv', s) for s in sectors('light_curve_pixels.csv') if s not in off]
    J2 = [('light_curve_clean.csv', s) for s in (87, 89)]
    with Pool(int(os.environ.get('JOBS', min(8, os.cpu_count() or 4)))) as pool: F = pool.map(filtered, J + J2, chunksize=1); S, C = F[:len(J)], F[len(J):]
    rows = compare(S, long, T, m); clean = [s for s in S if s['sector'] < 87] + C; second = compare(clean, long, T, m)
    out = dict(dips_738_days_apart_d=round(long, 4), length_of_dip_steps=m, dip_of_2025_predicted_by_2019_to_2023=ahead(S), years=rows, years_with_the_better_cleaned_light_of_2025=second); json.dump(out, open(os.path.join(HERE, 'years.json'), 'w'), indent=1)
    print(out['dip_of_2025_predicted_by_2019_to_2023'], flush=True); [print(q, flush=True) for q in rows[:4] + second[:4]]

if __name__ == '__main__': main()
