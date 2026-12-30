import csv,numpy as np
from orbit import _arr
def load(p='epoch.csv',minccd=3):
    o=[]; nc=0
    for r in csv.DictReader(open(p)):
        u=_arr(r['used_by_agis_al'],bool)[1:10]; y,s,t,a=[_arr(r[k])[1:10] for k in('centroid_pos_al','centroid_pos_error_al','obs_time_tcb','scan_pos_angle')]
        ok=u&np.isfinite(y)&(s>0)
        if ok.sum()<minccd: continue
        y,s,t,a=y[ok],s[ok],t[ok],np.radians(a[ok]); w=1/s**2; m=(w*y).sum()/w.sum()
        for _ in range(3):
            sd=max(1.4826*np.median(abs(y-np.median(y))),.03); k=abs(y-np.median(y))<6*sd
        w=w*k; m=(w*y).sum()/w.sum(); infl=max(1,np.sqrt((w*(y-m)**2).sum()/max(k.sum()-1,1))); nc+=k.sum()
        o.append((2010+((w*t).sum()/w.sum()+float(r['obs_time_bary_corr']))/86400e9/365.25-2017.5,m,infl/np.sqrt(w.sum()),np.arctan2((w*np.sin(a)).sum(),(w*np.cos(a)).sum()),float(r['parallax_factor_al'])))
    t,y,s,p,f=np.array(sorted(o)).T; return dict(t=t,y=y,s=s,psi=p,f=f),nc
if __name__=='__main__':
    d,n=load(); print('visits',len(d['y']),'ccd',n,'median err',np.median(d['s']))
    import orbit as O
    for k,nm in((1,'line'),(2,'curve'),(3,'jerk')):
        X=O.base(d,k); w=1/np.hypot(d['s'],.05); p,c=O.lsq(X,d['y'],w); print(nm,round(c,1),np.round(p[1:10],3))
