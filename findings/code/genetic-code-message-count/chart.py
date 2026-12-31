"""Draws the picture. Needs matplotlib and Pillow. python3 chart.py OUT.webp"""
import io, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
INK, GREY, LINE, BLUE = "#191919", "#666666", "#d9d9d9", "#257de0"
plt.rcParams.update({"font.family": ["Helvetica", "Arial", "DejaVu Sans"], "font.size": 17})
ROWS = [("Rules by writers who weren't told of the claim", (7.2, "1 in 7"), (68, "1 in 68")),
        ("Their plainest rules, plus four kinds from the paper", (41000, "1 in 40,000"), (1.0e6, "1 in 1 million")),
        ("The paper's own rules", None, (6.7e7, "1 in 67 million"))]
fig = plt.figure(figsize=(8, 7.6), dpi=150, facecolor="white")
ax = fig.add_axes([0.05, 0.215, 0.90, 0.60])
ax.set_xscale("log"); ax.set_xlim(0.8, 2.2e9); ax.set_ylim(-0.75, 2.75)
for x in (1, 1e2, 1e4, 1e6, 1e8):
    ax.plot([x, x], [-0.62, 2.72], color=LINE, lw=1, zorder=0)
for i, (name, best, prol) in enumerate(ROWS):
    y = 2 - i
    ax.text(0.86, y + 0.40, name, color=INK, fontsize=18, va="center", weight="bold", bbox=dict(fc="white", ec="none", pad=2))
    if best:
        ax.plot([best[0], prol[0]], [y, y], color=BLUE, lw=2.5, zorder=1)
        ax.plot(best[0], y, "o", ms=17, mfc=BLUE, mec=BLUE, mew=2.5, zorder=2)
        ax.text(best[0] * 1.5, y - 0.27, best[1], color=INK, ha="right", va="center", fontsize=18, bbox=dict(fc="white", ec="none", pad=1))
    ax.plot(prol[0], y, "o", ms=17, mfc="white", mec=BLUE, mew=2.8, zorder=2)
    ax.text(prol[0] / (1.5 if best else 1), y - 0.27, prol[1], color=INK, ha="left" if best else "center", va="center", fontsize=18, bbox=dict(fc="white", ec="none", pad=1))
ax.set_xticks([1, 1e2, 1e4, 1e6, 1e8]); ax.set_xticklabels(["1", "100", "10,000", "1 million", "100 million"], color=GREY)
ax.minorticks_off(); ax.set_yticks([]); ax.tick_params(length=0, pad=4)
for s in ax.spines.values():
    s.set_visible(False)
fig.text(0.05, 0.945, "How rare is the table of life? That depends", fontsize=22, weight="bold", color=INK, va="center")
fig.text(0.05, 0.895, "on who writes the sorting rules", fontsize=22, weight="bold", color=INK, va="center")
fig.text(0.05, 0.842, "One made-up table in ... does as well. Farther right is rarer.", fontsize=17, color=GREY, va="center")
lg = fig.add_axes([0.05, 0.015, 0.90, 0.125]); lg.axis("off"); lg.set_xlim(0, 1); lg.set_ylim(0, 1)
lg.plot(0.02, 0.74, "o", ms=15, mfc=BLUE, mec=BLUE); lg.text(0.055, 0.74, "every table moves the one nucleon that suits it best", va="center", color=INK, fontsize=17)
lg.plot(0.02, 0.26, "o", ms=15, mfc="white", mec=BLUE, mew=2.6); lg.text(0.055, 0.26, "only the nucleon of proline is moved, as in the paper", va="center", color=INK, fontsize=17)
buf = io.BytesIO(); fig.savefig(buf, format="png", facecolor="white"); buf.seek(0)
im = Image.open(buf).convert("RGB"); im.save(sys.argv[1], "WEBP", quality=88, method=6); print(im.size)
