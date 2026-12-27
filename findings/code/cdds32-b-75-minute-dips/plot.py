"""Compare the shape at P and 2P. A separate phase origin is used in each band."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def draw(gaia, z, f):
    here = Path(__file__).resolve().parent
    fig, axes = plt.subplots(3, 2, figsize=(11, 7.6), sharex=True, sharey="row")
    fig.subplots_adjust(left=.105, right=.975, top=.84, bottom=.14, hspace=.22, wspace=.08)
    fig.text(.105, .936, "CDDS32-B   /   A recurring dip in three bands",
             size=19, color="#132d45", weight="bold")
    bands = [("Gaia G", *gaia)]
    for b in ("zg", "zr"):
        a = z[z["filtercode"] == b]
        bands.append(("ZTF " + b[1], a["hjd"] - 2455197.5, a["mag"]))
    for j, (name, t, y) in enumerate(bands):
        colour = ["#31577e", "#007b72", "#b34a24"][j]
        phase = t * f % 1
        centre = np.angle(np.exp(2j*np.pi*phase[y > np.percentile(y, 90)]).mean()) / (2*np.pi)
        for k, ax in enumerate(axes[j]):
            p = ((t*f - centre) / (k+1) + .25) % 1
            ax.scatter(p, y, color=colour, alpha=.43, s=16, linewidths=0)
            bins = (p*32).astype(int)
            med = np.array([[np.median(v[bins == b]) for v in (p, y)] for b in np.unique(bins)])
            ax.plot(*med.T, color="#142b43", lw=1.55)
            ax.set_xlim(0, 1)
            ax.grid(alpha=.15)
            ax.spines[["top", "right"]].set_visible(False)
            if k == 0:
                ax.invert_yaxis()
                ax.set_ylabel(name + " (mag)")
                print(name, "dip minus baseline (mag)",
                      np.median(y[abs(p-.25)<.06]) - np.median(y[abs(p-.25)>.2]))
            else:
                print(name, "alternate minima (N, mag)",
                      [(sum(abs(p-x)<.033), np.median(y[abs(p-x)<.033])) for x in (.25,.75)])
            if j == 0:
                ax.set_title(["P    75.014 min", "2P    150.029 min"][k], loc="left", weight="bold")
            if j == 2:
                ax.set_xlabel("Phase")
            ax.text(.98, .08, f"{name}   /   {len(y)} points", ha="right",
                    transform=ax.transAxes, color=colour, weight="bold",
                    bbox=dict(facecolor="white", edgecolor="none", alpha=.86))
    fig.text(.105, .025, "Lines join bin medians. Each band has its own phase origin. Both columns use the same measurements.", size=10)
    path = here.parents[1] / "assets" / here.name / "folds.webp"
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=152, format="webp", pil_kwargs={"quality": 88})
    plt.close(fig)
