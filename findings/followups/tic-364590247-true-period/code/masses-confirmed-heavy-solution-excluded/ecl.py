"""Eclipse shape: sum of radii over speed, how central, from the TESS points of all eleven eclipses. Equal limb darkening, twin stars allowed to differ."""
import pandas as pd,numpy as np
from scipy.optimize import least_squares
P,T0=139.93723,1341.10318
d=pd.read_csv('their_light_curve.csv');d=d[d.event.str.startswith('E')].copy();n=np.round((d.btjd-T0)/P);d['h']=(d.btjd-T0-n*P)*24;d['ex']=np.where(d.sector<14,.5,.25)
print(d[abs(d.h)<4].groupby('event').size().to_dict())
g=(np.arange(60)+.5)/60;TH=np.linspace(0,2*np.pi,61)[:-1]+.05;RR=np.sqrt(g);X=(RR[:,None]*np.cos(TH)).ravel();Y_=(RR[:,None]*np.sin(TH)).ravel();MU=np.sqrt(1-X**2-Y_**2)
def lost(z,k,u):  # share of the light of a star (radius 1) hidden by one of radius k at distance z
    I=1-u[0]*(1-MU)-u[1]*(1-MU)**2;return np.array([(I*((X-a)**2+Y_**2<k*k)).sum() for a in z])/I.sum()
u=(.29,.23);zg=np.linspace(0,2.4,241)
A={(k,):None for k in ()}
RS=695700.;c=np.load('mc_common.npy');c=c[len(c)//4:].reshape(-1,5);e=np.hypot(c[:,2],c[:,3]);V=(c[:,0]+c[:,1])*(1+c[:,3]);S0=np.percentile(V,[16,50,84]);print('sky speed at the eclipse, km/s',S0.round(1))
def model(h,ex,tm,Rs,b,k,l2,front,v):
    """Rs sum of radii (Rsun), b closest distance (Rsun), k=R2/R1, l2 light share of star 2; front: which star is in front"""
    R1=Rs/(1+k);R2=Rs-R1;s=(np.arange(5)-2)/5
    D=lambda z:(lost(z/R1,k,u)*(1-l2) if front==2 else lost(z/R2,1/k,u)*l2)
    zz=np.linspace(0,Rs*1.02,140);L=D(zz);o=0
    for q in s:o=o+np.interp(np.hypot(b,(h+q*ex-tm)*3600*v/RS),zz,L,right=0)
    return 1-o/5
w=d[abs(d.h)<12].copy();h,ex,f=w.h.values,w.ex.values,w.flux.values;q=abs(h)>4.2;sg=1.48*np.median(abs(f[q]-np.median(f[q])));cp=0.
ev=pd.factorize(w.event)[0];print('scatter %.5f'%sg)
def fit(k,l2,front,v,sel=None):
    s=np.ones(len(h),bool) if sel is None else sel
    fn=lambda p:(f[s]-p[3]*model(h[s],ex[s],p[0],p[1],p[2],k,l2,front,v))/sg
    best=None
    for b in(.6,1.2,1.7):
        r=least_squares(fn,[0,2.6,b,1.],bounds=([-.5,1.,0,.98],[.5,6,5,1.02]),x_scale=[.01,.05,.05,.001],diff_step=1e-4)
        if best is None or r.cost<best.cost:best=r
    return best
if __name__=='__main__':
    k0=.955
    for k,l2 in((k0,.477),(1.,.477),(.9,.477),(1.,.5),(.9,.44),(.85,.42)):
        for fr in(1,2):r=fit(k,l2,fr,S0[1]);print('R2/R1 %.3f light2 %.3f front %d: chi2 %.0f of %d | sum of radii %.3f, closest %.3f Rsun, ratio b/sum %.3f, middle %.1f s'%(k,l2,fr,2*r.cost,len(h),r.x[1],r.x[2],r.x[2]/r.x[1],r.x[0]*3600))
