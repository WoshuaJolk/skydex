"""What the TESS+Gaia fits say for ASAS-SN and Gaia visits they were not shown"""
from fit import *
def light(p,t,t1=4470.,h=.25):
    ec,V,sn=sim(p,t0=-250.,t1=t1,h=h);F,R,f=lights(p);t=np.asarray(t,float);out=np.zeros(len(t));ec=ec[ec[:,1]/RS<R.sum()]
    for (tm,b,vs,fr,sg) in ec:
        k=int(fr)
        for j in np.where(abs(t-tm)<.3)[0]:
            s=np.hypot(b,vs*(t[j]-tm))/RS
            if s<R.sum():out[j]+=100*f[1-k]*lost(R[k]/R[1-k],s/R[1-k])
    return out
def uniq(cut,gap=1.5):
    u=[]
    for a in pool_(1e8):
        a=(chi(a[1])[1],a[1],a[2])
        if a[0]<cut and all(abs(a[0]-b[0])>gap for b in u):u.append(a)
    return sorted(u,key=lambda a:a[0])
if __name__=='__main__':
    v=pd.read_csv('visits.csv');v=v[v.n>=2];g=pd.read_csv('ep/6523430323281262208.csv');g=g[g.g_flux_error/g.g_flux<.01];gt=g.mjd.values-56999.5;gr=100*(g.g_flux/g.g_flux.median()-1).values
    T=[2509.667,2864.711,2886.767,3108.770,3818.870,3885.420,3907.479,3929.749,4018.6,4174.0]
    print('ASAS-SN sees',[round(100*float(v.r.iloc[np.argmin(abs(v.t-t))]),1) for t in T])
    for c,p,s in uniq(130):
        m=light(p,v.t);sc=np.hypot(1.35,100*v.e/np.sqrt(v.n));rb=lambda x:np.sum(25*np.arctan(x**2/25));print(round(c,1),'model  ',(-light(p,T)).round(1),'ASAS-SN chi2 gain %.0f'%(rb(100*v.r/sc)-rb((100*v.r+m)/sc)),'visits >2%%: %d'%(m>2).sum(),'Gaia max %.2f'%light(p,gt).max())
