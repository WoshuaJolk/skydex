"""Figure: a card back and the twelve Moon ages. Needs matplotlib, Pillow. Usage: make_figure.py card-VI-back.jpg out.webp"""
import sys, io, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from PIL import Image
from verify import cards
INK, MUT, BLUE, ORG = "#191919", "#666666", "#257de0", "#f47230"
plt.rcParams.update({"font.size": 13, "text.color": INK, "axes.labelcolor": MUT, "xtick.color": MUT, "ytick.color": INK, "axes.edgecolor": "#c3c2b7"})
f, (a, b) = plt.subplots(2, 1, figsize=(9, 10.6), facecolor="white", gridspec_kw={"height_ratios": [1, 1.25], "hspace": .3})
a.imshow(Image.open(sys.argv[1])); a.axis("off"); a.set_title("The card: 15h 20m on 7 December, counted from noon,\nis 3.20 in the morning of the 8th", loc="left", fontsize=15, weight="bold")
c = sorted(cards(), key=lambda x: x[2])[::-1]
for i, x in enumerate(c):
    if x[2] != x[3]: b.plot([x[5], x[6]], [i, i], color="#d8d7d0", lw=2, zorder=1)
b.scatter([x[6] for x in c], range(12), s=80, color=BLUE, zorder=3, label="card's hour counted from noon")
b.scatter([x[5] for x in c if x[2] != x[3]], [i for i, x in enumerate(c) if x[2] != x[3]], s=80, color=ORG, zorder=3, label="museum listing, where it differs")
b.set_yticks(range(12), [f"{x[2].day} {x[2]:%b %Y}" for x in c]); b.set(xlim=(-1.25, .35), xlabel="Moon's real age minus the age printed on the card (days)"); b.axvline(0, color=MUT, lw=1, zorder=0)
b.set_title("The Moon: only the noon reading fits all twelve", loc="left", fontsize=15, weight="bold"); b.grid(axis="x", color="#e8e7e1"); b.set_axisbelow(True); b.legend(frameon=False, loc="upper center", bbox_to_anchor=(.45, -.13), ncol=2, fontsize=12)
[b.spines[s].set_visible(False) for s in ("top", "right", "left")]; b.tick_params(length=0)
o = io.BytesIO(); f.savefig(o, dpi=115, bbox_inches="tight", pad_inches=.25); Image.open(o).convert("RGB").save(sys.argv[2], "WEBP", quality=84, method=6)
