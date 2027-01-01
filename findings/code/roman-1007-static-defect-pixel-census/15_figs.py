import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[v] = '1'
import numpy as np, pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image

ID = "roman-1007-static-defect-pixel-census"
OUT = f"skydex/muse_1007hotpixels/{ID}"
os.makedirs(OUT, exist_ok=True)
df = pd.read_csv("work/muse_1007hotpixels/per_detector.csv").sort_values("det")
det = df.det.values
cell = pd.read_csv("work/muse_1007hotpixels/per_cell.csv")

def save(fig, name):
    path = f"work/muse_1007hotpixels/{name}.png"
    fig.savefig(path, dpi=170, bbox_inches='tight')
    plt.close(fig)
    im = Image.open(path).convert("RGB")
    if im.width > 1100:
        im = im.resize((1100, int(im.height * 1100 / im.width)))
    webp = f"{OUT}/{name}.webp"
    im.save(webp, "WEBP", quality=82)
    print(webp, os.path.getsize(webp), "bytes")

# Fig1: per-detector cell-instance static vs unique static vs inverted control
fig, ax = plt.subplots(figsize=(9.2, 4.2))
w = 0.27
ax.bar(det - w, df.n_static_instances, w, label="cell-instance empirical-static (sum over 4 cells)")
ax.bar(det, df.unique_static, w, label="unique detector pixels static in >=1 cell")
ax.plot(det, np.maximum(df.inv_static.values, 0.7), "kx", ms=6, label="inverted-static control (cell instances)")
ax.set_yscale("log")
ax.set_xlabel("WFI detector"); ax.set_ylabel("pixels (log scale)")
ax.set_title("Program 1007: empirical-static pixels per detector (72 cells, >=3/4 repeats)")
ax.set_xticks(det); ax.legend(fontsize=8); ax.grid(axis='y', alpha=0.3)
save(fig, "per_detector")

# Fig2: per (pointing, filter) group: stable4 / stable3 / half-pattern / inverted
fig, ax = plt.subplots(figsize=(9.2, 4.2))
g = cell.groupby(["pointing", "filt"]).sum(numeric_only=True).reset_index()
labels = [f"p{int(r.pointing):02d} {r.filt}" for r in g.itertuples()]
x = np.arange(len(g))
ax.bar(x - 1.5 * w, g.n4, w, label="seed 4/4 (cell instances)")
ax.bar(x - 0.5 * w, g.n3, w, label="seed exactly 3/4")
ax.bar(x + 0.5 * w, g.halfpattern_candidates, w, label="half-pattern candidates only (k=2, repeats 12 or 34)")
ax.bar(x + 1.5 * w, g.inv_static, w, label="inverted-static control")
ax.set_yscale("log")
ax.set_xticks(x); ax.set_xticklabels(labels)
ax.set_ylabel("pixels (log scale)")
ax.set_title("Persistence grades by (pointing, filter) group, program 1007")
ax.legend(fontsize=8); ax.grid(axis='y', alpha=0.3)
save(fig, "per_group")
print("FIGS DONE")
