import os
for _k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_k]="1"
# Frozen selection (RULES 2026-12-13 sec.3-5, Amendment A1): COSMOS parent,
# EXT/PT tiers, box c<=-0.90, shifted/mirror/locus controls, staged SIMBAD;
# Kepler tiers, split-half agreement, staged SIMBAD recovery vs shifted cone.
import numpy as np, pandas as pd, json
from scipy.spatial import cKDTree
ROOT="the project root"; W=f"{ROOT}/work/muse_pndeep"
EMU=2.5/np.log(10)
def mag(f): return 31.4-2.5*np.log10(np.where(f>0,f,np.nan))
def emag(f,e): return EMU*np.where(f>0,e/np.where(f>0,f,np.nan),np.nan)
# ================= COSMOS =================
C=pd.read_parquet(f"{W}/loose_cosmos.parquet")
C["m158"]=mag(C.f158.values); C["m062"]=mag(C.f062.values)
C["sn158"]=C.f158/C.e158; C["sn062"]=C.f062/C.e062
C["c"]=C.m062-C.m158; C["ec"]=np.sqrt(emag(C.f062.values,C.e062.values)**2+emag(C.f158.values,C.e158.values)**2)
C["parent"]=(C.sn158>=10)&(C.sn062>=5)&C.m158.between(17.5,25.0)&(C.nn158>=0.8)
C["tier"]=np.where(C.ext158,"EXT",np.where(C.sharp158.between(0.2,1.6),"PT","none"))
C["box"]=C.parent&(C.c<=-0.90)&(C.tier!="none")
C["sig"]=(-0.90-C.c)/C.ec
print(f"COSMOS loose={len(C)} parent={int(C.parent.sum())} box_rows={int(C.box.sum())}",flush=True)
print(" parent by tier:",C[C.parent].tier.value_counts().to_dict(),flush=True)
print(" box rows by tier:",C[C.box].tier.value_counts().to_dict(),flush=True)
# dedupe <1as greedy by sig within tier (representative = best sig row)
def dedupe(df):
    d=df.sort_values("sig",ascending=False).reset_index(drop=True)
    if not len(d): return d
    xy=np.c_[d.ra.values*np.cos(np.radians(d.dec.values)),d.dec.values]*3600
    kept=[]; kxy=[]
    for i in range(len(d)):
        if kxy and np.hypot(np.array(kxy)[:,0]-xy[i,0],np.array(kxy)[:,1]-xy[i,1]).min()<1.0: continue
        kept.append(i); kxy.append(xy[i])
    return d.iloc[kept].copy()
parts=[]
for t in ("EXT","PT"):
    dd=dedupe(C[C.box&(C.tier==t)]); parts.append(dd)
    print(f" tier {t}: deduped passers {len(dd)} of rows {int((C.box&(C.tier==t)).sum())}",flush=True)
PASS=pd.concat(parts,ignore_index=True) if parts else pd.DataFrame()
# median colour per deduped passer is NOT used (representative row frozen);
# record cluster multiplicity: count parent rows within 1as handled in disposition if needed.
PASS.to_parquet(f"{W}/passers_allcols.parquet",index=False)
# controls per tier (row-level parent counts + deduped real as headline)
ctrl=[]
par=C[C.parent]
for t in ("EXT","PT"):
    pt=par[par.tier==t]
    real_rows=int((C.box&(C.tier==t)).sum()); real_ded=int((PASS.tier==t).sum()) if len(PASS) else 0
    ctrl.append(dict(field="COSMOS",tier=t,control="parent_rows",n=len(pt)))
    ctrl.append(dict(field="COSMOS",tier=t,control="real_rows",n=real_rows))
    ctrl.append(dict(field="COSMOS",tier=t,control="real_deduped",n=real_ded))
    for dlt in (0.30,0.15,-0.15,-0.30):
        ctrl.append(dict(field="COSMOS",tier=t,control=f"shift_{dlt:+.2f}",n=int((pt.c<=-0.90+dlt).sum())))
    ctrl.append(dict(field="COSMOS",tier=t,control="mirror_ge_+0.90",n=int((pt.c>=0.90).sum())))
    ctrl.append(dict(field="COSMOS",tier=t,control="locus_beyond_-0.90",n=int((pt.c<=-0.90).sum())))
CT=pd.DataFrame(ctrl); CT.to_csv(f"{W}/control_counts_cosmos.csv",index=False)
print(CT.to_string(),flush=True)
# locus percentiles of parent colour by tier (diagnostic)
loc=[]
for t in ("EXT","PT","all"):
    pt=par if t=="all" else par[par.tier==t]
    if len(pt): loc.append(dict(tier=t,n=len(pt),p01=float(pt.c.quantile(.01)),p05=float(pt.c.quantile(.05)),
                                p50=float(pt.c.quantile(.5)),p95=float(pt.c.quantile(.95)),
                                frac_le_m090=float((pt.c<=-0.90).mean())))
pd.DataFrame(loc).to_csv(f"{W}/locus_percentiles_cosmos.csv",index=False); print(loc,flush=True)
# staged SIMBAD COSMOS (box sample: PN 0 expected, Em* 9)
sim=pd.read_csv(f"{W}/simbad_cosmos_box.csv")
def stage(simsub,df,ra_col="ra",dec_col="dec"):
    rows=[]
    if not len(simsub): return rows
    tree=cKDTree(np.c_[df[ra_col].values*np.cos(np.radians(df[dec_col].values)),df[dec_col].values]*3600)
    q=np.c_[simsub.ra.values*np.cos(np.radians(simsub.dec.values)),simsub.dec.values]*3600
    dd,jj=tree.query(q,k=1)
    for n,(_,r) in enumerate(simsub.iterrows()):
        rec=dict(main_id=r.main_id,otype=r.otype,ra=r.ra,dec=r.dec,sep_as=float(dd[n]),matched_loose=bool(dd[n]<1.0),
                 in_parent=False,pass_box=False,tier="",m158=np.nan,c=np.nan,ext158=False,sharp158=np.nan)
        if dd[n]<1.0:
            pr=df.iloc[int(jj[n])]; rec.update(in_parent=bool(pr.parent),pass_box=bool(pr.box),
                tier=str(pr.tier),m158=float(pr.m158),c=float(pr.c),ext158=bool(pr.ext158),sharp158=float(pr.sharp158))
        rows.append(rec)
    return rows
st=[]
for ot in ("PN","HII","Be*","Em*","WR"): st+=stage(sim[sim.otype==ot],C)
ST=pd.DataFrame(st); ST.to_csv(f"{W}/simbad_matched_staged_cosmos.csv",index=False)
if len(ST):
    print(ST.groupby("otype").agg(n=("main_id","count"),loose=("matched_loose","sum"),
          parent=("in_parent","sum"),pas=("pass_box","sum")).to_string(),flush=True)
# ================= KEPLER =================
K=pd.read_parquet(f"{W}/kepler_cells.parquet")
K["tier"]=np.where(K.ext_frac>=0.5,"K-EXT",np.where(K.sharp_best.between(0.2,1.6),"K-PT","none"))
print(f"KEPLER parent cells={len(K)} tiers={K.tier.value_counts().to_dict()}",flush=True)
# tier counts per mag bin (best-row mag)
kb=[]
for t in ("K-EXT","K-PT"):
    s=K[K.tier==t]
    kb.append(dict(tier=t,n=len(s),frac_of_parent=len(s)/max(len(K),1),
                   med_mag_best=float(s.mag_best.median()) if len(s) else np.nan,
                   med_ext_frac=float(s.ext_frac.median()) if len(s) else np.nan))
    for lo in range(17,25):
        kb.append(dict(tier=t,magbin=lo,n=int(((s.mag_best>=lo)&(s.mag_best<lo+1)).sum())))
pd.DataFrame(kb).to_csv(f"{W}/kepler_tier_counts.csv",index=False); print(kb,flush=True)
# split-half agreement: tier by half ext_frac (require n_h>=1 each), best sharp fixed
both=K[(K.n_h0>=1)&(K.n_h1>=1)].copy()
def htier(e): return np.where(e>=0.5,"EXT","PT")
both["h0"]=htier(both.ext_h0.values); both["h1"]=htier(both.ext_h1.values)
agree=float((both.h0==both.h1).mean()) if len(both) else np.nan
# chance agreement from half marginals
f0=float((both.h0=="EXT").mean()); f1=float((both.h1=="EXT").mean())
chance=f0*f1+(1-f0)*(1-f1)
pd.DataFrame([dict(n_cells=len(both),agree=agree,chance_agree=chance)]).to_csv(f"{W}/kepler_splithalf.csv",index=False)
print(f"split-half agreement {agree:.3f} chance {chance:.3f} n={len(both)}",flush=True)
# staged SIMBAD Kepler vs +60as Dec-shifted control
simk=pd.read_csv(f"{W}/simbad_kepler_box.csv")
def kstage(df,decshift=0.0):
    tree=cKDTree(np.c_[df.ra_best.values*np.cos(np.radians(df.dec_best.values)),df.dec_best.values]*3600)
    q=np.c_[simk.ra.values*np.cos(np.radians(simk.dec.values)),simk.dec.values+decshift/3600.0]*3600
    dd,jj=tree.query(q,k=1); out=[]
    for n,(_,r) in enumerate(simk.iterrows()):
        rec=dict(main_id=r.main_id,otype=r.otype,ra=r.ra,dec=r.dec,sep_as=float(dd[n]),matched=bool(dd[n]<1.0))
        if dd[n]<1.0:
            pr=df.iloc[int(jj[n])]; rec.update(tier=str(pr.tier),mag_best=float(pr.mag_best),ext_frac=float(pr.ext_frac),n_det=int(pr.n_det))
        out.append(rec)
    return pd.DataFrame(out)
KS=kstage(K,0.0); KSs=kstage(K,60.0)
KS.to_csv(f"{W}/simbad_matched_staged_kepler.csv",index=False)
KSs.to_csv(f"{W}/simbad_matched_staged_kepler_shift60.csv",index=False)
for nm,D in [("real",KS),("shift60",KSs)]:
    g=D.groupby("otype").agg(n=("main_id","count"),matched=("matched","sum"))
    print(nm,g.to_dict(),flush=True)
    print(" PN rows:\n",D[D.otype=="PN"].to_string(),flush=True)
rec=[]
for nm,D in [("real",KS),("shift60",KSs)]:
    for ot,g in D.groupby("otype"):
        rec.append(dict(control=nm,otype=ot,n_box=len(g),n_matched=int(g.matched.sum()),
                        n_EXT=int(((g.tier=="K-EXT")).sum()),n_PT=int(((g.tier=="K-PT")).sum())))
pd.DataFrame(rec).to_csv(f"{W}/kepler_recovery.csv",index=False)
summ=dict(cosmos_loose=int(len(C)),cosmos_parent=int(C.parent.sum()),
          cosmos_box_rows=int(C.box.sum()),cosmos_passers_deduped=int(len(PASS)),
          cosmos_by_tier={t:int((PASS.tier==t).sum()) if len(PASS) else 0 for t in ("EXT","PT")},
          kepler_cells=int(len(K)),kepler_tiers={t:int((K.tier==t).sum()) for t in ("K-EXT","K-PT","none")})
json.dump(summ,open(f"{W}/select_summary.json","w"),indent=1); print(summ,flush=True)
print("DONE03",flush=True)
