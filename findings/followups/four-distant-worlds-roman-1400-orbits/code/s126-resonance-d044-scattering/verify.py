#!/usr/bin/env python3
"""Recomputes the numbers of s126-resonance-d044-scattering.md from the tables beside this file. Python 3, no packages, offline.
It does not repeat the simulation (see run.sh)."""
import csv, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); PAGE = os.path.join(H, '..', '..', 's126-resonance-d044-scattering.md')
R = lambda n: list(csv.DictReader(open(os.path.join(H, n), encoding='utf8')))
bad = []
def ok(c, t):
    print('ok  ' if c else 'FAIL', t)
    if not c: bad.append(t)
text = open(PAGE, encoding='utf8').read(); front, body = text[4:].split('\n---\n', 1)
C = R('copies.csv'); W = R('windows.csv')
def pick(obj, sets, integ=None): return [c for c in C if c['object'] == obj and c['set'] in sets and (integ is None or c['integrator'] == integ)]
def cl(c):  # class from the measured columns
    return 'resonant' if c['class_first_10myr'] == 'resonant' else 'scattering' if float(c['max_change_a_10myr_au']) > 1.5 else 'neither'
n = lambda L, k: sum(cl(c) == k for c in L); BOTH = ('published', 'ours')
ok(all(cl(c) == c['class_first_10myr'] for c in C), 'every class agrees with the change of the semi-major axis')
ok(all((int(c['empty_sector_deg']) >= 40) == (c['class_first_10myr'] == 'resonant') for c in C if c['object'] in ('S126', 'D026') and c['set'] != 'scan'), 'every "held" of S126 and D026 agrees with the empty sector of the resonance angle')
S = pick('S126', BOTH); SP = pick('S126', ['published']); SO = pick('S126', ['ours']); s = n(S, 'resonant'); al = sum(c['windows_held'] == '10' for c in S)
ok(all(c['class_first_10myr'] == 'resonant' for c in S if c['copy'] == '0') and n(SO, 'resonant') == len(SO), 'both best orbits of S126 and all of ours are held')
RN = pick('S126', ['random']); M0 = pick('S126', ['Neptune massless']); SC = [(float(c['a_start_au']), cl(c) == 'resonant') for c in pick('S126', ['scan'])]; hold = [a for a, h in SC if h]
ok(all(h == (min(hold) <= a <= max(hold)) for a, h in SC), 'the held orbits of the scan form one unbroken range')
D = pick('D044', BOTH, 'ias15'); DM = pick('D044', BOTH, 'mercurius'); L = [c for c in DM if c['lost_at_myr']]; how = lambda k: sum(c['lost_how'] == k for c in L)
ok(n(D, 'scattering') == len(D) and n(pick('D044', ['scan', 'random']), 'scattering') == 97, 'D044 scatters in every orbit, scan and random sets included')
ok(sum(int(w['orbits_held']) for w in W if w['object'] == 'D044' and w['from_myr'] == '0') == 0, 'no resonance holds D044 in the first 10 million years')
E = pick('D026', BOTH); ER = pick('D026', ['random']); ok(n(E, 'scattering') == 0 and all(float(c['max_change_a_run_au']) / float(c['a_start_au']) < .0375 for c in E), 'D026 scatters in none, by both definitions (1.5 au in 10, 3.75 per cent in 100 million years)')
K = R('controls.csv'); word = lambda c: {'reso': 'resonant', 'scat': 'scattering'}.get(c['published_class'][:4], 'neither'); K0 = [c for c in K if c['copy'] == '0']
ok(len(K0) == 32 and len({c['object'] for c in K0}) == 16 and all(word(c) == c['class_here'] for c in K0), 'all 16 test objects get their published class with both integrators')
T = R('step_test.csv'); da = {}
for r in T: da[r['object']] = max(da.get(r['object'], 0), float(r['largest_difference_a_au']))
over = [k for k, v in da.items() if v > .05]; ok(len(over) == 3 and all(c['published_class'] == 'scattering' for c in K if c['object'] in over), 'three crossers fail the step test, no other object does')
ok(all(c['run_myr'] == '100' for c in S + DM + E) and all(c['run_myr'] == '10' for c in D + RN + M0 + ER), 'runs of 100 and 10 million years')
back = sum(c['lost_how'] == 'q below 15 au' and 0 < float(c['a_end_au']) < 2000 and float(c['q_end_au']) > 15 for c in L)
LIST = {w['resonance'] for w in W if w['object'] == 'D044'}; ok(LIST == {'1:3'}, 'only 1:3 is listed for D044')
N = len(S); ok(N == len(D) == len(DM) == len(E) == 102 and len(SP) == 61 and len(SO) == 41, '102 orbits of each object, 61 and 41')
A = float(SP[0]['a_start_au']); ne = n(E, 'resonant'); held = lambda w: sum(int(x['orbits_held']) for x in W if x['object'] == 'S126' and x['resonance'] == '3:5' and int(x['to_myr']) == w)
# the whole text of the page, with the recomputed numbers put in; any other word or number fails
WANT = f'''
## Result

Our [earlier page](https://skydex.org/four-distant-worlds-roman-1400-orbits#followup-orbits-d026-d044-and-check) left two questions open: whether S126 is in Neptune's 3:5 resonance, and whether D044 is scattering or protected by a resonance. We followed {len(SP)} orbits of each that start from @guillochon's solution and {len(SO)} that start from ours, under the pull of the Sun and the four giant planets.

@@BODY@@'''
FRONT = {'summary': f"S126 is held in Neptune's 3:5 resonance in {s} of {N} simulated orbits, and in {al} through all 100 million years. D044 is scattering in all {n(D, 'scattering')}; within 100 million years {len(L)} of them meet our limits for a lost orbit. The class of D026 stays open.",
 'title': 'Simulated: R1400-S126 keeps step with Neptune, 3 orbits to its 5, and Neptune is scattering R1400-D044'}
for k, v in FRONT.items(): ok(f'\n{k}: "{v}"\n' in front, k + ' of the page')
ev = re.findall(r'- label: (.*)\n  value: "(.*)"', front)
ok(ev == [('S126, 3:5 resonance', f'Held in {s} of {N} orbits for the first 10 million years, and in {al} through every 10-million-year window to 100 million'), ("S126 with Neptune's mass set to zero", f"Held in {n(M0, 'resonant')} of {len(M0)} orbits"), ('D044, scattering', f"{n(D, 'scattering')} of {N} orbits (Gladman et al. 2008)"), ('D044, lost by our limits within 100 million years', f'{len(L)} of {N} orbits')], 'summary rows of the page')
# chart
CH = R('chart.csv'); ok(all(abs(float(r['s126_in_step_pct']) - 100 * held(int(r['myr'])) / N) < .051 and abs(float(r['d044_left_pct']) - 100 * sum(not c['lost_at_myr'] or float(c['lost_at_myr']) > int(r['myr']) for c in DM) / N) < .051 for r in CH), 'chart.csv agrees with the tables')
pts = [[(int(a), float(b)) for a, b in re.findall(r'\[(\d+), ([\d.]+)\]', p)] for p in front.split('points:')[1:]]
def line(p, x):  # value of the drawn line at x
    return next((a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]) for a, b in zip(p, p[1:]) if a[0] <= x <= b[0]), 1e9)
ok(len(pts) == 2 and all({x for x, _ in p} <= {int(r['myr']) for r in CH} and all(abs(line(p, int(r['myr'])) - float(r[k])) < 1e-6 for r in CH) for p, k in zip(pts, ('s126_in_step_pct', 'd044_left_pct'))), 'the chart on the page draws chart.csv')
ok(re.findall(r'(?:x_label|y_label|- label): "(.*)"', front) == ['Million years from now', 'Per cent of simulated orbits', 'S126: in step with Neptune in the 10 million years before', 'D044: not yet lost by our limits'], 'labels of the chart')
ok('\nkind: follow-up\n' in front and '\ndate: "2026-12-31"\n' in front and front.startswith('parent: four-distant-worlds-roman-1400-orbits\n'), 'kind, date and parent')
SENT = f'''- **S126 is in the 3:5 resonance.** It goes round the Sun 3 times while Neptune goes round 5 times. {s} of the {N} orbits are held for the first 10 million years: {n(SP, 'resonant')} of {len(SP)} from @guillochon's solution and all {n(SO, 'resonant')} from ours, both best orbits among them. Held means that the resonance angle leaves at least 40 degrees of the circle empty; for the two best orbits it leaves {SP[0]['empty_sector_deg']} and {SO[0]['empty_sector_deg']}. {al} are held in every 10-million-year window up to 100 million years. In a scan of {len(SC)} evenly spaced semi-major axes, the {len(hold)} orbits from {min(hold):.2f} to {max(hold):.2f} au are held; S126 is at {A:.2f} au.
- **The size of the orbit alone doesn't do it, and it isn't an artefact.** With the place on the orbit and its orientation drawn at random, {n(RN, 'resonant')} of {len(RN)} orbits are held. With Neptune's mass set to zero, {n(M0, 'resonant')} of {len(M0)} are.
- **D044 is scattering.** Its semi-major axis changes by more than 1.5 au within 10 million years, the limit of Gladman et al. (2008), in all {n(D, 'scattering')} orbits. The 1:3 resonance, the only one close enough for our rules to test, holds none of them.
- **A third of D044's orbits meet our limits for a lost orbit.** Within 100 million years {len(L)} of the {N} do. The first sign is a closest approach to the Sun below 15 au in {how('q below 15 au')}, a semi-major axis above 2,000 au in {how('a above 2,000 au')}, and an unbound orbit in {how('unbound')}. {back} of the {how('q below 15 au')} end the run bound and back outside 15 au, so not all {len(L)} have left the Solar System.

**D026 stays open.** None of its {N} orbits scatters, but the weak 2:15 resonance holds {ne} of them for the first 10 million years. {n(ER, 'resonant')} of {len(ER)} orbits with random angles are held too, so that says little. Its link is also the least certain of the three.

## Checks

The rules were written before any run. The same code gives the best orbits of all 16 test objects the class published by Bannister et al. (2018), with both integrators.

**One accuracy test failed.** The planned step of 0.4 years was too coarse for objects that cross Neptune's path: the semi-major axes of three test objects differed by up to {max(da.values()):.1f} au after 30,000 years, where we allowed 0.05. So before any run of the three, we changed the method for D044: IAS15 for the first 10 million years, and MERCURIUS with a step of 0.1 years for the run to 100 million. The second finds {n(DM, 'scattering')} of {N} scattering in the first 10 million years.

## Caveats

- All of this holds only if the published orbits are right.
- D044's path is chaotic. The numbers are shares of possible futures, not a prediction.
- The rules defined "lost" for a longer run that we didn't make. We counted losses at 100 million years after seeing the results.
- The copies of @guillochon's solution are spread by 0.04 au in semi-major axis (0.2 au for D026), the least errors the main page advises. The copies of ours follow our fit's own errors.
- Passing stars, the Galaxy, Pluto and other small bodies are left out. This says nothing about how the two got their orbits.

Sources: Gladman et al. 2008 (The Solar System Beyond Neptune); Bannister et al. 2018 (ApJS 236, 18).
'''
want = WANT.replace('@@BODY@@', SENT)
if body != want:
    for a, b in zip(body.split('\n'), want.split('\n')):
        if a != b: print('  page:  ', a[:300]); print('  tables:', b[:300])
ok(body == want, 'every sentence of the page, with its numbers recomputed')
print('ALL OK' if not bad else f'{len(bad)} FAILED'); sys.exit(bool(bad))
