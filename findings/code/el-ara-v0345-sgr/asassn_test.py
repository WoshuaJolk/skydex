"""ASAS-SN light curves (2014 to 2026) against the models of measure.py, which contain no ASAS-SN data and end in 2019.
usage: uv run --with numpy,scipy,pandas python asassn_test.py > asassn_test_output.txt     (needs models.csv from measure.py)

Rules, written down before these light curves were downloaded:
1. Period from ASAS-SN alone, every period from 150 to 420 days tried.
2. Maxima from 2020 on that have nights within 30 days on both sides: a changing model passes if its median miss is under 0.10 cycle and smaller than that of the
   constant period; it fails over 0.15 cycle; between: undecided.
3. Change of period since 2001 from the dates of maximum in ASAS-3 and ASAS-SN. "Still changing" only at 3 sigma.
Errors include a random wander of 2.2% of the period per cycle (assumed; about 1 to 2% was measured in the two steady stars). DL Pav and QX Ara are those steady stars.
Writes periods_asassn.csv."""
import numpy as np,pandas as pd
YR=lambda y: 2451544.5+(np.asarray(y,float)-2000)*365.25; YE=lambda t: 2000+(np.asarray(t,float)-2451544.5)/365.25; X=lambda t: (np.asarray(t,float)-YR(1960))/36525
N,A3,M=(pd.read_csv(f+'.csv') for f in('asassn','asas3','models')); WANDER=.022
def des(ph,b): return np.stack([np.ones_like(ph)]+[g(2*np.pi*k*ph) for k in(1,2) for g in(np.cos,np.sin)]+[b],-1)    # mean + 2 harmonics + offset of g against V
def fit(ph,m,b,s=.3):
    """outlier-tolerant curve; returns log likelihood (Student t, 4 degrees of freedom) and the curve"""
    A=des(ph,b); w=np.ones(len(m)); R=np.diag([1e-6,.02,.02,.2,.2,1e-6])
    for _ in range(25): p=np.linalg.solve((A*(w/s**2)[:,None]).T@A+R,(A*(w/s**2)[:,None]).T@m); r=(m-A@p)/s; w=5/(4+r*r)
    return -2.5*np.log1p(r*r/4).sum(),p
def period(t,m,b,lo=150,hi=420):
    t0=np.median(t); T=np.ptp(t); f=np.arange(1/hi,1/lo,1/(T*10)); c=np.array([fit(q*(t-t0),m,b)[0] for q in f]); h=f[c.argmax()]+np.linspace(-1,1,41)/(T*10); d=np.array([fit(q*(t-t0),m,b)[0] for q in h]); P=1/h[d.argmax()]; far=abs(np.log(f*P))>.05
    return P,WANDER*P/np.sqrt(T/P),1/f[far][c[far].argmax()],2*(d.max()-c[far].max()),t0
def maxima(t,m,b):
    """dates of maximum: the mean curve slid over each cycle; each cycle has its own mean brightness"""
    P,_,_,_,t0=period(t,m,b); p=fit((t-t0)/P,m,b)[1]; g=np.linspace(0,1,2000,endpoint=False); pk=g[(des(g,g*0)@p).argmin()]; O=[]; sh=np.arange(-90,91.)
    for k in range(int((t.min()-t0)/P)-2,int((t.max()-t0)/P)+3):
        tm=t0+(k+pk)*P; s=abs(t-tm)<P/2
        if (s&(t<tm)&(t>tm-.35*P)).sum()<6 or (s&(t>tm)&(t<tm+.35*P)).sum()<6: continue
        v=[]
        for d in sh: e=m[s]-des((t[s]-d-t0)/P,b[s])@p; v.append(np.log1p(((e-np.median(e))/.35)**2).sum())
        x=tm+sh[int(np.argmin(v))]; O.append((x,((t>x-30)&(t<=x)).any() and ((t>=x)&(t<x+30)).any()))
    return np.array([o[0] for o in O]),np.array([o[1] for o in O]),P
def expected(g): u=np.arange(YR(2013),YR(2028),.5); h=g.g0*X(u)+g.g1*X(u)**2/2+g.g2*X(u)**3/6-g.peak_phase; return np.interp(np.arange(np.ceil(h[0]),h[-1]),h,u)
OUT=[]
for n in('EL Ara','V0345 Sgr','DL Pav','QX Ara'):
    z=N[N.star==n]; t,m,b=z.jd.values,z.mag.values,(z.band=='g').values*1.; P,w,rival,margin,_=period(t,m,b); OUT.append(dict(star=n,source='asassn',first=YE(t.min()).round(2),last=YE(t.max()).round(2),P=round(P,2),err=round(w,2)))
    print(f"{n}: {(b==0).sum()} V and {(b==1).sum()} g nights, {YE(t.min()):.1f} to {YE(t.max()):.1f}: {P:.1f} +- {w:.1f} d; next best period more than 5% away {rival:.0f} d, worse by {margin:.0f}")
    O,ok,_=maxima(t,m,b); late=ok&(YE(O)>=2020); print('   maxima '+' '.join(f'{YE(o):.2f}'+('' if k else '(gap)') for o,k in zip(O,ok)))
    for lab in('constant','steady','bend'):
        pr=expected(M[(M.star==n)&(M.model==lab)].iloc[0]); d=np.array([(o-pr)[abs(o-pr).argmin()] for o in O]); q=np.median(abs(d[late])); print(f"   {lab:8s} observed minus expected, days: "+' '.join(f'{x:+.0f}' for x in d)+f"; from 2020, gaps left out ({late.sum()} maxima): median miss {q:.0f} d = {q/P:.2f} cycle")
    a=A3[A3.star==n]; O1,_,P1=maxima(a.jd.values,a.mag.values,np.zeros(len(a))); T=np.r_[O1,O]; Pm=(P1+P)/2; best=None
    for gap in range(int((O[0]-O1[-1])/Pm)-1,int((O[0]-O1[-1])/Pm)+4):      # number of cycles between the two surveys: every possible count is tried
        k=np.r_[np.round((O1-O1[-1])/P1),np.round((O-O[0])/P)+gap]; C=25*np.eye(len(k))+(WANDER*Pm)**2*np.minimum.outer(k-k.min(),k-k.min()); I=np.linalg.inv(C); D=np.c_[np.ones(len(k)),k-k.mean(),(k-k.mean())**2/2]; V=np.linalg.inv(D.T@I@D); v=V@D.T@I@T; r=T-D@v
        if best is None or r@I@r<best[0]: best=(r@I@r,v[2]*365.25/v[1],V[2,2]**.5*365.25/v[1])
    print(f"   since 2001, {len(O1)} maxima in ASAS-3 and {len(O)} in ASAS-SN: period changes by {best[1]:+.2f} +- {best[2]:.2f} days a year ({best[1]/best[2]:+.1f} sigma)",flush=True)
pd.DataFrame(OUT).to_csv('periods_asassn.csv',index=False)
