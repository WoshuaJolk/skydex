"""Writes tides.svg: a star swells and the reach of its tides sweeps outward, rounding one orbit after another."""

import sys
from pathlib import Path

import numpy as np
import pandas as pd
from tide_law import reach

HERE = Path(__file__).resolve().parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "tides.svg"
W, H, SEC, GROW = 1080, 640, 18, 0.88
CX, CY, PX = 300, 325, 0.98  # centre of the star and pixels per solar radius
SOFT, FAINT, WHITE, BLUE, ORANGE = "#a9aeb8", "#343840", "#efefef", "#6aabf1", "#f47230"
R1, R2 = 1.0, 48.0
LOOP = f'dur="{SEC}s" repeatCount="indefinite"'
text = lambda x, y, s, size, fill=SOFT, w=400, a="middle", extra="": f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}" fill="{fill}" font-weight="{w}" text-anchor="{a}"{extra}>{s}</text>'


def anim(name, t, v, d=1):
    return f'<animate attributeName="{name}" values="{";".join(f"{x:.{d}f}" for x in v)}" keyTimes="{";".join(f"{x:.4f}" for x in t)}" {LOOP}/>'


radius = lambda t: R1 * (R2 / R1) ** np.clip(t / GROW, 0, 1)
b = [
    f'<rect width="{W}" height="{H}" fill="#101216"/>',
    '<defs><radialGradient id="s" cx=".45" cy=".42"><stop offset="0" stop-color="#ffe3a8"/><stop offset=".55" stop-color="#ff9a3d"/><stop offset="1" stop-color="#c9481a"/></radialGradient>'
    '<radialGradient id="z"><stop offset="0" stop-color="#6aabf1" stop-opacity=".05"/><stop offset=".85" stop-color="#6aabf1" stop-opacity=".12"/><stop offset="1" stop-color="#6aabf1" stop-opacity=".3"/></radialGradient></defs>',
]
rng = np.random.default_rng(5)
b += [f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#fff" opacity="{o:.2f}"/>' for x, y, r, o in zip(rng.uniform(0, 590, 60), rng.uniform(0, H, 60), rng.uniform(0.4, 1.2, 60), rng.uniform(0.15, 0.55, 60))]
t = np.r_[np.linspace(0, GROW, 40), 1]
b.append(f'<circle cx="{CX}" cy="{CY}" fill="url(#z)" stroke="{BLUE}" stroke-width="1.5" stroke-dasharray="5 5">{anim("r", t, PX * reach(radius(t)))}</circle>')
for a, e, turn, rev in [(20, 0.0, 0.3, 26), (45, 0.42, 0.6, 14), (75, 0.5, 2.5, 7.4), (115, 0.38, 4.3, 4.1), (165, 0.45, 1.6, 2.4), (300, 0.5, 5.4, 1.05)]:
    when = t[:-1][reach(radius(t[:-1])) > a]
    at = when[0] if len(when) else 9
    n = int(max(60, rev * 15))
    k = np.linspace(0, 1, n)
    ecc = lambda q: e * (1 - 1 / (1 + np.exp(-(q - at) / 0.012))) if at < 9 and at > 0 else np.full_like(q, e)
    size = lambda q: a * (1 - e**2) / (1 - ecc(q) ** 2)  # angular momentum is kept while the orbit becomes round
    fine = np.linspace(0, 1, 6000)
    M = 2 * np.pi * rev * np.cumsum((size(fine) / a) ** -1.5) / 6000 + turn
    E = M.copy()
    for _ in range(60):
        E = M + ecc(fine) * np.sin(E)
    X, Y = size(fine) * (np.cos(E) - ecc(fine)), size(fine) * np.sqrt(1 - ecc(fine) ** 2) * np.sin(E)
    c, s = np.cos(turn), np.sin(turn)
    x, y = [np.interp(k, fine, v) for v in (CX + PX * (c * X - s * Y), CY + PX * (s * X + c * Y))]
    final = size(np.array([0.95]))[0]
    gulp = GROW * np.log(final / R1) / np.log(R2 / R1)  # when the star swallows this orbit
    gone = "" if final > 0.95 * R2 else anim("opacity", [0, gulp - 0.02, gulp, 1], [1, 1, 0, 0])
    q = np.unique(np.clip(np.r_[0, np.linspace(at - 0.06, at + 0.06, 13), 1], 0, 1)) if 0 < at < 9 else np.array([0, 1.0])
    b.append(f'<g transform="translate({CX} {CY}) rotate({np.degrees(turn):.1f})"><ellipse cy="0" fill="none" stroke="#8b93a1" stroke-width="1.3" opacity=".8">{anim("cx", q, -PX * size(q) * ecc(q))}{anim("rx", q, PX * size(q))}{anim("ry", q, PX * size(q) * np.sqrt(1 - ecc(q) ** 2))}{gone}</ellipse></g>')
    b.append(f'<circle r="5" fill="{WHITE}">{anim("cx", k, x)}{anim("cy", k, y)}{gone}</circle>')
b.append(f'<circle cx="{CX}" cy="{CY}" fill="url(#s)">{anim("r", t, np.maximum(4, PX * radius(t)))}</circle>')
b.append(f'<rect x="600" width="{W - 600}" height="{H}" fill="#101216"/>')
b.append(text(24, 40, "A star swells. Its tides reach further", 20, WHITE, 600, "start") + text(24, 64, "and turn stretched orbits into circles.", 20, WHITE, 600, "start"))
X0, X1, Y0, Y1 = 690, 1050, 70, 560
px = lambda r: X0 + (X1 - X0) * np.log10(np.asarray(r) / 0.65) / np.log10(130 / 0.65)
py = lambda a: Y1 - (Y1 - Y0) * np.log10(np.asarray(a) / 8) / np.log10(800 / 8)
for v in (10, 30, 100, 300):
    b += [f'<line x1="{X0}" x2="{X1}" y1="{py(v):.1f}" y2="{py(v):.1f}" stroke="{FAINT}"/>', text(X0 - 10, py(v) + 5, v, 15, a="end")]
b += [text(px(v), Y1 + 24, v, 15) for v in (1, 3, 10, 30, 100)]
b += [text((X0 + X1) / 2, Y1 + 48, "radius of the star (Suns)", 15), text(X0 - 44, 48, "largest round orbit (radii of the Sun)", 15, a="start")]
g = np.geomspace(0.7, 125, 60)
path = lambda f: "M" + " ".join(f"{u:.1f},{v:.1f}" for u, v in zip(px(g[f(g) > 8.3]), py(f(g)[f(g) > 8.3])))
b.append(f'<path d="{path(lambda r: 10.064 * r)}" fill="none" stroke="#7d8593" stroke-width="2" stroke-dasharray="6 6"/>')
b.append(f'<path d="{path(reach)}" fill="none" stroke="{BLUE}" stroke-width="3"/>')
T, U = pd.read_csv(HERE / "training_steps.csv").query("used"), pd.read_csv(HERE / "test_steps.csv").query("set == 'Gaia, stars left out'")
b += [f'<circle cx="{u:.1f}" cy="{v:.1f}" r="4" fill="#101216" stroke="{BLUE}" stroke-width="1.8"/>' for u, v in zip(px(T.radius), py(T.step))]
b += [f'<rect x="{u - 4.5:.1f}" y="{v - 4.5:.1f}" width="9" height="9" fill="{ORANGE}" stroke="#101216" stroke-width="1.5"/>' for u, v in zip(px(U.radius), py(U.step))]
b.append(f'<circle r="9" fill="{WHITE}" stroke="{BLUE}" stroke-width="3">{anim("cx", t, px(radius(t)))}{anim("cy", t, py(reach(radius(t))))}</circle>')
b += [text(px(23), py(390), "tides alone:", 15, a="end"), text(px(23), py(320), "10 star radii", 15, a="end"), text(px(0.72), py(84), "0.10 au + 4.3", 17, WHITE, 600, "start"), text(px(0.72), py(68), "star radii", 17, WHITE, 600, "start")]
b += [
    f'<circle cx="{px(5):.0f}" cy="{py(12.4):.0f}" r="4" fill="none" stroke="{BLUE}" stroke-width="1.8"/>',
    text(px(5) + 12, py(12.4) + 5, "stars used to find it", 14, a="start"),
    f'<rect x="{px(5) - 4.5:.0f}" y="{py(10.4) - 4.5:.0f}" width="9" height="9" fill="{ORANGE}"/>',
    text(px(5) + 12, py(10.4) + 5, "7,460 other stars", 14, a="start"),
]
OUT.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="system-ui,Segoe UI,Helvetica,Arial,sans-serif">' + "".join(b) + "</svg>")
print(OUT, OUT.stat().st_size)
