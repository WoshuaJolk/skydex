# spec.py: spectra as one linear Gaussian problem with calibration errors; fast, takes any list of data sets
import sys,os; sys.dont_write_bytecode=True; sys.path.insert(0,'work/second_analysis')
import lib
from lib import EM,NE,SIG,AP
from dust import *
from emu import *
LD_='work/nocut/'; GM=1.476625; KE=np.where((EM>(.33 if WIDE else .75))&(EM<9.))[0]; EK=EM[KE]; SG=SIG[KE]
XO=['0405680201','0694030101','0722090101']
KN=np.array([.5,.75,1.0,1.25,1.6,2.1,2.8,3.7,5.0,8.0])
SHAPE=dict(mos=np.array([.10,.10,.10,.05,.03,.03,.03,.03,.03,.10]),acis=np.array([.10,.10,.10,.05,.05,.05,.05,.05,.05,.10]))
LEVEL=dict(mos1=.03,mos2=.03,acis=.054,pnd=.02); GAIN=dict(mos1=.010,mos2=.010,pnd=.0125)   # keV; acis: 0.5% of the energy
COMMON=(.10,.05); BLUR=.02
XB=((0.,.7,.20),(.7,.95,.175),(.95,1.2,.10),(1.2,1.5,.05))   # extra pn errors of camera_test (keV, keV, size)
WG='work/camera_test/rmf_wing/'
def cls(s):   # dust-loss class of a spectrum: (camera blur, circle radius, background region)
    if s.cam.startswith('rgs') or getattr(s,'nobkg',False): return ('mos1',s.rext,('none',))
    if s.cam=='acis': return ('acis',2.5,('strip',((12.,42.),(14.,44.)),5/60))
    if s.obs=='0722190201': return ('pn',s.rext,('circ',173))
    return ('pn',s.rext,('circ',235)) if s.cam.startswith('pn') else ('mos1',s.rext,('ann',90,200))
def dee(cam,Rap):   # change of ln(encircled energy) for a King slope steeper by 0.05
    r0,a=KG['pn' if cam.startswith('pn') else 'acis' if cam=='acis' else 'mos1']; f=lambda a: 1-(1+(Rap/r0)**2)**(1-a); return np.log(f(a+.05)/f(a))
class LossEmu:
    """loss curves of every class from Psi"""
    def __init__(s,Q,keys):
        s.keys=keys; P=psi(Q); s.e={}; x=np.log(EL); l=np.log(np.clip(EK,EL[0],EL[-1])); s.A=np.array([np.interp(l,x,np.eye(len(EL))[i]) for i in range(len(EL))])*(1/EK**2)
        for k in keys:
            Y=np.array([loss(q,*k) for q in Q])*EL**2; n=len(Q)*4//5; t=Poly(P[:n],Y[:n],npc=9,deg=2,lam=1e-6,log=False); r=np.abs((t(P[n:])-Y[n:])/EL**2); s.err=np.r_[r.max(0)[[0,2,4,7,10]],r.std(0)[[0,2,4,7,10]]]; s.e[k]=Poly(P,Y,npc=9,deg=2,lam=1e-6,log=False)
    def __call__(s,P): return [s.e[k](P)@s.A for k in s.keys]
def zlg(M,R):
    q=np.maximum(1-2*GM*M/R,1e-3); return 1/np.sqrt(q)-1,np.log10(1.32712e26*M/(R*1e5)**2/np.sqrt(q))
MLOW=np.round(np.arange(.30,.5999,.05),2)
def planes(s,L,Ms,M0):
    """spectra of masses Ms made from the table's plane M0 (same surface gravity, energies moved by the redshift ratio, area R^2)"""
    j=int(np.argmin(abs(s.M-M0))); z0,g0=zlg(s.M[j],s.R); good=(s.R>2.75*GM*s.M[j])&(g0>=13.65)&(g0<=14.95)&(L[len(s.T)//2,j,:,100]>-60); R0=s.R[good]; g0=g0[good]; z0=z0[good]; o=np.full((len(s.T),len(Ms),len(s.R),L.shape[-1]),np.log(1e-30),np.float32); lE=np.log(EM)
    for a,M in enumerate(Ms):
        z,g=zlg(M,s.R)
        for c,R in enumerate(s.R):
            if g[c]<g0.min()-1e-9 or g[c]>g0.max()+1e-9: continue
            Rp=np.interp(-g[c],-g0,R0); i=int(np.clip(np.searchsorted(R0,Rp)-1,0,len(R0)-2)); w=(Rp-R0[i])/(R0[i+1]-R0[i]); zp=zlg(s.M[j],Rp)[0]
            n=0.
            for ii,ww in ((i,1-w),(i+1,w)):   # each node is moved with its own redshift
                q=L[:,j,np.where(good)[0][ii]]-np.log(lib.W); x=lE+np.log((1+z[c])/(1+z0[ii])); p=np.interp(np.log(EM),np.log(EM),np.arange(len(EM))); k=np.clip(np.interp(x,lE,p),0,len(EM)-1.001); kk=k.astype(int); u=k-kk
                n=n+ww*(q[:,kk]*(1-u)+q[:,kk+1]*u-2*np.log(R0[ii]))
            o[:,a,c]=n+2*np.log(R)+np.log(lib.W)
    return o
def extend(s,L):
    X=planes(s,L,MLOW,s.M[0]); s.M=np.r_[MLOW,s.M]; return np.concatenate([X,L],1)[...,KE]
class Atm:
    def __init__(s,f):
        z=np.load(f); s.T,s.M,s.R=z['Ts'],z['Ms'],z['Rs']; s.L=extend(s,np.log(np.maximum(z['C'],1e-30)).astype(np.float32)); s.n=(len(s.T),len(s.M),len(s.R)); s.F=s.L.reshape(-1,len(KE))
    def __call__(s,T,M,R):
        ax=[]
        for v,g in ((T,s.T),(M,s.M),(R,s.R)): a=np.clip((v-g[0])/(g[1]-g[0]),0,len(g)-1.0001); i=a.astype(int); ax.append((i,a-i))
        o=0
        for a in (0,1):
            for b in (0,1):
                for c in (0,1):
                    w=(ax[0][1] if a else 1-ax[0][1])*(ax[1][1] if b else 1-ax[1][1])*(ax[2][1] if c else 1-ax[2][1]); o=o+w[:,None].astype(np.float32)*s.F[((ax[0][0]+a)*s.n[1]+ax[1][0]+b)*s.n[2]+ax[2][0]+c]
        return np.exp(o.astype(float))
class Spectra:
    def __init__(s,sp,pncorr=None,cs=1.0,extra_cols=None,xpn=False,perfect=(),bkerr=.04):
        """sp: list of lib.Spec. pncorr: function(E keV)->factor that multiplies the pn full-frame response (counts seen / counts expected)"""
        s.xpn,s.perfect,s.bkerr=xpn,perfect,bkerr; s.sp=sp; s.keys=sorted(set(cls(x) for x in sp),key=str); s.k=[s.keys.index(cls(x)) for x in sp]; cat=lambda f: np.concatenate([f(x) for x in sp])
        s.S=cat(lambda x:x.S); s.aB=cat(lambda x:x.al*x.B); s.vb=cat(lambda x:x.vb); s.net=s.S-s.aB; s.em=cat(lambda x:x.em); s.idx=np.concatenate([[i]*len(x.S) for i,x in enumerate(sp)])
        s.R=[]
        for x in sp:
            f=np.ones(len(x.em)) if (pncorr is None or x.cam!='pn' or x.obs=='0722190201') else pncorr(x.em)
            s.R.append(x.R[:,KE]*f[:,None])
        s.nb=cat(lambda x: x.R@(AP['0.6']*1.45e-4*{50:0.9,40:0.75,37.5:0.7}.get(x.rext,0.)*np.exp(-2.5*SIG))); s.cs=cs; s.N=len(s.S)
        s.RR=np.zeros((s.N,len(s.keys)*len(KE)));
        for i,x in enumerate(sp): s.RR[s.idx==i,s.k[i]*len(KE):(s.k[i]+1)*len(KE)]=s.R[i]
        s.cam=np.array([x.cam+('SW' if x.obs=='0722190201' else '') for x in sp])[s.idx]
    def stack(s,F,K):  # F: batch x KE unabsorbed-by-dust photons ; K: list of losses per class
        return np.concatenate([F*np.exp(-k) for k in K],1)
    def counts(s,ff): return ff@s.RR.T+s.nb
    def build(s,ff,net=None):
        """freeze the error matrix at the reference spectrum ff (1 x n) and compress"""
        net=s.net if net is None else net; m=s.counts(ff)[0]; m=np.maximum(m,1e-3); s.mref=m; v=m+s.aB+s.vb; cols=[]
        nk=~np.isin(s.cam,list(s.perfect))*1.
        for c in sorted(set(s.cam)):
            if c in s.perfect: continue
            q=(s.cam==c)*1.; cols.append(LEVEL[c]*q); l=np.log(np.clip(s.em,KN[0],KN[-1])); lk=np.log(KN); ks=SHAPE['acis' if c=='acis' else 'mos']
            for i in range(len(KN)): cols.append(q*np.interp(l,lk,np.eye(len(KN))[i])*ks[i])
            g=np.zeros(s.N)
            for i,x in enumerate(s.sp):
                if s.cam[s.idx==i][0]==c: k=s.k[i]; n=len(KE); g[s.idx==i]=x.dR[:,KE]@ff[0,k*n:(k+1)*n]
            cols.append(q*g/m*(s.em if c=='acis' else GAIN[c]/.005))
            if c!='acis': cols.append(q*BLUR)
        xm=nk*(s.cam!='acis')
        cols+=[COMMON[0]*xm,COMMON[1]*xm*np.log(s.em/2.2)]; B=np.array(cols).T*m[:,None]*s.cs
        X=[(s.idx==i)*s.bkerr*s.aB for i in range(len(s.sp))]
        if s.xpn: X+=[m*((s.cam==c)&(s.em>=a)&(s.em<b))*e for c in ('pnd',) for a,b,e in XB]
        s.X=BB=np.array([x for x in X if np.any(x)] or [np.zeros(s.N)]).T; s.B=B; s.V0=np.diag(v)+BB@BB.T; Lc=np.linalg.cholesky(s.V0); W=np.linalg.solve(Lc,np.eye(s.N))
        d=W@(net-s.nb); G=W@s.RR; U,S,Vt=np.linalg.svd(G,full_matrices=False); r=(S>S[0]*3e-6).sum(); r=min(r,140); U=U[:,:r]; s.Z=(S[:r,None]*Vt[:r]).T
        P,lam,_=np.linalg.svd(W@B,full_matrices=False); s.lam=lam**2; s.d2=d@d; s.Ud=U.T@d; s.perp=s.d2-s.Ud@s.Ud; s.Pd=P.T@d; s.PU=P.T@U; s.W=W; s.d=d; s.ld0=2*np.log(np.diag(Lc)).sum()
    def chi(s,ff,ls):
        """returns chi2 with calibration errors, ln det (ls = ln of the inflation of all calibration errors)"""
        z=ff@s.Z; r=s.Ud-z; c0=s.perp+(r*r).sum(1); p=s.Pd-z@s.PU.T; g=np.exp(2*ls)[:,None]*s.lam; return c0-(p*p*g/(1+g)).sum(1),np.log1p(g).sum(1)+s.ld0,c0
def star(o,inst,tag,emin,emax,wing):
    if not(wing and inst=='pn'): return lib.star(o,inst,tag,emin,emax)
    p=lib.RED+o+'/spec/'+inst+'_'+tag; rext={'a':50,'r40':40,'r20':20}[tag]
    s=lib.load(p+'_src.pha',p+'_bkg.pha',WG+f'{o}_pn_{tag}_wing.rmf',p+'.arf',inst,o[-10:]+'_'+inst+'_'+tag+'w',emin,emax,rext=rext); s.obs=o; s.tag=tag; return s
def wing(R,a,E0=75.):
    """move the share a of every photon's channels (5 eV) down by an exponential loss of mean E0 eV"""
    from scipy.signal import fftconvolve
    k=np.arange(0,241)*5.; ex=np.exp(-k/E0); ex/=ex.sum(); return (1-a)*R+a*fftconvolve(R[:,::-1],ex[None],axes=1)[:,:R.shape[1]][:,::-1]
MOSW={}   # camera -> (share, scale) of an extra wing in the MOS responses (variant)
XAREA=False   # MOS areas without ESA's empirical corrections (variant)
def mos(o,inst,emin,emax,tag='r20'):
    p=lib.RED+o+'/spec/'+inst+'_'+tag; f=os.path
    if not f.exists(p+'_src.pha'): return None
    arf=LD_+f'arfx/{o}_{inst}_r20.arf' if XAREA else p+'.arf'; key=(p+'.rmf',arf)
    if key in lib._rc: del lib._rc[key]
    R=lib.comp(*key)
    if inst in MOSW: lib._rc[key]=(wing(R[0],*MOSW[inst]),)+R[1:]
    x=lib.load(p+'_src.pha',p+'_bkg.pha',p+'.rmf',arf,inst,o[-10:]+'_'+inst,emin,emax,rext=20); x.obs=o; x.tag=tag; return x
def pnd(o,emin,emax):
    p='work/camera_test/sp/'+o+'_pn_d20'; key=(p+'.rmf',p+'.arf')
    if key not in lib._rc:
        R=lib.comp(*key)
        if o!='0694030101': lib._rc[key]=(wing(R[0],.104),)+R[1:]
    x=lib.load(p+'_src.pha',p+'_bkg.pha',p+'.rmf',p+'.arf','pn',o+'_pnd',emin,emax,rext=20); x.cam='pnd'; x.obs=o; x.tag='d20'; return x
STRIP=([0.3,1.0,1.5,2.5,4.0,6.4,12],[0.985,0.98,0.977,0.972,0.965,0.955,0.94])   # second_analysis: blur loss of the strip, the arf has none
def cc(emin,emax):
    x=lib.cha(emin,emax); h=np.interp(EM,*STRIP); x.R=x.R*h; x.dR=x.dR*h; x.rext=2.5; return x
SETS=dict(B1=('mos1','mos2'),B2=('mos1','mos2','acis'),B3=('mos1','mos2','acis','pnd'),M1=('mos1',),M2=('mos2',),CC=('acis',),PD=('pnd',),M1C=('mos1','acis'),M2C=('mos2','acis'))
def data(st,emin,emax):
    o=[]
    for c in SETS[st]: o+=[cc(emin,emax)] if c=='acis' else [pnd(q,emin,emax) for q in XO] if c=='pnd' else [y for y in (mos(q,c,emin,emax) for q in XO) if y is not None]
    return o
def fake(rmf,arf,exp,cam,name,rext,obs,emin=1.,emax=5.,ph=None,bfrac=.02,arfmul=None):
    """a planned observation: response from files, exposure in s; ph = photons on EM grid before rmf (for binning and background)"""
    lo,hi,M,e0,e1=lib.dense_rmf(rmf); from astropy.io import fits; a=fits.open(arf)['SPECRESP'].data; A=np.interp(.5*(lo+hi),.5*(a['ENERG_LO']+a['ENERG_HI']),a['SPECRESP'].astype(float))
    if arfmul is not None: A=A*arfmul(.5*(lo+hi))
    k=(hi>lib.E[0])&(lo<lib.E[-1]); ov=np.minimum(hi[k][:,None],lib.E[None,1:])-np.maximum(lo[k][:,None],lib.E[None,:-1]); ov[ov<0]=0; R=((ov/lib.W[None,:]).T@(M*A[:,None])[k]).astype(float)*exp
    c=ph@R; ec=.5*(e0+e1); i,n=np.searchsorted(ec,emin),np.searchsorted(ec,emax); ed=[i]
    for j in range(i+1,n):
        if e1[j-1]-e0[ed[-1]]>=lib.fwhm(cam if cam=='acis' else cam[:2] if cam[:2]=='pn' else 'mos1',ec[ed[-1]])/3 and c[ed[-1]:j].sum()>=30: ed.append(j)
    ed[-1]=n; ed=np.array(ed); f=lambda q: np.add.reduceat(q[...,:n],ed[:-1],axis=-1)
    x=lib.Spec(); x.name=name; x.cam=cam; x.rext=rext; x.exp=exp; x.al=1.; x.R=f(R).T; x.S=f(c); x.B=x.S*bfrac; x.S=x.S+x.B; x.vb=x.B*.1; x.net=x.S-x.B; x.elo,x.ehi=e0[ed[:-1]],e1[ed[1:]-1]; x.em=.5*(x.elo+x.ehi)
    sh=max(1,int(round(.005/(e1[100]-e0[100])))); g=lambda s: np.add.reduceat(np.roll(R,s,axis=1)[:,:n],ed[:-1],axis=-1); x.dR=((g(sh)-g(-sh))/2*(.005/(sh*(e1[100]-e0[100])))).T; x.obs=obs; x.tag=name; x.nobkg=False; return x
def extra(src,bkg,rmf,arf=None,cam='rgs',name='extra',emin=1.0,emax=1.9,rext=30.,nobkg=True,mincts=20,obs='extra'):
    """any other spectrum (OGIP files). arf=None: the matrix already holds the area. cam: name of its own set of calibration errors. rext: radius (arcsec) for the dust loss. nobkg: no halo light in its background region"""
    if arf is None:
        lo,hi,M,e0,e1=lib.dense_rmf(rmf); k=(hi>lib.E[0])&(lo<lib.E[-1]); ov=np.minimum(hi[k][:,None],lib.E[None,1:])-np.maximum(lo[k][:,None],lib.E[None,:-1]); ov[ov<0]=0; lib._rc[(rmf,None)]=((ov/lib.W[None,:]).T@M[k],e0,e1)
    x=lib.load(src,bkg,rmf,arf,cam,name,emin,emax,mincts=mincts,rext=rext); x.obs=obs; x.tag=name; x.nobkg=nobkg; return x
def pntable(f):
    """pn correction from a text table: energy in keV, factor = counts seen / counts expected; 1 outside the table"""
    t=np.loadtxt(f); return lambda e: np.interp(e,t[:,0],t[:,1],left=1.,right=1.)
def grating(src,bkg,rmf,cam='rgs1',name='rgs',emin=1.0,emax=1.9,rext=30.,mincts=25,minw=.02,obs='extra',gain=.0005):
    """RGS first order as written by rgsproc / ESA's archive (energy falls with channel, scales per channel, area inside the matrix). gain: energy-scale error in keV"""
    from astropy.io import fits
    lo,hi,M,e0,e1=lib.dense_rmf(rmf); e0,e1=np.minimum(e0,e1),np.maximum(e0,e1); o=np.argsort(e0); M=M[:,o].astype(float); e0,e1=e0[o],e1[o]
    h,b=fits.open(src)['SPECTRUM'],fits.open(bkg)['SPECTRUM']; g=lambda t,c: np.asarray(t.data[c],float)[o] if c in t.columns.names else np.full(len(o),float(t.header.get(c,1.)))
    S,B=g(h,'COUNTS'),g(b,'COUNTS'); q=(g(h,'QUALITY') if 'QUALITY' in h.columns.names else np.zeros(len(o)))==0; aS,bS,aB,bB=g(h,'AREASCAL'),g(h,'BACKSCAL'),g(b,'AREASCAL'),g(b,'BACKSCAL')
    ex=h.header['EXPOSURE']; q&=(bS>0)&(bB>0)&(aS>0)&(aB>0); al=np.where(q,ex*aS*bS/np.where(q,b.header['EXPOSURE']*aB*bB,1.),0.); S,B=S*q,B*q
    k=(hi>lib.E[0])&(lo<lib.E[-1]); ov=np.minimum(hi[k][:,None],lib.E[None,1:])-np.maximum(lo[k][:,None],lib.E[None,:-1]); ov[ov<0]=0; R=((ov/lib.W[None,:]).T@M[k])*(ex*aS*q)
    ec=.5*(e0+e1); i,n=np.searchsorted(ec,emin),np.searchsorted(ec,emax); ed=[i]
    for j in range(i+1,n):
        if e1[j-1]-e0[ed[-1]]>=minw and S[ed[-1]:j].sum()>=mincts: ed.append(j)
    ed[-1:]=[n] if len(ed)>1 else [ed[-1],n]; ed=np.array(ed); f=lambda a: np.add.reduceat(a[...,:n],ed[:-1],axis=-1)
    x=lib.Spec(); x.name=name; x.cam=cam; x.rext=rext; x.exp=ex; x.S=f(S); x.B=f(al*B); x.al=1.; x.vb=np.maximum(f(al**2*B),f(al*q).clip(1e-9)/(ed[1:]-ed[:-1])*f(al*q)/np.maximum(f(q*1.),1)); x.net=x.S-x.B; x.R=f(R).T; x.elo,x.ehi=e0[ed[:-1]],e1[ed[1:]-1]; x.em=.5*(x.elo+x.ehi)
    d=np.gradient(R/np.maximum(e1-e0,1e-9),ec,axis=1)*(-gain)*(e1-e0); x.dR=f(d).T; x.obs=obs; x.tag=name; x.nobkg=True; return x
