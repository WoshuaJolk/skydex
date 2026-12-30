import numpy as np, pandas as pd, sys
from pathlib import Path
from scipy.ndimage import gaussian_filter
from matplotlib.colors import LinearSegmentedColormap
from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).resolve().parent


def color(arr):
    cm = LinearSegmentedColormap.from_list(
        "night",
        [
            "#142740",
            "#070c1c",
            "#162134",
            "#304965",
            "#6699ae",
            "#a3d4dc",
            "#fffdea",
            "#ffcd86",
        ],
    )
    return Image.fromarray(
        (cm(np.clip((arr + 3) / 8, 0, 1))[:, :, :3] * 255).astype("uint8")
    )


def process(frames):
    imgs = []
    for a in frames:
        z = gaussian_filter(np.nan_to_num(a), 0.99) / np.maximum(
            0.5, gaussian_filter(np.isfinite(a).astype(float), 0.99)
        )
        z -= np.median(z)
        imgs.append(z / (1.4826 * np.median(abs(z))))
    return np.stack(imgs)


def text(d, pos, t, size, co="#eff4fc", anchor="lm"):
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    d.text(
        pos, t, font=f, fill=co, anchor=anchor, stroke_width=1, stroke_fill="#0a1021"
    )


if __name__ == "__main__":
    x, y = [np.load(root / f"scene{i}.npz") for i in (0, 1)]
    a, b = process(x["im"]), process(y["im"])
    stack = (a + b) / np.sqrt(2)
    frames = []
    for i, z in enumerate(stack):
        im = color(z[::-1, ::-1]).resize((660, 660), Image.Resampling.BICUBIC)
        d = ImageDraw.Draw(im)
        p = np.array(
            [np.unravel_index(np.argmax(w["model"][i]), (77, 77)) for w in (x, y)]
        ).mean(0)
        tx, ty = (76.5 - p[::-1]) * 660 / 77
        for s in [1, -1]:
            d.line((tx + 33 * s, ty, tx + 52 * s, ty), fill="#ffc474", width=3)
        text(d, (22, 31), "Webb   /   F250M", 21)
        text(d, (638, 31), ["1   /   3", "2   /   3", "3   /   3"][i], 21, anchor="rm")
        d.line((22, 611, 158, 611), fill="#e0edf6", width=2)
        text(d, (90, 634), "0.5″", 17, anchor="mm")
        frames.append(im)
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else root
    frames[0].save(
        out / "long.webp",
        save_all=True,
        append_images=frames[1:],
        quality=77,
        method=6,
        loop=0,
        duration=[780, 780, 1050],
    )
    preview = Image.new("RGB", (1110, 370))
    for i, im in enumerate(frames):
        preview.paste(im.resize((370, 370)), (370 * i, 0))
    preview.save(root / "check.png")
