import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[v] = "1"
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

ID = "roman-1061-static-defect-census"
OUT = "skydex/muse_1061hotpixels/" + ID
os.makedirs(OUT, exist_ok=True)
df = pd.read_csv("work/muse_1061hotpixels/per_cell.csv")
FILTS = ["F213", "F062", "F106", "F158", "F146"]
assert set(df.filt) == set(FILTS) and len(df) == 90

def save(fig, name):
    path = "work/muse_1061hotpixels/%s.png" % name
    fig.savefig(path, dpi=170, bbox_inches="tight")
    plt.close(fig)
    im = Image.open(path).convert("RGB")
    if im.width > 1100:
        im = im.resize((1100, int(im.height * 1100 / im.width)))
    webp = "%s/%s.webp" % (OUT, name)
    im.save(webp, "WEBP", quality=82)
    print(webp, os.path.getsize(webp), "bytes")

# Fig1: empirical-static per (filter, detector), grouped bars log scale
fig, ax = plt.subplots(figsize=(10.0, 4.4))
det = np.arange(1, 19); w = 0.15
for i, filt in enumerate(FILTS):
    sub = df[df.filt == filt].sort_values("det")
    ax.bar(det + (i - 2) * w, sub.n_static.values, w, label=filt + " empirical-static (>=3/4, distinct pointings)")
ax.set_yscale("log")
ax.set_xlabel("WFI detector"); ax.set_ylabel("empirical-static pixels (log scale)")
ax.set_title("Program 1061: empirical-static pixels per filter and detector (4 distinct pointings per filter)")
ax.set_xticks(det); ax.legend(fontsize=8, ncol=2); ax.grid(axis="y", alpha=0.3)
save(fig, "per_filter_detector")

# Fig2: persistence grades per filter (totals over detectors)
fig, ax = plt.subplots(figsize=(9.2, 4.2))
tot = df.groupby("filt").sum(numeric_only=True).reindex(FILTS)
x = np.arange(len(FILTS)); w = 0.25
ax.bar(x - w, tot.n4.values, w, label="seed 4/4 exposures of the filter")
ax.bar(x, tot.n3.values, w, label="seed exactly 3/4")
ax.bar(x + w, tot.inv_static.values, w, label="inverted-static control (>=3/4)")
ax.set_yscale("log")
ax.set_xticks(x); ax.set_xticklabels(FILTS)
ax.set_ylabel("pixels summed over 18 detectors (log scale)")
ax.set_title("Program 1061 persistence grades by filter, with inverted control")
ax.legend(fontsize=8); ax.grid(axis="y", alpha=0.3)
save(fig, "stability_by_filter")
print("FIGS DONE")
