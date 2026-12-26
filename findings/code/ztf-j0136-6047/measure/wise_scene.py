"""wise_scene.py BAND [visits]: level of the star in WISE W1/W2 before and during the fade, with the same roll trick as for SPHEREx: the halo of the bright star is fixed to the detector, the sky turns by 180 degrees between January and August.
visit stack = halo(rotated offset; cubic spline grid) * scale_v + stars (shape from field stars, flux prior) + plane_v. Target flux free per time group. Null places: the same fit with an extra source at empty ring places."""
import os; os.environ['OMP_NUM_THREADS']=os.environ['OPENBLAS_NUM_THREADS']='1'; import sys,pickle; T='./'; b=int(sys.argv[1]); PV=len(sys.argv)>2; sys.argv=[sys.argv[0]]; s=open(T+'measure/sx_scene.py').read(); exec(s[:s.index("W1B=np.array")]); import scipy.sparse as sp; from scipy.interpolate import BSpline
V=pickle.load(open(T+f'data/wise_stacks{b}.pkl','rb')); PXW=1.375; N_=65; g=np.arange(-N_,N_+1)*PXW; GX,GY=np.meshgrid(g,g); F0={1:309.54e3,2:171.787e3}[b]; uJy=F0*1e3*10**(-.4*22.5); C=pd.read_csv(T+'data/neo_stars.csv'); BX,BY=(BR[0]-A)*cd*3600,(BR[1]-B)*3600; w_='w%d'%b
# detector angle of every visit from the image headers
F=pd.read_csv(T+'data/frames.csv',dtype=dict(scan_id=str)); F['k']=F.scan_id+F.frame_num.map('{:03d}'.format); PHI={}
for v,f in F.groupby('v'):
    a=[]
    for k_ in f.k.iloc[::3]:
        try: z=np.load(f'{T}data/wise/{k_}w{b}.npz'); h=fits.Header.fromstring(bytes(z['hdr']).decode() if z['hdr'].dtype.kind=='S' else str(z['hdr'])); w=WCS(h); x0,y0=w.all_world2pix(BR[0],BR[1],0); x1,y1=w.all_world2pix(BR[0],BR[1]+30/3600,0); a.append(np.arctan2(y1-y0,x1-x0))
        except FileNotFoundError: pass
    PHI[v]=np.angle(np.mean(np.exp(1j*np.array(a))))
print('north on the detector (deg):',{v:round(float(np.degrees(p))) for v,p in PHI.items()})
allm=np.nanmean([x[0] for x in V.values()],0); st=[(r.x,r.y,r[w_]) for _,r in C.iterrows() if 10<r[w_]<14.2 and max(abs(r.x),abs(r.y))<76 and np.hypot(r.x-BX,r.y-BY)>30 and not ((np.hypot(C.x-r.x,C.y-r.y)>1)&(np.hypot(C.x-r.x,C.y-r.y)<14)&(C.w1<r.w1+3)).any()]
q=np.arange(-14,14.01,1.); QX,QY=np.meshgrid(q,q); P=[]
for x,y,m in st: z=map_coordinates(allm,[(y+QY)/PXW+N_,(x+QX)/PXW+N_],order=3); rr=np.hypot(QX,QY); z=z-np.median(z[rr>11]); P.append(z/10**(.4*(22.5-m)))
P=np.median(P,0); P[np.hypot(QX,QY)>12.5]=0; psfW=lambda dx,dy: map_coordinates(P,[dy+14,dx+14],order=3,mode='constant',cval=0.)
RI,RO,ST=14.,50.,5.; kn=np.arange(-RO-3*ST,RO+3.01*ST+ST,ST); nb=len(kn)-4; basis=lambda u: np.nan_to_num(BSpline.design_matrix(np.clip(u,kn[3]+1e-6,kn[-4]-1e-6),kn,3).toarray())
GR=[('2010',50000,56000),('2014-2021.6',56000,59450),('2022.0-2023.0',59450,60000),('2023.6',60000,60200),('2024.0',60200,61000)]
if PV: GR=[(str((pd.Timestamp('1858-11-17')+pd.Timedelta(days=V[v][2])).date()),V[v][2]-5,V[v][2]+5) for v in sorted(V)]
rb=np.hypot(GX-BX,GY-BY); reg=(rb>RI)&(rb<RO); XX,YY=GX[reg],GY[reg]; dx,dy=XX-BX,YY-BY
SX=((S.ra-A)*cd*3600).values; SY=((S.de-B)*3600).values; pf=Sp[:,6 if b==1 else 7].copy(); PRI=np.full(len(S),.35)
for i in S.index:
    j=np.hypot(C.x-SX[i],C.y-SY[i]); k_=j.idxmin()
    if j[k_]<1.5 and C.n[k_]>300 and np.hypot(SX[i]-BX,SY[i]-BY)>27: pf[i]=F0*1e3*10**(-.4*C[w_][k_]); PRI[i]=.1
use=[i for i in S.index if REAL[i] and i not in (TG,BS) and np.hypot(SX[i]-BX,SY[i]-BY)<RO+12 and pf[i]>8 and S.sb[i]>7]; vis=sorted(V); nv=len(vis); ng=len(GR); R0=np.hypot(BX,BY); t0=np.degrees(np.arctan2(-BY,-BX)); E=[]
for a in np.arange(18,350,12):
    x,y=BX+R0*np.cos(np.radians(t0+a)),BY+R0*np.sin(np.radians(t0+a)); d_=np.hypot(SX-x,SY-y)
    if not any(d_[i]<5.5 and Sp[i,5]>70 for i in S.index if REAL[i]): E.append((x,y))
nh=nb*nb; ns=len(use); cols=nh+ns+ng+ng*len(E)+3*nv; M=[]; Y=[]; W=[]; FR=[]; stars=np.array([psfW(XX-SX[i],YY-SY[i])*pf[i]/uJy for i in use]).T; tg=psfW(XX,YY); ext=[psfW(XX-x,YY-y) for x,y in E]
for n,v in enumerate(vis):
    I,wt,mj,nn,_=V[v]; c,s_=np.cos(PHI[v]-np.pi/2),np.sin(PHI[v]-np.pi/2); u_,v_=c*dx-s_*dy,s_*dx+c*dy; u_=-u_ if False else u_      # turn sky offsets into detector offsets
    B1,B2=basis(u_),basis(v_); H=(B2[:,:,None]*B1[:,None,:]).reshape(len(dx),-1); m=np.zeros((len(dx),cols)); m[:,:nh]=H; m[:,nh:nh+ns]=stars; g_=[j for j,(_,a,c_) in enumerate(GR) if a<=mj<c_][0]; m[:,nh+ns+g_]=tg
    for j,e_ in enumerate(ext): m[:,nh+ns+ng+j*ng+g_]=e_
    q0=nh+ns+ng+ng*len(E)+3*n; m[:,q0]=1; m[:,q0+1]=dx/50; m[:,q0+2]=dy/50; ok=np.isfinite(I[reg]); M.append(sp.csr_matrix(m[ok],dtype=np.float32)); Y.append(I[reg][ok]); sd=1.4826*np.nanmedian(np.abs(I[reg]-np.nanmedian(I[reg])))*0+3.0/np.sqrt(nn/16)*(1 if b==1 else 1.6); W.append(np.full(ok.sum(),1/sd**2)); FR.append(np.full(ok.sum(),n))
M=sp.vstack(M).tocsr(); Y=np.concatenate(Y); W=np.concatenate(W); FR=np.concatenate(FR); d2=np.diff(np.eye(nb),2,axis=0); Q=np.zeros((cols,cols)); Q[:nh,:nh]=1e-6*(np.kron(d2.T@d2,np.eye(nb))+np.kron(np.eye(nb),d2.T@d2))+1e-8*np.eye(nh); rhs=np.zeros(cols)
for j,i in enumerate(use): Q[nh+j,nh+j]+=1/PRI[i]**2; rhs[nh+j]+=1/PRI[i]**2
Q[np.arange(nh+ns,cols),np.arange(nh+ns,cols)]+=1e-9; lock=np.zeros(cols); lock[nh+ns+ng:nh+ns+ng+ng*len(E)]=1e7; H0=M[:,:nh].copy(); sc=np.ones(len(Y)); ww=W.copy()
for it in range(5):
    MW=M.multiply(ww[:,None]).tocsr(); N=(MW.T@M).toarray().astype(float)+Q; r_=MW.T@Y+rhs; c=np.linalg.solve(N+np.diag(lock),r_); h=M[:,:nh]@c[:nh]; res=Y-M@c; ww=1/(1/W+(.03*np.abs(h))**2); z=res*np.sqrt(ww); z/=1.4826*np.median(np.abs(z)); ww=np.where(np.abs(z)>5,ww*1e-3,ww)
    if it<4:
        for n in range(nv): k=FR==n; a=(res[k]*h[k]*ww[k]).sum()/(h[k]**2*ww[k]).sum(); sc[k]*=1+np.clip(a,-.2,.2)
        M=sp.hstack([sp.diags(sc)@H0,M[:,nh:]]).tocsr().astype(np.float32)
chi=1.4826*np.median(np.abs(res*np.sqrt(ww))); f=c[nh+ns:nh+ns+ng]*uJy; base=np.ones(cols,bool); base[nh+ns+ng:nh+ns+ng+ng*len(E)]=False; C_=np.linalg.inv(N[np.ix_(base,base)]); er=np.sqrt(np.diag(C_)[nh+ns:nh+ns+ng])*uJy*max(chi,1); X_=[]
for j in range(len(E)): kp=base.copy(); kp[nh+ns+ng+j*ng:nh+ns+ng+(j+1)*ng]=True; ix=np.flatnonzero(kp); c2=np.linalg.solve(N[np.ix_(ix,ix)],r_[ix]); X_.append(c2[np.searchsorted(ix,nh+ns+ng+j*ng):][:ng]*uJy)
X_=np.array(X_)
if PV:
    np.save(T+f'data/wise_null_visits{b}.npy',X_); pre=np.array([56000<a+5<59450 for _,a,_ in GR]); ch=f-np.median(f[pre]); Xc=X_-np.median(X_[:,pre],1)[:,None]; t=pd.DataFrame(dict(date=[g_[0] for g_ in GR],mjd=[g_[1]+5 for g_ in GR],band=b,flux=f,fit_err=er,change=ch,sys=1.4826*np.median(np.abs(Xc-np.median(Xc,0)),0),sys_sd=Xc.std(0),null_med=np.median(Xc,0))); t.to_csv(T+f'data/wise_scene_visits{b}.csv',index=False); print(t.round(0).to_string()); print('pre-fade scatter of change',ch[pre].std().round(1)); sys.exit()
print(f'W{b}: chi {chi:.2f}, {ns} stars, {len(E)} empty places; expected photosphere {PRE(3.35 if b==1 else 4.6):.0f} uJy'); 
for j,(n,_,_) in enumerate(GR): d=X_[:,j]-X_[:,1]; print(f'  {n}: target {f[j]:.0f} +- {er[j]:.0f} (fit), empty places median {np.median(X_[:,j]):.0f} sd {X_[:,j].std():.0f};  change against 2014-2021.6: {f[j]-f[1]:+.0f}, empty places sd {d.std():.0f}')
np.savez(T+f'data/wise_scene{b}.npz',f=f,er=er,X=X_)
