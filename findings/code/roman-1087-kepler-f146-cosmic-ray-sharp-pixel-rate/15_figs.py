import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
ID="roman-1087-kepler-f146-cosmic-ray-sharp-pixel-rate"
os.makedirs("work/muse_kepcosmic/figs",exist_ok=True)
os.makedirs(f"skydex/muse_kepcosmic/{ID}",exist_ok=True)
df=pd.read_csv("work/muse_kepcosmic/per_detexp.csv")
# per-detector pooled + per date
rows=[]
for d,g in df.groupby("det"):
    N=int(g.n_real_clean.sum()); I=int(g.n_inv_clean.sum()); A=float((g.area_pix*g.exptime).sum())
    rows.append(dict(det=int(d),n_real=N,n_inv=I,net=N-I,rate_net_per1e6=(N-I)/A*1e6,rate_err=np.sqrt(N+I)/A*1e6,jump_any=int(g.jump_any.sum())))
    for dt,gg in g.groupby("date"):
        N2=int(gg.n_real_clean.sum()); I2=int(gg.n_inv_clean.sum()); A2=float((gg.area_pix*gg.exptime).sum())
        rows.append(dict(det=int(d),date=str(dt),n_real=N2,n_inv=I2,net=N2-I2,rate_net_per1e6=(N2-I2)/A2*1e6,rate_err=np.sqrt(N2+I2)/A2*1e6,jump_any=int(gg.jump_any.sum())))
pd.DataFrame(rows).to_csv("work/muse_kepcosmic/per_detector.csv",index=False)
pooled=pd.DataFrame([r for r in rows if "date" not in r]).sort_values("det")
dates=sorted(df.date.unique())
fig,ax=plt.subplots(figsize=(9,4.2))
colors={dates[0]:"tab:blue",dates[1] if len(dates)>1 else "x":"tab:orange"}
if len(dates)>1:
    for dt in dates:
        g=pd.DataFrame([r for r in rows if r.get("date")==dt]).sort_values("det")
        off=0.18 if dt==dates[0] else -0.18
        ax.errorbar(g.det.values+off,g.rate_net_per1e6.values,yerr=g.rate_err.values,fmt="o",color=colors[dt],ecolor=colors[dt],capsize=2,ms=4,label=f"{dt} net (real-inv)")
else:
    ax.errorbar(pooled.det,pooled.rate_net_per1e6,yerr=pooled.rate_err,fmt="o",capsize=2,ms=4,label="net (real-inv)")
ax.axhline(0,color="k",lw=0.8); ax.set_xlabel("WFI detector"); ax.set_ylabel("net sharp events per 10^6 pixel-s\n(= per cm$^2$ s at nominal 10 um pitch)")
ax.set_title("Kepler 1087 F146 (28.46 s): clean sharp single-pixel excesses by detector")
ax.set_xticks(range(1,19)); ax.legend(); ax.grid(alpha=0.3); fig.tight_layout()
fig.savefig("work/muse_kepcosmic/figs/per_detector.png",dpi=160); plt.close(fig)
fig,axes=plt.subplots(1,max(len(dates),1),figsize=(9,4.2),sharey=True)
if not isinstance(axes,np.ndarray): axes=np.array([axes])
bins=["12-20","20-40","40-100",">100"]
for ax,dt in zip(axes,dates):
    g=df[df.date==dt]; sb=np.zeros(4,int); ib=np.zeros(4,int)
    for s,tt in zip(g.sig_bins,g.inv_sig_bins):
        sb+=np.array([int(x) for x in str(s).split(";")]); ib+=np.array([int(x) for x in str(tt).split(";")])
    x=np.arange(4)
    ax.bar(x-0.2,sb,0.4,label="real clean"); ax.bar(x+0.2,ib,0.4,label="inverted clean")
    ax.set_yscale("log"); ax.set_xticks(x); ax.set_xticklabels(bins); ax.set_title(f"{dt}"); ax.set_xlabel("peak sigN bin"); ax.grid(alpha=0.3,which="both")
axes[0].set_ylabel("kept clusters (36 det-exp per date)"); axes[0].legend()
fig.suptitle("Kept sharp events by peak significance: real vs inverted control")
fig.tight_layout(); fig.savefig("work/muse_kepcosmic/figs/sig_bins.png",dpi=160); plt.close(fig)
for name in ["per_detector","sig_bins"]:
    im=Image.open(f"work/muse_kepcosmic/figs/{name}.png").convert("RGB")
    p=f"skydex/muse_kepcosmic/{ID}/{name}.webp"; im.save(p,"WEBP",quality=82)
    print(name, os.path.getsize(p))
print("FIGS DONE")
