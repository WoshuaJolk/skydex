#!/usr/bin/env python3
"""Counts the numbers of this follow-up again from the attached tables. Plain Python, no packages, loads nothing. A few seconds."""
import csv, os
from math import exp, hypot
HERE = os.path.dirname(os.path.abspath(__file__))
read = lambda n: list(csv.DictReader(open(os.path.join(HERE, n + '.csv'))))
bad = 0


def say(what, counted, text):
    global bad
    ok = counted == text; bad += not ok; print(f"{'ok ' if ok else 'BAD'} {what}: {counted}" + ('' if ok else f' (text: {text})'))


def median(v):
    v = sorted(v); return (v[len(v) // 2] + v[(len(v) - 1) // 2]) / 2


print('1. The redshift')
BANDS = ['f090w', 'f115w', 'f150w', 'f200w', 'f210m', 'f277w', 'f300m', 'f356w', 'f410m', 'f444w']
WAVE = [.90, 1.154, 1.50, 1.99, 2.095, 2.76, 2.99, 3.57, 4.08, 4.40]
spectra = [{k: float(v) for k, v in r.items()} for i in (1, 2) for r in read(f'spectra_colors_{i}')]
knots = {(r['knot'], r['pictures'], r['filter']): (float(r['nJy']), float(r['error_nJy'])) for r in read('knots')}
say('real spectra', len(spectra), 11846)
for knot, table in (('north', (101, 181, 70, 59, 58)), ('south', (155, 281, 90, 81, 72))):
    say(f'{knot} knot, F150W F200W F210M F277W F300M', tuple(int(knots[knot, '2025', f][0] + .5) for f in BANDS[2:7]), table)
say('F200W over F210M', tuple(round(knots[k, '2025', 'f200w'][0] / knots[k, '2025', 'f210m'][0], 1) for k in ('north', 'south')), (2.6, 3.1))
edge = {'F200W': 1.755, 'F210M': 1.992, 'F277W': 2.422}                # half of the light passes from here on, micrometers (JWST User Documentation)
say('oxygen (500.8 nm in space) in F200W, below F210M', (round(edge['F200W'] / .50082 - 1, 2), round(edge['F210M'] / .50082 - 1, 2)), (2.50, 2.98))
say('hydrogen (656.5 nm in space) below F277W', round(edge['F277W'] / .65646 - 1, 2), 2.69)
say('oxygen at 3.25 falls into F210M (1.992 to 2.201), micrometers', round(.50082 * 4.25, 2), 2.13)
strong = sorted(s['z'] for s in spectra if s['f200w'] / s['f210m'] >= 2.6); say('spectra with F200W/F210M of 2.6 or more, redshifts', (len(strong), round(strong[0], 2), round(strong[-1], 2)), (20, 2.52, 2.94))


def smooth(v, sigma):
    r = int(4 * sigma + .5); w = [exp(-.5 * (i / sigma) ** 2) for i in range(-r, r + 1)]; n = len(v)
    at = lambda i: v[-i - 1] if i < 0 else v[2 * n - 1 - i] if i >= n else v[i]
    return [sum(q * at(i + j - r) for j, q in enumerate(w)) / sum(w) for i in range(n)]


BINS = 131; which = lambda z: min(max(int((z - .5) / .05), 0), BINS - 1)
many = [0.] * BINS
for s in spectra: many[which(s['z'])] += 1
many = [max(v, 2.) for v in smooth(many, 1.5)]
for knot, predicted in (('north', (130, 80, 124)), ('south', (205, 109, 175))):
    F, E = zip(*(knots[knot, '2025', f] for f in BANDS)); chi = []; guess = []
    for s in spectra:
        best = (1e9, 0)
        for p in (-1, -.5, 0, .5, 1):
            m = [s[f] * (w / 2) ** p for f, w in zip(BANDS, WAVE)]; k = sum(a * b / e ** 2 for a, b, e in zip(m, F, E)) / sum(a * a / e ** 2 for a, e in zip(m, E))
            best = min(best, (sum((b - k * a) ** 2 / e ** 2 for a, b, e in zip(m, F, E)), k * s['f150w2'] * (1.67 / 2) ** p))
        chi.append(best[0]); guess.append(best[1])
    low = min(chi); q = [0.] * BINS
    for s, c in zip(spectra, chi): q[which(s['z'])] += exp(-(c - low) / 2)
    q = [a / b for a, b in zip(q, many)]; q = [v / sum(q) for v in q]; order = sorted(range(BINS), key=lambda i: -q[i]); keep = []; got = 0
    while got < .95: keep.append(order[len(keep)]); got += q[keep[-1]]
    keep.sort(); say(f'{knot} knot, 95 percent range in one piece', (keep[-1] - keep[0] == len(keep) - 1, round(.5 + .05 * keep[0], 2), round(.55 + .05 * keep[-1], 2)), (True, 2.50, 2.65))
    t = smooth(q, 1.); say(f'{knot} knot, best redshift (middle of its step of 0.05)', round(.525 + .05 * t.index(max(t)), 3), 2.575)
    f = lambda lo, hi: round(min((c, g) for s, c, g in zip(spectra, chi, guess) if lo <= s['z'] < hi)[1])
    say(f'{knot} knot in F150W2: predicted at 2.50 to 2.65, at 3.0 to 3.5, measured', (f(2.5, 2.65), f(3.0, 3.52), round(knots[knot, '2024', 'f150w2'][0])), predicted)
t = read('spectra_test'); n = sum(r['true_inside'] == 'yes' for r in t); say('test spectra, true redshift inside the range', (n, len(t)), (128, 132))
t = {}
for r in read('known_sources'): t.setdefault(r['image'].split('.')[0], set()).add(r['right'])
say('sources with known redshift, right in all their images', (len(t), sum(v == {'yes'} for v in t.values())), (4, 3))
say('F435W over F606W', tuple(round(knots[k, 'Hubble', 'f435w'][0] / knots[k, 'Hubble', 'f606w'][0], 2) for k in ('north', 'south')), (.67, .68))
udf = [(float(r['z']), float(r['f435w_f606w'])) for r in read('udf_colors')]
for lo, hi, text in ((2.5, 2.65, (13, 19)), (3.2, 3.5, (1, 44))):
    v = [c for z, c in udf if lo <= z < hi]; say(f'Ultra Deep Field, {lo} to {hi}: at least 0.64', (sum(c >= .64 for c in v), len(v)), text)


print('2. The lens model')
far = {(r['lens_map'], r['frame'], r['source_redshift']): (float(r['A_to_B_arcsec']), float(r['end_knots_arcsec'])) for r in read('far_galaxy')}
for z, text in (('2.58', (.15, .31)), ('3.25', (.11, .26))): say(f'glafic v2 at {z}: A to B, end knots', far['glafic_v2', 'as it is', z], text)
say('end knots over A to B, all redshifts, map moved or not: at least', round(min(b / a for k, (a, b) in far.items() if k[0] == 'glafic_v2'), 1), 2.0)
print("3. B's mirror image")
points = read('points'); light = lambda what, picture='f322w2', lined='yes': [float(r['light_nJy']) for r in points if (r['picture'], r['lined_up'], r['what']) == (picture, lined, what)]
a, b = light('A')[0], light('B')[0]; say("B's share of A; the page's", (round(b / a, 2), round(118.0 / 397.2, 2)), (.29, .30)); say('B, nJy', round(b), 117)
most = max(float(r['brightest_point_across_the_arc_nJy']) for r in read('scan') if (r['picture'], r['lined_up']) == ('f322w2', 'yes')); say('whole southern half, nJy', round(most), 9)
v = light('planted point as bright as B'); say('planted points back within 25 percent', (sum(abs(q / b - 1) < .25 for q in v), len(v)), (20, 20))
m = next(r for r in points if r['what'] == "B's mirror place"); say('mirror place on the sky', (round(88.36940 - float(m['x_west_arcsec']) / 3600 / .831909, 5), round(-33.70500 + float(m['y_north_arcsec']) / 3600, 5)), (88.36963, -33.70557))
delays = read('delays'); run = lambda second, z='2.58': [float(r['days_first_before_second']) for r in delays if (r['first'], r['second'], r['source_redshift']) == ('B', second, z)]
d = run("B's mirror place"); say('twin at the mirror place, days later', (min(d), max(d)), (8.5, 10.8)); own = [q / 3.58 for q in (min(d), max(d))]; say("in the galaxy's own time", tuple(round(q, 1) for q in own), (2.4, 3.0))
age = lambda q, share=1.: q / (1 - (9 / 117 / share) ** .5)            # light grows as time squared, the twin has less than 9 of 117; share: its magnification against B's
say('B younger than, days (twin magnified like B, or 0.7 of it)', (round(age(own[0]), 1), round(age(own[1], .7), 1)), (3.3, 4.5))
d = run("B's second image in this map"); say("twin at glafic's own place, days later", (round(min(d)), round(max(d))), (35, 47)); say('B younger than, days (the same)', (round(age(min(d) / 3.58)), round(age(max(d) / 3.58, .7))), (14, 20))
o = {r['place']: float(r['brightest_point_nJy']) for r in read('outer_check')}; say("at glafic's own place, nJy", round(max(v for k, v in o.items() if k.startswith('glafic'))), 9)
image = {(r['frame'], r['point']): float(r['image_north_arcsec']) for r in read('images') if (r['lens_map'], r['source_redshift']) == ('glafic_v2', '2.58')}     # the last one is the second image
say("glafic's second images of B and of the northern knot lie south of the southern knot (-2.61)", all(image[f, p] < -2.61 for f in ('as it is', 'moved') for p in ('B', 'northern knot')), True)


def planck(t, um):
    x = 14387.77 / um / t; return um ** -3 / (exp(x) - 1)


lo, hi = 2000., 20000.
while hi - lo > 1:
    t = (lo + hi) / 2; lo, hi = (t, hi) if planck(t, 1.672 / 3.58) / planck(t, 3.247 / 3.58) < 34.8 / 118.0 else (lo, t)
say("hot body with B's color, degrees", round(lo, -2), 4700)
blind = read('f150w2_test'); near = [r for r in blind if r['what'] == 'planted point' and 15 <= float(r['planted_nJy']) <= 25]
say('test without names: planted points of 15 to 25 nJy, found', (len(near), sum(r['counts_as_found'] == 'yes' for r in near)), (14, 10))
say("point at B's mirror place in F150W2, nJy", {round(float(r['found_nJy'])) for r in blind if r['what'] == "B's mirror place"}, {14})
say('lines at 2.58: oxygen, hydrogen, micrometers', (round(.50082 * 3.58, 2), round(.65646 * 3.58, 2)), (1.79, 2.35)); say('hydrogen in F150W2 (to 2.38), after F210M (to 2.201), before F277W (from 2.422)', 2.201 < .65646 * 3.58 < 2.38, True)
print('All numbers agree.' if not bad else f'{bad} numbers differ.'); raise SystemExit(bool(bad))
