"""Recompute every number in the text from rows.csv and control.csv. Offline, standard library only."""
import collections, csv, math, os, re
D = os.path.dirname(os.path.abspath(__file__))
def read(f):
    with open(os.path.join(D, f), encoding='utf-8') as h: return list(csv.DictReader(h))
def sep(a, b, c, d):
    a, b, c, d = (math.radians(float(x)) for x in (a, b, c, d))
    return math.degrees(2*math.asin(math.sqrt(math.sin((d-b)/2)**2 + math.cos(b)*math.cos(d)*math.sin((c-a)/2)**2)))
rows = read('rows.csv')
for r in rows:                     # two supports or more, and no place taken from a guess
    if r['status'] == 'counted': assert len(r['supports'].split(';')) >= 2, r['variable']
by = collections.defaultdict(list)
for r in rows: by[r['status']].append(r)
c = by['counted']
print('rows flagged', len(rows), ' counted', len(c), 'on', len({r['variable'] for r in c}), 'variables',
      ' open', len(by['open']), ' borderline', len(by['dropped (borderline)']))
kinds = collections.Counter(r['kind'] for r in c); print('kinds', dict(kinds))
print('counted by catalogue', dict(collections.Counter(r['written'].split()[0] for r in c).most_common()))

for r in rows:                     # offsets with a written position are recomputed
    if r['written_ra']:
        d = sep(r['ra'], r['dec'], r['written_ra'], r['written_dec'])
        assert abs(d - float(r['offset_deg'])) < 0.02, (r['variable'], d)
assert all(float(r['offset_deg']) > 1.05 for r in c)

def parts(n):
    m = re.match(r'(BD|CoD|CD|CPD)\s*([+-])\s*(\d\d)\s+0*(\d+)', n)
    if m: return m[2] + m[3] + m[4].zfill(5)
    p = n.split()[0]; x = re.sub(r'\s', '', n[len(p):])
    if p == 'GSC': x = x.replace('-', '.')
    return x.zfill({'Hip': 6, 'HIP': 6, 'BS': 5, 'HR': 5, 'SAO': 6}.get(p, 0))
for r in c:                        # a fitting name differs by one character or one swap
    if r['name_that_fits']:
        x, y = parts(r['written']), parts(r['name_that_fits'])
        d = [i for i in range(len(x)) if x[i] != y[i]]
        assert len(x) == len(y) and (len(d) == 1 or (len(d) == 2 and d[1] == d[0] + 1 and x[d[0]] == y[d[1]] and x[d[1]] == y[d[0]])), r['written']
        assert (r['kind'] == 'sign') == (len(d) == 1 and x[d[0]] in '+-')
print('with a fitting name shown', sum(bool(r['name_that_fits']) for r in c))
print('same name given to two variables in the file:', [(r['written'], r['variable']) for r in c if 'name of' in r['supports'] and '(SIMBAD)' not in r['supports']])
print('written name belongs to another known variable:', sum('name of' in r['supports'] for r in c))
bd = [r for r in c if r['written'].startswith('BD +') and float(r['dec']) < -1 and (r['kind'] == 'sign' or r['kind'].startswith('plus'))]
print('BD plus sign on a southern star', len(bd), ' largest offset', max(float(r['offset_deg']) for r in c))
print('SIMBAD ties the written name to the variable:', [r['written'] for r in c if r['simbad_ties_written_name_to_variable'] == 'yes'])
for r in read('control.csv'): print(' ', r['check'], r['names'], r['agree'])
