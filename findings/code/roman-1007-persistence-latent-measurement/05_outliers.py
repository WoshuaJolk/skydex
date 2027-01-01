import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import sys, subprocess, math, time, numpy as np, pandas as pd, requests
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from catread import read_remote_parquet_columns
from scipy.spatial import cKDTree
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
W=os.path.join(ROOT,"work","muse_1007persistence")+os.sep
def load1():
    try: return float(os.getloadavg()[0])
    except Exception: return 0.0
def gate():
    while load1()>=40.0:
        print("GATE WAIT load",load1(),flush=True); time.sleep(15)
    if load1()>=48.0: raise SystemExit("load>=48")
_sess=requests.Session(); _sess.headers.update({"User-Agent":"python-requests"})
_size={}
def cat_size(key):
    if key not in _size:
        gate(); r=_sess.head("https://stpubdata.s3.amazonaws.com/"+key,timeout=60); r.raise_for_status(); _size[key]=int(r.headers["Content-Length"])
    return _size[key]
O=pd.read_csv(W+"outliers_prelim.csv",dtype={"succ1_exp":str}) if os.path.exists(W+"outliers_prelim.csv") else pd.DataFrame()
seqs=pd.read_csv(W+"seqs.csv",dtype=str).set_index("quad_id")
COLS=["x_psf","y_psf","ra","dec","aper04_flux"]
_cache={}
def getcat(exp,filt,det):
    key=(exp,filt,det)
    if key in _cache: return _cache[key]
    gate()
    k=f"roman/public/1007/L4/{exp}_wfi{det:02d}_{filt}_cat.parquet"
    out,meta,nb=read_remote_parquet_columns(k,cat_size(k),COLS)
    x=out["x_psf"].astype(float); y=out["y_psf"].astype(float); ra=out["ra"].astype(float); dec=out["dec"].astype(float); ap=out["aper04_flux"].astype(float)
    ok=np.isfinite(x)&np.isfinite(y)&np.isfinite(ra)&np.isfinite(dec)
    d=dict(x=x[ok],y=y[ok],ra=ra[ok],dec=dec[ok],ap=ap[ok],tree=cKDTree(np.c_[x[ok],y[ok]]))
    _cache[key]=d; return d
def local_sky(cat,x0,y0,k=30):
    dd,j=cat["tree"].query([x0,y0],k=k+1); jj=j[dd>0.01][:k]
    if len(jj)<8: return np.nan,np.nan
    dx=cat["x"][jj]-x0; dy=cat["y"][jj]-y0; A=np.c_[np.ones(len(jj)),dx,dy]
    cra,*_=np.linalg.lstsq(A,cat["ra"][jj],rcond=None); cdec,*_=np.linalg.lstsq(A,cat["dec"][jj],rcond=None)
    return float(cra[0]),float(cdec[0])
rows=[]; skyrows=[]
if len(O):
    r0=O.iloc[0]; q0=seqs.loc[r0.quad_id]
    cat0=getcat(str(q0.succ1_exp),str(q0.succ_filt),int(r0.det))
    rng=np.random.default_rng(5); idx=rng.integers(0,len(cat0["x"]),300); errs=[]
    for i in idx:
        ra,dec=local_sky(cat0,float(cat0["x"][i]),float(cat0["y"][i]))
        if np.isfinite(ra): errs.append(np.hypot((ra-cat0["ra"][i])*np.cos(np.radians(dec)),dec-cat0["dec"][i])*3600)
    print(f"local-sky validation median err {np.median(errs):.3f} arcsec p84 {np.percentile(errs,84):.3f} n={len(errs)}",flush=True)
    with open(W+"outliers_validation.txt","w") as f: f.write(f"local-sky validation median {np.median(errs):.3f} arcsec p84 {np.percentile(errs,84):.3f} n={len(errs)}\n")
for ri,r in enumerate(O.itertuples()):
    q=seqs.loc[r.quad_id]; detlist=[int(v) for v in str(q.dets).split(",")]
    scat=getcat(str(q.succ1_exp),str(q.succ_filt),int(r.det))
    ra,dec=local_sky(scat,float(r.x),float(r.y)); parts=[]
    if np.isfinite(ra):
        cosd=math.cos(math.radians(dec))
        for lab,exp,filtc in [("pred",q.pred_exp,q.pred_filt),("lag2",q.succ2_exp,q.succ_filt),("lag3",q.succ3_exp,q.succ_filt),("lag4",q.succ4_exp,q.succ_filt)]:
            if not (isinstance(exp,str) and exp and exp!="nan"): continue
            best=None
            for det in detlist:
                c=getcat(exp,str(filtc),det); sep=np.hypot((c["ra"]-ra)*cosd,(c["dec"]-dec))*3600.0; j=int(np.argmin(sep))
                if best is None or sep[j]<best[0]: best=(float(sep[j]),det,float(c["ap"][j]))
            if best and best[0]<=1.0: parts.append(f"{lab}:{exp} det{best[1]} sep{best[0]:.2f} aper04={best[2]:.0f}")
    same="; ".join(parts) if parts else "none in sampled dets of pred/lag2/lag3/lag4"
    rows.append(dict(target_row=int(r.target_row),quad_id=r.quad_id,filt=r.filt,det=int(r.det),x=r.x,y=r.y,pred_ra=ra,pred_dec=dec,ab=r.ab,sat=bool(r.sat),
                     fluxcorr=r.flux02,errcorr=r.err02,R=r.R,ratio_to_median=r.ratio_to_median,same_sky=same,skydex=""))
    if np.isfinite(ra): skyrows.append(dict(target_row=int(r.target_row),ra=ra,dec=dec))
    if ri%50==0: print(ri,"/",len(O),flush=True)
R=pd.DataFrame(rows)
try:
    pd.DataFrame(skyrows).to_csv(W+"outlier_sky.csv",index=False)
    out=subprocess.run([os.path.join(ROOT,".venv","bin","python"),os.path.join(ROOT,"code","skydex","match.py"),"--csv",W+"outlier_sky.csv","--ra-col","ra","--dec-col","dec","--id-col","target_row","--radius","10","--out",W+"skydex_matches.csv"],cwd=ROOT,capture_output=True,text=True,timeout=900)
    print(out.stdout[-1500:],flush=True); print(out.stderr[-500:],flush=True)
    if os.path.exists(W+"skydex_matches.csv") and len(R):
        Mx=pd.read_csv(W+"skydex_matches.csv",dtype={"query":str}); mp={}
        for qid,g in Mx.groupby("query"): mp[str(qid)]=f"{g.finding_id.iloc[0]} sep{g.sep_arcsec.min():.1f}arcsec"
        R["skydex"]=R.target_row.astype(str).map(mp).fillna("no match within 10arcsec")
    elif len(R): R["skydex"]="NOT CHECKED (match.py produced no output file)"
except Exception as e:
    if len(R): R["skydex"]=f"NOT CHECKED ({e})"
if len(R): R["classification"]=np.where(R.same_sky.str.startswith(("pred","lag")),"sky source seen elsewhere","unexplained latent outlier")
R.to_csv(W+"outliers_vetted.csv",index=False)
with open(W+"outliers_table.txt","w") as f:
    f.write("### outliers_vetted.csv (frozen gates + symclean; sky by local affine interpolation in successor catalogue)\n")
    if os.path.exists(W+"outliers_validation.txt"): f.write(open(W+"outliers_validation.txt").read())
    f.write(R.to_string(index=False) if len(R) else "(none)\n")
print("DONE",len(R),"unexplained",int((R.classification=="unexplained latent outlier").sum()) if len(R) else 0)
