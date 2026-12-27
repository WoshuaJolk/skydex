"""Recomputes the numbers of the entry from the attached tables (a few seconds). Run: uv run --with numpy,pandas,scipy python check_numbers.py"""
import numpy as np, pandas as pd
from scipy.stats import fisher_exact, mannwhitneyu, spearmanr

t = pd.concat([pd.read_csv('sample_1.csv'), pd.read_csv('sample_2.csv')])
stars = pd.read_csv('stars.csv')
quiet = pd.read_csv('quiet_stars.csv')
prof = pd.read_csv('profiles.csv')


def share(k, n):
    return f'{k} of {n} = {100 * k / n:.2f} %'


def two(a, b, c, d):
    """a of b against c of d, with the chance of such a difference (Fisher's exact test)"""
    return f'{share(a, b)} against {share(c, d)}; chance {fisher_exact([[a, b - a], [c, d - c]])[1]:.2g}'


def compare(kind, flag, label, keep, motion=None):
    s, h = t[(t[kind] == 'S') & keep], t[(t[kind] == 'H') & keep]
    if motion: s = s[s.motion == motion]
    print(f'  {label}: {two(int(s[flag].sum()), len(s), int(h[flag].sum()), len(h))}')


print('BLUE STRAGGLERS AGAINST HORIZONTAL-BRANCH STARS')
for name, keep in (('Without stars that Gaia flags as variable', t.gaia_variable == 0), ('All stars', t.gaia_variable >= 0)):
    print(name)
    compare('type1', 'flag1', 'method 1, extra light', keep)
    compare('type2', 'light2', 'method 2, blind run (only objects DESI labels as stars), extra light', keep & (t.star_label == 1))
    compare('type2', 'nocomp2', 'method 2, blind run, not explained by a companion', keep & (t.star_label == 1))
    compare('type2', 'light2', 'method 2, with the objects DESI labels as galaxies, extra light', keep)
    compare('type2', 'nocomp2', 'method 2, with those objects, not explained by a companion', keep)
print('Blue stragglers by motion against all horizontal-branch stars, without Gaia variables')
for m, n in (('h', 'halo'), ('b', 'between'), ('d', 'disk')):
    compare('type1', 'flag1', f'{n}, method 1', t.gaia_variable == 0, m)
    compare('type2', 'light2', f'{n}, method 2', t.gaia_variable == 0, m)
    compare('type2', 'nocomp2', f'{n}, method 2, not explained by a companion', t.gaia_variable == 0, m)
print('Blue stragglers with a score below -5 in method 1 (line too deep):', int((t[t.type1 == 'S'].score1 < -5).sum()))

print('\nTHE LIST:', len(stars), 'stars; motion', stars.motion.value_counts().to_dict(), '; labelled by DESI', stars.desi_class.value_counts().to_dict())
print(f'  listed temperature over 6,600 K: {(stars.teff_k > 6600).sum()}, over 7,000 K: {(stars.teff_k > 7000).sum()}; brighter than G = 15: {(stars.gmag < 15).sum()}')
m = stars[stars.score2.notna()]
g = m[m.quality2 == 1]
print(f'  method 2 measured {len(m)}: score over 5 in {(m.score2 > 5).sum()}; good spectra {len(g)}: over 5 in {(g.score2 > 5).sum()}')
f2 = t[(t.type2 == 'S') & (t.light2 == 1)]
o = f2[~f2.desi_targetid.isin(stars.desi_targetid)]
print(f'  the other way: method 2 flags {len(f2)} blue stragglers, {len(f2) - len(o)} are on the list, {len(o)} are not; of those {o.score1.notna().sum()} have a score from method 1, median {o.score1.median():.1f}, over 3 in {(o.score1 > 3).sum()}')
a, b = m.no_companion1 == 1, m.nocomp2 == 1
print(f'  companion test: passed in both methods {(a & b).sum()} of {len(m)}, in one {(a ^ b).sum()}, in none {(~a & ~b).sum()}')
both = stars.gaia_dr3.isin(m[a & b].gaia_dr3)
o = stars.sdss_best_score.dropna()
print(f'  older SDSS spectrum: {len(o)} stars, over 5 sigma {(o > 5).sum()}, over 3 sigma {(o > 3).sum()}')
w = stars.infrared_excess_mag
print(f'  infrared excess over 0.25 mag: {(w > .25).sum()} of {w.notna().sum()}; passing both companion tests {(both & (w > .25)).sum()} of {(both & w.notna()).sum()}, the rest {(~both & (w > .25)).sum()} of {(~both & w.notna()).sum()}')
print(f'  in VSX: {stars.vsx_type.notna().sum()}, eclipsing or RS type {stars.vsx_type.isin(["E", "EA", "EB", "EW", "RS"]).sum()}, RS alone {(stars.vsx_type == "RS").sum()}')

print('\nZTF')
z = stars.ztf_points >= 80
per = stars.wave_period_d.notna()
p, q = stars[z & per], quiet[quiet.periodic == 1]
print(f'  repeating: {two(len(p), int(z.sum()), len(q), len(quiet))}')
print(f'  passing both companion tests {(both & z & per).sum()} of {(both & z).sum()}, the rest {(~both & z & per).sum()} of {(~both & z).sum()}')
r, rq = p.amp_r / p.amp_g, q.amp_r / q.amp_g
print(f'  red over green swing: median {r.median():.2f} and {rq.median():.2f}; over 1.1 {(r > 1.1).sum()} of {r.notna().sum()} and {(rq > 1.1).sum()} of {rq.notna().sum()}')
print(f'  twice the wave period between 1 and 5 days: {(2 * p.wave_period_d).between(1, 5).sum()} of {len(p)}; repeating and not in VSX: {p.vsx_type.isna().sum()}')
v = p[p.vsx_period_d.notna()]
k = v.vsx_period_d / v.wave_period_d
print(f'  period also in VSX: {len(v)} stars; listed = twice our cycle {np.isclose(k, 2, atol=.01).sum()}, = our cycle {np.isclose(k, 1, atol=.01).sum()}, other {(~np.isclose(k, 2, atol=.01) & ~np.isclose(k, 1, atol=.01)).sum()} (see period_note)')

print("\nGAIA'S OWN H-ALPHA WIDTH (positive = dark line)")
for rel, c in (('DR3', 'gaia_ha'), ('DR4', 'gaia4_ha')):
    a, b = stars.dropna(subset=[f'{c}_nm']), quiet.dropna(subset=[f'{c}_nm'])
    da, db = 10 * (a[f'{c}_model_nm'] - a[f'{c}_nm']), 10 * (b[f'{c}_model_nm'] - b[f'{c}_nm'])
    print(f'  {rel}: {len(a)} stars of the list, {len(b)} quiet stars: weaker than its model by {da.median():.2f} and {db.median():.2f} A (median), chance {mannwhitneyu(da, db).pvalue:.1g}; rank correlation with extra_light_A {spearmanr(da, a.extra_light_A)[0]:.2f}')

print('\nALREADY KNOWN')
e = stars.earlier_halpha.dropna()
print(f'  in earlier lists of H-alpha emission stars: {len(e)}; by list', e.str.split('; ').explode().value_counts().to_dict())
print(f'  Gaia DR4 calls variable: {two(int(stars.gaia4_variable.sum()), len(stars), int(quiet.gaia4_variable.sum()), len(quiet))}')
g = stars.dropna(subset=['gaia4_eclipse_period_d'])
print(f'  eclipse period in Gaia DR4: {len(g)} stars, {g.vsx_type.isna().sum()} of them not in VSX; period over our cycle where we have one:', (g.gaia4_eclipse_period_d / g.wave_period_d).dropna().round(2).tolist())

print('\nTHIRD METHOD (stars with the most similar other lines)')
print(f'  score over 5 in {(stars.score3 > 5).sum()} of {stars.score3.notna().sum()}, over 4 in {(stars.score3 > 4).sum()}')

print('\nPROFILES')
# extra light again from the attached profiles: observed minus expected within 520 km/s, 2 A per bin
c = prof[(prof.velocity_km_s.abs() < 520) & prof.error.notna()]   # bins without an error were masked
e = ((c.observed - c.expected) * 2).groupby(c.gaia_dr3).sum()
d = e.reindex(stars.gaia_dr3).values - stars.extra_light_A.values
print(f'  extra light agrees with the table within {np.abs(d).max():.2f} A for all {len(d)} stars')
# where is the extra light centred? The velocities are counted from the star, so the Sun's rest frame is at minus its velocity
x = (c.observed - c.expected).clip(lower=0)
mid = ((x * c.velocity_km_s).groupby(c.gaia_dr3).sum() / x.groupby(c.gaia_dr3).sum()).reindex(stars.gaia_dr3).values
rv = stars.rv_km_s.values
near = np.abs(mid) < np.abs(mid + rv)
print(f'  centre of the extra light: median {np.median(mid):.0f} km/s from the star; closer to the star than to the rest frame of the Sun in {near[np.abs(rv) > 100].sum()} of the {(np.abs(rv) > 100).sum()} stars faster than 100 km/s')
