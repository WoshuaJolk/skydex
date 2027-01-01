import os
os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["MKL_NUM_THREADS"]="1"; os.environ["NUMEXPR_NUM_THREADS"]="1"
import numpy as np, csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
OUT="work/muse_edfhotpixels"; SD="skydex/muse_edfhotpixels/roman-edfs-wfi-static-defect-pixel-census"
os.makedirs(SD,exist_ok=True)
def webp(png):
    from PIL import Image; Image.open(png).convert("RGB").save(png.replace(".png",".webp"),lossless=False,quality=85); os.remove(png)
rows=list(csv.DictReader(open(f"{OUT}/per_detector.csv")))
det=np.array([int(r["det"]) for r in rows])
hot=np.array([float(r["frac_hot"]) for r in rows])*1e6
warm=np.array([float(r["frac_warm"]) for r in rows])*1e6
dq=np.array([float(r["dq_frac_hot"])+float(r["dq_frac_warm"]) for r in rows])*1e6
fig,ax=plt.subplots(1,2,figsize=(11,4))
ax[0].bar(det-0.2,hot,width=0.4,label="empirical HOT (med sig>=20)")
ax[0].bar(det+0.2,warm,width=0.4,label="empirical WARM (10-20)")
ax[0].plot(det,dq,"k.",label="DQ static HOT+WARM per 1e6 px")
ax[0].set_xlabel("WFI detector"); ax[0].set_ylabel("pixels per 1e6 detector pixels"); ax[0].set_yscale("log"); ax[0].legend(fontsize=7); ax[0].set_title("Program 1062 (EDFS) static defect fractions by detector")
rec=np.array([float(r["rec_hw"]) for r in rows]); false=np.array([float(r["false_hw"]) for r in rows])
ax[1].scatter(rec,false); ax[1].set_xlabel("DQ HOT/WARM recovery of empirical static"); ax[1].set_ylabel("static DQ HOT/WARM not empirical-static (fraction)"); ax[1].set_title("DQ vs empirical overlap, per detector")
for d,x,y in zip(det,rec,false): ax[1].annotate(str(d),(x,y),fontsize=6)
fig.tight_layout(); fig.savefig(f"{SD}/per_detector.png"); plt.close(fig); webp(f"{SD}/per_detector.png")
sigs=[]
for d in range(1,19):
    z=np.load(f"{OUT}/static_wfi{d:02d}.npz")
    if len(z["medsig"]): sigs.append(z["medsig"])
sigs=np.concatenate(sigs) if sigs else np.array([1.0])
fig,ax=plt.subplots(figsize=(7,4)); ax.hist(np.log10(sigs),bins=40); ax.set_xlabel("log10 median sigN (empirical static pixels)"); ax.set_ylabel("pixels"); ax.set_title("Program 1062 empirical static pixel significance distribution")
fig.tight_layout(); fig.savefig(f"{SD}/sig_dist.png"); plt.close(fig); webp(f"{SD}/sig_dist.png")
comp=list(csv.DictReader(open(f"{OUT}/comparison_published.csv")))
cdet=np.array([int(r["det"]) for r in comp])
c1062=np.array([float(r["edfs_frac_static_per1e6"]) for r in comp])
cpub=np.array([float(r["pub1049_1084_frac_static_per1e6"]) for r in comp])
fig,ax=plt.subplots(figsize=(9,4.2))
ax.bar(cdet-0.2,c1062,width=0.4,label="1062 EDFS this census (F158 306.8 s x6)")
ax.bar(cdet+0.2,cpub,width=0.4,label="published 1049+1084 census (PR1055, F158 294/60 s x6; quoted, not re-measured)",color="0.6")
ax.set_xlabel("WFI detector"); ax.set_ylabel("empirical static pixels per 1e6"); ax.set_yscale("log"); ax.legend(fontsize=8)
ax.set_title("Empirical static >=5/6 rate: 1062 vs published 1049/1084 values")
fig.tight_layout(); fig.savefig(f"{SD}/comparison.png"); plt.close(fig); webp(f"{SD}/comparison.png")
for f in ("per_detector","sig_dist","comparison"):
    p=f"{SD}/{f}.webp"; print(p, os.path.getsize(p), "bytes")
print("figs done",len(sigs))
