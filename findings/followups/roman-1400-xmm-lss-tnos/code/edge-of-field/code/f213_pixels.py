"""F213 pixel test as written in PREREG.md (31 Dec 09:58 UTC)."""
import json,sys,numpy as np,asdf,warnings; warnings.filterwarnings("ignore"); from scipy.spatial import cKDTree
import follow as W
X,T,st,order=W.X,W.T,W.st,W.order; Z=W.Z; xp,yp=Z["x_psf"],Z["y_psf"]; import glob
C=json.load(open("full/A2_m.json")); name=lambda r:r["pub"][0] if r["pub"] else ("E1" if r["ra"]<34 else "E2"); IM={}
def img(f):
    if f not in IM:
        a=asdf.open(f"img/{f}_cal.asdf",lazy_load=True,memmap=False); r=a["roman"]; g=lambda v:np.array(getattr(v,"value",v)); d=g(r["data"]).astype(float); q=g(r["dq"]); IM[f]=(d,(q&1)>0); print("  image",f[8:],d.shape,"median %.3f"%np.nanmedian(d),"flagged %.3f"%IM[f][1].mean())
    return IM[f]
SG=0.85  # pixels, Gaussian weight for the F213 star image
def flux(d,bad,x,y,n=6):
    i,j=int(round(x)),int(round(y))
    if not(12<=i<d.shape[1]-12 and 12<=j<d.shape[0]-12): return np.nan
    s=d[j-10:j+11,i-10:i+11]; b=bad[j-10:j+11,i-10:i+11]; yy,xx=np.mgrid[-10:11,-10:11]; rr=np.hypot(xx-(x-i),yy-(y-j)); bg=np.nanmedian(s[(rr>5)&~b]); g=np.exp(-rr**2/2/SG**2)*(rr<4)*~b
    if b[rr<1.2].any(): return np.nan
    return np.nansum((s-bg)*g)/np.sum(g*g)
allT=cKDTree(np.c_[T["x"],T["y"]])
res={}
for r in C:
    nm=name(r)
    if nm not in("E1","E2","RXL0217"): continue
    t,x,y,s=[np.array(r[k]) for k in("t","px","py","s")]; S=W.sols(t,x,y,s); b=min(S,key=lambda q:q[0]); P=[]; print("==",nm)
    for i,e in enumerate(X):
        if e["epoch"] not in(9,10): continue
        px,py=W.at(b,e["t"]); q=W.tan_poly(e)
        if abs(px-q[:,0].mean())>700 or abs(py-q[:,1].mean())>700 or not W.inside(q,np.array([px]),np.array([py]))[0]: continue
        j=order[st[i]:st[i+1]]; rr=np.hypot(T["x"][j]-px,T["y"][j]-py); k=j[(rr<60)&(T["psf_flux"][j]>10*T["psf_flux_err"][j])]; u,v=(T["x"][k]-px)/60,(T["y"][k]-py)/60; A=np.c_[np.ones(len(k)),u,v,u*u,u*v,v*v]; ok=np.ones(len(k),bool)
        for _ in range(4): cx=np.linalg.lstsq(A[ok],xp[k][ok],rcond=None)[0]; cy=np.linalg.lstsq(A[ok],yp[k][ok],rcond=None)[0]; dv=np.hypot(xp[k]-A@cx,yp[k]-A@cy); ok=dv<max(3*np.median(dv),.05)
        f=lambda dx,dy,cx=cx,cy=cy:(np.array([1,dx/60,dy/60,(dx/60)**2,dx*dy/3600,(dy/60)**2])@cx,np.array([1,dx/60,dy/60,(dx/60)**2,dx*dy/3600,(dy/60)**2])@cy)
        d,bad=img(e["file"]); m=k[(T["psf_flux"][k]>20*T["psf_flux_err"][k])&(T["sharpness"][k]>.3)&(abs(T["psf_gof"][k])<3)]
        zp=[T["psf_flux"][a]/flux(d,bad,xp[a],yp[a]) for a in m]; zp=np.nanmedian(zp); fx=[q for q in allT.query_ball_point([px,py],.3) if T["ep"][q]<9]; print("   %s t %.3f pix %.1f %.1f  stars for mapping %d rms %.3f px  nJy per count %.1f from %d stars; other-epoch sources within 0.3 arcsec: %s"%(e["file"][8:],e["t"],*f(0,0),ok.sum(),dv[ok].std(),zp,len(m),[(int(T["ep"][q]),round(float(T["psf_flux"][q]/T["psf_flux_err"][q]),1),round(float(np.hypot(T["x"][q]-px,T["y"][q]-py)),2)) for q in fx])); P.append((d,bad,f,zp,px,py))
    one=lambda dx,dy:[p[3]*flux(p[0],p[1],*p[2](dx,dy)) for p in P]
    F=np.array(one(0,0)); g=np.random.default_rng(7); B=[]
    while len(B)<400:
        a,q=g.uniform(0,2*np.pi),np.sqrt(g.uniform(4,144)); dx,dy=q*np.cos(a),q*np.sin(a)
        if any(allT.query([p[4]+dx,p[5]+dy])[0]<.35 for p in P): continue
        B.append(one(dx,dy))
    B=np.array(B); M=np.nanmean(B,1); n=(np.nanpercentile(M,84)-np.nanpercentile(M,16))/2; sn1=(np.nanpercentile(B,84,axis=0)-np.nanpercentile(B,16,axis=0))/2; v=np.nanmean(F); print("   single fluxes nJy",F.round(0),"noise each",sn1.round(0),"| mean %.0f nJy, blank median %.0f noise %.0f => S/N %.1f, AB %.2f | blanks at or above it: %d of 400"%(v,np.nanmedian(M),n,(v-np.nanmedian(M))/n,31.4-2.5*np.log10(max(v,1)),(M>=v).sum()))
