"""Plot calibrated measured images. No synthetic stars or intermediate frames."""

from pathlib import Path
import io, json, sys
from astropy.io import fits
from astropy.wcs import WCS
from astropy.time import Time
from scipy.ndimage import map_coordinates, gaussian_filter
import numpy as np, pandas as pd
from PIL import Image, ImageDraw, ImageFont

import os
from dynamics import base

vis = Path("visual")


def source():
    d = pd.read_csv("jwchecks/S107-astrometry.csv")
    p = pd.read_csv(base / "display.csv")
    d = d.merge(p[["obs_id", "model_ra", "model_de", "d_e", "d_n"]], on="obs_id")
    return d[d.found].sort_values("mjd").copy().reset_index(drop=True)


def skyimg(r, ra, de, field=4.2, n=155, sigma=0.85):
    name = Path("meas") / r.obs_id
    s = np.load(name.with_suffix(".npz"))
    info = json.loads(name.with_suffix(".json").read_bytes())
    w = WCS(fits.Header.fromstring(s["header"].item(), sep="\n"))
    a = (s["im"] - info["sky"]) / info["sig"]
    ok = np.isfinite(a) & ((s["dq"] & 1) == 0)
    z = gaussian_filter(np.where(ok, a, 0.0), sigma)
    weight = gaussian_filter(ok.astype("f4"), sigma)
    x = (np.arange(n) - (n - 1) * 0.5) * field / n
    y, x = np.meshgrid(x, x, indexing="ij")
    # North up, East left. Astrometric header shifts added to the reference coordinates.
    px, py = w.all_world2pix(
        ra + (r.d_e - x) / 3600 / np.cos(np.radians(de)), de + (r.d_n - y) / 3600, 0
    )
    p = [py - info["y1"], px - info["x1"]]
    g = map_coordinates(z, p, order=3)
    m = map_coordinates(weight, p, order=1)
    return np.where(m > 0.55, g / np.maximum(m, 0.1), np.nan)


def font(size, bold=True):
    return ImageFont.truetype("DejaVuSans" + ("-Bold" if bold else "") + ".ttf", size)


def color(a, N=512, level=1.0):
    M = a.shape[0]
    v = (np.arange(N) - (N - 1) / 2) * M / N + (M - 1) / 2
    p = np.meshgrid(v, v, indexing="ij")
    x = map_coordinates(np.nan_to_num(a, nan=-0.73), p, order=3, mode="nearest")
    mask = map_coordinates(np.isfinite(a).astype("f4"), p, order=1, mode="nearest")
    marks = np.array([-0.87, -0.46, -0.08, 0.25, 0.65, 1.15, 1.75, 2.7, 6.0])
    rgb = np.array(
        [
            [2, 7, 14],
            [3, 11, 23],
            [7, 20, 38],
            [16, 43, 69],
            [32, 88, 117],
            [75, 162, 182],
            [172, 222, 218],
            [246, 242, 199],
            [255, 254, 239],
        ]
    )
    v = np.stack([np.interp(x * level, marks, c) for c in rgb.T], axis=-1)
    v[mask < 0.60] = [3, 8, 17]
    return Image.fromarray(v.astype("uint8"))


def guided(g, r, N=512, field=4.2, level=1.0, labels=True):
    img = color(g, N, level)
    d = ImageDraw.Draw(img)
    dx = (r.pra - r.c_ra) * 3600 * np.cos(np.deg2rad(r.c_de)) - r.d_e
    dy = (r.pde - r.c_de) * 3600 - r.d_n
    x = (N - 1) / 2 - dx * N / field
    y = (N - 1) / 2 - dy * N / field

    def line(p, w=2, col="#ffc578"):
        d.line(p, fill="#0a1320", width=w + 2)
        d.line(p, fill=col, width=w)

    R = 0.147 * N / field
    for sign in [-1, 1]:
        v = x + sign * R
        line([v - sign * 6, y - 7, v, y - 7, v, y + 7, v - sign * 6, y + 7])
    if labels:

        def text(x, y, z, size=15, anc="lm", c="#f7f4e8"):
            d.text(
                (x, y),
                z,
                font=font(size),
                anchor=anc,
                stroke_width=2,
                stroke_fill="#071322",
                fill=c,
            )

        text(19, 24, "JWST   /   20 Jan 2026", 15)
        text(19, N - 24, Time(r.mjd, format="mjd").utc.isot[11:16] + " UTC", 15)
        L = round(0.5 * N / field)
        line([N - 21 - L, N - 21, N - 21, N - 21], 3, "#f8f3df")
        text(N - 21 - L / 2, N - 36, "0.5″", 14, "mm")
    return img


def create(idx="002", field=4.2, N=512):
    d = source()
    a = d[d.visit.str.endswith(idx)].copy().reset_index(drop=True)
    a["c_ra"] = a.model_ra.mean()
    a["c_de"] = a.model_de.mean()
    g = np.stack(
        [skyimg(r, r.c_ra, r.c_de, field=field) for r in a.itertuples(index=False)]
    )
    print(idx, field, np.round(np.mean(np.isfinite(g), axis=(1, 2)), 2))
    hits = [guided(z, r, N, field) for z, r in zip(g, a.itertuples(index=False))]
    preview = Image.new("RGB", (4 * 335, ((len(hits) + 3) // 4) * 335))
    for i, f in enumerate(hits):
        preview.paste(
            f.resize((335, 335), Image.Resampling.LANCZOS),
            ((i % 4) * 335, (i // 4) * 335),
        )
    preview.save(vis / ("visit" + idx + ".jpg"), quality=92)
    return hits, a, g


def writewebp(frames, out, ms=340, limit=148000):
    for q in [84, 78, 71, 62, 54, 46, 39, 32, 26]:
        b = io.BytesIO()
        durations = [ms] * len(frames)
        durations[0] += 290
        durations[-1] += 520
        frames[0].save(
            b,
            "WEBP",
            save_all=True,
            append_images=frames[1:],
            duration=durations,
            loop=0,
            quality=q,
            method=5,
        )
        if len(b.getvalue()) < limit:
            break
    data = b.getvalue()
    print(out, q, len(data))
    if len(data) < limit:
        Path(out).write_bytes(data)


def composite(group, field=1.18, N=388):
    a, b = group.model_ra.mean(), group.model_de.mean()
    planes = [
        skyimg(r, a, b, field=field, n=81, sigma=0.88)
        for r in group.itertuples(index=False)
    ]
    pts = group[["pra", "pde"]].to_numpy()
    xc = (
        0.5
        - ((pts[:, 0] - a) * 3600 * np.cos(np.radians(b)) - group.d_e.values) / field
    )
    yc = 0.5 - ((pts[:, 1] - b) * 3600 - group.d_n.values) / field
    v = (np.arange(N) - (N - 1) / 2) * 81 / N + 40
    e = np.meshgrid(v, v, indexing="ij")
    out = np.zeros((N, N, 3), dtype="f4") + [5, 14, 27]
    palette = np.array([[255, 87, 89], [255, 213, 85], [36, 222, 245]], float)
    for z, rgb in zip(planes, palette):
        z0 = map_coordinates(np.nan_to_num(z, nan=-0.4), e, order=3, mode="nearest")
        y = np.arcsinh(np.maximum(z0 - 0.09, 0.0) / 1.3) / np.arcsinh(2.2 / 1.3)
        out += y[..., None] * rgb
    # A common intensity mapping for all colors, leaving their relative brightness unchanged.
    out *= np.minimum(1.0, 255.0 / out.max(axis=-1))[..., None]
    im = Image.fromarray(np.clip(out, 0, 255).astype("u1"))
    d = ImageDraw.Draw(im)
    for i, (x, y) in enumerate(zip(xc, yc)):
        x0, y0 = x * N, y * N
        c = tuple(palette[i].astype(int))
        d.line([x0 - 69, y0, x0 - 45, y0], fill=c, width=2)
        d.line([x0 + 45, y0, x0 + 69, y0], fill=c, width=2)
    # north is up
    w = round(N * 0.2 / field)
    d.line([N - 19 - w, N - 24, N - 19, N - 24], width=5, fill="#03101c")
    d.line([N - 19 - w, N - 24, N - 19, N - 24], width=3, fill="#f8f3e7")
    d.text(
        (N - 19 - w / 2, N - 42),
        "0.2″",
        font=font(16),
        anchor="mm",
        fill="#fff9ea",
        stroke_width=2,
        stroke_fill="#050e1b",
    )
    return im


def plot():
    q = source()
    q = q[q.band == "F140M"]
    bg = "#081320"
    white = "#f6f7ed"
    body = "#adbfce"
    accent = "#66dedd"
    gold = "#ffce72"
    fig = Image.new("RGB", (1320, 712), bg)
    draw = ImageDraw.Draw(fig)

    def txt(x, y, s, size=20, color=white, bold=False, anchor="lm"):
        draw.text((x, y), s, font=font(size, bold), anchor=anchor, fill=color)

    txt(43, 33, "JWST  /  NIRCam F140M      •      20 JANUARY 2026", 20, accent, True)
    txt(43, 82, "R1400-S107 moves north in all three visits", 39, white, True)
    for j, (v, g) in enumerate(q.groupby("visit")):
        x0 = 43 + j * 422
        txt(x0, 148, "Visit " + str(int(v[-3:])), 24, white, True)
        ts = Time(g.mjd.values, format="mjd").utc.isot
        txt(
            x0 + 388,
            148,
            ts[0][11:16] + "–" + ts[-1][11:16] + " UTC",
            20,
            body,
            False,
            "rm",
        )
        a = composite(g)
        fig.paste(a, (x0, 177))
    legend = [
        ("#ff5759", "First exposure"),
        ("#ffd555", "8 minutes later"),
        ("#24def5", "16 minutes later"),
    ]
    for x, (col, label) in zip([43, 362, 725], legend):
        draw.ellipse((x, 595, x + 18, 613), fill=col)
        txt(x + 32, 604, label, 21, white, True)
    txt(1270, 604, "North up", 20, body, False, "rm")
    draw.line([43, 639, 1272, 639], width=1, fill="#294152")
    txt(
        43,
        674,
        "The ticks follow a prediction from Roman and five exposures in visit 1. Each field spans 1.18″.",
        21,
        body,
    )
    fig.save(vis / "motion.webp", quality=87, method=6)
    print((vis / "motion.webp").stat().st_size)


if __name__ == "__main__":
    os.chdir(Path(sys.argv[1]) if len(sys.argv) > 1 else Path("scratch"))
    vis.mkdir(exist_ok=True)
    frames, _, _ = create("002", 3.15)
    writewebp(frames, vis / "visit002.webp")
    plot()
