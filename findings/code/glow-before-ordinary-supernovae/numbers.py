"""numbers.py : counts the numbers of the page again from the tables beside it: how many supernovae, in how many of them a glow
would have been seen, the largest share that can glow, and the light measured at the places. Plain Python 3, no other package."""
import csv, os
H = os.path.dirname(os.path.abspath(__file__))
rows = lambda f: list(csv.DictReader(open(os.path.join(H, f), encoding='utf8')))
S = [r for r in rows('supernovae.csv') if r['counted'] == 'yes']
count = lambda key: {k: sum(r[key] == k for r in S) for k in sorted({r[key] for r in S})}
print('%d supernovae counted; types %s' % (len(S), count('type')))
print('cameras %s; what we saw %s' % (count('camera'), count('verdict')))

def at_most(p, f, k):       # chance to see no more than k glows if a share f of the stars glows and p are the chances to notice it
    d = [1.0]
    for q in p:
        d = [(d[i] if i < len(d) else 0) * (1 - f * q) + (d[i - 1] * f * q if i else 0) for i in range(len(d) + 1)]
    return sum(d[:k + 1])
def limit(p, k):            # the share f at which that chance falls to 5 in 100
    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if at_most(p, mid, k) > 0.05 else (lo, mid)
    return 100 * lo
for M in ('-11', '-11.5', '-13'):
    p, q = [float(r['seen' + M]) for r in S], [float(r['listed' + M]) for r in S]
    print('glow of %s: seen in %.1f cases, at most %.1f in 100 (%.1f without the candidate); without the pictures outside the first list %.1f cases, %.1f in 100' % (
        M, sum(p), limit(p, 1), limit(p, 0), sum(q), limit(q, 1)))
for c in count('camera'):
    print('  %s: %.1f cases at -11.5' % (c, sum(float(r['seen-11.5']) for r in S if r['camera'] == c)))
two = [r for r in S if r['camera'] != 'ATLAS']
print('first two cameras: %.1f cases, of these %.1f with pictures enough for a full find' % tuple(sum(float(r[k]) for r in two) for k in ('seen-11.5', 'twice-11.5')))
print('without SN 2013aq at -13: %.1f cases' % sum(float(r['seen-13']) for r in S if r['name'] != '2013aq'))
five = [r for r in S if r['name'] in ('2014bc', '2017diz', '2017fem', '2023enr', '2024dym')]
print('five bright galaxies: %.2f cases at -11.5, %.2f at -13' % tuple(sum(float(r[k]) for r in five) for k in ('seen-11.5', 'seen-13')))

P = [r for r in rows('pictures.csv') if r['errors']]
e = sorted(float(r['errors']) for r in P)
middle = lambda v: (sorted(v)[(len(v) - 1) // 2] + sorted(v)[len(v) // 2]) / 2
print('%d measurements at %d places: middle %.2f errors, spread %.1f' % (len(P), len({r['name'] for r in P}), middle(e), 1.4826 * middle([abs(x - middle(e)) for x in e])))
print('5 errors or more:', '; '.join('SN %s, %s, day %s: %s' % (r['name'], r['filter'], r['day'], r['errors']) for r in P if float(r['errors']) >= 5))
print('SN 2025fhl:', '; '.join('%s %s' % (r['filter'], r['errors']) for r in P if r['name'] == '2025fhl'))
