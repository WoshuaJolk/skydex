from pathlib import Path
import os
import numpy as np
import pandas as pd
import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image, ImageDraw, ImageFont
from matplotlib.font_manager import findfont, FontProperties

root = Path(__file__).resolve().parent
os.chdir(root)
dest = root.parents[1] / "assets" / root.name
dest.mkdir(parents=True, exist_ok=True)
bg, fg, mint, amber, muted, line = (
    "#071524",
    "#eef6ff",
    "#63edcf",
    "#ffb572",
    "#a3bed8",
    "#253e56",
)
plt.rcParams.update(
    {
        "figure.facecolor": bg,
        "axes.facecolor": bg,
        "text.color": fg,
        "axes.labelcolor": fg,
        "axes.edgecolor": line,
        "xtick.color": muted,
        "ytick.color": muted,
        "font.size": 15,
        "axes.spines.top": False,
        "axes.spines.right": False,
    }
)


def canvas(fig):
    fig.canvas.draw()
    p = Image.fromarray(np.asarray(fig.canvas.buffer_rgba())).convert("RGB")
    plt.close(fig)
    return p


def save(frames, name="main", delay=1700):
    path = dest / (name + ".webp")
    for scale in [1, 0.90, 0.80, 0.72, 0.65]:
        f = [
            v.resize(
                (round(v.width * scale), round(v.height * scale)),
                Image.Resampling.LANCZOS,
            )
            for v in frames
        ]
        for q in (89, 76, 63, 50):
            f[0].save(
                path,
                format="WEBP",
                save_all=len(f) > 1,
                append_images=f[1:],
                duration=delay,
                loop=0,
                quality=q,
                method=5,
            )
            if path.stat().st_size < 150 * 1024:
                print(path.name, path.stat().st_size, f[0].size)
                return
    raise ValueError("asset too large")


def font(size, bold=False):
    return ImageFont.truetype(
        findfont(
            FontProperties(family="DejaVu Sans", weight="bold" if bold else "normal")
        ),
        size,
    )
