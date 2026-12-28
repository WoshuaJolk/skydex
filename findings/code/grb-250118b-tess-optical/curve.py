"""Rebuild detector projections, temporal comparisons, motion and timing tests."""
import photometry
from photometry import *
from scipy.optimize import brentq,minimize_scalar
from scipy.linalg import solve_triangular
from numpy.polynomial.legendre import leggauss
windows=[(j,j) for j in range(7)]+[(7,9),(10,17),(18,29),(30,45),(46,69),(70,109),(110,180)]
def refs(a):
    return (-12,-1) if a<10 else ((-48,-13) if a<=45 else (-183,-49))

def control_times(valid,t,center,exclude=400):
    n=183;j=np.arange(n,len(t)-180)
    spans=np.r_[0,np.cumsum(~valid)];j=j[(spans[j+181]-spans[j-183])==0]
    j=j[np.abs(j-center)>exclude]
    t0=t[j];lag=t[j+180]-t[j-183]
    return j[np.abs(lag-363.*200.)<=3.]

def means(rate,idx):
    g=np.r_[0.,np.cumsum(np.where(np.isfinite(rate),rate,0.))]
    def value(i,a,b):return (g[i+b+1]-g[i+a])/(b-a+1)
    return np.column_stack([value(idx,a,b)-value(idx,*refs(a)) for a,b in windows])

def shrinkage(C,eta=.10):
    return (1.-eta)*C+eta*np.diag(np.diag(C))

def whiten(C):
    L=np.linalg.cholesky(C)
    return solve_triangular(L,np.eye(L.shape[0]),lower=True)

class Predict:
    def __init__(self,dt):
        # Mid-exposure subintervals integrate smooth changes. The temporal
        # response of a clipped noiseless 2 s signal is treated separately.
        x,w=leggauss(8)
        self.t=(dt[1:181,None]+99.99*x).ravel()
        self.w=w/2.
        use=np.zeros((len(windows)-1,180))
        for j,(a,b) in enumerate(windows[1:]):use[j,a-1:b]=1./(b-a+1)
        self.P=np.kron(use,(w/2.)[None,:])
    def __call__(self,name,u):
        t=self.t;z=np.log(t/300.)
        if name=='power':v=np.exp(u[0]-u[1]*z)
        if name=='exponential':v=np.exp(u[0]-(t-300.)/np.exp(u[1]))
        if name=='flare':
            tau=np.exp(u[1]);a=.689*np.exp(-1.600*t/tau)+.303*np.exp(-.2783*t/tau)
            v=np.exp(u[0])*a/(.689*np.exp(-1.600*300./tau)+.303*np.exp(-.2783*300./tau))
        if name=='broken':
            b=np.exp(u[2]);v=np.exp(u[0]-u[1]*z+(u[1]-u[3])/3.*np.log((1.+(t/b)**3)/(1.+(300./b)**3)))
        if name=='double':
            v=np.exp(u[0]-(t-300.)/np.exp(u[1]))+np.exp(u[2]-(t-300.)/np.exp(u[3]))
        if name=='plus':v=np.exp(u[0]-u[1]*z)+np.exp(u[2])
        return self.P@v
    def fit(self,Y,C,name,start=None):
        W=whiten(C)
        initial={'power':[3.9,.7],'exponential':[3.9,6.3],'flare':[3.9,5.6],
                 'broken':[3.9,.8,7.4,.45],'double':[3.9,6.,2.,9.5],'plus':[3.9,.9,1.]}
        limits={'power':([-4.,.01],[7.,3.]),'exponential':([-4.,3.9],[7.,13.5]),'flare':([-4.,3.9],[7.,13.5]),
                 'broken':([-4.,0.,6.1,0.],[7.,3.,9.7,3.]),'double':([-4.,3.9,-4.,7.1],[7.,8.1,7.,13.5]),
                 'plus':([-4.,0.,-4.],[7.,3.,5.])}
        def fun(u):return W@(self(name,u)-Y)
        ans=least_squares(fun,initial[name] if start is None else start,bounds=limits[name],max_nfev=120)
        p=ans.x;score=ans.fun@ans.fun
        k=ans.jac.shape[1]
        cov=np.linalg.pinv(ans.jac.T@ans.jac)
        pars=[np.exp(a) if (j==0 or (j==1 and name in ('double','exponential','flare')) or j==2 or (j==3 and name=='double')) else a for j,a in enumerate(p)]
        return dict(shape=name,converged=ans.success,chi=score,df=len(Y)-k,amplitude=pars[0],index_or_tau=pars[1],
                    third=pars[2] if k>=3 else np.nan,fourth=pars[3] if k==4 else np.nan,
                    sigma_second=np.sqrt(cov[1,1]),sigma_fourth=np.sqrt(cov[3,3]) if k==4 else np.nan),p
def fitting_matrix(ref,x,y,sig,psf,order='rich'):
    cols=[np.ones(x.size),x,y]
    v=np.gradient(ref.reshape(int(np.sqrt(ref.size)),-1))
    if order in ('rich','sky'):cols.extend([x*x,x*y,y*y])
    if order=='rich':cols.extend([ref-ref.mean(),v[1].ravel(),v[0].ravel()])
    B=np.column_stack([psf]+cols);W=1./sig
    op=np.linalg.pinv(B*W[:,None],rcond=1.e-10)*W[None,:]
    return B,op

def delays(z):
    pos=SkyCoord(z.ra,z.dec,unit='deg')
    arrival={n:-pos.cartesian.xyz.value@np.asarray(v)/299792.458 for n,v in meta['vectors'].items()}
    delay=meta['wind_offset']-arrival['wind']+arrival['tess']
    ref=Time(trigger,scale='utc')
    headers=meta['header']
    endpoints=[(Time(headers[k]-headers['BARYCORR'],2457000.,format='jd',scale='tdb')-ref).sec-delay for k in ['TSTART','TSTOP']]
    print('Delay',delay,'support',endpoints,'live',headers['INT_TIME'],headers['CRBLKSZ'],headers['CRMITEN'])
    return delay

def setup(cube=None):
    z=load('position.csv').iloc[0]
    early,quality,ts,x,y,center=stamps()
    linear=sector()
    c=meta['k0']
    dt=linear.t.to_numpy()
    good=linear.good.to_numpy().astype(bool)
    sky=linear.sky.to_numpy()
    delay=delays(z)
    same(ts-delay,dt[c-center:c-center+len(ts)],.0001,'Timing')
    p=PRF(g,z.x,z.y)(x-z.ux,y-z.uy)
    template=load('template.csv')
    med=template['median'].to_numpy()
    level=template.sky.iloc[0]
    f=None
    if cube is not None:
        fl,q,t=cube
        same(q,linear.q,0,'Quality bits')
        same(t-delay,dt,.002,'Time grid')
        f=fl.reshape(len(fl),-1).astype(float)
        ok=(q==0)&np.isfinite(f).all(1)&(np.nanmin(f,axis=1)>-500.)
        same(ok,good,0,'Usable cadences')
        sky=np.nanmedian(f,axis=1)
        stable=good&(abs(dt)>10800.)&(sky<np.nanpercentile(sky[good],65))
        same(np.nanmedian((f-sky[:,None])[stable],axis=0),med,.00002,'Template')
        same(np.median(sky[stable]),level,.00002,'Template sky')
    sigma=np.sqrt(np.maximum(med+level,1.)/158.4+.54)
    a=x-z.ux;b=y-z.uy
    ops={}
    for r,label in [(3,'prf'),(4,'quadratic')]:
        sel=(abs(x)<=r)&(abs(y)<=r)
        B=[p,np.ones_like(x),a,b]
        if r==4:B.extend([a*a,b*b,a*b])
        v=np.zeros_like(a);v[sel]=np.linalg.pinv(np.column_stack(B)[sel])[0]
        ops[label]=v
    _,o=fitting_matrix(med,a,b,sigma,p,'rich')
    ops['registered']=o[0]
    radius=np.hypot(a,b);ap=(radius<=2.25).astype(float);bg=(radius>=3.5)&(radius<=5.25)
    ap-=bg*ap.sum()/bg.sum();ap/=ap@p
    ops['aperture']=ap
    for key,v in ops.items():assert abs(v@p-1.)<.0001 and abs(v.sum())<.0001

    for key,v in ops.items():
        series=linear[key].to_numpy()
        same(early@v,series[c-center:c-center+len(ts)],.0003,'Early projection '+key)
        if f is not None:same(f[good]@v,series[good],.005,'Sector projection '+key)
    return z,f,good,dt,x,y,c,p,ops,linear
def controls(good,dt,c,lo,hi,i,j):
    trial=np.arange(-lo,len(good)-j)
    trial=trial[abs(trial-c)>max(400,2*(j-lo))]
    summed=np.r_[0,np.cumsum(~good)]
    tested=trial[(summed[trial+j+1]-summed[trial+lo])==0]
    return tested[abs(dt[tested+j]-dt[tested+lo]-(j-lo)*200.)<3.]
def shift(raw,idx,lo,hi,i,j):
    s=np.r_[0.,np.cumsum(np.nan_to_num(raw))]
    def get(a,b):return (s[idx+b+1]-s[idx+a])/(b-a+1)
    return get(i,j)-get(lo,hi)
def forecast(z,f,good,dt,x,y,c,p,ops,linear):
    grouped=[(-10,-1,0,0),(-20,-11,1,1),(-29,-21,2,4),(-39,-30,5,9),
              (-64,-40,10,34),(-105,-65,35,75),(-210,-106,76,180),(-510,-211,181,480)]
    rates=[];loc=[]
    for lo,hi,i,j in grouped:
        rs=np.arange(c+lo,c+hi+1);ss=np.arange(c+i,c+j+1);use=np.r_[rs,ss]
        if not good[use].all() or np.max(abs(dt[use]-dt[c]-200.*(use-c)))>3.:
            print('gap',i,j,len(use),good[use].sum());continue
        saved=load('stack-pixels.csv')
        subset=saved[saved.i==i]
        minus=subset.before.to_numpy();plus=subset.after.to_numpy()
        if f is not None:
            same(np.mean(f[rs],axis=0),minus,.0001,'Reference stack')
            same(np.mean(f[ss],axis=0),plus,.0001,'Signal stack')
        noise=(np.maximum(plus,0.)/158.4+.54)/len(ss)+(np.maximum(minus,0.)/158.4+.54)/len(rs)
        op=photometry.Joint(g,x,y,r=3)
        a=op.measure((plus-minus)[None],noise[None],channels=(0,))
        loc.append(dict(i=i,j=j,lo=lo,hi=hi,time=dt[ss].mean(),**a))
        idx=controls(good,dt,c,lo,hi,i,j)
        for name,w in ops.items():
            amount=(plus-minus)@w
            s=shift(linear[name].to_numpy(),idx,lo,hi,i,j)
            rates.append(dict(method=name,i=i,j=j,lo=lo,hi=hi,first=dt[c+i]-99.99,last=dt[c+j]+99.99,
               signal=amount,noise=mad(s),std=np.std(s),median=np.median(s),highest=s.max(),nup=(s>=amount).sum(),n=len(s)))
    d=pd.DataFrame(rates)
    same(d[['signal','noise','nup','n']],load('stacks.csv')[['signal','noise','nup','n']],.0003,'Later controls')
    print('Separate windows');print(d[d.method=='prf'][['i','j','signal','noise','highest','nup','n']].round(3).to_string(index=False))
    print(d[(d.i>=35)&(d.method!='prf')][['method','i','signal','noise','nup','n']].round(3).to_string(index=False))
    a=pd.DataFrame(loc);same(a.iloc[:5][['ux','uy']],load('motion.csv').iloc[:5][['ux','uy']],.0005,'Motion')
    print(a[['i','j','ux','uy','ex','ey','first','se0','chi']].round(3).to_string(index=False))
    take=a[(a['first']>3.*a.se0)&(a.j<=180)]
    for axis in ['x','y']:
        k=take.time.to_numpy()/3600.;y0=take['u'+axis].to_numpy();s=take['e'+axis].to_numpy()
        X=np.column_stack([np.ones_like(k),k])
        A=X/s[:,None];m=np.linalg.pinv(A.T@A);b=m@A.T@(y0/s)
        scale=np.linalg.norm(wcs.pixel_scale_matrix[:,int(axis=='y')])*3600.
        print('motion',axis,len(k),'arcsec/h',round(b[1]*scale,4),round(np.sqrt(m[1,1])*scale,4))
def decline(z,f,good,dt,x,y,c,p,ops,linear):
    idx=control_times(good,dt,c)
    print('Full comparisons',len(idx))
    rates=[];fits=[]
    p0=Predict(dt[c:c+181])
    sky=linear.sky.to_numpy()
    cal=pd.read_csv(out/'stars.csv')
    zp=cal.loc[cal.ok&(cal.kind=='neighbors')&(cal.k==0),'zp'].median()
    for name,w in ops.items():
        data=linear[name].to_numpy()
        y0=means(data,np.array([c]))[0]
        shifts=means(data,idx)
        amount=(w**2@np.maximum(p,0.))*np.maximum(y0,0.)/(np.array([b-a+1 for a,b in windows])*158.4)
        for key,choose in [('all',np.ones(len(idx),bool)),('near',abs(sky[idx]/sky[c]-1.)<.30)]:
            cov=shrinkage(np.cov(shifts[choose].T))+np.diag(amount)
            for i,(a,b) in enumerate(windows):
                rates.append(dict(method=name,subset=key,i=a,j=b,s=dt[c+a]-99.99,u=dt[c+b]+99.99,rate=y0[i],error=np.sqrt(cov[i,i]),
                 higher=np.sum(shifts[choose,i]>=y0[i]),n=choose.sum(),mag=zp-2.5*np.log10(y0[i]) if y0[i]>0 else np.nan))
            for h in ['power','exponential','flare','broken','double','plus']:
                rec,v=p0.fit(y0[1:],cov[1:,1:],h)
                fits.append(dict(method=name,subset=key,**rec))
    r=pd.DataFrame(rates);same(r[['rate','error','higher','n']],load('curve.csv')[['rate','error','higher','n']],.0003,'Rates')
    m=pd.DataFrame(fits);same(m.chi,load('decays.csv').chi,.01,'Decline models')
    print(r[(r.method=='prf')&(r.subset=='all')][['i','j','rate','error','mag','higher']].round(3).to_string(index=False))
    print(m[(m.subset=='all')&(m.method=='prf')][['shape','chi','df','index_or_tau','sigma_second','third','fourth']].round(3).to_string(index=False))
    print('alpha range',m[m['shape']=='power'].index_or_tau.agg(['min','max']).to_list())
def timing_examples():
    p=pd.read_csv(out/'curve.csv')
    b=p[(p.method=='prf')&(p.subset=='all')]
    d=pd.read_csv(out/'decays.csv')
    fit=d[(d.method=='prf')&(d.subset=='all')&(d['shape']=='power')].iloc[0]
    first=b.iloc[0];second=b.iloc[1]
    s0=first.s+np.arange(100)*2.
    s1=second.s+np.arange(100)*2.
    def clipped(z):
        blocks=z.reshape(-1,10);s=np.sort(blocks,axis=1)
        return np.mean(s[:,1:9])
    def exposure(starts,peak,beta,alpha):
        # Integrals are continuous across the assumed peak and zero before t=0.
        left=starts;right=left+1.98
        l=np.clip(left,0.,peak);h=np.clip(right,0.,peak)
        rising=peak*(peak/300.)**(-alpha)*((h/peak)**(beta+1)-(l/peak)**(beta+1))/(beta+1)
        l=np.maximum(left,peak);h=np.maximum(right,peak)
        falling=300.*((h/300.)**(1.-alpha)-(l/300.)**(1.-alpha))/(1.-alpha)
        return (rising+falling)/1.98
    gamma=np.clip(np.minimum(s0+1.98,3.6)-np.maximum(s0,-5.8),0.,1.98)/1.98
    records=[]
    for alpha in [fit.index_or_tau,fit.index_or_tau-2*fit.sigma_second,fit.index_or_tau+2*fit.sigma_second,.96982979]:
        amp=second.rate/clipped(exposure(s1,63.,2.,alpha))
        for beta in [0.,1.,2.,3.,6.,20.]:
            def ratio(t):
                z=amp*exposure(s0,t,beta,alpha)
                return clipped(z)-first.rate
            if ratio(66.)>=0. or ratio(.1)<=0.:continue
            peak=brentq(ratio,.1,66.)
            vals=amp*exposure(s0,peak,beta,alpha)
            records.append(dict(alpha=alpha,beta=beta,peak=peak,peak_rate=amp*(peak/300.)**(-alpha),amp=amp,flash=0.,k0=clipped(vals),k1=second.rate))
        peak=63.;beta=2.
        z=amp*exposure(s0,peak,beta,alpha)
        if clipped(z)<first.rate:
            height=brentq(lambda h:clipped(z+h*gamma)-first.rate,0.,1.e5)
            records.append(dict(alpha=alpha,beta=beta,peak=peak,peak_rate=amp*(peak/300.)**(-alpha),amp=amp,flash=height,k0=clipped(z+height*gamma),k1=second.rate))
    q=pd.DataFrame(records);same(q[['peak','flash']],load('prompt.csv')[['peak','flash']],.001,'Prompt alternatives')
    print(q.head(8).round(3).to_string(index=False))
def inject(args,n=700):
    zz,f,good,dt,x,y,c,p,ops,linear=args
    original=pd.read_csv(out/'stacks.csv')
    groups=original[(original.method=='prf')&(original.i<=10)].copy()
    grid=controls(good,dt,c,-64,-1,0,34)
    sky=linear.sky.to_numpy()
    nearby=grid[abs(sky[grid]/sky[c]-1.)<.30]
    if len(nearby)<n:nearby=grid[np.argsort(abs(sky[grid]-sky[c]))[:n]]
    rng=np.random.default_rng(250118)
    choices=rng.choice(nearby,size=n,replace=False)
    samples=pd.read_csv(out/'stars.csv')
    anchors=samples[samples.ok&(samples.kind=='neighbors')&(samples.k==0)][['dx','dy']].to_numpy()
    response=photometry.Joint(g,x,y,r=3)
    truth=SkyCoord(zz.ra,zz.dec,unit='deg')
    xy=np.array([zz.ux,zz.uy])
    records=[]
    for j in np.r_[c,choices]:
        stamp=f[j-64:j+35].copy()
        if j!=c:
            for a in groups.itertuples():
                pred=np.maximum(a.signal*p,0.)[None,:]*158.4
                stamp[a.i+64:a.j+65]+=rng.poisson(pred,size=(a.j-a.i+1,len(p)))/158.4
        d,v=photometry.images(stamp[54:69])
        m=response.measure(d,v,near=xy)
        if j!=c:anchor=anchors[rng.choice(len(anchors),len(anchors),replace=True)].mean(0)
        else:anchor=anchors.mean(0)
        point=np.array([tx+m['ux'],ty+m['uy']])-anchor
        sky1=SkyCoord(*wcs.all_pix2world([point],0)[0],unit='deg')
        result=dict(frame=j,truth=j==c,dt=dt[j],error=sky1.separation(truth).arcsec,ux=m['ux'],uy=m['uy'])
        times=[];b=[];s=[]
        for a in groups.itertuples():
            lo,hi=a.lo+64,a.hi+65;i,k=a.i+64,a.j+65
            pre=stamp[lo:hi].mean(0);post=stamp[i:k].mean(0)
            e=(np.maximum(pre,0.)/158.4+.54)/(hi-lo)+(np.maximum(post,0.)/158.4+.54)/(k-i)
            fit=response.measure((post-pre)[None,:],e[None,:],channels=(0,))
            times.append((a.i+a.j)*100./3600.);b.append([fit['ux'],fit['uy']]);s.append([fit['ex'],fit['ey']])
            result[f'x{a.i}']=fit['ux'];result[f'y{a.i}']=fit['uy']
        for k,sym in enumerate(['x','y']):
            A=np.column_stack([np.ones(len(times)),times]);sigma=np.array(s)[:,k]
            mode=np.array(b)[:,k]
            m1=np.linalg.lstsq(A/sigma[:,None],mode/sigma,rcond=1.e-8)[0]
            result['m'+sym]=m1[1]*np.linalg.norm(wcs.pixel_scale_matrix[:,k])*3600.
        records.append(result)
        if len(records)%100==0:print('injected',len(records),flush=True)
    d=pd.DataFrame(records)
    saved=load('drift-injections.csv')
    same(d.frame,saved.frame,0,'Injection epochs')
    same(np.percentile(d.error.iloc[1:],95),np.percentile(saved.error.iloc[1:],95),.04,'Injected precision')
    summarize(d)
def summarize(d):
    a=d.iloc[0];u=d.iloc[1:]
    print('radial quantiles',np.percentile(u.error,[68,90,95,99]))
    print('motion vector ground',a.mx,a.my,'control abs y',np.mean(abs(u.my)>=abs(a.my)),'radial',np.mean(np.hypot(u.mx,u.my)>=np.hypot(a.mx,a.my)))
    print('velocity median',u[['mx','my']].median().to_numpy(),'std',u[['mx','my']].std().to_numpy())
    print('late y offset',a.y10-a.uy,'positive',np.mean(u.y10-u.uy>=a.y10-a.uy),'absolute',np.mean(abs(u.y10-u.uy)>=abs(a.y10-a.uy)))

def run(cube=None):
    args=setup(cube)
    forecast(*args)
    decline(*args)
    timing_examples()
    if cube is None:summarize(load('drift-injections.csv'))
    else:inject(args)
if __name__=='__main__':run()
