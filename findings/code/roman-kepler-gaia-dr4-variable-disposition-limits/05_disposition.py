import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[_v]="1"
import numpy as np,pandas as pd
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..","..")); RAW=os.path.join(ROOT,"work/muse_kepvar4/raw"); OUT=os.path.join(ROOT,"work/muse_kepvar4/results")
G=pd.read_csv(os.path.join(OUT,"matched_summary.csv"),dtype={"source_id":str})
def load(name):
    p=os.path.join(RAW,f"{name}.csv")
    try:
        d=pd.read_csv(p,dtype={"source_id":str}); return d
    except Exception as e: print(name,"missing",e); return pd.DataFrame(columns=["source_id"])
# classifier: keep max prob row per source (gaia4varlmc A1 lesson: multiple rows)
cls=load("classifier")
if len(cls) and "classifier_best_class_prob" in cls:
    cls=cls.sort_values("classifier_best_class_prob",ascending=False).drop_duplicates("source_id",keep="first")
    G=G.merge(cls[["source_id","classifier_best_class_name","classifier_best_class_prob"]],on="source_id",how="left")
else:
    G["classifier_best_class_name"]=np.nan; G["classifier_best_class_prob"]=np.nan
PERIOD=[("rrlyrae",lambda r: r.pf if np.isfinite(r.get("pf",np.nan)) else r.get("p1_o",np.nan)),
 ("cepheid",lambda r: r.pf if np.isfinite(r.get("pf",np.nan)) else r.get("p1_o",np.nan)),
 ("eclipsing",lambda r: 1.0/r.frequency if np.isfinite(r.get("frequency",np.nan)) and r.frequency>0 else np.nan),
 ("long_period",lambda r: 1.0/r.model_phot_frequency if np.isfinite(r.get("model_phot_frequency",np.nan)) and r.model_phot_frequency>0 else np.nan),
 ("short_timescale",lambda r: 1.0/r.frequency if np.isfinite(r.get("frequency",np.nan)) and r.frequency>0 else np.nan),
 ("rotation",lambda r: r.best_rotation_period if np.isfinite(r.get("best_rotation_period",np.nan)) else np.nan)]
per={}; psrc={}
presence={}
for lab in ["rrlyrae","cepheid","eclipsing","long_period","short_timescale","rotation","flaring","yso","agn","pms_oscillator"]:
    d=load(lab); presence[lab]=set(d.source_id.astype(str)) if len(d) else set()
    G[f"in_{lab}_table"]=G.source_id.isin(presence[lab])
for lab,fn in PERIOD:
    d=load(lab)
    if not len(d): continue
    for _,r in d.iterrows():
        sid=str(r.source_id)
        if sid in per: continue
        try: v=float(fn(r))
        except Exception: v=np.nan
        if np.isfinite(v) and v>0: per[sid]=v; psrc[sid]=lab
G["period_d"]=G.source_id.map(lambda x: per.get(str(x),np.nan)); G["period_src"]=G.source_id.map(lambda x: psrc.get(str(x),"missing"))
# V1
try:
    V=pd.read_csv(os.path.join(OUT,"v1_results.csv"),dtype={"source_id":str}); G=G.merge(V,on="source_id",how="left")
except Exception as e: print("v1 missing",e); G["roman_tier"]=np.nan
# Skydex hits (match.py --csv out, radius 5 frozen)
try:
    S=pd.read_csv(os.path.join(OUT,"skydex_out.csv"),dtype={"query":str})
    hits=set(S["query"].astype(str)) if len(S) else set()
    G["skydex_hit"]=G.source_id.astype(str).isin(hits)
    smap=S.sort_values("sep_arcsec").groupby(S["query"].astype(str))["finding_id"].first().to_dict() if len(S) else {}
    G["skydex_finding"]=G.source_id.astype(str).map(smap)
except Exception as e: print("skydex missing",e); G["skydex_hit"]=False; G["skydex_finding"]=np.nan
def truthy_col(c): return G[c].astype(str).str.lower().isin(["true","1"]) if c in G else pd.Series(False,index=G.index)
specific=np.zeros(len(G),bool)
for lab in ["rrlyrae","cepheid","eclipsing","long_period","short_timescale","rotation","flaring","yso","agn","pms_oscillator"]:
    specific|=G[f"in_{lab}_table"].values
hasclass=G.classifier_best_class_name.notna().values&(G.classifier_best_class_name.astype(str).str.len()>0)&(G.classifier_best_class_name.astype(str)!="nan")
conf=(G.classifier_best_class_prob.values>=0.9)
unexpl=(G.tier.values=="primary_pm")&(specific|hasclass)&(~G.skydex_hit.values)&(~conf)
# note: (b) on-disk DR3 vari list covering Kepler: none found at inventory (recorded in RULES sec5); dr3_known_pm descriptive only
G["unexplained"]=unexpl
def verdict(r):
    u="UNEXPLAINED_" if r.unexplained else ""
    rt=str(r.get("roman_tier",""))
    if r.tier=="primary_pm" and rt=="V2_VERIFIED": return u+"VERIFIED_VAR"
    if r.tier=="primary_pm" and rt=="V1_SUGGESTIVE": return u+"SUGGESTIVE"
    if r.tier in ("primary_pm","secondary_nopm_cat"): return u+"COUNTERPART_ONLY" if rt in ("V0_UNCONFIRMED","V0_NOPOINTS",np.nan) or not isinstance(rt,str) or rt=="nan" else u+"UNCONFIRMED"
    if r.tier=="near_0p3_2": return "NEAR_MISS_ONLY"
    return "NO_COUNTERPART"
G["verdict"]=G.apply(verdict,axis=1)
cols=["source_id","tier","verdict","unexplained","ra","dec","ra_prop","dec_prop","sep_prop","sep_cat","pm_ok","phot_g_mean_mag","g_bp_rp","parallax","ruwe",
 "classifier_best_class_name","classifier_best_class_prob","period_d","period_src","skydex_hit","skydex_finding","dr3_known_pm","many_to_one",
 "match_idx","roman_mag","roman_n_exp","roman_n_good","roman_snr","roman_sharp","roman_ext","roman_ndate","roman_fwhm","roman_rnn",
 "roman_gMeanPSFMag","roman_rMeanPSFMag","roman_iMeanPSFMag","roman_zMeanPSFMag","roman_yMeanPSFMag","ps1_g_i",
 "range_mag_g_fov","num_selected_g_fov","roman_tier","v1_n_good","v1_n_block","v1_chi2dof","v1_range_mag","v1_blockdiff_mag","v1_blockdiff_sig","v1_extpair_mag","v1_extpair_sig","shift_V2"]
cols=[c for c in cols if c in G.columns]
keep=["source_id"]+[c for c in cols if c!="source_id"]+[f"in_{l}_table" for l in presence]+[c for c in G.columns if c.startswith("in_vari_")]
D=G[keep].copy()
D["sort_unexpl"]=np.where(D.unexplained,0,1)
D=D.sort_values(["sort_unexpl","classifier_best_class_prob","phot_g_mean_mag","source_id"],ascending=[True,False,True,True],na_position="last")
D.to_csv(os.path.join(OUT,"disposition.csv"),index=False)
# counts
cnt=[]
cnt.append(["DR4 vari_summary unique (cone-union tiles)",len(G)])
for t in ["primary_pm","secondary_nopm_cat","near_0p3_2","unmatched"]: cnt.append([f"tier {t}",int((G.tier==t).sum())])
for lab in presence: cnt.append([f"in {lab} table (fetched scope)",int(G[f'in_{lab}_table'].sum())])
cnt.append(["period known",int(np.isfinite(G.period_d).sum())]); cnt.append(["classifier present",int(hasclass.sum())])
cnt.append(["unexplained (primary, specific/class, no skydex, prob<0.9)",int(unexpl.sum())])
if "roman_tier" in G:
    for k,v in G.roman_tier.value_counts(dropna=False).items(): cnt.append([f"roman_tier {k}",int(v)])
for k,v in G.verdict.value_counts().items(): cnt.append([f"verdict {k}",int(v)])
pd.DataFrame(cnt,columns=["item","n"]).to_csv(os.path.join(OUT,"counts.csv"),index=False)
print(pd.DataFrame(cnt,columns=["item","n"]).to_string(index=False))
# unexplained ranked head
U=D[D.unexplained].head(200); U.to_csv(os.path.join(OUT,"unexplained_ranked.csv"),index=False)
print("unexplained head:"); print(U[["source_id","verdict","classifier_best_class_name","classifier_best_class_prob","period_d","period_src","phot_g_mean_mag","roman_mag","roman_tier"]].head(30).to_string(index=False))
print("DISPOSITION DONE")
