"""sx_null.py BAND: as sx_scene.py, and then the same fit with one extra free test source at empty places on the ring at the target's distance from the bright star (false-signal distribution), and with single catalogued stars set free (flux check). Appends to data/sx_null.csv. SPHEREx scene fit. In each wavelength band all frames (3 passes; the sky is turned by 180 degrees between August and January, the bright star's halo is fixed to the detector) are fitted together:
pixel = scale_f * halo(detector offset from the bright star; cubic spline grid) + sum of stars (SPHEREx star shape, catalogue places, flux prior from PS1+2MASS colours) + sky_f.  Target flux free, no prior."""
import os; os.environ['OMP_NUM_THREADS']=os.environ['OPENBLAS_NUM_THREADS']='1'; import sys; T='./'; src=open(T+'measure/sx_phot.py').read(); exec(src[:src.index('def run(fn)')])
from scipy.interpolate import BSpline; import scipy.sparse as sp
# star spectra: PS1 z,y + 2MASS where clean, else the colour relation of 7 clean field stars (z-J=.332(g-i)+.818, z-H=.514(g-i)+1.165, z-K=.689(g-i)+1.078; scatter .09,.17,.17); beyond K: K-W1=0.10, W1-W2=0
Sp=[]; pm=pd.read_csv(T+'data/ps1mean60.csv').replace(-999,np.nan); pm=pm[pm.nDetections>=5]
for i in S.index:
    q=np.hypot((pm.raMean-S.ra[i])*cd,pm.decMean-S.de[i])*3600; j=q.idxmin(); m=pm.loc[j] if q[j]<.05 else None; f=np.full(8,np.nan)
    if m is not None and np.isfinite(m.gMeanPSFMag-m.iMeanPSFMag) and np.isfinite(m.zMeanPSFMag) and (not np.isfinite(S.K[i]) or S.sb[i]<22):
        gi=m.gMeanPSFMag-m.iMeanPSFMag; z=m.zMeanPSFMag; J_,H_,K_=z-(.332*gi+.818),z-(.514*gi+1.165),z-(.689*gi+1.078); f[0]=3631e6*10**(-.4*m.iMeanPSFMag); f[1]=3631e6*10**(-.4*z); f[2]=f[1]*1.13; f[3:6]=[1594e6*10**(-.4*J_),1024e6*10**(-.4*H_),666.7e6*10**(-.4*K_)]
    elif np.isfinite(S.K[i]): f[:3]=S.a[i]*bbnu(np.array([.752,.866,.962]),S.t[i]); f[3:6]=[1594e6*10**(-.4*S.J[i]),1024e6*10**(-.4*S.H[i]),666.7e6*10**(-.4*S.K[i])]
    elif m is not None and np.isfinite(m.zMeanPSFMag): z=m.zMeanPSFMag; f[:6]=[3631e6*10**(-.4*(z+.25)),3631e6*10**(-.4*z),3631e6*10**(-.4*(z-.15)),1594e6*10**(-.4*(z-1.3)),1024e6*10**(-.4*(z-1.9)),666.7e6*10**(-.4*(z-2.1))]
    else: f[:6]=S.a[i]*bbnu(np.array([.752,.866,.962,1.235,1.662,2.159]),S.t[i])
    f[6]=f[5]*10**(.04)*309.54/666.7; f[7]=f[5]*10**(.04)*171.8/666.7; Sp.append(f)
Sp=np.array(Sp); S['K22']=Sp[:,5]
ga=pd.read_csv(T+'data/gaia90.tsv',sep='\t',comment='#')[2:].apply(pd.to_numeric,errors='coerce'); REAL=np.array([(np.hypot((ga.RA_ICRS-S.ra[i])*cd,ga.DE_ICRS-S.de[i]).min()*3600<.7) or np.isfinite(S.K[i]) for i in S.index])      # catalogue junk near bright stars: keep only stars also in Gaia or 2MASS
def pred(i,l): return np.exp(np.interp(np.log(l),np.log(SED_L),np.log(Sp[i])))
W1B=np.array([.752,.866,.962,1.235,1.662,2.159,3.35,4.6]); FB=np.array([3631e6*10**(-.4*8.95),3631e6*10**(-.4*8.75),3631e6*10**(-.4*8.6),1594e6*10**(-.4*7.45),1024e6*10**(-.4*6.8),666.7e6*10**(-.4*6.65),309.5e6*10**(-.4*6.55),171.8e6*10**(-.4*6.5)]); FBr=lambda l: np.exp(np.interp(np.log(l),np.log(W1B),np.log(FB)))
BANDS=[(.75,.9),(.9,1.12),(1.12,1.27),(1.27,1.42),(1.42,1.6),(1.6,1.9),(1.9,2.42),(2.42,3.0),(3.0,3.83),(3.83,4.1),(4.1,4.42),(4.42,4.7),(4.7,5.02)]
BSEL=BANDS[int(sys.argv[1])] if len(sys.argv)>1 and sys.argv[1].isdigit() else None
def frames(lo,hi):
    O=[]
    for r in R_.values():
        if not (lo<=r['lam']<hi): continue
        O.append(r)
    return O
FL=sorted(glob.glob(T+'data/sx/*.pkl')); R_={}
for fn in FL:
    r=pickle.load(open(fn,'rb')); d=r['det']; w=WCS(fits.Header.fromstring(r['hdr'])); xs,ys=w.all_world2pix(S.ra.values,S.de.values,0,quiet=True); bx,by=w.all_world2pix(BR[0],BR[1],0,quiet=True); xi,yi=min(max(int(r['x']),0),2039),min(max(int(r['y']),0),2039); r['lam']=cal(d)[3][min(yi//8,254),min(xi//8,254)]; r['om']=cal(d)[4][min(yi//8,254),min(xi//8,254)]*23.5044
    if BSEL and not (BSEL[0]<=r['lam']<BSEL[1]): continue
    r['fx'],r['fy']=xs-r['xi'],ys-r['yi']; r['bx'],r['by']=float(bx)-r['xi'],float(by)-r['yi']; r['ep']=0 if r['mjd']<60960 else 1 if r['mjd']<61170 else 2; r['ok']=((r['fl']&MASK)==0)&np.isfinite(r['im']); r['jac']=None; r['w']=w; r['im']=r['im'].astype(float); del r['hdr']; R_[fn]=r
RI,RO=2.4,8.5; ST=1.0; kn=np.arange(-RO-3*ST,RO+3.01*ST+ST,ST)
def basis(u): return np.nan_to_num(BSpline.design_matrix(np.clip(u,kn[3]+1e-6,kn[-4]-1e-6),kn,3).toarray())
nb=len(kn)-4
def scene(lo,hi,extra=None,plant=0.,tshape='flat',perpass=False,verbose=False,prior=.35,drop=None):
    """extra: list of sky offsets (arcsec from the bright star) for additional unconstrained test sources; plant: uJy added at the first of them. returns dict"""
    F=frames(lo,hi); lm=np.median([r['lam'] for r in F]); pf=np.array([pred(i,lm) for i in S.index]); use=[i for i in S.index if REAL[i] and i not in (TG,BS) and S.sb[i]<65 and pf[i]>12 and S.sb[i]>7]; ne=len(extra) if extra else 0; nt=3 if perpass else 1; A_,y_,w_,fr=[],[],[],[]
    cols=nb*nb+len(use)+nt+ne+len(F)
    for n,r in enumerate(F):
        far=np.hypot(X-r['bx'],Y-r['by']); u=r['ok']&(far>RI)&(far<RO); dx,dy=(X-r['bx'])[u],(Y-r['by'])[u]
        if u.sum()<60: continue
        Bx,By=basis(dx),basis(dy); H=(By[:,:,None]*Bx[:,None,:]).reshape(len(dx),-1)*r.get('s',1.)*FBr(r['lam'])/FBr(lm); M=np.zeros((len(dx),cols)); M[:,:nb*nb]=H; q=nb*nb
        P=lambda fx,fy: psf(r['det'],r['x'],r['y'],X[u]-fx,Y[u]-fy)
        for j,i in enumerate(use):
            if np.hypot(r['fx'][i]-r['bx'],r['fy'][i]-r['by'])<RO+3.5: M[:,q+j]=P(r['fx'][i],r['fy'][i])*pred(i,r['lam'])
        q+=len(use); tp=P(r['fx'][TG],r['fy'][TG]); M[:,q+(r['ep'] if perpass else 0)]=tp; q+=nt; D=r['im'][u]*r['om']
        for j in range(ne):
            ex,ey=extra[j]; x_,y_y=r['w'].all_world2pix(BR[0]+ex/cd/3600,BR[1]+ey/3600,0,quiet=True); pp=P(float(x_)-r['xi'],float(y_y)-r['yi']); M[:,q+j]=pp
            if j==0 and plant: D=D+plant*pp
        q+=ne; M[:,q+n]=1.; v=r['ok']&(far>9); sd=1.4826*np.median(np.abs(r['im'][v]-np.median(r['im'][v])))*r['om']*.7 if v.sum()>30 else 40.; A_.append(sp.csr_matrix(M,dtype=np.float32)); y_.append(D); w_.append(np.full(len(dx),1/sd**2)); fr.append(np.full(len(dx),n))
    M=sp.vstack(A_).tocsr(); del A_; y=np.concatenate(y_); w=np.concatenate(w_); fr=np.concatenate(fr); nh=nb*nb
    # priors: weak smoothness on the halo grid, star fluxes 1 +- prior (dimensionless), sky free
    Q=np.zeros((cols,cols)); d2=np.diff(np.eye(nb),2,axis=0); K=np.kron(d2.T@d2,np.eye(nb))+np.kron(np.eye(nb),d2.T@d2); Q[:nh,:nh]=K*SM+1e-9*np.eye(nh); rhs=np.zeros(cols); 
    for j in range(len(use)): Q[nh+j,nh+j]+=1/prior**2; rhs[nh+j]+=1/prior**2
    Q+=np.diag(np.r_[np.zeros(nh+len(use)),np.full(cols-nh-len(use),1e-10)]); ie=nh+len(use)+nt; Qe=np.zeros(cols); Qe[ie:ie+ne]=1e6; fsys=.06; var0=1/w; ww=w.copy(); H0=M[:,:nh].copy(); sc=np.ones(len(y))
    for it in range(4):
        MW=M.multiply(ww[:,None]).tocsr(); N=(MW.T@M).toarray().astype(float)+Q; c=np.linalg.solve(N+np.diag(Qe),MW.T@y+rhs); res=y-M@c; h=M[:,:nh]@c[:nh]; ww=1/(var0+(fsys*np.abs(h))**2); z=res*np.sqrt(ww); ww=np.where(np.abs(z)>5,ww*1e-3,ww)
        for n in range(len(F)):                                       # per-frame halo scale
            k=fr==n
            if k.sum()>60 and it<3: g_=(res[k]*h[k]*ww[k]).sum()/(h[k]**2*ww[k]).sum(); g_=np.clip(g_,-.3,.3); sc[k]*=1+g_
        if it<3: M=sp.hstack([sp.diags(sc)@H0,M[:,nh:]]).tocsr().astype(np.float32)
    ex=[]; RR=M.multiply(ww[:,None]).tocsr().T@y+rhs
    if ne:
        it0=nh+len(use)+nt; keep0=np.ones(cols,bool); keep0[it0:it0+ne]=False
        for j in range(ne):
            kp=keep0.copy(); kp[it0+j]=True; ix=np.flatnonzero(kp); N2=N[np.ix_(ix,ix)]; b2=RR[ix]; c2=np.linalg.solve(N2,b2); jj=int(np.flatnonzero(ix==it0+j)[0]); C2=np.linalg.inv(N2); ex.append((c2[jj],C2[jj,jj]**.5,c2[nh+len(use)]))
        Q1=N.copy(); st=[]
        for j,i in enumerate(use):
            if 13<S.sb[i]<48 and pf[i]>60: N3=N[np.ix_(np.flatnonzero(keep0),np.flatnonzero(keep0))].copy(); N3[nh+j,nh+j]-=1/prior**2; b3=RR[keep0]; b3[nh+j]-=1/prior**2; c3=np.linalg.solve(N3,b3); st.append((i,pf[i],c3[nh+j]*pf[i],np.linalg.inv(N3)[nh+j,nh+j]**.5*pf[i],S.sb[i]))
        ix=np.flatnonzero(keep0); c0=np.linalg.solve(N[np.ix_(ix,ix)],RR[ix]); T0=c0[nh+len(use)]; return dict(lam=lm,nf=len(F),t=T0,ex=ex,st=st)
    chi=np.median(np.abs(res*np.sqrt(1/(var0+(fsys*np.abs(h))**2))))*1.4826; C=np.linalg.inv(N); it0=nh+len(use); fl=c[it0:it0+nt+ne]; er=np.sqrt(np.diag(C)[it0:it0+nt+ne])*max(chi,1)
    return dict(lam=lm,nf=len(F),t=fl[:nt],et=er[:nt],x=fl[nt:],ex=er[nt:],chi=chi,stars=[(i,c[nh+j]) for j,i in enumerate(use)],use=use,pred=pf)
SM=1e-6
BANDS=[(.75,.9),(.9,1.12),(1.12,1.27),(1.27,1.42),(1.42,1.6),(1.6,1.9),(1.9,2.42),(2.42,3.0),(3.0,3.83),(3.83,4.1),(4.1,4.42),(4.42,4.7),(4.7,5.02)]
if __name__=='__main__':
    R0=np.hypot((A-BR[0])*cd*3600,(B-BR[1])*3600); t0=np.degrees(np.arctan2((B-BR[1]),(A-BR[0])*cd)); lo,hi=BSEL; lm=(lo+hi)/2; SX=((S.ra-BR[0])*cd*3600).values; SY=((S.de-BR[1])*3600).values; E=[]
    for a in np.arange(18,350,12):
        x,y=R0*np.cos(np.radians(t0+a)),R0*np.sin(np.radians(t0+a)); q=np.hypot(SX-x,SY-y); 
        if not any(q[i]<5.5 and pred(i,2.2)>70 for i in S.index if REAL[i]): E.append((x,y,a))
    o=scene(lo,hi,extra=[(x,y) for x,y,_ in E]); e=np.array([z[0] for z in o['ex']]); s_=1.4826*np.median(np.abs(e-np.median(e))); r=pd.DataFrame([dict(band=f'{lo}-{hi}',lam=o['lam'],n=o['nf'],kind='null',pa=E[j][2],f=e[j],err=o['ex'][j][1],t_with=o['ex'][j][2],pred=0) for j in range(len(E))]+[dict(band=f'{lo}-{hi}',lam=o['lam'],n=o['nf'],kind='star',pa=sb,f=f,err=er,t_with=np.nan,pred=p) for i,p,f,er,sb in o['st']]+[dict(band=f'{lo}-{hi}',lam=o['lam'],n=o['nf'],kind='target',pa=0,f=o['t'],err=np.nan,t_with=np.nan,pred=PRE(o['lam']))]); fn=T+'data/sx_null.csv'; r.to_csv(fn,mode='a',header=not __import__('os').path.exists(fn),index=False)
    w=[f/p for i,p,f,er,sb in o['st'] if p>200]; print(f"{lo:.2f}-{hi:.2f} target {o['t']:.0f} (pre {PRE(o['lam']):.0f}); {len(e)} empty places: median {np.median(e):.0f}, robust sd {s_:.0f}, sd {e.std():.0f}, range {e.min():.0f}..{e.max():.0f}; free stars >200 uJy: {len(w)} median ratio {np.median(w) if w else np.nan:.2f} sd {np.std(w) if w else np.nan:.2f}",flush=True)
