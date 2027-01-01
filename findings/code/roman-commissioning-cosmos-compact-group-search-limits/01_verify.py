import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import numpy as np, pandas as pd, glob, subprocess, json
from scipy.spatial import cKDTree
from collections import defaultdict

# unit check: exact theta
ra1,dec1=150.0,2.0; ra2=150.0+10.0/(3600*np.cos(np.radians(2.0))); dec2=2.0
th=3600*np.hypot((ra2-ra1)*np.cos(np.radians(dec2)),dec2-dec1)
print("unit_check_theta_as",th); assert abs(th-10.0)<1e-6

# novelty log via Skydex match.py --program and findings grep (read-only)
log=[]
try:
    out=subprocess.run([".venv/bin/python","code/skydex/match.py","--program","1049"],capture_output=True,text=True,timeout=120)
    log.append(out.stdout[:20000]); log.append(out.stderr[:2000])
except Exception as e:
    log.append(f"match.py failed {e}")
try:
    f=pd.read_csv("work/skydex_index/findings.csv",dtype=str)
    cols=[c for c in f.columns if c in ("finding_id","name","kind")]
    hits=f[f.apply(lambda r: r.astype(str).str.contains("compact.group|hickson",case=False,regex=True).any(),axis=1)]
    log.append("findings compact-group/hickson hits:\n"+hits.to_string(index=False))
except Exception as e:
    log.append(f"findings grep failed {e}")
open("work/muse_cosmcompact/skydex_novelty_log.txt","w").write("\n".join(log))
print("novelty log written")

S=pd.read_parquet("work/muse_clusters/cat/sample2_1049.parquet")
print("sample2",len(S),list(S.columns),flush=True)
# raw F158 detections from cached cells
files=sorted(glob.glob("work/highz/cat/1049/*.parquet"))
print("cells",len(files),flush=True)
parts=[]
for fn in files:
    d=pd.read_parquet(fn,columns=["ra","dec","x_centroid","y_centroid","is_extended","filt"])
    d=d[d.filt.astype(str).str.lower()=="f158"]
    d["cell"]=os.path.basename(fn)[:-8]
    parts.append(d[["ra","dec","x_centroid","y_centroid","is_extended","cell"]])
D=pd.concat(parts,ignore_index=True)
print("F158 detections",len(D),flush=True)
dec0=float(np.median(S.dec.values)); cosd=np.cos(np.radians(dec0)); ra0=float(np.median(S.ra.values))
def XY(ra,dec): return np.c_[ (ra-ra0)*cosd*3600, (dec-dec0)*3600 ]
XYd=XY(D.ra.values,D.dec.values); tree=cKDTree(XYd)
XYs=XY(S.ra.values,S.dec.values)
dist_nn,idx_nn=tree.query(XYs,k=1)
# exact theta to nearest
th_nn=3600*np.hypot((S.ra.values-D.ra.values[idx_nn])*np.cos(np.radians(D.dec.values[idx_nn])), S.dec.values-D.dec.values[idx_nn])
balls=tree.query_ball_point(XYs,1.0)
ext=np.array([ (float(np.mean(D.is_extended.values[b])) if len(b) else np.nan) for b in balls])
nball=np.array([len(b) for b in balls])
out=S.copy()
out["f158_nn_theta"]=th_nn; out["f158_nn_cell"]=D.cell.values[idx_nn]
out["f158_x"]=D.x_centroid.values[idx_nn]; out["f158_y"]=D.y_centroid.values[idx_nn]
out["ext_frac_1as"]=ext; out["f158_ndet_1as"]=nball
out.to_parquet("work/muse_cosmcompact/parent_joined.parquet",index=False)
print("joined: nn<=1as",int((th_nn<=1.0).sum()),"ext>=0.5",int((ext>=0.5).sum()),flush=True)
for tier,mlim in [("E21",21.0),("E22",22.0)]:
    m=(out.m158.values<=mlim)&np.isfinite(out.C1.values)&(ext>=0.5)&(th_nn<=1.0)
    sub=out[m]
    print(tier,"N",int(m.sum()),"ra",float(sub.ra.min()),float(sub.ra.max()),"dec",float(sub.dec.min()),float(sub.dec.max()),
          "cells",int(sub.f158_nn_cell.nunique()),"C1 med",float(np.median(sub.C1.values)),flush=True)
# cells joining zero E21 sources
cells_all=set(D.cell.unique()); cells_e21=set(out[(out.m158<=21)&(ext>=0.5)].f158_nn_cell.unique()) if (ext>=0.5).any() else set()
print("cells_total",len(cells_all),"cells_with_E21",len(cells_e21 & cells_all),flush=True)

# Reproduction check (provenance only, NOT a new claim): prior angular-only
# star-retained m<=21 on sample2 should give 13 primaries (muse_compactgroups).
# Reuse frozen gates (edges 1.5-20, N4-9, Dmax<=40, Dmin>=1.5, mag<=3, Sigma>=20x)
rdf=S[S.m158<=21.0].reset_index(drop=True)
ra=rdf.ra.values; dec=rdf.dec.values; mag=rdf.m158.values
XYt=XY(ra,dec)
Afp=float((ra.max()-ra.min())*np.cos(np.radians(np.median(dec)))*(dec.max()-dec.min())*3600**2)
sigf=len(rdf)/Afp
tree2=cKDTree(XYt); pp=np.array(sorted(tree2.query_pairs(45.0)))
th=3600*np.hypot((ra[pp[:,0]]-ra[pp[:,1]])*np.cos(np.radians(dec[pp[:,1]])),dec[pp[:,0]]-dec[pp[:,1]])
keep=th<40; pp=pp[keep]; th=th[keep]
em=(th>=1.5)&(th<=20)
parent=list(range(len(ra)))
def find(x):
    while parent[x]!=x: parent[x]=parent[parent[x]]; x=parent[x]
    return x
for a,b in pp[em]:
    ra_,rb_=find(int(a)),find(int(b))
    if ra_!=rb_: parent[ra_]=rb_
comp=defaultdict(list)
for i in range(len(ra)): comp[find(i)].append(i)
nprim=0; nge4=0
for mem in comp.values():
    if len(mem)<4: continue
    nge4+=1; mem=np.array(mem); xy=XYt[mem]; cen=xy.mean(axis=0)
    dra=(ra[mem][:,None]-ra[mem][None,:])*np.cos(np.radians(dec[mem][None,:])); ddec=dec[mem][:,None]-dec[mem][None,:]
    d=3600*np.hypot(dra,ddec); iu=np.triu_indices(len(mem),1); paird=d[iu]
    RG=float(np.sqrt(((xy-cen)**2).sum(axis=1)).max()); mm=mag[mem]
    sig=(len(mem)/(np.pi*RG*RG)) if RG>0 else np.inf
    if len(mem)<=9 and paird.max()<=40 and paird.min()>=1.5 and (mm.max()-mm.min())<=3.0 and sig>=20*sigf: nprim+=1
print(f"REPRO angular-only star-retained m<=21: N={len(rdf)} comps_ge4={nge4} primary={nprim} (published prior=13)",flush=True)
json.dump(dict(sample2_N=int(len(S)),f158_det_N=int(len(D)),nn_le1as=int((th_nn<=1.0).sum()),
             repro_angular_primary=int(nprim),repro_comps_ge4=int(nge4)),
          open("work/muse_cosmcompact/verify_summary.json","w"),indent=1)
print("done")
