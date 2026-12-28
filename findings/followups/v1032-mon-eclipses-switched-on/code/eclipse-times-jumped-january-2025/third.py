"""Eclipse times: is there a wave from a third star? ASAS-SN points one by one, no binning"""
from rate import *
d=data();r1,c=fitr(d);m,f,s=d.mjd.values,d.f.values,d.sg.values*np.sqrt(max(1,2*r1.cost/len(d)));ed=r1.x[0]+r1.x[1]*(d.yr.values-Y0);sc=r1.x[-1]
M0=fast(m,ed,r1.x[2]);H=1/1440.;D1=(fast(m,ed,r1.x[2]+H)-fast(m,ed,r1.x[2]-H))/2*sc      # change per minute of delay
R=(f-1+(1-M0)*sc);k=abs(R/s)<4;m,R,s,D1=m[k],R[k],s[k],D1[k];ph=((m-T0)/P+.5)%1-.5;sec=(abs((ph-PH2+.5)%1-.5)<.05).astype(float)
def amp(R,P2,inj=None):
    w=2*np.pi*m/P2;A=np.array([D1*(1-sec),D1*sec,D1*(m-m.mean())/1000,D1*np.cos(w),D1*np.sin(w)]).T/s[:,None];y=R/s;c,_,_,_=np.linalg.lstsq(A,y,rcond=None);c0=np.linalg.lstsq(A[:,:3],y,rcond=None)[0];return np.hypot(c[3],c[4]),np.sum((y-A[:,:3]@c0)**2)-np.sum((y-A@c)**2)
PP=1/np.linspace(1/2000,1/40,600);S=np.array([amp(R,p) for p in PP]);g=np.random.default_rng(1);j=np.argmax(S[:,1]);sh=[]
for _ in range(120):
    q=g.permutation(len(R));sh.append(max(amp((R/s)[q]*s,p)[1] for p in PP[::3]))
print('points',len(m),'best wave: %.0f d, %.1f min, chi2 gain %.1f'%(PP[j],*S[j]),'shuffled: median %.1f, 95%% %.1f'%(np.median(sh),np.percentile(sh,95)))
for p in(60,120,240,480,1000):
    lim=None
    for a in np.arange(.5,8,.25):
        hit=0
        for t in range(40):
            hit+=amp(R[g.permutation(len(R))] *0+ (R/s)[g.permutation(len(R))]*s+D1*a*np.cos(2*np.pi*m/p+g.uniform(0,6.28)),p)[1]>np.percentile(sh,95)
        if hit>=38:lim=a;break
    print('period',p,'d: found amplitude %.1f min; a wave of %.2f min or more would be found 95%% of the time'%(amp(R,p)[0],lim or np.nan))
