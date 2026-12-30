"""Draw the orbit comparison after running check.py."""
import io
from PIL import Image
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from check import HERE, adaptive, np

fig, axes = plt.subplots(2, 1, figsize=(9.2, 7.3))
fig.subplots_adjust(hspace=.64, top=.865, bottom=.10, left=.115, right=.96)
for i, ax in enumerate(axes):
    times = np.linspace(*[(11,26), (65,99)][i], 550)
    for factor, c, ls in [(.8, "#2169a2", "--"), (1.2, "#bb5128", ":"), (1., "#10394a", "-")]:
        x = adaptive(i, factor, times=times)
        m, t = adaptive(i, factor)
        ax.plot(times, x, ls, color=c, lw=2.5, label=f"{factor:.1f} × disk mass")
        ax.scatter([t], [m], color=c, s=44, edgecolors="white", lw=.9, zorder=4)
        if i or factor==1:
            ax.annotate(f"{m:.0f} pc", (t,m), xytext=(0, -21 if i else -25),
                        textcoords="offset points", ha="center", color=c, weight="bold", fontsize=11)
    ax.set_title(["48.68 min variable   /   Distance to Galactic Centre",
                  "5.91 min variable   /   Distance to M4"][i], loc="left", size=13, weight="bold")
    ax.set_ylabel("Separation (pc)", size=11)
    ax.set_xlabel("Lookback time (million years)", size=11)
    ax.set_xlim(times[[0,-1]])
    ax.set_ylim([675,3600] if not i else [-330,1660])
    if i == 0:
        ax.set_yticks([1000,1500,2000,2500,3000,3500])
    if i:
        ax.set_yticks([0,500,1000,1500])
    ax.grid(axis="y", color="#dfe7e9", lw=.7)
    ax.spines[["right","top"]].set_visible(False)
a,b=axes[0].get_legend_handles_labels()
fig.legend([a[k] for k in [0,2,1]], [b[k] for k in [0,2,1]],ncol=3,loc="upper center",
           frameon=False,fontsize=11)
buf=io.BytesIO()
fig.savefig(buf,format="png",dpi=155)
Image.open(buf).convert("RGB").save(HERE.parents[1]/"assets"/HERE.name/"orbits.webp",quality=94)
