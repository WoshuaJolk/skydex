#!/usr/bin/env python3
"""Recomputes the numbers of four-leads-in-roman-images.md from the tables beside this file. Python 3, no packages, offline.
It does not repeat the fits or the search (see README.md)."""
import csv, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); text = open(os.path.join(H, '..', '..', 'four-leads-in-roman-images.md'), encoding='utf8').read(); front, body = text.split('\n---\n', 1)
R = lambda n: list(csv.DictReader(open(os.path.join(H, n), encoding='utf8'))); bad = []
def ok(c, t):
    print('ok  ' if c else 'FAIL', t)
    if not c: bad.append(t)
O = {r['id']: r for r in R('orbits.csv')}; V = {r['id']: r for r in R('coverage.csv')}; F = [r for r in R('found.csv') if r['place'] == 'predicted']; X = R('exposures.csv'); P = R('tp362.csv'); lead = [i for i in O if i[0] == 'R']; ctl = ['C018', 'C059']
ok(lead == ['R-m2_10-13', 'R-m2_10-15', 'R-m2_10-20', 'R-m2_10-21'] and all(c in O for c in ctl), 'four candidates, two controls')
ok(all(float(O[i]['chi2']) < 2 * int(O[i]['dof']) for i in O), 'every fit is good'); ok(all(float(O[i]['huang_minus_ours_arcsec']) < 2 for i in lead), "our places agree with the author's within 2 arcsec")
ok(all(float(V[i]['search_radius_arcmin']) > 1.05 * float(O[i]['radius99_9_arcmin']) for i in O), 'the area holds 99.9 per cent of the orbits'); ok(all(int(V[i]['fewest_epochs_any_orbit']) == 6 == int(V[i]['epochs_at_best_place']) for i in O), 'every orbit is covered in 6 epochs')
for i in O: x = [r for r in X if r['id'] == i]; ok(len(x) == int(V[i]['exposures_at_best_place']) and len({r['epoch'] for r in x}) == 6, f'{i}: {len(x)} exposures listed, 6 epochs')
hit = {i: [r for r in F if r['id'] == i] for i in O}
ok(all(len(hit[c]) == 1 and hit[c][0]['exposures'] == hit[c][0]['exposures_covering'] and hit[c][0]['epochs'] == '6' for c in ctl), 'each control found once, in every exposure')
tp = hit['R-m2_10-13']; ok(not any(hit[i] for i in lead[1:]) and len(tp) == 1 and abs(float(tp[0]['mag_ab']) - 22.5) < .1, 'nothing at the candidates, except 2015 TP362 (magnitude 22.5) near R-m2_10-13')
ok(min(float(r['detection_minus_tp362_arcmin']) for r in P) > 60 and len(P) == 5, '2015 TP362 was more than a degree away')
u = [i for i in lead if O[i]['brightest_u']]; ok(u == [i for i in lead if i != 'R-m2_10-15'] and all(float(O[i]['brightest_u']) < float(O[i]['brightest_other']) for i in u), 'three links with a u detection brighter than all others')
Q = [{k: float(v) for k, v in r.items()} for r in R('recovery.csv')]; share = lambda a, b: 100 * sum(r['found_in_3_or_more_epochs'] for r in Q if a <= r['mag_f087_from'] < b) / sum(r['planted'] for r in Q if a <= r['mag_f087_from'] < b); s = share(23.5, 24.5); ok(all(100 * r['found_in_3_or_more_epochs'] / r['planted'] > 96 for r in Q if r['mag_f087_from'] < 26.5), 'above 96 per cent in every bin down to 26.5')
a, b = hit['C018'][0], hit['C059'][0]; d = lambda r: f"{float(r['from_prediction_arcsec']):.{0 if float(r['from_prediction_arcsec']) >= 1 else 1}f}"
T = [f"| {i} | {float(O[i]['v_mag']):.1f} | {float(V[i]['search_radius_arcmin']):.1f} arcmin | {V[i]['epochs_at_best_place']} | no |" for i in lead] + [f'found {s:.0f} per cent of planted objects of magnitude 23.5 to 24.5, and nearly as many down to 26.5', f"turn up {d(a)} and {d(b)} arcsec from the predicted place, in all {a['exposures']} and {b['exposures']} exposures"]
for t in T: ok(t in body, t)
for t in (f'0 of 4, in 6 epochs (pass and filter) each', f"2 of 2, in all {a['exposures']} and {b['exposures']} exposures", f'{s:.0f} per cent (planted in the source lists, not in the images)'): ok(t in front, t)
rest = body
for t in T: rest = rest.replace(t, '')
rest = re.sub(r'\]\([^)]*\)|R-m2_10-\d\d|\(not -15\)|C018|C059|XMM\d\d[AB]|2015 TP362', '', rest); left = re.findall(r'\d[\d.]*\d|\d', rest); want = ['276', '129', '24', '4', '2026', '1400']; ok(left == want, f'the remaining numbers on the page are {want}: {left}')
for t in ('title: "Four of the 276 candidates', 'images of 23-25 December 2026 at magnitude 24.'): ok(t in front, t)
for t in ('Three of the four links (not -15)', 'It was more than a degree away'): ok(t in body, t)
print('ALL OK' if not bad else f'{len(bad)} FAILED'); sys.exit(bool(bad))
