"""TIC 415969582: joint three-body fit of 78 TESS eclipse times and 53 Gaia DR4 transits. Runs on its own.

Reads eclipses.csv and gaia_transits.csv, with or without the prefix tic415969582_, from the folder of this script or from --inputs.
    pip install rebound==4.4.10 emcee==3.1.6 h5py==3.12.1 numpy scipy pandas
    python3 tic415969582_run.py --smoke
    python3 tic415969582_run.py --steps 6000 --walkers 64 --thin 5 --workers 8 --outputs fit_output
Mode 0 has the node that Gaia DR4 lists, mode 1 its mirror (node and argument of periastron both turned by 180 degrees).
Model, priors, start values and seeds are those of the published run; only file reading, options and the plot were changed.
Axes: north, east, receding. Days, AU, solar masses, BTJD (TDB). Orbit angles are those of star C relative to the pair."""
import os
for key in ('OMP','MKL','OPENBLAS','NUMEXPR'):
    os.environ[key+'_NUM_THREADS']='1'
import argparse,json,time,multiprocessing as mp
from pathlib import Path
import numpy as np
import pandas as pd
import rebound,emcee

T=2089.18278
P=1.708282617
names='M_A M_B M_C alpha_AU P_out ecc i_out Omega_out omega_out T_peri dnode i_in P_in epoch_min secondary_min jitter_min sector_min AL_jitter_mas'.split()
center=np.array([.58,.45,.22,.3446,973.316,.21754,61.406,166.364,79.897,1173.736,0.,83.,P,0.,-2.,1.,.7,.048])
scales=np.array([.025,.035,.015,.002,1.,.004,.45,.4,1.8,4.,65.,.65,5e-7,.6,.45,.25,.2,.008])
def find(path,name):
    for f in (Path(path)/('tic415969582_'+name),Path(path)/name):
        if f.exists():return f
    raise SystemExit(f'{name} not found in {path}, with or without the prefix tic415969582_')

def setup(path):
    global tg,y,pf,u,v,D,err,cycles,obs,errt,sec,sector
    g=pd.read_csv(find(path,'gaia_transits.csv'))
    t=pd.read_csv(find(path,'eclipses.csv'))
    assert len(g)==53 and g.transit_id.is_unique and t.halfcycle.is_unique
    assert np.isfinite(g).all().all() and np.isfinite(t).all().all()
    assert (t.secondary==t.halfcycle%2).all() and (t.t_err_d>0).all()
    tg,y,pf,ang,err=g[['btjd','y','pf','psi_deg','err']].values.T
    u,v=np.sin(np.radians(ang)),np.cos(np.radians(ang))
    yr=(tg-936.875)/365.25
    D=np.c_[u,v,u*yr,v*yr]
    cycles,obs,errt,sec=t[['halfcycle','t_mid_btjd','t_err_d','secondary']].values.T
    sector=np.unique(t.sector,return_inverse=True)[1]
    errt=errt*1440

def derived(p):
    a,b,c,alpha,po,e,io,node,w,tp,dn,ii=p[:12]
    axis=((a+b+c)*(po/365.2568983)**2)**(1/3)
    beta=c/(a+b+c)-alpha/axis
    i,j,h=np.radians([io,ii,dn])
    mutual=np.degrees(np.arccos(np.cos(i)*np.cos(j)+np.sin(i)*np.sin(j)*np.cos(h)))
    return beta,mutual,axis

def system(p,accurate=False):
    """The three stars at the reference eclipse, times counted from there"""
    a,b,c,alpha,po,e,io,node,w,tp,dn,ii,pin,dt=p[:14]
    epoch=T+dt/1440
    s=rebound.Simulation()
    s.units=('day','AU','Msun')
    s.integrator='ias15' if accurate else 'whfast'
    s.dt=pin/16
    if not accurate:
        s.ri_whfast.corrector=11
        s.ri_whfast.safe_mode=0
    s.add(m=a)
    s.add(m=b,P=pin,inc=np.radians(ii),Omega=np.radians(node+dn),f=-np.pi/2)
    s.add(m=c,P=po,e=e,inc=np.radians(io),Omega=np.radians(node),omega=np.radians(w),M=2*np.pi*(epoch-tp)/po)
    s.move_to_com()
    return s,epoch

def orbit(p,accurate=False):
    a,b,c=p[:3]
    pin=p[12]
    beta=derived(p)[0]
    s,epoch=system(p,accurate)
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
    for k,n in enumerate(cycles):
        t=n*pin/2
        for _ in range(4):
            s.integrate(t)
            s.synchronize()
            x,y0=B.x-A.x,B.y-A.y
            vx,vy=B.vx-A.vx,B.vy-A.vy
            step=(x*vx+y0*vy)/(vx*vx+vy*vy)
            if abs(step)<1e-8:break
            t-=step
        if abs(step)>1e-6 or abs(t-n*pin/2)>.1:raise ValueError
        mids[k]=epoch+t+(a*A.z+b*B.z)/(a+b)*499.004784/86400
    return sky,mids

def posterior(p,details=False):
    a,b,c,alpha,po,e,io,node,w,tp,dn,ii,pin,dt,ds,j,h,l=p
    if not (.3<a<.8 and .16<b<a and .075<c<.7 and .15<alpha<.6 and
            850<po<1100 and 0<e<.6 and 30<io<95 and abs(dn)<180 and
            79<ii<90 and abs(pin-P)<.00003 and abs(dt)<20 and abs(ds)<12
            and 0<j<10 and 0<h<8 and 0<l<.3 and 950<tp<1400 and
            (120<node<210 and 0<w<160 or 300<node<390 and 180<w<340)):return -np.inf
    beta,mut,axis=derived(p)
    if not 0<=beta<.45:return -np.inf
    ai=((a+b)*(pin/365.2568983)**2)**(1/3)
    if ai*np.cos(np.radians(ii))>.00465047*(a+b+.06):return -np.inf
    K=1731.457*2*np.pi*ai/pin*b/(a+b)*np.sin(np.radians(ii))
    light=c**4/(a**4+b**4+c**4)
    prior=((a-.58)/.075)**2+((b/a-.78)/.18)**2+((c-.26)/.15)**2+((K-65.81)/23)**2
    prior+=((beta-light)/.045)**2+(j/3)**2+(h/1.5)**2+(l/.08)**2+(ds/4)**2
    try:sky,mids=orbit(p)
    except ValueError:return -np.inf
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
    res=(obs-mids)*1440-ds*sec
    wt=1/(errt**2+j*j)
    z=1+h*h*np.bincount(sector,weights=wt)
    q=wt@res**2-h*h*np.sum(np.bincount(sector,weights=wt*res)**2/z)
    timing=q+np.log(z).sum()-np.log(wt).sum()
    value=-.5*(prior+gaia+timing)-np.log(axis*a)+np.log(np.sin(np.radians(io))*np.sin(np.radians(ii)))
    if details:return dict(logp=value,parallax=coeff[-1],chi_AL=chi,rms_AL=np.std(al),chi_T=q,beta_G=beta,mutual=mut)
    return value if np.isfinite(value) else -np.inf

extra=['beta_G','mutual_deg']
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
    tmp.write_text(json.dumps(data,indent=2,allow_nan=False))
    tmp.replace(file)

def save(file,**kw):
    tmp=file.with_suffix('.tmp')
    with tmp.open('wb') as f:np.savez(f,**kw)
    tmp.replace(file)

def run(args,pool,mode,signature):
    out=args.outputs
    file=out/f'checkpoint_{mode}.npz'
    base=center.copy()
    if mode:base[[7,8]]+=180
    rng=np.random.default_rng(415969582+mode)
    np.random.seed(415969582+mode)
    nw=args.walkers
    sampler=emcee.EnsembleSampler(nw,len(names),posterior,pool=pool,
        moves=[(emcee.moves.DEMove(),.65),(emcee.moves.StretchMove(a=1.6),.35)])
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
            batch=base+scales*rng.normal(size=(nw-len(init),len(base)))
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
        write_json(out/'progress.json',dict(step=done+mode*args.steps,total=2*args.steps))
        print(f'node {mode} step {done} acceptance {hits/(nw*done):.3f} seconds/step {elapsed/(done-start):.4f}',flush=True)
    assert np.isfinite(hist).all() and np.isfinite(probs).all() and hits>0
    a,b,c,alpha,po,e,io,node,w,tp,dn,ii=hist.transpose(2,0,1)[:12]
    beta=c/(a+b+c)-alpha/((a+b+c)*(po/365.2568983)**2)**(1/3)
    i,j,h=np.radians([io,ii,dn])
    mutual=np.degrees(np.arccos(np.cos(i)*np.cos(j)+np.sin(i)*np.sin(j)*np.cos(h)))
    full=np.dstack([hist,beta,mutual])
    stats=summarize(full,probs,hits/(nw*done),args.thin)
    stats['seconds_per_step']=elapsed/(done-start) if done>start else None
    return full,probs,stats

def main():
    import hashlib
    here=Path(__file__).resolve().parent
    ap=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--inputs',type=Path,default=here,help='folder with eclipses.csv and gaia_transits.csv')
    ap.add_argument('--outputs',type=Path,help='default: fit_output (or smoke_output) in the current folder')
    ap.add_argument('--smoke',action='store_true',help='short software test')
    ap.add_argument('--workers',type=int,default=8)
    ap.add_argument('--steps',type=int)
    ap.add_argument('--walkers',type=int,default=64)
    ap.add_argument('--thin',type=int)
    args=ap.parse_args()
    args.steps=args.steps or (12 if args.smoke else 6000)
    args.thin=args.thin or (1 if args.smoke else 5)
    args.outputs=args.outputs or Path('smoke_output' if args.smoke else 'fit_output')
    out=args.outputs
    out.mkdir(exist_ok=True,parents=True)
    assert args.walkers>=2*len(names) and args.steps%args.thin==0 and args.steps>=6*args.thin
    setup(args.inputs)
    signature=hashlib.sha256(Path(__file__).read_bytes()+b''.join(find(args.inputs,n).read_bytes() for n in ('eclipses.csv','gaia_transits.csv'))).hexdigest()
    diag=dict(smoke=args.smoke,walkers=args.walkers,steps_per_node=args.steps,thin=args.thin,workers=args.workers,modes={})
    if args.smoke:
        for mode in range(2):
            p=center.copy()
            if mode:p[[7,8,10]]+=[180,180,155]
            wh,m=orbit(p)
            ia,ref=orbit(p,True)
            diff=float(max(abs(m-ref))*86400)
            al=float(max(abs(wh-ia))*6.75)
            check=dict(max_timing_s=diff,max_AL_mas=al,**posterior(p,True))
            assert diff<1 and al<.001 and np.isfinite(check['logp'])
            print(check,flush=True)
            diag[f'check_{mode}']=check
    chains=[];logs=[]
    with mp.Pool(args.workers,initializer=setup,initargs=(args.inputs,)) as pool:
        for mode in range(2):
            ch,lp,stats=run(args,pool,mode,signature)
            diag['modes'][str(mode)]=stats
            chains.append(ch);logs.append(lp)
    diag['converged']=not args.smoke and all(m['converged'] for m in diag['modes'].values())
    write_json(out/'diagnostics.json',diag)
    save(out/'chain.npz',chain=chains,logp=logs,names=names+extra,thin=args.thin)
    try:import matplotlib
    except ImportError:
        print('matplotlib is not installed: no plot of the chain',flush=True)
        return
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig,axs=plt.subplots(10,2,figsize=(13,18),layout='constrained')
    for k,ax in enumerate(axs.flat):
        for ch,color in zip(chains,['navy','darkorange']):
            ax.plot(np.arange(1,len(ch)+1)*args.thin,ch[:,::4,k],alpha=.25,color=color,lw=.5)
        ax.set_title((names+extra)[k])
    fig.savefig(out/'traces.png',dpi=120)
    plt.close(fig)

if __name__=='__main__':main()

