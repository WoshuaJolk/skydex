"""Counts and limits quoted in the follow-up, from the lists beside this file. Standard Python only."""
import csv, os
D = os.path.dirname(os.path.abspath(__file__)); read = lambda f: list(csv.DictReader(open(os.path.join(D, f), encoding='utf-8')))
AIR = {'SF6': 2.4e14, 'CF4': 1.9e15}      # molecules per square centimeter above our heads: 2.15e25 molecules of air times 11 and 89 parts per trillion
lim = read('limits.csv'); every = {}
for g in ('SF6', 'CF4', 'UF6'):
    R = read(g.lower() + '.csv'); every.update({r['target']: r['kind'].split(',')[0] for r in R}); call = [r for r in R if abs(float(r['score'])) > 5]; v = sorted(float(r['column_per_cm2']) for r in lim if r['gas'] == g); n = lambda w: sum(r['verdict'] == w for r in call)
    print('%s: %d spectra of %d targets, %d alarms: %d natural, %d cannot tell, %d left over' % (g, len(R), len({r['target'] for r in R}), len(call), n('natural or a line'), n('cannot tell'), n('left over')))
    print('    limits for %d targets, best %.1e, middle %.1e molecules per square centimeter' % (len(v), v[0], v[len(v) // 2]) + (', as much as above our heads in %d, ten times as much in %d' % (sum(x <= AIR[g] for x in v), sum(x <= 10 * AIR[g] for x in v)) if g in AIR else ''))
print('all targets: %d, of these stars %d, gas clouds %d, solar system %d' % ((len(every),) + tuple(sum(k == x for k in every.values()) for x in ('Star', 'ISM', 'Solar System'))))
