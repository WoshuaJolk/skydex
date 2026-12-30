"""Star table, background stars (Gaia and TRILEGAL) and the folded 10.10 d dip for TRICERATOPS."""
import sys,types,os,glob,pickle,time,numpy as np,threading
sys.path.insert(0,"./scripts"); from trload import tr
os.chdir("./fpp")
from triceratops.funcs import query_TRILEGAL,save_trilegal
RA,DEC=295.2123127,40.2881483; out={}
def star():
    t0=time.time()
    try: o=tr.target(ID=5111964,sectors=np.array([]),search_radius=4,mission="Kepler",ra=RA,dec=DEC); out["s"]=o; print("star table",round(time.time()-t0),"s",o.trilegal_fname,flush=True)
    except Exception as e: print("star table FAILED",repr(e)[:300],flush=True)
def tri():
    t0=time.time()
    try: u=query_TRILEGAL(RA,DEC,verbose=0); f=save_trilegal(u,5111964); print("TRILEGAL",round(time.time()-t0),"s",f,flush=True)
    except Exception as e: print("TRILEGAL FAILED",repr(e)[:300],flush=True)
T=[threading.Thread(target=star,daemon=True),threading.Thread(target=tri,daemon=True)]; [t.start() for t in T]
from astropy.io import fits
from kclean import join
R=[]
for f in sorted(glob.glob("data/iris/hlsp*005111964-q*_lc.fits")):
    d=fits.getdata(f,1); t=np.asarray(d["TIME"],float); y=np.asarray(d["FLUX"],float); g=np.isfinite(t)&np.isfinite(y)&(y!=0); R.append((int(f.split("-q")[1][:2]),t[g],y[g]))
t,z,e,q=join(R,1.5)
for nm,P,T0,P2,T2 in (("new",10.10355,6.316,4.88677,.962),("known",4.88677,.962,10.10355,6.316)):
    d=(t-T0+P/2)%P-P/2; g=(np.abs((t-T2+P2/2)%P2-P2/2)>.09)&(np.abs(d)<.3); w=e[g]**-2.; k=np.floor((d[g]+.3)/.015).astype(int); W=np.bincount(k,w,40); x=np.bincount(k,w*d[g],40)/W; y=np.bincount(k,w*z[g],40)/W; o=np.abs(x)>.1; y=y-np.average(y[o],weights=W[o]); s=W**-.5; print(nm,"bins",len(x),"formal error %.0f ppm, scatter outside the dip %.0f ppm"%(1e6*np.median(s),1e6*y[o].std())); print(np.round(1e6*y).astype(int).tolist()); np.savez(f"fold_{nm}.npz",x=x,y=1+y,s=max(np.median(s),y[o].std()),P=P)
[t.join(75) for t in T]
if "s" in out:
    S=out["s"].stars; print(S[["ID","Tmag","GAIAmag","mass","rad","Teff","plx","ebv","logg","sep (arcsec)","params_estimated"]].to_string()); pickle.dump(out["s"],open("target.pkl","wb"))
print(os.listdir("."))
