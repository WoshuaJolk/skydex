"""Recomputes the quoted numbers from the attached tables. Run: uv run --with numpy,scipy,pandas python measure.py"""
import numpy as np,pandas as pd
from scipy.stats import beta,fisher_exact
s=pd.read_csv('stars.csv',dtype={'gaia_dr4':str}); n=s.verdict.value_counts(); print('1. THE COUNT'); print(n.to_string())
J=lambda k,m:beta.ppf([.025,.975],k+.5,m-k+.5)*100
k=n['stopped']; m=k+n['eclipses']+n['eclipses, another star']; u=n['undecided']; print('stopped %d of %d settled = %.2f%% (95%% %.2f-%.2f%%); if all %d undecided had stopped too: %d of %d = %.1f%%'%(k,m,100*k/m,*J(k,m),u,k+u,m+u,100*(k+u)/(m+u)))
x=s[s.name!='CZ Peg']; m2=x.verdict.isin(['stopped','eclipses','eclipses, another star']).sum(); print('without CZ Peg (our match was wrong, the real star not found): %d of %d = %.2f%%'%(k,m2,100*k/m2))
b2=pd.read_csv('second_analysis.csv',dtype={'gaia_dr4':str}); K2=(b2.verdict=='stopped').sum(); M2=b2.verdict.isin(['stopped','eclipses','eclipses, another star']).sum(); print('second, separate analysis (blind): %d of %d = %.2f%% (95%% %.2f-%.2f%%)'%(K2,M2,100*K2/M2,*J(K2,M2)))
c=s[s.name=='RS Crt']; print('if RS Crt had stopped too, as Cook (2023) says: %d of %d = %.2f%%'%(k+len(c),m+len(c),100*(k+len(c))/(m+len(c))))
print('without SV Gem among the stopped: %d of %d = %.2f%%'%(k-1,m,100*(k-1)/m))
r3=s[(s.verdict=='eclipses')&s.evidence.str.contains('ASAS-3')]; l=pd.read_csv('later_look.csv'); print('verdicts resting on ASAS-3 (ended 2009): %d; with two or more Gaia visits past a quarter of the listed depth: %d; the other %d are in later_look.csv: %d eclipse in TESS, %d has one deep Gaia visit only'%(len(r3),(r3.gaia_visits_past_quarter>=2).sum(),len(l),l.tess_sector.notna().sum(),l.tess_sector.isna().sum()))
q=s[s.verdict=='undecided'].second_analysis.value_counts(); print('the undecided stars in the second analysis:',q.to_dict())
print('\n2. THE SEVEN'); L=s[s.verdict=='stopped']; print(L[['name','period_listed_d','depth_listed_mag','gaia_visits','deepest_gaia_visit_mag','second_deepest_visit_mag','outer_orbit_d','outer_orbit_from','outer_orbit_significance']].to_string(index=False))
print('\n3. OUTER ORBITS OF 50 TO 900 DAYS IN GAIA DR4'); E=s[s.verdict=='eclipses']
for t,f in (('any kind',lambda d:d.outer_orbit_d.notna()),('from positions, significance 5 or more',lambda d:d.outer_orbit_from=='positions')):
    a,b=f(L).sum(),f(E).sum(); print('%s: stopped %d of %d, still eclipsing %d of %d (%.1f%%), Fisher chance %.0e'%(t,a,len(L),b,len(E),100*b/len(E),fisher_exact([[a,len(L)-a],[b,len(E)-b]],alternative='greater')[1]))
q3=lambda d:(d.outer_orbit_from=='positions')&(d.outer_orbit_significance>158/np.sqrt(d.outer_orbit_d)); a,b=q3(L).sum(),q3(E).sum(); print('of those, past the stricter limit used for Gaia DR3 (158/sqrt(period)): stopped %d of %d (%s), still eclipsing %d of %d (%.1f%%), Fisher chance %.0e'%(a,len(L),', '.join(L.name[q3(L)]),b,len(E),100*b/len(E),fisher_exact([[a,len(L)-a],[b,len(E)-b]],alternative='greater')[1]))
A2=b2[b2.verdict=='stopped']; B2=b2[b2.verdict.isin(['eclipses','eclipses, another star'])&b2.gaia_dr4.notna()]; print('second analysis: stopped %d of %d, still eclipsing %d of %d (%.1f%%)'%(A2.outer_orbit_d.notna().sum(),len(A2),B2.outer_orbit_d.notna().sum(),len(B2),100*B2.outer_orbit_d.notna().mean()))
P=[]; e=E[E.parallax_mas.notna()]
for r in L.itertuples(): d=np.hypot(e.g-r.g,(np.log(e.parallax_mas.clip(.05))-np.log(max(r.parallax_mas,.05)))/.5); P.append((e.outer_orbit_from[d.nsmallest(100).index]=='positions').mean())
D=np.r_[1.,np.zeros(7)]
for p in P: D[1:]=D[1:]*(1-p)+D[:-1]*p; D[0]*=1-p
print('100 still-eclipsing stars nearest in brightness and distance to each of the seven: %.2f expected of 7, %d seen, chance %.0e'%(sum(P),(L.outer_orbit_from=='positions').sum(),D[(L.outer_orbit_from=='positions').sum():].sum()))
print('\n4. V344 CEN (one measure for every survey: middle value within 0.03 of a period of mid-eclipse minus middle value at 0.1 to 0.4; +- is the chance error)'); pl=pd.read_csv('v344_cen_plates.csv'); a3=pd.read_csv('v344_cen_asas3.csv'); g=pd.read_csv('v344_cen_gaia.csv'); ts=pd.read_csv('v344_cen_tess.csv')
P0=1.891929; ph=lambda t,T:((t-T)/P0+.5)%1-.5
def centre(t,y,w=.03,P=P0):      # phase of the deepest dip of full width 2w
    c=np.arange(0,1,.005); z=(t/P)%1; v=[]
    for a in c: i=np.abs((z-a+.5)%1-.5)<w; v.append((np.median(y[i])-np.median(y[~i]))*np.sqrt(i.sum()) if i.sum()>4 else -9)
    return c[int(np.argmax(v))]*P
def depth(t,y,T,rng=np.random.default_rng(3)):
    p=np.abs(ph(t,T)); i=y[p<.03]; o=y[(p>.1)&(p<.4)]; b=[np.median(rng.choice(i,len(i)))-np.median(rng.choice(o,len(o))) for _ in range(500)] if len(i)>2 else [np.nan]; return np.median(i)-np.median(o) if len(i) else np.nan,np.std(b),len(i),len(o)
old=pl[pl.hjd<2434379]; T=centre(old.hjd.values,old.off.clip(-.6,2).values); print('clock of the plates before 1953: period %.6f d, eclipse at HJD %.3f'%(P0,2424000+(T-2424000)%P0))
def scan(t,y,fr,w=.05):      # strongest dip (box of 0.05 of a period) at any phase, and its period
    b=(0,0)
    for f in fr: p=(t*f)%1; o=np.argsort(p); pp=np.r_[p[o],p[o]+1]; cs=np.r_[0,np.cumsum(np.r_[y[o],y[o]])]; a=np.arange(len(o)); j=np.searchsorted(pp,p[o]+w); v=((cs[j]-cs[a])/np.sqrt(np.maximum(j-a,5))).max(); b=max(b,(v,1/f))
    return b
t_,y_=old.hjd.values,old.off.clip(-.6,2).values; y_=y_-y_.mean(); fr=np.arange(1/1.891866/1.0012,1/1.891866*1.0012,1/np.ptp(t_)/6); z=scan(t_,y_,fr); rng=np.random.default_rng(0); sh=[scan(t_,rng.permutation(y_),fr)[0] for _ in range(20)]
print('period search within 0.12%% of the listed 1.891866 d: best %.6f d, strength %.2f; 20 shuffled sets: %.2f on average, %.2f at most'%(z[1],z[0],np.mean(sh),max(sh)))
print('Harvard plates 1890-1952: %.2f +- %.2f mag (%d plates in eclipse, %d outside)'%depth(old.hjd.values,old.off.values,T))
r=old[old.hjd>2428534]; print('   1937-1952 alone: %.2f +- %.2f (%d, %d)'%depth(r.hjd.values,r.off.values,T))
for k,d in old.groupby('series'):
    if len(d)>60: r=depth(d.hjd.values,d.off.values,T); print('   camera %-3s %.2f +- %.2f (%d, %d)'%(k,*r)) if r[2]>=4 else print('   camera %-3s only %d plates in eclipse'%(k,r[2]))
Ta=centre(a3.hjd.values,a3.off.values); print('ASAS-3 V, 2000-2009:    %.3f +- %.3f mag (%d in eclipse, %d outside)'%depth(a3.hjd.values,a3.off.values,Ta))
Tg=centre(g.bjd.values,g.g.values)
for b in ('g','bp','rp'): d=g[g[b].notna()]; print('Gaia DR4 %-2s 2014-2020: %.3f +- %.3f mag (%d in eclipse, %d outside); faintest visit %.3f below the median'%(b,*depth(d.bjd.values,d[b].values,Tg),d[b].max()-d[b].median()))
yy=lambda b:2000+(b-2451545)/365.25
for k,d in ts.groupby('sector'):      # flux is in units of the light Gaia predicts, minus its median, so 1 + flux is the star's light
    t=d.bjd.values; y=-2.5*np.log10(1+d.flux.values); y=y-np.array([np.median(y[np.abs(t-a)<P0]) for a in t]); print('TESS sector %-3d (%.1f): %.3f +- %.3f mag (%d in eclipse, %d outside); the brightness scale is good to about 20%%'%(k,yy(t.mean()),*depth(t,y,centre(t,y))))
