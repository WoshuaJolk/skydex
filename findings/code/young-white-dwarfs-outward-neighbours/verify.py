"""Recomputes the page's numbers for the pairs around young white dwarfs from their Gaia DR4 rows. Run: uv run --with numpy,scipy python verify.py
Controls of the first count are counted from their attached pair lists (angles already worked out). Controls of the second count are attached as totals only (counts.csv).
1. Directions: separation, speed and angle of every pair, again from the Gaia DR4 rows (both formulas).
2. Quarters: how many neighbours move outward, sideways, inward; chance of so many outward if all directions were equal.
3. Clock: separation / speed against the cooling age, with the ages shuffled among the white dwarfs; also split by the source of the temperature.
4. The tests fixed beforehand, from test_pairs.csv.  5. Line-of-sight velocities.
Angle: 0 = straight away from the white dwarf, 180 = straight towards it. Outward = within 45 degrees of 0."""
import csv, os
import numpy as np
from scipy.stats import binom, chi2
os.chdir(os.path.dirname(os.path.abspath(__file__)))
K = 4.740470446; PC_MYR = 1.0227121650537077   # km/s per (mas/yr x kpc); pc travelled in 1 Myr at 1 km/s
def table(f): return list(csv.DictReader(open(f)))
num = lambda s: float(s) if s not in ('', 'nan') else np.nan
G = {r['source_id']: {k: num(v) for k, v in r.items() if k not in ('source_id', 'kind')} for r in table('gaia_rows.csv')}
P = table('pairs.csv')

def axes(ra, de):
    a, d = np.radians(ra), np.radians(de)
    return (np.array([-np.sin(a), np.cos(a), 0]), np.array([-np.sin(d)*np.cos(a), -np.sin(d)*np.sin(a), np.cos(d)]),
            np.array([np.cos(d)*np.cos(a), np.cos(d)*np.sin(a), np.sin(d)]))
def first(w, s):
    """The star's space velocity (its own Gaia radial velocity if good to 8 km/s, otherwise 0), seen from the white dwarf's direction, minus the white dwarf's motion. Distance: the white dwarf's."""
    d = 1/w['parallax']; e0, n0, r0 = axes(w['ra'], w['dec']); e, n, r = axes(s['ra'], s['dec'])
    rv = s['radial_velocity'] if s['radial_velocity_error'] < 8 else 0.
    off = d*1e3*(r/(r@r0) - r0); V = K*d*(s['pmra']*e + s['pmdec']*n) + rv*r
    x = np.array([off@e0, off@n0]); v = np.array([V@e0 - K*d*w['pmra'], V@n0 - K*d*w['pmdec']])
    return np.hypot(*x), np.hypot(*v), np.degrees(np.arctan2(v[0]*x[1] - v[1]*x[0], v@x))
GAL = np.array([[-0.0548755604, -0.8734370902, -0.4838350155], [0.4941094279, -0.4448296300, 0.7469822445], [-0.8676661490, -0.1980763734, 0.4559837762]])
SUN = GAL.T@np.array([11.1, 12.24, 7.25])
def second(w, s):
    """The white dwarf's space velocity (radial part: the Sun's motion mirrored) seen from the star's direction, taken off the star's motion. Distance: weighted mean of both parallaxes."""
    e0, n0, r0 = axes(w['ra'], w['dec']); e, n, r = axes(s['ra'], s['dec']); w1, w2 = s['parallax_error']**-2, w['parallax_error']**-2
    p = (s['parallax']*w1 + w['parallax']*w2)/(w1 + w2); V0 = K/p*(w['pmra']*e0 + w['pmdec']*n0) - (SUN@r0)*r0
    D = (K/p*s['pmra'] - V0@e)*e + (K/p*s['pmdec'] - V0@n)*n; o = (r0@r)*r - r0; o /= np.linalg.norm(o)
    return 2*np.arcsin(np.linalg.norm(r - r0)/2)*1e3/p, np.hypot(D@e, D@n), np.degrees(np.arctan2(D@np.cross(r, o), D@o))
quarter = lambda a: (np.floor((np.asarray(a) + 45) % 360/90)).astype(int)   # 0 outward, 1 sideways, 2 inward, 3 sideways

print('1. Directions recomputed from the Gaia rows')
for f, k in ((first, '1'), (second, '2')):
    R = [r for r in P if r['sep%s_pc' % k]]; X = np.array([f(G[r['white_dwarf']], G[r['star']]) for r in R]); Y = np.array([[float(r[c % k]) for c in ('sep%s_pc', 'speed%s_kms', 'angle%s_deg')] for r in R])
    da = np.abs((X[:, 2] - Y[:, 2] + 180) % 360 - 180)
    print(f'   {f.__name__} analysis: {len(R)} pairs; largest difference {np.abs(X[:,0]-Y[:,0]).max():.4f} pc, {np.abs(X[:,1]-Y[:,1]).max():.4f} km/s, {da.max():.2f} degrees; other quarter: {(quarter(X[:,2]) != quarter(Y[:,2])).sum()}')
near = {r['white_dwarf']: G[r['white_dwarf']]['parallax'] > 2 for r in P}; rng = np.random.default_rng(1)

print('\n2. Quarters (outward / sideways / inward / sideways)')
def line(name, n):
    N = sum(n); c = sum((x - N/4)**2/(N/4) for x in n)
    print(f'   {name:62s} {n[0]}/{n[1]}/{n[2]}/{n[3]} of {N}: {100*n[0]/N:.1f} % outward, {N/4:.1f} expected, p {binom.sf(n[0]-1, N, .25):.1e}, four quarters equal p {chi2.sf(c, 3):.1e}, excess over the mean of the other three {n[0]-sum(n[1:])/3:.0f}')
for k in '12':
    for nm, side in (('under 500 pc', True), ('500-770 pc', False)):
        R = [r for r in P if r['sep%s_pc' % k] and near[r['white_dwarf']] == side]; q = quarter([float(r['angle%s_deg' % k]) for r in R]); line(f'analysis {k}, white dwarfs under 10 Myr, {nm}', np.bincount(q, minlength=4))
        w = np.array([r['white_dwarf'] for r in R]); u, j = np.unique(w, return_inverse=True); o = np.bincount(j, q == 0); a = np.bincount(j); B = [o[i].sum()/a[i].sum() for i in rng.integers(0, len(u), (4000, len(u)))]
        s = np.argsort([float(r['sep%s_pc' % k]) for r in R]); _, i = np.unique(w[s], return_index=True)
        print(f'       {len(u)} white dwarfs; outward share when they are drawn again at random: {np.percentile(B, 2.5):.3f} to {np.percentile(B, 97.5):.3f} (95 %)'); line('       nearest neighbour only', np.bincount(q[s][i], minlength=4))
        S, V = (np.array([float(r[c % k]) for r in R]) for c in ('sep%s_pc', 'speed%s_kms')); line('       too fast to be bound (total mass 2.9 Suns)', np.bincount(q[V > np.sqrt(2*4.30091e-3*2.9/S)], minlength=4))
T = table('counts.csv')
GROUPS = ['white dwarfs 10-30 Myr, under 500 pc', 'white dwarfs 10-30 Myr, 500-770 pc', 'white dwarfs 200-1000 Myr, under 500 pc', 'ordinary stars, under 500 pc', 'ordinary stars, 500-770 pc', 'third sample: fainter or farther white dwarfs under 10 Myr',
          'moved centres, under 500 pc', 'moved centres, 500-770 pc', 'stars at other distances, under 500 pc', 'stars at other distances, 500-770 pc', 'faster stars (1.5-2 km/s), under 500 pc', 'faster stars (2-3 km/s), under 500 pc']   # group 1 to 12
L = table('control_pairs.csv') + table('selection_pairs.csv')
for g, name in enumerate(GROUPS, 1):
    n = np.bincount(quarter([float(r['angle_deg']) for r in L if r['group'] == str(g)]), minlength=4).tolist(); t = next([int(r[c]) for c in ('outward', 'sideways_a', 'inward', 'sideways_b')] for r in T if r['analysis'] == 'first' and r['centres'] == name)
    print(f'   counted from the attached list, {name}: {n}', 'as in counts.csv' if n == t else f'DIFFERENT from counts.csv {t}')
for r in T: line(f"{r['analysis']}: {r['centres']}", [int(r[c]) for c in ('outward', 'sideways_a', 'inward', 'sideways_b')])
for a in ('first', 'second'): o = [r for r in T if r['centres'].startswith('ordinary') and r['analysis'] == a]; line(a + ': ordinary stars, all', [sum(int(r[c]) for r in o) for c in ('outward', 'sideways_a', 'inward', 'sideways_b')])
A = {tuple(r[c] for c in ('white_dwarf', 'star')) for r in P if r['sep1_pc']}; B = {tuple(r[c] for c in ('white_dwarf', 'star')) for r in P if r['sep2_pc']}; print(f'   pairs: analysis 1 {len(A)}, analysis 2 {len(B)}, in both {len(A & B)}')
print('   under 500 pc: in both counts', len([1 for r in P if near[r['white_dwarf']] and r['sep1_pc'] and r['sep2_pc']]), 'pairs; outward in both', len([1 for r in P if near[r['white_dwarf']] and r['sep1_pc'] and r['sep2_pc'] and abs(float(r['angle1_deg'])) < 45 and abs(float(r['angle2_deg'])) < 45]))
for k in '12':
    R = [r for r in P if r['sep%s_pc' % k] and near[r['white_dwarf']]]; g = np.array([abs(float(r['angle%s_deg' % k])) for r in R]); new = np.array([r['listed_2021'] == '0' for r in R]); n_in, n_side = (g > 135).sum(), ((g >= 45) & (g <= 135)).sum()
    w, s = [G[r['white_dwarf']] for r in R], [G[r['star']] for r in R]; dp = np.array([abs(x['parallax'] - y['parallax']) for x, y in zip(w, s)]); e = np.array([np.hypot(x['parallax_error'], y['parallax_error']) for x, y in zip(w, s)]); p0 = np.array([x['parallax'] for x in w]); al = p0**2*np.array([float(r['sep%s_pc' % k]) for r in R])/1e3
    print(f'   analysis {k}, under 500 pc: within 15 degrees of straight away {(g < 15).sum()} of {len(g)} ({len(g)/12:.1f} expected); without pairs of the 2021 catalogue {(g[new] < 45).sum()} of {new.sum()} outward; inward {n_in} against {n_side/2:.1f} per sideways quarter, p {binom.cdf(n_in, n_in + n_side, 1/3):.3f}; outward minus sideways quarter {(g < 45).sum() - n_side/2:.0f}')
    print(f'       parallaxes: {(dp > 1.5*e).sum()} pairs differ by more than 1.5 combined errors, largest {(dp/e).max():.1f}, largest once the depth allowance is added {(dp/np.hypot(e, al)).max():.2f}; without those pairs {(g[dp <= 1.5*e] < 45).sum()} of {(dp <= 1.5*e).sum()} outward; depth allowed, middle value {np.median(1.5*np.hypot(e, al)/p0**2*1e3):.0f} pc')

SPEC = {'1': ('kilic', 'snow'), '2': ('kilic26', 'gian11', 'bedard20', 'guo22', 'warwick')}   # temperatures from lists of spectra; the Montreal database ('mwdd') mixes both kinds
print('\n3. Clock: pairs whose separation / speed is within a factor 2 of the cooling age')
for k in '12':
    for nm, side in (('under 500 pc', True), ('500-770 pc', False)):
        R = [r for r in P if r['sep%s_pc' % k] and near[r['white_dwarf']] == side]; q = quarter([float(r['angle%s_deg' % k]) for r in R]); w = np.array([r['white_dwarf'] for r in R]); u, i, j = np.unique(w, return_index=True, return_inverse=True)
        age = np.log10([float(r['age%s_myr' % k]) for r in R])[i]; t = np.log10([float(r['sep%s_pc' % k])/float(r['speed%s_kms' % k])/PC_MYR for r in R])
        for lab, m in (('outward', q == 0), ('other three', q > 0)):
            f = lambda a: int((np.abs(t[m] - a[j][m]) < .3).sum()); S = np.array([f(rng.permutation(age)) for _ in range(20000)])
            print(f'   analysis {k}, {nm:12s} {lab:11s}: {f(age)} of {m.sum()}; shuffled ages {S.mean():.1f} +- {S.std():.1f}; p {(S >= f(age)).mean():.4f}')

    for lab, spec in (('from spectra', True), ('all others', False)):
        R = [r for r in P if r['sep%s_pc' % k] and near[r['white_dwarf']] and (r['temp%s_source' % k] in SPEC[k]) == spec]; m = np.array([abs(float(r['angle%s_deg' % k])) < 45 for r in R]); u, i, j = np.unique([r['white_dwarf'] for r in R], return_index=True, return_inverse=True)
        age = np.log10([float(r['age%s_myr' % k]) for r in R])[i]; t = np.log10([float(r['sep%s_pc' % k])/float(r['speed%s_kms' % k])/PC_MYR for r in R]); f = lambda a: int((np.abs(t[m] - a[j][m]) < .3).sum()); S = np.array([f(rng.permutation(age)) for _ in range(20000)])
        print(f'   analysis {k}, under 500 pc, outward, temperatures {lab:12s}: {f(age)} of {m.sum()}; shuffled within this group {S.mean():.1f} +- {S.std():.1f}; p {(S >= f(age)).mean():.4f}')

print('\n4. Tests fixed beforehand (white dwarfs under 3 Myr, 0.1-10 pc, under 1.5 km/s): stars in the outward box, and in the same box with the velocities turned by 90, 180, 270 degrees')
def box(S, V, ang, err, age, factor, turn):
    """outward speed x age / separation within the factor; sideways speed under 0.35 of the outward speed, with 1.5 errors allowed"""
    a = np.radians(ang - turn); out, side = V*np.cos(a), V*np.sin(a); u = out*age*PC_MYR/S; return (S > .1) & (S < 10) & (V < 1.5) & (u > 1/factor) & (u < factor) & (np.abs(side) < np.hypot(.35*out, 1.5*err))
for name, factor, lab in (('first', 3, 'under 500 pc, factor 3 (passed: rule p < 0.001)'), ('first_complete', 3, 'the same with six pairs that the first download had left out'), ('far_narrow', 1.7, '500-770 pc, factor 1.7 and depth within 1.5 errors (failed: rule p < 0.01)'), ('far_as_first', 3, '500-770 pc, limits of the first test (decided nothing)')):
    R = [r for r in table('test_pairs.csv') if r['test'] == name or (name == 'first_complete' and r['test'] in ('first', 'first_extra'))]; X = np.array([first(G[r['white_dwarf']], G[r['star']]) for r in R]); Y = np.array([[float(r[c]) for c in ('sep_pc', 'speed_kms', 'angle_deg', 'speed_error_kms', 'age_myr')] for r in R]).T
    n = [int(box(X[:, 0], X[:, 1], X[:, 2], Y[3], Y[4], factor, t).sum()) for t in (0, 90, 180, 270)]; L = [sum(int(r[c]) for r in R) for c in ('outward', 'turned_90', 'turned_180', 'turned_270')]
    print(f'   {lab}: {n[0]} outward, turned {n[1]}, {n[2]}, {n[3]} (mean {sum(n[1:])/3:.1f}); p {binom.sf(n[0]-1, sum(n), .25):.1e}; table says {L}; largest difference in separation, speed {np.abs(X[:, 0]-Y[0]).max():.4f} pc, {np.abs(X[:, 1]-Y[1]).max():.4f} km/s')

for a in (7.33e-5, 1.24e-4): print(f'   three tests fixed beforehand taken together (Fisher; p {a:.1e}, 0.153 and 0.45): p {chi2.sf(-2*np.log([a, .153, .45]).sum(), 6):.1e}')
print('\n5. Line-of-sight velocities (velocities.csv), error under 25 km/s')
V = [r for r in table('velocities.csv') if float(r['error_kms']) < 25]
for lab, m in (('outward', [r for r in V if r['quarter'] == 'outward']), ('other', [r for r in V if r['quarter'] != 'outward'])):
    d = np.array([abs(float(r['difference_kms'])) for r in m]); e = np.array([float(r['error_kms']) for r in m]); print(f'   {lab}: {len(m)} pairs, {(d < 2.5*e).sum()} agree within 2.5 sigma, median difference {np.median(d):.0f} km/s, {len({r["white_dwarf"] for r in m})} white dwarfs')
