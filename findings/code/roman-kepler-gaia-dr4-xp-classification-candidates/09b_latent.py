import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v]="1"
import numpy as np, pandas as pd, pyarrow.parquet as pq, pathlib, glob
OUT=pathlib.Path("work/muse_kepxp4")
P=pd.read_csv(OUT/"pixel_verdicts.csv",dtype={"gaia_source_id":str})
PS=pd.read_csv(OUT/"pixel_set_kepxp4.csv",dtype={"gaia_source_id":str})
M=PS.merge(P[["gaia_source_id","verdict"]],on="gaia_source_id",how="left")
foot=pd.read_csv("work/pm/kepler1087/footprint_det.csv",usecols=["exp","mjd"])
exp_mjd=foot.groupby("exp")["mjd"].first()
order=exp_mjd.sort_values()
exp_list=list(order.index); exp_rank={e:i for i,e in enumerate(exp_list)}
print("exposures in footprint_det:",len(exp_list),flush=True)
rows=[]
for r in M.itertuples():
    rec=dict(gaia_source_id=str(r.gaia_source_id),ra=r.ra,dec=r.dec,xp_class=r.xp_class,pixel_verdict=r.verdict,n_dates=int(r.n_dates),best_exp=str(r.best_exp),best_det=int(r.best_det),best_x=float(r.best_x),best_y=float(r.best_y),latent_verdict="NOT_CHECKED")
    if str(r.best_exp) not in exp_rank:
        rec["latent_note"]="best_exp not in footprint_det"; rows.append(rec); continue
    rank=exp_rank[str(r.best_exp)]
    # preceding two exposures (chronological) on same detector
    suspects=[]
    for back in (1,2):
        if rank-back<0: continue
        pexp=exp_list[rank-back]
        f=f"work/pm/kepler1087/roman/{pexp}_f146.parquet"
        try: cat=pq.read_table(f,columns=["x_psf","y_psf","psf_flux","det"]).to_pandas()
        except Exception as e: suspects.append(f"prev{back}_catfail"); continue
        cd=cat[cat.det==int(r.best_det)]
        if len(cd)==0: suspects.append(f"prev{back}_nodet"); continue
        d=np.hypot(cd.x_psf.values-float(r.best_x),cd.y_psf.values-float(r.best_y))
        j=int(np.argmin(d)); flux=float(cd.psf_flux.values[j])
        mag=31.4-2.5*np.log10(flux) if flux>0 else np.nan
        rec[f"prev{back}_exp"]=pexp; rec[f"prev{back}_dist_px"]=float(d[j]); rec[f"prev{back}_mag"]=float(mag)
        if d[j]<=3.0 and np.isfinite(mag) and mag<17.0: suspects.append(f"prev{back}_BRIGHTmag{mag:.2f}d{d[j]:.1f}px")
    if suspects and any("BRIGHT" in s for s in suspects):
        rec["latent_verdict"]="LATENT_SUSPECT"; rec["latent_note"]=";".join(suspects)
    elif rank>=1:
        rec["latent_verdict"]="LATENT_CLEAR_cat"; rec["latent_note"]=";".join(suspects) if suspects else "no bright source within 3px in preceding 2 exposures (same det, catalogue-level)"
    rows.append(rec)
    print(rec["gaia_source_id"][:6],r.verdict,"n_dates",int(r.n_dates),rec["latent_verdict"],rec.get("latent_note",""),flush=True)
L=pd.DataFrame(rows); L.to_csv(OUT/"latent_predecessor_check.csv",index=False)
print(L.latent_verdict.value_counts().to_dict(),flush=True)
print("PASS+single-date+suspect:",int(((L.pixel_verdict=="PASS")&(L.n_dates<=1)&(L.latent_verdict=="LATENT_SUSPECT")).sum()),flush=True)
print("PASS+single-date+clear:",int(((L.pixel_verdict=="PASS")&(L.n_dates<=1)&(L.latent_verdict=="LATENT_CLEAR_cat")).sum()),flush=True)
print("DONE09b")
