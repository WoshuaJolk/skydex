import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[v] = '1'
import numpy as np, pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image

ID = "roman-1055-m13-static-defect-census"
OUT = f"skydex/muse_m13hotpixels/{ID}"
os.makedirs(OUT, exist_ok=True)
df = pd.read_csv("work/muse_m13hotpixels/per_detector.csv").sort_values("det")
det = df.det.values

def save(fig, name):
    path = f"work/muse_m13hotpixels/{name}.png"
    fig.savefig(path, dpi=170, bbox_inches='tight')
    plt.close(fig)
    im = Image.open(path).convert("RGB")
    if im.width > 1100:
        im = im.resize((1100, int(im.height * 1100 / im.width)))
    webp = f"{OUT}/{name}.webp"
    im.save(webp, "WEBP", quality=82)
    print(webp, os.path.getsize(webp), "bytes")

fig, ax = plt.subplots(figsize=(9.2, 4.2))
w = 0.27
ax.bar(det - w, df.n_tierX, w, label="Tier X empirical-static (k0>=3 and k1>=3)")
ax.bar(det, df.hot_union12, w, label="DQ HOT union (>=1/12)")
ax.bar(det + w, df.warm_union12, w, label="DQ WARM union (>=1/12)")
ax.set_yscale("log")
ax.set_xlabel("WFI detector"); ax.set_ylabel("pixels (log scale)")
ax.set_title("Program 1055 M13 F146: Tier-X empirical-static pixels vs DQ HOT/WARM unions")
ax.set_xticks(det); ax.legend(fontsize=8); ax.grid(axis='y', alpha=0.3)
save(fig, "per_detector")

fig, ax = plt.subplots(figsize=(9.2, 4.2))
w = 0.18
ax.bar(det - 2*w, df.n_tierX, w, label="Tier X (k0>=3,k1>=3)")
ax.bar(det - w, df.n_tierX5, w, label="Tier X5 (k0>=5,k1>=5)")
ax.bar(det, df.n_full, w, label="FULL (6/6 in both dates)")
ax.bar(det + w, df.n_rtn_pattern, w, label="RTN-pattern candidates (single-date only)")
ax.bar(det + 2*w, df.n_inv_tierX, w, label="inverted Tier-X control")
ax.set_yscale("log")
ax.set_xlabel("WFI detector"); ax.set_ylabel("pixels (log scale)")
ax.set_title("1055 M13 F146: tier grades, RTN-pattern candidates and inverted control")
ax.set_xticks(det); ax.legend(fontsize=7.5); ax.grid(axis='y', alpha=0.3)
save(fig, "tiers_stability")
print("FIGS DONE")
