"""Refit a listed transit line T0 + n*P on chosen Kepler quarters (Data Release 25, time stamps in TDB).
Functions used by run_controls.py and run_targets.py.  Offset = fitted time minus listed time in seconds.
Light curves: LC_DIR/<9-digit kepid>/*_llc.fits (long cadence) or *_slc.fits (short cadence) from MAST.
Needs numpy, astropy, batman-package."""
import glob, math, numpy as np, batman
from astropy.io import fits
BAD=1|2|4|8|32|64|256|4096|16384|32768|65536
EXP={'llc':0.0204336,'slc':0.000681146}
def load(lc_dir,kepid,quarters,kind='llc'):
    """list of (quarter, time, pdcsap, sap) with bad cadences removed; time = BJD_TDB - 2454833"""
    out=[]
    for f in sorted(glob.glob(f'{lc_dir}/{int(kepid):09d}/*_{kind}.fits')):
        with fits.open(f,memmap=False) as h:
            q=h[0].header['QUARTER']
            if q not in quarters: continue
            assert h[1].header['TIMESYS'].strip()=='TDB' and h[1].header['BJDREFI']==2454833
            d=h[1].data; t=d['TIME'].astype(float); p=d['PDCSAP_FLUX'].astype(float); s=d['SAP_FLUX'].astype(float)
            g=np.isfinite(t)&np.isfinite(p)&np.isfinite(s)&((d['SAP_QUALITY']&BAD)==0)
            if g.sum()>50: out.append((q,t[g],p[g]/np.median(p[g]),s[g]/np.median(s[g])))
    return out
def template(P,T14,ror,b,teff,W,kind,shape):
    """unit-depth dip on a grid of x days from mid-transit, averaged over one exposure"""
    dx=min(1/1440.,T14/200); n=int(math.ceil((W*1.35+0.05)/dx)); x=np.arange(-n,n+1)*dx
    ror=float(np.clip(ror,0.003,0.3)); b=float(np.clip(b,0,1.0)); b=min(b,0.97) if ror<0.1 else b
    if shape=='batman':
        a=max(math.sqrt(((1+ror)**2-b*b)/math.sin(min(math.pi*T14/P,1.4))**2+b*b),1.05+ror); b=min(b,a*0.999)
        m=batman.TransitParams(); m.t0=0; m.per=P; m.rp=ror; m.a=a; m.inc=math.degrees(math.acos(b/a)); m.ecc=0; m.w=90; m.limb_dark='quadratic'
        m.u=[float(np.clip(0.42-(teff-5700)*1.3e-4,0.2,0.7)),float(np.clip(0.25+(teff-5700)*0.7e-4,0.05,0.35))]
        s=batman.TransitModel(m,x,supersample_factor=21,exp_time=EXP[kind],nthreads=1).light_curve(m)-1; s=0.5*(s+s[::-1])
    else:
        ing=T14*float(np.clip((math.sqrt((1+ror)**2-b*b)-math.sqrt(max((1-ror)**2-b*b,0)))/(2*math.sqrt((1+ror)**2-b*b)),0.01,0.5))
        off=(np.arange(21)-10)/21*EXP[kind]; s=-np.mean([np.clip((T14/2-np.abs(x+o))/ing,0,1) for o in off],axis=0)
    return x[0],dx,s/-s.min()
def running_median(t,y,mask,width=2.0):
    """median of the unmasked points within +-width/2 days, on a 0.1 day grid, interpolated"""
    tm,ym=t[~mask],y[~mask]; g=np.arange(t[0],t[-1]+0.1,0.1); i=np.searchsorted(tm,g-width/2); j=np.searchsorted(tm,g+width/2)
    v=np.array([np.median(ym[a:b]) if b-a>10 else np.nan for a,b in zip(i,j)]); k=np.isfinite(v)
    return np.interp(t,g[k],v[k])
def fit(lc,T0,P,T14,ror,b,teff,others=(),detrend='A',shape='batman',kind='llc',free_period=False,extra_mask=None,scan=0.75):
    """T0 in BJD-2454833.  others = [(t0, period, duration, half-width)], masked.  Returns a dict or None."""
    W=min(0.5*T14+max(T14,4/24.),0.5*P); cad=EXP[kind]; x0,dx,S=template(P,T14,ror,b,teff,W,kind,shape); G=np.gradient(S,dx)
    seg=[]; n_of=[]; q_of=[]
    for q,t,p,s in lc:
        own=np.abs((t-T0+P/2)%P-P/2)<0.6*T14+0.02; oth=np.zeros(len(t),bool)
        for o0,oP,oD,hw in others: oth|=np.abs((t-o0+oP/2)%oP-oP/2)<hw
        if extra_mask is not None: oth|=extra_mask(t)
        y=p
        if detrend=='B':
            if (~(own|oth)).sum()<100: continue
            y=s/running_median(t,s,own|oth)
        y=y-1; d=np.diff(y); sig=1.4826*np.median(np.abs(d-np.median(d)))/math.sqrt(2)
        for n in range(math.floor((t[0]-T0)/P),math.ceil((t[-1]-T0)/P)+1):
            c=T0+n*P; i,j=np.searchsorted(t,[c-W,c+W]); u=np.arange(i,j)[~oth[i:j]]; x=t[u]-c
            if len(u)<0.7*2*W/cad or (np.abs(x)<T14/2).sum()<0.7*T14/cad-0.5 or (x<-T14/2).sum()<2 or (x>T14/2).sum()<2: continue
            seg.append([x,y[u],1/sig**2,W]); n_of.append(n); q_of.append(q)
    if len(seg)<2: return None
    N=np.array(n_of,float); N0=N.mean(); order=2 if detrend=='A' else -1
    X=np.concatenate([g[0] for g in seg]); Y=np.concatenate([g[1] for g in seg]); w=np.concatenate([np.full(len(g[0]),g[2]) for g in seg]); I=np.repeat(np.arange(len(seg)),[len(g[0]) for g in seg]); K=len(seg)
    keep=np.ones(len(X),bool)
    def project(A):
        """remove the baseline: polynomial per transit (A) or one constant (B); A has shape (columns, points)"""
        A=A*keep
        if order<0: return (A-(A*w).sum(1,keepdims=True)/(w*keep).sum())*keep
        B=[]
        for k in range(order+1):
            v=(X/W)**k*keep
            for u in B: v=v-(np.bincount(I,v*u,K)[I])*u
            nn=np.bincount(I,v*v,K); v=np.where(nn[I]>1e-12,v/np.sqrt(np.maximum(nn[I],1e-12)),0); B.append(v)
            A=np.array([a-np.bincount(I,a*v,K)[I]*v for a in A])
        return A
    def shapes(p):
        z=(X-p[0]-p[1]*(N[I]-N0))*math.exp(-p[3]); gx=(z-x0)/dx; k=np.clip(gx.astype(int),0,len(S)-2); u=gx-k
        return z,S[k]*(1-u)+S[k+1]*u,(G[k]*(1-u)+G[k+1]*u)
    p=np.zeros(4)                                                          # shift, period change, depth, ln duration
    best=None
    for sh in np.arange(-scan,scan+1e-9,0.05)*T14:                         # scan the shift, depth solved
        z,s,_=shapes([sh,0,0,0]); a,yy=project(np.array([s,Y])); d=(w*a*yy).sum()/(w*a*a).sum(); gain=d*(w*a*yy).sum() if d>0 else -1
        if best is None or gain>best[0]: best=(gain,sh,d)
    p[0],p[2]=best[1],best[2]; act=[0,1,2,3] if free_period else [0,2,3]; prior=1/0.12**2
    for clip in range(3):
        for it in range(15):
            z,s,g=shapes(p); e=math.exp(-p[3]); J=np.array([-p[2]*g*e,-p[2]*g*e*(N[I]-N0),s,-p[2]*g*z]); M=project(np.vstack([J,Y-p[2]*s])); J,r=M[:4][act],M[4]
            dof=max(keep.sum()-(order+1)*K-4,1); chi=(w*r*r).sum()/dof; sc=max(chi,1.0)
            H=(J*w)@J.T/sc; gr=(J*w)@r/sc; H[-1,-1]+=prior; gr[-1]-=prior*p[3]; D=np.sqrt(np.diag(H)); st=np.linalg.solve(H/np.outer(D,D),gr/D)/D
            st[0]=np.clip(st[0],-.2*T14,.2*T14); st[-1]=np.clip(st[-1],-.1,.1); p[act]+=st; p[3]=np.clip(p[3],-.4,.4); p[2]=max(p[2],1e-7)
            if abs(st[0])<1e-7 and abs(st[-1])<1e-4: break
        bad=np.abs(r)*np.sqrt(w)>4.5*math.sqrt(sc)
        if clip==2 or not bad.any(): break
        keep&=~bad
    C=np.linalg.inv(H/np.outer(D,D))/np.outer(D,D); Gn=np.array([np.bincount(I,j*w*r,K) for j in J])/sc; CS=C@(Gn@Gn.T)@C*K/max(K-1,1)
    n0=round((0-0)/P)-N0                                                   # listed epoch is n=0
    Hn=np.bincount(I,w*J[0]**2,K)/sc; each=dict(n=N,quarter=np.array(q_of),dt=(p[0]+p[1]*(N-N0)+Gn[0]/Hn)*86400,err=86400/np.sqrt(Hn))   # single transits against the listed line
    v=np.array([1,n0,0,0]) if free_period else np.array([1,0,0]); off=p[0]+(n0*p[1] if free_period else 0)
    ew=math.sqrt(v@C@v); es=math.sqrt(max(v@CS@v,0)); err=max(ew,es) if K>=8 else ew
    return dict(off=off*86400,err=err*86400,err_mid=max(math.sqrt(C[0,0]),math.sqrt(CS[0,0]) if K>=8 else 0)*86400,n=K,dP=(p[1] if free_period else 0.),dP_err=(max(math.sqrt(C[1,1]),math.sqrt(CS[1,1]) if K>=8 else 0) if free_period else np.nan),depth_ppm=p[2]*1e6,dur=math.exp(p[3]),n_mid=N0,chi2=chi,nmin=N.min(),nmax=N.max(),n_after=float(np.mean(T0+N*P>1277.5)),each=each)
def star_info(koi,names,planet=None,koi_name=None):
    """DR25 shape of the planet and mask list of the star's other candidates"""
    if koi_name is None: koi_name=names[(names.pl_name==planet)|(names.kepler_name==planet)].koi_name.iloc[0]
    m=koi[koi.kepoi_name==koi_name]
    if len(m)==0: return None
    k=m.iloc[0]; T14=k.koi_duration/24; g=lambda v,d: float(v) if v==v else d
    oth=[(o.koi_time0bk,o.koi_period,o.koi_duration/24,0.5*o.koi_duration/24+0.02) for o in koi[koi.kepid==k.kepid].itertuples() if o.kepoi_name!=koi_name and o.koi_disposition in('CONFIRMED','CANDIDATE') and abs(o.koi_period/k.koi_period-1)>0.002]
    return dict(kepid=int(k.kepid),P=k.koi_period,t0=k.koi_time0bk,T14=T14,ror=g(k.koi_ror,math.sqrt(max(k.koi_depth,10)*1e-6)),b=g(k.koi_impact,0.3),teff=g(k.koi_steff,5700.),others=oth,koi=koi_name)
