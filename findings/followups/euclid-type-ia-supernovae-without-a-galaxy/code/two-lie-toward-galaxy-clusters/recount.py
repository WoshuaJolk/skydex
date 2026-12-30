#!/usr/bin/env python3
"""Counts the numbers of this follow-up again from the attached tables and the page's own. Plain Python, no packages, loads nothing.
Written apart from make_tables.py, with exact distances instead of its approximation. About ten seconds."""
import csv, os
from math import acos, comb, cos, radians, sin
HERE = os.path.dirname(os.path.abspath(__file__)); PAGE = os.path.join(HERE, '../../../../code/euclid-type-ia-supernovae-without-a-galaxy')
read = lambda folder, name: list(csv.DictReader(open(os.path.join(folder, name + '.csv'))))
C = 299792.458; bad = 0


def say(what, counted, text):
    global bad
    ok = counted == text; bad += not ok; print(f"{'ok ' if ok else 'BAD'} {what}: {counted}" + ('' if ok else f' (text: {text})'))


def scale(z, known={}):                                                # Mpc per radian at redshift z; flat, H0 70, matter 0.3
    if z not in known:
        h = z / 100; known[z] = C / 70 * h / 3 * sum((1 if i in (0, 100) else 4 if i % 2 else 2) * (.3 * (1 + i * h) ** 3 + .7) ** -.5 for i in range(101)) / (1 + z)
    return known[z]


def unit(ra, dec):
    a, d = radians(ra), radians(dec); return cos(d) * cos(a), cos(d) * sin(a), sin(d)


def angle(a, b): return acos(max(-1, min(1, a[0] * b[0] + a[1] * b[1] + a[2] * b[2])))
def middle(v): v = sorted(v); return (v[len(v) // 2] + v[(len(v) - 1) // 2]) / 2


CL = [(c['name'], float(c['redshift']), float(c['R500_mpc']), unit(float(c['ra_deg']), float(c['dec_deg'])), scale(float(c['redshift']))) for c in read(HERE, 'clusters')]


def nearest(u, z, dz):                                                 # (distance in R500, distance in Mpc, cluster, its redshift)
    return min(((angle(u, c[3]) * c[4] / c[2], angle(u, c[3]) * c[4], c[0], c[1]) for c in CL if abs(c[1] - z) < dz), default=(999, 0, '', 0))


def chance(a, few, b, many):                                           # a or more of the few, if a + b were dealt out by lot
    return sum(comb(a + b, j) * comb(few + many - a - b, few - j) for j in range(a, min(few, a + b) + 1)) / comb(few + many, few)


print("1. X-ray clusters, the page's first list")
S = [(s['name'], float(s['redshift']), float(s['ra_deg']), float(s['dec_deg'])) for s in read(PAGE, 'supernovae')]; U = {s[0]: unit(s[2], s[3]) for s in S}
E = ('2021aaga', '2017iyk', '2016itl', '2023grm'); say('supernovae, clusters', (len(S), len(CL)), (342, 911))
N = {dz: {s[0]: nearest(U[s[0]], s[1], dz) for s in S} for dz in (.008, .012, .02)}; M = N[.012]
for n, text in (('2021aaga', ('S0540', .0358, .37, .50)), ('2017iyk', ('A3122', .0643, .99, 1.27))): r = M[n]; say(f'SN {n}: cluster, its redshift, Mpc, R500', (r[2], r[3], round(r[1], 2), round(r[0], 2)), text)
say('SN 2016itl and SN 2023grm: a cluster within 5 R500', [M[n][0] < 5 for n in E[2:]], [False, False])
inside = lambda dz, lim: (sum(N[dz][n][0] < lim for n in E), sum(r[0] < lim for n, r in N[dz].items() if n not in E))
say('within 2 R500: empty places, others', inside(.012, 2), (2, 9))
p = {(dz, lim): chance(inside(dz, lim)[0], 4, inside(dz, lim)[1], 338) for dz in N for lim in (1, 2, 3)}
say('nine chances: smallest, largest', (round(min(p.values()), 3), round(max(p.values()), 3)), (.003, .046)); say('the one for 2 R500 and 0.012', round(p[.012, 2], 3), .005)
say('others within 5 R500, and further out', (sum(r[0] < 5 for n, r in M.items() if n not in E), sum(r[0] >= 5 for n, r in M.items() if n not in E)), (30, 308))
Z = {s[0]: s[1] for s in S}; SOUTH = {s[0]: s[3] < -1 for s in S}; like = {e: [M[n][0] < 2 for n in Z if n not in E and abs(Z[n] - Z[e]) < .01 + 1e-9 and SOUTH[n] == SOUTH[e]] for e in E}
say('others at the same redshift and in the same half of the sky, within 2 R500', [(sum(v), len(v)) for v in like.values()], [(3, 74), (2, 77), (3, 71), (0, 33)])
q = [1.0]
for v in like.values(): f = sum(v) / len(v); q = [(q[j] if j < len(q) else 0) * (1 - f) + (q[j - 1] * f if j else 0) for j in range(len(q) + 1)]
say('chance that two or more of the four do', round(1 - q[0] - q[1], 3), .004)
tight = {n: nearest(U[n], Z[n], .005)[0] for n in Z}; t = [(sum(tight[e] < lim for e in E), sum(r < lim for n, r in tight.items() if n not in E)) for lim in (1, 2, 3)]; say('window of 0.005: empty places, others, chance', [(a, b, round(chance(a, 4, b, 338), 3)) for a, b in t], [(1, 1, .023), (1, 4, .057), (1, 7, .091)])
turned = [nearest(unit(s[2] + t, s[3]), s[1], .012)[0] < 2 for t in range(10, 360, 10) for s in S]; say('turned around the sky by 10 to 350 degrees: in 100 within 2 R500, and at the real places', (round(100 * sum(turned) / len(turned), 1), round(100 * 11 / 342, 1)), (.2, 3.2)); say('that many of 342 by mere chance', round(342 * sum(turned) / len(turned), 1), .7)
say("neighbors.csv holds the same distances", all((r['distance_in_R500'] == '') == (M[r['name']][0] >= 5) and (r['distance_in_R500'] == '' or abs(float(r['distance_in_R500']) - M[r['name']][0]) < .012) for r in read(HERE, 'neighbors')), True)
print("2. The page's second list")
T = read(PAGE, 'second_analysis'); two = []
for dz in (.008, .012, .02):
    near = {'no plausible galaxy near': [], 'host': []}
    for t in T:
        if t['result'] in near: near[t['result']].append(nearest(unit(float(t['ra_deg']), float(t['dec_deg'])), float(t['redshift']), dz)[0] < 2)
    e, h = near['no plausible galaxy near'], near['host']; two.append(chance(sum(e), len(e), sum(h), len(h)))
    if dz == .012: say('within 2 R500: without a plausible galaxy, with a host', (sum(e), len(e), sum(h), len(h)), (2, 6, 18, 448))
say('chance, three redshift windows', (round(min(two), 2), round(max(two), 2)), (.02, .03))
print('3. Galaxies of 6dF')
G = [(unit(float(g['ra_deg']), float(g['dec_deg'])), float(g['redshift'])) for g in read(HERE, 'galaxies_6dF')]
near = lambda n, z, mpc, dz: [g for g in G if abs(g[1] - z) < dz and angle(U[n], g[0]) * scale(z) < mpc]
count = {s[0]: len(near(s[0], s[1], 1.5, 2500 / C)) for s in S if s[3] < -1}; Z = {s[0]: s[1] for s in S}
say('neighbors.csv holds the same counts', all(r['galaxies_6dF_within_1.5_mpc'] == str(count.get(r['name'], '')) for r in read(HERE, 'neighbors')), True)
for n, text in (('2021aaga', (17, 47, 3, 4)), ('2017iyk', (11, 43, 1, 1)), ('2016itl', (1, 64, 3.5, 56))):
    v = [c for m, c in count.items() if m not in E and abs(Z[m] - Z[n]) < .008]; say(f'SN {n}: galaxies, others at its redshift, their middle value, as many or more', (count[n], len(v), middle(v), sum(c >= count[n] for c in v)), text)
for n, text in (('2021aaga', (11, 8)), ('2017iyk', (5, 5))):
    v = near(n, Z[n], 1., .012); say(f"SN {n}: galaxies within 1 Mpc and 0.012, with the cluster's speed (1,500 km/s)", (len(v), sum(abs(g[1] - M[n][3]) / (1 + M[n][3]) * C < 1500 for g in v)), text)
a, z = min((angle(U['2016itl'], g[0]), g[1]) for g in G); say('SN 2016itl: nearest galaxy, arcseconds, redshift, kpc', (round(a * 206264.8), round(z, 4), round(a * scale(z) * 1000, -1)), (124, .0415, 100))
print('4. How many would we expect?')
n = sum(r[0] < 1.5 for r in M.values()); say('supernovae within 1.5 R500, without a host', (n, sum(M[e][0] < 1.5 for e in E)), (8, 2))
say('4 of 23, and 3 of 16, times 8', (round(n * 4 / 23, 1), round(n * 3 / 16, 1)), (1.4, 1.5))
print('All numbers agree.' if not bad else f'{bad} numbers differ.'); raise SystemExit(bool(bad))
