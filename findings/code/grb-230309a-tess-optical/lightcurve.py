"""Replay post-trigger profiles and the single-integration timing demonstration.

The mean is integrated within every 199.98 s support interval. Exposure
zero is excluded from all afterglow and stellar decay fits. The covariance
comes from complete shifted control windows and a small shot-noise term.
The flare model is the empirical decay template in Davenport et al. (2014).
"""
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

def prompt_examples(phase,first,subsequent):
    # 10 consecutive groups of ten. The 1.98 s integrations have 2 s cycles.
    # Assume a fixed PSF and no stochastic ordering at each detector pixel.
    starts=phase-99.99+np.arange(100)*2.
    times=starts+.99
    def cosmic(v):
        k=np.zeros_like(v,dtype=bool)
        for i in range(0,100,10):
            j=np.argsort(v[i:i+10],kind='stable')
            k[i+j[1:-1]]=True
        return k,v[k].mean()
    gamma=(times>=-6.1)&(times<=62.8)
    tail=times>62.8
    # A smooth early power law turns on after the nominal prompt interval.
    # Set its next-cadence mean to the measured k=1 mean.
    def later(alpha):
        unit=(np.maximum(times,1.)/300.)**(-alpha)
        amp=subsequent/cosmic(((times+200.)/300.)**(-alpha))[1]
        return amp*tail*unit,amp*((times+200.)/300.)**(-alpha)
    index=brentq(lambda a:cosmic(later(a)[0])[1]-first,.01,6.)
    nonprompt,next1=later(index)
    # A distinct prompt flash followed by a constant low level until k=1.
    def flash(a):return a*gamma+subsequent*tail
    height=brentq(lambda a:cosmic(flash(a))[1]-first,0.,first*50.)
    prompt=flash(height);next2=np.full_like(prompt,subsequent)
    diag=[];detail=[]
    for name,frame0,frame1 in [('afterglow_only',nonprompt,next1),('flash_and_tail',prompt,next2)]:
        k0,v0=cosmic(frame0);k1,v1=cosmic(frame1)
        assert abs(v0-first)<1.e-6 and abs(v1-subsequent)<1.e-6
        diag.append(dict(example=name,index=index if name=='afterglow_only' else np.nan,
                prompt_rate=height if name!='afterglow_only' else 0.,n_kept=k0.sum(),k0=v0,k1=v1,
                fraction=frame0[k0&gamma].sum()/frame0[k0].sum(),true_mean=frame0.mean()))
        detail.append(pd.DataFrame(dict(example=name,start=starts,mid=times,inside_gamma=gamma,k0=frame0,k1=frame1,keep0=k0,keep1=k1)))
    return pd.DataFrame(diag),pd.concat(detail,ignore_index=True)

def sample(frame,left,right):
    keep=frame.k.between(left,right)&frame.valid
    m=frame[keep].index.to_numpy()
    v=frame.loc[m]
    phase=frame[frame.k==0].dt.iloc[0]
    return m[abs(v.dt.to_numpy()-phase-200.*v.k.to_numpy())<=3.]

def checks(frame,idx,ref,sig):
    # Identical relative frame indices and timing tolerances at all cut times.
    v=frame.valid.to_numpy();t=frame.dt.to_numpy();p=frame.psf.to_numpy();a=frame.area.to_numpy()
    pre=ref-idx;post=sig-idx;both=np.r_[pre,post]
    c=np.arange(-both.min(),len(v)-both.max());c=c[np.abs(c-idx)>2*max(abs(both).max(),200)]
    j=c[:,None]+both[None,:]
    ok=(v[j].all(1)&v[c])&(np.max(abs(t[j]-t[c,None]-200.*both[None,:]),1)<3.)
    c=c[ok]
    z=pd.DataFrame(dict(center=c,k=c-idx,dt=t[c]))
    for label,values in [('psf',p),('area',a)]:
        z[label]=values[c[:,None]+post[None,:]].mean(1)-values[c[:,None]+pre[None,:]].mean(1)
    return z

def model(times,shape,index):
    # Rate averaged over the on-chip integration interval. The estimator is
    # independent of a zeropoint. No inference is made within frame zero.
    times=np.asarray(times)
    u,v=times-99.99,times+99.99
    if np.any(u<=0):raise ValueError('forecast only applies after time zero')
    if shape=='power':
        if abs(index-1.)<1.e-6:return np.log(v/u)*300./(v-u)
        return ((v/300.)**(1.-index)-(u/300.)**(1.-index))*300./((1.-index)*(v-u))
    if shape=='exponential':
        return index/(v-u)*(np.exp((300.-u)/index)-np.exp((300.-v)/index))
    raise ValueError(shape)

def estimate(times,values,shape):
    n=len(values)
    def f(u,ret=False):
        y=model(times,shape,u)
        a=max(0.,(y@values)/(y@y));s=np.sum((values-y*a)**2)
        return (a,s) if ret else s
    lim=(.01,3.5) if shape=='power' else (50.,10000.)
    r=minimize_scalar(f,bounds=lim,method='bounded')
    assert r.success
    amp,s=f(r.x,ret=True)
    return dict(shape=shape,amplitude=amp,index=r.x,residual=s)
def validate_pixels():
    # The science operator is defined on 17x17 and the supplied trigger
    # sequence on a wider tile. Confirm projections where they overlap.
    data=sector();p=meta['main'];k,frames=frame_data()
    ops=load('operators.csv')
    x0=p['x0']-meta['x0'];y0=p['y0']-meta['y0']
    vals=frames[:,y0:y0+17,x0:x0+17].reshape(len(k),-1).astype(float)
    z=data.set_index('k').loc[k]
    for label in ['prf','quadratic','registered','aperture','gaussian','circle']:
        same(vals@ops[label],z[label],.0005,'Trigger-frame projection '+label)
    # Independent check on mean pixels and rates entering the follow-up.
    stacks=load('stack-pixels.csv')
    for j,table in stacks.groupby('k0'):
        v=table.iloc[0]
        pre=data[(data.valid==1)&data.k.between(v.ref0,v.ref1)]
        obs=data[(data.valid==1)&data.k.between(v.k0,v.k1)]
        for label in ['prf','quadratic','registered','aperture','gaussian','circle']:
            measured=obs[label].mean()-pre[label].mean()
            direct=(table.post.to_numpy()-table.pre.to_numpy())@ops[label].to_numpy()
            same(measured,direct,.0005,'Stack projection '+label)
    return data
def temporal_replay(data,verbose=True):
    center=meta['main']['trigger_index'];t=data.dt.to_numpy()
    check(data.k.iloc[center]==0,'Cadence registration')
    valid=data.valid.to_numpy()==1
    shifts=control_times(valid,t,center)
    pred=Predict(t[center:center+181])
    p=load('operators.csv')
    rates=load('rates.csv');comparison=load('model-tests.csv')
    fits=[];outputs=[]
    for method in ['prf','quadratic','registered','aperture']:
        a=data[method].to_numpy();w=p[method].to_numpy()
        y=means(a,np.array([center]))[0];u=means(a,shifts)
        nsignal=np.array([b-a0+1 for a0,b in windows])
        source=(w*w@np.maximum(p.profile,0.))*np.maximum(y,0.)/(158.4*nsignal)
        sky=data.sky.to_numpy()
        for key,q in [('all',np.ones(len(shifts),bool)),('near',abs(sky[shifts]/sky[center]-1.)<.30)]:
            C=shrinkage(np.cov(u[q].T))+np.diag(source)
            saved=rates[(rates.method==method)&(rates.calibration==key)]
            same(y,saved.rate,.00005,'Fixed light curve')
            same(np.sqrt(np.diag(C)),saved.scatter,.00005,'Shift scatter')
            for name in ['power','exponential','flare','broken','double','plus']:
                record,pars=pred.fit(y[1:],C[1:,1:],name)
                record.update(method=method,calibration=key)
                stored=comparison[(comparison.method==method)&(comparison.calibration==key)&(comparison['shape']==name)].iloc[0]
                same(record['chi'],stored.chi,.005,'Post-trigger model fit '+name)
                fits.append(record)
            if key=='all':
                for j,(lo,hi) in enumerate(windows):
                    outputs.append(dict(method=method,kstart=lo,kstop=hi,rate=y[j],scatter=np.sqrt(C[j,j]),dt=saved.dt.iloc[j]))
                if method=='prf':
                    diagnostic,examples=prompt_examples(t[center],y[0],y[1])
                    same(diagnostic.fraction,load('examples.csv').fraction,.00005,'Optical timing histories')
                    if verbose:
                        print(f'Initial and next 200 s rates {y[0]:.2f} and {y[1]:.2f} e/s, {len(shifts)} full-window shifts')
                        print('Example retained prompt fractions',diagnostic.fraction.round(4).to_list())
    results=pd.DataFrame(fits)
    if verbose:
        q=results[results['shape']=='power'];v=q.iloc[0]
        print(f'Power law index {v.index_or_tau:.3f} +/- {v.sigma_second:.3f}, range {q.index_or_tau.min():.3f} to {q.index_or_tau.max():.3f}')
    return pd.DataFrame(outputs),results
def late_replay(data):
    center=meta['main']['trigger_index']
    x=data.rename(columns={'gaussian':'psf','circle':'area'}).copy()
    x['valid']=x.valid.astype(bool)
    saved=load('predictions.csv')
    early=sample(x,1,6);zero=sample(x,-12,-1)
    for method in ['psf','area']:
        values=x[method].to_numpy()
        fitted=[estimate(x.dt.to_numpy()[early],values[early]-values[zero].mean(),k) for k in ['power','exponential']]
        for key,a,b,c,d in [('holdout1',-48,-13,10,45),('holdout2',-183,-49,46,180),('holdout3',-486,-184,181,487)]:
            ref=sample(x,a,b);signal=sample(x,c,d)
            offset=values[signal].mean()-values[ref].mean()
            checkrow=saved[(saved.window==key)&(saved.method==method)].iloc[0]
            same(offset,checkrow.signal,.00004,'Late stack rate')
            for fit in fitted:
                expected=fit['amplitude']*model(x.dt.to_numpy()[signal],fit['shape'],fit['index']).mean()
                same(expected,checkrow[fit['shape']],.00004,'Late stack forecast')
            if method=='psf':
                control=checks(x,center,ref,signal)
                bigger=(control.psf>=offset).sum()
                same(mad(control.psf),checkrow.scatter,.00005,'Late control distribution')
                print(f'Gaussian k={c}..{d} rate {offset:.3f} e/s, {bigger}/{len(control)} higher overlapping shifts')
def run():
    data=validate_pixels()
    temporal_replay(data)
    late_replay(data)
if __name__=='__main__':run()
