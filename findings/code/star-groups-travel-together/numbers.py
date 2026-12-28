"""Recalculates the counts and the upper limits of the entry from groups.csv and packed.csv. Plain Python 3, no other packages.
Run: python3 findings/code/star-groups-travel-together/numbers.py"""
import csv, os
here = os.path.dirname(os.path.abspath(__file__)); R = list(csv.DictReader(open(os.path.join(here, 'groups.csv'))))
new = [r for r in R if not r['practice_or_test']]                      # without the 54 famous clusters that built and tested the rule
def row(name, L): n = {v: sum(r['verdict'] == v for r in L) for v in ('together', 'open', 'apart')}; print('%-28s %4d groups: %4d together (%.0f%%), %3d open, %d apart' % (name, len(L), n['together'], 100 * n['together'] / len(L), n['open'], n['apart'])); return n
S = lambda L, a, b: [r for r in L if a <= int(r['speeds']) < b]
print('listed groups with 12 or more good speeds:', len(R), '| famous clusters among them:', len(R) - len(new)); main = S(new, 30, 10 ** 6); row('30 or more speeds', main); row('20 to 29', S(new, 20, 30)); row('12 to 19', S(new, 12, 20)); row('all without famous', new); row('all', R); row('30 or more, with famous', S(R, 30, 10 ** 6))
row('Theia groups, 30 or more', [r for r in main if r['name'].lower().startswith('theia')])
print('lowest scores among the main groups:', sorted((float(r['sure']), r['name']) for r in main)[:3]); print('apart:', [r['name'] for r in new if r['verdict'] == 'apart'])
def limit(k, n, seen, sure=.95):
    """largest share of chance groups that still gives k or fewer in n with 5%, if a chance group is noticed with probability seen"""
    def few(p):
        t = s = (1 - p) ** n
        for i in range(k): t *= (n - i) / (i + 1) * p / (1 - p); s += t
        return s
    a, b = 0., .5
    for _ in range(60): m = (a + b) / 2; a, b = (m, b) if few(m) > 1 - sure else (a, m)
    return a / seen
for k, seen, why in ((0, .907, 'by the frozen rule (HSC 1542 open)'), (1, .923, 'HSC 1542 counted as a chance group')): p = limit(k, len(main), seen); print('%d of %d: at most %.2f%%, one in %d, %s' % (k, len(main), 100 * p, round(1 / p), why))
q = list(csv.DictReader(open(os.path.join(here, 'packed.csv')))); mid = lambda v: sorted(v)[len(v) // 2]; print('share of stars within the best 10 km/s, middle group: listed %.2f, mixed %.2f' % tuple(mid([float(x[c]) for x in q if x[c]]) for c in ('listed_group', 'mixed_group')))
