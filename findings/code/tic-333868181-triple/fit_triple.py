"""TIC 333868181. Eccentric 15.6 d eclipsing pair, perturbed by a ~2560 d outer star. North, east, receding. Days, AU, Msun, BTJD(TDB)."""
import os
for key in ('OMP','MKL','OPENBLAS','NUMEXPR'):
    os.environ[key+'_NUM_THREADS']='1'
import argparse,hashlib,json,time,multiprocessing as mp
from pathlib import Path
import numpy as np
import pandas as pd
import rebound,emcee
from scipy.special import ndtr,ndtri

TIC=333868181
JOB='tic333868181_triple'
T,P,PHASE=1746.9291,15.615375,.639956
TMID=2700.
STEPS=32                     # WHFast steps per inner orbit
TOL=2e-4                     # d, largest Newton step taken without integrating again
N_AL,N_ECL=72,58
SEED=333868181
NODE0_SIGN=-1                # node 0: the photocentre follows the eclipsing pair
NAMES='M_A M_B M_C photo_amp fB_in lnP_out sqe_cosw sqe_sinw lambda_mid i_out Omega_fold dnode i_in esinw_in jitter_min sector_min split_min depth_jitter AL_jitter_mas node_u'.split()
IX={k:i for i,k in enumerate(NAMES)}
ANGLES='omega_out Omega_out Omega_fold lambda_mid dnode'.split()
GAMMA,MIX=.15,.4             # differential evolution scale, share of independence proposals
LIGHT_MIN=499.004784/60      # light time of 1 AU in minutes
RSUN=.00465047
GM_C2=9.870629e-9             # GM_sun/c^2 in AU
REF=936.875                  # Gaia DR4 reference epoch J2017.5

# Sampled: masses (Msun), photocentre amplitude, log P_out, sqrt(e)cos w, sqrt(e)sin w, mean longitude
# at TMID, angles in degrees, jitters. Timing and the outer astrometric orbit are unchanged by
# Omega -> Omega+180 with beta_G -> 2 M_C/M - beta_G. So photo_amp=(1-f4)|beta_G-M_C/M|, Omega_fold
# is Omega of node 0, and node_u (0 to 1) says which mirror node holds: below .5 node 0, above node 1.
# Only the light prior and the small wobble of the inner orbit tell them apart. The density is flat in
# beta_G and Omega (see log_jacobian). T0, mean eclipse period, primary/secondary offset, position,
# proper motion and parallax are linear. They are integrated out with flat priors, and one draw from
# their conditional Gaussian is stored per sample.
names=list(NAMES)
blobs='P_in T0_btjd secondary_min parallax chi2_AL chi2_T'.split()
extra='beta_G Omega_out node P_out e_out omega_out T_peri e_in mutual_deg a_out_AU photo_AU'.split()

def setup(path):
    global cycles,obs,errt,sec,sector,nsec,depth,de,tg,y,pf,u,v,err,D,close,norm_t,shape
    g=pd.read_csv(Path(path)/'gaia_transits.csv')
    t=pd.read_csv(Path(path)/'eclipses.csv').sort_values('halfcycle')
    assert len(g)==N_AL and len(t)==N_ECL and g.transit_id.is_unique and t.halfcycle.is_unique
    assert np.isfinite(g.to_numpy(float)).all() and np.isfinite(t.to_numpy(float)).all()
    assert (t.secondary==t.halfcycle%2).all() and (t.t_err_d>0).all() and (g.err>0).all()
    tg,y,pf,ang,err=g[['btjd','y','pf','psi_deg','err']].values.T
    u,v=np.sin(np.radians(ang)),np.cos(np.radians(ang))
    yr=(tg-REF)/365.25
    D=np.c_[u,v,u*yr,v*yr]
    close=(200/np.abs(g.comp_al_mas.values))**4 if 'comp_al_mas' in g else np.zeros(len(g))
    cycles=t.halfcycle.values.astype(int)
    sec=t.secondary.values.astype(int)
    obs,errt=t.t_mid_btjd.values,t.t_err_d.values*1440
    depth,de=t.depth.values,t.depth_err.values
    _,sector=np.unique(t.sector.values,return_inverse=True)
    nsec=sector.max()+1
    n=cycles//2+sec*PHASE
    norm_t=np.c_[np.ones(len(n)),n-n.mean(),sec]
    shape=n.mean()

def elements(p):
    # Physical outer elements from the sampler coordinates
    k,h=p[IX['sqe_cosw']],p[IX['sqe_sinw']]
    po,e,w=np.exp(p[IX['lnP_out']]),k*k+h*h,np.degrees(np.arctan2(h,k))%360
    M0=np.radians(p[IX['lambda_mid']]-w)
    tp=TMID-((M0+np.pi)%(2*np.pi)-np.pi)/(2*np.pi)*po
    return po,e,w,tp,M0

def sky_node(p):
    # beta_G: tertiary share of the light of the triple, without the 0.33 arcsec star if there is one
    a,b,c,q=p[:4]
    f4=p[IX['f4_G']] if 'f4_G' in IX else 0.
    one=(p[IX['node_u']]>=.5)*1.
    sign=NODE0_SIGN*(1-2*one)
    return c/(a+b+c)+sign*q/(1-f4),(p[IX['Omega_fold']]+180*one)%360,one

def log_jacobian(p):
    return -np.log(max(1-p[IX['f4_G']],1e-9)) if 'f4_G' in IX else 0.

def mutual(p):
    i,j,h=np.radians([p[IX['i_out']],p[IX['i_in']],p[IX['dnode']]])
    return np.degrees(np.arccos(np.clip(np.cos(i)*np.cos(j)+np.sin(i)*np.sin(j)*np.cos(h),-1,1)))

def inner(p):
    # e cos w from the phase of the secondary, e sin w free where the data constrain it
    h=p[IX['esinw_in']] if 'esinw_in' in IX else np.zeros_like(p[0])
    target=np.pi*(.5-PHASE)
    x=target/2
    for _ in range(4):
        r=np.sqrt(1-x*x)
        x-=(np.arcsin(x)+x*r-target)/(2*r)
    k=x*np.sqrt(1-h*h)
    return np.hypot(k,h),np.arctan2(h,k)

def orbit(p,accurate=False,steps=None):
    """Photocentre (AU along scan), eclipse times (d from T, N-body clock) and separations (Rsun)."""
    a,b,c=p[:3]
    beta,node,_=sky_node(p)
    f4=p[IX['f4_G']] if 'f4_G' in IX else 0.
    po,e,w,tp,M0=elements(p)
    node=np.radians(node)
    io,dn,ii=[np.radians(p[IX[k]]) for k in ('i_out','dnode','i_in')]
    ei,wi=inner(p)
    def start(sign):
        # Rebuilding is faster than Simulation.copy. sign is the direction of time.
        s=rebound.Simulation()
        s.units=('day','AU','Msun')
        s.integrator='ias15' if accurate else 'whfast'
        s.dt=sign*P/(steps or STEPS)
        if not accurate:
            s.ri_whfast.corrector=11
            s.ri_whfast.safe_mode=0
        s.add(m=a)
        s.add(m=b,e=ei,omega=wi,P=P,inc=ii,Omega=node+dn,f=-np.pi/2-wi)
        s.add(m=c,P=po,e=e,inc=io,Omega=node,omega=np.radians(w),M=M0+2*np.pi*(T-TMID)/po)
        s.move_to_com()
        return s
    fb=(1-beta)*(p[IX['fB_in']] if 'fB_in' in IX else b**4/(a**4+b**4))
    lights=(1-f4)*np.array([1-beta-fb,fb,beta])
    sky=np.empty(len(tg))
    # Separate passes away from the epoch, so the integrator never reverses inside a pass.
    past=np.flatnonzero(tg<T)[::-1]
    early=np.flatnonzero(cycles<0)[::-1]
    def photo(sim,ks):
        A,B,C=sim.particles
        for k in ks:
            sim.integrate(tg[k]-T)
            sim.synchronize()
            sky[k]=v[k]*(lights[0]*A.x+lights[1]*B.x+lights[2]*C.x)+u[k]*(lights[0]*A.y+lights[1]*B.y+lights[2]*C.y)
    mids=np.empty(len(obs))
    sep=np.empty(len(obs))
    def eclipses(sim,ks):
        A,B=sim.particles[0],sim.particles[1]
        gm=sim.G*(a+b)
        off=[0.,0.]
        for k in ks:
            j=sec[k]
            guess=(cycles[k]//2+j*PHASE)*P
            t=guess+off[j]
            for _ in range(8):
                sim.integrate(t)
                sim.synchronize()
                x,q,z=B.x-A.x,B.y-A.y,B.z-A.z
                vx,vy=B.vx-A.vx,B.vy-A.vy
                rho=x*x+q*q
                v2=vx*vx+vy*vy
                # Newton step for the minimum projected separation, gravity included
                step=(x*vx+q*vy)/(v2-gm*rho/(rho+z*z)**1.5)
                t-=step
                if abs(step)<TOL:break
            else:raise ValueError
            if abs(t-guess)>.03*P:raise ValueError
            off[j]=t-guess
            sep[k]=np.hypot(x-vx*step,q-vy*step)/RSUN
            mids[k]=t+((a*A.z+b*B.z)-step*(a*A.vz+b*B.vz))/(a+b)*LIGHT_MIN/1440
    photo(start(-1),past)
    if len(early):eclipses(start(-1),early)
    photo(start(1),np.flatnonzero(tg>=T))
    eclipses(start(1),np.flatnonzero(cycles>=0))
    if 'esinw_in' in IX:
        # Relativistic apsidal motion of the pair, to first order. Conjunctions sit at f=-+90 deg-w.
        rate=6*np.pi*GM_C2*(a+b)/((a+b)*(P/365.2568983)**2)**(1/3)/(1-ei*ei)/P
        f=np.where(sec==1,.5,-.5)*np.pi-wi
        mids-=P/(2*np.pi)*(1-ei*ei)**1.5/(1+ei*np.cos(f))**2*rate*mids
    return sky,mids,sep

def depth_term(sep,p):
    """Depths follow the projected separation: flat intercept and half-normal slope integrated per eclipse type."""
    from scipy.special import log_ndtr
    total=0.
    for sel in (sec==0,sec==1):
        w=1/(de[sel]**2+p[IX['depth_jitter']]**2)
        x,q=-sep[sel],depth[sel]
        x=x-w@x/w.sum()
        q=q-w@q/w.sum()
        H=w@(x*x)+1/.3**2
        b=w@(x*q)
        total+=w@(q*q)-b*b/H+np.log(H*w.sum())-np.log(w).sum()-2*log_ndtr(b/np.sqrt(H))
    return -.5*total
def timing_cost(mids,jit,common,split):
    """-2 ln L of the eclipse times. Random shifts per sector (common, and opposite for the two eclipse
    types), and T0, period and secondary offset are integrated out. Returns cost, chi2, mean, covariance."""
    r=(obs-T-mids)*1440
    w=1/(errt**2+jit**2)
    G=np.c_[norm_t,r]
    sign=np.where(sec==1,.5,-.5)
    # Exact Woodbury solution with a 2x2 block per sector
    def sums(x):return np.array([np.bincount(sector,weights=x*c,minlength=nsec) for c in G.T])
    S=np.stack([sums(w),sums(w*sign)],-1)                         # 4,sector,2
    s0=np.bincount(sector,weights=w,minlength=nsec)
    s1=np.bincount(sector,weights=w*sign,minlength=nsec)
    s2=np.bincount(sector,weights=w*sign*sign,minlength=nsec)
    h2,g2=common**2,split**2
    K11,K12,K22=1+h2*s0,np.sqrt(h2*g2)*s1,1+g2*s2
    det=K11*K22-K12**2
    a,b=S[...,0]*common,S[...,1]*split
    def corr(i,j):return np.sum((K22*a[i]*a[j]-K12*(a[i]*b[j]+b[i]*a[j])+K11*b[i]*b[j])/det)
    F=(G.T*w)@G-np.array([[corr(i,j) for j in range(4)] for i in range(4)])
    N,m=F[:3,:3],F[:3,3]
    cov=np.linalg.inv(N)
    mean=cov@m
    chi=F[3,3]-m@mean
    return chi+np.log(det).sum()-np.log(w).sum()+np.linalg.slogdet(N)[1],chi,mean,cov

def astro_cost(sky,p):
    l=p[IX['AL_jitter_mas']]
    var=err**2+l*l+(p[IX['AL_blend_mas']]*close)**2 if 'AL_blend_mas' in IX else err**2+l*l
    X=np.column_stack((D,pf+sky))
    W=X.T/var
    N=W@X
    cov=np.linalg.inv(N)
    mean=cov@(W@y)
    res=y-X@mean
    chi=res@(res/var)
    return chi+np.log(var).sum()+np.linalg.slogdet(N)[1],chi,mean,cov,res

def log_prior(p):
    a,b,c,q,fb,lp,k,h,lam,io,node,dn,ii,es,j,s,g,dj,l,uu=p
    if not (0<=uu<1 and q>0 and 0<fb<1):return -np.inf
    beta=sky_node(p)[0]
    e=k*k+h*h
    if not (.15<a<1.6 and .08<b<1.3*a and .03<c<2.5 and 0<=beta<1 and np.log(900)<lp<np.log(12000) and e<.85
            and 1<io<179 and abs(dn)<=180 and 84<ii<96 and abs(es)<.5 and 0<j<5 and 0<s<5 and 0<g<5 and 0<dj<.02 and 0<l<1
            and -6<lam<354 and 197<node<=377):return -np.inf
    po=np.exp(lp)
    if ((a+b+c)*(po/365.2568983)**2)**(1/3)*(1-e)<4*((a+b)*(P/365.2568983)**2)**(1/3):return -np.inf
    # Flat in ln P, e, w and mean longitude. Broad dwarf masses, mass-to-fourth light.
    # e sin w of the inner pair: eclipse widths 2.15 and 2.40 h give -.055 for equal chords, kept wide.
    # Here w is of B around A, so a positive e sin w makes the primary eclipse the longer one.
    light=c**4/(a**4+b**4+c**4)
    # The light share of B inside the pair matters: the inner orbit moves the photocentre by up to ~.1 mas.
    chi=((a-.9)/.2)**2+((fb-b**4/(a**4+b**4))/.08)**2+((b-.75)/.25)**2+((beta-light)/.16)**2+((es+.055)/.06)**2
    chi+=(j/.3)**2+(s/.3)**2+(g/.3)**2+(dj/.003)**2+(l/.1)**2
    return -.5*chi+np.log(np.sin(np.radians(io))*np.sin(np.radians(ii)))
def posterior(p,details=False):
    bad=(-np.inf,)+(np.nan,)*len(blobs)
    p=np.asarray(p,float)
    if not np.isfinite(p).all():return bad
    lp=log_prior(p)+log_jacobian(p)
    if not np.isfinite(lp):return bad
    try:sky,mids,sep=orbit(p)
    except (ValueError,rebound.Escape,rebound.Encounter,rebound.Collision):return bad
    if not (np.isfinite(sky).all() and np.isfinite(mids).all()) or max(sep)>1.2*(p[0]+p[1]):return bad
    ct,chi_t,mt,Ct=timing_cost(mids,*[p[IX[k]] for k in ('jitter_min','sector_min','split_min')])
    ca,chi_a,ma,Ca,res=astro_cost(sky,p)
    if not ma[-1]>0:return bad
    value=lp-.5*(ct+ca)+depth_term(sep,p)
    if not np.isfinite(value):return bad
    # One reproducible draw of the integrated linear parameters, seeded by the sample itself
    rng=np.random.default_rng(np.frombuffer(hashlib.blake2b(p.tobytes(),digest_size=16).digest(),np.uint32))
    c0,c1,c2=mt+np.linalg.cholesky(Ct)@rng.standard_normal(3)
    plx=ma[-1]+np.sqrt(Ca[-1,-1])*rng.standard_normal()
    out=(float(value),P+c1/1440,T+(c0-c1*shape)/1440,c2,plx,chi_a,chi_t)
    if details:return dict(logp=float(value),**dict(zip(blobs,map(float,out[1:]))),rms_AL_mas=float(np.std(res)),
        timing_rms_s=float(60*np.std((obs-T-mids)*1440-norm_t@mt)),max_sep_Rsun=float(max(sep)),parallax_mean=float(ma[-1]))
    return out

def marginal_map(x):
    # Each coordinate through the piecewise linear pilot CDF to a standard normal. Returns z and log|dz/dx|.
    z,ld=np.empty_like(x),np.zeros(len(x))
    for k in range(x.shape[1]):
        e,c=prop['edges'][k],prop['cdf'][k]
        i=np.clip(np.searchsorted(e,x[:,k],side='right')-1,0,len(e)-2)
        slope=(c[i+1]-c[i])/(e[i+1]-e[i])
        q=np.clip(c[i]+slope*(x[:,k]-e[i]),1e-12,1-1e-12)
        z[:,k]=ndtri(q)
        ld+=np.where((x[:,k]>e[0])&(x[:,k]<e[-1]),np.log(slope)+.5*z[:,k]**2+.5*np.log(2*np.pi),-np.inf)
    return z,ld

def log_proposal(x):
    z,ld=marginal_map(x)
    parts=[]
    for w,mu,L in zip(prop['weight'],prop['mean'],prop['chol']):
        d=np.linalg.solve(L,(z-mu).T)
        parts.append(np.log(w)-np.log(np.diag(L)).sum()-.5*(d*d).sum(axis=0)-.5*len(mu)*np.log(2*np.pi))
    return np.logaddexp.reduce(parts,axis=0)+ld

def independent(x,rng):
    # Independence sampler with a fixed density q. emcee wants log q(old)-log q(new).
    k=rng.choice(len(prop['weight']),size=len(x),p=prop['weight'])
    z=prop['mean'][k]+np.einsum('nij,nj->ni',prop['chol'][k],rng.randn(*x.shape))
    q=ndtr(z)
    new=np.stack([np.interp(q[:,j],prop['cdf'][j],prop['edges'][j]) for j in range(x.shape[1])],-1)
    with np.errstate(divide='ignore',invalid='ignore'):
        ratio=log_proposal(x)-log_proposal(new)
    return new,np.where(np.isfinite(ratio),ratio,-np.inf)

def moves():
    return [(emcee.moves.DEMove(gamma0=GAMMA),1-MIX-.05),(emcee.moves.DEMove(gamma0=1.),.05),(emcee.moves.MHMove(independent),MIX)]

def load_proposal(path):
    global prop
    with np.load(Path(path)/'proposal.npz',allow_pickle=False) as f:prop={k:f[k] for k in f.files}

def derive(chain,blob):
    """Append the integrated and the physical outer parameters to samples of shape (...,ndim)."""
    p=np.moveaxis(chain,-1,0)
    po,e,w,tp,_=elements(p)
    a,b,c,q=p[:4]
    beta,node,one=sky_node(p)
    M=a+b+c
    axis=(M*(po/365.2568983)**2)**(1/3)
    ein=inner(p)[0]
    return np.concatenate([chain,blob,np.stack([beta,node,one,po,e,w,tp,np.broadcast_to(ein,po.shape),mutual(p),axis,q*axis],-1)],-1)
labels=names+blobs+extra

def circ(x,lab):
    # Centre angles on their circular mean, so that wrapping at 360 deg does not fake a large R-hat
    x=x.copy()
    for k,l in enumerate(lab):
        if l in ANGLES:
            z=np.radians(x[...,k])
            m=np.angle(np.exp(1j*z).mean())
            x[...,k]=np.degrees(m+np.angle(np.exp(1j*(z-m))))
    return x

def rhat(x):
    # x: draws, chains, parameters. Split in two.
    n=len(x)//2
    s=np.concatenate([x[:n],x[-n:]],axis=1)
    within=s.var(axis=0,ddof=1).mean(axis=0)
    return np.sqrt((n-1)/n+s.mean(axis=0).var(axis=0,ddof=1)/np.maximum(within,1e-30))

def summarize(chain,lp,accept,thin):
    cut=len(chain)//3
    tail,post=circ(chain[cut:],labels),lp[cut:]
    best=np.unravel_index(post.argmax(),post.shape)
    nd=len(names)
    rh=rhat(tail)
    tau=None
    if len(tail)>=32 and np.min(tail[...,:nd].var(axis=0).mean(axis=0))>0:
        with np.errstate(invalid='ignore',divide='ignore'):
            raw=emcee.autocorr.integrated_time(tail[...,:nd],tol=0,quiet=True)
        if np.isfinite(raw).all() and min(raw)>0:tau=raw
    def mapping(x,l=labels):return dict(zip(l,np.asarray(x).tolist()))
    return dict(acceptance=float(accept),split_walker_rhat=mapping(rh),
        tau_steps=None if tau is None else mapping(tau*thin,names),
        converged=bool(tau is not None and len(tail)>50*float(max(tau)) and float(max(rh[:nd]))<1.05),
        MAP=mapping(tail[best]),MAP_logp=float(post[best]),MAP_fit=posterior(chain[cut:][best][:nd],True),
        logp_median=float(np.median(post)),
        quantiles={str(q):mapping(np.percentile(tail,q,axis=(0,1))) for q in (2.5,16,50,84,97.5)},
        node1_fraction=float(tail[...,labels.index('node')].mean()),
        retrograde_fraction=float((tail[...,labels.index('mutual_deg')]>90).mean()))

def plain(x):
    # json cannot write numpy scalars, numpy.bool included, and has no NaN
    if isinstance(x,dict):return {str(k):plain(q) for k,q in x.items()}
    if isinstance(x,(list,tuple)):return [plain(q) for q in x]
    if isinstance(x,np.ndarray):return plain(x.tolist())
    if isinstance(x,(bool,np.bool_)):return bool(x)
    if isinstance(x,(int,np.integer)):return int(x)
    if isinstance(x,(float,np.floating)):return float(x) if np.isfinite(x) else None
    return x

def write_json(file,data):
    tmp=file.with_suffix('.tmp')
    tmp.write_bytes(json.dumps(plain(data),indent=2,allow_nan=False).encode())
    tmp.replace(file)

def save(file,**kw):
    tmp=file.with_suffix('.tmp')
    with tmp.open('wb') as f:np.savez(f,**kw)
    tmp.replace(file)

def run(args,pool,mode,signature):
    out=args.outputs
    file=out/f'checkpoint_{mode}.npz'
    np.random.seed(SEED+mode)
    nw=args.walkers
    sampler=emcee.EnsembleSampler(nw,len(names),posterior,pool=pool,moves=moves())
    done=hits=0
    hist=np.empty((0,nw,len(names)))
    probs=np.empty((0,nw))
    extras=np.empty((0,nw,len(blobs)))
    if file.exists():
        with np.load(file,allow_pickle=False) as f:
            assert str(f['signature'])==signature and int(f['thin'])==args.thin and f['chain'].shape[1]==nw,'checkpoint belongs to other inputs'
            done,hits=int(f['done']),int(f['hits'])
            hist,probs,extras=f['chain'],f['lp'],f['blobs']
            state=emcee.State(f['state'],log_prob=f['state_lp'],blobs=f['state_blobs'],random_state=('MT19937',f['keys'],int(f['pos']),int(f['has']),float(f['cached'])))
        print('Resuming',mode,done,flush=True)
    else:
        state=starts[mode].copy()
        assert np.isfinite([r[0] for r in pool.map(posterior,state)]).all()
    elapsed,start=0,done
    while done<args.steps:
        block=min(args.steps-done,max(1,50//args.thin)*args.thin)
        tick=time.perf_counter()
        state=sampler.run_mcmc(state,block)
        elapsed+=time.perf_counter()-tick
        done+=block
        hits+=int(round(sampler.acceptance_fraction.sum()*block))
        hist=np.concatenate([hist,sampler.get_chain(thin=args.thin)])
        probs=np.concatenate([probs,sampler.get_log_prob(thin=args.thin)])
        extras=np.concatenate([extras,sampler.get_blobs(thin=args.thin)])
        sampler.reset()
        _,keys,pos,has,cached=state.random_state
        save(file,signature=signature,thin=args.thin,done=done,hits=hits,keys=keys,pos=pos,has=has,cached=cached,
            chain=hist,lp=probs,blobs=extras,state=state.coords,state_lp=state.log_prob,state_blobs=state.blobs)
        write_json(out/'progress.json',dict(step=done+mode*args.steps,total=modes*args.steps))
        print(f'ensemble {mode} step {done} acceptance {hits/(nw*done):.3f} best {probs.max():.2f} median {np.median(probs[-1]):.2f} seconds/step {elapsed/(done-start):.4f}',flush=True)
    full=derive(hist,extras)
    assert np.isfinite(full).all() and np.isfinite(probs).all() and hits>0
    stats=summarize(full,probs,hits/(nw*done),args.thin)
    stats['seconds_per_step']=elapsed/(done-start) if done>start else None
    return full,probs,stats

def integrator_check(points):
    """WHFast against IAS15: eclipse times and along-scan positions, over the full data range."""
    rows=[]
    for p in points:
        wh,m,sep=orbit(p)
        ia,ref,sref=orbit(p,True)
        d=(m-ref)*86400
        fit=norm_t @ np.linalg.lstsq(norm_t,d,rcond=None)[0]
        info=posterior(p,True)
        rows.append(dict(max_timing_s=float(max(abs(d))),max_timing_after_ephemeris_s=float(max(abs(d-fit))),
            max_AL_mas=float(max(abs(wh-ia))*info['parallax_mean']),max_sep_Rsun=float(max(abs(sep-sref)))))
    return rows

modes=2
def main():
    global starts
    root=Path(os.environ.get('FIT_JOB_DIR',Path(__file__).resolve().parents[1]))
    ap=argparse.ArgumentParser()
    ap.add_argument('--inputs',type=Path,default=root/'inputs')
    ap.add_argument('--outputs',type=Path)
    ap.add_argument('--smoke',action='store_true')
    ap.add_argument('--workers',type=int,default=int(os.environ.get('FIT_N_WORKERS',8)))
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
    setup(args.inputs)
    starts=np.load(args.inputs/'starts.npy',allow_pickle=False)
    load_proposal(args.inputs)
    assert starts.shape==(modes,args.walkers,len(names)) and np.isfinite(starts).all()
    signature=hashlib.sha256(Path(__file__).read_bytes()+(args.inputs/'starts.npy').read_bytes()+(args.inputs/'proposal.npz').read_bytes()+b''.join(f.read_bytes() for f in sorted(args.inputs.glob('*.csv')))).hexdigest()
    check={str(m):integrator_check(starts[m][:3]) for m in range(modes)}
    worst={k:max(r[k] for rows in check.values() for r in rows) for k in check['0'][0]}
    print('WHFast vs IAS15',worst,flush=True)
    assert worst['max_timing_s']<.5 and worst['max_AL_mas']<.001
    diag=dict(job=JOB,smoke=args.smoke,walkers=args.walkers,steps_per_node=args.steps,thin=args.thin,workers=args.workers,integrator_check=check,modes={})
    chains,logs=[],[]
    with mp.Pool(args.workers,initializer=setup,initargs=(args.inputs,)) as pool:
        for mode in range(modes):
            ch,lp,stats=run(args,pool,mode,signature)
            diag['modes'][str(mode)]=stats
            chains.append(ch);logs.append(lp)
    # Cross-ensemble: each ensemble, started on its own mirror node, is one chain of walker means.
    cut=len(chains[0])//3
    tail=circ(np.array(chains)[:,cut:],labels)
    rh=rhat(tail.mean(axis=2).transpose(1,0,2))
    medians=[m['logp_median'] for m in diag['modes'].values()]
    diag['cross_ensemble_rhat']=dict(zip(labels,rh.tolist()))
    diag['cross_ensemble_converged']=bool(float(max(rh[:len(names)]))<1.05)
    diag['logp_median_difference_ensemble0_minus_1']=float(medians[0]-medians[1])
    diag['node1_fraction']=float(tail[...,labels.index('node')].mean())
    diag['converged']=bool(not args.smoke and diag['cross_ensemble_converged'] and all(m['converged'] for m in diag['modes'].values()))
    write_json(out/'diagnostics.json',diag)
    save(out/'chain.npz',chain=np.array(chains),logp=np.array(logs),names=np.array(labels),thin=args.thin)
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig,axs=plt.subplots((len(labels)+1)//2,2,figsize=(13,2*len(labels)//2+6),layout='constrained')
    for k,ax in enumerate(axs.flat):
        if k>=len(labels):
            ax.axis('off')
            continue
        for ch,color in zip(chains,['navy','darkorange']):
            ax.plot(np.arange(1,len(ch)+1)*args.thin,ch[:,::4,k],alpha=.25,color=color,lw=.5)
        ax.set_title(labels[k])
    fig.savefig(out/'traces.png',dpi=90)
    plt.close(fig)
if __name__=='__main__':main()
