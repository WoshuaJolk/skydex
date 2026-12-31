"""Draws the two pictures from the tables in this folder (matplotlib, pillow): python3 draw.py FOLDER"""
import csv, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path = [p for p in sys.path if os.path.abspath(p or ".") != HERE]  # numpy must not take our numbers.py for Python's own module
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from PIL import Image

OUT = sys.argv[1] if len(sys.argv) > 1 else HERE
BLUE, ORANGE, INK, GRAY, PALE = "#257de0", "#f47230", "#191919", "#666666", "#d9d9d9"
plt.rcParams.update({"font.size": 19, "font.family": "DejaVu Sans", "axes.edgecolor": "#999999", "text.color": INK,
                     "axes.labelcolor": INK, "xtick.color": GRAY, "ytick.color": GRAY, "axes.linewidth": 1})


def rows(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


def save(fig, name):
    png = os.path.join(OUT, name + ".png")
    fig.savefig(png, dpi=100, facecolor="white")
    Image.open(png).convert("RGB").save(os.path.join(OUT, name + ".webp"), quality=84, method=6)
    os.remove(png)


def before():
    paths, stars = rows("paths.csv"), rows("stars-today.csv")
    month = {"02": "February", "05": "May", "10": "October", "11": "November", "12": "December"}
    plates = list(dict.fromkeys((r["asteroid"], r["plate"]) for r in paths))
    fig, axes = plt.subplots(3, 2, figsize=(11, 19.4))
    for ax, (name, day) in zip(axes.flat, plates):
        p = [r for r in paths if r["plate"] == day]
        ax.plot([float(r["east_of_dot_arcsec"]) for r in p], [float(r["north_of_dot_arcsec"]) for r in p], color=BLUE, lw=2.5, zorder=3)
        for r in stars:
            if r["plate"] == day:
                g = float(r["gaia_g_magnitude"])
                ax.scatter(float(r["east_of_dot_arcsec"]), float(r["north_of_dot_arcsec"]), s=max(14, 34 * (21.5 - g)), color="#8a8a8a", lw=0, zorder=2)
        ax.scatter(0, 0, s=330, facecolor="none", edgecolor=ORANGE, lw=4, zorder=4)
        y, m, d = day.split("-")
        ax.set_title("%s\n%d %s %s" % (name, int(d), month[m], y), fontsize=22, loc="left", linespacing=1.25)
        ax.set_xlim(55, -55), ax.set_ylim(-55, 55), ax.set_aspect("equal")
        ax.set_xticks([]), ax.set_yticks([])
    a = axes[2, 0]
    a.plot([49, 19], [-47, -47], color=INK, lw=2.5), a.text(49, -44.5, "30 arcseconds", ha="left", va="bottom", fontsize=20)
    marks = [Line2D([], [], marker="o", ls="", ms=17, mfc="none", mec=ORANGE, mew=4, label="the dot in the old list"),
             Line2D([], [], color=BLUE, lw=3, label="the asteroid's calculated path"),
             Line2D([], [], marker="o", ls="", ms=13, color="#8a8a8a", label="stars of today (the smaller, the fainter)")]
    fig.legend(handles=marks, loc="upper left", bbox_to_anchor=(0.035, 0.995), frameon=False, fontsize=21, labelspacing=0.5, handletextpad=0.6)
    fig.subplots_adjust(left=0.045, right=0.965, top=0.862, bottom=0.012, hspace=0.2, wspace=0.05)
    save(fig, "before-discovery")


def distances():
    real, false = rows("asteroids.csv"), [r for r in rows("false-hits.csv") if r["way"] == "second program, along the zodiac"]
    fig, axes = plt.subplots(2, 1, figsize=(11, 12.4), sharex=True, sharey=True)
    for ax, x, y, title in ((axes[0], [float(r["hours_from_listed_date"]) for r in real], [float(r["distance_arcsec"]) for r in real],
                             "The real places, one look: %d dots" % len(real)),
                            (axes[1], [float(r["hours_from_listed_date"]) for r in false], [float(r["distance_arcsec"]) for r in false],
                             "Asteroids moved to wrong places,\n1,000 looks added up: %d dots" % len(false))):
        ax.axvspan(-4.4, 4.4, color="#f0f0f0", zorder=0, lw=0)
        ax.scatter(x, y, s=90, color=BLUE if ax is axes[0] else ORANGE, edgecolor="white", lw=1.2, zorder=3, clip_on=False)
        ax.set_title(title, fontsize=23, loc="left", linespacing=1.25)
        ax.set_ylabel("Arcseconds from the path"), ax.set_ylim(0, 2.6), ax.set_xlim(-17.5, 17.5)
        ax.spines[["top", "right"]].set_visible(False)
        ax.tick_params(length=0)
    axes[1].set_xlabel("Hours from the listed date"), axes[1].set_xticks([-15, -10, -5, 0, 5, 10, 15])
    fig.subplots_adjust(left=0.1, right=0.97, top=0.95, bottom=0.075, hspace=0.24)
    save(fig, "distance-and-hour")


if __name__ == "__main__":
    before()
    if os.path.exists(os.path.join(HERE, "false-hits.csv")):
        distances()
