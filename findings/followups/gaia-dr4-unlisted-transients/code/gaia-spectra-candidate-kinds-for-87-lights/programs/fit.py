"""Which model fits all passes of a light together? python fit.py LIST.csv OUT.jsonl [N]
For every pass: observed samples (BP and RP) = a * model(kind, phase, redshift, dust) + h * galaxy + a small constant background per photometer, a and h >= 0.
All passes of one light share kind, redshift, dust and the day of the peak; their amplitudes a have to follow the model's own light curve within 30%."""
import numpy as np,json,sys,os,glob,csv,warnings,time; warnings.filterwarnings('ignore')
import extinction
H=os.path.dirname(os.path.abspath(__file__)); f4=np.float32
m=np.load(H+'/matrix.npz'); W=m['W']; MB,MR=m['B']*1e-17,m['R']*1e-17   # flux unit 1e-17 W per square meter and nm
Z=np.round(np.arange(0,.1501,.005),4); AV=np.array([0,.2,.4,.7,1.1,1.7,2.5,3.6]); FLOOR=float(os.environ.get('FLOOR',.07)); SCALE=float(os.environ.get('SCALE',.3)); STRAY=float(os.environ.get('STRAY',1)); STEP=2.
DUST=np.array([10**(-.4*extinction.fitzpatrick99(W*10,1.)*a) if a else np.ones(len(W)) for a in AV])
def group(t):
    if t.startswith('SN Ia'): return 'Ia'
    if t.startswith('SN IIn'): return 'IIn'
    if t.startswith(('SN Ib','SN Ic','SN IIb')): return 'Ibc'
    return 'II'
T=[]; PH=np.arange(-18,201,STEP); NP=len(PH)
for p in sorted(glob.glob(H+'/tmpl/*.npz')):
    d=np.load(p,allow_pickle=True); ph,wv,fl=d['phase'],d['wave'],np.clip(np.nan_to_num(d['flux']),0,None); n=str(d['name'])
    if n.startswith('nugent-sn1a'): continue
    k=fl.mean(1)>0; ph,fl=ph[k],fl[k]; ok=(PH>=ph[0])&(PH<=ph[-1])   # outside: first or last spectrum, later fading 0.015 mag a day, amplitude hardly bound
    g=np.array([[np.interp(x,ph,fl[:,q]) for q in range(fl.shape[1])] for x in PH]); late=PH>ph[-1]; g[late]*=10**(-.4*.015*(PH[late]-ph[-1]))[:,None]
    T.append(dict(name=n,kind=group(str(d['type'])),ok=ok,wave=wv,flux=g/g.mean(1).max()))
KS=np.array([x['kind'] for x in T]); OK=np.array([x['ok'] for x in T])
def spectra():
    """library: template x redshift x phase, on W, without dust"""
    out=np.zeros((len(T),len(Z),NP,len(W)),f4)
    for i,t in enumerate(T):
        for j,z in enumerate(Z):
            x=W/(1+z); c=np.clip(np.searchsorted(t['wave'],x)-1,0,len(t['wave'])-2); u=(x-t['wave'][c])/(t['wave'][c+1]-t['wave'][c]); inside=(x>=t['wave'][0]); u=np.clip(u,0,1)
            out[i,j]=(t['flux'][:,c]*(1-u)+t['flux'][:,c+1]*u)*inside
    return out
def galaxies():
    o=[]
    for n in('CWW_E','CWW_Sbc','CWW_Im','KIN_SB1'):
        a=np.loadtxt(f'{H}/gal/{n}.sed'); o.append([np.interp(W/(1+z),a[:,0]/10,a[:,1]) for z in Z])
    o=np.array(o); return o/o.mean(2,keepdims=True)
BBT=np.array([3000,4000,5000,6000,7500,9000,11000,14000,20000,35000.]); 
def bb(t): x=1.4388e7/(W*t); f=W**-5./np.expm1(x); return f/f.mean()
BB0=np.array([bb(t) for t in BBT])
LIB=spectra(); GAL=galaxies()
def load(sid,cal):
    from gaiaxpy.xp_epoch_spectra import evaluate_aij,evaluate_design
    G=brightness(sid); e=evaluate_design(evaluate_aij(f'{H}/xp/{sid}.fits',cal,full=True,disable_info=True),disable_info=True); P=[]
    for _,r in e.iterrows():
        y=[];s=[];Q=[];t=None;band=[]
        for b,(x,M) in enumerate((('bp',MB),('rp',MR))):
            if r[x+'_a_ij'] is None or r[x+'_design'] is None: continue
            f=np.asarray(r[x+'_flux'],float); er=np.asarray(r[x+'_flux_error'],float); q=np.asarray(r[x+'_a_ij'])@np.asarray(r[x+'_design'])@M
            k=np.isfinite(f)&np.isfinite(er)&(er>0); ms=r[x+'_masked_samples']
            ms=[int(v) for v in np.atleast_1d(ms) if v is not None and np.isfinite(float(v)) and 0<=int(v)<len(k)] if ms is not None else []
            k[ms]=False
            if k.sum()<40: continue
            t=float(r[x+'_obs_time']); y.append(f[k]);s.append(er[k]);Q.append(q[k]);band.append(np.full(k.sum(),b))
        if not y: continue
        g=[q for a,q in G if abs(a-t)<.02]; P.append(dict(G=2.5e6*10**(-.4*g[0]) if g else None,t=t,tid=int(r['transit_id']),y=np.concatenate(y),s=np.concatenate(s),Q=np.concatenate(Q),band=np.concatenate(band)))
    return P
FLAT=np.ones(len(W)); _g=np.load(H+'/gband.npz')['t']*W; TG=_g/_g.sum()
def brightness(sid):
    """Gaia's G magnitude at each pass, from its light curve on disk, or from visit_t and visit_g of the page's catalog.csv"""
    f=glob.glob(f'{H}/lc/{sid}.json')
    if not f: return []
    d=json.load(open(f[0])); return [(t,g) for t,g in zip(d.get('t',[]),d.get('g',[])) if t is not None and g is not None]
MAXP=14; GERR=.15; USEG=not os.environ.get('NOG')
def whiten(p):
    """Errors of a pass: photon errors, 7% of the signal, and smooth stray light (up to a 4th-order curve per photometer). How much stray light is allowed is read from the samples that a point of light can't reach: a galaxy beside the place shines there too."""
    y=p['y']; sm=np.convolve(np.clip(y,0,None),np.ones(3)/3,'same'); C=np.diag(p['s']**2+(FLOOR*sm)**2); flat=p['Q']@FLAT; lev=[]
    for b in(0,1):
        k=p['band']==b
        if not k.any(): continue
        dark=k&(flat<.02*flat[k].max()); d=np.mean(np.abs(np.convolve(np.where(k,y,0),np.ones(5)/5,'same')[dark])) if dark.sum()>=8 else 0; q=np.median(p['s'][k])*.5; lev.append(max(0,d-q))
    amp=STRAY*(1.5+3*(max(lev) if lev else 0))
    for b in(0,1):
        k=p['band']==b
        if not k.any(): continue
        x=np.zeros(len(y)); x[k]=np.linspace(-1,1,k.sum())
        for o in range(5 if amp>3 else 1):
            c=np.zeros(5); c[o]=1; v=np.where(k,np.polynomial.legendre.legval(x,c),0); C+=amp**2*np.outer(v,v)
    p['stray']=round(float(amp),1); p['top']=round(float(sm.max()),1); L=np.linalg.inv(np.linalg.cholesky(C)); return L@y,L@p['Q']
def two(my,mm,mh,hy,hh):
    """best a,h>=0 for one model and one galaxy; returns the drop in chi2, a, h, variance of a"""
    det=mm*hh-mh**2; det=np.where(det>1e-9*mm*hh,det,np.inf); a=(my*hh-hy*mh)/det; h=(hy*mm-my*mh)/det
    a1=np.clip(my/np.maximum(mm,1e-30),0,None); h1=np.clip(hy/hh,0,None)
    d=a*my+h*hy; d1=a1*my; d2=h1*hy; bad=(a<0)|(h<0)
    use1=bad&(d1>=d2); use2=bad&~use1
    return np.where(use1,d1,np.where(use2,d2,d)),np.where(use1,a1,np.where(use2,0,a)),np.where(use1,0,np.where(use2,h1,h)),hh/np.where(np.isfinite(det),det,1e-30*hh+1e-30)
def fit(P):
    if len(P)>MAXP: P=sorted(P,key=lambda p:-p['y'].sum()/np.sqrt((p['s']**2).sum()))[:MAXP]   # the brightest passes are enough
    P=sorted(P,key=lambda p:p['t']); wy=[whiten(p) for p in P]; nT,nZ=len(T),len(Z); lib2=LIB.reshape(-1,len(W)); zz=np.arange(nZ)
    ns=np.array([len(y) for y,_ in wy]); yy=np.array([y@y+(1/GERR**2 if p['G'] and USEG else 0) for (y,_),p in zip(wy,P)]); nE=len(P); D={}; mine=np.full(nE,np.inf)
    for ai in range(len(AV)):
        for e,(y,Q) in enumerate(wy):
            q=(Q*DUST[ai]).astype(f4); M=(lib2@q.T).reshape(nT,nZ,NP,-1); y4=y.astype(f4); my=M@y4; mm=np.einsum('izpn,izpn->izp',M,M)
            if P[e]['G'] and USEG: gm=(lib2@(DUST[ai]*TG).astype(f4)).reshape(nT,nZ,NP)/(GERR*P[e]['G']); my=my+gm/GERR; mm=mm+gm*gm
            for gi in range(4):
                h=(GAL[gi]@Q.T).astype(f4); hy=h@y4; hh=(h*h).sum(1); mh=np.stack([M[:,j]@h[j] for j in range(nZ)],1)
                d,a,_,v=two(my,mm,mh,hy[None,:,None],hh[None,:,None]); d0=np.clip(hy,0,None)**2/hh
                D[ai,gi,e]=(d.astype(f4),a.astype(f4),v.astype(f4),d0); mine[e]=min(mine[e],yy[e]-d.max())
    # a pass that no model and no galaxy fits holds a stranger's light: left out for all kinds, two passes always stay
    use=np.where(mine/ns<=4)[0]
    if len(use)<min(2,nE): use=np.sort(np.argsort(mine/ns)[:min(2,nE)])
    t=np.array([P[e]['t'] for e in use]); T0=np.arange(t.min()-160,t.max()+16.1,STEP); n0=len(T0); Y=float(yy[use].sum()); n=int(ns[use].sum()); out={}
    pi=[np.rint(((te-T0)[None]/(1+Z)[:,None]-PH[0])/STEP).astype(int) for te in t]   # redshift x day of the peak
    best=np.full((nT,nZ),np.inf); arg=np.zeros((nT,nZ,3),int)
    for ai in range(len(AV)):
        for gi in range(4):
            chi=np.full((nT,nZ,n0),Y,f4); sw=np.zeros((nT,nZ,n0),f4); sa=sw.copy(); saa=sw.copy(); bad=np.zeros((nT,nZ,n0),bool)
            for e,k in enumerate(use):
                d,a,v,d0=D[ai,gi,k]; j=pi[e]; first=j<0; jj=np.clip(j,0,NP-1); zi=zz[:,None]
                dd=d[:,zi,jj]; aa=a[:,zi,jj]; vv=v[:,zi,jj]; o=OK[:,jj]
                w=1/(vv+(np.where(o,SCALE,3.)*aa)**2+1e-12); w=np.where(first[None],0,w)
                chi-=np.where(first[None],d0[:,None][None],dd); sw+=w; sa+=w*aa; saa+=w*aa*aa; bad|=(j>=NP)[None]
            chi+=saa-sa**2/np.maximum(sw,1e-30); chi[bad|(sw<=0)|(sa<=0)]=np.inf
            q=chi.argmin(2); c=np.take_along_axis(chi,q[:,:,None],2)[:,:,0]; imp=c<best; best[imp]=c[imp]; arg[imp]=np.stack([np.full(q.shape,ai),np.full(q.shape,gi),q],2)[imp]
    gl=(np.inf,)
    for ai in range(len(AV)):
        bbs=BB0*DUST[ai]
        for gi in range(4):
            for zi in range(0,nZ,5):
                tot=0;ts=[]
                for e in use:
                    y,Q=wy[e]; h=Q@GAL[gi,zi]; B=Q@bbs.T; gg=(bbs@TG)/(GERR*P[e]['G']) if P[e]['G'] and USEG else 0; d,_,_,_=two(y@B+gg/GERR,(B*B).sum(0)+gg*gg,h@B,h@y,h@h); k=int(np.argmax(d)); tot+=yy[e]-d[k]; ts.append(int(BBT[k]))
                if tot<gl[0]: gl=(tot,ai,gi,zi,ts)
    out['glow']=dict(chi2=float(gl[0]),av=float(AV[gl[1]]),gal=gl[2],z=float(Z[gl[3]]),temps=gl[4])
    for k in('Ia','II','IIn','Ibc'):
        b=np.where((KS==k)[:,None],best,np.inf); i,j=np.unravel_index(np.argmin(b),b.shape); a=arg[i,j]
        if not np.isfinite(b[i,j]): out[k]=dict(chi2=1e9); continue
        zb=b.min(0); r=Z[zb<=zb.min()+max(1,zb.min()/max(n-6,1))*4]
        out[k]=dict(chi2=round(float(b[i,j]),1),model=T[i]['name'],z=float(Z[j]),zlo=float(r.min()),zhi=float(r.max()),av=float(AV[a[0]]),gal=int(a[1]),t0=round(float(T0[a[2]]),1))
    out['n']=n; out['passes']=nE; out['used']=[int(e) for e in use]; out['pass_chi']=[round(float(x),1) for x in mine/ns]; out['snr']=[round(float(np.sqrt(max(0,yy[e]-ns[e]))),1) for e in range(nE)]; out['t']=[round(p['t'],2) for p in P]; out['stray']=[p['stray'] for p in P]; out['top']=[p['top'] for p in P]; return out
