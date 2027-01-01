import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
# Roman parentS <-> DR4/DR3 propagated matching (primary 1.0as, tight 0.3as),
# 4 shifted (+-60as) controls, DR4-new population, C1-C3 foreground subset,
# Gaia-side DR4-only census. Frozen in RULES 2026-12-13T15:54Z.
import warnings, json; warnings.simplefilter("ignore")
import numpy as np, pandas as pd
from scipy.spatial import cKDTree
W="work/muse_lmcdr4new"
RA0,DEC0=80.2826,-69.4822; COSD=np.cos(np.radians(DEC0))
bulk=json.load(open(W+"/bulk.json"))
BRA,BDEC=bulk["bulk_ra"],bulk["bulk_dec"]; SRA,SDEC=bulk["Sint_ra"],bulk["Sint_dec"]
def xy(ra,dec): return np.c_[(np.asarray(ra)-RA0)*COSD*3600.0,(np.asarray(dec)-DEC0)*3600.0]
roman=pd.read_parquet(W+"/roman_parentS.parquet")
d4=pd.read_parquet(W+"/gaia/dr4_prop.parquet"); d3=pd.read_parquet(W+"/gaia/dr3_prop.parquet")
print("roman",len(roman),"dr4",len(d4),"dr3",len(d3),flush=True)
trees={}
for tag,g in (("dr4",d4),("dr3",d3)):
    trees[tag]=cKDTree(xy(g.ra_p.values,g.dec_p.values))
    trees[tag+"_cat"]=cKDTree(xy(g.ra.values,g.dec.values))
def run(ra,dec):
    q=xy(ra,dec); out={}
    for tag,g in (("dr4",d4),("dr3",d3)):
        sep,idx=trees[tag].query(q,k=1)
        sepc,idxc=trees[tag+"_cat"].query(q,k=1)
        out[tag+"_sep"]=sep; out[tag+"_idx"]=idx
        out[tag+"_catsep"]=sepc; out[tag+"_catidx"]=idxc
        out[tag+"_matched1"]=sep<=1.0
        out[tag+"_ext15"]=(sepc>1.0)&(sepc<=5.0)
    return out
def summarise(tag,o):
    rows=[]
    r=roman.copy(); r["m4"]=o["dr4_matched1"]; r["m3"]=o["dr3_matched1"]
    r["new"]=(r.m4&~r.m3); r["tight"]=r.new&(o["dr4_sep"]<=0.3)
    r["stratum"]=pd.cut(r.m_f158,[-np.inf,18,20,23,np.inf],labels=["<18","18-20","20-23",">23"])
    for (tp,st),sub in r.groupby(["tierP","stratum"],observed=True):
        rows.append(dict(shift=tag,tierP=bool(tp),stratum=str(st),n=len(sub),
            dr4m=int(sub.m4.sum()),dr3m=int(sub.m3.sum()),dr4new=int(sub.new.sum()),
            dr4new_tight=int(sub.tight.sum())))
    rows.append(dict(shift=tag,tierP="ALL",stratum="ALL",n=len(r),dr4m=int(r.m4.sum()),
        dr3m=int(r.m3.sum()),dr4new=int(r.new.sum()),dr4new_tight=int(r.tight.sum())))
    return rows
stats=[]
o=run(roman.ra.values,roman.dec.values); stats+=summarise("real",o)
res=roman[["sid","det","ra","dec","m_f158","tierP"]].copy()
for k in ("dr4_sep","dr3_sep","dr4_catsep","dr3_catsep"):
    res[k]=o[k]
for tag,g in (("dr4",d4),("dr3",d3)):
    res[tag+"_idx"]=o[tag+"_idx"]
    res[tag+"_id"]=g.source_id.values[o[tag+"_idx"]]
    res[tag+"_haspm"]=g.haspm.values[o[tag+"_idx"]]
    res[tag+"_matched1"]=o[tag+"_matched1"]; res[tag+"_ext15"]=o[tag+"_ext15"]
res["is_new"]=res.dr4_matched1&~res.dr3_matched1
res.to_parquet(W+"/match_real.parquet",index=False)
print("real stats",[s for s in stats if s["tierP"]=="ALL"],flush=True)
for name,dra,ddec in [("E60",60,0),("W60",-60,0),("N60",0,60),("S60",0,-60)]:
    ra=roman.ra.values+dra/3600.0/COSD; dec=roman.dec.values+ddec/3600.0
    oo=run(ra,dec); stats+=summarise(name,oo)
    print(name,[s for s in stats if s["shift"]==name and s["tierP"]=="ALL"],flush=True)
pd.DataFrame(stats).to_csv(W+"/match_stats.csv",index=False)
# DR4-new subset with full gaia/roman attributes + bulk residuals
# POSITIONAL build only: Roman sid repeats per detector, loc-by-sid would
# explode/misalign (bug caught 2026-12-13, fixed here before any use).
new=res[res.is_new].copy()
sub=d4.iloc[new.dr4_idx.values].reset_index(drop=True)
nr=roman.iloc[np.where(res.is_new.values)[0]].reset_index(drop=True)
assert len(nr)==len(sub)==len(new), (len(nr),len(sub),len(new))
out=pd.concat([nr.reset_index(drop=True),pd.DataFrame({
    "dr4_sep":new.dr4_sep.values,"dr3_sep":new.dr3_sep.values,
    "dr3_ext15":new.dr3_ext15.values,"dr4_id":sub.source_id.values,
    "dr4_pmra":sub.pmra.values,"dr4_pmdec":sub.pmdec.values,
    "dr4_pmra_error":sub.pmra_error.values,"dr4_pmdec_error":sub.pmdec_error.values,
    "dr4_parallax":sub.parallax.values,"dr4_parallax_error":sub.parallax_error.values,
    "dr4_G":sub.phot_g_mean_mag.values,"dr4_BP":sub.phot_bp_mean_mag.values,"dr4_RP":sub.phot_rp_mean_mag.values,
    "dr4_haspm":sub.haspm.values})],axis=1)
sig_ra=np.sqrt(SRA**2+out.dr4_pmra_error.values**2); sig_dec=np.sqrt(SDEC**2+out.dr4_pmdec_error.values**2)
out["pm_offset"]=np.hypot(out.dr4_pmra-BRA,out.dr4_pmdec-BDEC)
out["pm_D"]=np.sqrt(((out.dr4_pmra-BRA)/sig_ra)**2+((out.dr4_pmdec-BDEC)/sig_dec)**2)
out["pm_snr"]=np.sqrt((out.dr4_pmra/out.dr4_pmra_error)**2+(out.dr4_pmdec/out.dr4_pmdec_error)**2)
out["plx_snr"]=out.dr4_parallax/out.dr4_parallax_error
out.to_parquet(W+"/dr4new_population.parquet",index=False)
out.to_csv(W+"/dr4new_population.csv",index=False)
print("DR4-new population",len(out),"tight",int((out.dr4_sep<=0.3).sum()),flush=True)
c13=out[(out.dr4_sep<=0.3)&(out.plx_snr>=3)&(out.dr4_parallax>0.10)&(out.pm_snr>=5)].copy()
c13=c13.sort_values(["plx_snr","dr4_id"],ascending=[False,True])
c13.to_csv(W+"/fg_c1c3.csv",index=False)
print("C1-C3 foreground subset",len(c13),flush=True)
print(c13[["sid","ra","dec","m_f158","tierP","dr4_sep","dr4_id","dr4_G","dr4_parallax","dr4_parallax_error","plx_snr","pm_offset","pm_D","pm_snr"]].head(30).to_string(),flush=True)
# Gaia-side census: DR4 in-hull PM sources with no DR3 prop within 1.0as
g4h=d4[d4.in_hull&d4.haspm].copy()
sep43,idx43=trees["dr3"].query(xy(g4h.ra_p.values,g4h.dec_p.values),k=1)
only=g4h[sep43>1.0].copy(); only["sep_dr3"]=sep43[sep43>1.0]
rtree=cKDTree(xy(roman.ra.values,roman.dec.values))
sepR,_=rtree.query(xy(only.ra_p.values,only.dec_p.values),k=1)
only["sep_roman"]=sepR
only.to_parquet(W+"/gaia_dr4only.parquet",index=False)
print(f"Gaia-side: DR4 in-hull PM={len(g4h)} DR4-only(no DR3<=1as)={len(only)} "
      f"roman<=0.3as={int((sepR<=0.3).sum())} <=1.0as={int((sepR<=1.0).sum())}",flush=True)
# materially improved tally (both matched, DR4 snr>=3 xor)
g3=d3.set_index("source_id")
both=res[res.dr4_matched1&res.dr3_matched1]
print("both matched",len(both),flush=True)
print("MATCH DONE")
