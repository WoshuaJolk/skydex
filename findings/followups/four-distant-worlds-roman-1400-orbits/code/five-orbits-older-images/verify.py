"""Recomputes this follow-up's scores, limits and orbit sizes from its tables (Python 3, no packages)."""
import csv, math, os
D = os.path.dirname(os.path.abspath(__file__)); rd = lambda f: list(csv.DictReader(open(os.path.join(D, f))))
I, S, O, R = rd('images.csv'), rd('shifted_scores.csv'), rd('orbits.csv'), rd('results.csv')
def score(k, use):
    q = [(float(r['snr_at_position']), float(r['weight'])) for r in I if r['object'] == k and r['use'] == use]
    return sum(v * w for v, w in q) / math.sqrt(sum(w * w for _, w in q)), len(q)
def shifted(k, use): return sorted(float(r['score_on_shifted_sky']) for r in S if r['object'] == k and r['use'] == use)
for r in R:
    k = r['object']; s, n = score(k, 'older'); N = shifted(k, 'older'); t = float(r['test_score']); hi = sum(x >= t for x in N)
    print(f"{k} 2013 - April 2023: {n} images, score {s:.2f} (test {t:.2f}), best of {len(N)} shifted {N[-1]:.2f}, as high {hi}")
    assert abs(s - t) < .1 and len(N) == 1000 and abs(N[-1] - float(r['shifted_max'])) < .01 and abs(hi - int(r['shifted_as_high'])) <= 2
    assert (hi == 0) == (r['verdict'] == 'passes')
s, n = score('D026', 'set aside'); N = shifted('D026', 'set aside')
print(f"D026 September - November 2025: {n} images, score {s:.2f}, best of {len(N)} shifted {N[-1]:.2f}"); assert abs(s - 8.41) < .05 and len(N) == 2000 and N[-1] < 5.51
GM = 0.01720209895 ** 2 * 1.0013418   # Sun and planets, au^3/day^2
for r in O:
    x = [float(r[c]) for c in ('x_au', 'y_au', 'z_au')]; v = [float(r[c]) for c in ('vx_au_d', 'vy_au_d', 'vz_au_d')]; d = math.sqrt(sum(c * c for c in x)); a = 1 / (2 / d - sum(c * c for c in v) / GM)
    print(f"{r['object']} a {a:.3f} au from the state vector, table {float(r['a_bary_au']):.3f} +- {float(r['a_err']):.3f}"); assert abs(a - float(r['a_bary_au'])) < .005 * (a / 40) ** 2
print('All checks pass.')
