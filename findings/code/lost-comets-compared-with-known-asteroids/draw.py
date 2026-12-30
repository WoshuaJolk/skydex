"""Draws the picture from comets.csv and exam.csv. Needs pillow:   python3 draw.py OUTPUT.webp"""
import csv, math, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

H = Path(__file__).resolve().parent
R = lambda f: list(csv.DictReader(open(H / f, encoding="utf-8")))
S = 2                                                                # drawn twice as large, then made smaller
W, HT, X0, X1 = 1600, 940, 470, 1550
INK, SOFT, TEAL, GRID, PAPER, SHADE = "#1f2a27", "#50605b", "#00675d", "#d5e3db", "#fbfdfa", "#e8f0eb"


def font(size):
    for f in ("/System/Library/Fonts/HelveticaNeue.ttc", "DejaVuSans.ttf"):
        try:
            return ImageFont.truetype(f, size * S)
        except OSError:
            pass
    return ImageFont.load_default(size * S)


im = Image.new("RGB", (W * S, HT * S), PAPER)
d = ImageDraw.Draw(im)
x = lambda q: X0 + (math.log10(q) + 1) / 7.6 * (X1 - X0)             # from 0.1 to about 4 million, each step ten times as much
box = lambda a, b, c, e, **k: d.rectangle([a * S, b * S, c * S, e * S], **k)
line = lambda a, b, c, e, col, w: d.line([a * S, b * S, c * S, e * S], fill=col, width=w * S)


def text(a, b, t, size, col, anchor, clear=False):
    if clear:                                                        # keeps the grid lines out of the words
        p = d.textbbox((a * S, b * S), t, font=font(size), anchor=anchor)
        d.rectangle([p[0] - 6 * S, p[1] - 3 * S, p[2] + 6 * S, p[3] + 3 * S], fill=PAPER)
    d.text((a * S, b * S), t, font=font(size), fill=col, anchor=anchor)



box(X0, 40, x(100), 800, fill=SHADE)
for p in range(3, 7):
    line(x(10 ** p), 40, x(10 ** p), 800, GRID, 2)
line(x(100), 40, x(100), 800, INK, 3)
text(x(100) - 12, 68, "counts as the same body", 27, INK, "rm")
text(x(100) + 12, 68, "counts as another body", 27, INK, "lm", True)

exam, lost = R("exam.csv"), R("comets.csv")
name = {"109P": "Swift–Tuttle", "23P": "Brorsen–Metcalf"}
rows = [
    (165, ["Came back after decades,", "short periods (13)"], [(float(r["own_difference"]), name.get(r["comet"])) for r in exam if r["group"] == "short"], True),
    (300, ["Came back after decades,", "long periods (8)"], [(float(r["own_difference"]), name.get(r["comet"])) for r in exam if r["group"] == "long"], True),
    (465, ["Not seen again, and the", "“no” counts (14):", "nearest body of today"], [(float(r["nearest_body_difference"]), "comet of 1977" if "1977" in r["comet"] else None) for r in lost if r["the_no_counts"] == "yes"], False),
    (675, ["Not seen again, and the", "“no” says little (21):", "nearest body of today"], [(float(r["nearest_body_difference"]), None) for r in lost if r["the_no_counts"] == "no"], False)]
r0 = 9
for y, label, points, full in rows:
    for i, t in enumerate(label):
        text(X0 - 22, y + (i - (len(label) - 1) / 2) * 34, t, 27, INK, "rm")
    put = []
    for q, t in sorted(points, key=lambda p: p[0]):
        for k in range(40):
            yy = y + (0 if k == 0 else (-1) ** k * ((k + 1) // 2) * 23)
            if all(math.hypot(x(q) - a, yy - b) >= 22 for a, b in put):
                break
        put.append((x(q), yy))
        o = [(x(q) - r0) * S, (yy - r0) * S, (x(q) + r0) * S, (yy + r0) * S]
        d.ellipse(o, fill=TEAL if full else PAPER, outline=TEAL, width=4 * S)
        if t:
            text(max(x(q), x(100) + 95), yy - 32, t, 24, SOFT, "mm", True)      # never across the line at 100
for p, t in ((-1, "0.1"), (0, "1"), (1, "10"), (2, "100"), (3, "1,000"), (4, "10,000"), (5, "100,000"), (6, "1 million")):
    text(x(10 ** p), 832, t, 27, INK, "mm")
text((X0 + X1) / 2, 890, "Difference between the two paths (each step is ten times as much)", 27, SOFT, "mm")
im.resize((W, HT), Image.LANCZOS).save(sys.argv[1], quality=88, method=6)
