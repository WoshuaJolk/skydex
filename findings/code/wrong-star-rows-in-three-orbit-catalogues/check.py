"""Recompute every number in the text from the csv files here. Offline, standard library only."""
import csv, math, os, random
D = os.path.dirname(os.path.abspath(__file__))
def read(f):
    with open(os.path.join(D, f), encoding='utf-8') as h: return list(csv.DictReader(h))
def sep(a, b, c, d):  # arcsec
    a, b, c, d = (math.radians(float(x)) for x in (a, b, c, d))
    return math.degrees(2*math.asin(math.sqrt(math.sin((d-b)/2)**2 + math.cos(b)*math.cos(d)*math.sin((c-a)/2)**2)))*3600
LIMIT = {'HIP': 60, 'HD': 600, 'GCVS': 60}
rows = read('rows.csv')
for c in ('ORB6', 'SB9', 'MSC'):
    n = {r['key'] + r['discoverer'] for r in rows if r['catalogue'] == c and r['kind'] == 'number'}
    p = {r['key'] + r['discoverer'] for r in rows if r['catalogue'] == c and r['kind'] == 'position'}
    print(c, 'rows with a wrong number', len(n), ' rows with a wrong position', len(p), ' both', len(n & p))
orb_rows = {(r['key'], r['discoverer']) for r in rows if r['catalogue'] == 'ORB6'}
print('ORB6 table rows (a row is one pair):', len(orb_rows), ' SB9 systems:', len({r['key'] for r in rows if r['catalogue'] == 'SB9'}),
      ' MSC components:', len({(r['key'], r['discoverer']) for r in rows if r['catalogue'] == 'MSC'}),
      ' total', len({(r['catalogue'], r['key'], r['discoverer']) for r in rows}))

# each listed value is away from the row; each replacement is at the row
for r in rows:
    pos = (r['row_ra'], r['row_dec'])
    if r['value_ra']:
        d = sep(*pos, r['value_ra'], r['value_dec'])
        assert d > LIMIT[r['field']], (r['key'], r['field'], d)
    if r['right_ra']:
        assert sep(*pos, r['right_ra'], r['right_dec']) <= LIMIT[r['right_value'].split()[0] if r['right_value'].startswith(('HD ', 'HIP ')) else r['field']], r['key']
num = [r for r in rows if r['kind'] == 'number']
assert all(r['value_ra'] and r['right_ra'] for r in num)
wds = [sep(r['row_ra'], r['row_dec'], r['wds_ra'], r['wds_dec']) for r in num if r['catalogue'] == 'ORB6']
print('ORB6 number rows: row position within', round(max(wds)), 'arcsec of the WDS position, all', len(wds))
g = [r for r in rows if r['discoverer'] == 'GAA5'][0]
print('GAA 5 row position is', round(sep(g['row_ra'], g['row_dec'], g['wds_ra'], g['wds_dec'])/3600, 1), 'degrees from its WDS position')

print('pairs whose fitting number stands in the ORB6 master file with another orbit:', sum(r['fits_in_master'] == 'yes' for r in rows))

# SB9 positions: put a lost leading zero back (04.79 s written as 47.9 s, 06.7 arcsec as 67 arcsec)
def lost_zero(r):
    """arcsec between the row and the star's position once seconds under 10 are multiplied by ten"""
    ra, de = float(r['value_ra']), float(r['value_dec'])
    if r['key'] == '4058': ra -= 5.4/3600/math.cos(math.radians(de))      # the row is for component B, 5.4 arcsec west (WDS)
    s, a = (ra/15*60 % 1)*60, (abs(de)*60 % 1)*60
    R = [ra] + ([ra + s*9/240] if s < 10 else []); A = [abs(de)] + ([abs(de) + a*9/3600] if a < 10 else [])
    return min(sep(r['row_ra'], r['row_dec'], x, math.copysign(y, de)) for x in R for y in A)
lz = [r for r in rows if r['slip'].startswith('leading zero')]
res = {r['key']: lost_zero(r) for r in lz}
print('SB9 positions explained by a lost zero:', len(lz), ' largest distance left', round(max(res.values()), 1), 'arcsec')
assert max(res.values()) < 4
small = [x for x in read('sb9_numbers.csv') if x['field'] == 'HIP' and x['key'] in ('4061', '4071', '4074')]
for x in small:
    r = dict(key=x['key'], row_ra=x['ra'], row_dec=x['dec'], value_ra=x['cat_ra'], value_dec=x['cat_dec'])
    print('  same slip, under the limit, not counted: SB9', x['key'], 'off by', round(sep(x['ra'], x['dec'], x['cat_ra'], x['cat_dec'])), 'arcsec, left', round(lost_zero(r), 1))

# kinds of slip (ORB6 and SB9 number rows)
from collections import Counter
print('slips:', dict(Counter(r['slip'] for r in num).most_common()))

# earlier copies of ORB6
h = [dict(x.split('=') for x in r['history'].split()) for r in num if r['catalogue'] == 'ORB6']
had = [x for x in h if 'right' in x.values()]
new = [x for x in had if x['2024-03'] == 'right']
old = [x for x in h if x['2020-08'] == 'same']
print('ORB6 number rows that had the right number in an archived copy:', len(had), ' still right in 2024-03, wrong in 2025-10:', len(new))
print('ORB6 number rows already wrong in the 2020-08 copy:', len(old), ' appeared later with the wrong number:', len(h) - len(had) - len(old))

# full pass and control
for f, cat in (('orb6_numbers.csv', 'ORB6'), ('sb9_numbers.csv', 'SB9'), ('msc_numbers.csv', 'MSC')):
    z = [x for x in read(f) if x['cat_ra']]
    missing = sum(not x['cat_ra'] for x in read(f))
    by = {}
    far, near = [], []
    for x in z:
        d = sep(x['ra'], x['dec'], x['cat_ra'], x['cat_dec'])
        ok = d <= LIMIT[x['field']]
        by[int(x['row'])] = by.get(int(x['row']), True) and ok
        if not ok: (far if d > 3600 else near).append((x['key'], x['field'], x['number'], d))
    print(f'{cat} full pass: {len(z)} numbers found in the catalogues ({missing} not found), {len(z)-len(far)-len(near)} agree '
          f'({100*(len(z)-len(far)-len(near))/len(z):.1f}%), {len(far)} more than 1 degree away, {len(near)} between the limit and 1 degree')
    print(f'{cat} rows with a number: {len(by)}, all numbers agreeing: {sum(by.values())} ({100*sum(by.values())/len(by):.1f}%)')
    k = random.Random(1).sample(sorted(by), 50)
    print(f'{cat} control, 50 random rows (seed 1): {sum(by[i] for i in k)} agree')
    keys = {r['key'] for r in rows if r['catalogue'] == cat}
    if cat == 'MSC':
        keys = {r['key'] + r['discoverer'] for r in rows if r['catalogue'] == cat} | {x['key'] for x in read('msc_not_counted.csv')}
    assert all(str(x[0]) in keys for x in far), 'a far number is missing from the table'
    print(f'{cat} disagreements under 1 degree not in the table:', sorted({f'{x[0]} {x[1]} {x[2]}' for x in near if str(x[0]) not in keys}))

print('\n12 largest distances:')
d = sorted(((sep(r["row_ra"], r["row_dec"], r["value_ra"], r["value_dec"])/3600, r) for r in num), key=lambda s: -s[0])
seen = []
for x, r in d:
    if r['value_in_row'] in [s[1]['value_in_row'] for s in seen]: continue
    seen.append((x, r))
    if len(seen) == 12: break
for x, r in seen:
    print(f"  {r['catalogue']} {r['key']} {r['discoverer']} {r['field']} {r['value_in_row']} -> {r['right_value']}  {x:.0f} deg  (number belongs to {r['value_object']})")
print('\nall checks passed')
