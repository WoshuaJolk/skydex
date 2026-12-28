from pathlib import Path
import numpy as np, matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.colors as colors

b = Path.cwd()
v = np.load(b / "orbit-compare.npz")
z = v["im"]
g = v["group"]
d = np.load(b / "new-controls.npz")
days = d["days"]
s = d["scores"]
teal = "#62e5cf"
orange = "#ffb468"
line = "#344350"
fg = "#eef4fd"
mut = "#b8c9db"
bg = "#0c1421"
cmap = colors.LinearSegmentedColormap.from_list(
    "c", ["#e59058", "#553740", "#111725", "#235482", "#83cfe2", "#ffffff"]
)
plt.rcParams.update(
    {
        "text.color": fg,
        "font.family": "DejaVu Sans",
        "axes.facecolor": bg,
        "axes.labelcolor": mut,
        "xtick.color": mut,
        "ytick.color": mut,
        "font.size": 11,
        "figure.facecolor": bg,
        "axes.edgecolor": line,
    }
)
f = plt.figure(figsize=(12.6, 8.7))


def label(x, y, t, s=12, c=mut, bold=False):
    f.text(x, y, t, fontsize=s, color=c, weight="bold" if bold else "normal")


label(0.055, 0.938, "S44-01   /   DECam     +     2026", 12, teal, True)
label(0.055, 0.879, "The clearest signal came on June 20", 25, fg, True)
label(
    0.055,
    0.834,
    "Each stack follows the same predicted orbit. The panels show 8″ fields with north up and east left.",
    12,
)
for k, (grp, name) in enumerate(
    [([1], "March 9"), ([3], "April 11"), ([2, 5], "June 19"), ([0, 4], "June 20")]
):
    ax = f.add_axes([0.055 + k * 0.23, 0.474, 0.204, 0.296])
    img = np.nanmean(np.clip(z[np.isin(g, grp)], -4, 4), axis=0)
    ax.imshow(
        img,
        origin="lower",
        vmin=-3.7,
        vmax=3.7,
        cmap=cmap,
        extent=[-4.0625, 4.0625, -4.0625, 4.0625],
    )
    for sign in [-1, 1]:
        ax.plot([sign * 1.25, sign * 1.65], [0, 0], lw=1.6, color=teal)
        ax.plot([0, 0], [sign * 1.25, sign * 1.65], lw=1.6, color=teal)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_title(name, fontsize=13, fontweight="bold", loc="left", pad=9)
    ax.set_title(
        str(np.isin(g, grp).sum()) + " images",
        fontsize=10,
        color=mut,
        loc="right",
        pad=9,
    )
    ax.plot([-3.45, -2.45], [-3.5, -3.5], color=fg, lw=2)
    ax.text(-2.24, -3.56, "1″", fontsize=10, va="center", color=fg)
    print(name, round(img[32, 32], 3))
label(
    0.055,
    0.433,
    "Green marks bracket the forecast. Blue and white show excess light, orange a deficit. Every panel uses the same scale.",
    10,
)
use = np.isfinite(s).all(1).mean(0) >= 0.75
night = np.stack(
    [np.nanmean(np.clip(s[days == dt], -4, 4), axis=0) for dt in sorted(set(days))]
)
use &= np.isfinite(night).all(axis=(0, 1))
S = night.sum(0)[:, use]
for j, (title, clr) in enumerate(
    [
        ("Primary test  /  Central pixel", orange),
        ("Secondary test  /  Matched filter", teal),
    ]
):
    x = S[j, 1:]
    y = S[j, 0]
    q = np.percentile(x, 99 if j == 0 else 95)
    lx = 0.058 + j * 0.47
    ax = f.add_axes([lx, 0.178, 0.407, 0.162])
    ax.hist(x, bins=np.arange(-13, 13, 0.47), color="#6584a0", rwidth=0.94)
    ax.axvline(y, color=clr, lw=2)
    ax.axvline(q, color=fg, lw=1.4, ls="--")
    ax.set_title(title, loc="left", fontweight="bold", pad=11, fontsize=12)
    ax.set_yticks([])
    ax.set_xlim(min(-9, x.min() - 0.2), max(10, x.max() + 0.2))
    ax.tick_params(length=0)
    ax.spines[["left", "right", "top"]].set_visible(False)
    ax.text(
        0.025,
        0.9,
        f"{(x>=y).sum()} of {len(x)} controls\nscored as high",
        transform=ax.transAxes,
        va="top",
        color=mut,
        fontsize=9.5,
    )
    label(lx, 0.107, f"Path score   {y:.2f}", 11, clr, True)
    label(
        lx + 0.174,
        0.107,
        f"Dashed line   {99 if j==0 else 95}th percentile   {q:.2f}",
        10,
        mut,
    )
label(
    0.055,
    0.044,
    "The four-date result misses the primary threshold. Shifted paths share images, so their ranks are descriptive.",
    11,
    fg,
    True,
)
f.savefig("test.webp", dpi=130, pil_kwargs={"quality": 87})
# Chronological June 20 stacks. The images track the prediction and do not
# show the displacement relative to fixed stars.
from PIL import Image
from matplotlib.backends.backend_agg import FigureCanvasAgg
import datetime

frames = []
when = v["mjd"]
ii = np.flatnonzero(np.isin(g, [0, 4]))
ii = ii[np.argsort(when[ii])]


def time_label(t):
    return (datetime.datetime(1858, 11, 17) + datetime.timedelta(days=t)).strftime(
        "%H:%M"
    )


for ids in np.split(ii, 4):
    img = np.nanmean(np.clip(z[ids], -4, 4), axis=0)
    fig = plt.figure(figsize=(5.4, 5.4), dpi=100)
    canvas = FigureCanvasAgg(fig)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.imshow(
        img,
        origin="lower",
        cmap=cmap,
        vmin=-3.7,
        vmax=3.7,
        interpolation="bilinear",
        extent=[-4.0625, 4.0625, -4.0625, 4.0625],
    )
    ax.set_axis_off()
    for sign in [-1, 1]:
        ax.plot([sign * 1.25, sign * 1.65], [0, 0], lw=2.1, color=teal)
        ax.plot([0, 0], [sign * 1.25, sign * 1.65], lw=2.1, color=teal)
    h = f"{time_label(when[ids[0]])}–{time_label(when[ids[-1]])} UTC"
    ax.text(
        -3.78,
        3.55,
        h,
        va="center",
        fontsize=13,
        color=fg,
        weight="bold",
        bbox=dict(fc=bg, alpha=0.8, ec="none", pad=4),
    )
    ax.plot([-3.55, -2.55], [-3.53, -3.53], lw=2, color=fg)
    ax.text(-2.39, -3.55, "1″", color=fg, va="center", fontsize=13, weight="bold")
    canvas.draw()
    frames.append(Image.fromarray(np.array(canvas.buffer_rgba())[:, :, :3]))
    plt.close(fig)
frames[0].save(
    "june20.webp",
    save_all=True,
    append_images=frames[1:],
    loop=0,
    duration=1300,
    quality=88,
    method=6,
)
