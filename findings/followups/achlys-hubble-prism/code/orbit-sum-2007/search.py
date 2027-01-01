"""Five-visit orbit sum. frames -> primary removed -> amplitude maps per visit -> ln(mean likelihood over bound orbits), controls by random sky rotation per visit."""
import numpy as np, psf
from geom import sample
n=29; STEP=.0225; R=.60
g=np.arange(-R,R+1e-9,STEP); ng=len(g); GE,GN=np.meshgrid(g,g,indexing="ij"); IN=(np.hypot(GE,GN)<R-.02)&(np.hypot(GE,GN)>.07)
A0,SA=.0075,.0035                                                   # moon/primary: published 5.0 +- 0.3 mag, our own 2005 measurement 5.5; wide prior covers both
LAM={"F606W":([520,560,600,640,680],[.9,1,1,1,.8]),"F814W":([740,780,820,860,900],[1,1,.9,.7,.4])}
CAMS={k:psf.Cam(.0455,*v,n) for k,v in LAM.items()}
yy,xx=np.mgrid[:n,:n]-(n-1)/2
class Data:
    """frames/var0/mask [f,n,n]; filt, visit [f]; CD [f,2,2] pixel->(E,N) arcsec"""
    def __init__(s,frames,var0,mask,filt,visit,CD,verbose=False):
        s.fr=frames; s.v0=var0; s.filt=np.array(filt); s.vis=np.array(visit); s.CD=np.array(CD); s.mask=mask.copy(); nf=len(frames)
        s.res=np.zeros_like(frames); s.sig=np.zeros_like(frames); s.fits={}; s.T=[]; s.flux=np.zeros(nf); s.pos=np.zeros((nf,2))
        for fl in CAMS:
            i=np.where(s.filt==fl)[0]; cam=CAMS[fl]
            for k in range(3):                                      # fit, mask hits brighter than any allowed moon, fit again
                ft=psf.fit(cam,frames[i],var0,s.mask[i],its=14 if k==0 else 6,verbose=verbose); F=ft["q"][:,2]
                if k==2: break
                sg=np.sqrt(var0+np.clip(ft["model"]-ft["q"][:,3][:,None,None],0,None)*(1+.05**2*np.clip(ft["model"],0,None)))
                s.mask[i]&=(frames[i]-ft["model"])<4*sg+.0035*F[:,None,None]
            assert np.isfinite(ft['chi2']) and ft['chi2']<20 and s.mask[i].mean()>.85, ('primary fit failed',fl,ft['chi2'],s.mask[i].mean())
            s.fits[fl]=(i,ft); s.res[i]=frames[i]-ft["model"]; s.flux[i]=F; s.pos[i]=ft["q"][:,:2]
            star=ft["model"]-ft["q"][:,3][:,None,None]; s.sig[i]=np.sqrt(var0+np.clip(star,0,None)+(.03*np.clip(star,0,None))**2)
        s.chi=[s.fits[f][1]["chi2"] for f in s.fits]
        s.PS={}                                                     # fine PSF for moon templates
        for f in range(nf):
            i,ft=s.fits[s.filt[f]]; k=np.where(i==f)[0][0]; cam=CAMS[s.filt[f]]; opd=np.tensordot(ft["z"],cam.Z,1)+ft["q"][k,4]*cam.Z[1]; iv=np.linalg.inv(s.CD[f])
            s.PS[f]=(cam,opd,iv)
            T=np.zeros((IN.sum(),n*n),np.float32)
            for j,(e,nn) in enumerate(zip(GE[IN],GN[IN])): d=iv@[e,nn]; T[j]=cam.image(opd,s.pos[f,0]+d[0],s.pos[f,1]+d[1]).ravel()
            s.T.append(T*s.flux[f])
    def moon(s,f,e,nn):
        cam,opd,iv=s.PS[f]; d=iv@[e,nn]; return s.flux[f]*cam.image(opd,s.pos[f,0]+d[0],s.pos[f,1]+d[1])
    def clean(s,extra=None,pattern=True):
        """residuals after the fit; fixed-pattern residual of the OTHER visits removed (same filter, scaled by flux)"""
        r=s.res.copy()
        if extra is not None:
            for fl,(i,ft) in s.fits.items(): r[i]+=psf.absorb(ft,extra[i])
        u=np.where(s.mask,r,0)/s.flux[:,None,None]; out=r.copy()
        for f in range(len(r) if pattern else 0):
            o=(s.filt==s.filt[f])&(s.vis!=s.vis[f]); w=s.mask[o]; c=np.clip(u[o],-.02,.02); cnt=w.sum(0)
            out[f]-=s.flux[f]*np.where(cnt>=4,c.sum(0)/np.maximum(cnt,1),0)
        return out
    def maps(s,extra=None,pattern=True):
        r=s.clean(extra,pattern); nf=len(r); A=np.zeros((nf,IN.sum())); D=np.zeros_like(A)
        for f in range(nf):
            w=(s.mask[f]/s.sig[f]**2*(np.hypot(xx,yy)>1.0)).ravel()/1.3      # 1.3: noise of the subtracted mean
            D[f]=(s.T[f]**2)@w; A[f]=(s.T[f]@(w*r[f].ravel()))/np.maximum(D[f],1e-9)
        V=np.unique(s.vis); MA=np.zeros((len(V),ng,ng)); MD=np.zeros_like(MA)
        for k,v in enumerate(V):
            i=np.where(s.vis==v)[0]; low=np.clip(np.sort(A[i],0)[1],0,.015).astype(np.float32)   # second lowest of the four images
            for f in i:                                             # single pixels that no moon of that brightness can make (cosmic rays) are dropped, place by place
                w=(s.mask[f]/s.sig[f]**2*(np.hypot(xx,yy)>1.0)).ravel().astype(np.float32)/1.3; M=low[:,None]*s.T[f]; x=r[f].ravel().astype(np.float32); sg=s.sig[f].ravel().astype(np.float32)
                W=w*(np.abs(x-M)<4*sg+.5*M); D[f]=(s.T[f]**2*W).sum(1); A[f]=(s.T[f]*W)@x/np.maximum(D[f],1e-9)
            med=np.median(A[i],0); c=3/np.sqrt(np.maximum(D[i],1e-9)); a=np.clip(A[i],med-c,med+c)
            MD[k][IN]=D[i].sum(0); MA[k][IN]=(a*D[i]).sum(0)/np.maximum(D[i].sum(0),1e-9)
        rr=np.hypot(GE,GN); z=MA*np.sqrt(MD)                        # measured scatter in rings, all visits together, never below 1
        edges=np.arange(.07,R+.05,.045); cen=[];sc=[]
        for a,b in zip(edges[:-1],edges[1:]):
            m=IN&(rr>=a)&(rr<b)
            if m.sum()>6: cen.append((a+b)/2); sc.append(max(1.,1.4826*np.median(np.abs(z[:,m]))))
        k=np.interp(rr,cen,sc); s.scale=(cen,sc); return MA,MD/k**2
def lookup(M,o):
    """bilinear; outside the map 0. o [v,N,2]"""
    out=np.zeros(o.shape[:2],np.float32)
    for v in range(len(M)):
        x=(o[v,:,0].astype(np.float32)+np.float32(R))/np.float32(STEP); y=(o[v,:,1].astype(np.float32)+np.float32(R))/np.float32(STEP); ok=(x>0)&(y>0)&(x<ng-1.01)&(y<ng-1.01); x,y=x[ok],y[ok]; i=x.astype(int); j=y.astype(int); x=x-i; y=y-j; m=M[v].astype(np.float32)
        out[v,ok]=(m[i,j]*(1-x)+m[i+1,j]*x)*(1-y)+(m[i,j+1]*(1-x)+m[i+1,j+1]*x)*y
    return out
def lnL(N,Dt): return .5*(N+A0/SA**2)**2/(Dt+1/SA**2)-A0**2/(2*SA**2)-.5*np.log1p(Dt*SA**2)
def stat(MA,MD,orb,full=False):
    Q=[(lookup(MA*MD,o),lookup(MD,o)) for o in np.array_split(orb,max(1,orb.shape[1]//100000),1)]; n_=np.concatenate([a for a,_ in Q],1); d_=np.concatenate([b for _,b in Q],1); L=lnL(n_.sum(0),d_.sum(0)); m=L.max(); S=m+np.log(np.exp(L-m).mean())
    return (S,L,n_/np.sqrt(np.maximum(d_,1e-9))) if full else S
def rot(o,ang):
    c,s=np.cos(ang).astype(np.float32),np.sin(ang).astype(np.float32); return np.stack([o[...,0]*c[:,None]+o[...,1]*s[:,None],-o[...,0]*s[:,None]+o[...,1]*c[:,None]],-1)
def nullboth(MA,MD,orb,k,rng,ghost=None):
    out=[]
    for _ in range(k): r=both(MA,MD,rot(orb,rng.uniform(0,2*np.pi,len(MA))),ghost); out.append([r['SA'],r['nA'],r['B'][0] if r['B'] else 0,r['B'][2] if r['B'] else 0])
    return out
def nulls(MA,MD,orb,k,rng): return np.array([stat(MA,MD,rot(orb,rng.uniform(0,2*np.pi,len(MA)))) for _ in range(k)])
def blank(MA,pos):
    """maps with the best orbit's places (0.13" discs: the whole image of a moon) emptied: the null then holds only what is not the candidate"""
    M=MA.copy()
    for v in range(len(M)): M[v][np.hypot(GE-pos[v,0],GN-pos[v,1])<.13]=0
    return M
RR=np.hypot(GE,GN); ZONE=IN&(RR>.11)&(RR<.56)
def peaks(MA,MD,lo=3.,ghost=None):
    """local maxima per visit: list of (S/N, visit, E, N, ratio). ghost: per-visit map (same grid) of the fixed detector pattern seen on Quaoar, in ratio; a peak with more than half its light there is refused"""
    out=[]
    for v in range(len(MA)):
        z=np.where(ZONE,MA[v]*np.sqrt(MD[v]),0); L=z>lo
        for ax in(0,1):
            for k in(1,-1): L&=z>=np.roll(z,k,ax)
        for i,j in zip(*np.where(L)):
            if ghost is None or ghost[v][i,j]<.5*MA[v][i,j]: out.append((float(z[i,j]),v,float(GE[i,j]),float(GN[i,j]),float(MA[v][i,j])))
    return sorted(out,reverse=True)
def doorB(MA,MD,orb,n_z,pk):
    """strongest peak that has an orbit through 2005 (within 0.05") on which every other visit is seen (S/N>=2.5) or not in conflict (not more than 2.5 sigma below the same brightness).
    returns (S/N, visit, number of other visits with S/N>=2.5 on that orbit, orbit index) of the best peak or None"""
    for s,v,e,n,a in pk[:6]:
        k=np.where((orb[v,:,0]-e)**2+(orb[v,:,1]-n)**2<.05**2)[0]
        if not len(k): continue
        a=min(max(a,.0025),.015); d=lookup(np.sqrt(MD),orb[:,k]); z=n_z[:,k]; o=np.arange(len(MA))!=v
        ok=((z>=2.5)|(z>=a*d-2.5))[o].all(0)
        if not ok.any(): continue
        kk=k[ok]; zz=z[:,ok]; seen=(zz[o]>=2.5).sum(0); q=np.where(seen==seen.max())[0]; b=q[np.clip(zz[:,q],None,8).sum(0).argmax()]; return s,v,int(seen[b]),int(kk[b])
    return None
def both(MA,MD,orb,ghost=None):
    """both doors on one data set"""
    S_,L,z=stat(MA,MD,orb,True); b=int(L.argmax()); B=doorB(MA,MD,orb,z,peaks(MA,MD,ghost=ghost)); return dict(SA=float(S_),bA=b,nA=int((z[:,b]>=2).sum()),B=B)
def verdict(r,TA,TB):
    """'recovered' : door A (sum>TA, >=3 visits at S/N>=2) or door B with a second visit on the same orbit; 'seen once' : door B with no second visit; else 'nothing'. Second value: orbit index"""
    if r["SA"]>TA and r["nA"]>=3: return "recovered",r["bA"]
    if r["B"] and r["B"][0]>TB: return ("recovered" if r["B"][2]>=1 else "seen once"),r["B"][3]
    return "nothing",r["bA"]
def ghost_maps(CDs,file):
    """fixed light pattern around Quaoar (ratio, detector frame), turned to the sky of each Achlys visit"""
    q=np.load(file); out=[]
    for cd in CDs:
        o=np.einsum("ij,jkl->ikl",q["CD"]@np.linalg.inv(cd),np.array([GE,GN])); out.append(lookup(q["ghost"][None],o.reshape(2,-1).T[None]).reshape(ng,ng))
    return np.array(out)
