"""Recomputes the numbers of the entry from the attached tables. Python only, no downloads: python3 check_numbers.py"""
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); rows = lambda f: list(csv.DictReader(open(os.path.join(D, f))))
every, o4c = rows('all_triggers.csv'), rows('o4c_triggers.csv'); LVK, OURS = 29, 43

print('Triggers seen by two or more pipelines')
many = {}
for r in ('O4a', 'O4b', 'O4c'):
    k = [int(x['pipelines']) for x in every if x['run'] == r]; many[r] = (sum(n >= 2 for n in k), len(k)); print(f'  {r}: {many[r][0]} of {many[r][1]} = {100 * many[r][0] / many[r][1]:.1f}%')
early = (many['O4a'][0] + many['O4b'][0]) / (many['O4a'][1] + many['O4b'][1]); print(f'  O4a+O4b share {100 * early:.1f}%: that would give {early * len(o4c):.0f} in O4c')

LABEL = dict(share_highest_p_astro='highest p_astro', share_sum_p_astro='sum of p_astro', share_sum_log_far='sum of log(1/FAR)', share_forest='random forest', share_boosted='boosted trees', share_logistic='logistic model', share_second_o4c='second code, trained on O4c', share_second_o4ab='second code, trained on O4a+O4b')
print('Best k of 1,322: share of simulated weak signals scoring at least as high (real mergers expected if 29 / 43 are in the list)')
for c, name in LABEL.items():
    v = sorted(float(x[c]) for x in o4c); print(f'  {name:32s}', '   '.join(f'best {k}: {100 * v[k - 1]:4.1f}% ({LVK * v[k - 1]:.1f} / {OURS * v[k - 1]:.1f})' for k in (3, 6, 13, 40, 132)))
print('Chance of each of the best 6 if 29 are real, by scoring:', ', '.join(f'{LVK * sorted(float(x[c]) for x in o4c)[5] / 6:.2f}' for c in list(LABEL)[3:]))

print('O4c triggers among the best 13 in all eight scorings, with their place in each')
place = {}
for c in list(LABEL)[3:] + ['pooled_rank_forest', 'pooled_rank_boosted', 'pooled_rank_logistic']:
    v = {x['name']: float(x[c]) for x in o4c}
    for n in v: place.setdefault(n, []).append(1 + sum(u < v[n] for u in v.values()))
info = {x['name']: x for x in o4c}
for n in sorted(place, key=lambda n: max(place[n])):
    if max(place[n]) <= 13 or n == 'GW251011_094556':
        x = info[n]; print(f"  {n} {x['superevent']:10s} pipelines {x['pipelines']}, highest p_astro {x['highest_p_astro']}, places {place[n]}" + ('' if max(place[n]) <= 13 else '   (not in all eight)'))
x = info['GW251011_094556']; print('Chirp masses (detector frame, solar masses; GstLAL, MBTA, PyCBC) and lowest false-alarm rate per year')
for n in [n for n in sorted(place, key=lambda n: max(place[n])) if max(place[n]) <= 13] + ['GW251011_094556']: print(' ', n, [info[n]['chirp_mass_' + p] or '-' for p in ('gstlal', 'mbta', 'pycbc')], round(365.25 * float(info[n]['lowest_far_per_day'])))
print('GW251011_094556 among all', len(every), 'triggers of O4a+O4b+O4c:', [x['pooled_rank_' + m] for m in ('forest', 'boosted', 'logistic')])

print('The planned model (calibrated on O4a+O4b): triggers with a chance of one half or more in both of its versions')
for t in ('43', '29'): print(f"  if {t} are real: {sum(min(float(x['planned_chance_trees_' + t]), float(x['planned_chance_logistic_' + t])) >= .5 for x in o4c)}")

print('Outside test: 36 O4a events judged from strain by Williams and Williams (arXiv:2611.16985). AUC: 1 = perfect order, 0.5 = chance')
ev = [x for x in rows('outside_test.csv') if x['verdict'] != 'unclear']; good, bad = ([x for x in ev if (x['verdict'] == 'pass') == g] for g in (True, False)); print(f'  {len(good)} pass, {len(bad)} noise or glitch')
def auc(f): return sum((f(g) > f(b)) + .5 * (f(g) == f(b)) for g in good for b in bad) / len(good) / len(bad)
for name, f in {'planned model, trees': lambda x: float(x['planned_trees']), 'planned model, logistic': lambda x: float(x['planned_logistic']), 'highest p_astro': lambda x: float(x['highest_p_astro']), 'lowest false-alarm rate': lambda x: -float(x['lowest_far_per_day']),
                'random forest (repeat, not planned)': lambda x: float(x['score_forest']), 'boosted trees (repeat, not planned)': lambda x: float(x['score_boosted']), 'logistic model (repeat, not planned)': lambda x: float(x['score_logistic'])}.items(): print(f'  {name:38s} {auc(f):.2f}')
