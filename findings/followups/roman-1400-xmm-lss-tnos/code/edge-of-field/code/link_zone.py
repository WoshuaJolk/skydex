"""Link the selected transients. usage: link_zone.py <small.npz> <out.json> <region: dev|A|B|all> [control seed]
dev: only chains whose middle lies outside the zone are described; for chains in the closed zone nothing is printed, not even their number."""
import sys,json,time,numpy as np; sys.path.insert(0,"code"); import run_search as R; from run_search import EPS,NE,linker,describe,select; from load import grid; from freedist import distance_range; from accept import tier
from link import ARC,DE0,RA0
f,out,reg=sys.argv[1:4]; Z=np.load(f); T={k:Z[k] for k in Z.files}; X=json.load(open(f.replace(".npz","_exp.json"))); k=select(T,T["near"])
def sky(x,y):
    a,d=np.radians(RA0),np.radians(DE0); X_,Y_=x/ARC,y/ARC; q=np.cos(d)-Y_*np.sin(d); return np.degrees(a+np.arctan2(X_,q)),np.degrees(np.arctan2(np.sin(d)+Y_*np.cos(d),np.hypot(X_,q)))
x0,y0=T["x"].copy(),T["y"].copy()
if len(sys.argv)>4:
    seed=int(sys.argv[4])
    if seed==0: T["x"]=-T["x"]
    else:
        g=np.random.default_rng(seed); ang=g.uniform(0,2*np.pi)+g.permutation(NE)*2*np.pi/NE; rad=g.uniform(150,400,NE); T["x"]=T["x"]+(rad*np.cos(ang))[T["ep"]]; T["y"]=T["y"]+(rad*np.sin(ang))[T["ep"]]
L=linker(T,X,k); R.VE[:]=L.vobs; t0=time.time(); tr,ch=L.run(); s=np.hypot(np.hypot(T["ra_psf_err"],T["dec_psf_err"])/np.sqrt(2),.009); res=[]
for i,g in ch:
    r=describe(L,T,k,i,g,X); 
    if r["n"]<6 or len(r["epochs"])<3: continue
    q=np.array(r["rows"]); r["free"]=distance_range(T["t"][q],T["x"][q],T["y"][q],s[q]); r["tier"]=tier(r["n"],len(r["epochs"]),r["chi2"]/r["dof"],r["free"]["lo"]); a,d=sky(np.median(x0[q]),np.median(y0[q])); r["ra"],r["dec"]=float(a),float(d); r["reg"]="A" if grid("ZA",a,d) else "B" if grid("ZB",a,d) else "dev"; r["t"]=T["t"][q].tolist(); r["px"]=T["x"][q].tolist(); r["py"]=T["y"][q].tolist(); r["s"]=s[q].tolist(); r["file"]=[X[v]["file"] for v in T["img"][q]]; r["xpix"]=T["x_psf"][q].tolist(); r["ypix"]=T["y_psf"][q].tolist(); r["flux"]=T["psf_flux"][q].tolist(); r["ferr"]=T["psf_flux_err"][q].tolist(); r["flags"]=[int(v) for v in T["warning_flags"][q]]; res.append(r)
ctl=len(sys.argv)>4; show=res if (ctl or reg=="all") else [r for r in res if r["reg"]==reg]; json.dump(show,open(out,"w")); import collections
print("EPS",EPS,"seed",sys.argv[4] if ctl else None,"tracklets",len(tr) if ctl or reg=="all" else "-","seconds",round(time.time()-t0,1),"tiers",dict(collections.Counter((r["reg"],r["tier"]) for r in show)),flush=True)
