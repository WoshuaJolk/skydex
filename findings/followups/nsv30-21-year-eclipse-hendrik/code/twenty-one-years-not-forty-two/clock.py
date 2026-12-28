"""One eclipse shape (ASAS-SN g) laid over the Harvard plates: period, and 21 against 42 years"""
import pandas as pd,numpy as np,json
from asn import nights
n=nights('v3.csv');yr=lambda t:2000+(t-51544.5)/365.25;g=n[n.b=='g'];z=pd.read_csv('e_ztf_g.csv');T=np.r_[yr(g.t.values),yr(z.mjd.values)];M=np.r_[g.m.values,z.g.values+.07];base=np.median(M[T>2021.6]);b=np.arange(2017.6,2021.9,.04);sh=np.array([np.median(M[abs(T-x)<.03])-base if (abs(T-x)<.03).sum()>2 else np.nan for x in b]);ok=np.isfinite(sh);S=lambda x:np.interp(x,b[ok],sh[ok],left=0,right=0)
S0=lambda x:np.where(np.asarray(x)<2018.3,0,np.clip(S(x),0,None));h=.7526
f=np.linspace(2018,2021.8,4000);s=S0(f);a=f[np.argmax(s>h)];e=f[len(s)-1-np.argmax(s[::-1]>h)];print('modern eclipse: half of the g light gone %.2f, back %.2f, length %.2f yr'%(a,e,e-a))
d=pd.read_csv('plates_used.csv');N=d[(d.frac>.8)&d.seen&d.yr.between(1937,1975)].magcal_magdep.median();d=d[(d.frac>=.5)|(d.seen&(d.magcal_magdep>13.9))];print('plates',len(d),'normal',round(N,2))
def L(P,use=None):  # robust log-likelihood; missing plates: the star must be fainter than the plate reaches
    x=(d.yr.values-1850-(2018.0-1850))%P+2018.0;m=N+S0(np.where(x>2022,2017.5,x))
    from math import erf
    out=np.where(d.seen,np.log(.93*np.exp(-.5*((d.magcal_magdep.fillna(0)-m)/.25)**2)/(.25*2.507)+.07/3),0.);p=.5*(1+np.vectorize(erf)((m-(d.limiting_mag_local.values-.35))/(.3*1.414)));w=d.frac.values;miss=np.log(np.clip(.99*p+.01,1e-3,1));seenp=np.log(np.clip(1-.99*p,1e-3,1))
    v=np.where(d.seen,out,miss);return v if use is None else v[use]
P=np.arange(15,60,.02);l=np.array([L(p).sum() for p in P]);o=np.argsort(-l);best=[];
for i in o:
    if all(abs(P[i]-q)>.4 for q,_ in best):best.append((P[i],l[i]))
    if len(best)>5:break
print('best periods (years, log-likelihood below the best):',[(round(p,2),round(best[0][1]-v,1)) for p,v in best])
for c in(21.25,42.5):
    k=abs(P-c)<.4;i=np.argmax(np.where(k,l,-1e9));w=np.exp(l[k]-l[i]);m=(P[k]*w).sum()/w.sum();print('near %.2f: %.3f +- %.3f, logL %.1f'%(c,m,((P[k]-m)**2*w).sum()**.5/w.sum()**.5,l[i]))
p1=P[np.argmax(np.where(abs(P-21.25)<.4,l,-1e9))];p2=2*p1;D=L(p1)-L(p2);j=np.argsort(-abs(D))[:12];print('plates that tell 21 from 42 years (sum %+.1f for 21):'%D.sum());[print('   %.2f %s%d %s limit %.1f, comparison stars %.0f%%: %+.1f'%(d.yr.iloc[i],d.series.iloc[i],d.plate_number.iloc[i],'%.1f'%d.magcal_magdep.iloc[i] if d.seen.iloc[i] else 'missing',d.limiting_mag_local.iloc[i],100*d.frac.iloc[i],D[i])) for i in j]
for k in(-6,-5,-4,-3,-2,-1,0,1):print('  eclipse half gone %.2f, half back %.2f'%(a+k*p1,e+k*p1))

