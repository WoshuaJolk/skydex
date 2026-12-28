"""Hipparcos 1989-1993 (30 years before the fitted data), ASAS list, period and geometry numbers."""
from a3test import *
a=np.loadtxt(H+'/hipparcos.txt');a=a[a[:,3]<=2];t=a[:,0]+2440000-T0;r=a[:,1]-np.median(a[:,1]);er=np.hypot(a[:,2],.004)
C=json.load(open('var2.json'));Q=[np.array(c[2]) for c in C if c[0][0]=='n']
def chi(m,s=1.):
    w=1/er**2;z=r-s*m;z-=(w*z).sum()/w.sum();return (w*z*z).sum()
def dips(x,qq=q):
    return -2.5*np.log10(light(t+x,qq))
M=dips(0);w=1/er**2;mc=M-(w*M).sum()/w.sum();b=(w*mc*r).sum()/(w*mc*mc).sum();print(len(t),'images, size of forecast dips %.2f+-%.2f'%(b,(w*mc*mc).sum()**-.5),'chi2 no dips %.1f, forecast %.1f'%(chi(M*0),chi(M)))
for i in np.flatnonzero(M>.004):print('  %.2f obs %.3f+-%.3f model %.3f; over refits %.3f..%.3f'%(yr(t[i]),r[i],er[i],M[i],*np.percentile([-2.5*np.log10(light(t[i:i+1],x))[0] for x in Q],[5,95])))
ch=np.array([chi(dips(0,x)) for x in Q]);print('chi2 over refits',np.percentile(ch,[5,50,95]).round(1))
sh=np.linspace(-.3,.3,121);cc=np.array([chi(dips(x)) for x in sh]);print('best with clock moved',sh[cc.argmin()].round(3),'d',cc.min().round(1))
g=np.random.default_rng(1);z=np.array([chi(dips(x)) for x in g.uniform(.3,5.3,300)]);print('moved clocks better than forecast: %.2f'%(z<chi(M)).mean(), 'better than best near clock %.2f'%(z<cc.min()).mean())
tt,y,dd,f=fc(q,-14000,0);
tm,_,_,_=fc(Q[0],-14000,0);print('clock spread in 1991 over refits (min)',np.std([(lambda u:u[abs(u-tt[abs(y-1991.5).argmin()]).argmin()])(fc(x,-13000,-10000)[0]) for x in Q])*1440)
d,t3,r3,s3,fit=run('m2','AB');M3=-2.5*np.log10(light(t3,q));F3=-2.5*np.log10(light(t3,q,False))
import pandas as pd;L=pd.DataFrame(dict(year=yr(t3).round(3),bjd=(t3+T0).round(4),seen_percent=(100*(1-10**(-.4*r3))).round(2),forecast_percent=(100*(1-10**(-.4*M3))).round(2),always_deep_percent=(100*(1-10**(-.4*F3))).round(2)));L=L[(M3>.004)|(F3>.01)];L.to_csv('asas_dips.csv',index=False);print(L.to_string())
for lo,hi in((2000,2002.5),(2002.5,2006),(2006,2010)):
    s=(yr(t3)>lo)&(yr(t3)<hi);A=np.array([F3[s],np.ones(s.sum())]).T;w=np.ones(s.sum());
    for _ in range(15):
        bb=np.linalg.lstsq(A*w[:,None]**.5,r3[s]*w**.5,rcond=None)[0];zz=r3[s]-A@bb;w=1/(1+(zz/.024)**2)
    e=.0119*np.linalg.inv(A.T@(A*w[:,None]))[0,0]**.5;m=np.linalg.lstsq(A,M3[s],rcond=None)[0][0];print(lo,hi,'depth as share of the 2020 depth: seen %.2f+-%.2f, forecast %.2f'%(bb[0],e,m))
