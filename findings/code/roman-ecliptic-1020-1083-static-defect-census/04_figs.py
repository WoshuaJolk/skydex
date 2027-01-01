import os
os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["MKL_NUM_THREADS"]="1"; os.environ["NUMEXPR_NUM_THREADS"]="1"
import csv, json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
OUT="work/muse_ecliptichotpixels"; SKY="skydex/muse_ecliptichotpixels/roman-ecliptic-1020-1083-static-defect-census"
os.makedirs(SKY,exist_ok=True)
rows=list(csv.DictReader(open(f"{OUT}/per_detector.csv")))
summ=json.load(open(f"{OUT}/summary.json"))["pooled"]
def save(fig,name):
    fig.tight_layout()
    fig.savefig(f"{OUT}/{name}.png",dpi=110)
    plt.close(fig)
    im=Image.open(f"{OUT}/{name}.png").convert("RGB")
    im.save(f"{SKY}/{name}.webp",quality=82)
    print(name,"png",os.path.getsize(f"{OUT}/{name}.png"),"webp",os.path.getsize(f"{SKY}/{name}.webp"))
# fig1 per detector
fig,axes=plt.subplots(1,2,figsize=(10,4.2),sharey=True)
for ax,prog in zip(axes,("1020","1083")):
    r=[x for x in rows if x["prog"]==prog]
    det=[int(x["det"]) for x in r]; stat=[float(x["static_per1e6"]) for x in r]; dq=[float(x["dq_static_hw_per1e6"]) for x in r]
    ax.bar(det,stat,width=0.7,label="empirical static >=5/6")
    ax.scatter(det,dq,color="black",s=22,label="DQ static HOT|WARM >=5/6")
    ax.set_yscale("log"); ax.set_xlabel("WFI detector"); ax.set_title(f"Program {prog}")
    ax.legend(fontsize=7,loc="upper left"); ax.set_xticks(range(1,19,2))
axes[0].set_ylabel("pixels per 1e6 valid pixels (log)")
fig.suptitle("Ecliptic static-defect census: empirical-static vs DQ-static pixels per detector")
save(fig,"fig_perdetector")
# fig2 pooled classes
fig,ax=plt.subplots(figsize=(8,4.2))
labels=[]; vals1020=[]; vals1083=[]
for key,lab in (("n_static","static >=5/6"),("n_ge6","in 6/6"),("n_ge4","sensitivity >=4/6"),("n_rtn","RTN-like cand."),("n_inv","inverted static")):
    labels.append(lab); vals1020.append(summ["1020"][key]); vals1083.append(summ["1083"][key])
x=np.arange(len(labels)); wdt=0.35
ax.bar(x-wdt/2,vals1020,width=wdt,label="1020 (F062 306 s)")
ax.bar(x+wdt/2,vals1083,width=wdt,label="1083 (triples 294 s)")
ax.set_yscale("log"); ax.set_xticks(x); ax.set_xticklabels(labels,rotation=15,ha="right")
ax.set_ylabel("pixels, pooled over 18 detectors (log)"); ax.legend()
ax.set_title("Ecliptic empirical-static classes, sensitivity and controls")
for xi,v in zip(x-wdt/2,vals1020): ax.text(xi,v*1.15,f"{int(v)}",ha="center",fontsize=8)
for xi,v in zip(x+wdt/2,vals1083): ax.text(xi,v*1.15,f"{int(v)}",ha="center",fontsize=8)
save(fig,"fig_classes")
print("FIGS DONE")
