"""Rebuild the actual DECam stacks, the same-sky blink and the comparison plate.

The plotted signal is a visualization of paired data. The native PSF scores
in verify.py remain the primary test. Images within a row use identical
position registration, smoothing and brightness stretch for both epochs.
"""

from pathlib import Path
import sys, io
from PIL import Image, ImageDraw, ImageFont
from scipy.signal import fftconvolve
from scipy.ndimage import gaussian_filter
from rebuild import *
import rebuild as rb


def source(k, year, tag):
    d = base / (
        {
            2023: "test2023",
            2024: "test2024",
            2025: "late" if tag == "late" else "search",
        }[year]
    )
    a = pd.read_csv(d / "frames.csv")
    pairs = pd.read_csv(d / "reference_pairs.csv")
    return a[np.isfinite(a.S)].reset_index(drop=True), pairs


def stem(k, year, tag):
    return folder / (k + "-" + str(year) + "-" + tag)


def collect(k, year, tag, half=31):
    base = stem(k, year, tag)
    if base.with_suffix(".npz").exists():
        return
    rows, pairs = source(k, year, tag)
    table = []
    images = []
    psfs = {}
    u = np.arange(-half, half + 1)
    for tile in sorted(set(rows.tile) | set(pairs.off)):
        f = cache / (tile + ".fits")
        if not f.exists():
            raise FileNotFoundError(f)
        meta0 = rb.manifest.loc[tile]
        info, psf = recalc(meta0)
        meta = {"mjd": meta0.mjd, "src": meta0.source, "sha256": meta0.sha256}
        zp = meta0.z0
        a, h, im = load(type("R", (), {"tile": tile})())
        w = WCS(h)
        tm = a["MJD-OBS"] + a["EXPTIME"] / 172800.0
        assert abs(tm - meta["mjd"]) < 1.0e-6
        psfs[tile] = psf
        q = rows[(rows.tile == tile) | rows.tile.isin(pairs[pairs.off == tile].on)]
        for r in q.itertuples():
            role = "on" if tile == r.tile else "off"
            pp = pairs[(pairs.off == tile) & (pairs.on == r.tile)]
            if role == "off":
                assert len(pp) == 1 and abs(r.mjd - tm) > 0.695
            if role == "on" and abs(tm - r.mjd) > 5.0 / 86400:
                raise ValueError("time mismatch")
            off = np.array([info["dx"], info["dy"]])
            center = np.array([r.rom0, r.dec0])
            vect = np.array([np.cos(np.deg2rad(r.dec0)), 1.0]) * 3600.0
            pos = w.all_world2pix(center[None, :], 0)[0] + off
            x, y = np.rint(pos).astype(int)
            u0 = x + u
            v0 = y + u
            goodx = (u0 >= 0) & (u0 < im.shape[1])
            goody = (v0 >= 0) & (v0 < im.shape[0])
            cut = np.full((len(u), len(u)), np.nan, dtype="f4")
            cut[np.ix_(goody, goodx)] = im[np.ix_(v0[goody], u0[goodx])]
            B = 0.25 * np.array([[1.0, 0], [0, 1], [-1, 0], [0, -1]])
            step = w.all_world2pix(center + B / vect, 0)
            jac = (step[:2] - step[2:]) / 0.5
            check = 6.0 * np.array([[1, 1], [-1, 1], [-1, -1], [1, -1]])
            linear = w.all_world2pix(center + check / vect, 0) + off - pos - check @ jac
            if role == "on":
                err = r.err * r.noise_scale / 10 ** (0.4 * (zp - 24.0))
                measured = (r.flux - r.med * r.err) / 10 ** (0.4 * (zp - 24.0))
            else:
                err = pp.offerr.iloc[0]
                measured = pp.offflux.iloc[0]
            ii = dict(
                group=r.tile,
                idx=len(images),
                role=role,
                date=r.date,
                band=r.band,
                mjd=r.mjd,
                actual_mjd=tm,
                tile=tile,
                ra=r.rom0,
                de=r.dec0,
                x0=x,
                y0=y,
                xc=pos[0] - x + half,
                yc=pos[1] - y + half,
                xe=jac[0, 0],
                ye=jac[0, 1],
                xn=jac[1, 0],
                yn=jac[1, 1],
                nonlin=np.max(abs(linear)),
                correctionX=off[0],
                correctionY=off[1],
                ast=info["astrom_med"] * 0.263,
                sky=info["skysig"],
                zp=zp,
                fwhm=info["fwhm"] * 0.263,
                exp=info["expt"],
                native_flux=measured,
                native_unc=err,
                obsid=meta["src"],
                sha256=meta["sha256"],
            )
            table.append(ii)
            images.append(cut)
    t = pd.DataFrame(table)
    t.to_csv(base.with_suffix(".csv"), index=False)
    np.savez_compressed(
        base.with_suffix(".npz"),
        tiles=np.array(list(psfs)),
        psf=np.stack(list(psfs.values())).astype("f4"),
        raw=np.stack(images),
    )
    print(
        base.name,
        "frames",
        len(rows),
        "pairs",
        len(pairs),
        "images",
        len(images),
        "max linearization pix",
        round(t.nonlin.max(), 5),
        flush=True,
    )


def kernel(r, pix, psf, step=0.185, radius=6.105):
    n = round(radius / step)
    u = np.arange(-n, n + 1)
    east, north = np.meshgrid(-u * step, -u * step)
    dx = east * r.xe + north * r.xn
    dy = east * r.ye + north * r.yn
    area = abs(r.xe * r.yn - r.ye * r.xn) * step**2
    bad = ~np.isfinite(pix)
    med = np.nanmedian(pix)
    pp = np.nan_to_num(pix, nan=med) - med
    po = map_coordinates(pp, [dy + r.yc, dx + r.xc], order=3, mode="constant", cval=0.0)
    mask = (
        map_coordinates(
            (~bad).astype("f4"),
            [dy + r.yc, dx + r.xc],
            order=1,
            mode="constant",
            cval=0.0,
        )
        > 0.99
    )
    ann = np.hypot(east, north)
    sky = (ann >= 3.0) & (ann <= 6.0) & mask & np.isfinite(po)
    D = np.stack([np.ones_like(east), east, north], axis=-1)
    for _ in range(3):
        mu = np.linalg.lstsq(D[sky], po[sky], rcond=None)[0]
        noise = max(robust((po - D @ mu)[sky]), r.sky * 0.70)
        sky &= abs(po - D @ mu) < 3.2 * noise
    norm24 = 10 ** (0.4 * (r.zp - 24.0))
    flux = np.where(mask, (po - D @ mu) * area / norm24, 0.0)
    h = (len(psf) - 1) / 2
    p = map_coordinates(psf, [dy + h, dx + h], order=3, mode="constant")
    p /= p.sum()
    return flux, p, mask


def cross(a, b):
    return fftconvolve(a, b, mode="same")


def render_native(k, year, tag):
    base = stem(k, year, tag)
    d = pd.read_csv(base.with_suffix(".csv"))
    z = np.load(base.with_suffix(".npz"))
    psf = dict(zip(z["tiles"], z["psf"]))
    raw = z["raw"]
    step = 0.185
    rows = []
    images = []
    for group, a in d.groupby("group"):
        r = a[a.role == "on"].iloc[0]
        on, p, mask = kernel(r, raw[r.idx], psf[r.tile], step=step)
        valid = a[a.role == "off"].copy()
        valid = valid[np.isfinite(valid.native_unc) & (valid.native_unc > 0)]
        if not len(valid):
            result = [
                on,
                p,
                mask,
                np.zeros_like(on),
                np.zeros_like(on),
                np.zeros_like(on),
                np.zeros_like(on),
            ]
            rows.append(
                dict(
                    tile=group,
                    date=r.date,
                    t=r.mjd,
                    band=r.band,
                    nref=0,
                    err_on=r.native_unc,
                    flux=r.native_flux,
                )
            )
        else:
            wt = valid.native_unc.to_numpy() ** -2
            res = [
                kernel(x, raw[x.idx], psf[x.tile], step=step)
                for x in valid.itertuples(index=False)
            ]
            off, q, c = (
                np.average(np.stack(items), axis=0, weights=wt) for items in zip(*res)
            )
            before = cross(on, q)
            after = cross(off, p)
            shape = cross(p, q)
            baseline = r.native_flux - np.average(valid.native_flux.values, weights=wt)
            sd = np.hypot(r.native_unc, wt.sum() ** -0.5)
            f = (shape * (before - after)).sum() / (shape**2).sum()
            result = [on, p, mask, before, after, shape, c]
            rows.append(
                dict(
                    tile=group,
                    date=r.date,
                    t=r.mjd,
                    band=r.band,
                    nref=len(valid),
                    err_on=r.native_unc,
                    err=sd,
                    flux=r.native_flux,
                    difference=baseline,
                    convolution_flux=f,
                    cmask=c[len(c) // 2, len(c) // 2],
                )
            )
        images.append(result)
    df = pd.DataFrame(rows)
    df.to_csv(str(base) + "-paired.csv", index=False)
    np.savez_compressed(
        str(base) + "-sky.npz", images=np.stack(images).astype("f4"), step=step
    )
    q = df[df.nref > 0]
    if len(q):
        w = q.band.map({"r": 0.631, "i": 1.0}).values / q.err.values**2
        print(
            base.name,
            "paired",
            len(q),
            "native",
            round(np.average(q.difference, weights=w), 4),
            "convolved",
            round(np.average(q.convolution_flux, weights=w), 4),
            "mask",
            q.cmask.min(),
            flush=True,
        )
    return df


def render(base, method="native", band=None, omit=None):
    f = out / (base + "-paired.csv")
    d = pd.read_csv(f)
    a = np.load(out / (base + "-sky.npz"))
    t = a["images"]
    step = float(a["step"])
    good = np.ones(len(d), bool)
    if band is not None:
        good &= d.band.eq(band).values
    if omit:
        good &= ~d.date.isin(omit).values
    if method == "native":
        on = t[:, 0]
        off = np.zeros_like(on)
        psf = t[:, 1]
        mask = t[:, 2]
        err = d.err_on.values
    else:
        on = t[:, 3]
        off = t[:, 4]
        psf = t[:, 5]
        mask = np.minimum(t[:, 2], t[:, 6])
        err = d.err.values
        good &= d.nref.values > 0
    good &= np.isfinite(err) & (err > 0)
    color = d.band.map({"r": 0.630957, "i": 1.0}).values
    color = 1.0 + 0.0 * color if band is not None else color
    wt = np.where(good, color / err**2, 0.0)
    valid = (mask > 0.995) & np.isfinite(on) & np.isfinite(off)
    den = np.maximum(
        (wt[:, None, None] * color[:, None, None] * valid).sum(axis=0), 1.0e-12
    )

    def mean(z):
        return (
            np.sum(
                np.where(valid & good[:, None, None], z, 0.0) * wt[:, None, None],
                axis=0,
            )
            / den
        )

    P = mean(psf * color[:, None, None])
    I = mean(on)
    R = mean(off)
    D = I - R
    return dict(
        on=I,
        off=R,
        diff=D,
        psf=P,
        step=step,
        n=sum(good),
        nights=len(set(d.date.values[good])),
    )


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


def compose(s, fov=8.0):
    q = np.arange(len(s["diff"])) - len(s["diff"]) // 2
    dist = np.hypot(q[:, None], q[None, :]) * s["step"]
    sky = (dist > 2.15) & (dist < 4.5)
    h = len(q) // 2
    u = round((fov / s["step"] - 1) / 2)
    cut = slice(h - u, h + u + 1)
    smooth = lambda im: gaussian_filter(im, 0.80)

    def zero(im):
        return im - np.median(im[sky])

    on = zero(smooth(s["on"]))
    off = zero(smooth(s["off"]))
    diff = on - off
    scale = 1.4826 * np.median(abs(diff[sky] - np.median(diff[sky])))
    return (
        np.stack([on[cut, cut], off[cut, cut], diff[cut, cut]]) / scale,
        (2 * u + 1) * s["step"],
    )


def diverging(a, N):
    marks = np.array([-10.0, -6.0, -3.5, -2.2, -1.0, 0.0, 1.0, 2.2, 3.5, 6.0, 10.0])
    rgb = np.array(
        [
            [255, 232, 178],
            [247, 160, 90],
            [163, 79, 53],
            [88, 48, 50],
            [38, 28, 39],
            [8, 19, 35],
            [15, 48, 72],
            [29, 108, 139],
            [63, 178, 184],
            [165, 232, 208],
            [246, 248, 216],
        ]
    )
    v = interpolate(a, N)
    return Image.fromarray(
        np.stack([np.interp(v, marks, c) for c in rgb.T], axis=-1).astype("u1")
    )


def stamp(a, N, mode, field):
    img = diverging(a * 0.9, N) if mode == 2 else rgb(a, N, 0.83)
    d = ImageDraw.Draw(img)
    h = (N - 1) / 2

    def line(p, c="#ffcf8c", weight=2):
        d.line(p, fill="#041427", width=weight + 2)
        d.line(p, fill=c, width=weight)

    gap = N * 1.29 / field
    for s in (-1, 1):
        line([h + s * gap, h, h + s * (gap + 13), h])
    return img


def rows(use3, root="S084"):
    seq = [(2025, "calibrate", "Search fit"), (2024, "all", "Forecast")]
    if use3:
        seq.append((2023, "joint", "Forecast"))
    if root == "K004":
        seq = [(2025, "all", "Pilot"), (2024, "all", "Forecast")]
    for y, t, n in seq:
        a = render(root + "-" + str(y) + "-" + t, method="convolved")
        x, fov = compose(a)
        yield y, n, x, fov, a["n"], a["nights"]


def table(use3=False, root="S084"):
    stats = list(rows(use3, root))
    side = 298
    inset = 26
    ml = 198
    dx = 7
    dy = 12
    header = 130
    footer = 71
    W = ml + 3 * side + dx * 2 + inset
    H = header + (len(stats) - 1) * dy + len(stats) * side + footer
    page = Image.new("RGB", (W, H), "#061324")
    draw = ImageDraw.Draw(page)
    fg = "#faf6e8"
    pale = "#a8c0d9"
    cyan = "#77dfd4"
    orange = "#f9b469"

    def text(x, y, v, size=20, color=fg, anchor="lm", bold=True):
        draw.text((x, y), v, font=font(size, bold), fill=color, anchor=anchor)

    text(inset, 40, "R1400-" + root, 34)
    text(W - inset, 40, "Blanco 4 m   /   DECam", 24, cyan, "rm")
    draw.line((inset, 76, W - inset, 76), width=1, fill="#31526b")
    for j, t in enumerate(["Target dates", "Same sky on other dates", "Difference"]):
        text(ml + j * (side + dx) + side / 2, 103, t, 19, fg, "mm")
    for i, (year, tag, arr, fov, count, nights) in enumerate(stats):
        y = header + i * (side + dy)
        text(inset, y + 81, str(year), 36)
        text(inset, y + 121, tag, 21, cyan if tag == "Forecast" else pale)
        text(inset, y + 174, str(count) + " frames", 20, pale, bold=False)
        text(inset, y + 205, str(nights) + " nights", 20, pale, bold=False)
        for j, img in enumerate(arr):
            x = ml + j * (side + dx)
            page.paste(stamp(img, side, j, fov), (x, y))
        if i < len(stats) - 1:
            draw.line(
                (inset, y + side + dy // 2, ml - 25, y + side + dy // 2), fill="#213a4f"
            )
    y = H - 34
    text(inset, y, "N up   ·   E left", 18, pale)
    x = ml + 18
    L = round(2 * side / fov)
    draw.line([x, y, x + L, y], fill=fg, width=4)
    text(x + L + 15, y, "2″", 18, fg)
    text(W - inset - 175, y, "Excess light", 18, cyan, "rm")
    text(W - inset, y, "Deficit", 18, orange, "rm")
    text(ml + (side + dx) + side / 2, y, "Aligned on the orbit", 18, pale, "mm", False)
    for value in [93, 90, 87, 84, 81, 78, 75, 70]:
        dst = vis / (root.lower() + "_stacks.webp")
        page.save(dst, "WEBP", quality=value, method=6)
        if dst.stat().st_size < 148000:
            break
    assert dst.stat().st_size < 150000
    print(
        "field",
        fov,
        "headers",
        [(s[0], s[4], s[5]) for s in stats],
        "file",
        dst,
        dst.stat().st_size,
    )
    return page


def blink(use3=False, root="S084", N=560):
    frames = []
    for year, tag, a, fov, count, nights in rows(use3, root):
        for j, label in [(0, "Target dates"), (1, "Same sky on other dates")]:
            img = stamp(a[j], N, j, fov)
            d = ImageDraw.Draw(img)

            def text(x, y, z, size=19, anchor="lm", c="#fff7e6"):
                d.text(
                    (x, y),
                    z,
                    font=font(size),
                    fill=c,
                    stroke_width=2,
                    stroke_fill="#061527",
                    anchor=anchor,
                )

            text(20, 29, "DECam   /   " + str(year), 21)
            text(N - 20, 29, str(nights) + " nights", 18, "rm", "#87e2df")
            text(20, N - 28, label, 19)
            l = 2 * N / fov
            d.line([N - 20 - l, N - 22, N - 20, N - 22], fill="#071627", width=6)
            d.line([N - 20 - l, N - 22, N - 20, N - 22], fill="#faf3e7", width=3)
            text(N - 20 - l / 2, N - 41, "2″", 17, "mm")
            frames.append(img)
    animate(frames, vis / (root.lower() + "_comparison.webp"), ms=1100)


def setup(root):
    global cache, vis, folder, out
    use_cache(root)
    cache = rb.cache
    vis = folder = out = cache / "gallery"
    vis.mkdir(exist_ok=True)


def buildscenes():
    stages = [(2025, "calibrate"), (2024, "all"), (2025, "late")]
    if (base / "three-basis.csv").exists():  # Include only seasons that passed.
        stages.append((2023, "joint"))
    for y, t in stages:
        collect("S084", y, t)
        render_native("S084", y, t)
    return len(stages) == 4


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit("Usage: python gallery.py CACHE_DIR")
    setup(sys.argv[1])
    third = buildscenes()
    table(third)
    blink(third)
