"""Same sky, different dates. No synthetic source or interpolation between dates."""

from pathlib import Path
import numpy as np
import pandas as pd
from scipy.ndimage import gaussian_filter
from PIL import Image, ImageDraw, ImageFont
from matplotlib import font_manager
from samefield import analyze

root = Path("products")


def font(size, bold=False):
    prop = font_manager.FontProperties(
        family="DejaVu Sans", weight="bold" if bold else "normal"
    )
    return ImageFont.truetype(font_manager.findfont(prop), size)


def render(stack, lbl, count, subset):
    a = gaussian_filter(
        np.nanmean(np.clip(stack, -3.5, 3.5), axis=0) * np.sqrt(count), 1.28
    )
    value = np.clip((a + 1.85) / 4.48, 0.0, 1.0)
    colors = np.array(
        [
            [3, 7, 14],
            [11, 18, 32],
            [36, 54, 77],
            [85, 115, 136],
            [186, 215, 230],
            [255, 248, 226],
        ]
    )
    t = np.linspace(0.0, 1.0, len(colors))
    rgb = np.stack([np.interp(value, t, c) for c in colors.T], axis=-1).astype("uint8")
    field = Image.fromarray(rgb).resize((640, 640), Image.Resampling.LANCZOS)
    out = Image.new("RGB", (640, 727), (5, 13, 23))
    out.paste(field, (0, 0))
    d = ImageDraw.Draw(out)
    amber = (254, 195, 96)
    for sign in [-1, 1]:
        d.line([(320 + 66 * sign, 320), (320 + 92 * sign, 320)], fill=amber, width=3)
    d.line([(539, 600), (610, 600)], fill="#07121c", width=6)
    d.line([(541, 600), (608, 600)], fill="#f5fbff", width=3)
    d.text(
        (574, 593),
        "1″",
        font=font(19, True),
        fill="white",
        anchor="mb",
        stroke_width=2,
        stroke_fill="#07121c",
    )
    d.text((28, 666), lbl, font=font(24, True), fill="#e1eefc", anchor="lm")
    d.text(
        (28, 701),
        f"2025 VG39   /   {count} sky positions   /   {subset}",
        font=font(17),
        fill="#91a9bc",
        anchor="lm",
    )
    return out


def main():
    a = np.load(root / "samefield.npz")
    d = pd.read_csv(root / "pairs.csv")
    check = analyze(d, a["z"], a["w"])
    expected = pd.read_csv(root / "paired_stats.csv")
    np.testing.assert_allclose(check.score, expected.score, rtol=0.00001)
    for name, sel, tag in [
        ("paired", np.ones(len(d), bool), "all available pairs"),
        ("matched", d.same_filter.to_numpy(), "matched filters"),
    ]:
        count = int(sel.sum())
        if not count:
            continue
        frames = [
            render(a[key][sel], label, count, tag)
            for key, label in [
                ("on", "Predicted crossing dates"),
                ("off", "Same sky on other dates"),
            ]
        ]
        frames[0].save(
            root / (name + ".webp"),
            save_all=True,
            append_images=frames[1:],
            duration=1150,
            loop=0,
            quality=89,
            method=6,
        )


if __name__ == "__main__":
    main()
