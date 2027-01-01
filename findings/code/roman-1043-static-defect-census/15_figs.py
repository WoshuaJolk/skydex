import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[v] = '1'
import numpy as np, pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image

ID = "roman-1043-static-defect-census"
OUT = f"skydex/muse_1043hotpixels/{ID}"
os.makedirs(OUT, exist_ok=True)
df = pd.read_csv("work/muse_1043hotpixels/per_detector.csv").sort_values("det")
det = df.det.values

def save(fig, name):
    path = f"work/muse_1043hotpixels/{name}.png"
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
ax.bar(det - w, df.n_static, w, label="empirical static (>=7/9 seeds)")
ax.bar(det, df.hot_union, w, label="DQ HOT union (>=1/9)")
ax.bar(det + w, df.warm_union, w, label="DQ WARM union (>=1/9)")
ax.set_yscale("log")
ax.set_xlabel("WFI detector"); ax.set_ylabel("pixels (log scale)")
ax.set_title("Program 1043 main pointing, F158: empirical-static pixels vs DQ HOT/WARM unions, per detector")
ax.set_xticks(det); ax.legend(fontsize=8); ax.grid(axis='y', alpha=0.3)
save(fig, "per_detector")

fig, ax = plt.subplots(figsize=(9.2, 4.2))
w = 0.18
ax.bar(det - 2*w, df.n9, w, label="seed 9/9")
ax.bar(det - w, df.n8, w, label="seed exactly 8/9")
ax.bar(det, df.n7, w, label="seed exactly 7/9")
ax.bar(det + w, df.rtn_candidates, w, label="RTN-like candidates (one epoch only)")
ax.plot(det + 2*w, np.maximum(df.inv_static.values, 0.7), "kx", ms=6, label="inverted static control (>=7/9)")
ax.set_yscale("log")
ax.set_xlabel("WFI detector"); ax.set_ylabel("pixels (log scale)")
ax.set_title("Persistence grades and inverted control, per detector (1043 F158, 9 exposures, 3 epochs)")
ax.set_xticks(det); ax.legend(fontsize=8); ax.grid(axis='y', alpha=0.3)
save(fig, "epoch_stability")
print("FIGS DONE")
