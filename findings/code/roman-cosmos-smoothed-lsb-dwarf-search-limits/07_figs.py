import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
OUT = "work/muse_cosmodwarf"
os.makedirs(f"{OUT}/figs", exist_ok=True)
counts = pd.read_csv(f"{OUT}/results/counts.csv", dtype={"prog": str})
ded = counts[counts.kernel == "dedup"]
fig, ax = plt.subplots(figsize=(7, 4.5)); ax.set_yscale("log")
for mode, col in (("real", "k"), ("rot180", "b"), ("invert", "r")):
    d = ded[ded["mode"] == mode].groupby("thresh")["n"].sum()
    assert len(d) > 0 and (d.values > 0).all(), (mode, "empty counts series")
    print("PLOT", mode, "x=", list(d.index), "y=", list(d.values), flush=True)
    ax.plot(d.index, d.values, "o-", label=mode, color=col)
ax.set_title("1049 COSMOS deduped peaks (real vs rot180 vs inverted)")
ax.set_xlabel("S/N threshold"); ax.set_ylabel("count"); ax.legend(); ax.grid(alpha=0.3, which="both")
fig.tight_layout(); fig.savefig(f"{OUT}/figs/counts_real_vs_control.png", dpi=130); plt.close(fig)
try:
    inj = pd.read_csv(f"{OUT}/results/injections.csv")
    piv = inj.pivot_table(index="Re", columns="mu_e", values="rec5", aggfunc="mean")
    fig, ax = plt.subplots(figsize=(7, 4))
    im = ax.imshow((1 - piv.values) * 100, vmin=0, vmax=100, cmap="viridis_r")
    for i in range(piv.shape[0]):
        for j in range(piv.shape[1]):
            ax.text(j, i, f"{piv.values[i, j]:.2f}", ha="center", va="center", color="w", fontsize=11)
    ax.set_xticks(range(len(piv.columns)), piv.columns); ax.set_xlabel("mu_e F158 mag/arcsec2")
    ax.set_yticks(range(len(piv.index)), piv.index); ax.set_ylabel("Re arcsec")
    ax.set_title("COSMOS injection recovery at S/N>=5 (own grid, 10/config)")
    fig.colorbar(im, label="missed %")
    fig.tight_layout(); fig.savefig(f"{OUT}/figs/recovery_grid.png", dpi=130); plt.close(fig)
except Exception as e:
    print("recovery fig skipped:", type(e).__name__, str(e)[:120], flush=True)
print("figs done")
