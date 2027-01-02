"""TIC 93316328. North, east, receding. Days, AU, solar masses, BTJD(TDB)."""
import os
for key in ('OMP','MKL','OPENBLAS','NUMEXPR'):
    os.environ[key+'_NUM_THREADS']='1'
import argparse,json,time,multiprocessing as mp
from pathlib import Path
import numpy as np
import pandas as pd
import rebound,emcee


TIC=93316328
T,P,phase=1683.6847926084888,.5157901204185723,.5
names='M_A M_B M_C beta_G P_out e_out i_out Omega_out omega_out T_peri dnode i_in P_in epoch_min secondary_min jitter_min sector_min AL_jitter_mas Pdot_d_per_cycle'.split()
def setup(path):
    global depth,de,groups,tg,y,pf,u,v,D,err,cycles,obs,errt,sec,sector
    g=pd.read_csv(Path(path)/'gaia_transits.csv')
    t=pd.read_csv(Path(path)/'eclipses.csv')
    assert len(g)==128 and len(t)==361 and g.transit_id.is_unique and t.halfcycle.is_unique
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
    s.dt=pin/8
    if not accurate:
        s.ri_whfast.corrector=5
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
    mids+=.5*p[18]*(cycles/2)**2
    return sky,mids,sep


def posterior(p,details=False):
    a,b,c,beta,po,e,io,node,w,tp,dn,ii,pin,dt,ds,j,h,l=p[:18]
    if not (.15<a<1.25 and .08<b<a and .015<c<3 and 0<=beta<1 and
            1<io<179 and abs(dn)<180 and 77<ii<103 and abs(dt)<100 and abs(ds)<90
            and 0<j<35 and 0<h<25 and 0<l<2 and 0<e<.85):return -np.inf
    # Uniform phase conditional on log-uniform period contributes another 1/P.
    if not (250<po<700 and abs(tp-1053)<po/2 and abs(pin-P)<.0004
            and 70<node<430 and 20<w<380):return -np.inf
    prior=((a-.74)/.18)**2+((b-.43)/.18)**2+(ds/5)**2
    prior+=(p[18]/1e-8)**2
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



def worker(path):
    global starts
    setup(path)
    starts=np.load(Path(path)/'starts.npy',allow_pickle=False)

def to_physical(w):
    x=w.copy()
    x[...,15:18]=np.abs(x[...,15:18])
    return x

def target(w):
    if not np.isfinite(w).all():return -np.inf
    return posterior(to_physical(w))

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
    tmp.write_bytes(json.dumps(plain(data),indent=2,allow_nan=False).encode())
    tmp.replace(file)

def save(file,**kw):
    tmp=file.with_suffix('.tmp')
    with tmp.open('wb') as f:np.savez(f,**kw)
    tmp.replace(file)

modes=2
def seed(mode):
    # Mirrored astrometric nodes.
    return starts[mode]

def run(args,pool,mode,signature):
    out=args.outputs
    file=out/f'checkpoint_{mode}.npz'
    np.random.seed(TIC+100+mode)
    nw=args.walkers
    sampler=emcee.EnsembleSampler(nw,len(names),target,pool=pool,
        moves=[(emcee.moves.DEMove(gamma0=.30),.65),(emcee.moves.StretchMove(a=1.7),.35)])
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
        state=seed(mode).copy()
        state[:,15:18]*=np.random.choice([-1,1],(nw,3))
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
        probs=np.concatenate([probs,sampler.get_log_prob(thin=args.thin)])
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
    root=Path(os.environ.get('JOB_DIR',Path(__file__).resolve().parents[1]))
    ap=argparse.ArgumentParser()
    ap.add_argument('--inputs',type=Path,default=root/'inputs')
    ap.add_argument('--outputs',type=Path)
    ap.add_argument('--smoke',action='store_true')
    ap.add_argument('--workers',type=int,default=int(os.environ.get('N_WORKERS',8)))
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
    signature=hashlib.sha256(Path(__file__).read_bytes()+(args.inputs/'starts.npy').read_bytes()+b''.join(f.read_bytes() for f in sorted(args.inputs.glob('*.csv')))).hexdigest()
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
    fig,axs=plt.subplots((len(names)+3)//2,2,figsize=(13,18),layout='constrained')
    for k,ax in enumerate(axs.flat):
        if k>=len(names+extra):ax.axis("off");continue
        for ch,color in zip(chains,['navy','darkorange','teal','crimson']):
            ax.plot(np.arange(1,len(ch)+1)*args.thin,ch[:,::4,k],alpha=.25,color=color,lw=.5)
        ax.set_title((names+extra)[k])
    fig.savefig(out/'traces.png',dpi=120)
    plt.close(fig)
if __name__=='__main__':main()

