import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[_v]="1"
# V0b: for top unexplained with NO_COUNTERPART verdict (from disposition ranked order, top 20 frozen),
# scan per-exposure L4 catalogues for nearest detection within 0.6 arcsec. Catalogue-level only.
import numpy as np,pandas as pd,glob
from scipy.spatial import cKDTree
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..","..")); OUT=os.path.join(ROOT,"work/muse_kepvar4/results")
D=pd.read_csv(os.path.join(OUT,"disposition.csv"),dtype={"source_id":str})
spec=[c for c in ["in_rrlyrae_table","in_cepheid_table","in_eclipsing_table","in_long_period_table","in_short_timescale_table"] if c in D.columns]
sel=D[(D.tier=="unmatched")&(D[spec].any(axis=1))].sort_values("phot_g_mean_mag").head(20).copy()  # amended V0b trigger (RULES 18:40Z)
print(f"V0b targets={len(sel)}",flush=True); print(sel[["source_id","ra_prop","dec_prop","phot_g_mean_mag"]].to_string(index=False),flush=True)
def unit(ra,dec):
    ra=np.radians(np.asarray(ra,float)); dec=np.radians(np.asarray(dec,float)); return np.c_[np.cos(dec)*np.cos(ra),np.cos(dec)*np.sin(ra),np.sin(dec)]
q=unit(sel.ra_prop.values,sel.dec_prop.values)
best=np.full(len(sel),1e9); bestf=[""]*len(sel); ndet=np.zeros(len(sel),int); mags={i:[] for i in range(len(sel))}
files=sorted(glob.glob(os.path.join(ROOT,"work/pm/kepler1087/roman/*_f146.parquet")))
cols=["ra_psf","dec_psf","psf_flux","psf_flux_err","sharpness"]
for f in files:
    d=pd.read_parquet(f,columns=cols); m=np.isfinite(d.ra_psf.values)&np.isfinite(d.dec_psf.values); d=d.loc[m]
    if not len(d): continue
    tree=cKDTree(unit(d.ra_psf.values,d.dec_psf.values)); dist,i=tree.query(q)
    sep=np.degrees(2*np.arcsin(np.clip(dist/2,0,1)))*3600
    for k in range(len(sel)):
        if sep[k]<best[k]: best[k]=sep[k]; bestf[k]=os.path.basename(f)
        if sep[k]<=0.6:
            ndet[k]+=1; fl=d.psf_flux.values[i[k]]
            if fl>0: mags[k].append(31.4-2.5*np.log10(fl))
sel["l4_best_sep_arcsec"]=best; sel["l4_best_file"]=bestf; sel["l4_ndet_le0p6"]=ndet
sel["l4_mag_median"]=[float(np.median(mags[k])) if mags[k] else np.nan for k in range(len(sel))]
sel[["source_id","ra_prop","dec_prop","phot_g_mean_mag","l4_best_sep_arcsec","l4_best_file","l4_ndet_le0p6","l4_mag_median"]].to_csv(os.path.join(OUT,"v0b_l4check.csv"),index=False)
print(sel[["source_id","l4_best_sep_arcsec","l4_ndet_le0p6","l4_mag_median"]].to_string(index=False),flush=True)
print("V0B DONE",flush=True)
