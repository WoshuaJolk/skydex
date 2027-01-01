"""TIC 165793290. North, east, receding. Days, AU, solar masses, BTJD(TDB)."""
import os
for key in ('OMP','MKL','OPENBLAS','NUMEXPR'):
    os.environ[key+'_NUM_THREADS']='1'
import argparse,json,time,multiprocessing as mp
from pathlib import Path
import numpy as np
import pandas as pd
import rebound,emcee


TIC=165793290
T,P,phase=1713.875,2.410263522081717,.5
names='M_A M_B M_C beta_G P_out e_out i_out Omega_out omega_out T_peri dnode i_in P_in epoch_min secondary_min jitter_min sector_min AL_jitter_mas'.split()
center=np.array([.74,.43,.65,.106,3647.703,.5950555,95.1965,-28.12943,128.67445,1525.11734,0.,88.,P-.017035/1440,-2.445,.128,.15,.3,.23])
scales=np.array([.008,.006,.008,.004,8.,.001,.15,.15,.15,.4,2.,.3,3e-7,.15,.1,.03,.08,.015])
def setup(path):
    global depth,de,groups,tg,y,pf,u,v,D,err,cycles,obs,errt,sec,sector
    g=pd.read_csv(Path(path)/'gaia_transits.csv')
    t=pd.read_csv(Path(path)/'eclipses.csv')
    assert len(g)==79 and len(t)==162 and g.transit_id.is_unique and t.halfcycle.is_unique
    assert np.isfinite(g).all().all() and np.isfinite(t).all().all()
    assert (t.secondary==t.halfcycle%2).all() and (t.t_err_d>0).all()
    tg,y,pf,ang,err=g[['btjd','y','pf','psi_deg','err']].values.T
    u,v=np.sin(np.radians(ang)),np.cos(np.radians(ang))
    yr=(tg-936.875)/365.25
    D=np.c_[u,v,u*yr,v*yr]
    cycles,obs,errt,sec=t[['halfcycle','t_mid_btjd','t_err_d','secondary']].values.T
    depth,de=t.depth.values,t.depth_err.values
    groups=t.sector.values
    sector=np.unique(t.sector,return_inverse=True)[1]
    errt=errt*1440

def derived(p):
    a,b,c,alpha,po,e,io,node,w,tp,dn,ii=p[:12]
    axis=((a+b+c)*(po/365.2568983)**2)**(1/3)
    beta=alpha
    i,j,h=np.radians([io,ii,dn])
    mutual=np.degrees(np.arccos(np.clip(np.cos(i)*np.cos(j)+np.sin(i)*np.sin(j)*np.cos(h),-1,1)))
    return beta,mutual,axis


def inner(p):
    # Infer e cos(w) from the edge-on secondary phase, then solve actual minima dynamically.
    h=0.
    target=np.pi*(.5-phase-p[14]/(1440*p[12]))
    x=target/2
    for _ in range(3):
        r=np.sqrt(1-x*x)
        x-=(np.arcsin(x)+x*r-target)/(2*r)
    k=x*np.sqrt(1-h*h)
    return np.hypot(k,h),np.arctan2(h,k)

def orbit(p,accurate=False):
    a,b,c,alpha,po,e,io,node,w,tp,dn,ii,pin,dt=p[:14]
    beta=derived(p)[0]
    epoch=T+dt/1440
    s=rebound.Simulation()
    s.units=('day','AU','Msun')
    s.integrator='ias15' if accurate else 'whfast'
    s.dt=pin/12
    if not accurate:
        s.ri_whfast.corrector=11
        s.ri_whfast.safe_mode=0
    s.add(m=a)
    ei,wi=inner(p)
    s.add(m=b,e=ei,omega=wi,P=pin,inc=np.radians(ii),Omega=np.radians(node+dn),f=-np.pi/2-wi)
    s.add(m=c,P=po,e=e,inc=np.radians(io),Omega=np.radians(node),omega=np.radians(w),M=2*np.pi*(epoch-tp)/po)
    s.move_to_com()
    r=s.copy()
    A,B,C=r.particles
    fb=(1-beta)*b**4/(a**4+b**4)
    fa=1-beta-fb
    sky=np.empty(len(tg))
    for k in range(len(tg)-1,-1,-1):
        r.integrate(tg[k]-epoch)
        r.synchronize()
        sky[k]=v[k]*(fa*A.x+fb*B.x+beta*C.x)+u[k]*(fa*A.y+fb*B.y+beta*C.y)
    A,B=s.particles[0],s.particles[1]
    mids=np.empty(len(obs))
    sep=np.empty_like(mids)
    for k,n in enumerate(cycles):
        t=guess=(n//2+sec[k]*phase)*pin
        for _ in range(6):
            s.integrate(t)
            s.synchronize()
            x,y0=B.x-A.x,B.y-A.y
            vx,vy=B.vx-A.vx,B.vy-A.vy
            step=(x*vx+y0*vy)/(vx*vx+vy*vy)
            if abs(step)<1e-8:break
            t-=step
        if abs(step)>1e-6 or abs(t-guess)>.06*pin:raise ValueError
        sep[k]=np.hypot(x,y0)/.00465047
        if sep[k]>1.2*(a+b):raise ValueError
        mids[k]=epoch+t+(a*A.z+b*B.z)/(a+b)*499.004784/86400
    return sky,mids,sep


def posterior(p,details=False):
    a,b,c,beta,po,e,io,node,w,tp,dn,ii,pin,dt,ds,j,h,l=p[:18]
    if not (.15<a<1.25 and .08<b<a and .015<c<1.6 and 0<=beta<1 and
            1<io<179 and abs(dn)<180 and 77<ii<103 and abs(dt)<100 and abs(ds)<90
            and 0<j<35 and 0<h<25 and 0<l<2 and 0<e<.82):return -np.inf
    # Uniform phase conditional on log-uniform period contributes another 1/P.
    if not (700<po<15000 and abs(tp-1525.11734)<po/2 and abs(pin-P)<.0004
            and -118<node<242 and 38<w<398):return -np.inf
    prior=((a-.74)/.18)**2+((b-.43)/.18)**2+(ds/5)**2
    _,mut,axis=derived(p)
    if axis*(1-e)<5*((a+b)*(pin/365.2568983)**2)**(1/3):return -np.inf
    light=c**4/(a**4+b**4+c**4)
    prior+=((beta-light)/.16)**2+(j/2)**2+(h/2)**2+(l/.18)**2
    try:sky,mids,sep=orbit(p)
    except (ValueError,rebound.Escape):return -np.inf
    # Flat linear prior on offsets, proper motions, parallax. Orbit in AU.
    X=np.column_stack((D,pf+sky))
    var=err**2+l*l
    W=X.T/var
    normal=W@X
    coeff=np.linalg.solve(normal,W@y)
    al=y-X@coeff
    chi=al@(al/var)
    gaia=chi+np.log(var).sum()+np.linalg.slogdet(normal)[1]
    # One integrated Gaussian common shift per sector.
    res=(obs-mids)*1440
    wt=1/(errt**2+j*j)
    z=1+h*h*np.bincount(sector,weights=wt)
    q=wt@res**2-h*h*np.sum(np.bincount(sector,weights=wt*res)**2/z)
    timing=q+np.log(z).sum()-np.log(wt).sum()
    value=-.5*(prior+gaia+timing)-2*np.log(po)+np.log(np.sin(np.radians(io))*np.sin(np.radians(ii)))

    if details:return dict(logp=value,parallax=coeff[-1],chi_AL=chi,rms_AL=np.std(al),chi_T=q,beta_G=beta,mutual=mut)
    return value if np.isfinite(value) else -np.inf


# Sampler coordinates only. The posterior density over physical parameters is unchanged.
# P_in, epoch and M_C are replaced by the mean eclipse period, mean eclipse epoch and log
# light-time curvature they imply. The rest get polynomial shears fitted to earlier Mode 0 draws.
# Shears have unit Jacobian, M_C contributes log_jacobian. The three jitters are mirrored at zero.
order=[4,0,1,3,6,10,11,9,8,5,7,2]
GAMMA,MIX=.14,.7

def worker(path):
    global starts,mp_,tt,nbar,basis,proj,wts,grid,integral,gmm,polys
    setup(path)
    starts=np.load(Path(path)/'starts.npy',allow_pickle=False)
    with np.load(Path(path)/'proposal.npz',allow_pickle=False) as f:mp_={k:f[k] for k in f.files}
    polys={v:mp_['poly'][v,:mp_['npoly'][v]] for v in order[1:]}
    n=cycles//2+sec*.5
    tt=T+n*P
    nbar=n.mean()
    wts=1/(errt**2+.02**2)
    basis=np.c_[np.ones(len(n)),(n-nbar)/1000]
    proj=np.linalg.solve(basis.T@(wts[:,None]*basis),basis.T*wts)
    # Time integral from the reference eclipse, projected on a linear ephemeris.
    N=241
    grid=np.linspace(tt.min(),tt.max(),N)
    h=grid[1]-grid[0]
    j=np.clip(np.searchsorted(grid,tt)-1,0,N-2)
    fr=(tt-grid[j])/h
    interp=np.zeros((len(tt),N))
    interp[np.arange(len(tt)),j]=1-fr
    interp[np.arange(len(tt)),j+1]+=fr
    cum=np.tril(np.ones((N,N)))
    cum[:,0]*=.5
    cum-=.5*np.eye(N)
    cum[0]=0
    cum*=h/1000
    q=(T-grid[0])/h
    k=int(q)
    integral=(proj@interp@(cum-(1-q+k)*cum[k]-(q-k)*cum[k+1])).T

def kepler(M,e):
    E=M+e*np.sin(M)
    for _ in range(12):E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    return E

def light_time(po,e,io,w,tp):
    e=e[...,None]
    w=np.radians(w)[...,None]
    E=kepler(2*np.pi*(tt-tp[...,None])/po[...,None],e)
    y=-((np.cos(E)-e)*np.sin(w)+np.sqrt(1-e*e)*np.sin(E)*np.cos(w))
    y=y*((po/365.2568983)**(2/3)*np.sin(np.radians(io))*499.004784/60)[...,None]
    line=y@proj.T
    d=y-line@basis.T
    return line,np.sqrt((d*d)@wts/wts.sum())

def dynamic(a,b,c,po,e,io,w,tp,dn,ii):
    # Regression features for the tidal change of the mean eclipse ephemeris.
    M=a+b+c
    i,j,h=np.radians([io,ii,dn])
    ci,si,cj,sj,ch,sh=np.cos(i),np.sin(i),np.cos(j),np.sin(j),np.cos(h),np.sin(h)
    cm=ci*cj+si*sj*ch
    def direction(t,e,w,ci,si):
        E=kepler(t,e)
        u=2*np.arctan2(np.sqrt(1+e)*np.sin(E/2),np.sqrt(1-e)*np.cos(E/2))+w
        return np.cos(u),np.sin(u)*ci,np.sin(u)*si,1-e*np.cos(E)
    s=c/M/po**2*9e6
    X,Y,Z,q=direction(2*np.pi*(T-tp)/po,e,np.radians(w),ci,si)
    rn=X*sj*sh-Y*sj*ch+Z*cj
    S=s*(1-e*e)**-1.5
    K=s/q**3
    F0=np.stack([np.ones_like(S),S,S*cm**2,K,K*rn**2,K*Z**2,S*cm*si*sh*cj/sj,S*cm*si*ch/sj*cj,S*cm*ci*cj,S*cm*cm*cj*cj,S*cm*ci/sj**2],-1)
    ex=np.stack([np.ones_like(e),e-.55,po/3000-1,b/a-.55,tp/20-77.5,(w-137)/5],-1)
    first=(F0[...,:,None]*ex[...,None,:5]).reshape(*e.shape,-1)
    ci,si,cj,sj,ch,sh=[g[...,None] for g in (ci,si,cj,sj,ch,sh)]
    X,Y,Z,q=direction(2*np.pi*(grid-tp[...,None])/po[...,None],e[...,None],np.radians(w)[...,None],ci,si)
    s=s[...,None]/q**3
    rn=X*sj*sh-Y*sj*ch+Z*cj
    rN=X*ch+Y*sh
    rm=-X*cj*sh+Y*cj*ch+Z*sj
    Q=np.stack([g@integral for g in (s,s*rn*rn,s*rN*rN,s*rn*rm*cj/sj,s*rn*rN*cj/sj,s*rN*rm)],-1)
    Q=Q.reshape(*e.shape,-1)
    return np.concatenate([first,(Q[...,:,None]*ex[...,None,:]).reshape(*e.shape,-1)],-1)

def ephemeris(x):
    a,b,c,_,po,e,io,_,w,tp,dn,ii=np.moveaxis(x[...,:12],-1,0)
    line,rms=light_time(po,e,io,w,tp)
    A=c*(a+b+c)**(-2/3)
    return A[...,None]*line+dynamic(a,b,c,po,e,io,w,tp,dn,ii)@mp_['dyn'],A*rms

def features(z,k):
    prev=order[:min(k,8)]
    A=[np.ones(z.shape[:-1])]+[z[...,i] for i in prev]
    A+=[z[...,i]*z[...,j] for n,i in enumerate(prev) for j in prev[n:]]+[z[...,4]**3]
    return np.stack(A,-1)

def to_sampler(x):
    y=x.copy()
    line,rms=ephemeris(x)
    dp=(x[...,12]-P)*1440
    y[...,2]=np.log(rms)
    y[...,12]=1000*dp+line[...,1]
    y[...,13]=x[...,13]+nbar*dp+line[...,0]
    z=(y-mp_['mu'])/mp_['sd']
    w=z.copy()
    for k,v in enumerate(order[1:],1):w[...,v]=z[...,v]-features(z,k)@polys[v]
    w[...,15:]=x[...,15:]/mp_['sd'][15:]
    return w

def to_physical(w):
    z=w.copy()
    for k,v in enumerate(order[1:],1):z[...,v]=w[...,v]+features(z,k)@polys[v]
    x=z*mp_['sd']+mp_['mu']
    x[...,15:]=np.abs(w[...,15:]*mp_['sd'][15:])
    pair=x[...,0]+x[...,1]
    _,rms=light_time(*[x[...,k] for k in (4,5,6,8,9)])
    A=np.exp(x[...,2])/rms
    m=A*pair**(2/3)
    for _ in range(40):m=np.abs(m-(m*(pair+m)**(-2/3)-A)/((pair+m)**(-2/3)*(1-2*m/(3*(pair+m)))))
    x[...,2]=np.where(np.abs(m*(pair+m)**(-2/3)/A-1)<1e-10,m,np.nan)
    line,_=ephemeris(x)
    dp=(x[...,12]-line[...,1])/1000
    x[...,13]=x[...,13]-nbar*dp-line[...,0]
    x[...,12]=P+dp/1440
    return x

def log_jacobian(x):
    m=x[...,2]
    return -np.log(1/m-2/(3*(x[...,0]+x[...,1]+m)))

def target(w):
    with np.errstate(all='ignore'):x=to_physical(w)
    if not np.isfinite(x).all():return -np.inf
    value=posterior(x)
    return value+log_jacobian(x) if np.isfinite(value) else -np.inf

def mixture(w):
    z=w/mp_['scale']
    out=[]
    for pi,mu,L in zip(mp_['weight'],mp_['mean'],mp_['chol']):
        d=np.linalg.solve(L,(z-mu).T)
        out.append(np.log(pi)-np.log(np.diag(L)).sum()-.5*(d*d).sum(axis=0))
    return np.logaddexp.reduce(out,axis=0)

def independent(w,rng):
    # Fixed Gaussian mixture, so ordinary Metropolis-Hastings with ratio q(old)/q(new).
    k=rng.choice(len(mp_['weight']),size=len(w),p=mp_['weight'])
    new=(mp_['mean'][k]+np.einsum('nij,nj->ni',mp_['chol'][k],rng.randn(*w.shape)))*mp_['scale']
    return new,mixture(w)-mixture(new)


extra=['e_in','mutual_deg']
def summarize(chain,lp,accept,thin):
    tail=chain[len(chain)//3:]
    post=lp[len(chain)//3:]
    best=np.unravel_index(post.argmax(),post.shape)
    n=len(tail)//2
    split=np.concatenate([tail[:n],tail[-n:]],axis=1)
    within=split.var(axis=0,ddof=1).mean(axis=0)
    rh=np.sqrt((n-1)/n+split.mean(axis=0).var(axis=0,ddof=1)/np.maximum(within,1e-30))
    tau=None
    if len(tail)>=32 and np.min(within)>0:
        with np.errstate(invalid='ignore',divide='ignore'):
            raw=emcee.autocorr.integrated_time(tail,tol=0,quiet=True)
        if np.isfinite(raw).all() and min(raw)>0:tau=raw
    labels=names+extra
    def mapping(x):return dict(zip(labels,x.tolist()))
    result=dict(acceptance=float(accept),split_rhat=mapping(rh),tau_steps=None if tau is None else mapping(tau*thin),
                converged=bool(tau is not None and len(tail)>50*float(max(tau)) and float(max(rh))<1.05),
                MAP=mapping(tail[best]),MAP_logp=float(post[best]),MAP_fit=posterior(tail[best][:len(names)],True),
                quantiles={str(q):mapping(np.percentile(tail,q,axis=(0,1))) for q in [2.5,16,50,84,97.5]},
                retrograde_fraction=float((tail[:,:,-1]>90).mean()))
    return result

def plain(x):
    # json cannot serialize numpy scalars, numpy.bool included
    if isinstance(x,dict):return {str(k):plain(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)):return [plain(v) for v in x]
    if isinstance(x,np.ndarray):return plain(x.tolist())
    if isinstance(x,np.bool_):return bool(x)
    if isinstance(x,np.integer):return int(x)
    if isinstance(x,np.floating):return float(x)
    return x

def write_json(file,data):
    tmp=file.with_suffix('.tmp')
    tmp.write_text(json.dumps(plain(data),indent=2,allow_nan=False))
    tmp.replace(file)

def save(file,**kw):
    tmp=file.with_suffix('.tmp')
    with tmp.open('wb') as f:np.savez(f,**kw)
    tmp.replace(file)

modes=2
def seed(mode):
    # Disjoint short/long outer-period halves of the high-density Mode 0 ridge.
    return starts[mode]

def run(args,pool,mode,signature):
    out=args.outputs
    file=out/f'checkpoint_{mode}.npz'
    np.random.seed(TIC+100+mode)
    nw=args.walkers
    sampler=emcee.EnsembleSampler(nw,len(names),target,pool=pool,
        moves=[(emcee.moves.DEMove(gamma0=GAMMA),MIX),(emcee.moves.MHMove(independent),1-MIX)])
    done=0
    hits=0
    hist=np.empty((0,nw,len(names)))
    probs=np.empty((0,nw))
    if file.exists():
        with np.load(file,allow_pickle=False) as f:
            assert str(f['signature'])==signature and int(f['thin'])==args.thin and f['chain'].shape[1]==nw
            done=int(f['done'])
            hist,probs,hits=f['chain'],f['lp'],int(f['hits'])
            state=emcee.State(f['state'],log_prob=f['state_lp'],random_state=('MT19937',f['keys'],int(f['pos']),int(f['has']),float(f['cached'])))
        print('Resuming',mode,done,flush=True)
    else:
        state=to_sampler(seed(mode))
        state[:,15:]*=np.random.choice([-1,1],(nw,3))
        assert np.isfinite(pool.map(target,state)).all()
    elapsed=0
    start=done
    while done<args.steps:
        block=min(args.steps-done,max(1,50//args.thin)*args.thin)
        tick=time.perf_counter()
        state=sampler.run_mcmc(state,block)
        elapsed+=time.perf_counter()-tick
        done+=block
        hits+=round(sampler.acceptance_fraction.sum()*block)
        block=to_physical(sampler.get_chain(thin=args.thin))
        hist=np.concatenate([hist,block])
        probs=np.concatenate([probs,sampler.get_log_prob(thin=args.thin)-log_jacobian(block)])
        sampler.reset()
        _,keys,pos,has,cached=state.random_state
        save(file,signature=signature,thin=args.thin,done=done,hits=hits,keys=keys,pos=pos,has=has,cached=cached,chain=hist,lp=probs,state=state.coords,state_lp=state.log_prob)
        write_json(out/'progress.json',dict(step=done+mode*args.steps,total=modes*args.steps))
        print(f'node {mode} step {done} acceptance {hits/(nw*done):.3f} seconds/step {elapsed/(done-start):.4f}',flush=True)
    assert np.isfinite(hist).all() and np.isfinite(probs).all() and hits>0
    a,b,c,alpha,po,e,io,node,w,tp,dn,ii=hist.transpose(2,0,1)[:12]
    ein=inner(hist.transpose(2,0,1))[0]
    i,j,h=np.radians([io,ii,dn])
    mutual=np.degrees(np.arccos(np.cos(i)*np.cos(j)+np.sin(i)*np.sin(j)*np.cos(h)))
    full=np.dstack([hist,ein,mutual])
    stats=summarize(full,probs,hits/(nw*done),args.thin)
    stats['seconds_per_step']=elapsed/(done-start) if done>start else None
    return full,probs,stats

def main():
    import hashlib
    root=Path(os.environ.get('TRIPLE_JOB_DIR',Path(__file__).resolve().parents[1]))
    ap=argparse.ArgumentParser()
    ap.add_argument('--inputs',type=Path,default=root/'inputs')
    ap.add_argument('--outputs',type=Path)
    ap.add_argument('--smoke',action='store_true')
    ap.add_argument('--workers',type=int,default=int(os.environ.get('TRIPLE_WORKERS',8)))
    ap.add_argument('--steps',type=int)
    ap.add_argument('--walkers',type=int,default=48)
    ap.add_argument('--thin',type=int)
    args=ap.parse_args()
    args.steps=args.steps or (12 if args.smoke else 10000)
    args.thin=args.thin or (1 if args.smoke else 5)
    args.outputs=args.outputs or root/('smoke' if args.smoke else 'outputs')
    out=args.outputs
    out.mkdir(exist_ok=True,parents=True)
    assert args.walkers>=2*len(names) and args.steps%args.thin==0 and args.steps>=6*args.thin
    worker(args.inputs)
    assert starts.shape==(modes,args.walkers,len(names))
    signature=hashlib.sha256(Path(__file__).read_bytes()+(args.inputs/'starts.npy').read_bytes()+(args.inputs/'proposal.npz').read_bytes()+b''.join(f.read_bytes() for f in sorted(args.inputs.glob('*.csv')))).hexdigest()
    diag=dict(smoke=args.smoke,walkers=args.walkers,steps_per_node=args.steps,thin=args.thin,workers=args.workers,modes={})

    if args.smoke:
        for mode in range(modes):
            p=seed(mode)[0]
            wh,m,sep=orbit(p)
            ia,ref,sref=orbit(p,True)
            diff=float(max(abs(m-ref))*86400)
            al=float(max(abs(wh-ia))*abs(posterior(p,True)['parallax']))
            check=dict(max_timing_s=diff,max_AL_mas=al,max_sep_Rsun=float(max(abs(sep-sref))),**posterior(p,True))
            assert diff<1 and al<.001 and np.isfinite(check['logp'])
            print(check,flush=True)
            diag[f'check_{mode}']=check
    chains=[];logs=[]
    with mp.Pool(args.workers,initializer=worker,initargs=(args.inputs,)) as pool:
        for mode in range(modes):
            ch,lp,stats=run(args,pool,mode,signature)
            diag['modes'][str(mode)]=stats
            chains.append(ch);logs.append(lp)
    # Treat each independent ensemble as a chain of walker means.
    tail=np.array(chains)[:,len(chains[0])//3:].mean(axis=2)
    n=tail.shape[1]
    W=tail.var(axis=1,ddof=1).mean(axis=0)
    rh=np.sqrt((n-1)/n+tail.mean(axis=1).var(axis=0,ddof=1)/np.maximum(W,1e-30))
    diag['cross_ensemble_rhat']=dict(zip(names+extra,rh.tolist()))
    diag['converged']=bool(not args.smoke and float(max(rh))<1.05 and all(m['converged'] for m in diag['modes'].values()))
    write_json(out/'diagnostics.json',diag)
    save(out/'chain.npz',chain=chains,logp=logs,names=names+extra,thin=args.thin)
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig,axs=plt.subplots(len(names)//2+1,2,figsize=(13,18),layout='constrained')
    for k,ax in enumerate(axs.flat):
        for ch,color in zip(chains,['navy','darkorange','teal','crimson']):
            ax.plot(np.arange(1,len(ch)+1)*args.thin,ch[:,::4,k],alpha=.25,color=color,lw=.5)
        ax.set_title((names+extra)[k])
    fig.savefig(out/'traces.png',dpi=120)
    plt.close(fig)
if __name__=='__main__':main()

