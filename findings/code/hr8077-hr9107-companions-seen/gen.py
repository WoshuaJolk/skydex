"""gen.py NAME files cals X0 Y0 lam scale [lo hi order]: general version of comp3 + side for any star. Mix of all comparison stars as reference; map peaks; fit; planted stars; side; comparison stars as targets."""
from fast import *; import side_fn as S
name,ts,cs,X0,Y0,lam,px=sys.argv[1],sys.argv[2].split(','),sys.argv[3].split(','),float(sys.argv[4]),float(sys.argv[5]),float(sys.argv[6])*1e-9,float(sys.argv[7]); lo,hi,order=(float(sys.argv[8]),float(sys.argv[9]),int(sys.argv[10])) if len(sys.argv)>8 else (.2,.75,6)
F=Fit(fc(px=px/1e3,lam=lam),lo,hi,order); m=F.m; B0=F.B; fl=lambda Z:Z-np.median(Z[R>(.49 if lam>7e-7 else .66)]); mg=lambda r:-2.5*np.log10(max(r,1e-5))
P={k:fl(load([k]))[m] for k in cs}; P={k:v/np.median(v) for k,v in P.items()}; TT={k:fl(load([k]))[m] for k in ts}; tt=sum(TT.values())
def setup(ref):
    Cm=np.exp(np.mean([np.log(np.maximum(P[k],1e-9)) for k in ref],0)); X=[B0]+[(lambda d:d-B0@(B0.T@d)/len(d))(P[k]/Cm)[:,None] for k in ref[:-1]]; q=np.linalg.qr(np.column_stack(X))[0]; F.B=q*np.sqrt(len(q)); return Cm
nz=lambda z:z/np.median(z); fr=lambda x,y,r:1+r*r+2*r*np.cos(2*np.pi*(F.u*x+F.v*y)); s0=np.hypot(X0,Y0); a0=np.arctan2(Y0,X0)
def amp(y,x0,y0):
    r=0.; k=np.ones(len(y)); c=np.cos(2*np.pi*(F.u*x0+F.v*y0))
    for it in range(8):
        g=1+r*r+2*r*c; A=F.B*g[:,None]; L=F.B@F.lin(A,y,k); M=np.column_stack([A,L*(2*r+2*c)]); W=M*k[:,None]; s=np.linalg.solve(W.T@W,W.T@((y-L*g)*k))[-1]; r+=s; k=F.ring(y-L*(1+r*r+2*r*c))
        if abs(s)<1e-6: break
    return r
print('==',name,'expected at (%.1f, %.1f) px'%(X0,Y0),'lam',lam,'refs',len(cs)); Cm=setup(cs); y=nz(tt/Cm); d=y-F.B@F.lin(F.B,y,np.ones(len(y))); print('   scatter of the ratio %.3f'%(1.48*np.median(abs(d))))
g=np.arange(-20,20.01,.5); X,Y=np.meshgrid(g,g); rr=np.hypot(X,Y); half=(rr>5.)&(rr<18)&((Y>0)|((Y==0)&(X>0)))
def peaks(y,n=4):
    A=F.amap(y,g); pk=[]
    for j in np.argsort(-np.where(half,A,-9).ravel())[:600]:
        if all(np.hypot(X.ravel()[j]-a,Y.ravel()[j]-b)>2.2 for a,b,_ in pk): pk.append((float(X.ravel()[j]),float(Y.ravel()[j]),round(float(A.ravel()[j]),4)))
        if len(pk)>=n: break
    return pk,A
pk,A=peaks(y); np.save(D+'map_%s.npy'%name.replace(' ',''),A); print('   strongest peaks 5-18 px:',pk,'noise %.4f'%(1.48*np.median(abs(A[half]))))
for k,v in TT.items(): print('   file',k,peaks(nz(v/Cm),3)[0])
an=a0+np.pi*np.arange(2,34)/36; r=amp(y,X0,Y0); off=np.array([amp(y,s0*np.cos(a),s0*np.sin(a)) for a in an]); print('   r at the expected place %.4f; 32 other angles %.4f +- %.4f, largest %.4f'%(r,off.mean(),off.std(),off.max()))
p=F.run(y,X0,Y0,.02); print('   free fit from there: x %.2f y %.2f r %.4f (%.2f mag), length %.2f'%(*p,mg(p[2]),np.hypot(*p[:2])))
yc=nz(y/fr(*p)) if r>off.max() and np.hypot(p[0]-X0,p[1]-Y0)<1.5 else y; off=np.array([amp(yc,s0*np.cos(a),s0*np.sin(a)) for a in an])   # own companion divided out before planting
for R0 in (.03,.02,.0125):
    z=np.array([amp(nz(yc*fr(s0*np.cos(a),s0*np.sin(a),R0)),s0*np.cos(a),s0*np.sin(a)) for a in an]); top=0
    for a in an[::4]: q=peaks(nz(yc*fr(s0*np.cos(a),s0*np.sin(a),R0)),1)[0][0]; e=min(np.hypot(q[0]-s0*np.cos(a),q[1]-s0*np.sin(a)),np.hypot(q[0]+s0*np.cos(a),q[1]+s0*np.sin(a))); top+=e<1
    print('   planted r %.4f (%.2f mag): comes back %.4f +- %.4f; strongest peak of the map in %d of %d; above the largest unplanted value in %.0f%%'%(R0,mg(R0),z.mean(),z.std(),top,len(an[::4]),100*(z>off.max()).mean()))
print('   comparison stars, r at the same place / strongest peak:',end=' ')
for k in cs: C=setup([j for j in cs if j!=k]); w=nz(P[k]/C); q=peaks(w,1)[0][0]; print(k[9:14],round(float(amp(w,X0,Y0)),4),q,end='; ')
print(); q=(p[0],p[1]) if p[2]>.012 else (X0,Y0)
if lam>7e-7: S.go(name,ts,cs,'r',q,lo,min(hi,.6))
