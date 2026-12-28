"""Do supergiants that varied strongly in Gaia (2014-2020) also vary strongly in ASAS-3 V (2000-2009)?
Needs only the csv files of this folder. usage: python measure.py   -> prints and writes numbers.json, results.csv
In the tables the comparison stars (Gaia fade under 0.35 mag) carry the short label 'calm'."""
import json, sys
import numpy as np, pandas as pd
from scipy.stats import fisher_exact, mannwhitneyu, rankdata, spearmanr, t as student

DEEP = 0.7                                       # V magnitudes; fixed before 111 of the 131 light curves were fetched
S = pd.read_csv('stars.csv', dtype={'gaia_dr4': str, 'matched_to': str}).set_index('star')
A = pd.read_csv(sys.argv[1] if len(sys.argv) > 1 else 'asas3_bins.csv'); G = pd.read_csv('gaia_visits.csv')

def deepest(t, z):
    """deepest bin that has another bin within 62 days at least half as deep"""
    for i in np.argsort(-z):
        w = np.abs(t-t[i]) <= 62; w[i] = False
        if w.any() and z[w].max() >= z[i]/2: return z[i], t[i]
    return 0., np.nan

def outside(t, m):
    """scatter of the curve with the main fade cut out (until back within a quarter of its depth, at least 120 days each side)"""
    z = m-np.median(m); i = a = c = int(np.argmax(z))
    while a > 0 and z[a] > z[i]/4: a -= 1
    while c < len(z)-1 and z[c] > z[i]/4: c += 1
    k = (t < min(t[a], t[i]-120)) | (t > max(t[c], t[i]+120)); return m[k].std() if k.sum() >= 12 else np.nan

for s, x in A[A.n >= 3].groupby('star'):
    if len(x) < 40: continue
    t, z = x.t.values, x.V.values-x.V.median(); f, when = deepest(t, z)
    S.loc[s, ['asas_fade', 'asas_fade_year', 'asas_rise', 'asas_scatter', 'V']] = f, 2000+(when-1544.5)/365.25, deepest(t, -z)[0], z.std(), x.V.median()
for s, x in G.groupby('star'):
    z = np.sort(x.G.values-x.G.median()); S.loc[s, ['g_fade', 'g_fade2', 'g_scatter', 'g_scatter_outside']] = z[-1], z[-2], z.std(), outside(x.t.values, x.G.values)
S.round(4).to_csv('results.csv'); q = S[S.asas_fade.notna()].copy(); F, C = q[q.group == 'fader'], q[q.group == 'calm']; N = {}

def compare(name, a, b, col='asas_fade', th=DEEP):
    n = [int((a[col] >= th).sum()), len(a), int((b[col] >= th).sum()), len(b)]; p = fisher_exact([[n[0], n[1]-n[0]], [n[2], n[3]-n[2]]])[1]
    N[name] = dict(faders=f'{n[0]}/{n[1]}', calm=f'{n[2]}/{n[3]}', ratio=round(n[0]/n[1]/(n[2]/n[3]), 1) if n[2] else None, p=float(f'{p:.1e}'))
compare('V fade >= 0.7 mag', F, C); compare('same, stars not seen before the rule was fixed', F[~F.seen_before], C[~C.seen_before]); compare('V fade >= 1.0 mag', F, C, th=1.0)
compare('same, without [W60] B90 among the comparison stars', F, C[C.name != '[W60] B90']); compare('V brightening >= 0.7 mag', F, C, 'asas_rise')
compare('same, faders whose second-faintest Gaia visit is also 0.5 mag down', F[F.g_fade2 >= .5], C); compare('V brightening >= 0.5 mag', F, C, 'asas_rise', .5)

def corr(a, b, fixed=()):
    """rank correlation of a and b with the ranks of the other quantities taken out"""
    k = np.isfinite(np.column_stack([q[c] for c in (a, b, *fixed)])).all(1); u = q[k]; Z = np.column_stack([np.ones(len(u))]+[rankdata(u[c]) for c in fixed])
    r = [rankdata(u[c])-Z@np.linalg.lstsq(Z, rankdata(u[c]), rcond=None)[0] for c in (a, b)]; c = np.corrcoef(*r)[0, 1]; n = len(u)-Z.shape[1]-1
    return dict(r=round(c, 2), p=float(f'{2*student.sf(abs(c)*np.sqrt(n/(1-c*c)), n):.1e}'), stars=len(u))
q['lmc'] = (q.cloud == 'LMC')*1.; base = ('Ks', 'G', 'bp_rp', 'lmc')
N['rank correlation: Gaia scatter, ASAS-3 scatter'] = corr('g_scatter', 'asas_scatter'); N['  at fixed Ks, G, colour, Cloud'] = corr('g_scatter', 'asas_scatter', base)
def spread(a, b, fixed=(), n=2000):
    """standard deviation and 95% range of that correlation when the stars are drawn again with replacement"""
    r = np.random.default_rng(11); M = q[[a, b, *fixed]].values; v = []
    for _ in range(n): u = np.apply_along_axis(rankdata, 0, M[r.integers(0, len(M), len(M))]); Z = np.column_stack([np.ones(len(u)), u[:, 2:]]); e = u[:, :2]-Z@np.linalg.lstsq(Z, u[:, :2], rcond=None)[0]; v.append(np.corrcoef(e.T)[0, 1])
    return dict(error=round(float(np.std(v)), 2), range95=[round(float(x), 2) for x in np.percentile(v, [2.5, 97.5])])
N['  error of the first number'] = spread('g_scatter', 'asas_scatter'); N['  error of the second number'] = spread('g_scatter', 'asas_scatter', base)
K = pd.read_csv('gaia_colours.csv').set_index('star'); q = q.join(K[['bp_scatter', 'rp_scatter']]); k = K.loc[F.index]
N['  the first number with Gaia BP and RP in place of G'] = [corr('bp_scatter', 'asas_scatter'), corr('rp_scatter', 'asas_scatter')]; N['faders with BP and RP at their faintest G visit; BP down by 0.4 mag or more, RP by 0.3 or more'] = [int((k.bp_at_g_minimum.notna() & k.rp_at_g_minimum.notna()).sum()), int(((k.bp_at_g_minimum >= .4) & (k.rp_at_g_minimum >= .3)).sum())]
def wilson(k, n, z=1.96): p = k/n; m = (p+z*z/2/n)/(1+z*z/n); h = z*np.sqrt(p*(1-p)/n+z*z/4/n/n)/(1+z*z/n); return [round(100*(m-h)), round(100*(m+h))]
N['V fade >= 0.7 mag, percent with 95% range'] = {l: [round(100*(x.asas_fade >= DEEP).mean()), *wilson(int((x.asas_fade >= DEEP).sum()), len(x))] for l, x in (('faders', F), ('calm', C))}
for l, x in (('calm stars', C), ('faders', F)): N[f'  {l} alone, scatter with scatter'] = [float(f'{v:.2g}') for v in spearmanr(x.g_scatter, x.asas_scatter)]; N[f'  {l} alone, fade with fade'] = [float(f'{v:.2g}') for v in spearmanr(x.g_fade, x.asas_fade)]
N['rank correlation: Gaia fade, ASAS-3 fade'] = corr('g_fade', 'asas_fade'); N['  at fixed Ks, G, colour, Cloud '] = corr('g_fade', 'asas_fade', base)
N['  also at fixed total Gaia scatter'] = corr('g_fade', 'asas_fade', base+('g_scatter',)); N['  instead at fixed total ASAS-3 scatter'] = corr('g_fade', 'asas_fade', base+('asas_scatter',))
N['  instead at fixed Gaia scatter outside the main fade'] = corr('g_fade', 'asas_fade', base+('g_scatter_outside',)); N['Gaia scatter outside the main fade, ASAS-3 fade, same fixed'] = corr('g_scatter_outside', 'asas_fade', base)
N['Gaia scatter outside the main fade, median'] = dict(faders=round(F.g_scatter_outside.median(), 3), calm=round(C.g_scatter_outside.median(), 3), p=float(f'{mannwhitneyu(F.g_scatter_outside.dropna(), C.g_scatter_outside.dropna()).pvalue:.1e}'))
N['faders whose scatter outside the fade is below the 75th percentile of the calm stars'] = int((F.g_scatter_outside < C.g_scatter_outside.quantile(.75)).sum())
N['V fade >= 0.7 mag by Gaia fade'] = {f'{lo}-{hi}': f"{int((z.asas_fade >= DEEP).sum())}/{len(z)}" for lo, hi in ((0, .15), (.15, .25), (.25, .35), (.5, .65), (.65, .8), (.8, 9)) for z in [q[(q.gaia_fade >= lo) & (q.gaia_fade < hi)]]}
rng = np.random.default_rng(3); g = [x for _, x in q.groupby('matched_to') if (x.group == 'fader').sum() == 1 and len(x) > 1]; ob = sum((x.asas_fade[x.group == 'fader'] >= DEEP).sum() for x in g)
sim = sum((rng.random(100000) < (x.asas_fade >= DEEP).mean()).astype(int) for x in g); N['labels shuffled inside the matched groups'] = dict(groups=len(g), observed=int(ob), shuffled_mean=round(sim.mean(), 1), shuffles=100000, shuffles_reaching_it=int((sim >= ob).sum()))
def fade_of(x):
    """V fade of one star from its bins, or None with fewer than 40 bins of 3 or more measurements"""
    x = x[x.n >= 3]; z = (x.V-x.V.median()).values
    if len(x) < 40: return dict(bins=len(x), v_fade=None)
    f, when = deepest(x.t.values, z); return dict(bins=len(x), v_fade=round(f, 2), year=round(2000+(when-1544.5)/365.25, 1), deepest_single_bin=round(z.max(), 2), scatter=round(z.std(), 3))

# the 11 Magellanic stars of the Skydex entry rsg-five-galaxy-episodic-dimmings, and two published cases
X = pd.read_csv('listed_bins.csv', dtype={'gaia_dr4': str}); ENTRY = ('[W60] A80', 'HV 1004', 'SP77 44-13', 'HV 2228', 'PMMR 116', 'HV 5848', '[W60] C2', 'HV 5845', 'HV 832', 'PMMR 83', 'HV 990')
bins_of = lambda l: X[X.name == l] if (X.name == l).any() else A[A.star == S.index[S.name == l][0]]
N['stars of the Skydex entry'] = L = {l: fade_of(bins_of(l)) for l in ENTRY}; N['  with enough bins, with a V fade >= 0.7 mag'] = [sum(v['v_fade'] is not None for v in L.values()), sum(int((v['v_fade'] or 0) >= DEEP) for v in L.values())]
N['four more stars of the sample that other Skydex entries list for fades'] = {l: fade_of(bins_of(l)) for l in ('HV 916', '2MASS J05202362-6933268', 'SP77 45-62', 'HV 5961')}
N['published cases'] = {l: fade_of(bins_of(l)) for l in ('[W60] B90', 'HV 11423')}

# PMMR 116 in single 30-day bins, the ten comparison stars of the Small Cloud in the same months, and the star that faded with it
year = lambda t: 2000+(t-1544.5)/365.25
def level(x, lo, hi): x = x[x.n >= 3]; w = year(x.t).between(lo, hi); return [round(float(v), 2) for v in (x.V[w]-x.V.median())]
pm = bins_of('PMMR 116'); smc = q[(q.group == 'calm') & (q.cloud == 'SMC')].index; summer = (2008.41, 2008.67); each = [v for v in (level(A[A.star == k], *summer) for k in smc) if v]
N['PMMR 116, V below its median'] = {k: level(pm, *w) for k, w in {'mid 2003': (2003.4, 2003.8), 'late 2005': (2005.4, 2006.1), 'early 2007': (2006.9, 2007.2), 'June to August 2008': summer}.items()}
N['  comparison stars of the Small Cloud, June to August 2008'] = dict(stars=len(each), median=round(float(np.median([np.median(v) for v in each])), 2), single_stars=sorted(round(float(np.median(v)), 2) for v in each))
for l, i in (('4687481024294949376 (0.4 deg away', '4687481024294949376'), ('4687408765770723200 (0.13 deg away', '4687408765770723200'), ('4685894639522689536 (PMMR 83, 0.6 deg away', '4685894639522689536')): N[f'  Gaia DR4 {l}, same field), same months'] = level(X[X.gaia_dr4 == i], *summer)

# HV 1004 on Harvard plates: B at its low spells
H = pd.read_csv('hv1004_plates.csv'); low = {'August 1944': (1944.6, 1944.7), 'July to September 1946': (1946.5, 1946.7), 'September 1948 to January 1949': (1948.69, 1949.07), '17 February 1949': (1949.13, 1949.14), '9 November 1950': (1950.85, 1950.86), 'October 1952': (1952.74, 1952.76)}
N['HV 1004, B at its low spells'] = {k: dict(plates=int(w.B.notna().sum()), median=round(w.B.median(), 1), brightest=round(w.B.min(), 1), faintest=round(w.B.max(), 1)) for k, (lo, hi) in low.items() for w in [H[H.year.between(lo, hi)]]}
N['  back up, 26 December 1953 to 3 January 1954'] = H[H.year.between(1953.98, 1954.01)].B.round(1).tolist(); N['  plates that do not list the star and are not drawn'] = {k: int(v) for k, v in H.note[H.note.str.startswith('not listed')].value_counts().items()}
N['  not seen, checked on the image, plate limits'] = H[H.note.str.startswith('not seen')].plate_limit.round(1).tolist()

# controls: planted fades (1 mag deep, 200 days to each side of the minimum) in comparison stars with V fades under 0.4 mag; the scatter correlation with the comparison stars at their true share
r2 = np.random.default_rng(5); hit = []
for s in C.index[C.asas_fade < .4]:
    x = A[(A.star == s) & (A.n >= 3)]; t = x.t.values
    for t0 in r2.uniform(2000, 5150, 15): v = x.V.values+np.clip(1-np.abs(t-t0)/200, 0, None); hit.append(deepest(t, v-np.median(v))[0] >= DEEP)
N['planted fades of 1 mag recovered'] = f'{sum(hit)}/{len(hit)}'
w = [spearmanr(*pd.concat([F.sample(50, replace=True, random_state=i), C.sample(324, replace=True, random_state=i)])[['g_scatter', 'asas_scatter']].values.T)[0] for i in range(300)]; N['scatter correlation, comparison stars drawn up to their share of the parent list (324 to 50)'] = round(float(np.median(w)), 2)

# the second agent's sample (every bin counted; strict = zero points aligned and bins of 3 or more, like the rule above)
B2 = pd.read_csv('second_agent.csv', dtype={'gaia_dr4': str, 'matched_to': str}); T2 = {}
for lab in ('all', 'strict', 'mag1', 'mag2', 'mag3', 'mag4'):
    e = B2[B2[f'bins_{lab}'] >= 40]; u, v = (e[e.group == g][f'fade_{lab}'] >= DEEP for g in ('fader', 'calm')); T2[lab] = [f'{u.sum()}/{len(u)}', f'{v.sum()}/{len(v)}']
e = B2[B2.bins_all >= 40]; g2 = [x for _, x in e.groupby('matched_to') if (x.group == 'fader').any() and (x.group == 'calm').any()]; near = pd.concat([x[x.order <= 1] for x in g2]); T2['all, nearest comparison star only'] = [f'{(z.fade_all >= DEEP).sum()}/{len(z)}' for z in (near[near.group == 'fader'], near[near.group == 'calm'])]
new = e[~e.in_first_sample & (e.group == 'calm')]; T2['all, comparison stars that are not in the first sample'] = f'{(new.fade_all >= DEEP).sum()}/{len(new)}'; T2['faders also in the first sample'] = f"{e[e.group == 'fader'].in_first_sample.sum()}/{(e.group == 'fader').sum()}"; e3 = B2[(B2.bins_strict >= 40) & (B2.group == 'fader')]; T2['strict, faders also in the first sample'] = f'{e3.in_first_sample.sum()}/{len(e3)}'; T2['comparison stars also in the first sample'] = f"{e[e.group == 'calm'].in_first_sample.sum()}/{(e.group == 'calm').sum()}"
N['second agent, V fade >= 0.7 mag'] = T2
P = pd.read_csv('plates.csv'); a, b = P[P.group == 'dimmer'], P[P.group == 'control']; f = lambda x: max(x.episodes.sum(), .01)/x.years.sum()
bs = [f(a.iloc[rng.integers(0, len(a), len(a))])/f(b.iloc[rng.integers(0, len(b), len(b))]) for _ in range(20000)]
N['Harvard plates, episodes of 0.6 mag or more'] = dict(dimmers=f'{a.episodes.sum()} in {a.years.sum():.0f} star-years, {len(a)} stars', controls=f'{b.episodes.sum()} in {b.years.sum():.0f} star-years, {len(b)} stars', ratio=round(f(a)/f(b), 2), range95=[round(v, 1) for v in np.percentile(bs, [2.5, 97.5])])
out = json.dumps(N, indent=1, ensure_ascii=False, default=float); open('numbers.json', 'w').write(out); print(out)
