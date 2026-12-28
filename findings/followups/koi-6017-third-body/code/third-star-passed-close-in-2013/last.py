import os
import mass as M,numpy as np,pandas as pd,json
from joint import *
L=[orbit.lsq(orbit.base(g,k),g['y'],wg)[1] for k in(1,2,3)];print('sky chi2, 85 passes: straight %.0f, bent %.1f, jerk %.1f'%tuple(L))
ph=2*np.pi*(ta-T00)/P0;B=np.c_[np.ones(len(ta)),np.sin(ph),np.cos(ph),np.sin(2*ph),np.cos(2*ph)]
for nm,m in(('all',ta>-9e9),('2014 only',ta>-300),('Sept 2013 + first half 2014',ta<-200),('Sept 2013 + second half',(ta<-300)|(ta>-200))):
    A=np.c_[B,ta/365.25][m];q,c=lin(A,va[m],1/ea[m]);C=np.linalg.inv((A/ea[m][:,None]).T@(A/ea[m][:,None]));print('trend',nm,m.sum(),'%.2f +- %.2f'%(q[-1],C[-1,-1]**.5))
s=pd.read_csv('ctl_slopes.csv');s=s[s.scatter<.4];print('steady stars with |trend| >= 1.5:',(s.slope.abs()>=1.5).sum(),'of',len(s))
A=np.c_[B,(ta-ta.mean())/365.25];q,_=lin(A,va,1/ea);vv=va-A[:,1:5]@q[1:5];pv=[]
for a,b in((-450,-430),(-420,-410),(-250,-230),(-220,-210.5),(-190,-170)):
    k=(ta>a)&(ta<b);pv.append((ta[k].mean(),np.average(vv[k],weights=1/ea[k]**2),k.sum()))
print('pair speed after removing the 5.26 d motion',[(round(2000+(x+2457000-2451545)/365.25,2),round(y,2),int(n)) for x,y,n in pv])
yr=lambda t:2000+(t+2457000-2451545)/365.25;bt=lambda y:(y-2000)*365.25+2451545-2457000
for dyn in(0,1):
    M.DYN=dyn;d=pd.read_pickle(f'mc_ktvs_{dyn}.pkl');sh=d[(d.P<4500)];lo=d[d.P>=4500];print('DYN',dyn,'best chi2 long %.1f'%(-2*lo.lp.max()),'short %.1f'%(-2*sh.lp.max()) if len(sh) else 'none','share short %.3f'%(len(sh)/len(d)));print(' closest pass',yr(d.Tp.quantile([.025,.16,.5,.84,.975]).values).round(2),'P yr',(d.P/365.25).quantile([.025,.16,.5,.84,.975]).round(1).tolist())
    R=d.sample(300,random_state=1);F=np.array([2016,2018,2020,2022,2024,2026.,2027,2028,2030,2032]);o=[]
    for r in R.itertuples():
        q=[r.lnP,r.e,r.u,np.radians(r.w),r.m3,r.ci,r.Om,r.mb];P=r.P;a=(r.mb+r.m3)**(1/3)*(P/365.25)**(2/3)*r.m3/(r.mb+r.m3);si=np.sqrt(1-r.ci**2)
        def z(t):
            X,Q,E=XY(t,P,r.e,r.u*P);v=a*si*M.AU*(X*np.sin(q[3])+Q*np.cos(q[3]))
            if dyn:
                nu=2*np.arctan2(np.sqrt(1+r.e)*np.sin(E/2),np.sqrt(1-r.e)*np.cos(E/2));mm=E-r.e*np.sin(E);v=v+r.m3/(r.mb+r.m3)/2/np.pi*P0**2/P*1440*(1-r.e**2)**-1.5*((nu-mm+np.pi)%(2*np.pi)-np.pi+r.e*np.sin(nu))
            return v
        c=np.linalg.lstsq(M.LT/M.eT[:,None],(M.oT-z(M.tT))/M.eT,rcond=None)[0];o.append(z(bt(F))+c[0]+c[1]*(bt(F)+1000)/1000)
    o=np.array(o)
    for y,x in zip(F,o.T):print('  %.0f O-C %.0f [%.0f, %.0f] min'%(y,*np.quantile(x,[.5,.16,.84])))
    if dyn==1:
        G=np.linspace(2009.3,2030,45);np.save('G.npy',G);b=d.loc[d.lp.idxmax()];r=b;P=r.P
        F=G;a=(r.mb+r.m3)**(1/3)*(P/365.25)**(2/3)*r.m3/(r.mb+r.m3);si=np.sqrt(1-r.ci**2);q=[0,0,0,np.radians(r.w)]
        class _:pass
        c=np.linalg.lstsq(M.LT/M.eT[:,None],(M.oT-z(M.tT))/M.eT,rcond=None)[0];json.dump(dict(t=G.round(3).tolist(),y=(z(bt(G))+c[0]+c[1]*(bt(G)+1000)/1000).round(2).tolist()),open('curve.json','w'))
