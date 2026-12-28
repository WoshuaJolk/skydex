#!/usr/bin/env python3
"""Draws both figures from the CSV files beside it. Usage: python3 figures.py [output_dir]. Needs numpy, matplotlib, pillow."""
import csv, json, os, sys
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else "."
BG, INK, MUTE, DIM = "#0d1017", "#efefef", "#9c9c9c", "#3a4150"
BLUE, ORANGE, AQUA, LIGHT = "#338ced", "#e76624", "#00a888", "#c9d1de"
plt.rcParams.update({"font.family": ["Inter", "DejaVu Sans"], "text.color": INK, "figure.facecolor": BG, "axes.facecolor": BG})
read = lambda name: list(csv.DictReader(open(os.path.join(HERE, name), encoding="utf-8")))

# ---- 1. clock faces (animation) ----
FACES = [("XO-3 b", "listed 7 days late"), ("Kepler-75 b", "listed 100 days early"), ("Kepler-30 c", "listed 100 days late"), ("TOI-4562 b", "listed 1,020 days late"),
         ("HD 15906 c", "listed 1,000 days early"), ("HD 109833 b", "listed 2,167 days early"), ("TOI-1823 b", "listed 1 day early"), ("K2-239 d", "listed 1.7 days late"),
         ("GJ 3090 b", "listed half a day early"), ("GJ 357 b", "listed half a day early"), ("TOI-270 b", "listed half a day late"), ("TOI-1685 b", "listed half a day early")]
curves = {}
for r in read("dial_curves.csv"):
    c = curves.setdefault(r["planet"], ([], [], [], float(r["listed_time_angle_deg"])))
    c[0].append(float(r["angle_from_transit_deg"])); c[1].append(float(r["flux_over_depth"])); c[2].append(r["in_transit"] == "1")
WD, HT, X0, Y0, DX, DY, RAD = 960, 912, 132, 214, 232, 250, 76


def faces():
    fig = plt.figure(figsize=(WD / 100, HT / 100), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, WD); ax.set_ylim(HT, 0); ax.axis("off")
    ax.text(30, 36, "Twelve planets that miss their listed transit times", fontsize=17, va="center", weight="bold")
    ax.text(30, 64, "Each ring is the star’s measured light over one orbit of the planet. The notch at 12 o’clock is the real transit.", fontsize=11.6, va="center", color=MUTE)
    ax.plot([32, 58], [91, 91], color=ORANGE, lw=3, solid_capstyle="round"); ax.text(68, 91, "the star dims", fontsize=11.6, va="center")
    ax.plot([186], [91], marker="o", ms=8, color=BLUE, mec="none"); ax.text(198, 91, "where the tabulated time puts it", fontsize=11.6, va="center")
    ax.text(462, 91, "Whole orbits are left out. All dips are drawn equally deep.", fontsize=11.6, va="center", color=MUTE)
    for k, (n, lab) in enumerate(FACES):
        cx, cy = X0 + DX * (k % 4), Y0 + DY * (k // 4)
        x, f, dip = (np.array(v) for v in curves[n][:3])
        th, r = np.radians(x), RAD * (1 + .42 * f)
        px, py = cx + r * np.sin(th), cy - r * np.cos(th)
        for q in range(12):
            t = np.radians(30 * q)
            ax.plot([cx + (RAD + 10) * np.sin(t), cx + (RAD + 14) * np.sin(t)], [cy - (RAD + 10) * np.cos(t), cy - (RAD + 14) * np.cos(t)], color=DIM, lw=1)
        ax.plot(np.r_[px, px[0]], np.r_[py, py[0]], color=LIGHT, lw=1.5, solid_joinstyle="round", zorder=3)
        j = np.where(dip)[0]; j = np.r_[j[0] - 1, j, j[-1] + 1]
        ax.plot(px[j], py[j], color=ORANGE, lw=2.8, solid_joinstyle="round", solid_capstyle="round", zorder=4)
        ax.text(cx, cy + RAD + 34, n, fontsize=13, ha="center", va="center", weight="bold")
    return fig, ax


def hands(ax, u):
    """u[k] from 0 (listed time) to 1 (corrected time)."""
    L = []
    for k, (n, lab) in enumerate(FACES):
        cx, cy = X0 + DX * (k % 4), Y0 + DY * (k // 4)
        d = curves[n][3] * (1 - u[k]); g = np.radians(d); re = RAD + 18
        L += ax.plot([cx, cx + .5 * RAD * np.sin(g)], [cy, cy - .5 * RAD * np.cos(g)], color=BLUE, lw=3, solid_capstyle="round", zorder=5)
        L += ax.plot([cx + re * np.sin(g)], [cy - re * np.cos(g)], marker="o", ms=9, color=BLUE, mec="none", zorder=6)
        if abs(d) > 5:
            v = np.linspace(0, g, 60)
            L += ax.plot(cx + .3 * RAD * np.sin(v), cy - .3 * RAD * np.cos(v), color=BLUE, lw=1.4, alpha=.8, zorder=3)
        L += ax.plot([cx], [cy], marker="o", ms=5, color=INK, mec="none", zorder=7)
        L.append(ax.text(cx, cy + RAD + 54, "corrected" if u[k] >= 1 else lab, fontsize=12, ha="center", va="center", color=INK if u[k] >= 1 else MUTE))
    return L


def grab(fig):
    fig.canvas.draw()
    return Image.fromarray(np.asarray(fig.canvas.buffer_rgba())[..., :3].copy())


def movie(path, steps=26, span=12, lag=1.2):
    fig, ax = faces(); ims, dur = [], []; N = len(FACES)
    ease = lambda t: t * t * (3 - 2 * t)
    for i in range(steps + 1):
        u = [ease(float(np.clip((i - lag * k) / span, 0, 1))) for k in range(N)] if i < steps else [1.0] * N
        L = hands(ax, u); ims.append(grab(fig)); dur.append(2600 if i == 0 else 3400 if i == steps else 60)
        for a in L: a.remove()
    plt.close(fig)
    rgb = lambda h: np.array([int(h[q:q + 2], 16) for q in (1, 3, 5)], float)
    mix = [rgb(BG)] + [rgb(BG) + (rgb(h) - rgb(BG)) * a for h, steps_ in ((LIGHT, 5), (INK, 4), (MUTE, 4), (BLUE, 5), (ORANGE, 5), (DIM, 1)) for a in np.arange(1, steps_ + 1) / steps_]
    pal = Image.new("P", (1, 1)); pal.putpalette([int(round(v)) for m in (mix + [mix[0]] * (256 - len(mix))) for v in m])
    ims = [x.quantize(palette=pal, dither=Image.NONE).convert("RGB") for x in ims]
    ims[0].save(path, save_all=True, append_images=ims[1:], duration=dur, loop=0, lossless=True, quality=50, method=4)


# ---- 2. one dot per planet, and the measured size of the clock error ----
def static(path):
    R = json.load(open(os.path.join(HERE, "results.json"))); corr = read("corrections.csv")
    nk = sum("Kepler files" in r["problem"] for r in corr); nu = sum(r["problem"].startswith("on UTC") for r in corr) - nk; no = len(corr) - nk - nu; n = R["transiting"]
    fig = plt.figure(figsize=(12, 10.1), dpi=100); W, H = 1200, 1010
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(H, 0); ax.axis("off")
    ax.text(40, 44, "Nearly one in five listed transit times runs a minute early", fontsize=20.5, weight="bold", va="center")
    ax.text(40, 76, f"One dot for each of the {n:,} transiting planets with a default transit time in the NASA Exoplanet Archive", fontsize=13, color=MUTE, va="center")
    rows, p = 30, 7.9; i = np.arange(n); x = 44 + p * (i // rows); y = 172 + p * (i % rows)
    c = np.where(i < nk, BLUE, np.where(i < nk + nu, AQUA, np.where(i < nk + nu + no, ORANGE, "#2b313d")))
    ax.scatter(x, y, s=20, c=c, linewidths=0)
    for a, col, t in ((44, BLUE, f"{nk} on UTC, from Kepler files\nmade before the 2013 repair"), (400, AQUA, f"{nu} from papers that say UTC or name no\nclock ({R['on_mixed_clocks']} on UTC only in part)"), (800, ORANGE, f"{no} wrong for other reasons,\nby a minute to six years")):
        ax.plot([a + 2, a + 2], [104, 141], color=col, lw=4, solid_capstyle="round"); ax.text(a + 16, 122, t, fontsize=12.5, va="center", linespacing=1.35)
    ax.text(W - 40, 172 + rows * p + 14, f"{n - nk - nu - no:,} others: no such error found, many too roughly listed to test. {R['not_settled']} of the blue and green dots are likely, not settled", fontsize=11.5, color=MUTE, ha="right", va="center")
    # lower panel
    top, y0 = 480, 560
    ax.text(40, top, "How late the real transits come", fontsize=17, weight="bold", va="center")
    ax.text(40, top + 28, "Average delay after the listed time, in seconds, from light curves and independent transit times", fontsize=11.8, color=MUTE, va="center")
    X = lambda s: 470 + 6.3 * s; K = R["kepler_check_s"]; u = R["utc_papers_check_s"]
    L = [("Rowe et al. 2014", K["Rowe et al. 2014"], BLUE), ("Marcy et al. 2014", K["Marcy et al. 2014"], BLUE), ("Kepler’s own tables, new minus old", R["kepler_tables_step_s"], BLUE), ("papers that say UTC (some mix clocks)", [-u[0], u[1], u[2]], AQUA), ("Morton et al. 2016, for comparison", K["Morton et al. 2016"], LIGHT)]
    yb = y0 + 66 * len(L) + 4
    ax.add_patch(plt.Rectangle((X(65.2), y0 - 6), X(69.2) - X(65.2), yb - y0 + 6, color="#5b6373", alpha=.45, lw=0))
    ax.plot([X(0), X(0)], [y0 - 6, yb], color="#7a8191", lw=1.3)
    for s in (20, 40, 60, 80): ax.plot([X(s), X(s)], [y0 - 6, yb], color="#1d222c", lw=1, zorder=0)
    for s in (0, 20, 40, 60, 80): ax.text(X(s), yb + 18, f"{s}", fontsize=11.5, color=MUTE, ha="center", va="center")
    ax.text(X(0), yb + 42, "listed time is right", fontsize=11.5, ha="center", va="center"); ax.text(X(67.2), yb + 42, "listed time is in UTC", fontsize=11.5, ha="center", va="center")
    for k, (lab, (m, e, cnt), col) in enumerate(L):
        yy = y0 + 32 + 66 * k
        ax.text(420, yy - 9, lab, fontsize=13, ha="right", va="center"); ax.text(420, yy + 12, f"{cnt:,} candidates" if "tables" in lab else f"{cnt:,} planets", fontsize=11, ha="right", va="center", color=MUTE)
        ax.plot([X(m - e), X(m + e)], [yy, yy], color=col, lw=2.4, solid_capstyle="round", zorder=4); ax.plot([X(m)], [yy], "o", ms=11, color=col, mec=BG, mew=2, zorder=5)
        ax.text(X(92), yy, f"{m:.1f} ± {e:.1f} s", fontsize=12.5, va="center", ha="left")
    im = grab(fig); plt.close(fig)
    im.save(path, lossless=True, quality=80, method=6)


if __name__ == "__main__":
    movie(os.path.join(OUT, "clock_faces.webp")); static(os.path.join(OUT, "one_in_five.webp"))
    for f in ("clock_faces.webp", "one_in_five.webp"): print(f, os.path.getsize(os.path.join(OUT, f)))
