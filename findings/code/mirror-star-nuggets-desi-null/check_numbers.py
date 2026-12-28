"""Recomputes numbers quoted in the entry from the attached tables. Standard library only: python3 check_numbers.py
The README lists the quoted numbers that these tables cannot give."""
import csv
from collections import Counter
from statistics import median


def table(name):
    return list(csv.DictReader(open(name)))


sn = table('searched_stars_sn.csv')
total = sum(int(r['stars']) for r in sn)
good = sum(int(r['stars']) for r in sn if int(r['sn_from']) >= 5)
print(f'stars searched: {total}; with S/N above 5 per 2 A pixel: {good / total:.3f}')

stars = table('passing_stars.csv')
print('stars that passed a rule:', len(stars), dict(Counter(s['class'] for s in stars)))
print('source of the class, cataclysmic variables:', dict(Counter(s['class_source'].split(';')[0] for s in stars if s['class'] == 'CV')))
largest = max(float(s['misfit_removed']) for s in stars)
print('largest share of the misfit removed by a nugget model:', largest)
print('the same with models allowed to move at up to 600 km/s:', max(float(s['misfit_removed_moving']) for s in stars))
cv = [s for s in stars if s['class'] == 'CV']
wide = [s for s in cv if float(s['ha_fwhm_km_s'] or 0) > 400]
print('cataclysmic variables with H-alpha wider than 400 km/s:', len(wide), 'of', len(cv))
for s in cv:
    if s not in wide:
        print('   not wider:', s['name'], 'width', s['ha_fwhm_km_s'], 'km/s, H-alpha', s['ha_ew'], 'A')

plants = table('recovery_models.csv')
key = lambda r: (r['M_G'], r['bp_rp'])
models = sorted({key(r) for r in plants}, key=lambda k: float(k[0]))
print('different models planted:', len(models), '; plants:', sum(int(r['planted']) for r in plants))
for low, high in ((3, 5), (5, 8), (8, 12), (12, 999)):
    q = [r for r in plants if low <= int(r['sn_from']) and int(r['sn_to']) <= high]
    one = [sum(int(r['recovered']) for r in q if key(r) == k) / sum(int(r['planted']) for r in q if key(r) == k) for k in models]
    print(f'planted, S/N {low}-{high}: {sum(int(r["planted"]) for r in q)}, recovered {sum(int(r["recovered"]) for r in q) / sum(int(r["planted"]) for r in q):.3f}; single models {min(one):.2f} to {max(one):.2f}')
print(f'recovered plants whose misfit is removed better than in any real star: {sum(int(r["misfit_above_0p548"]) for r in plants) / sum(int(r["recovered"]) for r in plants):.3f}')
w = table('planted_widths.csv')
print('recovered 3 A plants with a measured width:', sum(int(r['measured']) for r in w), '; models with more than 90% of them above 400 km/s:', sum(int(r['above_400']) > .9 * int(r['measured']) for r in w),
      '; plants above 400 km/s:', sum(int(r['above_400']) for r in w), ', of these with no more misfit removed than the real stars:', sum(int(r['above_400_and_misfit_removed_below_0p548']) for r in w))
m = table('planted_moving.csv')
add = lambda c: sum(int(r[c]) for r in m)
print(f"moving plants: {add('planted')}, recovered {add('recovered')}, share with more than 61.3% of the misfit removed {add('misfit_removed_above_0p613') / add('recovered'):.3f}; H-alpha measured {add('ha_measured')}, wider than 400 km/s {add('ha_above_400')}, of these with at most 61.3% removed {add('ha_above_400_and_misfit_removed_at_most_0p613')}")
m = table('planted_moved_step.csv')
print('step moved, test with', len({key(r) for r in m}), 'models at S/N 5-20:')
for case in ('published', 'moved', 'moved_half'):
    for width in ('3', '8'):
        q = [r for r in m if r['case'] == case and r['line_width_A'] == width]
        planted, found, fits = [sum(int(r[c]) for r in q) for c in ('planted', 'recovered', 'recovered_misfit_removed_above_0p62')]
        rare = sum(int(r['recovered']) < .05 * int(r['planted']) for r in q)
        print(f'   {case}, {width} A lines: {found} of {planted} found ({found / planted:.3f}), of these with more than 62% of the misfit removed {fits / found:.3f}; models found in under 5%: {rare}')

limits = table('limits.csv')
use = [m for m in limits if m['limit_uniform']]
print('models with a limit:', len(use), 'of', len(limits), '; without:', [(m['M_G'], 'recovered', m['recovered_above_sn5']) for m in limits if not m['limit_uniform']])
for low, high in ((6, 8), (8, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15)):
    q = [m for m in use if low < float(m['M_G']) <= high]
    u, d = [[float(m[c]) for m in q] for c in ('limit_uniform', 'limit_disc300')]
    outside = [m['in_desi_white_dwarf_cut'] == 'False' for m in q]
    weakest = q[u.index(max(u))]['in_desi_white_dwarf_cut'] == 'False'
    print(f'M_G {low}-{high}: {len(q)} models ({sum(outside)} outside the white dwarf selection{", among them the weakest" if weakest else ""}), limit {min(u):.2e} to {max(u):.2e}, median {median(u):.2e}; 300 pc disc: median {median(d):.2e}')
for name in ('uniform', 'disc300'):
    for text, q in (('all', use), ('M_G above 10', [m for m in use if float(m['M_G']) > 10])):
        r = [float(m[f'limit_{name}_second']) / float(m[f'limit_{name}']) for m in q]
        print(f'second calculation / first, {name}, {text}: {min(r):.2f} to {max(r):.2f}')
