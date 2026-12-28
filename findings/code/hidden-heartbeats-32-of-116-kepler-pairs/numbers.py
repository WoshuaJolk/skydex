"""Recounts the numbers of this entry from the three tables beside it. Plain Python 3, no packages: python3 numbers.py"""
import csv, math, os

HERE = os.path.dirname(os.path.abspath(__file__))


def table(name):
    with open(os.path.join(HERE, name)) as f:
        return list(csv.DictReader(f))


def cdf(k, n, p):
    return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1))


def solve(f):
    lo, hi = 0.0, 1.0
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if f(m) else (lo, m)
    return lo


def share(k, n):
    """exact 95% range of k in n (Clopper and Pearson)"""
    low = solve(lambda p: 1 - cdf(k - 1, n, p) < .025) if k else 0.0
    return k / n, low, solve(lambda p: cdf(k, n, p) > .025)


def middle(v):
    v = sorted(v)
    n = len(v)
    return v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2


P = table('pairs.csv')
few = ('too few orbits', 'not asked')
asked = [r for r in P if r['group'].startswith('asked') and r['answer'] not in few]
seen = [r for r in asked if r['answer'] == 'seen']
weak = [r for r in P if r['group'].startswith('control, far')]
known = [r for r in P if r['group'].startswith('control, known')]
strong = [r for r in asked if r['group'] == 'asked, strong by theory']
print(len(P), 'pairs:', len(asked), 'asked,', len(weak), 'far too weak by theory,', len(known), 'known,',
      sum(r['answer'] in few for r in P if r['group'] in ('asked, middle', 'asked, strong by theory', 'too few rounds')), 'with too few rounds,',
      sum(r['group'] == 'measured before' for r in P), 'measured before')
print('Seen:', len(seen), 'of', len(asked), '| nothing seen:', sum(r['answer'] == 'nothing seen' for r in asked), "| can't tell:", sum(r['answer'] == "can't tell" for r in asked))
print('Known pairs seen:', sum(r['answer'] == 'seen' for r in known), 'of', len(known))
k = sum(r['answer'] == 'seen' for r in weak)
s = share(k, len(weak))
print('Far too weak, but seen: %d of %d = %.1f%% (%.1f to %.1f%%)' % ((k, len(weak)) + tuple(100 * x for x in s)),
      '-> among %d pairs %.1f false ones (%.1f to %.1f)' % ((len(asked),) + tuple(len(asked) * x for x in s)))
print('The 14 strongest by theory:', {a: sum(r['answer'] == a for r in strong) for a in ('seen', "can't tell", 'nothing seen')})
q = [float(r['S_ppm']) / float(r['theory_S_ppm']) for r in seen]
print('The %d seen ones: stronger than theory in %d, middle ratio %.1f' % (len(seen), sum(x > 1 for x in q), middle(q)))
side = []
for r in seen:
    light, lengths, listed = (float(r['e_sin_w_from_' + x] or 'nan') for x in ('light', 'eclipse_lengths', 'list'))
    if abs(lengths - listed) < .1501:
        side.append(abs(light - (lengths + listed) / 2) < .1501)
print('Side of the orbit, light against eclipses:', sum(side), 'of', len(side), 'agree')
q = [float(r['S_raw_light_ppm']) / float(r['S_ppm']) for r in seen]
print('Raw light against corrected light: %.2f to %.2f (%d pairs)' % (min(q), max(q), len(q)))
print('Shape explains less than 60%:', ', '.join(r['kic'] for r in seen if float(r['share_of_folded_change_explained']) < .6))

T = table('second_program.csv')
for name, g in (('seen', [r for r in T if r['group'].startswith('asked') and r['our_answer'] == 'seen']),
                ('nothing seen', [r for r in T if r['group'].startswith('asked') and r['our_answer'] == 'nothing seen']),
                ('far too weak', [r for r in T if r['group'].startswith('control')])):
    print('Second program,', name + ':', sum(float(r['second_errors']) > 3 for r in g), 'of', len(g), 'above 3 errors')
able = [r for r in T if r['group'].startswith('asked') and r['our_answer'] == 'seen' and float(r['our_S_ppm']) >= 5 * float(r['second_error_ppm'])]
print('  sensitive enough for', len(able), 'of the seen ones, finds', sum(float(r['second_errors']) > 3 for r in able),
      '| not:', ', '.join(r['kic'] for r in able if float(r['second_errors']) <= 3),
      '| its strength is %.2f of ours in the middle' % middle([float(r['second_S_ppm']) / float(r['our_S_ppm']) for r in able]))
w = [r for r in T if r['group'].startswith('control') and r['clear_plain_wave'] == 'yes']
print('  clear plain waves among the far too weak ones:', len(w), '| of these called seen by us:', sum(r['our_answer'] == 'seen' for r in w))

N = table('nameless_repeat.csv')
for a in ('seen', 'nothing seen'):
    print('Nameless repeat,', a + ':', '; '.join('%s %s %s' % (r['kic'], r['helper_answer'], r['helper_errors']) for r in N if r['our_answer'] == a))
