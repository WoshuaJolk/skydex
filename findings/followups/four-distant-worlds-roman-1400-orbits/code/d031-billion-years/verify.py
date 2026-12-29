#!/usr/bin/env python3
"""Recomputes the numbers of d031-billion-years.md from the tables beside this file. Python 3, no packages, offline.
It does not repeat the simulation (see run.sh)."""
import csv, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); PAGE = os.path.join(H, '..', '..', 'd031-billion-years.md')
R = lambda n: list(csv.DictReader(open(os.path.join(H, n), encoding='utf8')))
bad = []
def ok(c, t):
    print('ok  ' if c else 'FAIL', t)
    if not c: bad.append(t)
def pct(v, p):
    v = sorted(v); k = (len(v) - 1) * p / 100; i = int(k); return v[i] + (v[min(i + 1, len(v) - 1)] - v[i]) * (k - i)
text = open(PAGE, encoding='utf8').read(); front, body = text.split('\n---\n', 1); front = re.sub(r'(?s)\nviewer(_data)?:.*?(?=\n[a-z]|$)', '', front)
C = R('copies.csv'); M = [r for r in C if r['set'] == 'main']; W = [r for r in C if r['set'] == 'wide']; f = lambda rs, k: [float(r[k]) for r in rs]
ok(len(M) == 101 and len(W) == 20 and M[0]['kind'] == 'published orbit' and sum(r['kind'] == 'copy' for r in M) == 100, 'published orbit, 100 copies, 20 wide copies')
lost = sum(r['lost_at_myr'] != '' for r in M); ok(lost == 0 and all(r['lost_at_myr'] == '' for r in W), 'none lost')
lo, hi = min(f(M, 'lowest_q_au')), max(f(M, 'highest_q_au')); big = max(f(M, 'max_change_a_1gyr_au')); e100 = f(M, 'max_change_a_100myr_au'); e10 = f(M, 'max_change_a_10myr_au')
scat = sum(e / a > .0375 for e, a in zip(e100, f(M, 'a_start_au'))); glad = sum(e > 1.5 for e in e10); d = f(M, 'change_a_at_1gyr_au')
ok(scat == 0 and not any(e / a > .0375 for e, a in zip(f(W, 'max_change_a_100myr_au'), f(W, 'a_start_au'))), 'no copy scatters by the first test, wide set included')
held3 = {r['copy'] for r in M if any(int(r[k]) >= 40 for k in ('gap_45_2_deg', 'gap_67_3_deg', 'gap_112_5_deg'))}
S = R('resonance_stays.csv'); st = {(r['copy'], r['resonance']) for r in S if r['set'] == 'main'}; n = len({c for c, _ in st}); cnt = {}
for _, r in st: cnt[r] = cnt.get(r, 0) + 1
top = sorted(cnt, key=lambda r: -cnt[r])[:2]; ok(all(int(r['empty_sector_deg']) >= 40 for r in S) and '0' not in {c for c, _ in st}, 'published orbit is not held in the first 100 million years'); print('     copies per resonance', cnt)
LG = {}
for r in R('resonance_stays_1gyr.csv'):
    if r['set'] == 'main': LG.setdefault((r['copy'], r['resonance']), []).append(int(r['from_myr']))
def runs(v):
    out = [[v[0], v[0] + 20]]
    for s in v[1:]:
        if s == out[-1][1]: out[-1][1] = s + 20
        else: out.append([s, s + 20])
    return out
RU = [(b - a_, k, a_, b) for k, v in LG.items() for a_, b in runs(v)]; nlong = len({k[0] for k in LG}); own = [(k[1], a_, b) for _, k, a_, b in RU if k[0] == '0']; ok(len(own) == 1, f'published orbit: one stay {own}')
wide2 = sum(e > 1.5 for e in f(W, 'max_change_a_10myr_au')); ok(all(abs(float(r['change_a_at_100myr_au'])) <= float(r['max_change_a_100myr_au']) + .011 for r in C), 'change at 100 million years is within the largest change')
O = R('orbit.csv')[0]; a, q = float(O['a_bary_au']), float(O['q_bary_au'])
K = R('controls.csv'); G = lambda o: [r for r in K if r['object'] == o]; x = sorted(abs(float(r['max_change_a_au'])) for r in G('2013 SY99')); y = [float(r['max_change_a_au']) for r in G('2012 VP113')]; z = [float(r['max_change_a_au']) / float(r['a_start_au']) for r in G('D031 moved to perihelion 34 au')]
ok(x[len(x) // 2] > 100 and max(y) < .1, f'controls: 2013 SY99 median change {x[len(x)//2]:.0f} au, 2012 VP113 at most {max(y):.2f} au'); ok(len(z) == 20 and min(z) > .0375, 'control: all 20 copies with perihelion 34 au scatter')
P = R('perihelion.csv'); ok(abs(min(f(P, 'lowest')) - lo) < .011 and abs(max(f(P, 'highest')) - hi) < .011, 'chart covers the same range'); nep = f(P, 'neptune')
T = [  # sentence pieces with the recomputed numbers
 f'on a {a:.0f} au path whose nearest point to the Sun is at {q:.0f} au', f'stays between {lo:.1f} and {hi:.1f} au in all of them', f'moves by at most about {big:.0f} au', f'changed by {pct(d,16):+.1f} to {pct(d,84):+.1f} au',
 f'more than 3.75 per cent ({.0375*a:.0f} au) in 100 million years', f'the largest change is {max(e100):.1f} au', 'use 1.5 au in 10 million years', f'{glad} of {len(M)} copies scatter, the published orbit among them ({e10[0]:.1f} au)',
 f'In the first 100 million years, {n} copies are held', f'mostly {top[0]} or {top[1]}', f'Over the billion years at least {nlong} copies are, the published orbit among them ({own[0][0]}, from about {own[0][1]} to {own[0][2]} million years). The longest stay is about {max(RU)[0]} million years.', f'none is lost and none scatters by the first test, but {wide2} do by the second', 'each path, the published one included, is one possible history and not a prediction', 'spread ten times wider in semi-major axis (2 au)', f'Twenty more copies' if len(W) == 20 else 'wide set has another size', 'not the 4.6 billion of the Solar System', '0.2 au in semi-major axis, as it advises', f'three resonances ({len(held3)} copies held)', 'It keeps Pluto in its 3:2 resonance', f'scatters all {len(z)} copies of D031 when we move its closest approach to 34 au']
for t in T: ok(t in body, t)
ok(e10[0] > 1.5, 'published orbit is above 1.5 au')
F = [f'{len(M)} of {len(M)} copies last 1 billion years', f'"{lo:.1f} to {hi:.1f} au in all copies; Neptune is at {sum(nep)/len(nep):.0f} au"', f'"{a:.0f} au at the start; largest change in any copy about {big:.0f} au"', f'Scattering in {scat} of {len(M)} copies (Khain et al. 2020) or in {glad} of {len(M)} (Gladman et al. 2008)', f'stays at {lo:.1f}-{hi:.1f} au', 'The published orbit and 100 copies within its errors all last 1 billion years']
for t in F: ok(t in front, t)
# every other number on the page must be one of these
rest = body
for t in T: rest = rest.replace(t, '')
rest = re.sub(r'(R1400-)?D031|2013 SY99|2012 VP113|arXiv:\d{4}\.\d{5}|et al\. \(?\d{4}\)?|\b67:3\b', '', rest); left = re.findall(r'\d[\d.]*\d|\d', rest)
want = ['100', '1', '10', '1.3', '0.1']; print('     other numbers', left); ok(left == want, 'the remaining numbers on the page are ' + ', '.join(want))
# chart points against perihelion.csv
raw = text.split('\n---\n', 1)[0]; pts = [sorted((float(a_), float(b)) for a_, b in re.findall(r'\[(\d+), ([\d.]+)\]', part)) for part in raw.split('points:')[1:]]
tab = [{(float(r['myr']), float(r[k])) for r in P} for k in ('highest', 'published', 'lowest', 'neptune')]
ok(len(pts) == 4 and all(len(p) > 85 and set(p) <= t for p, t in zip(pts, tab)), 'every chart point is in perihelion.csv')
print('ALL OK' if not bad else f'{len(bad)} FAILED'); sys.exit(bool(bad))
