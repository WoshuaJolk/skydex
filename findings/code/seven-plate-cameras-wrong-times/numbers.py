"""1. Works out every corrected time again from the recorded one, by the rule of its camera, and compares it with the table.
2. Counts the numbers of the entry that come from the tables beside this file.
Python 3, nothing else. Takes a few seconds."""
import csv, math, os
from datetime import datetime, timedelta
HERE = os.path.dirname(os.path.abspath(__file__)); F = '%Y-%m-%dT%H:%M:%S'; J2000 = datetime(2000, 1, 1, 12)
def jd(t): return (t - J2000).total_seconds() / 86400 + 2451545      # Julian day: a whole number at noon, Universal Time
def date(j): return J2000 + timedelta(days=j - 2451545)
def star(j, east): return ((280.46061837 + 360.98564736629 * (j - 2451545) + east) / 15) % 24      # local star time in hours, east = longitude in degrees
def KON060(j, what): return j - 1 / 24                                # clock one hour ahead
def BAL080(j, what): return j - 3 / 24                                # clock three hours ahead
def SIM012A(j, what): return j + .5 - 33.996666 / 360                      # local hours from noon
def SON014B(j, what): return math.floor(j) + (2 * (j % 1) * 24 + .495) / 24      # hours after noon were halved; half an hour from the twin camera
def undo(u, d, east):                                                 # u hours after 0h of day d came out of the formula; what went in, and on which evening? (a result before noon had got the next date)
    e = d - (u < 12); return (u + east / 15 + star(e, 0) + .5 * .0657098) % 24, e
def SON050(j, what):                                                  # clock hours from noon went once through the formula for star time; the clock showed Central European Time
    d = math.floor(j + .5) - .5; s, e = undo((j - d) * 24, d, 11.191667); return e + .5 + (s - 1) / 24
def UPS100(j, what):                                                  # star time went twice through the formula; then the right way from star time to Universal Time
    d = math.floor(j + .5) - .5; u, d = undo((j - d) * 24, d, 17.607); u = 0 if u > 24 - .0003 else u; s, e = undo(u, d, 17.607); noon = e + .5; return noon + ((s - star(noon, 17.607)) % 24) * .9972696 / 24
def MYK012(j, what):                                                  # Saturn and Jupiter: the listed hour is star time in the night that begins on that date. Venus: a day later
    if what == 'Venus': return j + 1
    d = math.floor(j + .5) - .5; noon = d + .5; return noon + (((j - d) * 24 - star(noon, 32.125)) % 24) * .9972696 / 24
RULES = [KON060, SON050, UPS100, BAL080, SON014B, MYK012, SIM012A]
total = moved = near = sure = other = odd = days = unsure = fit = bad = 0; five = []
for rule in RULES:
    c = rule.__name__; R = list(csv.DictReader(open(os.path.join(HERE, c + '.csv')))); h = []; k = 0
    for r in R:
        a, b = datetime.strptime(r['recorded'], F), datetime.strptime(r['corrected'], F); h.append(abs((a - b).total_seconds()) / 3600); moved += a.date() != b.date()
        k += abs((date(rule(jd(a), r.get('object', ''))) - b).total_seconds()) < 61
    s = sorted(h); C = sum(r['status'] == 'C' for r in R); X = sum(r['status'] == 'X' for r in R); D = sum('date' in r['warning'] for r in R); Y = sum('a day' in r['warning'] for r in R); days += Y; U = sum('uncertain' in r['warning'] for r in R); I = sum('impossible' in r['warning'] for r in R)
    total += len(R); near += sum(x < .25 for x in h); sure += C; other += X; odd += D; unsure += U; fit += k; bad += I; five += [] if c in ('KON060', 'BAL080') else h
    print('%-8s %5d plates | rule gives the table within a minute for %5d | middle error %4.1f h | C %4d, X %2d | date doubtful %2d, a day off? %2d, marked uncertain %2d, still impossible %2d' % (c, len(R), k, s[len(s) // 2], C, X, D, Y, U, I))
five.sort(); print('together', total, '| rule fits', fit, '| date changes', moved, '| off by less than 15 minutes', near, '| C', sure, '| X', other, '| date doubtful', odd, '| a day off?', days, '| marked uncertain', unsure, '| still impossible', bad)
print('five cameras', len(five), 'middle error %.1f h,' % five[len(five) // 2], sum(x > 6 for x in five), 'off by more than 6 hours | Konkoly and Baldone', total - len(five))
K = list(csv.DictReader(open(os.path.join(HERE, 'cameras_checked.csv')))); n = lambda k: sum(int(r[k] or 0) for r in K); print('cameras', len(K), '| plates', n('plates'), '| with an hour', n('plates_judged'), '| impossible', n('impossible_entries')); six = {r.__name__ for r in RULES} - {"KON060"}
rest = [r for r in K if r['camera'] not in six]; a, b = sum(int(r['impossible_entries']) for r in rest), sum(int(r['plates_judged'] or 0) for r in rest); print('all but the six cameras with the large errors and Baldone:', a, 'of', b, '= %.1f in 1,000' % (1000 * a / b))
N = list(csv.DictReader(open(os.path.join(HERE, 'still_impossible.csv')))); print('impossible and not explained', len(N), '| Baldone', sum(r['camera'] == 'BAL080' for r in N), '| Konkoly', sum(r['camera'] == 'KON060' for r in N), '| cameras that are not among the seven', sum(r['camera'] not in {q.__name__ for q in RULES} for r in N))
