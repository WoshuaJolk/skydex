"""Recompute from measured events and saved MAP draws. No sampling."""
import fit_triple as f
from pathlib import Path
import json
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.special import log_ndtr
from astropy.time import Time
R=Path(__file__).resolve().parent

def trend(t,y,e):
    x=np.c_[np.ones(len(y)),t-t.mean()]/e[:,None]
    b=np.linalg.lstsq(x,y/e,rcond=None)[0]
    s=np.sqrt(np.linalg.inv(x.T@x)[1,1]*max(1,np.sum((y/e-x@b)**2)/(len(y)-2)))
    return dict(change=b[1]*np.ptp(t),error=s*np.ptp(t),z=b[1]/s,slope=b[1])

def linear(p):
    X=np.c_[np.ones(len(f.obs)),f.cycles//2,f.sec]
    y=(f.obs-f.T)*1440
    def solve(x,details=False):
        j,h=x
        cov=np.diag(f.errt**2+j*j)+h*h*(f.sector[:,None]==f.sector)
        w=np.linalg.inv(cov)
        b=np.linalg.solve(X.T@w@X,X.T@w@y)
        r=y-X@b
        L=-.5*(r@w@r+np.linalg.slogdet(cov)[1])
        P=L-.5*((j/7)**2+(h/2)**2)
        return (L,P,b,r) if details else -P
    opt=minimize(solve,[8.,.2],method='Nelder-Mead',bounds=[(0,35),(0,25)],tol=1e-7)
    assert opt.success
    L,P,b,r=solve(opt.x,True)
    return b,r,dict(lnT=L,lnL=p['lnL']-p['lnT']+L,logp=p['logp']-p['lnT']+P+.5*((p['j']/7)**2+(p['h']/2)**2),j=opt.x[0],h=opt.x[1],rms=np.mean(r*r)**.5,coeff=b.tolist())

def rvtest(p):
    rv=pd.read_csv(R/'rvs_check.csv')
    c=pd.read_csv(R/'rv_clock.csv')
    assert len(rv)==31 and np.allclose(c.obs_time_rv,rv.obs_time_rv)
    rv['btjd']=Time(2455197.5+rv.obs_time_rv.values+c.obs_time_bary_corr.values/86400e9,format='jd',scale='tcb').tdb.jd-2457000
    # Retain the original orbit constructor up to the initial conditions.
    s=f.initial_state(p,True)
    vel=[]
    for t in rv.btjd:
        s.integrate(t-f.T-p[13]/1440)
        vel.append([a.vz*149597870.7/86400 for a in s.particles])
    A,B,C=np.array(vel).T
    AB=(p[0]*A+p[1]*B)/(p[0]+p[1])
    y=rv.radial_velocity.values
    e=rv.radial_velocity_error.values
    out={}
    for k,x in dict(A=A,B=B,C=C,AB=AB,inner=A-AB,constant=np.zeros(len(A))).items():
        g=np.mean(y-x)
        r=y-x-g
        rv[k]=x+g
        out[k]=dict(offset=g,rms=np.mean(r*r)**.5,chi2=np.sum((r/e)**2),span=np.ptp(x))
    b=np.linalg.lstsq(np.c_[np.ones(len(A)),A-AB,AB],y,rcond=None)[0]
    out['free_scales']=b.tolist()
    out['corr_A']=np.corrcoef(A,y)[0,1]
    return out,rv

def predict(p,ids):
    sky,m,s=f.orbit(p)
    old=f.cycles,f.sec,f.obs
    f.cycles=np.r_[f.cycles,ids]
    f.sec=f.cycles%2
    f.obs=np.zeros(len(f.cycles))
    try: _,mm,ss=f.orbit(p)
    finally: f.cycles,f.sec,f.obs=old
    assert np.allclose(m,mm[:len(m)],rtol=0,atol=1e-8)
    dep=np.zeros_like(ss)
    info=[]
    for k in range(2):
        i=f.sec==k
        x,y,w=-s[i],f.depth[i],1/(f.de[i]**2+p[19]**2)
        xm,ym=w@x/w.sum(),w@y/w.sum()
        H=w@(x-xm)**2+1/.15**2
        b=w@((x-xm)*(y-ym))
        z=b/np.sqrt(H)
        slope=(z+np.exp(-z*z/2-.5*np.log(2*np.pi)-log_ndtr(z)))/np.sqrt(H)
        use=np.r_[f.sec,ids%2]==k
        dep[use]=ym+slope*(-ss[use]-xm)
        info.append(dict(time=trend(f.obs[i],y,w**-.5),geometry=trend(x,y,w**-.5),proxy_slope=slope))
    return mm,ss,dep,info

def compute():
    f.setup(R)
    ids=np.arange(150,270)
    modes={}
    for prefix,indices in [('',[1,0]),('initial_',[0,1,2,3])]:
        diag=json.loads((R/(prefix+'diagnostics.json')).read_text())
        for i in indices:
            a=diag['modes'][str(i)]
            p=np.array([a['MAP'][k] for k in f.names])
            score=f.posterior(p,True)
            assert abs(score['logp']-a['MAP_logp'])<1e-3
            score.update(P=p[4],j=p[15],h=p[16],depth_jitter=p[19])
            modes[prefix+str(i)]=score
            if not prefix and i==1:
                best=p
                b,r,baseline=linear(score)
                events=pd.read_csv(R/'eclipses.csv')
                events['linear_oc_min']=r
                forecast=pd.DataFrame(dict(halfcycle=ids,secondary=ids%2,linear=f.T+(b[0]+b[1]*(ids//2)+b[2]*(ids%2))/1440))
            if (prefix and i in (2,3)) or (not prefix and i==1):
                key='short'+str(i) if prefix else 'long'
                m,s,dep,info=predict(p,ids)
                n=len(f.obs)
                events[key+'_res_min']=(f.obs-m[:n])*1440
                events[key+'_sep']=s[:n]
                events[key+'_depth']=dep[:n]
                forecast[key]=m[n:]
                forecast[key+'_oc_min']=(m[n:]-forecast.linear)*1440
                forecast[key+'_depth']=dep[n:]
                if not prefix: trends=info
    forecast['date_tdb']=Time(forecast.long.values+2457000,format='jd',scale='tdb').iso
    forecast=forecast[forecast.date_tdb.str[:4].isin(['2027','2028','2029'])]
    a=pd.read_csv(R/'sectors.csv').dropna(subset=['rel_depth'])
    vet=trend(a.t_mean_btjd.values,a.rel_depth.values,np.hypot(.02,a.rel_depth_err.values))
    pair=events.pivot(index='sector',columns='secondary',values='depth').dropna()
    ratio=pair[0]/pair[1]
    times=events.groupby('sector').t_mid_btjd.mean().loc[pair.index]
    ratio_test=trend(times.values,ratio.values,np.ones(len(pair))*.001)
    stats,rv=rvtest(best)
    return dict(modes=modes,baseline=baseline,trends=trends,sector_trend=vet,paired_ratio=ratio_test,n_pairs=len(pair),rv=stats),dict(events=events,velocities=rv,forecast=forecast)

if __name__=='__main__':
    stats,tables=compute()
    (R/'results.json').write_text(json.dumps(stats,indent=2,allow_nan=False)+'\n',newline='\n')
    for k,t in tables.items(): t.to_csv(R/(k+'.csv'),index=False,lineterminator='\n')
