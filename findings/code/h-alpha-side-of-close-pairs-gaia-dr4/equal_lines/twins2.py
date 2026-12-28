import sys,os,json,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
# The same test with analyses 1 and 2. real1, real2: slope from the real spectra; twin1, twin2: slope from the same line on both stars. Run in the folder of the two tables, with the Gaia files in dl/.
for d in ('second_analysis','first_analysis'): sys.path.insert(0,d)
import my, lsffit as lf
from sa2 import PIX
from pairfit import fitpair
PB=pd.read_csv('dl/partb.csv',dtype={'source_id':str}).drop_duplicates('source_id').set_index('source_id',drop=False)
e=pd.read_csv('emission_pairs.csv',dtype={'gaia_dr4_id':str}); e=e[e.measured==1]; O=[]
def f2(p,a,pa,rho):
    k=np.isfinite(p)&(abs(p-np.median(p))<8*1.48*np.median(abs(p-np.median(p)))+1e-9); p,a=p[k],a[k]; t=np.radians(pa); X=np.c_[np.ones(len(p)),rho*np.cos(a-t),rho*np.sin(a-t)]; return np.linalg.lstsq(X,p,rcond=None)[0][1]
for r in e.itertuples():
    i=r.gaia_dr4_id; q=r.flux_ratio/(1+r.flux_ratio); o=dict(id=i,sep=r.sep_mas,ratio=r.flux_ratio,b1=r.b1,b2=r.b2,b4=r.b4)
    try:
        z=my.measure(i); G=my.G; m=z['m']; g=lambda x:np.interp(x,G,m)
        def ex(V,A,F,pm): return [(u,(1-q)*g(u+q*d)+q*g(u-(1-q)*d)) for (u,_),d in zip(V,r.sep_mas*np.cos(np.radians(r.pa_deg)-A)/pm)]
        o['real2']=f2(z['p'],z['a'],r.pa_deg,r.sep_mas); t=my.measure(i,extra=ex); o['twin2']=f2(t['p'],t['a'],r.pa_deg,r.sep_mas)
    except Exception as x: print(i,'an2',repr(x)[:100])
    try:
        p=PB.loc[i]
        def mod(T_,sp,s,F):
            for k,v in enumerate(T_):
                d=r.sep_mas*np.cos(np.radians(r.pa_deg)-v.a)/(PIX/np.median(np.diff(v.u))); x=v.u-s[k]; v.f=F[k]*((1-q)*sp(x+q*d)+q*sp(x-(1-q)*d))
        a=lf.one(i); b=lf.one(i,mod); o['real1']=fitpair(a,p)[0]; o['twin1']=fitpair(b,p)[0]
    except Exception as x: print(i,'an1',repr(x)[:100])
    O.append(o)
d=pd.DataFrame(O); d.to_csv('equal_lines/twins2.csv',index=False)
for j in '12': h=d['twin'+j]/d['b'+j]; print('analysis',j,'n',h.notna().sum(),'twin/measured quantiles 5,25,50,75,95,max',h.quantile([.05,.25,.5,.75,.95,1]).round(3).tolist(),'over half',(h>.5).sum(),'real vs table',(d['real'+j]/d['b'+j]).median().round(2))
d['h1']=d.twin1/d.b1; d['h2']=d.twin2/d.b2; print(d.sort_values('h1',ascending=False).head(12).round(4).to_string()); print(d.sort_values('h2',ascending=False).head(8).round(4).to_string()); print(d[d.id=='2072769054079863040'].T)
