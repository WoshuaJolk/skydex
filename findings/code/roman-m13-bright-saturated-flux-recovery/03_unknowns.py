import os
os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["MKL_NUM_THREADS"]="1"; os.environ["NUMEXPR_NUM_THREADS"]="1"
import numpy as np, pandas as pd, json
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
RES=os.path.join(ROOT,"work/muse_m13brightflux/results"); log=[]
def p(s=""): print(s,flush=True); log.append(str(s))
S=pd.read_csv(RES+"/stamp_summary.csv")
info=json.load(open(RES+"/catalogue_info.json"))
p("stamp summary n=%d sets=%s Acorr=%s"%(len(S),S["set"].value_counts().to_dict(),info.get("Acorr")))
# morphology: monotonic growth within 20% tolerance on medians (F1.5<=F3*1.2 etc chain via F8>=0.8*prev largest)
def morph_ok(r):
    f=[r.get("F1.5_med"),r.get("F3.0_med"),r.get("F5.0_med"),r.get("F8.0_med")]
    if not np.all(np.isfinite(f)): return False
    return bool(f[3]>=0.8*f[2] and f[2]>=0.8*f[1] and f[1]>=0.8*f[0] and f[3]>0)
S["morph_ok"]=S.apply(morph_ok,axis=1)
# candidates: P rows only (set contains S1 or S2), stamp_outlier, usable>=3
cand=S[(S["set"].str.contains("S1|S2"))&(S.stamp_outlier==True)].copy()
p("stamp outliers among S1/S2 n=%d"%len(cand))
def same_sign(r):
    if bool(r.get("outlier",False)):
        return bool((r.dm>0 and r.R_stamp<0.75) or (r.dm<0 and r.R_stamp>1.33))
    return False
cand["cat_outlier"]=cand.outlier==True
cand["same_sign"]=cand.apply(same_sign,axis=1)
cand["kind"]=np.where(cand.cat_outlier&cand.same_sign,"cat+stamp",np.where(cand.cat_outlier,"cat_outlier_stamp_opposite","stamp_only"))
p(cand.kind.value_counts().to_dict())
U=cand[cand.kind.isin(["cat+stamp","stamp_only"])].copy()
# disposition
def known_label(r):
    labs=[]
    for c in ["k_Clement","k_VSX","k_GaiaDR3","k_SIMBAD","k_ATNF"]:
        v=r.get(c,"")
        if isinstance(v,str) and v.strip(): labs.append("%s=%s"%(c,v.strip()))
    for c in ["sep_known","sep_simbadfield"]:
        if c in r and np.isfinite(r[c]) and r[c]<=2.0: labs.append("%s=%.2fas"%(c,r[c]))
    pt=r.get("dr4_period_table","")
    if bool(r.get("dr4_is_vari",False)) and isinstance(pt,str) and pt.strip() and pt.lower()!="nan":
        labs.append("DR4vari_period=%s P=%s"%(pt,r.get("dr4_period_d")))
    return "; ".join(labs)
U["known_disp"]=U.apply(known_label,axis=1)
U["is_known"]=U.known_disp!=""
U["vari_flag_only"]=U.apply(lambda r: bool(r.get("dr4_is_vari",False)) and not (isinstance(r.get("dr4_period_table",""),str) and str(r.get("dr4_period_table")).strip() and str(r.get("dr4_period_table")).lower()!="nan"),axis=1)
def verdict(r):
    if r.is_known: return "dispositioned-known (not unknown)"
    if not r.morph_ok: return "morphology-fail (not unknown)"
    if r.vari_flag_only: return "vari-flag-only (not claimed)"
    return "UNKNOWN candidate"
U["verdict"]=U.apply(verdict,axis=1)
U["abslogRstamp"]=np.abs(np.log10(U.R_stamp.clip(lower=1e-9)))
U=U.sort_values("abslogRstamp",ascending=False).reset_index(drop=True)
U.insert(0,"unk_rank",np.arange(1,len(U)+1))
cols=["unk_rank","verdict","kind","ra","dec","det","sid","r_arcmin","nn","sat_frac","both_dates","is_ext","G","bp_rp","dr4_source_id","dr4_pm_verdict","dr4_is_vari","dr4_period_table","dr4_period_d","m_f146","m_pred","dm","R_cat","F1.5_med","F3.0_med","F5.0_med","F8.0_med","R_stamp","growth83","growth53","n_exp_usable","nsat8_med","nanfrac8_med","morph_ok","known_disp","k_Clement","k_VSX","k_GaiaDR3","k_SIMBAD"]
U[[c for c in cols if c in U.columns]].to_csv(RES+"/unknowns_all.csv",index=False)
p("unknowns_all n=%d verdicts=%s"%(len(U),U.verdict.value_counts().to_dict()))
p(U[[c for c in ["unk_rank","verdict","kind","ra","dec","G","r_arcmin","nn","dm","R_cat","R_stamp","known_disp"] if c in U.columns]].to_string())
# S1 stratum stamp table + S3 scatter
strata=[(0,2),(2,5),(5,8),(8,15),(15,30),(30,45)]
rows=[]
for lab,mask in [("S1",S["set"].str.contains("S1")),("S2",S["set"].str.contains("S2")),("S3_controls",S["set"].str.contains("S3"))]:
    sub=S[mask]
    for lo,hi in strata:
        ss=sub[(sub.r_arcmin>=lo)&(sub.r_arcmin<hi)]
        if not len(ss): continue
        rows.append(dict(set_=lab,stratum="%s-%s"%(lo,hi),n=len(ss),med_Rstamp=float(np.nanmedian(ss.R_stamp)),mad_logR=float(1.4826*np.nanmedian(np.abs(np.log10(ss.R_stamp.clip(lower=1e-9))-np.nanmedian(np.log10(ss.R_stamp.clip(lower=1e-9)))))) if np.isfinite(ss.R_stamp).any() else np.nan,med_growth83=float(np.nanmedian(ss.growth83)),med_growth53=float(np.nanmedian(ss.growth53)),n_stamp_out=int(ss.stamp_outlier.sum()),med_nsat8=float(np.nanmedian(ss.nsat8_med))))
        p("%s r%s-%s n=%d medRstamp=%.3f medGrowth83=%.2f stamp_out=%d"%(lab,lo,hi,len(ss),rows[-1]["med_Rstamp"],rows[-1]["med_growth83"],rows[-1]["n_stamp_out"]))
pd.DataFrame(rows).to_csv(RES+"/stamp_strata.csv",index=False)
s3=S[S["set"].str.contains("S3")]
p("S3 controls R_stamp quantiles %s n=%d stamp_out=%d"%(np.nanquantile(s3.R_stamp,[0,.25,.5,.75,1]) if len(s3) else "none",len(s3),int(s3.stamp_outlier.sum()) if len(s3) else 0))
# shifted control stats
p("shifted F8/Fpred (P sets) median=%.4f quantiles=%s"%(float(np.nanmedian((S.Fshift8_med/S.F_pred))),np.nanquantile(S.Fshift8_med/S.F_pred,[0,.5,.9,.99,1])))
open(RES+"/unknowns_log.txt","w").write("\n".join(log)+"\n")
