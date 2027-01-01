"""muse_kepskyflat 04_planted: frozen injection recovery (RULES.md).
P=1e-3*(u^2-v^2)/2 on 32x32 f grids of ALL sample exposures of wfi07 if
measurable else first measurable det; PASS corr>=0.9 and ratio in [0.5,2].
Null plant P=0 on wfi08 fallback first measurable."""
import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import importlib.util, numpy as np, pandas as pd
spec=importlib.util.spec_from_file_location("a03","code/muse_kepskyflat/03_analyze.py")
a03=importlib.util.module_from_spec(spec); spec.loader.exec_module(a03)
W="work/muse_kepskyflat"; P32=1e-3*(a03.Ug**2-a03.Vg**2)/2.0
def run(det,inject):
    f=pd.read_csv(f"{W}/frames_new.csv",dtype={"exp":str})
    F=f[(f["status"]=="OK")].copy(); F["badq_s"]=F["badq"].fillna("").astype(str).str.strip()
    F=F[(F["badq_s"]!="BADQ")&(F["det"]==det)].sort_values(["start","exp"])
    maps=[]
    for r in F.itertuples():
        G=np.load(f"{W}/grids/{r.exp}_{det}_f146.npz")["G"]
        maps.append(a03.arcmin_map(a03.fgrid(G)+(P32 if inject else 0.0)))
    A=np.stack(maps); epochs=np.array(F["epoch"].astype(str))
    agg=a03.aggregate(A,epochs); return agg["mean8"], agg["valid"]
def main():
    M=pd.read_csv(f"{W}/maps_summary.csv"); meas=M[M.measurable==True].sort_values("det")
    prim="wfi07" if "wfi07" in set(meas.det) else str(meas.iloc[0].det)
    real,valid=run(prim,False); plant,_=run(prim,True); P8=a03.arcmin_map(P32)
    diff=plant-real; v=valid&np.isfinite(P8)&np.isfinite(diff)
    corr=a03.pear(diff[v],P8[v]); ratio=a03.rms(diff[v])/a03.rms(P8[v])
    ok=bool(np.isfinite(corr) and corr>=0.9 and np.isfinite(ratio) and 0.5<=ratio<=2.0)
    rows=[dict(case="planted",det=prim,n_bins=int(v.sum()),rms_P_1e3=a03.rms(P8[v])*1e3,
               corr_vs_P=corr,amplitude_ratio=ratio,status="PASS" if ok else "FAIL")]
    nulldet="wfi08" if "wfi08" in set(meas.det) else prim
    r0,_=run(nulldet,False)
    rows.append(dict(case="null-plant-P0",det=nulldet,n_bins=int(np.isfinite(r0).sum()),rms_P_1e3=0.0,
                     corr_vs_P=np.nan,amplitude_ratio=np.nan,status="REPORTED",
                     note="P=0 differential RMS 0 by construction; operative null = C1 shuffle"))
    out=pd.DataFrame(rows); out.to_csv(f"{W}/planted.csv",index=False)
    open(f"{W}/planted_report.txt","w").write(out.to_string(index=False)+"\n"); print(out.to_string(index=False))
if __name__=="__main__": main()
