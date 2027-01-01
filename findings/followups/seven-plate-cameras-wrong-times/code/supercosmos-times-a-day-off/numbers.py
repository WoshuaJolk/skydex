"""Counts the numbers of this follow-up again from the tables beside it. Needs Python 3, nothing else, and takes a second.
python3 numbers.py                  all counts
python3 numbers.py eso 4699         one photograph: siding-spring, eso, palomar-first or palomar-second, and the plate's number"""
import bisect, collections, csv, datetime as dt, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); FILES = ('siding-spring', 'eso', 'palomar-first', 'palomar-second')
def table(n): return list(csv.DictReader(open(os.path.join(HERE, n + '.csv'), encoding='utf-8')))
if len(sys.argv) == 3:
    for r in table(sys.argv[1]):
        if r['plate'] == sys.argv[2]: print(r['survey'], 'plate', r['plate'], 'field', r['field'], '| the archive says', r['archive_mjd'], '| right:', r['right_mjd'] or 'not known', r['right_middle_UT'], '|', r['where_from'] or r['how_sure'])
    sys.exit()
T = {n: table(n) for n in FILES}; day = lambda s: dt.date.fromisoformat(s[:10]); mjd = lambda d: (d - dt.date(1858, 11, 17)).days; STAR_DAY = .9972696
def once(n):
    "each photograph once: 60 of the first Palomar survey stand in the archive's northern and southern table"
    seen = {}
    for r in T[n]: seen.setdefault((r['survey'] if n != 'palomar-first' else '', r['plate'], r['field'] if n != 'palomar-first' else ''), r)
    return list(seen.values())

# 1. the archive's time against the right one
print('ARCHIVE AGAINST RIGHT TIME'); S = collections.Counter(); three = collections.Counter()
for n in FILES:
    R = once(n); c = collections.Counter()
    for r in R:
        if not r['right_mjd']: c['cannot tell'] += 1; continue
        d = abs(float(r['right_mjd']) - float(r['archive_mjd'])) * 24; c['right to half an hour' if d <= .5 else 'half an hour to 12 hours off' if d <= 12 else 'more than 12 hours off'] += 1
    S.update(c); S['photographs'] += len(R)
    if n != 'palomar-second': three.update(c)
    print('  %-15s %4d photographs (%d rows):' % (n, len(R), len(T[n])), dict(c))
judged = S['photographs'] - S['cannot tell']; print('  together', dict(S), '| judged', judged, '| more than half an hour off', judged - S['right to half an hour'], '| without the second Palomar survey: judged', sum(three.values()) - three['cannot tell'], 'a day or more off', three['more than 12 hours off'])
own = [sum(bool(r['right_mjd']) for r in T[n]) for n in FILES[:2]]; print('  right times for Siding Spring', own[0], '+ ESO', own[1], '=', sum(own))
print('  days that the archive is early, first three tables:', {n: dict(collections.Counter(r['archive_is_early_by_days'] or 'cannot tell' for r in once(n))) for n in FILES[:3]})

# 2. first cause: a step left out
def without_step(r, east):
    "the archive's day plus the star time turned into Universal Time, without bringing the hours into 0 to 24"
    m = mjd(day(r['archive_day'])); h, k = r['star_time'].split(':'); g0 = (18.697374558 + 24.06570982441908 * (m - 51544.5)) % 24; x = int(h) + int(k) / 60 - g0 - east / 15
    return m + x * STAR_DAY / 24 + float(r['exposure_minutes']) / 2880, math.floor(x / 24)
fit = total = 0; steps = collections.Counter()
for n in FILES:
    for r in T[n]:
        best = min((without_step(r, e) for e in ((149.07, -116.864) if n == 'siding-spring' else (-70.73,) if n == 'eso' else (-116.864,))), key=lambda q: abs(q[0] - float(r['archive_mjd'])))
        total += 1; fit += abs(best[0] - float(r['archive_mjd'])) * 1440 < 2; steps[n, -best[1]] += 1
print('FIRST CAUSE: without the step we get the archive\'s number, to two minutes, for', fit, 'of', total, 'rows | days lost by the missing step', {n: dict((k[1], v) for k, v in sorted(steps.items()) if k[0] == n) for n in FILES})

# 3. second cause: the evening's date
print('SECOND CAUSE: day on which the exposure began minus the day that the archive lists')
for n in FILES[:3]:
    c = collections.Counter()
    for r in once(n):
        if r['right_mjd']: c[math.floor(float(r['right_mjd']) - float(r['exposure_minutes']) / 2880 + 1e-3) - mjd(day(r['archive_day']))] += 1
    print('  %-15s' % n, dict(c))

# 4. the second Palomar survey, with Thomas Coffy's list
P = T['palomar-second']; J = [r for r in P if r['start_UT_coffy']]; sky = 0
for r in P:
    h, k = r['star_time'].split(':'); ra = float(r['ra_degrees']) / 15; sky += min(abs((int(h) + int(k) / q - ra + 12) % 24 - 12) for q in (60, 100)) * 60 <= 1.5
print('SECOND PALOMAR SURVEY: star time is the place of the field on', sky, 'of', len(P), '| time in Coffy\'s list', len(J), '| archive\'s day the same', sum(r['day_agrees'] == 'yes' for r in J), 'other', sum(r['day_agrees'] == 'no' for r in J), '|', dict(collections.Counter(r['how_sure'] for r in P if not r['start_UT_coffy'])), '| of these with a time from Alay-Eddine', sum(bool(r['right_mjd']) and not r['start_UT_coffy'] for r in P), 'open', sum(not r['right_mjd'] for r in P))
G = sorted((int(r['plate']), r['archive_day']) for r in J if r['day_agrees'] == 'yes'); N = [g[0] for g in G]
def outside(n, d, own=False):
    "days by which a date lies outside the dates of the nearest plate numbers below and above"
    i = bisect.bisect_left(N, n); d = day(d); a = G[i - 1][1]; b = G[i + own][1] if i + own < len(G) else '2100-01-01'; return max((day(a) - d).days, (d - day(b)).days, 0)
print('  plates in order among those that agree:', sum(outside(n, d, True) == 0 for n, d in G[1:-1]), 'of', len(G) - 2); v = collections.Counter()
for r in J:
    if r['day_agrees'] == 'no':
        o, c = outside(int(r['plate']), r['archive_day']), outside(int(r['plate']), r['start_UT_coffy']); far = abs((day(r['archive_day']) - day(r['start_UT_coffy'])).days) >= 6
        v['6 days or more apart' if far else 'closer', 'the numbers speak for Coffy\'s day' if o > 1 and c == 0 else 'for the archive\'s day' if c > 1 and o == 0 else 'open'] += 1
print('  the plates that differ:', dict(v))
A = table('coffy-asteroids'); print('  asteroid trails in Coffy\'s test:', len(A), 'plates that stand in the archive, too; the archive\'s day is right on', sum(r['archive_day'] == r['day_by_the_asteroid'] for r in A), '| the other:', [r['plate'] for r in A if r['archive_day'] != r['day_by_the_asteroid']])

# 5. wrong years, months and days
W = {('first Palomar' if 'first' in r['survey'] else r['survey'], r['plate']): r for r in table('wrong-dates')}.values()
print('WRONG DATES:', len(W), 'photographs, probably wrong:', dict(collections.Counter(r['probably_wrong'] for r in W)), '| found:', dict(collections.Counter(r['found'] for r in W)), '| with a day from Alay-Eddine\'s asteroid trails:', sum(bool(r['day_by_asteroid_trails']) for r in W))

# 6. what changed since our first version, of 28 December 2026
Z = table('changed-times'); print('CHANGED TIMES:', len(Z), 'photographs')
for w, k in collections.Counter(r['why'] for r in Z).most_common():
    m = sorted(abs(int(r['minutes'])) for r in Z if r['why'] == w and r['minutes']); print('  %-75s' % w, k, '| minutes %d to %d, middle one %g' % (m[0], m[-1], (m[len(m) // 2] + m[(len(m) - 1) // 2]) / 2) if m else '', dict(collections.Counter(n for n in FILES for r in Z if r['why'] == w and (r['survey'], r['plateID']) in {(x['survey'], x['plateID']) for x in T[n]})))
M = [abs(int(r['minutes'])) for r in Z if r['minutes'] and 'mistake' not in r['why']]; print('  times moved, without our mix-up:', len(M), '| by ten minutes or more', sum(m >= 10 for m in M), '| time taken away', sum(not r['new_middle_UT'] for r in Z))
print('  time or hour from Alay-Eddine, photographs:', {n: sum('Alay-Eddine' in r['where_from'].split('; asteroid trails')[0] and not r['where_from'].startswith('archive') for r in once(n)) for n in FILES}, '| another time by Alay-Eddine in the note, not taken over', sum('not taken over' in r['where_from'] for n in FILES for r in once(n)))
