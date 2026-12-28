"""Extra infrared light from single NEOWISE exposures: time course, temperature with time, decay law, faster changes, field star as control"""
import numpy as np,pandas as pd
from scipy.optimize import least_squares,brentq
f=lambda v:np.nan if v=='null' else float(v);rows=[]
for l in open('neo.tbl'):
    if l[0] in'\\|':continue
    p=l.split();rows.append([f(p[i]) for i in(4,5,6,7,8,9,10)]+[p[11],p[13] if len(p)>13 else ''])
d=pd.DataFrame(rows,columns='mjd w1 e1 w2 e2 c1 c2 cc x'.split());d=d[(d.c1<3)&(d.c2<3)&d.e2.notna()&d.e1.notna()];print(len(d),'exposures',d.cc.value_counts().head(3).to_dict())
Z1,Z2=309.54e3,171.79e3;W1,W2=13.550,13.578;s1,s2=Z1*10**(-.4*W1),Z2*10**(-.4*W2)   # star alone, 2010, mJy
c1,c2=np.loadtxt('zero.txt');yy=2000+(d.mjd-51544.5)/365.25-2019;d['w1']-=np.polyval(c1,yy);d['w2']-=np.polyval(c2,yy)   # slow drift of NEOWISE against AllWISE, from 33 field stars (ctl.py)
d['f1']=Z1*10**(-.4*d.w1)-s1;d['f2']=Z2*10**(-.4*d.w2)-s2;d=d.sort_values('mjd');g=(d.mjd.diff()>8).cumsum();R=[]
for _,q in d.groupby(g):
    if len(q)<4:continue
    R.append((q.mjd.mean(),len(q),q.mjd.max()-q.mjd.min(),q.f1.median(),1.25*q.f1.std()/len(q)**.5,q.f2.median(),1.25*q.f2.std()/len(q)**.5))
v=pd.DataFrame(R,columns='mjd n span f1 e1 f2 e2'.split());sysm=.008;v['e1']=np.hypot(v.e1,sysm*s1);v['e2']=np.hypot(v.e2,.010*s2)
h,c,k=6.626e-34,2.998e8,1.381e-23;B=lambda l,T:l**-3./np.expm1(h*c/(l*1e-6*k*T));rat=lambda T:B(3.353,T)/B(4.603,T)
def temp(r):
    try:return brentq(lambda T:rat(T)-r,150,3000)
    except ValueError:return np.nan
rng=np.random.default_rng(1);v['T']=[temp(a/b) for a,b in zip(v.f1,v.f2)];q=[[temp(rng.normal(a,ea)/rng.normal(b,eb)) for _ in range(400)] for a,ea,b,eb in zip(v.f1,v.e1,v.f2,v.e2)];v['T16'],v['T84']=[np.nanpercentile(q,p,axis=1) for p in(16,84)];v['year']=2000+(v.mjd-51544.5)/365.25;print('star alone W1 %.3f W2 %.3f mJy'%(s1,s2));print(v.round(4)[['year','n','span','f1','e1','f2','e2','T','T16','T84']].to_string());v.round(4).to_csv('neo_visits.csv',index=False)
a=v[v.mjd>57700];t0=57740.
for nm,fn,p0 in(('exponential',lambda p,t:p[0]*np.exp(-(t-t0)/p[1]),[.8,900]),('1/(1+t/tc)',lambda p,t:p[0]/(1+(t-t0)/p[1]),[.8,600]),('straight line',lambda p,t:p[0]*(1-(t-t0)/p[1]),[.8,2500])):
    for b in(1,2):
        r=least_squares(lambda p:(fn(p,a.mjd)-a[f'f{b}'])/a[f'e{b}'],[p0[0]/(3 if b==1 else 1),p0[1]]);print('decay W%d %-14s chi2 %.1f for %d points, time %.0f d, light at start %.3f mJy; expected in 2026.0: %.4f mJy'%(b,nm,2*r.cost,len(a),r.x[1],r.x[0],fn(r.x,61041)))
for a_,b_ in((2015.7,2016.9),(2017,2019.9),(2020,2022),(2022.1,2024.5)):
    q=v[(v.year>a_)&(v.year<b_)];x1,x2=[np.average(q[f'f{b}'],weights=q[f'e{b}']**-2.) for b in(1,2)];z=[temp((x1+rng.normal(0,.010*s1))/(x2+rng.normal(0,.015*s2))) for _ in range(500)];print('%.1f-%.1f: extra %.3f %.3f mJy, colour temperature %.0f K, %.0f to %.0f if the 2010 level is off by 1%% and 1.5%%'%(a_,b_,x1,x2,temp(x1/x2),*np.nanpercentile(z,[16,84])))
