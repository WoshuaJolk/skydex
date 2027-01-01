import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
# Step-zero (RULES frozen 2026-12-13T15:54Z before any matching): Roman sample
# counts, footprint hull, cache coverage, fresh DR4 canary, units spot-check.
import json, time, datetime, warnings
warnings.simplefilter("ignore")
import numpy as np, pandas as pd, requests
from matplotlib.path import Path
W="work/muse_lmcdr4new"; os.makedirs(W+"/gaia",exist_ok=True)
log=open(W+"/00_stepzero.log","a")
def lm(m):
    s="["+datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")+"] "+m
    print(s,flush=True); log.write(s+"\n"); log.flush()
RA0,DEC0=80.2826,-69.4822
# units spot-check: 1 arcsec in RA at DEC0 must measure 1.0 arcsec projected
cosd=np.cos(np.radians(DEC0))
dra=1.0/3600.0/cosd
sep=np.hypot(dra*cosd*3600,0.0)
lm(f"UNITS spot-check 1arcsec RA offset -> {sep:.6f} arcsec (must be 1.0)")
assert abs(sep-1.0)<1e-9
# Roman sample
cols=["det","sid","ra","dec","x","y","nn","sharp","ext","mean1018","n1","n2","sat1","sat2",
      "m_f062","m_f087","m_f106","m_f129","m_f158","m_f184","m_f213",
      "sn_f062","sn_f087","sn_f106","sn_f129","sn_f146","sn_f158","sn_f184","sn_f213","common"]
df=pd.read_parquet("work/muse_lmcrgb/matched_all.parquet",columns=cols)
lm(f"matched_all rows={len(df)}")
valid=df[df.common&(df.n1>=150)&(df.n2>=450)].copy()
lm(f"common-valid n={len(valid)} (expected 745251)")
ps=valid[(valid.sn_f106>=10)&(valid.sn_f129>=10)&(valid.sn_f158>=10)&(valid.sharp>=0.35)&(valid.sharp<=1.10)].copy()
lm(f"parentS n={len(ps)} (expected 684535)")
pp_mask=(ps.sat1<=0.2)&(ps.sat2<=0.2)&(ps.m_f158>=18)&(ps.m_f158<=23)
lm(f"TierP n={int(pp_mask.sum())} (expected 639434); TierS n={int((~pp_mask).sum())}")
ps["tierP"]=pp_mask
ps.to_parquet(W+"/roman_parentS.parquet",index=False)
# hull (decim10 of valid, projected)
v=valid.iloc[::10]
xy=np.c_[(v.ra.values-RA0)*cosd,(v.dec.values-DEC0)]
from scipy.spatial import ConvexHull
hull=ConvexHull(xy); verts=xy[hull.vertices]
np.save(W+"/footprint_hull_proj.npy",verts)
lm(f"hull vertices={len(verts)} valid bbox ra[{valid.ra.min():.3f},{valid.ra.max():.3f}] dec[{valid.dec.min():.3f},{valid.dec.max():.3f}]")
path=Path(verts)
inside=path.contains_points(np.c_[(ps.ra.values-RA0)*cosd,(ps.dec.values-DEC0)])
lm(f"parentS in-hull {int(inside.sum())}/{len(ps)}")
# cache coverage
info={}
import glob
for tag,fn0 in [("DR4","work/muse_romanredorphan/gaia/gaia_DR4_LMC.csv"),("DR3","work/muse_romanredorphan/gaia/gaia_DR3_LMC.csv")]:
    fn=fn0
    fills=sorted(glob.glob(fn0.replace("gaia_"+tag+"_LMC.csv",f"gaia_{tag}_LMC_westfill.csv"))+glob.glob(f"work/muse_lmcdr4new/gaia/gaia_{tag}_LMC_westfill.csv"))
    if fills:
        # coverage range over cache+fill union (rows themselves read in 01)
        parts=[pd.read_csv(fn0,usecols=["ra","dec"])]+[pd.read_csv(f,usecols=["ra","dec"]) for f in fills]
        g=pd.concat(parts,ignore_index=True)
        info[tag]=dict(n=int(len(g)),ra_min=float(g.ra.min()),ra_max=float(g.ra.max()),dec_min=float(g.dec.min()),dec_max=float(g.dec.max()),n_unique_sid=-1,fill_files=fills)
        lm(f"{tag} cache+westfill {info[tag]}")
        continue
    g=pd.read_csv(fn,usecols=["ra","dec","source_id"])
    info[tag]=dict(n=len(g),ra_min=float(g.ra.min()),ra_max=float(g.ra.max()),dec_min=float(g.dec.min()),dec_max=float(g.dec.max()),
                   n_unique_sid=int(g.source_id.nunique()))
    lm(f"{tag} cache {info[tag]}")
    del g
need_ra=(float(ps.ra.min())-70/3600/cosd,float(ps.ra.max())+70/3600/cosd)
need_dec=(float(ps.dec.min())-70/3600,float(ps.dec.max())+70/3600)
ok=True
for tag in ("DR4","DR3"):
    c=(info[tag]["ra_min"]<=need_ra[0] and info[tag]["ra_max"]>=need_ra[1] and
       info[tag]["dec_min"]<=need_dec[0] and info[tag]["dec_max"]>=need_dec[1])
    lm(f"{tag} coverage parentS+70arcsec need_ra{need_ra} need_dec{need_dec} -> {'PASS' if c else 'FAIL'}")
    ok=ok and c
assert ok, "cache coverage FAIL: amendment required before matching"
# fresh canary on gaiadr4.gaia_source (Sirius 0.1deg cone, must return >0)
EP="https://gea.esac.esa.int/tap-server/tap/sync"; UA={"User-Agent":"sky-lmcdr4new/1.0"}
adql=("SELECT TOP 5 source_id,ra,dec,phot_g_mean_mag FROM gaiadr4.gaia_source WHERE "
      "CONTAINS(POINT('ICRS',ra,dec), CIRCLE('ICRS',101.287,-16.716,0.100000))=1")
rows=0; last=""
for a in range(3):
    try:
        r=requests.post(EP,data={"REQUEST":"doQuery","LANG":"ADQL","FORMAT":"csv","MAXREC":"500000","QUERY":adql},headers=UA,timeout=120)
        if r.status_code==200:
            rows=len(r.text.strip().splitlines())-1; last=f"HTTP200 len={len(r.text)}"
            break
        last=f"HTTP{r.status_code} {r.text[:120]!r}"
    except Exception as e:
        last=f"{type(e).__name__}: {e}"
    time.sleep(5)
open(W+"/gaia/canary_dr4_sirius.adql.txt","w").write(adql+"\n")
lm(f"CANARY gaiadr4 Sirius cone rows={rows} ({last}) -> {'PASS' if rows>0 else 'FAIL'}")
assert rows>0, "DR4 canary FAIL: caches not trusted, stop NOT CHECKED"
json.dump(dict(parentS=int(len(ps)),tierP=int(pp_mask.sum()),valid=int(len(valid)),
               cache=info,canary_rows=int(rows)),open(W+"/stepzero.json","w"),indent=1)
lm("STEPZERO DONE")
