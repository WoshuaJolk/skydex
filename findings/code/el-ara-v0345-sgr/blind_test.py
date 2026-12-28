"""Test of the changing periods on ATLAS data (2015 to 2026) that no model has seen.
usage: uv run --with numpy,scipy,pandas python blind_test.py > blind_test_output.txt     (needs models.csv from measure.py)

The models are fitted to plates, ASAS-3 and Gaia and end in 2019. The rules, and a first set of dates (predicted_dates.csv), were written down before the ATLAS light curves were looked at:
pass = the ATLAS period is within 3% of Gaia DR4's, and the observed maxima miss the changing-period dates by under 0.10 cycle and by less than the constant-period dates. Fail = a miss over 0.15 cycle. Between: undecided.
The models were fitted again afterwards (measure.py, no ATLAS data in it), so both sets of dates are scored here.
"gap" marks a maximum without any ATLAS night in the 30 days before it or in the 30 days after it: its date comes only from the rest of the curve.
ATLAS saturates near magnitude 12.5. Gaia never saw EL Ara fainter than G 12.1 and saw V0345 Sgr brighter than 12.5 on three visits in four, so the ATLAS brightness is not to be trusted at any phase; only times are used. asassn_test.py is the cleaner test. "Bright end cut": all nights above the 40th or 60th percentile are set to that level.
Last lines: ASAS-3, Gaia and ATLAS together (2001 to 2026): does one constant period do, or does the period still change?
Writes periods_atlas.csv."""
import numpy as np,pandas as pd
A=pd.read_csv('atlas.csv'); M=pd.read_csv('models.csv'); PD=pd.read_csv('predicted_dates.csv'); YR=lambda y: 2451544.5+(y-2000)*365.25; X=lambda t: (np.asarray(t,float)-YR(1960))/36525
F=lambda g,t: g[0]*X(t)+g[1]*X(t)**2/2+g[2]*X(t)**3/6; DR4={'EL Ara':286.5,'V0345 Sgr':255.6}
des=lambda ph: np.stack([np.ones_like(ph)]+[g(2*np.pi*j*ph) for j in (1,2) for g in (np.cos,np.sin)],-1)
def fit(ph,y):
    """robust curve (mean + 2 harmonics); returns summed capped misfit and the curve"""
    B=des(ph); w=np.ones(len(y))
    for _ in range(15): p=np.linalg.solve((B*w[:,None]).T@B+np.diag([1e-6]+[.05]*4),(B*w[:,None]).T@y); w=1/(1+((y-B@p)/.5)**2)
    return np.log1p(((y-B@p)/.5)**2).sum(),p
def data(n,top=90):
    o=[]
    for f in 'oc': z=A[(A.star==n)&(A['filter']==f)]; y=np.clip(z.uJy.values,*np.percentile(z.uJy,[5,top])); o.append((z.jd.values,(y-np.median(y))/y.std()))   # clipped: only the shape in time counts
    return o
def search(D,lo=150,hi=420):
    t0=np.mean([t.mean() for t,_ in D]); T=max(t.max() for t,_ in D)-min(t.min() for t,_ in D); f=np.arange(1/hi,1/lo,1/(T*20)); c=np.array([sum(fit(q*(t-t0),y)[0] for t,y in D) for q in f]); return 1/f[c.argmin()],c.min(),f,c,t0,T
AS,GA=pd.read_csv('asas3.csv'),pd.read_csv('gaia.csv'); year=lambda t: np.floor(2000+(t-YR(2000))/365.25); OUT=[]
date=lambda jd: str(np.datetime64('2000-01-01')+np.timedelta64(int(round(jd-2451544.5)),'D'))
for n in DR4:
    D=data(n); P,best,f,c,t0,T=search(D); far=abs(np.log(f*P))>.05; J=[search([(t[year(t)!=k],y[year(t)!=k]) for t,y in D],.9*P,1.1*P)[0] for k in np.unique(np.concatenate([year(t) for t,_ in D]))]; w=.022*P/np.sqrt(T/P); OUT.append(dict(star=n,source='atlas',start=round(A[A.star==n].year.min(),1),end=round(A[A.star==n].year.max(),1),P=round(P,2),err=round(np.hypot((max(J)-min(J))/2,w),2)))
    print(f"{n}: ATLAS alone, {len(D[0][0])} orange and {len(D[1][0])} cyan nights, {A[A.star==n].year.min():.1f} to {A[A.star==n].year.max():.1f}: {P:.1f} d, {100*(P/DR4[n]-1):+.1f}% from Gaia DR4; next best {1/f[far][c[far].argmin()]:.0f} d (misfit {c[far].min():.0f} against {best:.0f}); leaving out one year at a time {min(J):.1f} to {max(J):.1f} d; random wander of 2.2% per cycle adds +- {w:.1f} d")
    print('   bright end cut at 40% and 60%: '+' and '.join(f'{search(data(n,k),.85*P,1.15*P)[0]:.1f} d' for k in (40,60))+f'; Gaia saw the star between G {GA[GA.star==n].mag.min():.1f} and {GA[GA.star==n].mag.max():.1f}')
    # observed maxima: one curve shape per filter, folded on the ATLAS period, slid over each cycle; both filters share the shift
    C=[fit((t-t0)/P,y)[1] for t,y in D]; g=np.linspace(0,1,1000,endpoint=False); pk=g[np.mean([des(g)@p for p in C],0).argmax()]; lo,hi=min(t.min() for t,_ in D),max(t.max() for t,_ in D); O=[]; al=np.concatenate([t for t,_ in D])
    for m in range(int((lo-t0)/P)-2,int((hi-t0)/P)+2):
        tm=t0+(m+pk)*P; S=[(t[abs(t-tm)<P/2],y[abs(t-tm)<P/2]) for t,y in D]; a=np.concatenate([t for t,_ in S])
        if ((a<tm)&(a>tm-.35*P)).sum()<6 or ((a>tm)&(a<tm+.35*P)).sum()<6: continue
        s=np.arange(-80,81.); v=[sum(np.log1p(((y-des((t-d-t0)/P)@p)/.5)**2).sum() for (t,y),p in zip(S,C)) for d in s]; O.append(tm+s[int(np.argmin(v))])
    O=np.array(O); gap=np.array([not (((al>o-30)&(al<=o)).any() and ((al>=o)&(al<o+30)).any()) for o in O])
    def score(lab,pr,O,gap): d=np.array([(o-pr)[abs(o-pr).argmin()] for o in O]); q=abs(d[~gap]); print(f"   {lab:18s} observed minus predicted maximum "+', '.join(f"{date(o)} {x:+.0f} d{' (gap)' if g else ''}" for o,x,g in zip(O,d,gap))+f"; median miss {np.median(abs(d)):.0f} d = {np.median(abs(d))/P:.2f} cycle, without the gaps {np.median(q):.0f} d = {np.median(q)/P:.2f} cycle")
    for lab in ('constant','steady','bend'):
        r=M[(M.star==n)&(M.model==lab)].iloc[0]; u=np.arange(YR(2015),YR(2027.5),.5); h=F((r.g0,r.g1,r.g2),u)-r.peak_phase; K=np.arange(np.ceil(h[0]),h[-1]); pr=np.interp(K,h,u); mis=sum(fit(F((r.g0,r.g1,r.g2),t),y)[0] for t,y in D); score(lab+' model:',pr,O,gap); print(f"      its period history against the whole ATLAS light curve, free curve shape and offset: misfit {mis:.0f}")
    for lab in ('steady','bend'): pr=np.array([float((np.datetime64(x)-np.datetime64('2000-01-01')).astype(int))+2451544.5 for x in PD[(PD.star==n)&(PD.model==lab)].date]); k=O>pr[0]-P/2; score('first '+lab+':',pr,O[k],gap[k])
    z=[(x[x.star==n].jd.values,-x[x.star==n].mag.values) for x in (AS,GA)]; S=[(t,(y-y.mean())/y.std()) for t,y in z]+D; Pc,mc,*_=search(S,.9*P,1.1*P)
    m,q,r=min(((sum(fit(q*(t-YR(2014))+.5*r*(t-YR(2014))**2,y)[0] for t,y in S),q,r) for q in np.arange(1/(1.04*P),1/(.96*P),1/75000) for r in np.linspace(-3e-8,3e-8,61)),key=lambda v:v[0]); pp=lambda y: 1/(q+r*(YR(y)-YR(2014)))
    print(f"   2001 to 2026 together: one constant period {Pc:.1f} d, misfit {mc:.0f}; steadily changing {pp(2001):.1f} d (2001) to {pp(2026):.1f} d (2026), misfit {m:.0f}",flush=True)
pd.DataFrame(OUT).to_csv('periods_atlas.csv',index=False)
