import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[v] = '1'
import numpy as np, pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image

ID = "roman-1087-kepler-static-defect-census"
OUT = f"skydex/muse_kephotpix/{ID}"
os.makedirs(OUT, exist_ok=True)
df = pd.read_csv("work/muse_kephotpix/per_detector.csv").sort_values("det")
det = df.det.values

def save(fig, name):
    path = f"work/muse_kephotpix/{name}.png"
    fig.savefig(path, dpi=170, bbox_inches='tight')
    plt.close(fig)
    im = Image.open(path).convert("RGB")
    if im.width > 1100:
        im = im.resize((1100, int(im.height * 1100 / im.width)))
    webp = f"{OUT}/{name}.webp"
    im.save(webp, "WEBP", quality=82)
    print(webp, os.path.getsize(webp), "bytes")

# Fig1: empirical-static vs DQ unions per detector (log counts)
fig, ax = plt.subplots(figsize=(9.2, 4.2))
w = 0.27
ax.bar(det - w, df.n_static, w, label="empirical static (>=3/4 seeds)")
ax.bar(det, df.hot_union, w, label="DQ HOT union (>=1/4)")
ax.bar(det + w, df.warm_union, w, label="DQ WARM union (>=1/4)")
ax.set_yscale("log")
ax.set_xlabel("WFI detector"); ax.set_ylabel("pixels (log scale)")
ax.set_title("Program 1087 F146: empirical-static pixels vs DQ HOT/WARM unions, per detector")
ax.set_xticks(det); ax.legend(fontsize=8); ax.grid(axis='y', alpha=0.3)
save(fig, "per_detector")

# Fig2: epoch stability / persistence grades per detector (grouped bars; log axis)
fig, ax = plt.subplots(figsize=(9.2, 4.2))
ax.bar(det - w, df.n4, w, label="seed 4/4")
ax.bar(det, df.n3, w, label="seed exactly 3/4")
ax.bar(det + w, df.rtn_candidates, w, label="RTN-like candidates (2/0 epoch pattern)")
ax.plot(det, np.maximum(df.inv_static.values, 0.7), "kx", ms=6, label="inverted static control (>=3/4)")
ax.set_yscale("log")
ax.set_xlabel("WFI detector"); ax.set_ylabel("pixels (log scale)")
ax.set_title("Persistence grades and inverted control, per detector (1087 F146, 4 exposures)")
ax.set_xticks(det); ax.legend(fontsize=8); ax.grid(axis='y', alpha=0.3)
save(fig, "epoch_stability")
print("FIGS DONE")
