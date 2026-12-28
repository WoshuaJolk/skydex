"""Eclipse clock from ASAS-SN and Gaia light, and slow changes of the eclipses"""
import pandas as pd,numpy as np,glob
from scipy.optimize import least_squares
P0,T0=4.045826,2705.24363
d=pd.read_csv('as.csv',comment='#');d=d[(d.aperture==d.aperture.min())&(d.flux_err>0)].dropna(subset=['flux']);d['t']=d.bjd-2457000;o=[]
for (c,b),g in d.groupby(['camera','band']):
    g=g.sort_values('t');r=g.flux/g.flux.median();m=r.where(r>.965).rolling(61,center=True,min_periods=10).median();o.append(pd.DataFrame(dict(t=g.t,r=g.flux/g.flux.median()/m,b=b)))
q=pd.concat(o).dropna();s=1.48*np.median(abs(q.r-1));q=q[(q.r<1+4.5*s)&(q.r>.82)];print(len(q),'scatter %.4f'%s)
g=pd.read_csv(glob.glob('ep/*.csv')[0]).dropna(subset=['g_flux']);g['t']=g.mjd-56999.5;g['r']=g.g_flux/g.g_flux.median()
def mod(h,dp,w=1.49,i=1.19):return -dp*np.clip((w-abs(h))/i,0,1)
def fit(q,t0=T0,free=True,s=s):
    def rs(p):
        ph=(q.t-t0)/P0;h1=((ph-p[0]/24/P0+.5)%1-.5)*P0*24;h2=((ph-p[1]/24/P0)%1-.5)*P0*24;return (q.r-p[4]-mod(h1,p[2])-mod(h2,p[3]))/s
    r=least_squares(rs,[0,0,.09,.08,1],x_scale=[.1,.1,.01,.01,.001],loss='soft_l1',f_scale=2.5);return r.x,np.sqrt(np.diag(np.linalg.pinv(r.jac.T@r.jac)))
R=[]
for a,b in((-300,800),(800,1700),(1700,2400),(2400,3200),(3200,3900),(3900,4500)):
    k=q[(q.t>a)&(q.t<b)]
    if len(k)<100:continue
    x,e=fit(k);R.append((k.t.mean(),x,e));print('%.1f n %d: first %+.1f +- %.1f min depth %.3f +- %.3f | second %+.1f +- %.1f min depth %.3f +- %.3f'%(2014+(k.t.mean()+341.5)/365.25,len(k),x[0]*60,e[0]*60,x[2],e[2],x[1]*60,e[1]*60,x[3],e[3]))
x,e=fit(g,s=.004);print('Gaia %d visits: first %+.1f +- %.1f min depth %.3f, second %+.1f +- %.1f depth %.3f; mean time %.0f scatter out of eclipse'%(len(g),x[0]*60,e[0]*60,x[2],x[1]*60,e[1]*60,x[3],g.t.mean()))
t=np.array([r[0] for r in R]*2+[T0]);y=np.array([r[1][0]*60 for r in R]+[r[1][1]*60 for r in R]+[0]);w=1/np.array([r[2][0]*60 for r in R]+[r[2][1]*60 for r in R]+[.2]);n=(t-T0)/P0;c,cv=np.polyfit(n,y,1,w=w,cov='unscaled');print('period %.7f +- %.7f, chi2 %.1f for %d; quadratic'%(P0+c[0]/1440,cv[0,0]**.5/1440,(((y-np.polyval(c,n))*w)**2).sum(),len(t)-2))
