import os
os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["MKL_NUM_THREADS"]="1"; os.environ["NUMEXPR_NUM_THREADS"]="1"
import numpy as np, pandas as pd, glob, subprocess
out=[]
def p(s=""):
    print(s, flush=True); out.append(str(s))
st=pd.read_parquet("work/m13/results/startable.parquet")
p("startable %d cols=%s"%(len(st),list(st.columns)))
s1=st[st.date==1].copy()
p("date1 %d mag quantiles %s"%(len(s1),np.nanquantile(s1.mag,[0,.001,.01,.05,.5])))
bins=[0,2,5,8,15,30,45]
for lo,hi in zip(bins[:-1],bins[1:]):
    sub=s1[(s1.r_arcmin>=lo)&(s1.r_arcmin<hi)]
    p("r %s-%s n=%d mag<16:%d <17:%d <18:%d <19:%d sat>0:%d sat&mag<18:%d nn<1:%d nn<2:%d"%(lo,hi,len(sub),(sub.mag<16).sum(),(sub.mag<17).sum(),(sub.mag<18).sum(),(sub.mag<19).sum(),(sub.sat_frac>0).sum(),((sub.sat_frac>0)&(sub.mag<18)).sum(),(sub.nn<1).sum(),(sub.nn<2).sum()))
known_any=(s1.k_Clement!="")|(s1.k_VSX!="")|(s1.k_GaiaDR3!="")|(s1.k_SIMBAD!="")
for thr in [15,16,17,18,19]:
    sub=s1[s1.mag<thr]
    p("mag<%s n=%d satmed %.4f sat>0frac %.3f nnmed %.2f gaiaDR3 %.3f knownClem %d knownany %d"%(thr,len(sub),sub.sat_frac.median(),(sub.sat_frac>0).mean(),sub.nn.median(),sub.gaia_source_id.notna().mean(),(sub.k_Clement!="").sum(),known_any.loc[sub.index].sum()))
try:
    dr4=pd.read_parquet("work/muse_gaiadr4m13/results/roman_dr4_matched.parquet")
    p("dr4matched %d cols=%s"%(len(dr4),list(dr4.columns)))
    p(dr4.head(3).to_string())
    for c in dr4.columns:
        if "g_mean" in c or "phot_g" in c:
            v=pd.to_numeric(dr4[c],errors="coerce")
            p("%s quantiles %s n<16 %d <17 %d <18 %d"%(c,np.nanquantile(v,[0,.01,.05,.5,.95]),(v<16).sum(),(v<17).sum(),(v<18).sum()))
except Exception as e:
    p("dr4matched ERR %r"%e)
cuts=glob.glob("work/m13/cut/cut_*.npz")
p("existing cut npz %d sample %s"%(len(cuts),cuts[:5]))
b=s1[s1.mag<18].copy()
p("bright<18 by det %s"%b.det.value_counts().to_dict())
p(b.groupby(pd.cut(b.r_arcmin,bins)).sat_frac.agg(["count",lambda x:(x>0).sum(),"median"]).to_string())
kv=b[(b.k_Clement!="")|(b.k_VSX!="")|(b.k_GaiaDR3!="")|(b.k_SIMBAD!="")]
p("known-var bright<18 %d"%len(kv))
p(kv[["ra","dec","mag","r_arcmin","nn","sat_frac","k_Clement","k_VSX","k_GaiaDR3","k_SIMBAD","det","sid"]].head(30).to_string())
p(subprocess.run(["bash","-c","find work/m13 -name *_ref.parquet | head; find work/m13 -name wfi05_d1_* | head -20; ls work/m13/search/wfi05_d1* 2>/dev/null | head"],capture_output=True,text=True).stdout)
open("work/muse_m13brightflux/results/audit.txt","w").write("\n".join(out)+"\n")
