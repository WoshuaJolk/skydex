"""Writes flares.svg: a short and a long flare fading, from the medians in flares.csv and the law."""

import sys
from pathlib import Path

import numpy as np
import pandas as pd
from flare_law import MID, Pipeline, curve, power

HERE = Path(__file__).resolve().parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "flares.svg"
T = pd.read_csv(HERE / "flares.csv")
Y = T.filter(regex=r"^b\d\d$").to_numpy(float)
tess = T.set.isin(["train", "H1", "H3"])
GROUPS = [("Short flares", tess & (T.fwhm_min < 4), "#6aabf1"), ("Long flares", tess & (T.fwhm_min >= 8.5), "#f47230")]
W, H, SEC, HOLD = 1080, 640, 12, 0.86
X0, X1, Y0, Y1, XM = 90, 1040, 330, 590, 16  # plot box; time axis in flare widths
WHITE, SOFT, FAINT = "#efefef", "#a9aeb8", "#343840"
px = lambda x: X0 + (X1 - X0) * np.sqrt(np.asarray(x) / XM)  # square-root time axis opens up the early part
py = lambda y: Y1 - (Y1 - Y0) * np.log10(np.asarray(y) / 0.006) / np.log10(1.15 / 0.006)
LOOP = f'dur="{SEC}s" repeatCount="indefinite"'
text = lambda x, y, s, size, fill=SOFT, w=400, a="middle": f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}" fill="{fill}" font-weight="{w}" text-anchor="{a}">{s}</text>'

b = [f'<rect width="{W}" height="{H}" fill="#101216"/>']
b.append(
    '<defs><radialGradient id="st" cx=".42" cy=".38"><stop offset="0" stop-color="#ff9a5c"/><stop offset=".6" stop-color="#d9502a"/><stop offset="1" stop-color="#7c2212"/></radialGradient>'
    '<radialGradient id="fl"><stop offset="0" stop-color="#fff"/><stop offset=".18" stop-color="#dff0ff"/><stop offset=".45" stop-color="#8cc4ff" stop-opacity=".55"/><stop offset="1" stop-color="#5b9dff" stop-opacity="0"/></radialGradient></defs>'
)
rng = np.random.default_rng(3)
b += [f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#fff" opacity="{o:.2f}"/>' for x, y, r, o in zip(rng.uniform(0, W, 70), rng.uniform(0, 290, 70), rng.uniform(0.4, 1.3, 70), rng.uniform(0.15, 0.6, 70))]
for v, s in [(1, "peak"), (0.1, "1/10"), (0.01, "1/100")]:
    b += [f'<line x1="{X0}" x2="{X1}" y1="{py(v):.1f}" y2="{py(v):.1f}" stroke="{FAINT}"/>', text(X0 - 10, py(v) + 5, s, 15, a="end")]
for v in (0, 1, 2, 4, 8, 16):
    b.append(text(px(v), Y1 + 22, v, 15))
b.append(text((X0 + X1) / 2, Y1 + 43, "time after the peak, in units of each flare's own width", 15))

steps = np.r_[np.linspace(0, 1, 49) ** 2 * XM]
keys = ";".join(f"{k:.4f}" for k in np.r_[np.linspace(0, HOLD, 49), 1])
anim = lambda name, v: f'<animate attributeName="{name}" values="{";".join(v)}" keyTimes="{keys}" {LOOP}/>'
for (name, mask, col), cx in zip(GROUPS, (300, 780)):
    i = np.flatnonzero(mask)
    wid = np.median(T.fwhm_min.to_numpy()[i])
    n = power(wid)
    shape = curve(n)
    pipe = Pipeline(np.percentile(T.fwhm_min.to_numpy()[i], [17, 50, 83]))
    y = np.nanmedian(Y[i], 0) * 0 + np.nanmedian(Y[i], 0) + (shape(MID) - pipe(shape))  # light lost to the baseline step put back
    h = np.median(y[:8] / shape(MID[:8]))
    f = shape(steps)
    b.append(f'<circle cx="{cx}" cy="165" r="78" fill="url(#st)"/>')
    r = [f"{6 + 100 * v**0.5:.1f}" for v in f]
    o = [f"{min(1, 1.05 * v**0.45):.3f}" for v in f]
    b.append(f'<circle cx="{cx + 44}" cy="118" r="106" fill="url(#fl)">{anim("r", r + [r[-1]])}{anim("opacity", o + [o[-1]])}</circle>')
    b.append(text(cx - 98, 150, name, 21, WHITE, 600, "end") + text(cx - 98, 175, f"{wid:.1f} min wide", 16, a="end") + text(cx - 98, 197, f"power {n:.1f}", 16, a="end"))
    g = np.linspace(0, 1, 90) ** 2 * XM
    d = "M" + " ".join(f"{a:.1f},{c:.1f}" for a, c in zip(px(g), py(shape(g))))
    b.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2.5" pathLength="1" stroke-dasharray="1" opacity=".95"/>')
    b += [f'<circle cx="{px(a):.1f}" cy="{py(c / h):.1f}" r="4" fill="#101216" stroke="{col}" stroke-width="2"/>' for a, c in zip(MID, y) if a < XM]
    X, V = [f"{v:.1f}" for v in px(steps)], [f"{v:.1f}" for v in py(f)]
    b.append(f'<circle r="9" fill="{col}" stroke="#fff" stroke-width="2" cx="{X[0]}" cy="{V[0]}">{anim("cx", X + [X[-1]])}{anim("cy", V + [V[-1]])}</circle>')
    b.append(text(px(11.2), py(shape(11.2)) + (-16 if n < 2 else 30), name.lower(), 17, WHITE, 600))
OUT.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="system-ui,Segoe UI,Helvetica,Arial,sans-serif">' + "".join(b) + "</svg>")
print(OUT, OUT.stat().st_size)
