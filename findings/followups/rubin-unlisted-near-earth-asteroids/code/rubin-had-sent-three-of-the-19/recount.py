#!/usr/bin/env python3
"""Counts the numbers of this follow-up again. Plain Python, no packages, loads nothing.
Reads the attached tables and the page's own dots (findings/code/rubin-unlisted-near-earth-asteroids/detections.csv)."""
import csv, os
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(HERE, '..', '..', '..', '..', 'code', 'rubin-unlisted-near-earth-asteroids')
read = lambda *p: list(csv.DictReader(open(os.path.join(*p))))
nights, tracks, orbits, dots = read(HERE, 'nights.csv'), read(HERE, 'mpc_tracks.csv'), read(HERE, 'orbits.csv'), read(PAGE, 'detections.csv')
bad = 0


def say(what, counted, text):
    global bad
    ok = counted == text; bad += not ok; print(f"{'ok ' if ok else 'BAD'} {what}: {counted}" + ('' if ok else f' (text: {text})'))


print("Rubin's own measurement numbers")
owner = {d['measurement_id']: d['label'] for d in dots}; say('dots on the page', len(owner), 1852)
hit = Counter((owner[t['rubin_measurement_id']], t['track'], t['sent_utc'][5:10]) for t in tracks if t['rubin_measurement_id'] in owner)
say('dots of the page in the five tracks', sum(hit.values()), 331); say('asteroids', sorted({k[0] for k in hit}), ['NE01', 'NE11', 'NE17'])
total = {(n['asteroid'], n['track']): (n['date_utc'][5:], int(n['dots_on_page'])) for n in nights if n['track']}
table = {(a, *total[a, t], t, n, sent) for (a, t, sent), n in hit.items()}
say('the table', sorted(table), [('NE01', '02-25', 67, 'RL00TxV', 67, '04-10'), ('NE01', '02-26', 37, 'RL00UPd', 37, '04-10'), ('NE11', '02-25', 100, 'RL00Tse', 83, '04-10'),
                                 ('NE11', '02-26', 70, 'RL00UKC', 59, '04-10'), ('NE17', '02-25', 104, 'RL00TZ2', 85, '02-27')])
say('all six tracks still in the file, without a designation', {(t['status'], t['designation']) for t in tracks}, {('I', '')})
print('The same dots by time and place'); say('found', sum(int(n['dots_in_file']) for n in nights), 331)
print('The nights')
lines = {}
for n in nights: lines.setdefault(n['asteroid'], {})[n['date_utc']] = int(n['rubin_lines_in_file_that_day'])
rest = {a: d for a, d in lines.items() if a not in {k[0] for k in hit}}; say('asteroids left', len(rest), 16)
thin = {a: d for a, d in rest.items() if max(d.values()) < 50}; say('of these seen only on nights with fewer than 50 lines', len(thin), 14)
say('their nights', sorted({x for d in thin.values() for x in d}), ['2026-02-23', '2026-02-24', '2026-12-21', '2026-12-22'])
say('the other two and their fuller night', {a: max(d.items(), key=lambda q: q[1]) for a, d in rest.items() if a not in thin}, {a: ('2026-02-25', 27050) for a in ('NE04', 'NE15')})
print('The orbits'); far = {o['asteroid']: abs(float(o['a_au']) - float(o['a_au_page'])) for o in orbits}
say('orbits', len(orbits), 19); say('sizes within 0.006 au of the page', sum(v < .006 for v in far.values()), 17); say('the other two', [(a, round(v, 3)) for a, v in far.items() if v >= .006], [('NE02', .025), ('NE03', .015)])
q = [float(o['perihelion_au']) for o in orbits]; say('closest to the Sun, au', (round(min(q), 2), round(max(q), 2)), (.51, 1.18))
say('the largest errors of the size, au', [(o['asteroid'], round(float(o['a_error']), 2)) for o in sorted(orbits, key=lambda o: -float(o['a_error']))[:3]], [('NE02', .11), ('NE04', .05), ('NE03', .03)])
known = read(HERE, 'orbits-known.csv'); say('known asteroids within 0.001 au of NASA', (sum(abs(float(o['a_au']) - float(o['a_au_nasa'])) < .001 for o in known), len(known)), (3, 3))
print('All numbers agree.' if not bad else f'{bad} numbers differ.'); raise SystemExit(bool(bad))
