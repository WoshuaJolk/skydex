"""A fixed WFI field on a genuine sequence of exposures. No interpolation in time."""

from pathlib import Path
from PIL import Image, ImageFont, ImageDraw
import numpy as np, pandas as pd
from scipy.ndimage import gaussian_filter, map_coordinates
from astropy.time import Time
from wfi_transform import mapper
import math, io, sys
from wfi_source import manifest, out, verify

vis = out


def font(size, bold=True):
    return ImageFont.truetype("DejaVuSans" + ("-Bold" if bold else "") + ".ttf", size)


def interpolate(arr, n):
    if len(arr) == n:
        return arr
    v = (np.arange(n) - (n - 1) / 2) * len(arr) / n + (len(arr) - 1) / 2
    return map_coordinates(
        arr, np.meshgrid(v, v, indexing="ij"), order=3, mode="nearest"
    )


def rgb(st, N, level=1.0):
    field = interpolate(np.nan_to_num(st, nan=-3.5), N)
    field = field * level
    marks = np.array([-3.3, -2.0, -1.0, -0.25, 0.45, 1.25, 2.2, 3.8, 6.0, 11.0, 22.0])
    colors = np.array(
        [
            [1, 3, 8],
            [2, 6, 14],
            [4, 12, 24],
            [8, 19, 35],
            [16, 36, 60],
            [30, 68, 94],
            [46, 118, 145],
            [98, 191, 206],
            [210, 239, 225],
            [255, 239, 184],
            [255, 254, 246],
        ]
    )
    v = np.stack([np.interp(field, marks, c) for c in colors.T], axis=-1)
    return Image.fromarray(v.astype("u1"))


def overlay(img, east, north, field, labels, scale=1.0, r=0.355):
    N = img.width
    s = N / 640
    d = ImageDraw.Draw(img)
    x = (N - 1) / 2 - east * N / field
    y = (N - 1) / 2 - north * N / field

    def line(coords, w=2, col="#ffbc65"):
        d.line(coords, fill="#061225", width=round(s * (w + 2)), joint="curve")
        d.line(coords, fill=col, width=max(1, round(s * w)), joint="curve")

    R = r * N / field
    v = 9.0 * s
    for sign in [-1, 1]:
        u = x + R * sign
        line([u - v * sign, y - v, u, y - v, u, y + v, u - v * sign, y + v], 2.4)

    def text(a, b, z, size=19, anchor="lm", color="#faf7ea"):
        d.text(
            (s * a, s * b),
            z,
            anchor=anchor,
            fill=color,
            stroke_width=round(2 * s),
            stroke_fill="#041128",
            font=font(round(s * size)),
        )

    text(23, 31, labels[0], 19)
    text(23, 607, labels[1], 18)
    if len(labels) > 2:
        text(617, 31, labels[2], 17, "rm", "#9ce1e7")
    length = scale * N / field
    line([N - 25 * s - length, N - 25 * s, N - 25 * s, N - 25 * s], 3, "#f9f1dc")
    text(615 - length / s / 2, 595, f"{scale:g}″", 17, "mm")
    return img


def projected(r, c, field, N=222, allow=False):
    path = Path(out, r.id + "-" + r.exposure + ".npz")
    if path.exists():
        z = np.load(path)
        p = z["data"].astype(float)
        ok = (
            np.isfinite(p)
            & np.isfinite(z["err"])
            & (z["err"] > 0)
            & (((z["dq"] | z["dq2"]) & 1) == 0)
        )
        x, y, h = int(z["x"]), int(z["y"]), int(z["h"])
    elif allow:
        p = np.load(path.with_suffix(".data.tmp.npy")).astype(float)
        h = len(p) // 2
        x, y = round(r.x_pix), round(r.y_pix)
        ok = np.isfinite(p)
    else:
        raise FileNotFoundError(path)
    fn = mapper(Path(out, r.exposure + "_cal.asdf.MAST"))
    scale = np.array([3600.0 * np.cos(np.deg2rad(c[1])), 3600.0])

    def f(q):
        return (np.stack(fn(q[..., 0], q[..., 1]), axis=-1) - c) * scale

    xy = np.array([x, y])
    J = (f(xy + np.eye(2)) - f(xy - np.eye(2))) / 2
    inv = np.linalg.inv(J)
    v = ((N - 1) / 2 - np.arange(N)) * field / N
    sky = np.stack(np.meshgrid(v, v), axis=-1)
    pos = xy + (sky - f(xy)) @ inv
    for _ in range(2):
        pos += (sky - f(pos)) @ inv
    err = np.max(np.linalg.norm(sky - f(pos), axis=2))
    assert err < 0.0002
    med = np.nanmedian(p[ok])
    sm = gaussian_filter(np.where(ok, p - med, 0.0), 0.65)
    mask = gaussian_filter(ok.astype(float), 0.65)
    a = pos - xy + h
    assert a.min() >= 0 and a.max() <= 2 * h
    coord = [a[:, :, 1], a[:, :, 0]]
    img = map_coordinates(sm, coord, order=3)
    m = map_coordinates(mask, coord, order=1)
    t = np.where(m > 0.75, img / np.maximum(m, 0.60), np.nan)
    t -= np.nanmedian(t)
    sigma = 1.4826022 * np.nanmedian(np.abs(t))
    offs = ([r.ra_deg, r.dec_deg] - c) * scale
    print(
        r.exposure[-10:],
        "missing",
        round(1 - np.isfinite(t).mean(), 5),
        "shift",
        np.round(offs, 3),
        "max",
        round(np.nanmax(t) / sigma, 2),
        "wcs err",
        err,
        flush=True,
    )
    return t / sigma, offs


def animate(frames, path, ms=680, cut=148000):
    for q in [92, 89, 85, 81, 77, 73, 69, 65, 60, 55, 50, 45, 40]:
        b = io.BytesIO()
        frames[0].save(
            b,
            "WEBP",
            save_all=True,
            append_images=frames[1:],
            loop=0,
            duration=ms,
            quality=q,
            method=6,
        )
        if len(b.getvalue()) < cut:
            path.write_bytes(b.getvalue())
            assert Image.open(path).n_frames == len(frames)
            print(path, len(b.getvalue()), q, flush=True)
            return
    raise ValueError("Image limit")


if __name__ == "__main__":
    d = manifest()
    d = d[d.blink]
    for r in d.itertuples(index=False):
        verify(r)
    preview = False
    field = 9.17
    N = 640
    night = 23
    c = d[["ra_deg", "dec_deg"]].values.mean(0)
    frames = []
    for r in d.itertuples(index=False):
        try:
            g, off = projected(r, c, field, allow=preview)
        except FileNotFoundError:
            if preview:
                continue
            raise
        t = Time(r.mjd_utc_mid, format="mjd", scale="utc").isot
        labels = (
            "Roman   /   " + str(night) + " Dec 2026",
            t[11:16] + " UTC",
            r.exposure.split("_")[-1].upper(),
        )
        frames.append(overlay(rgb(g, N, 0.70), *off, field, labels, r=0.47))
    base = "wfi_preview" + str(night) if preview else "s084_roman"
    if preview:
        z = Image.new("RGB", (len(frames) * 380, 380))
        for j, img in enumerate(frames):
            z.paste(img.resize((380, 380), Image.Resampling.LANCZOS), (380 * j, 0))
        z.save(vis / (base + ".jpg"), quality=93)
    else:
        animate(frames, vis / (base + ".webp"))
