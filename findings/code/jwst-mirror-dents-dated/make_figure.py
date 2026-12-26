"""Draws the figure from the attached tables. Run: uv run --with numpy,matplotlib,pillow python make_figure.py"""
import io
from datetime import datetime, timedelta
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from PIL import Image
from check import read, seconds, search, guide, terms

INK, SOFT, BLUE, RED = "#191919", "#666666", "#257de0", "#dc3c3d"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "text.color": INK, "axes.labelcolor": SOFT, "axes.edgecolor": "#cccccc",
                     "xtick.color": SOFT, "ytick.color": SOFT, "axes.spines.top": False, "axes.spines.right": False})
div = LinearSegmentedColormap.from_list("d", [BLUE, "#efefef", RED]); div.set_bad("#ffffff")
fig, ax = plt.subplots(2, 3, figsize=(12, 7), gridspec_kw=dict(width_ratios=[1, 1.25, 1], hspace=0.5, wspace=0.32, left=0.07, right=0.96, top=0.9, bottom=0.08))
for a, (ev, seg, day, vis) in zip(ax, (("b3", "B3", "25 August 2025", "HD 20329 visit"), ("c6", "C6", "2 August 2026", "TOI-771 visit"))):
    _, r = read(f"flash_{ev}.csv"); v = np.array([float(x[1]) for x in r]); k = int(np.argmax(v)); zero = datetime.fromisoformat(r[k][0])
    t = np.array([seconds(x[0], zero) for x in r]); g = (t > -1) & (t < 2)
    a[0].step(t[g], v[g] / 1000, where="mid", color=BLUE, lw=2)
    a[0].set(xlabel="seconds from the flash", ylabel="thousand counts per second", ylim=(-0.04 * v.max() / 1000, 1.12 * v.max() / 1000))
    a[0].set_title(f"{day}, {(zero + timedelta(seconds=0.05)).isoformat()[11:21]} UTC\nextra light in every guider pixel", loc="left", fontsize=10.5)
    tt, s, x, y = guide(ev); amp = search(s, terms(x, y, np.median(x), np.median(y)), 20)[2]; m = np.array([seconds(z, zero) for z in tt]) / 60
    a[1].axvline(0, color=RED, lw=1); a[1].plot(m, amp, ".", ms=3.5, color=BLUE, alpha=0.7, mew=0)
    a[1].set(xlabel="minutes from the flash", ylabel="0 = before, 1 = after", xlim=(-10, 10), ylim=(-0.5, 1.6), xticks=[-10, -5, 0, 5, 10], yticks=[0, 0.5, 1]); a[1].text(0.3, 1.5, "flash", color=INK, fontsize=9, va="center")
    a[1].set_title(f"{vis}\nshape of the guide star's image", loc="left", fontsize=10.5)
    d = np.loadtxt(f"map_{seg}.csv", delimiter=",")
    im = a[2].imshow(d, cmap=div, vmin=-150, vmax=150, interpolation="nearest", origin="lower"); a[2].axis("off"); a[2].set_title(f"mirror after minus before\nnew dent on segment {seg}", loc="left", fontsize=10.5)
    c = fig.colorbar(im, ax=a[2], shrink=0.8, pad=0.02, extend="both"); c.outline.set_visible(False); c.set_label("nanometres", color=SOFT)
b = io.BytesIO(); fig.savefig(b, dpi=130, facecolor="white"); Image.open(b).convert("RGB").save("figure.webp", quality=85)
