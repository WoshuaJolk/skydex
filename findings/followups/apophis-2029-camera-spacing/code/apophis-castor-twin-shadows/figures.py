"""Projected motion model, no telescope imagery."""

from pathlib import Path
from PIL import Image, ImageDraw
import numpy as np
import pandas as pd

root = Path(__file__).resolve().parent
dest = root.parents[1] / "assets" / root.name
bg, fg, mint, amber = "#071524", "#eef6ff", "#63edcf", "#ffb572"

from castor import layout

row = pd.read_csv(root / "geometry.csv").iloc[2]
gap = row.plane_m
speed = row.speed_kms
yscreen = 400
scale = 0.64
W, H = 1024, 800
cx = 512
s = 2


def xy(x, y):
    return (round((cx + x * scale) * s), round((yscreen - y * scale) * s))


def circle(p, x, y, r, fill, col, w=2):
    p.ellipse([xy(x - r, y + r), xy(x + r, y - r)], fill, outline=col, width=w * s)


def rect(p, x, y, a, b, col):
    p.rectangle([xy(x, b), xy(a, y)], fill=col)


def edge(p, x, y, a, b, c, width=1):
    p.line([xy(x, y), xy(a, b)], fill=c, width=width * s)


def model():
    base = Image.new("RGB", (s * W, s * H), bg)
    p = ImageDraw.Draw(base)
    u = 30
    tracks = [-gap / 2 + u, gap / 2 + u]
    tints = [mint, amber]
    for track, tint, shade, n in zip(tracks, tints, ["#0c2c36", "#2c2526"], ["A", "B"]):
        rect(p, track - 170, -680, track + 170, 680, shade)
        for j in range(-669, 534, 36):
            edge(p, track, j, track, j + 15, tint)
    for i in range(-700, 710, 100):
        edge(p, -900, i, 900, i, "#1b3549")
    for i in range(-900, 910, 100):
        edge(p, i, -530, i, 530, "#1b3549")
    edge(p, -900, 0, 900, 0, "#7595b0", 2)
    cameras = layout(85, gap, "split")
    shots = []
    for m in np.arange(-103, 66, 8):
        im = base.copy()
        p = ImageDraw.Draw(im)
        centers = [m * speed, (m - row.B_minus_A_ms) * speed]
        for track, along, tint, body in zip(
            tracks, centers, tints, ["#126369", "#915236"]
        ):
            circle(p, track, along, 170, body, tint, 3)
            circle(p, track, along, 5, tint, tint)
        for cam in cameras:
            disc = 0 if cam < 0 else 1
            on = np.hypot(cam - tracks[disc], centers[disc]) <= 170
            circle(p, cam, 0, 20, tints[disc] if on else bg, fg, 3)
        shots.append(im.resize((864, 675), Image.Resampling.LANCZOS))
    shots = shots[5:] + shots[:5]
    dest.mkdir(parents=True, exist_ok=True)
    target = dest / "main.webp"
    for q in (72, 62, 50):
        shots[0].save(
            target,
            format="WEBP",
            save_all=True,
            append_images=shots[1:],
            duration=170,
            loop=0,
            method=4,
            quality=q,
        )
        if target.stat().st_size < 149000:
            return
    raise RuntimeError("Asset too large")


if __name__ == "__main__":
    model()
