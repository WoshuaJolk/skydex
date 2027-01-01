import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import glob, numpy as np, pandas as pd
from scipy import stats
files=sorted(glob.glob("work/muse_kepcosmic/chunks/*.npz"))
print("chunk files",len(files))
seedcnt={d:np.zeros((4088,4088),dtype=np.uint8) for d in range(1,19)}
dnucnt={d:np.zeros((4088,4088),dtype=np.uint8) for d in range(1,19)}
hwa={d:set() for d in range(1,19)}; nexp={d:0 for d in range(1,19)}; data={}
for f in files:
    z=np.load(f); d=int(z["det"]); data[f]=z; nexp[d]+=1
    s=np.zeros((4088,4088),bool); s[z["seed_y"],z["seed_x"]]=True; seedcnt[d]+=s.astype(np.uint8)
    t=np.zeros((4088,4088),bool); t[z["dn_y"],z["dn_x"]]=True; dnucnt[d]+=t.astype(np.uint8)
print("exposures per det",nexp)
persistent={d:(seedcnt[d]>=3) for d in range(1,19)}
staticdnu={d:(dnucnt[d]>=3) for d in range(1,19)}
for f,z in data.items():
    d=int(z["det"]); hwa[d].update(zip(z["hw_y"].tolist(),z["hw_x"].tolist()))
hotunion={}
for d in range(1,19):
    m=persistent[d].copy(); m|=staticdnu[d]
    if hwa[d]:
        yy=np.array([p[0] for p in hwa[d]]); xx=np.array([p[1] for p in hwa[d]]); m[yy,xx]=True
    hotunion[d]=m
    print("det",d,"union",int(m.sum()),"persistent",int(persistent[d].sum()),"staticDNU",int(staticdnu[d].sum()),"hotwarm",len(hwa[d]))
def clean_mask(z,prefix,det):
    hu=hotunion[det]; starts=z[prefix+"_pix_start"]; py=z[prefix+"_pix_y"]; px=z[prefix+"_pix_x"]
    keep=np.ones(len(z[prefix+"_y"]),bool)
    for i in range(len(keep)):
        a,b=int(starts[i]),int(starts[i+1])
        if hu[py[a:b],px[a:b]].any(): keep[i]=False
    return keep
rows=[]
for f,z in data.items():
    d=int(z["det"]); area=int(z["valid_count"]-hotunion[d].sum())
    kr=clean_mask(z,"r",d); ki=clean_mask(z,"i",d)
    jump_any=z["r_dq_any_jump"][kr]; jump_peak=((z["r_dq_peak"][kr].astype(np.uint64)&4)!=0); dnu_peak=((z["r_dq_peak"][kr].astype(np.uint64)&1)!=0)
    out_peak=((z["r_dq_peak"][kr].astype(np.uint64)&128)!=0); per_peak=((z["r_dq_peak"][kr].astype(np.uint64)&32)!=0)
    rows.append(dict(file=os.path.basename(f),prog=str(z["prog"]),exp=str(z["exp"]),date=str(z["date"]),det=d,filt=str(z["filt"]),exptime=float(z["exptime"]),
      area_pix=area,n_real_clean=int(kr.sum()),n_inv_clean=int(ki.sum()),n_real_raw=int(z["n_real"]),n_inv_raw=int(z["n_inv"]),
      jump_any=int(jump_any.sum()),jump_peak=int(jump_peak.sum()),dnu_peak=int(dnu_peak.sum()),outlier_peak=int(out_peak.sum()),persist_peak=int(per_peak.sum()),
      sig_bins=";".join(str(int(((z["r_sigN"][kr]>=lo)&(z["r_sigN"][kr]<hi)).sum())) for lo,hi in [(12,20),(20,40),(40,100),(100,1e18)]),
      inv_sig_bins=";".join(str(int(((z["i_sigN"][ki]>=lo)&(z["i_sigN"][ki]<hi)).sum())) for lo,hi in [(12,20),(20,40),(40,100),(100,1e18)]),
      npix_dist=";".join(str(int((z["r_npix"][kr]==k).sum())) for k in [1,2,3,4,5,6]),
      fetch_mode=str(z["mode"]) if "mode" in z else "full"))
df=pd.DataFrame(rows); df.to_csv("work/muse_kepcosmic/per_detexp.csv",index=False)
print(df.to_string())
def rate(g,label):
    N=int(g.n_real_clean.sum()); I=int(g.n_inv_clean.sum()); A=float((g.area_pix*g.exptime).sum()); net=N-I; err=np.sqrt(N+I)
    print(f"{label}: detexp={len(g)} N={N} Inv={I} net={net} net_per1e6pixs={net/A*1e6:.4f} +- {err/A*1e6:.4f} raw_per1e6={N/A*1e6:.4f}")
    return net/A*1e6, err/A*1e6
rate(df,"ALL 1087 F146")
print("per date:")
dates=sorted(df.date.unique())
rates={}
for dt,g in df.groupby("date"): rates[dt]=rate(g,f"date {dt}")
if len(dates)==2:
    (r1,e1),(r2,e2)=rates[dates[0]],rates[dates[1]]
    diff=abs(r1-r2)/np.sqrt(e1**2+e2**2)
    print(f"date difference sigma={diff:.2f} (>3 => do not pool headline per RULES)")
print("per detector:")
for d,g in df.groupby("det"):
    N=int(g.n_real_clean.sum()); I=int(g.n_inv_clean.sum()); A=float((g.area_pix*g.exptime).sum())
    print(f" det{d:02d} n={len(g)} N={N} I={I} net={N-I} rate1e6={(N-I)/A*1e6:.3f} +- {np.sqrt(N+I)/A*1e6:.3f} jump_any={g.jump_any.sum()/max(N,1):.3f}")
print("per exposure:")
for (exp),g in df.groupby(["exp"]):
    N=int(g.n_real_clean.sum()); I=int(g.n_inv_clean.sum()); A=float((g.area_pix*g.exptime).sum())
    print(f" {exp} ndets={len(g)} N={N} I={I} rate1e6={(N-I)/A*1e6:.3f} +- {np.sqrt(N+I)/A*1e6:.3f}")
print("DQ recovery overall jump_any",int(df.jump_any.sum()),"/",int(df.n_real_clean.sum()),"=",float(df.jump_any.sum()/max(df.n_real_clean.sum(),1)),"jump_peak",float(df.jump_peak.sum()/max(df.n_real_clean.sum(),1)),"dnu_peak",float(df.dnu_peak.sum()/max(df.n_real_clean.sum(),1)))
# paired-by-detector date constancy (real kept, binomial)
if len(dates)==2:
    g1=df[df.date==dates[0]].groupby("det").n_real_clean.sum(); g2=df[df.date==dates[1]].groupby("det").n_real_clean.sum()
    from scipy.stats import binomtest
    p=binomtest(int(g1.sum()),int(g1.sum()+g2.sum()),0.5).pvalue
    print(f"paired date constancy real kept: {int(g1.sum())} vs {int(g2.sum())} binomial p={p:.4f}")
    g1i=df[df.date==dates[0]].groupby("det").n_inv_clean.sum(); g2i=df[df.date==dates[1]].groupby("det").n_inv_clean.sum()
    pi=binomtest(int(g1i.sum()),int(g1i.sum()+g2i.sum()),0.5).pvalue
    print(f"paired date constancy inv kept: {int(g1i.sum())} vs {int(g2i.sum())} binomial p={pi:.4f}")
# sig bins net
for col in ["sig_bins","inv_sig_bins"]: print(col, df[col].apply(lambda s: np.array([int(x) for x in s.split(";")])).sum(axis=0))
