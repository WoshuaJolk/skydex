"""Counts the numbers of this follow-up again from the tables beside it. Needs Python 3, nothing else, and takes a few seconds.
python3 numbers.py                                    all counts
python3 numbers.py SON040B 1965-05-04T21:30:00 60     start of one exposure: camera, listed time, minutes of exposure"""
import csv, datetime as dt, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
def table(n): return list(csv.DictReader(open(os.path.join(HERE, n), encoding='utf-8')))
C = {r['camera']: r for r in table('cameras.csv')}
def start(camera, listed, minutes):
    "start of the exposure by the rule of its camera; None if we don't know the rule, or if the parent entry corrects this camera"
    r = C[camera]
    if r['listed_time_is'] == 'not known' or r['wrong_clock_in_parent_entry'] == '1': return None
    return listed - dt.timedelta(minutes=int(r['subtract_half_the_exposure']) * minutes / 2 + int(r['subtract_minutes']))
if len(sys.argv) == 4:
    s = start(sys.argv[1], dt.datetime.fromisoformat(sys.argv[2]), float(sys.argv[3])); r = C[sys.argv[1]]
    print('start of the exposure:', s or 'not known', '| the list gives:', r['listed_time_is'], r['how_sure'], '|', r['note']); sys.exit()

# 1. the cameras
M = [r for r in C.values() if r['listed_time_is'] == 'middle']; S = [r for r in C.values() if r['listed_time_is'] == 'start']; add = lambda R, k: sum(int(r[k]) for r in R)
print('cameras', len(C), '| middle', len(M), '| start', len(S), '| not known', len(C) - len(M) - len(S))
son = lambda r: r['camera'].startswith('SON')
for name, R in (('shown', [r for r in M if r['how_sure'] == 'shown']), ('very probable', [r for r in M if r['how_sure'] == 'very probably']), ('hint', [r for r in M if r['how_sure'] == 'hint']), ('all of Sonneberg', [r for r in M if son(r)]), ('all', M)):
    print('  %-16s cameras %2d, plates with a time %6d, late by 10 minutes or more %6d, by 30 or more %5d, by 60 or more %4d' % (name, len(R), add(R, 'plates_with_a_time'), add(R, 'late_by_10_min_or_more'), add(R, 'late_by_30_min_or_more'), add(R, 'late_by_60_min_or_more')))
span = lambda R, k: '%d to %d' % (min(round(100 * float(r[k])) for r in R), max(round(100 * float(r[k])) for r in R))
for name, R in (('Sonneberg, middle', [r for r in M if son(r)]), ('the other four, middle', [r for r in M if not son(r)]), ('the thirteen, start', S)): print('  overlaps in 100 pairs, %s: if the list gives the start %s, if the middle %s' % (name, span(R, 'overlap_if_start'), span(R, 'overlap_if_middle')))

# 2. the gaps, for two cameras of each kind
P = {}
for r in table('plates.csv'): P.setdefault(r['camera'], []).append(((dt.datetime.fromisoformat(r['listed']) - dt.datetime(1900, 1, 1)).total_seconds() / 60, float(r['exposure_minutes']), int(r['listed'][:4])))
for c, L in P.items():
    L = sorted((t, e) for t, e, y in L if y % 10); L = [L[0]] + [b for a, b in zip(L, L[1:]) if b[0] - a[0] > .5]                        # years ending in 0 were for practice; twin plates count once
    G = [(b[0] - a[0], a[1], b[1]) for a, b in zip(L, L[1:]) if b[0] - a[0] < 300 and abs(a[1] - b[1]) >= 5]                             # one night, exposures that differ by five minutes or more
    late = lambda f: sum(g < (1 - f) * x + f * y - 2 for g, x, y in G) / len(G)                                                          # f = 0: the list gives starts, 0.5: middles, 1: ends
    def bunch(f):
        "most pauses between two plates that fall into one window of five minutes"
        p = sorted(g - (1 - f) * x - f * y for g, x, y in G); p = [v for v in p if -15 < v < 60]; j = best = 0
        for i, v in enumerate(p):
            while v - p[j] > 5: j += 1
            best = max(best, i - j + 1)
        return best
    F = [i / 20 for i in range(-6, 27)]; n = [bunch(f) for f in F]
    print('%s pairs that can tell %4d | overlaps if start %2.0f%%, if middle %2.0f%%, if end %2.0f%% | the pauses bunch most if the list gives the point at %.2f of the exposure (0 start, 0.5 middle, 1 end)' % (c, len(G), 100 * late(0), 100 * late(.5), 100 * late(1), F[n.index(max(n))]))

# 3. the observatories' own asteroid places: published time minus listed time in units of the exposure
A = {}
for r in table('asteroids.csv'): A.setdefault(r['camera'], []).append(float(r['published_minus_listed_minutes']) / float(r['exposure_minutes']))
for c, f in A.items(): print(c, 'plates with an asteroid', len(f), '| fit the start', sum(abs(v - .5) <= .12 for v in f), '| the middle', sum(abs(v) <= .12 for v in f), '| the end', sum(abs(v + .5) <= .12 for v in f))

# 4. the repeats without names
for s in '12': R = [r for r in table('blind.csv') if r['set'] == s]; print('repeat', s, 'without names:', sum(r['answer'] == r['right_answer'] for r in R), 'of', len(R), 'right')

# 5. Jena
J = [(dt.datetime.strptime(r['listed_start'], '%Y-%m-%d %H:%M'), dt.datetime.strptime(r['corrected_start'], '%Y-%m-%d %H:%M'), float(r['exposure_minutes'] or 0)) for r in table('JEN060.csv')]
print('Jena, plates', len(J), '| corrected by the rule', sum(start('JEN060', a, e) == b for a, b, e in J), '| the date changes for', sum(a.date() != b.date() for a, b, e in J))
