import numpy as np,pandas as pd,json
from pathlib import Path
from scipy.optimize import least_squares
from astropy.time import Time

D=Path(__file__).resolve().parent
def read(name):
    return pd.read_csv(D/(name+'.csv'))
s,g,v,al=map(read,['tess','phot','rv','position'])
eb=read('eb').iloc[0]
nss=read('nss').iloc[0]
t=s.t.values
q=s.q.values
good=(q==0)
clean=np.where(good)[0]
runs=np.split(clean,np.flatnonzero(np.diff(t[clean])>.011)+1)
run=max(runs,key=len)
P=1/eb.frequency
dP=eb.frequency_error/eb.frequency**2
faint=g.g_mag>g.g_mag.median()+.05
tg=g.t[faint].values
def fit_event(mid,band='target',width=.32,only_clean=False):
    use=(abs(t-mid)<width)&(good if only_clean else np.isin(q,[0,2048]))
    dt=t[use]-mid
    y=s[band].values[use]
    y=y/np.median(y[abs(dt)>.18])
    def err(z):
        a,b,depth,center,fwhm,shape=z
        return a+b*dt-depth*np.exp(-np.log(2)*abs(2*(dt-center)/fwhm)**shape)-y
    res=least_squares(err,[1,0,.3,0,.08,2.5],bounds=([.7,-1,0,-.05,.015,1],[1.4,1,.8,.05,.3,7]),loss='soft_l1',f_scale=.006)
    a,b,dep,c,w,k=res.x
    return dict(t=mid+c,depth=dep/(a+b*c),fwhm_hr=w*24,shape=k,rms=(res.fun@res.fun/len(y))**.5)
T0=fit_event(2714.989)['t']
def windows(mid,half=.02,outer=.32,edge=.18,flag=False):
    use=np.isin(q,[0,2048]) if flag else good
    dt=t-mid
    base=use&(abs(dt)>edge)&(abs(dt)<outer)
    core=use&(abs(dt)<half)
    z={}
    for k in ['target','core','a','b','c','sky']:
        y=s[k].values
        p=np.polyfit(dt[base],y[base],1)
        z[k]=1-np.mean(y[core]/np.polyval(p,dt[core]))
    return dict(t=mid,n=int(core.sum()),depth=z)
def centers():
    out=[]
    for (e,w),im in read('difference').groupby(['event','width']):
        for k in [1,2,3]:
            a=im[(abs(im.x-9)<=k)&(abs(im.y-8)<=k)]
            xy=np.average(a[['x','y']],axis=0,weights=a.loss)
            d=np.linalg.norm(xy-a[['x0','y0']].values[0])
            out.append(dict(event=e,width=w,box=2*k+1,xy=xy.tolist(),distance_px=d))
    return out

def aliases(t0,half=.065,bright_core=.02,ztf=None):
    # Faint Gaia samples must all be within half of a primary. Infer feasible
    # ranges of P exactly for each cycle count, using the TESS center as epoch.
    # Each bright epoch then removes forbidden intervals from those ranges.
    bright=np.r_[g.t[~faint].values,t[good&(abs(t-t0)>.14)]]
    if ztf is not None: bright=np.r_[bright,ztf]
    dif=np.sort(abs(bright-t0))
    d=t0-tg
    out=[]
    for m in range(1,int((d[1]+half)//1)+1):
        lo=max(1,(d[1]-half)/m)
        hi=min(1300,(d[2]+half)/m)
        if lo>hi: continue
        for n in range(int(np.ceil((d[0]-half)/hi)),int(np.floor((d[0]+half)/lo))+1):
            a=max(lo,(d[0]-half)/n)
            b=min(hi,(d[0]+half)/n)
            if a>b:continue
            valid=[(a,b)]
            for delta in dif:
                j0=max(1,int(np.ceil((delta-bright_core)/b)))
                j1=int(np.floor((delta+bright_core)/a))
                for j in range(j0,j1+1):
                    l=(delta-bright_core)/j
                    r=(delta+bright_core)/j
                    valid=[(x,y) for u,v in valid for x,y in [(u,min(v,l)),(max(u,r),v)] if x<y]
                if not valid:break
            out.append(dict(m=m,n=n,start=[a,b],surviving=valid))
    return out

def weighted(X,y,err):
    A=X/err[:,None]
    beta=np.linalg.lstsq(A,y/err,rcond=None)[0]
    return beta,float(np.sum(((X@beta-y)/err)**2)),np.linalg.inv(A.T@A)
def compare_orbits():
    # Equal-parameter circular models, free phases. No eclipse or velocity
    # phase constraints in these fits. Positions are in mas.
    a=al.t.values
    st,ct=np.sin(al.theta.values),np.cos(al.theta.values)
    base=np.column_stack([st,ct,al.pf,st*(a-900)/365.25,ct*(a-900)/365.25])
    w,err=al.w.values,al.err.values
    z=v.radial_velocity.values
    ez=v.radial_velocity_error.values
    def velocity(p,m):
        t=v.t.values[m]
        X=np.column_stack([np.ones_like(t),np.sin(2*np.pi*t/p),np.cos(2*np.pi*t/p)])
        b,c,_=weighted(X,z[m],ez[m])
        return dict(chi2=c,K=np.hypot(b[1],b[2]))
    def pos(p):
        h=2*np.pi*(a-T0)/p
        X=np.column_stack([base,st*np.cos(h),ct*np.cos(h),st*np.sin(h),ct*np.sin(h)])
        b,c,_=weighted(X,w,err)
        return dict(chi2=c)
    m=np.arange(len(z))
    out=dict(position_null=weighted(base,w,err)[1],velocity_null=weighted(np.ones((len(z),1)),z,ez)[1])
    for name,p in [('short',P),('eclipses',25.6265),('catalog',nss.period),('spectroscopy',25.69)]:
        out[name]=dict(period=p,position=pos(p),velocity=velocity(p,m),leave_one_out_K=[velocity(p,m[m!=j])['K'] for j in m])
    # Replicate the conditional velocity amplitude for the earlier draft's specified eclipse geometry.
    e,omega=.428,np.deg2rad(120.5)
    f0=np.pi/2-omega
    E0=2*np.arctan2(np.sqrt(1-e)*np.sin(f0/2),np.sqrt(1+e)*np.cos(f0/2))
    def conditional(shift,j=-1):
        k=m!=j
        M=E0-e*np.sin(E0)+2*np.pi*((v.t.values[k]-T0)/25.62656-shift)
        E=M.copy()
        for _ in range(10): E-=(E-e*np.sin(E)-M)/(1-e*np.cos(E))
        f=np.arctan2(np.sqrt(1-e*e)*np.sin(E),np.cos(E)-e)
        b,c,cov=weighted(np.column_stack([np.ones_like(E),np.cos(omega+f)+e*np.cos(omega)]),z[k],ez[k])
        return dict(K=b[1],error=cov[1,1]**.5,chi2=c,phase_shift=shift)
    fixed=conditional(0)
    grid=[conditional(j/1000) for j in range(-500,500)]
    best=min((o for o in grid if o['K']>0),key=lambda o:o['chi2'])
    out['conditional']=dict(fixed=fixed,free=best,omit=[conditional(0,j) for j in m])
    return out

def test_short():
    rt=t[run]
    y=s.target.values[run]
    def five(z):
        a=np.cumsum(np.pad(z,((0,0),(1,0))),axis=1)
        return (a[:,5:]-a[:,:-5])/5
    real=1-five((y/np.median(y))[None,:])[0]
    # Inject into the measured aperture series, normalize again and require a
    # detection at the injected phase. Include exposures between sample centers.
    phi=np.arange(720)/720
    periods=np.linspace(P-5*dP,P+5*dP,21)
    recover=[]
    for depth,width in [(.03,1.75),(.30,.5)]:
        hits=0
        smallest=1.
        for p in periods:
            dt=(rt[None,:]-rt[0]-phi[:,None]*p+p/2)%p-p/2
            profile=sum(np.exp(-4*np.log(2)*((dt+minute/1440)*24/width)**2) for minute in [-4,-2,0,2,4])/5
            z=y*(1-depth*profile)
            loss=1-five(z/np.median(z,axis=1)[:,None])
            peak=np.max(np.where(abs(dt[:,2:-2])<.025,loss,-np.inf),axis=1)
            hits+=int((peak>.015).sum())
            smallest=min(smallest,peak.min())
        recover.append(dict(depth=depth,width_hr=width,minimum=smallest,hits=hits,trials=len(periods)*len(phi)))
    return dict(n=len(run),start=rt[0],end=rt[-1],span=rt[-1]-rt[0],max_gap_minutes=np.diff(rt).max()*1440,
                max_five_drop=real.max(),max_one_drop=1-y.min()/np.median(y),injections=recover)
def predicted():
    x=eb.reference_time+(np.arange(350,380)+eb.derived_primary_ecl_phase)*P
    ts=Time(x+2455197.5,format='jd',scale='tcb').tdb.jd-2457000
    out=[]
    for mid in ts[(ts>t.min())&(ts<t.max())]:
        if ((abs(t-mid)<.02)&good).sum()>=4: out.append(windows(mid))
        else: out.append(dict(t=mid,n=0))
    return out
def summary(t0,h,b):
    a=aliases(t0,h,b)
    return dict(t0=t0,half=h,bright_core=b,initial=len(a),final=[z for z in a if z['surviving']])
def measure():
    field=read('allfield')
    ra,dec=nss.ra,nss.dec
    dist=3600*np.hypot((field.ra-ra)*np.cos(np.deg2rad(dec)),field.dec-dec)
    cat=field.loc[dist.sort_values().index[1]]
    other=dist[(dist>1)&(field.phot_g_mean_mag<20)]
    ret={'gaia':dict(n=len(g),faint=tg.tolist(),delta_G=(g.g_mag[faint]-g.g_mag.median()).tolist(),
              period=P,error=dP,neighbor=dist[cat.name],neighbor_G=cat.phot_g_mean_mag,
              nearest_G_lt20=other.min(),outer=nss.period,outer_error=nss.period_error),
         'short':test_short(),'predictions':predicted(),'centers':centers(),
         'fits':{key:[fit_event(mid,ap,w,cl) for ap in ['target','core'] for w in [.32,.46]]
                 for key,mid,cl in [('primary',2714.989,False),('unflagged',2714.989,True),('other',2698.405,False)]},
         'averages':dict(unflagged=windows(T0),primary=windows(T0,flag=True),other=windows(2698.405,flag=True)),
         'bounds':summary(T0,.07,.02),'orbits':compare_orbits()}
    ret['sensitivity']=[summary(T0+delta,h,b) for delta in [-.005,0,.005] for h in [.05,.08,.10] for b in [.01,.03]]
    ret['residuals_hours']={str(p):(((tg-T0+p/2)%p-p/2)*24).tolist() for p in [25.6265,nss.period]}
    return ret

if __name__=='__main__':
    results=measure()
    Path('results.json').write_text(json.dumps(results,indent=2,allow_nan=False)+'\n')
    for key in ['short','bounds','averages']: print(key,results[key])
