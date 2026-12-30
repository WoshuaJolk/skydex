"""TIC 397353657. North, east, receding. Days, AU, solar masses, BTJD(TDB)."""
import os
for key in ('OMP','MKL','OPENBLAS','NUMEXPR'):
    os.environ[key+'_NUM_THREADS']='1'
import argparse,json,time,multiprocessing as mp
from pathlib import Path
import numpy as np
import pandas as pd
import rebound,emcee


TIC=397353657
T,P,phase=(2474.73,2.76407272,.5)
names='M_A M_B M_C beta_G P_out e_out i_out Omega_out omega_out T_peri dnode i_in P_in epoch_min secondary_min jitter_min sector_min AL_jitter_mas'.split()
center=np.array([.35,.32,.85,.96,3688.,.301,50.9,87.48,20.03,659.64,0.,87.,2.7640494,-8.24,.27,.6,.8,.065])
scales=np.array([.012,.012,.025,.003,15.,.002,.25,.3,.45,2.,45.,.6,2.e-6,.9,.5,.25,.3,.02])
def setup(path):
    global groups,tg,y,pf,u,v,D,err,cycles,obs,errt,sec,sector
    g=pd.read_csv(Path(path)/'gaia_transits.csv')
    t=pd.read_csv(Path(path)/'eclipses.csv')
    assert len(g)==67 and g.transit_id.is_unique and t.halfcycle.is_unique
    assert np.isfinite(g).all().all() and np.isfinite(t).all().all()
    assert (t.secondary==t.halfcycle%2).all() and (t.t_err_d>0).all()
    tg,y,pf,ang,err=g[['btjd','y','pf','psi_deg','err']].values.T
    u,v=np.sin(np.radians(ang)),np.cos(np.radians(ang))
    yr=(tg-936.875)/365.25
    D=np.c_[u,v,u*yr,v*yr]
    cycles,obs,errt,sec=t[['halfcycle','t_mid_btjd','t_err_d','secondary']].values.T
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
    if not (2400<po<5500 and 100<tp<1250 and abs(pin-P)<.00025 and
                (-2<node<358 and -70<w<290)):return -np.inf
    prior=((c-.85)/.15)**2+((a-b)/.13)**2+(ds/5)**2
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
    value=-.5*(prior+gaia+timing)-np.log(po)+np.log(np.sin(np.radians(io))*np.sin(np.radians(ii)))
    if details:return dict(logp=value,parallax=coeff[-1],chi_AL=chi,rms_AL=np.std(al),chi_T=q,beta_G=beta,mutual=mut)
    return value if np.isfinite(value) else -np.inf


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
                converged=bool(tau is not None and len(tail)>50*max(tau) and max(rh)<1.05),
                MAP=mapping(tail[best]),MAP_logp=float(post[best]),MAP_fit=posterior(tail[best][:len(names)],True),
                quantiles={str(q):mapping(np.percentile(tail,q,axis=(0,1))) for q in [2.5,16,50,84,97.5]},
                retrograde_fraction=float((tail[:,:,-1]>90).mean()))
    return result

def write_json(file,data):
    tmp=file.with_suffix('.tmp')
    tmp.write_text(json.dumps(data,indent=2,allow_nan=False),encoding='utf8',newline='\n')
    tmp.replace(file)

def save(file,**kw):
    tmp=file.with_suffix('.tmp')
    with tmp.open('wb') as f:np.savez(f,**kw)
    tmp.replace(file)

modes=2
def seed(mode):
    p,width=center.copy(),scales.copy()
    if mode%2:
        p[[7,8]]+=180
        p[10]=155
        p[12:17]=[2.764099,9.,1.6,3.,3.]
    return p,width

def leverage():
    # External Gaia-only template, no full-data timing parameters carried into folds.
    e=.301152849
    M=2*np.pi*(T+cycles*P/2-659.6358)/3688.349
    E=M.copy()
    for _ in range(24):E=M+e*np.sin(E)
    w=np.deg2rad(20.0297)
    z=(np.cos(E)-e)*np.sin(w)+np.sqrt(1-e*e)*np.sin(E)*np.cos(w)
    X=np.c_[np.ones(len(obs)),cycles,sec,z]
    y=(obs-T-cycles*P/2)*1440
    folds={}
    for g in np.unique(groups):
        k=groups!=g
        row=dict(n_test=int(sum(~k)))
        for n,label in [(3,'linear'),(4,'delay')]:
            A=X[:,:n]/errt[:,None]
            coef=np.linalg.lstsq(A[k],(y/errt)[k],rcond=None)[0]
            res=y-X[:,:n]@coef
            row[label+'_train_chi2']=float(np.sum((res[k]/errt[k])**2))
            row[label+'_test_rms_min']=float(np.sqrt(np.mean(res[~k]**2)))
            if n==4:row['scale_min']=float(coef[-1])
        row['delta_chi2_train']=row['linear_train_chi2']-row['delay_train_chi2']
        folds[str(g)]=row
    return folds

def run(args,pool,mode,signature):
    out=args.outputs
    file=out/f'checkpoint_{mode}.npz'
    base,width=seed(mode)
    rng=np.random.default_rng(TIC+mode)
    np.random.seed(TIC+mode)
    nw=args.walkers
    sampler=emcee.EnsembleSampler(nw,len(names),posterior,pool=pool,
        moves=[(emcee.moves.DEMove(gamma0=.23),.65),(emcee.moves.StretchMove(a=1.45),.35)])
    done=0
    hits=0
    hist=np.empty((0,nw,len(names)))
    probs=np.empty((0,nw))
    if file.exists():
        with np.load(file,allow_pickle=False) as f:
            assert str(f['signature'])==signature and int(f['thin'])==args.thin and f['chain'].shape[1]==nw
            done=int(f['done'])
            hist,probs,hits=f['chain'],f['lp'],int(f['hits'])
            state=emcee.State(hist[-1],log_prob=probs[-1],random_state=('MT19937',f['keys'],int(f['pos']),int(f['has']),float(f['cached'])))
        print('Resuming',mode,done,flush=True)
    else:
        init=[]
        while len(init)<nw:
            batch=base+width*rng.normal(size=(nw-len(init),len(base)))
            batch[:,10]=rng.uniform(-179,179,len(batch))
            vals=pool.map(posterior,batch)
            init.extend(x for x,l in zip(batch,vals) if np.isfinite(l))
        state=np.array(init)
    elapsed=0
    start=done
    while done<args.steps:
        block=min(args.steps-done,max(1,50//args.thin)*args.thin)
        tick=time.perf_counter()
        state=sampler.run_mcmc(state,block)
        elapsed+=time.perf_counter()-tick
        done+=block
        hits+=round(sampler.acceptance_fraction.sum()*block)
        hist=np.concatenate([hist,sampler.get_chain(thin=args.thin)])
        probs=np.concatenate([probs,sampler.get_log_prob(thin=args.thin)])
        sampler.reset()
        _,keys,pos,has,cached=state.random_state
        save(file,signature=signature,thin=args.thin,done=done,hits=hits,keys=keys,pos=pos,has=has,cached=cached,chain=hist,lp=probs)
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
    ap.add_argument('--workers',type=int,default=int(os.environ.get('TRIPLE_N_WORKERS',8)))
    ap.add_argument('--steps',type=int)
    ap.add_argument('--walkers',type=int,default=48)
    ap.add_argument('--thin',type=int)
    args=ap.parse_args()
    args.steps=args.steps or (12 if args.smoke else 15000)
    args.thin=args.thin or (1 if args.smoke else 5)
    args.outputs=args.outputs or root/('smoke' if args.smoke else 'outputs')
    out=args.outputs
    out.mkdir(exist_ok=True,parents=True)
    assert args.walkers>=2*len(names) and args.steps%args.thin==0 and args.steps>=6*args.thin
    setup(args.inputs)
    signature=hashlib.sha256(Path(__file__).read_bytes()+b''.join(f.read_bytes() for f in sorted(args.inputs.glob('*.csv')))).hexdigest()
    diag=dict(smoke=args.smoke,walkers=args.walkers,steps_per_node=args.steps,thin=args.thin,workers=args.workers,modes={})
    diag["gaia_template_leave_sector_out"]=leverage()
    if args.smoke:
        for mode in range(modes):
            p,_=seed(mode)
            wh,m,sep=orbit(p)
            ia,ref,sref=orbit(p,True)
            diff=float(max(abs(m-ref))*86400)
            al=float(max(abs(wh-ia))*8.05)
            check=dict(max_timing_s=diff,max_AL_mas=al,max_sep_Rsun=float(max(abs(sep-sref))),**posterior(p,True))
            assert diff<1 and al<.001 and np.isfinite(check['logp'])
            print(check,flush=True)
            diag[f'check_{mode}']=check
    chains=[];logs=[]
    with mp.Pool(args.workers,initializer=setup,initargs=(args.inputs,)) as pool:
        for mode in range(modes):
            ch,lp,stats=run(args,pool,mode,signature)
            diag['modes'][str(mode)]=stats
            chains.append(ch);logs.append(lp)
    diag['converged']=not args.smoke and all(m['converged'] for m in diag['modes'].values())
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

