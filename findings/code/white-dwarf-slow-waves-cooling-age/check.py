"""Works out every number on the page from the attached tables. Needs numpy, scipy, pandas. About a minute.
Searches: a = Gaia and ZTF, sky north of -28 deg; b = blind recount of the brighter part of the same stars; c = Gaia alone, whole sky. -1 = star not in that search."""
import glob, os
import numpy as np, pandas as pd
from scipy.stats import beta, fisher_exact
os.chdir(os.path.dirname(os.path.abspath(__file__)))
rd = lambda k: pd.concat([pd.read_csv(f) for f in sorted(glob.glob(k))], ignore_index=True)
N, S, W, DE, FZ = rd('north_*.csv'), rd('south_*.csv'), rd('waves.csv'), rd('desi.csv').rename(columns={'age_desi': 'age'}), rd('freezing.csv')
AGES = [(.3, 1.12), (1.12, 2.5), (2.5, 3), (3, 99)]
sel = lambda d, r: d[(d.age >= r[0]) & (d.age < r[1])]
rng = np.random.default_rng(1)

def ci(k, n): return (100*beta.ppf(.025, k, n-k+1) if k else 0., 100*beta.ppf(.975, k+1, n-k))
def cells(d): return np.floor(d.mass/.05+1e-6).astype(int)*1000 + np.floor(d.g/.5).astype(int)*10 + d.part   # mass 0.05, G 0.5 mag, part of the sample
def ratio(d, w, r1, r2, n=20000):
    """rate at ages r1 over rate at ages r2 inside cells of equal mass, brightness and sample (Mantel-Haenszel, 95% range after Robins et al. 1986); p from redrawing which stars wave inside the cells"""
    x = pd.concat([sel(d, r1).assign(x=1), sel(d, r2).assign(x=0)]); T = x.assign(q=cells(x)).groupby('q').apply(lambda s: pd.Series(dict(n1=(s.x == 1).sum(), n0=(s.x == 0).sum(), a1=s[w][s.x == 1].sum(), a0=s[w][s.x == 0].sum())), include_groups=False)
    M = T.n1+T.n0; R, Q = (T.a1*T.n0/M).sum(), (T.a0*T.n1/M).sum(); v = ((T.a1+T.a0)*T.n1*T.n0/M**2 - T.a1*T.a0/M).sum()
    dist = sum(rng.hypergeometric(int(t.n1), int(t.n0), int(t.a1+t.a0), n) for t in T.itertuples() if t.a1+t.a0)
    if not Q: return np.inf, (np.nan, np.nan), (1+(dist >= T.a1.sum()).sum())/(n+1)
    e = np.exp(1.96*np.sqrt(v/(R*Q))); return R/Q, (R/Q/e, R/Q*e), (1+(dist >= T.a1.sum()).sum())/(n+1)

print('== 1. Counts'); DS = [('a: Gaia and ZTF, north', N, 'a'), ('b: blind recount, north, brighter than G 19', N[N.b >= 0], 'b'), ('c: Gaia alone, south', S, 'c'), ('c: Gaia alone, north', N[N.c >= 0], 'c')]
for lab, d, w in DS + [('a, first part (gave the age limits)', N[N.part == 1], 'a'), ('a, second part (searched afterwards)', N[N.part == 2], 'a')]:
    print(f'{lab}: {len(d)} stars, {d[w].sum()} waves'); 
    for r in AGES: s = sel(d, r); k = s[w].sum(); print(f'    {r[0]}-{r[1]} billion years: {k} of {len(s)} = {100*k/len(s):.2f}% ({ci(k, len(s))[0]:.2f}-{ci(k, len(s))[1]:.2f})')
    for r in ((.3, 1.12), (3, 99)): q = ratio(d, w, (1.12, 2.5), r); print(f'    1.12-2.5 over {r[0]}-{r[1]} at equal mass and brightness: {q[0]:.1f} ({q[1][0]:.0f} to {q[1][1]:.0f}), p {q[2]:.1g}')
s = N[N.g < 17.5]; print('a, brighter than G 17.5:', [(r, int(sel(s, r).a.sum()), len(sel(s, r))) for r in AGES])
for lab, z in (('brighter than G 17', W[W.g < 17]), ('fainter than G 19', W[W.g > 19])): v = z[['amp_ztf_pct', 'gaia_g_pct']].min(); print(f'smallest wave in stars {lab}: {v.iloc[0]}% in ZTF, {v.iloc[1]}% in Gaia')
z = W[(W.a == 1) & (W.age >= 1.12) & (W.age < 2.5)]; print(f'size in ZTF, middle to top, 1.12-2.5: 1% or more in {(z.amp_ztf_pct >= 1).sum()} of {len(z)}, median {z.amp_ztf_pct.median():.1f}%')
b = N[(N.a == 1) & (N.b >= 0)]; print(f'waves of a that b searched: {len(b)}, found by b too: {b.b.sum()}')

print('\n== 2. By mass (search a; b in brackets)'); MS = [(.5, .65), (.65, .8), (.8, .951)]; JS = np.r_[0, np.geomspace(.3, 200, 50)]
class Lik:
    """chance of the waves falling where they fall, given how many each cell of mass, brightness and sample holds; stars past a boundary count 1+J times"""
    def __init__(s, d, w):
        q = cells(d).values; f = d[w].values == 1; k = np.isin(q, np.unique(q[f])); s.d = d[k]; s.f = f[k]; u, s.q = np.unique(q[k], return_inverse=True); s.m = np.bincount(s.q[s.f], minlength=len(u)); s.n = np.bincount(s.q)
        s.age, s.T, s.core, s.fr = (s.d[c].values for c in ('age', 'teff', 'core', 'frozen'))
    def ll(s, I, f=None):
        f = s.f if f is None else f; m = np.bincount(s.q[f], minlength=len(s.n)); k = np.bincount(s.q[I], minlength=len(s.n)); return (np.log1p(JS)*(I & f).sum() - (m[:, None]*np.log(s.n[:, None]+JS*k[:, None])).sum(0) + (m*np.log(s.n)).sum()).max()
for lo, hi in MS:
    m = N[(N.mass >= lo) & (N.mass < hi)]; f = FZ[(FZ.mass > lo-.01) & (FZ.mass < hi+.01)]
    print(f'{lo}-{hi:.2f} Suns: ' + ', '.join(f'{r[0]}-{r[1]}: {sel(m, r).a.sum()} of {len(sel(m, r))} ({100*sel(m, r).a.mean():.2f}%)' for r in ((.3, 1.12), (1.12, 2), (2, 3), (3, 99))) + f' | core begins to freeze at {f.freezing_age.min()} to {f.freezing_age.max()} billion years; surface at 1.1 billion years {f.teff_at_1p1.min()} to {f.teff_at_1p1.max()} K')
    for w, d in (('a', m), ('b', m[m.b >= 0])):
        L = Lik(d[(d.age > .1) & (d.teff > 6400)], w); A = np.arange(.4, 2.2, .02); v = np.array([L.ll(L.age > x) for x in A]); ok = A[v > v.max()-2]; print(f'    {w}: rise at {A[v.argmax()]:.2f} billion years (2 in ln L: {ok.min():.2f} to {ok.max():.2f}), {L.f.sum()} waves')
m = N[(N.mass < .65) & (N.a == 1) & (N.age >= 1.12) & (N.age < 2.5)]; print(f'0.50-0.65 Suns, 1.12-2.5 billion years: {len(m)} waves, {(m.frozen == 0).sum()} in stars still too hot to have begun freezing')

print('\n== 3. What the two edges follow: gain in ln L over no edge')
for lab, d, w in [('a', N, 'a'), ('b', N[N.b >= 0], 'b'), ('c, whole sky', pd.concat([N[N.c >= 0], S]), 'c'), ('c, south', S, 'c')]:
    L = Lik(d[d.age > .1], w); hot = dict(age=[(x, L.age > x) for x in np.arange(.7, 1.8, .02)], surface_T=[(x, L.T < x) for x in range(7000, 11600, 100)], core_T=[(x, L.core < x) for x in np.arange(5, 9, .1)], freezing=[(1, L.fr == 1)]); cool = dict(surface_T=[(x, L.T > x) for x in range(5000, 7600, 100)], age=[(x, L.age < x) for x in np.arange(1.8, 5, .05)])
    for h, c in (('age', 'surface_T'), ('core_T', 'surface_T'), ('surface_T', 'surface_T'), ('freezing', 'surface_T'), ('age', 'age')): B = max((L.ll(I & J), x, y) for x, I in hot[h] for y, J in cool[c]); print(f'    {lab}: rise at one {h} ({B[1]:.2f}), fall at one {c} ({B[2]:.2f}): {B[0]:.1f}')
d = N[(N.age > .1) & (N.teff > 6400)]; L = Lik(d, 'a'); A = [L.age > x for x in np.arange(.7, 1.8, .04)]; T = [L.T < x for x in range(7000, 11600, 150)]; gap = lambda f: max(L.ll(I, f) for I in A) - max(L.ll(I, f) for I in T)
q = pd.Series(np.floor(np.log10(L.T)/.03).astype(int)*1000 + np.floor(L.d.g.values/.5).astype(int)*10 + L.d.part.values); G = [g.values for g in q.groupby(q).groups.values() if L.f[g.values].any()]; sh = []
for _ in range(200):
    f = L.f.copy()
    for g in G: f[g] = L.f[rng.permutation(g)]
    sh.append(gap(f))
print(f'a: age beats surface temperature by {gap(None):.1f}; with the waves handed out at random among stars of equal temperature and brightness, highest of 200: {max(sh):.1f}')
for lab, d, w in (('a', N, 'a'), ('b', N[N.b >= 0], 'b'), ('c, whole sky', pd.concat([N[N.c >= 0], S]), 'c')): o = d[d.age >= 1.12]; print(f'{lab}: older than 1.12 billion years, warmer than 6,400 K {o[o.teff > 6400][w].sum()} of {(o.teff > 6400).sum()}, cooler {o[o.teff <= 6400][w].sum()} of {(o.teff <= 6400).sum()}')

if 1:   # if waves began where the core begins to freeze, could errors in the masses hide it? True mass = listed mass + a random error; waves go to truly freezing stars 20 times as often
    d = N[N.age > .1]; Z = Lik(d, 'a'); q = cells(d).values; c = [(np.nonzero(q == k)[0], int(n)) for k, n in pd.Series((d.a == 1).values).groupby(q).sum().items() if n]; o = []
    def gap2(w): L = Lik(d.assign(w=w.astype(int)), 'w'); C = [L.T > x for x in range(5600, 7600, 200)]; return max(L.ll((L.age > x) & J) for x in np.arange(.7, 2.6, .05) for J in C) - max(L.ll((L.fr == 1) & J) for J in C)
    for _ in range(40):
        t = np.interp(d.mass+d.mass_err*rng.standard_normal(len(d)), FZ.mass, FZ.freezing_teff); p = np.where((d.teff < t) & (d.teff > 6400), 20., 1.); w = np.zeros(len(d), bool)
        for i, n in c: w[rng.choice(i, n, replace=False, p=p[i]/p[i].sum())] = True
        o.append(gap2(w))
    print(f'one age beats the start of freezing by {gap2((d.a == 1).values):.0f} in ln L; in 40 invented samples where waves do begin with freezing, by {min(o):.0f} to {max(o):.0f}')

print('\n== 4. Checks')
k = [(int(sel(DE, r).a.sum()), len(sel(DE, r))) for r in AGES]; print('DESI temperatures and masses:', k, 'p %.1g' % fisher_exact([[k[1][0], k[1][1]-k[1][0]], [k[0][0], k[0][1]-k[0][0]]], alternative='greater')[1])
TE = rd('tess.csv'); k = [(int(sel(TE, r).wave.sum()), len(sel(TE, r))) for r in AGES]; print('TESS periods over 72 minutes (Oliveira da Rosa et al. 2024), stars brighter than G 17:', k, 'p %.1g' % fisher_exact([[k[1][0], k[1][1]-k[1][0]], [k[0][0], k[0][1]-k[0][0]]], alternative='greater')[1], f'; {TE[TE.wave == 1].gaia_dr4.isin(W[W.a == 1].gaia_dr4).sum()} of {TE.wave.sum()} are also waves of a')
v = W[(W.c == 1) & (W.age >= 1.12) & (W.age < 2.5) & (W.gaia_g_pct > 0)]; av = lambda x, e: ((x/e**2).sum()/(1/e**2).sum(), (1/e**2).sum()**-.5); B, R = av(v.gaia_bp_pct/v.gaia_g_pct, v.bp_err/v.gaia_g_pct), av(v.gaia_rp_pct/v.gaia_g_pct, v.rp_err/v.gaia_g_pct); print(f'wave in blue over red light, {len(v)} stars of search c: {B[0]/R[0]:.2f} +- {B[0]/R[0]*np.hypot(B[1]/B[0], R[1]/R[0]):.2f}')
w = W[W.a == 1]; print(f'waves of a: {len(w)}; in VSX {w.vsx_name.notna().sum()}, in the TESS list of Oliveira da Rosa et al. (2024) {w.in_tess_list.sum()}')
