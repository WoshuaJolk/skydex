"""Render the calibrated NIRCam stacks and distance scan."""

from pathlib import Path
import numpy as np, pandas as pd
import io
from scipy.ndimage import gaussian_filter, map_coordinates
from geometry import BASE, read
from photometry import exposures

fieldsize = 4.62
samples = 154


def axes():
    v = read().iloc[1:]
    P = v[["ra", "de"]].values
    mid = P.mean(0)
    units = np.array([3600.0 * np.cos(np.deg2rad(mid[1])), 3600])
    d = (P[1] - P[0]) * units
    span = np.linalg.norm(d)
    r = d / span
    top = np.array([r[1], -r[0]])
    return mid, units, r, top, span


def sky(folder, vis):
    from astropy.io import fits
    from astropy.wcs import WCS

    mid, units, r, top, span = axes()
    offsets = pd.read_csv(BASE / "offsets.csv").set_index("tag")
    Y, X = np.mgrid[:samples, :samples] + 0.5 - samples / 2
    # Along sky motion to the right. North lies toward upper right.
    offsets_grid = (X[..., None] * r - Y[..., None] * top) * fieldsize / samples
    arrays = []
    for tag, d in exposures.items():
        if d["visit"] != vis:
            continue
        with fits.open(folder / (tag + "_cal.fits")) as h:
            w = WCS(h[1].header)
            im = h[1].data.astype("f8") * d["PIXAR_SR"] * 1.0e15
        off = offsets.loc[tag, ["east", "north"]].values.astype(float)
        pos = mid + (offsets_grid + off) / units
        uv = w.all_world2pix(pos.reshape(-1, 2), 0).reshape(samples, samples, 2)
        u, v = uv[..., 0], uv[..., 1]
        im[abs(im) > 1500] = np.nan
        im -= np.nanmedian(im, 1)[:, None]
        im -= np.nanmedian(im, 0)[None, :]
        good = np.isfinite(im)
        a = map_coordinates(np.where(good, im, 0.0), [v, u], order=1)
        b = map_coordinates(good.astype(float), [v, u], order=1)
        arrays.append([a, b])
    a, b = np.sum(arrays, axis=0)

    def smooth(sig):
        f = gaussian_filter(a, sig)
        ww = gaussian_filter(b, sig)
        return np.where(ww > 0.24, f / np.maximum(ww, 0.24), np.nan)

    return smooth(0.86) - smooth(5.0)


def figure_image(fig):
    from PIL import Image

    b = io.BytesIO()
    fig.savefig(b, format="png", dpi=fig.dpi)
    b.seek(0)
    return Image.open(b).convert("RGB")


def blink():
    from matplotlib.figure import Figure
    from matplotlib.colors import LinearSegmentedColormap
    from matplotlib.patheffects import withStroke

    cmap = LinearSegmentedColormap.from_list(
        "Webb", ["#02050c", "#0b1428", "#284965", "#87c3d6", "#edf8f5", "#fff2c8"]
    )
    mid, units, r, top, span = axes()
    fields = np.stack([np.loadtxt(BASE / f"sky{i}.csv", delimiter=",") for i in [1, 2]])
    med = np.nanmedian(fields)
    noise = 1.4826 * np.nanmedian(abs(fields - med))
    print("B–C separation", span, "field noise", noise)
    images = []
    for k, arr in enumerate(fields):
        fig = Figure(figsize=(5.12, 5.12), dpi=100, facecolor="#040812")
        ax = fig.add_axes([0, 0, 1, 1])
        half = fieldsize / 2
        z = (arr - med) / noise
        x = (k - 0.5) * span
        y = 0.0
        yy, xx = np.mgrid[:samples, :samples] + 0.5 - samples / 2
        pick = np.hypot(xx * fieldsize / samples - x, yy * fieldsize / samples) < 0.09
        print(
            k,
            "source local peak in sky display",
            np.nanmax(z[pick]),
            "valid fraction",
            np.isfinite(z).mean(),
        )
        ax.imshow(
            np.arcsinh(z / 2.3),
            vmin=-0.7,
            vmax=2.1,
            cmap=cmap,
            interpolation="bilinear",
            extent=(-half, half, -half, half),
        )
        ax.set_axis_off()
        gold = "#ffbf67"
        for j in [-1, 1]:
            ax.plot(
                [x + j * 0.15, x + j * 0.29],
                [y, y],
                color=gold,
                lw=1.45,
                solid_capstyle="round",
            )
            ax.plot(
                [x, x],
                [y + j * 0.15, y + j * 0.29],
                color=gold,
                lw=1.45,
                solid_capstyle="round",
            )
        stroke = [withStroke(linewidth=2, foreground="#020716")]
        ax.text(
            0.045,
            0.944,
            ["03:07", "14:15"][k] + " UTC",
            color="white",
            transform=ax.transAxes,
            va="center",
            fontsize=12,
            fontweight="bold",
            path_effects=stroke,
        )
        ax.text(
            0.955,
            0.944,
            "04 FEB 2023",
            color="white",
            transform=ax.transAxes,
            ha="right",
            va="center",
            fontsize=10,
            path_effects=stroke,
        )
        ax.plot(
            [-2.05, -1.05], [-2.03, -2.03], lw=2, color="white", path_effects=stroke
        )
        ax.text(
            -0.98,
            -2.03,
            "1″",
            va="center",
            color="white",
            fontsize=12,
            path_effects=stroke,
        )
        images.append(figure_image(fig))
    return images


def diagnostic():
    from matplotlib.figure import Figure
    from matplotlib.ticker import FixedLocator

    x = pd.read_csv(BASE / "locus.csv")
    fig = Figure(figsize=(6.4, 6.4), dpi=120, facecolor="#091527")
    c = "#eff7ff"
    b = "#a7c0d7"
    gold = "#ffbc62"
    cyan = "#62d9e1"
    ax = fig.add_axes([0.12, 0.18, 0.826, 0.58], facecolor="#091527")
    t = 1 / x.R
    ax.axvspan(1 / 279.4, 1 / 54.7, color="#1b3553")
    ax.axhline(0, color="#87a6bc", lw=0.9)
    ax.plot(t, x.snr, color=cyan, lw=2.0)
    ax.scatter(
        1 / 45.0174, x.loc[np.isclose(x.R, 45.0174), "snr"], color=gold, s=42, zorder=5
    )
    ax.set_xlim(0.0258, 0.002)
    ax.set_ylim(-3.4, 14.0)
    for k in ax.spines:
        ax.spines[k].set_visible(False)
    ax.tick_params(colors=b, which="both", length=0, pad=6, labelsize=11)
    ax.set_yticks([-3, 0, 3, 6, 9, 12])
    ax.set_xticks(
        1 / np.array([40, 45, 54.7, 75, 120, 279.4]),
        ["40", "45", "54.7", "75", "120", "279"],
    )
    ax.set_xlabel(
        "Barycentric distance (au)   ·   inverse scale",
        color=c,
        fontsize=12,
        labelpad=10,
    )
    ax.set_axisbelow(True)
    ax.yaxis.grid(True, color="#354a63", lw=0.7, alpha=0.7)
    ax.text(
        1 / 47, 12.1, "45 au", color=gold, fontsize=13, fontweight="bold", va="center"
    )
    ax.text(1 / 81, 6.95, "Published interval", color=c, fontsize=12, fontweight="bold")
    ax.text(1 / 81, 5.68, "54.7 to 279.4 au", color=b, fontsize=11)
    fig.text(
        0.066,
        0.908,
        "Which orbit crosses the source?",
        color=c,
        fontsize=17,
        fontweight="bold",
    )
    fig.text(
        0.066,
        0.847,
        "Signal-to-noise at the predicted middle position",
        color=b,
        fontsize=12,
    )
    return figure_image(fig)


if __name__ == "__main__":
    import argparse

    ap = argparse.ArgumentParser()
    ap.add_argument("directory", type=Path)
    args = ap.parse_args()
    out = args.directory
    out.mkdir(parents=True, exist_ok=True)
    imgs = blink()
    imgs[0].save(
        out / "motion.webp",
        save_all=True,
        append_images=imgs[1:],
        duration=1450,
        loop=0,
        quality=88,
        method=6,
    )
    diagnostic().save(out / "distance.webp", quality=91, method=6)
