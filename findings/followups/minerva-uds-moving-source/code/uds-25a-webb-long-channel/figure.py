"""Display measured fluxes and the empirical best-filter control distribution."""

from scores import root, pd, np, norm
import matplotlib.pyplot as plt
from PIL import Image
from io import BytesIO
import sys

bg = "#0b1422"
fg = "#f2f4fa"
low = "#a9bcd2"
cyan = "#6bdbd3"
gold = "#ffbf74"
plt.rcParams.update(
    {
        "font.size": 12,
        "font.family": "DejaVu Sans",
        "axes.labelcolor": low,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "xtick.color": low,
        "ytick.color": low,
        "axes.edgecolor": "#43536a",
        "axes.facecolor": bg,
        "figure.facecolor": bg,
        "text.color": fg,
    }
)
fig = plt.figure(figsize=(11.8, 6.3))
fig.text(
    0.062,
    0.92,
    "UDS-25A   /   Testing the motion in a second detector channel",
    fontsize=20,
    weight="bold",
)
fig.text(
    0.062,
    0.86,
    "JWST  ·  NIRCam long channel      /      25–26 July 2025      /      24 simultaneous exposures",
    fontsize=13,
    color=low,
)
a, b = [fig.add_axes([x, 0.21, 0.367, 0.46]) for x in (0.093, 0.589)]
for ax, title in [
    (a, "Flux along the predicted path"),
    (b, "How often does a shifted path score as high?"),
]:
    ax.set_title(title, pad=22, fontsize=13, loc="left", weight="bold")
    ax.set_axisbelow(True)
    ax.grid(axis="y", alpha=0.22, color=low)
d = pd.read_csv(root / "flux.csv")
x = np.arange(4)
a.axhline(0, color=low, ls="--", lw=1)
for j, r in d.iterrows():
    color = gold if j == 0 else cyan
    a.errorbar(j, r.nJy, yerr=r.error, color=color, fmt="o", ms=8, capsize=5, lw=2)
    a.text(
        j,
        r.nJy + r.error + 5,
        f"{r.nJy:.0f} ± {r.error:.0f}".replace("-", "−"),
        ha="center",
        color=color,
        fontsize=11,
    )
a.set(
    xlim=(-0.5, 3.5),
    ylim=(-26, 78),
    ylabel="Flux density (nJy)",
    xlabel="Filter wavelength (μm)",
    xticks=x,
    xticklabels=["2.5", "3.0", "3.6", "4.6"],
)
for mode, co, label, dy in [
    ("forward", gold, "Forward", -0.16),
    ("difference", cyan, "Forward minus reverse", 0.10),
]:
    j = pd.read_csv(root / (mode + ".csv"))
    v = norm(j.iloc[:, 2:].to_numpy().T.reshape(4, 2, -1))
    z = norm(v.sum(1)).max(0)
    t = np.sort(z[1:][np.isfinite(z[1:])])
    y = np.arange(len(t), 0, -1) / len(t) * 100
    b.step(t, y, where="pre", c=co, lw=2, label=label)
    count = (t >= z[0]).sum()
    pct = count * 100 / len(t)
    b.plot(z[0], pct, "o", ms=8, c=co)
    b.text(
        z[0] - 0.19,
        pct * 0.58,
        f"{count:,} / {len(t):,}",
        ha="right",
        color=co,
        fontsize=11,
        weight="bold",
    )
b.set(
    xlim=(0, 5.75),
    ylim=(0.021, 125),
    yscale="log",
    xlabel="Highest score across four filters",
    ylabel="Shifted paths at or above score (%)",
)
b.set_yticks([0.1, 1, 10, 100], ["0.1", "1", "10", "100"])
b.legend(frameon=False, fontsize=10, loc="upper right", handlelength=1.4)
fig.text(
    0.062,
    0.046,
    "Dots on the right mark UDS-25A. Shifted paths overlap, so the fractions are descriptive ranks.",
    fontsize=12,
    color=low,
)
a = BytesIO()
fig.savefig(a, format="png", dpi=135)
out = Path(sys.argv[1]) if len(sys.argv) > 1 else root
im = Image.open(a).convert("RGB")
im.save(out / "tests.webp", method=6, quality=89)
im.resize((895, 478)).save(root / "tests.png")
