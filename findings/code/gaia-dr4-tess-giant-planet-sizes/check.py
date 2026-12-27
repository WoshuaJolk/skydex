"""The measured numbers on the page, from the attached tables. usage: python check.py   (numpy and pandas, about a minute)"""
import numpy as np,pandas as pd; from transit import loss,separation
P=pd.read_csv('planets.csv').set_index('name'); V=pd.read_csv('visits.csv'); S=pd.read_csv('sectors.csv'); Z=pd.read_csv('zero_test.csv'); NB=10000
# --- part 1: Gaia. Predicted loss for every visit, with the published radius ratio and with the TGLC one
for b in ('G','RP'):
    for n,g in V[V.band==b].groupby('planet'):
        r=P.loc[n]; z=separation(g.hours_from_middle,r.b,r.T14_h,r.rp_published)
        V.loc[g.index,'pub']=loss(z,r.rp_published,r['u1_'+b],r['u2_'+b]); V.loc[g.index,'tglc']=loss(z,r.rp_tglc,r['u1_'+b],r['u2_'+b]) if r.rp_tglc>0 else 0.
P['depth']=[loss(b,p,u,v)[0] if b==b else np.nan for b,p,u,v in zip(P.b,P.rp_published,P.u1_G,P.u2_G)]
def cuts(b):                                                                      # fixed before the first result: G 6-15, depth over 0.2 %, transit time known to a quarter of the transit, scatter under half the depth, not grazing
    s=V[V.band==b].groupby('planet').error.min().reindex(P.index); return P.G.between(6,15)&(P.depth>.002)&(P.sig_t_d<P.T14_h/24/4)&(s<P.depth/2)&(P.visits_outside>=10)&(P.b+P.rp_published<1)
OK={b:cuts(b) for b in ('G','RP')}
def ratio(names,b='G',limit=3,nb=NB,seed=1):
    """one common factor between measured and predicted loss; visits over 3 sigma count less (Huber); error from redrawing planets"""
    k=[n for n in P.index[OK[b]] if n in set(names)]; v=V[(V.band==b)&V.planet.isin(k)&(V['pub']>0)]; c,u=pd.factorize(v.planet); y=v.loss.values; s=v.error.values
    N=np.vstack([np.ones(len(u),int)]+[np.bincount(np.random.default_rng([seed,i]).integers(0,len(u),len(u)),minlength=len(u)) for i in range(nb)])[:,c]; o=[]
    for col in ('pub','tglc'):
        m=v[col].values
        if m.max()==0: continue
        a=(N*(y*m/s**2)).sum(1)/(N*(m*m/s**2)).sum(1)
        for _ in range(12 if limit else 0): w=N*np.minimum(1,limit*s/np.maximum(abs(y-a[:,None]*m),1e-12)); a=(w*(y*m/s**2)).sum(1)/(w*(m*m/s**2)).sum(1)
        o.append(a)
    W=(v['pub']**2/v.error**2).groupby(v.planet).sum().sort_values(ascending=False); return dict(n=len(u),v=len(v),a=o,exp=(v['pub']*v.tglc/s**2).sum()/(v['pub']**2/s**2).sum(),top=W)
f=lambda a:f'{a[0]:.3f} +- {a[1:].std():.3f} (95%: {np.percentile(a[1:],2.5):.3f} to {np.percentile(a[1:],97.5):.3f})'
def show(t,r): print(f"  {t}: {r['n']} planets, {r['v']} visits; Gaia/published {f(r['a'][0])}"+(f"; Gaia/TGLC {f(r['a'][1])}" if len(r['a'])>1 else '')); return r
T=P.index[P.group=='tess']; C=P.index[P.group=='control']; odd=['TOI-4329 b','TOI-2109 b']
print('GAIA, G band'); main=show('Han et al. TESS-dependent',ratio(T)); ctl=show('control, measured before TESS',ratio(C))
print(f"  if the TGLC radii were right, Gaia/published would be {main['exp']:.3f}"); print(f"  TGLC over control: {f(main['a'][1]/ctl['a'][0])}; draws at or above 1: {(main['a'][1][1:]/ctl['a'][0][1:]>=1).mean():.4f}. Published over control: {f(main['a'][0]/ctl['a'][0])}")
win=lambda r:(abs(r['a'][0][1:]/ctl['a'][0][1:]-1)<abs(r['a'][1][1:]/ctl['a'][0][1:]-1)).mean(); print(f"  redraws in which the published radii fit better than the TGLC ones, both measured against the control: {win(main):.3f}")
print(f"  share of the weight in the ten heaviest planets {main['top'][:10].sum()/main['top'].sum():.2f}, in {main['top'].index[0]} {main['top'].iloc[0]/main['top'].sum():.2f}")
print('GAIA, RP band (separate detectors)'); show('Han et al.',ratio(T,'RP')); show('control',ratio(C,'RP'))
print('VARIANTS, G band'); two=show('without TOI-4329 b and TOI-2109 b',ratio(set(T)-set(odd))); print(f'   published radii fit better in {win(two):.3f} of redraws'); [show(n+' alone',ratio([n],nb=1)) for n in odd]; show('without '+main['top'].index[0],ratio(set(T)-{main['top'].index[0]}))
show('no limit on wild visits',ratio(T,limit=0)); x=V[(V.planet.isin(P.index[OK['G']&(P.group=='tess')]))&(V.band=='G')&(V.loss>.2)]; print('   the visits behind that:',x[['planet','loss','pub']].round(3).values.tolist())
show('stars with < 1 % neighbour light',ratio([n for n in T if P.neighbour_light[n]<.01])); show('stars with < 3 % neighbour light',ratio([n for n in T if P.neighbour_light[n]<.03])); show('control, < 3 % neighbour light',ratio([n for n in C if P.neighbour_light[n]<.03]))
show('G < 13',ratio([n for n in T if P.G[n]<13])); show('control, G < 13',ratio([n for n in C if P.G[n]<13])); show('control, G > 13',ratio([n for n in C if P.G[n]>=13])); show("Han et al. Kepler planets",ratio(P.index[P.group=='kepler'])); show('Han et al. TESS-free planets',ratio(P.index[P.group=='tessfree']))
def even(names,col):
    """mean of the single planets; each error gets a common extra scatter (Paule & Mandel), so no planet dominates"""
    o=[]
    for n in [n for n in P.index[OK['G']] if n in set(names)]:
        g=V[(V.band=='G')&(V.planet==n)&(V['pub']>0)]; m=g[col].values; y=g.loss.values; s=g.error.values
        if not len(g): continue
        a=(y*m/s**2).sum()/(m*m/s**2).sum()
        for _ in range(20): w=np.minimum(1,3*s/np.maximum(abs(y-a*m),1e-12)); a=(w*y*m/s**2).sum()/(w*m*m/s**2).sum()
        o.append((a,(m*m/s**2).sum()**-.5))
    a,e=np.array(o).T; lo,hi=0.,3.
    for _ in range(60): t=(lo+hi)/2; w=1/(e**2+t**2); c=(w*a).sum()/w.sum(); lo,hi=(t,hi) if (w*(a-c)**2).sum()>len(a)-1 else (lo,t)
    return c,w.sum()**-.5,t,w.max()/w.sum()
p,q,c=even(T,'pub'),even(T,'tglc'),even(C,'pub'); r=q[0]/c[0]; e=r*np.hypot(q[1]/q[0],c[1]/c[0])
print(f"  planets counted more evenly (none over {q[3]*100:.0f} % of the weight): Gaia/published {p[0]:.3f} +- {p[1]:.3f}, Gaia/TGLC {q[0]:.3f} +- {q[1]:.3f}, control {c[0]:.3f} +- {c[1]:.3f}; TGLC over control {r:.3f} +- {e:.3f}, {(1-r)/e:.1f} sigma; scatter beyond the errors {p[2]:.2f} (control {c[2]:.2f})")
for g in ('control','tess'): q=Z[Z.group==g].ratio; print(f'  zero test, {g}: transits moved to {len(q)} random phases give {q.mean():.3f}, spread {q.std():.3f}')
# --- part 2: TESS, stars with almost no neighbour light
print('TESS, raw pixel sum against TGLC, same star, sector and transits'); rg=np.random.default_rng(3)
def med(x): x=np.asarray(x,float); return f'{np.median(x):.3f} +- {np.median(rg.choice(x,(NB,len(x))),axis=1).std():.3f}'
S['nb']=S.planet.map(P.neighbour_light)
def tess(q,t):
    q=q[(q.raw>0)&(q.raw_err<.05*q.raw)]; o=[]
    for n,g in q.groupby('planet'): r=g.tglc/g.raw; w=(r*np.hypot(g.tglc_err/g.tglc,g.raw_err/g.raw))**-2.; o.append(((g.raw/g.raw_err**2).sum()/(g.raw_err**-2.).sum(),(g.tglc/g.tglc_err**2).sum()/(g.tglc_err**-2.).sum(),(w*r).sum()/w.sum(),(P.rp_tglc[n]/P.rp_published[n])**2,g.real_level.median(),g.tglc_level.median()))
    o=np.array(o); print(f'  {t}: {len(o)} planets, {len(q)} star-sectors; raw/published {med(o[:,0])}; TGLC/published {med(o[:,1])}; TGLC/raw {med(o[:,2])}; Han et al. (TGLC/published radius)^2 {med(o[:,3])}; level over catalogue level: SPOC {med(o[:,4])}, TGLC {med(o[:,5])}')
tess(S[(S.nb<.01)&~S.at_cutout_edge],'neighbour light < 1 %'); tess(S[(S.nb<.03)&~S.at_cutout_edge],'neighbour light < 3 %'); tess(S[(S.nb<.03)&S.at_cutout_edge],'star flagged at the edge of a cut-out')
q=S[(S.han_err<.06*S.han)&(S.tglc_err<.05*S.tglc)&(S.nb<.03)]; print(f'  Han et al. fit of a sector over our TGLC depth in the same sector: {len(q)} star-sectors, {med(q.han/q.tglc)}')
# --- part 3: Han et al.'s own table
print("HAN ET AL. 2025, their radius ratios (TGLC minus published, over TGLC)"); H=(1-P.rp_published/P.rp_tglc)*100
for q,t in ((P.group=='tess','TESS-dependent'),((P.group=='tess')&(P.neighbour_light<.01),'TESS-dependent, < 1 % neighbour light'),(P.group=='kepler','Kepler')): x=H[q].dropna(); print(f'  {t}: {len(x)} planets, median {med(x)} %')
