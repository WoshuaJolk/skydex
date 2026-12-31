"""For each accepted chain: predicted place in every exposure of the full table (all 11 epochs), nearest catalogue source, expected S/N. Prediction: range over all bound solutions within chi2 +9."""
import json,sys,numpy as np; sys.path.insert(0,"code"); import freedist as F
from freedist import *; from load import tan
from link import ARC
Z=np.load("full/t.npz"); T={k:Z[k] for k in("x","y","img","psf_flux","psf_flux_err","psf_gof","sharpness","warning_flags")}; X=json.load(open("full/t_exp.json")); C=json.load(open(sys.argv[1])); order=np.argsort(T["img"],kind="stable"); st=np.searchsorted(T["img"][order],np.arange(len(X)+1))
from plant import tan_poly,inside
def sols(t,x,y,s):
    """list of (chi2, function of time -> x, y)"""
    tr=t.mean(); O0=roman(tr); PO=-(roman(t)-O0); Xm,Ym=x/ARC,y/ARC; r0u=LOS+Xm.mean()*EA+Ym.mean()*ED; c0=chi2_curve(t,x,y,s); out=[]
    for D in np.exp(np.linspace(np.log(max(GRID[c0<=c0.min()+30].min()*.97,.5)),np.log(GRID[c0<=c0.min()+30].max()*1.03),60)):
        r=O0+D*r0u; R=np.sqrt(r@r); a=-GM/R**3*r; ve=np.sqrt(2*GM/R)
        for fr in np.linspace(-.9,.9,13):
            dt=t-tr; h=.5*dt**2; z=D+h*(a@LOS)+PO@LOS+fr*ve*dt; bx=Xm*z-h*(a@EA)-PO@EA; by=Ym*z-h*(a@ED)-PO@ED; w=1/s*(D/z); A=np.c_[np.ones(len(t)),dt]*w[:,None]; px=np.linalg.lstsq(A,bx*w,rcond=None)[0]; py=np.linalg.lstsq(A,by*w,rcond=None)[0]
            if np.hypot(px[1],py[1])>ve*np.sqrt(1-fr**2): continue
            c=(((bx-px[0]-px[1]*dt)*w)**2+((by-py[0]-py[1]*dt)*w)**2).sum()*(ARC/D)**2; out.append((c,D,fr,px,py,a,O0,tr,ve))
    return out
def at(S,tt):
    c,D,fr,px,py,a,O0,tr,ve=S; dt=tt-tr; P=-(roman(tt)-O0); h=.5*dt**2; z=D+h*(a@LOS)+P@LOS+fr*ve*dt; return ((px[0]+px[1]*dt+h*(a@EA)+P@EA)/z*ARC,(py[0]+py[1]*dt+h*(a@ED)+P@ED)/z*ARC)
D_=json.load(open("full/dp.json")); sig=D_["sigma"] if "sigma" in D_ else None
if __name__=="__main__":
    for r in C:
        if r["pub"] and "all" not in sys.argv: continue
        t,x,y,s=[np.array(r[k]) for k in("t","px","py","s")]
        for drop in [None]+(r["epochs"] if "loeo" in sys.argv else []):
            ep=np.array(r["ep"]) if isinstance(r["ep"],list) else None; k=np.ones(len(t),bool) if drop is None else ep!=drop
            S=sols(t[k],x[k],y[k],s[k]); m=min(q[0] for q in S); S=[q for q in S if q[0]<=m+9*max(1,m/max(2*k.sum()-6,1))]; b=min(S,key=lambda q:q[0]); print("==",r["pub"] or "NEW","%.3f %.3f"%(r["ra"],r["dec"]),"without epoch",drop,"best D %.1f"%b[1],"chi2 %.1f"%b[0]); mine=set(r["file"])
            for i,e in enumerate(X):
                px,py=at(b,e["t"]); q=tan_poly(e)
                if abs(px-q[:,0].mean())>700 or abs(py-q[:,1].mean())>700 or not inside(q,np.array([px]),np.array([py]))[0]: continue
                if drop is not None and e["epoch"]!=drop: continue
                P=np.array([at(z,e["t"]) for z in S]); w=np.ptp(P,axis=0); j=order[st[i]:st[i+1]]; dd=np.hypot(T["x"][j]-px,T["y"][j]-py); o=np.argsort(dd)[:1]; g=j[o[0]] if len(o) else None
                print("   ep",e["epoch"],"t %.3f"%e["t"],e["file"][8:],"in chain" if e["file"] in mine else "        ","range %.2f x %.2f"%tuple(w),"nearest %.3f"%dd[o[0]] if g is not None else "", "S/N %.1f mag %.2f gof %.1f sh %.2f"%(T["psf_flux"][g]/T["psf_flux_err"][g],31.4-2.5*np.log10(max(T["psf_flux"][g],1e-3)),T["psf_gof"][g],T["sharpness"][g]) if g is not None and dd[o[0]]<max(.3,w.max()) else "")
