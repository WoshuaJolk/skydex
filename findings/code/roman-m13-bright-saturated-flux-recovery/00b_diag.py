import os
os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["MKL_NUM_THREADS"]="1"; os.environ["NUMEXPR_NUM_THREADS"]="1"
import numpy as np, pandas as pd
st=pd.read_parquet("work/m13/results/startable.parquet")
s1=st[st.date==1].reset_index(drop=True)
dr=pd.read_parquet("work/muse_gaiadr4m13/results/roman_dr4_matched.parquet").sort_values("roman_idx").reset_index(drop=True)
M=s1.copy()
for c in dr.columns:
    if c not in M.columns or c in ("dr4_matched03","dr4_ambig","dr4_phot_g_mean_mag","dr4_bp_rp","dr4_sep","dr4_pm_sep2"):
        M[c]=dr[c].values
def cnt(mask,label): print("%-55s %d"%(label,int(np.sum(mask))),flush=True)
base=np.ones(len(M),bool)
cnt(base,"all date1")
cnt(M.dr4_matched03.values,"dr4_matched03")
cnt(M.dr4_matched03.values & ~M.dr4_ambig.values,"matched03 & not ambig")
cnt((M.G.values<=17) if "G" in M else (pd.to_numeric(M.dr4_phot_g_mean_mag,errors="coerce").values<=17),"dr4 G<=17 (nearest, any match state)")
G=pd.to_numeric(M.dr4_phot_g_mean_mag,errors="coerce").values
m03=M.dr4_matched03.values==True
cnt(m03&(G<=17),"matched03 & G<=17")
cnt(m03&(G<=17)&~M.dr4_ambig.values,"+not ambig")
cnt(m03&(G<=17)&~M.dr4_ambig.values&(M.is_ext.values==False),"+not is_ext")
cnt(m03&(G<=17)&~M.dr4_ambig.values&(M.is_ext.values==False)&np.isfinite(M.m_f146.values),"+finite m_f146")
cnt(m03&(G<=17)&np.isfinite(M.m_f146.values),"matched03&G<=17&finite m_f146 (no ambig/ext cuts)")
# by stratum for that
for lo,hi in [(0,2),(2,5),(5,8),(8,15),(15,30),(30,45)]:
    sel=m03&(G<=17)&(M.r_arcmin.values>=lo)&(M.r_arcmin.values<hi)
    print("stratum %s-%s matched03&G<=17 n=%d ambig=%d is_ext=%d finite_mf146=%d finite_both=%d"%(lo,hi,sel.sum(),(sel&M.dr4_ambig.values).sum() if False else (M.dr4_ambig.values[sel]).sum(),(M.is_ext.values[sel]==True).sum(),np.isfinite(M.m_f146.values[sel]).sum(),(np.isfinite(M.m_f146.values[sel])&np.isfinite(pd.to_numeric(M.dr4_bp_rp,errors="coerce").values[sel])).sum()))
# Roman bright sanity
for thr in [16,17,18]:
    sel=M.mag.values<thr
    print("Roman mag<%s n=%d matched03=%d G<=17&matched03=%d ambig among those=%d is_ext=%d mf146finite=%d DR3G<17=%d"%(thr,sel.sum(),(sel&m03).sum(),(sel&m03&(G<=17)).sum(),(M.dr4_ambig.values[sel&m03&(G<=17)]).sum(),(M.is_ext.values[sel&m03&(G<=17)]==True).sum() if (sel&m03&(G<=17)).any() else 0,np.isfinite(M.m_f146.values[sel&m03&(G<=17)]).sum(),(pd.to_numeric(M.gaia_phot_g_mean_mag,errors="coerce").values[sel]<=17).sum()))
# control pool stepwise
print("--- control stepwise ---")
steps=[("matched03&notambig",m03&~M.dr4_ambig.values),
("G17-20",(G>17)&(G<=20)),
("sat==0",M.sat_frac.values==0),
("qual",M.qual.values==True),
("not ext",M.is_ext.values==False),
("nn>=2",M.nn.values>=2.0),
("r>=8",M.r_arcmin.values>=8),
("mag18-21",(M.mag.values>=18)&(M.mag.values<=21)),
("finite mf146",np.isfinite(M.m_f146.values)),
("finite bprp",np.isfinite(pd.to_numeric(M.dr4_bp_rp,errors="coerce").values))]
mask=np.ones(len(M),bool)
for label,mm in steps:
    mask=mask&mm; print("%-20s cumulative %d"%(label,mask.sum()))
print("nn quantiles for G17-20 matched03 sat0:",np.nanquantile(M.nn.values[m03&(G>17)&(G<=20)&(M.sat_frac.values==0)],[0,.25,.5,.75,.9,.99]))
print("sat_frac quantiles G17-20 matched03:",np.nanquantile(M.sat_frac.values[m03&(G>17)&(G<=20)],[0,.25,.5,.75,.9,.99]))
print("is_ext frac matched03&G<=17:",(M.is_ext.values[m03&(G<=17)]==True).mean())
print("ambig frac matched03&G<=17:",(M.dr4_ambig.values[m03&(G<=17)]).mean())
print("mf146 finite frac matched03&G<=17:",np.isfinite(M.m_f146.values[m03&(G<=17)]).mean())
print("bprp finite frac matched03&G<=17:",np.isfinite(pd.to_numeric(M.dr4_bp_rp,errors="coerce").values[m03&(G<=17)]).mean())
