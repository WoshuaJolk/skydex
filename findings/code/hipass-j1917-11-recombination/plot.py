"""Make the annotated line and pointing comparison from the derived tables."""
import argparse
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
DARK, MUTED, GRID = "#132d3c", "#456174", "#d6e0e5"
INK, GOLD = "#006f78", "#b95216"
CMAP = LinearSegmentedColormap.from_list("field", ["#f1bf97", "#f2f5f4", "#a9dad6", "#399998", "#00576a", DARK])


def plot(data, output):
    field = json.loads((data / "summary.json").read_text())["field"]
    spectra = pd.read_csv(data / "spectra.csv")
    sky = pd.read_csv(data / "sky.csv")
    sky = sky.loc[(sky.east_arcmin.abs() <= 16) & (sky.north_arcmin.abs() <= 16)]
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                         "axes.labelcolor": DARK, "text.color": DARK, "axes.linewidth": 0,
                         "xtick.color": MUTED, "ytick.color": MUTED, "figure.facecolor": "white"})
    fig = plt.figure(figsize=(10.6, 7.8), dpi=126)
    fig.text(.048, .936, "Three Parkes lines toward HIPASS J1917+11", fontsize=21, weight="bold")
    fig.text(.049, .893, "Arecibo measured +58.4 km/s in the H II region. All three predicted channels are local peaks.",
             fontsize=11.3, color=MUTED)
    fig.text(.05, .824, "Transition", weight="bold", fontsize=11)
    fig.text(.235, .824, "HIPASS spectrum", weight="bold", fontsize=11)
    fig.text(.781, .824, "Sky samples", weight="bold", fontsize=11)
    x0, width = field["center_kms"], field["template_fwhm"]
    for i, peak in enumerate(field["peaks"]):
        n = peak["n"]
        t = spectra[spectra.n == n]
        y = .615 - i*.229
        fig.text(.05, y+.126, f"H{n}α", fontsize=16.5, weight="bold", color=INK)
        fig.text(.05, y+.088, f"{peak['bary_MHz']:.3f} MHz", fontsize=10.4, color=DARK)
        cz = f"{peak['HI_optical']:+,.0f}".replace("-", "−")
        fig.text(.05, y+.047, f"H I   {cz} km/s", fontsize=9.7, color=MUTED)
        if i == 1:
            fig.text(.05, y+.014, "Catalogue line", color=GOLD, weight="bold", fontsize=9)
        ax = fig.add_axes([.235, y, .495, .182])
        ax.set_xlim(x0-120, x0+120)
        ax.set_ylim(-62, 150)
        ax.set_xticks([-50, 0, 50, 100, 150])
        ax.set_yticks([-50, 0, 50, 100])
        ax.tick_params(length=0, pad=4, labelbottom=i == 2, labelsize=9)
        ax.set_facecolor("#f7faf9")
        ax.grid(axis="y", color=GRID, lw=.62)
        ax.axhline(0, c="#90a8af", lw=.75)
        ax.axvline(x0, c=GOLD, ls=(0, (3, 2)), lw=1.45)
        x = np.linspace(x0-120, x0+120, 400)
        ax.plot(x, peak["amplitude"]*np.exp(-4*np.log(2)*((x-x0)/width)**2), color="#72b6ae", lw=2.2)
        ax.step(t.H_lsr, t.minus_baseline_mJy, where="mid", color=INK, lw=1.7)
        hot = t.loc[t.nearest].iloc[0]
        ax.scatter([hot.H_lsr], [hot.minus_baseline_mJy], s=49, color=GOLD, ec="white", lw=1, zorder=5)
        ax.text(.973,.855, f"{hot.H_lsr:+.1f} km/s", transform=ax.transAxes, fontsize=10, ha="right", color=GOLD, weight="bold")
        if i == 2:
            ax.set_xlabel("Radial velocity in the kinematic LSR  (km/s)", labelpad=7, fontsize=10.2)
        if i == 1:
            ax.set_ylabel("Flux density   (mJy/beam)", fontsize=10.2, labelpad=8)
        m = fig.add_axes([.77,y,.157,.182])
        arr = sky.pivot(index="north_arcmin", columns="east_arcmin", values=f"H{n}_amplitude")
        im = m.imshow(arr, origin="lower", extent=(-20,20,-20,20), cmap=CMAP, interpolation="nearest",
                      vmin=-27.5, vmax=110)
        m.set_xlim(20,-20)
        m.scatter([0], [0], marker="+", color="white", s=60, linewidth=1.8)
        m.set_yticks([-16, 0, 16])
        m.set_xticks([16,0,-16])
        m.tick_params(length=0, labelsize=8.2, labelbottom=i == 2, pad=2)
        if i == 2:
            m.set_xlabel("East offset (′)", fontsize=9, labelpad=7)
        if i == 1:
            m.set_ylabel("North (′)", fontsize=9, labelpad=1)
    cb = fig.colorbar(im, cax=fig.add_axes([.925,.29,.012,.39]), ticks=[0,25,50,75,100])
    cb.ax.tick_params(length=2, labelsize=8)
    cb.set_label("Fitted peak (mJy/beam)", fontsize=9.2, labelpad=4)
    fig.text(.049,.044,"Dashed line   Arecibo      •      Dot   nearest channel      •      Pale curve   fixed line shape      •      Cross   HIPASS position",
             fontsize=9.2, color=MUTED)
    fig.savefig(output, dpi=126, metadata={"Software": "Matplotlib"})
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", type=Path, default=HERE)
    parser.add_argument("--out", type=Path, default=Path("parkes.png"))
    args = parser.parse_args()
    plot(args.data, args.out)
