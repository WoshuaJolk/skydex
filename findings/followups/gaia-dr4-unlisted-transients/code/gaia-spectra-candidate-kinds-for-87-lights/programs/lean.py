"""The same arithmetic as fit.fit() with a tenth of the memory: the dust steps one after another, the models in pieces, the library read from a file. This one was used."""
import sys,os; sys.dont_write_bytecode=True
H=os.path.dirname(os.path.abspath(__file__)); K=H; sys.path.insert(0,K); os.chdir(K)
import numpy as np,fit as F
f4=np.float32; two=F.two; fn=os.path.join(H,'LIB.npy')
if not os.path.exists(fn): np.save(fn,F.LIB)
F.LIB=np.load(fn,mmap_mode='r')
T,Z,AV,NP,PH,STEP,W,OK,KS,TG,DUST,GAL,BB0,BBT,GERR,SCALE,USEG=F.T,F.Z,F.AV,F.NP,F.PH,F.STEP,F.W,F.OK,F.KS,F.TG,F.DUST,F.GAL,F.BB0,F.BBT,F.GERR,F.SCALE,F.USEG
PIECE=7
def one(P,e,y,Q,ai,yy,want=True):
    "all models of one pass at one dust step: what fit() keeps in D[ai,:,e], and the smallest misfit"
    nT,nZ=len(T),len(Z); q=(Q*DUST[ai]).astype(f4); y4=y.astype(f4); g=(DUST[ai]*TG).astype(f4); G=P[e]['G'] if USEG else None; h=[(GAL[gi]@Q.T).astype(f4) for gi in range(4)]; my=np.empty((nT,nZ,NP),f4); mm=my.copy(); mh=[my.copy() for _ in h]
    for i in range(0,nT,PIECE):
        L=np.asarray(F.LIB[i:i+PIECE]); n=len(L); L=L.reshape(-1,len(W)); M=(L@q.T).reshape(n,nZ,NP,-1); a=M@y4; b=np.einsum('izpn,izpn->izp',M,M)
        if G: gm=(L@g).reshape(n,nZ,NP)/(GERR*G); a=a+gm/GERR; b=b+gm*gm
        my[i:i+n],mm[i:i+n]=a,b
        for gi in range(4): mh[gi][i:i+n]=np.stack([M[:,j]@h[gi][j] for j in range(nZ)],1)
    o=[]; mi=np.inf
    for gi in range(4):
        hy=h[gi]@y4; hh=(h[gi]*h[gi]).sum(1); d,a,_,v=two(my,mm,mh[gi],hy[None,:,None],hh[None,:,None]); d0=np.clip(hy,0,None)**2/hh; mh[gi]=None; o.append((d.astype(f4),a.astype(f4),v.astype(f4),d0)); mi=min(mi,yy[e]-d.max())
    return o,mi
def fit(P):
    if len(P)>F.MAXP: P=sorted(P,key=lambda p:-p['y'].sum()/np.sqrt((p['s']**2).sum()))[:F.MAXP]
    P=sorted(P,key=lambda p:p['t']); wy=[F.whiten(p) for p in P]; nT,nZ=len(T),len(Z); zz=np.arange(nZ); ns=np.array([len(y) for y,_ in wy]); yy=np.array([y@y+(1/GERR**2 if p['G'] and USEG else 0) for (y,_),p in zip(wy,P)]); nE=len(P); mine=np.full(nE,np.inf); use=np.arange(nE); known=False
    while True:      # first with all passes; if one of them is a stranger's light, once more without it
        t=np.array([P[e]['t'] for e in use]); T0=np.arange(t.min()-160,t.max()+16.1,STEP); n0=len(T0); Y=float(yy[use].sum()); n=int(ns[use].sum()); out={}
        pi=[np.rint(((te-T0)[None]/(1+Z)[:,None]-PH[0])/STEP).astype(int) for te in t]; best=np.full((nT,nZ),np.inf); arg=np.zeros((nT,nZ,3),int)
        for ai in range(len(AV)):
            D={}
            for e in use: D[e],mi=one(P,e,*wy[e],ai,yy); mine[e]=mine[e] if known else min(mine[e],mi)
            for gi in range(4):
                chi=np.full((nT,nZ,n0),Y,f4); sw=np.zeros((nT,nZ,n0),f4); sa=sw.copy(); saa=sw.copy(); bad=np.zeros((nT,nZ,n0),bool)
                for e,k in enumerate(use):
                    d,a,v,d0=D[k][gi]; j=pi[e]; first=j<0; jj=np.clip(j,0,NP-1); zi=zz[:,None]; dd=d[:,zi,jj]; aa=a[:,zi,jj]; vv=v[:,zi,jj]; o=OK[:,jj]
                    w=1/(vv+(np.where(o,SCALE,3.)*aa)**2+1e-12); w=np.where(first[None],0,w); chi-=np.where(first[None],d0[:,None][None],dd); sw+=w; sa+=w*aa; saa+=w*aa*aa; bad|=(j>=NP)[None]
                chi+=saa-sa**2/np.maximum(sw,1e-30); chi[bad|(sw<=0)|(sa<=0)]=np.inf
                q=chi.argmin(2); c=np.take_along_axis(chi,q[:,:,None],2)[:,:,0]; imp=c<best; best[imp]=c[imp]; arg[imp]=np.stack([np.full(q.shape,ai),np.full(q.shape,gi),q],2)[imp]
        if known: break
        u=np.where(mine/ns<=4)[0]
        if len(u)<min(2,nE): u=np.sort(np.argsort(mine/ns)[:min(2,nE)])
        known=True
        if len(u)==nE: break
        use=u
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
