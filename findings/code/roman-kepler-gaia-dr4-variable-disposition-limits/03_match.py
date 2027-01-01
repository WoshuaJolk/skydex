import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[_v]="1"
import numpy as np,pandas as pd
from scipy.spatial import cKDTree
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
RAW=os.path.join(ROOT,"work/muse_kepvar4/raw"); OUT=os.path.join(ROOT,"work/muse_kepvar4/results"); os.makedirs(OUT,exist_ok=True)
def unit(ra,dec):
    ra=np.radians(np.asarray(ra,float)); dec=np.radians(np.asarray(dec,float))
    return np.c_[np.cos(dec)*np.cos(ra),np.cos(dec)*np.sin(ra),np.sin(dec)]
def sep_arcsec(a,b): return np.degrees(2*np.arcsin(np.clip(np.linalg.norm(a-b,axis=1)/2,0,1)))*3600
# known-pair unit check
p1=unit([290.0],[44.0]); p2=unit([290.0+0.3/3600/np.cos(np.radians(44.0))],[44.0])
print("UNITCHECK sep_arcsec for 0.3as offset =",sep_arcsec(p1,p2)[0],flush=True)
# Roman master subset
cols=["idx","rra","rdec","mag","n_exp","n_good","snr","sharp","ext","fwhm","rnn","ndate","tR","objID","gMeanPSFMag","rMeanPSFMag","iMeanPSFMag","zMeanPSFMag","yMeanPSFMag","g_id","G","gclass","iflag","pflag","det"]
M=pd.read_parquet(os.path.join(ROOT,"work/pm/kepler1087/obj.parquet"),columns=cols)
print(f"obj rows={len(M)}",flush=True)
med_yr=float(np.nanmedian(M.tR.values)); print(f"ROMAN_MEDIAN_EPOCH_YR tR={med_yr:.5f}",flush=True)
tree=cKDTree(unit(M.rra.values,M.rdec.values))
G=pd.read_csv(os.path.join(RAW,"summary_all.csv"),dtype={"source_id":str})
print(f"DR4 summary unique={len(G)}",flush=True)
ref=np.where(np.isfinite(G.ref_epoch.values),G.ref_epoch.values,2017.5); dt=med_yr-ref
haspm=np.isfinite(G.pmra.values)&np.isfinite(G.pmdec.values)
gra=G.ra.values.copy(); gdec=G.dec.values.copy()
gra[haspm]+=(G.pmra.values[haspm]*dt[haspm]/3.6e6)/np.cos(np.radians(G.dec.values[haspm]))
gdec[haspm]+=G.pmdec.values[haspm]*dt[haspm]/3.6e6
G["ra_prop"]=gra; G["dec_prop"]=gdec; G["pm_ok"]=haspm; G["roman_med_yr"]=med_yr
def nn(ra,dec):
    q=unit(ra,dec); d,i=tree.query(q); s=np.degrees(2*np.arcsin(np.clip(d/2,0,1)))*3600; return s,i
d_prop,i_prop=nn(gra,gdec); d_cat,i_cat=nn(G.ra.values,G.dec.values)
G["sep_prop"]=d_prop; G["sep_cat"]=d_cat
tier=np.full(len(G),"unmatched",dtype=object)
mprim=haspm&(d_prop<=0.3); tier[mprim]="primary_pm"
msec=(~haspm)&(d_cat<=0.3); tier[msec]="secondary_nopm_cat"
near=(tier=="unmatched")&(np.where(haspm,d_prop,d_cat)<=2.0); tier[near]="near_0p3_2"
G["tier"]=tier
idx=np.where(mprim,i_prop,np.where(msec,i_cat,-1)); G["match_idx"]=np.where(idx>=0,M.idx.values[np.maximum(idx,0)],np.nan)
# many-to-one
vc=pd.Series(idx[idx>=0]).value_counts(); dup=set(vc[vc>1].index.tolist())
G["many_to_one"]=np.array([ (j in dup) if j>=0 else False for j in idx])
char=[c for c in cols if c not in ("rra","rdec","idx")]
Mc=M.iloc[np.maximum(idx,0)]
for c in char: G[f"roman_{c}"]=np.where(idx>=0,Mc[c].values,np.nan)
G["g_bp_rp"]=G.phot_bp_mean_mag-G.phot_rp_mean_mag
G["ps1_g_i"]=G.roman_gMeanPSFMag-G.roman_iMeanPSFMag
G["dr3_known_pm"]=np.isfinite(G.roman_g_id.values)  # pm DR3 cross-id presence (descriptive)
G.to_csv(os.path.join(OUT,"matched_summary.csv"),index=False)
print(f"primary={int(mprim.sum())} secondary={int(msec.sum())} near={int(near.sum())} unmatched={int((tier=='unmatched').sum())}",flush=True)
if mprim.sum(): print("primary sep pct",np.percentile(d_prop[mprim],[0,50,90,99,100]).round(4),flush=True)
print(f"pm_ok={int(haspm.sum())} med_yr={med_yr:.4f} many_to_one_primary={int((mprim&G.many_to_one.values).sum())}",flush=True)
stats=[]
for lab,dra,ddec in [("real",0,0),("shiftRA10",10,0),("shiftDec10",0,10),("shiftRA60",60,0),("shiftRAm60",-60,0),("shiftDec60",0,60)]:
    dd,ii=nn(gra+dra/3600.0/np.cos(np.radians(gdec)),gdec+ddec/3600.0)
    stats.append(dict(control=lab,n_pm03=int((haspm&(dd<=0.3)).sum()),n_nopm03cat=int(((~haspm)&(dd<=0.3)).sum())))
    print(stats[-1],flush=True)
pd.DataFrame(stats).to_csv(os.path.join(OUT,"match_controls.csv"),index=False)
# skydex input (primary+secondary propagated/catalogue positions used)
sub=G.loc[mprim|msec,["source_id","ra_prop","dec_prop"]].copy(); sub.columns=["source_id","ra","dec"]
sub.to_csv(os.path.join(OUT,"skydex_in.csv"),index=False)
flagcols=[c for c in G.columns if c.startswith("in_vari_")]
fc=pd.DataFrame({"flag":flagcols,"n_all":[int((G[c].astype(str).str.lower().isin(["true","1"])).sum()) for c in flagcols],
                 "n_primary":[int((G.loc[mprim,c].astype(str).str.lower().isin(["true","1"])).sum()) for c in flagcols]})
fc.to_csv(os.path.join(OUT,"flag_counts.csv"),index=False); print(fc.to_string(index=False),flush=True)
print("MATCH DONE",flush=True)
