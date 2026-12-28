"""Works out the numbers of this follow-up again from spectra.csv, which lies beside it. Python 3 only, no network, under a second.
It stops with an error if a number of the page's two tables doesn't fit. It does not measure the spectra again."""
import csv, os
from datetime import date

rows = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spectra.csv'))))
centers = list(dict.fromkeys(r['center'] for r in rows))
f = lambda r, c: float(r[c])
day = lambda r: date.fromisoformat(r['day'])
third = [r for r in rows if r['spectrum'] == 'third']
bad = sum(r['field_rating'] == 'bad' for r in third)
print(f"{len(centers)} centers, {len(third)} newer Sloan spectra, {bad} of them from fields rated 'bad'")
assert (len(centers), len(third), bad) == (5, 10, 8)

WANT = {'CGCG 035-084': 'old', 'SDSS J130007.29+084154.9': 'old', 'CGCG 039-121': 'DESI', 'SDSS J115953.39+051329.9': 'DESI', 'SDSS J141733.52+114436.9': 'DESI'}
PROGRAMS = (('ours', 'red'), ('check 1', 'red_check_1'), ('check 2', 'red_check_2'))
# the red humps as the page has them: all spectra by our program, then old, DESI and last by the two checks
PAGE = {'CGCG 035-084': ((26, 61, 38, 47, 16), (27, 64, 22), (16, 39, 15)), 'SDSS J130007.29+084154.9': ((50, 13, 48), (52, 18, 55), (32, 13, 26)),
        'CGCG 039-121': ((1, 151, 85, 86), (6, 202, 115, 118), (4, 62, 39, 38)), 'SDSS J115953.39+051329.9': ((15, 232, 144, 151), (21, 251, 148, 168), (12, 62, 60, 58)),
        'SDSS J141733.52+114436.9': ((54, 12, 27, 25), (59, 15, 23, 21), (17, 7, 11, 13))}
apart = []
for c in centers:
    mine = [r for r in rows if r['center'] == c]; old, desi, new = mine[0], mine[1], mine[2:]
    last = [r for r in new if r['day'] == new[-1]['day']]
    print(f"\n{c}: {old['day']}, {desi['day']}, {', '.join(r['day'] for r in new)}")
    print(f"  DESI to last spectrum: {(day(last[0]) - day(desi)).days / 365.25:.2f} years; first to last: {(day(last[0]) - day(old)).days / 365.25:.2f} years")
    for (name, col), page in zip(PROGRAMS, PAGE[c]):
        values = [f(r, col) for r in (mine if col == 'red' else [old, desi] + last)]
        assert len(values) == len(page) and all(abs(x - p) < 0.51 for x, p in zip(values, page)), (c, name, values, page)
        a, b = f(old, col), f(desi, col); v = [f(r, col) for r in last]
        side = ['old' if abs(x - a) < abs(x - b) else 'DESI' for x in v]
        print(f"  red hump, {name:7}: {a:.1f} -> {b:.1f} -> {' and '.join(f'{x:.1f}' for x in v)}; last one nearer to: {', '.join(side)}; against old {', '.join(f'{x / a:.2f}' for x in v)}, against DESI {', '.join(f'{x / b:.2f}' for x in v)}")
        if (c, name) != ('SDSS J141733.52+114436.9', 'check 2'): assert set(side) == {WANT[c]}, (c, name, side)
    print(f"  blue-green hump, our program: {old['blue_green']} -> {desi['blue_green']} -> {' and '.join(r['blue_green'] for r in last)}")
    print(f"  our rule: against the old spectrum {', '.join(r['rule_against_old'] for r in last)}; against DESI's {', '.join(r['rule_against_desi'] for r in last)}")
    for d in dict.fromkeys(r['day'] for r in new):
        p = [r for r in new if r['day'] == d]
        if len(p) == 2: apart.append((abs(f(p[0], 'red') - f(p[1], 'red')), abs(f(p[0], 'blue_green') - f(p[1], 'blue_green'))))

g = [r for r in rows if r['center'] == 'CGCG 035-084']
lost = [1 - f(r, 'red') / f(g[1], 'red') for r in g[2:4]]
print(f"\nCGCG 035-084 two months after DESI: red hump lower by {100 * min(lost):.0f} and {100 * max(lost):.0f} in 100")
s = [r for r in third if r['center'].startswith('SDSS J1300')][0]
assert round(f(s, 'third_red_in_desi_light') / f(s, 'desi_red_in_its_own_light'), 1) == 3.5
print(f"SDSS J130007.29+084154.9, third spectrum directly against DESI's: {f(s, 'desi_red_in_its_own_light')} -> {f(s, 'third_red_in_desi_light')} +- {f(s, 'third_red_in_desi_light_error')}, {f(s, 'third_red_in_desi_light') / f(s, 'desi_red_in_its_own_light'):.1f} times")
print(f"Two spectra of one day differ by up to {max(a for a, _ in apart):.0f} in the red hump and {max(b for _, b in apart):.0f} in the blue-green one ({len(apart)} pairs)")
print(f"Errors of the red hump in the third spectra: {min(f(r, 'red_error') for r in third)} to {max(f(r, 'red_error') for r in third)}; signal {min(int(r['signal']) for r in third)} to {max(int(r['signal']) for r in third)}")
assert (day(g[-1]) - day(g[1])).days < 456 and [round(100 * x) for x in sorted(lost)] == [22, 38] and len(apart) == 4 and round(max(a for a, _ in apart)) == 9
print("All checks passed.")
