import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import numpy as np, pandas as pd
ROOT="the project root"; W=ROOT+"/work/muse_m13persistence/"; os.makedirs(W,exist_ok=True)
E=pd.read_csv(ROOT+"/data/index/exposures_1055.csv",parse_dates=["start"]).sort_values("mjd_mid").reset_index(drop=True)
print("program 1055 exposures",len(E),"filters",E.filt.value_counts().to_dict(),flush=True)
F=E[E.filt=="F146"].copy().reset_index(drop=True)
F["block"]=np.where(F.start>="2026-11-01","nov","oct")
lines=[]
def emit(s=""): lines.append(s); print(s)
emit("# Program 1055 F146 inventory (01_inventory.py) 2026-12-13")
rows=[]
for block,g in F.groupby("block",sort=True):
    g=g.reset_index(drop=True)
    emit(f"\nblock {block}: n={len(g)} {g.start.iloc[0]} -> {g.start.iloc[-1]} exptime={sorted(g.exptime.unique())}")
    gaps=(g.start.diff().dt.total_seconds()).to_numpy()
    emit(f" cadence start-to-start s: median {np.nanmedian(gaps):.2f} min {np.nanmin(gaps):.2f} max {np.nanmax(gaps):.2f} n>300s {(gaps>300).sum()}")
    ra=g.ra_ref.to_numpy(float); dec=g.dec_ref.to_numpy(float)
    def shift(i,j): return float(np.hypot((ra[j]-ra[i])*np.cos(np.radians(dec[i])),(dec[j]-dec[i]))*3600)
    for i in range(len(g)-3):
        if shift(i,i+1)>10.0 and gaps[i+1]<300 and gaps[i+2]<300 and gaps[i+3]<300:
            r=dict(block=block,pred_idx=int(i),pred_exp=str(g.exp.iloc[i]),succ1_exp=str(g.exp.iloc[i+1]),
                   succ2_exp=str(g.exp.iloc[i+2]),succ3_exp=str(g.exp.iloc[i+3]),
                   sep1_arcsec=shift(i,i+1),sep2_arcsec=shift(i,i+2),sep3_arcsec=shift(i,i+3),
                   dt1_s=float(gaps[i+1]),dt2_s=float(gaps[i+1]+gaps[i+2]),dt3_s=float(gaps[i+1]+gaps[i+2]+gaps[i+3]),
                   start=str(g.start.iloc[i]),exptime=float(g.exptime.iloc[i]))
            rows.append(r)
            emit(f" pred idx{i} {r['pred_exp']} start {r['start']} sep1={r['sep1_arcsec']:.1f} sep2={r['sep2_arcsec']:.1f} sep3={r['sep3_arcsec']:.1f} dt1={r['dt1_s']:.0f}s")
P=pd.DataFrame(rows)
P["pred_id"]=[f"A_{r.block}_{k}" for k,r in enumerate(P.itertuples())]
P.to_csv(W+"pairs.csv",index=False)
emit(f"\nSample A qualifying predecessors: {len(P)} (oct {(P.block=='oct').sum()}, nov {(P.block=='nov').sum()})")
allsep=bool(((P[["sep1_arcsec","sep2_arcsec","sep3_arcsec"]]>10).all()).all())
emit(f"All lags sep>10arcsec: {allsep}")
open(W+"inventory_summary.txt","w").write("\n".join(lines)+"\n")
print("WROTE pairs.csv inventory_summary.txt")
