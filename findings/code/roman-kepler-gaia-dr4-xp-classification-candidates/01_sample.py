import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import glob, numpy as np, pandas as pd, pyarrow.parquet as pq, pathlib, json
from scipy.spatial import cKDTree
OUT=pathlib.Path("work/muse_kepxp4"); OUT.mkdir(parents=True,exist_ok=True)
foot=pd.read_csv("work/pm/kepler1087/footprint_det.csv",usecols=["exp","mjd"])
exp_mjd=foot.groupby("exp")["mjd"].first().to_dict()
files=sorted(glob.glob("work/pm/kepler1087/roman/*_f146.parquet"))
print("files",len(files),flush=True)
COLS=["ra_psf","dec_psf","psf_flux","psf_flux_err","sharpness","is_extended","x_psf","y_psf","det"]
parts=[]
for i,f in enumerate(files):
    exp=os.path.basename(f)[:-len("_f146.parquet")]; mjd=exp_mjd.get(exp,np.nan)
    t=pq.read_table(f,columns=COLS).to_pandas()
    flux=t["psf_flux"].values.astype(float); err=t["psf_flux_err"].values.astype(float)
    with np.errstate(divide="ignore",invalid="ignore"):
        mag=31.4-2.5*np.log10(np.where(flux>0,flux,np.nan)); snr=flux/err
    ok=(mag<=20.0)&(snr>=10)&(~t["is_extended"].values.astype(bool))&(t["sharpness"].values>=0.3)&(t["sharpness"].values<=1.3)&np.isfinite(t["ra_psf"].values)&np.isfinite(t["dec_psf"].values)
    d=t.loc[ok,["ra_psf","dec_psf","sharpness","x_psf","y_psf","det"]].copy()
    d["mag"]=mag[ok]; d["snr"]=snr[ok]; d["exp"]=exp; d["mjd"]=mjd
    parts.append(d)
    if i%100==0: print(i,int(ok.sum()),flush=True)
D=pd.concat(parts,ignore_index=True)
print("filtered detections",len(D),"mjd missing",int(D.mjd.isna().sum()),flush=True)
D.to_parquet(OUT/"detections_bright.parquet",index=False)
# Cluster within 1.0 arcsec: tangent coords at fixed field centre, tile-wise exact query_pairs + union-find
ra0,dec0=290.7,44.5; cd=np.cos(np.radians(dec0))
x=(D.ra_psf.values-ra0)*cd*3600.0; y=(D.dec_psf.values-dec0)*3600.0
parent=np.arange(len(D),dtype=np.int64)
def find(a):
    while parent[a]!=a:
        parent[a]=parent[parent[a]]; a=int(parent[a])
    return a
def union(a,b):
    ra_,rb_=find(a),find(b)
    if ra_!=rb_: parent[rb_]=ra_
# tiles 2deg with 1arcsec handling: pairs only within tile expanded by 2 arcsec margin via sorting by tile and processing neighbours
# Simpler exact: assign 1deg tiles, process each tile plus a 2-arcsec border strip by including points from adjacent tiles within margin.
tile_deg=1.0
tx=np.floor((x/3600.0)/tile_deg).astype(int); ty=np.floor((y/3600.0)/tile_deg).astype(int)
keys={}
for i,(a,b) in enumerate(zip(tx,ty)): keys.setdefault((a,b),[]).append(i)
npairs=0
for (a,b),idxs in keys.items():
    idx=np.array(idxs)
    # candidate set: this tile + points of neighbouring tiles within 1 arcsec of tile bbox (approx via neighbour tile points filtered by distance to tile)
    cand=[idx]
    # add neighbouring tile indices that are within 1 arcsec of this tile's extent: take all neighbour points and let KDTree prune by radius on the union candidate set restricted below
    for da in (-1,0,1):
        for db in (-1,0,1):
            if da==0 and db==0: continue
            nb=keys.get((a+da,b+db))
            if nb: cand.append(np.array(nb))
    cand=np.concatenate(cand) if len(cand)>1 else idx
    tree=cKDTree(np.c_[x[cand],y[cand]])
    pairs=tree.query_pairs(1.0,output_type="ndarray")
    if len(pairs)==0: continue
    idxset=set(idx.tolist())
    for p,q in pairs:
        gi,gj=int(cand[p]),int(cand[q])
        if gi in idxset or gj in idxset:
            union(gi,gj); npairs+=1
    print("tile",a,b,"pts",len(idx),"cand",len(cand),"pairs_touching",npairs,flush=True)
roots=np.array([find(i) for i in range(len(D))],dtype=np.int64)
D["cluster"]=roots
g=D.groupby("cluster")
S=pd.DataFrame({"ra":g.ra_psf.median(),"dec":g.dec_psf.median(),"mag_f146":g.mag.median(),"epoch_mjd":g.mjd.median(),"n_det":g.size(),"sharp_med":g.sharpness.median(),"snmax":g.snr.max()})
S["n_dates"]=D.assign(day=np.floor(D.mjd.values)).groupby("cluster")["day"].nunique().reindex(S.index).values
S["n_detectors"]=g["det"].nunique().reindex(S.index).values if False else D.groupby("cluster")["det"].nunique().reindex(S.index).values
bi=D.groupby("cluster")["snr"].idxmax(); best=D.loc[bi.values]
S["best_exp"]=best.exp.values; S["best_det"]=best.det.values.astype(int); S["best_x"]=best.x_psf.values.astype(float); S["best_y"]=best.y_psf.values.astype(float); S["best_mag"]=best.mag.values.astype(float); S["best_snr"]=best.snr.values.astype(float)
S=S[S.n_det>=3].reset_index(drop=True)
print("clustered >=3 det:",len(S),flush=True)
# nn among clustered population (before bright/nn cuts)
dec0r=np.radians(np.median(S.dec.values))
tree=cKDTree(np.c_[S.ra.values*np.cos(dec0r),S.dec.values]); dd,_=tree.query(np.c_[S.ra.values*np.cos(dec0r),S.dec.values],k=2)
S["nn_arcsec"]=dd[:,1]*3600.0
pre=len(S)
S=S[(S.mag_f146>=15.0)&(S.mag_f146<=20.0)&(S.nn_arcsec>=2.0)].reset_index(drop=True)
S["rid"]=np.arange(len(S))
S.to_parquet(OUT/"roman_bright_1087.parquet",index=False)
print("clustered>=3 pre-bright/nn",pre,"sample 15<=F146<=20 nn>=2:",len(S),flush=True)
if len(S):
    print("ra range",S.ra.min(),S.ra.max(),"dec",S.dec.min(),S.dec.max(),flush=True)
    print("epoch median mjd",float(np.nanmedian(S.epoch_mjd.values)),"yr",2000+(float(np.nanmedian(S.epoch_mjd.values))-51544.5)/365.25,flush=True)
    for lo,hi in [(15,17),(17,18),(18,19),(19,20.01)]:
        print(f" F146 [{lo},{hi}): {int(((S.mag_f146>=lo)&(S.mag_f146<hi)).sum())}",flush=True)
    print("n_dates:\n",S.n_dates.value_counts().sort_index().to_string(),flush=True)
json.dump(dict(files=len(files),filtered=int(len(D)),clustered_ge3=int(pre),sample=int(len(S))),open(OUT/"sample_counts.json","w"),indent=1)
print("DONE01")
