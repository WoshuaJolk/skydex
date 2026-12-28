"""Plot catalog observations, measured spectral contrasts and the Pan-STARRS1 field."""

import argparse, csv, math
from pathlib import Path
from functools import lru_cache
from statistics import mean

from PIL import Image, ImageDraw, ImageFont
from matplotlib import font_manager

BASE = Path(__file__).resolve().parent
INK = "#09121C"
CARD = "#0F1D2C"
EDGE = "#294459"
GRAY = "#7893AA"
DIM = "#40576B"
WHITE = "#F4F8FB"
MUTED = "#B6C8D7"
AQUA = "#2EE5CA"
GOLD = "#FFB34F"
LILAC = "#C8B6FF"
ROSE = "#FF8192"
S = 2


def rows(name):
    with (BASE / (name + ".csv")).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


@lru_cache(None)
def font(pt, bold=False):
    return ImageFont.truetype(
        font_manager.findfont(
            font_manager.FontProperties(
                family="DejaVu Sans", weight="bold" if bold else "normal"
            )
        ),
        pt * S,
    )


def blend(c, t):
    v = [
        round(int(c[j : j + 2], 16) * t + int(INK[j : j + 2], 16) * (1 - t))
        for j in (1, 3, 5)
    ]
    return tuple(v)


class Canvas:
    def __init__(self, x, y):
        self.im = Image.new("RGB", (x * S, y * S), INK)
        self.draw = ImageDraw.Draw(self.im)

    def line(self, xy, c, w=1):
        self.draw.line(
            [(int(x * S), int(y * S)) for x, y in xy], fill=c, width=int(S * w)
        )

    def text(self, p, s, pt, c=WHITE, b=False, anchor="lm"):
        self.draw.text(
            (int(p[0] * S), int(p[1] * S)), s, font=font(pt, b), fill=c, anchor=anchor
        )

    def dot(self, x, y, r, c, outline=None, w=1):
        self.draw.ellipse(
            tuple(round(j * S) for j in (x - r, y - r, x + r, y + r)),
            fill=c,
            outline=outline,
            width=round(S * w),
        )

    def rect(self, a, b, x, y, c, outline=None, r=2, w=1):
        self.draw.rounded_rectangle(
            tuple(round(j * S) for j in (a, b, x, y)),
            radius=r * S,
            fill=c,
            outline=outline,
            width=round(S * w),
        )

    def done(self):
        return self.im.resize(
            tuple(v // S for v in self.im.size), Image.Resampling.LANCZOS
        )


def group(z):
    if abs(float(z["wperp"])) >= 0.22:
        return -1
    for i, center in enumerate([0.0, 0.5, 1.0]):
        if abs(float(z["wpar"]) - center) < 0.20:
            return i
    return -1


def project(pair):
    # Tangent projection with east to the left.
    lon, lat = [mean(math.radians(float(z[k])) for z in pair) for k in ("ra", "dec")]

    def pos(z):
        a = math.radians(float(z["ra"])) - lon
        d = math.radians(float(z["dec"]))
        z = math.sin(lat) * math.sin(d) + math.cos(lat) * math.cos(d) * math.cos(a)
        x = math.cos(d) * math.sin(a) / z
        y = (
            math.cos(lat) * math.sin(d) - math.sin(lat) * math.cos(d) * math.cos(a)
        ) / z
        return 430 - 164 * math.degrees(x), 363 - 164 * math.degrees(y)

    return pos


def starfield(active):
    d = rows("aperture")
    pair = rows("stars")[:2]
    position = project(pair)
    canvas = Canvas(860, 1020)
    canvas.dot(430, 363, 328, None, EDGE, 1.5)
    c = [AQUA, LILAC, GOLD]
    colors = [v if active in (-1, k) else blend(v, 0.39) for k, v in enumerate(c)]
    for z in d:
        x, y = position(z)
        r = 1.15 + (20.5 - float(z["g"])) * 0.70
        canvas.dot(x, y, r, blend(MUTED, 0.33 if active == -1 else 0.24))
    for z in d:
        i = group(z)
        if i < 0:
            continue
        x, y = position(z)
        bold = active in (-1, i)
        r = 6.2 + (20.5 - float(z["g"])) * 0.8 if bold else 3.7
        if bold:
            canvas.dot(x, y, r + 3.5, None, blend(c[i], 0.4), 1.2)
            canvas.dot(x, y, r + 1.3, INK)
        canvas.dot(x, y, r, colors[i])
    for z in pair:
        x, y = position(z)
        canvas.dot(x, y, 4.3, INK, WHITE, 1.7)
    canvas.text((31, 44), "Ylgr", 35, WHITE, True)
    canvas.text((32, 84), "Gaia DR4", 22, MUTED)
    canvas.text((810, 35), "N", 19, MUTED, True, "mm")
    canvas.text((750, 88), "E", 19, MUTED, True, "mm")
    canvas.line([(810, 51), (810, 88), (770, 88)], MUTED, 2)
    canvas.line([(803, 62), (810, 51), (817, 62)], MUTED, 2)
    canvas.line([(780, 81), (770, 88), (780, 95)], MUTED, 2)
    canvas.line([(41, 649), (41, 662), (205, 662), (205, 649)], MUTED, 2)
    canvas.text((123, 636), "1°", 21, MUTED, True, "mm")
    canvas.line([(34, 717), (826, 717)], EDGE, 1)
    canvas.text((38, 748), "Relative proper motion", 23, WHITE, True)
    canvas.text((821, 748), "133 of 1,109 sources", 20, MUTED, False, "rm")

    def loc(u, v):
        return 430 + 254 * (u - 0.5), 859 - 79 * v

    for k, center in enumerate([0.0, 0.5, 1.0]):
        v = c[k]
        p = loc(center - 0.2, 0.22)
        q = loc(center + 0.2, -0.22)
        canvas.rect(*p, *q, blend(v, 0.12), colors[k], 6, 2)
        x, y = loc(center, 0.0)
        n = sum(group(z) == k for z in d)
        name = ["A", "Mid", "C"][k]
        canvas.text((x, 975), name + "   " + str(n), 25, colors[k], True, "mm")
    for shown in [False, True]:
        for z in d:
            u, v = float(z["wpar"]), float(z["wperp"])
            if abs(u - 0.5) >= 1.5 or abs(v) >= 1.0:
                continue
            j = group(z)
            if (j >= 0) != shown:
                continue
            x, y = loc(u, v)
            if not shown:
                canvas.dot(x, y, 3.05, GRAY)
            else:
                canvas.dot(x, y, 4.9 if active in (-1, j) else 3.3, colors[j], INK, 0.8)
    return canvas.done()


def velocities():
    d = rows("stars")
    wing = next(
        w
        for w in rows("wings_test")
        if w["survey"] == "sspp" and w["candidate"] == "True"
    )
    records = []
    for k, z in enumerate(d):
        if k == 3:
            continue
        label = [
            "Close pair  C",
            "Close pair  A",
            "Nearby  C",
            "",
            "Extra  C",
            "Extra  A",
        ][k]
        records.append(
            (
                label,
                float(z["x"]),
                float(z["prediction"]),
                float(z["rv"]),
                float(z["erv"]),
                AQUA if z["branch"] == "0" else GOLD,
            )
        )
    for z in rows("luminous_measured"):
        if z["rv"]:
            good = z["q"] == "True"
            records.append(
                (
                    "Gaia  C" if good else "Flagged  B",
                    float(z["x"]),
                    float(z["pred"]),
                    float(z["rv"]),
                    float(z["e"]),
                    GOLD if good else ROSE,
                )
            )
    records.append(
        (
            "North  B",
            float(wing["x"]),
            float(wing["fit_pred"]),
            float(wing["rv"]),
            float(wing["err"]),
            ROSE,
        )
    )
    z = next(item for item in rows("outer_rvs") if item["keep"] == "True")
    records.insert(
        6,
        (
            "Low S/N  C",
            float(z["x"]),
            float(z["pred"]),
            float(z["rv"]),
            float(z["e"]),
            LILAC,
        ),
    )
    c = Canvas(1160, 1146)
    c.text((38, 50), "Ylgr field  /  Radial velocities", 36, WHITE, True)
    c.text((40, 101), "Heliocentric velocity in km/s", 25, MUTED)

    def diamond(x, y, r):
        c.line([(x - r, y), (x, y - r), (x + r, y), (x, y + r), (x - r, y)], WHITE, 2.6)

    diamond(724, 51, 11)
    c.text((749, 51), "Model", 24, WHITE)
    c.line([(921, 51), (963, 51)], AQUA, 3)
    c.dot(942, 51, 7, AQUA)
    c.text((973, 51), "Spectrum", 24, MUTED)
    c.text((1123, 100), "Bars show catalog errors", 20, MUTED, False, "rm")
    grid = lambda v: 248 + (v - 60) * (672 / 350)
    ybase = [220, 321, 422, 536, 637, 752, 853, 967, 1068]
    for v in [100, 150, 200, 250, 300, 350, 400]:
        x = grid(v)
        c.line([(x, 172), (x, 1118)], EDGE)
        c.text((x, 153), str(v), 21, MUTED, False, "mm")
    c.text((1120, 153), "Measured", 21, MUTED, False, "rm")
    for y in [478, 694, 911]:
        c.line([(37, y), (1123, y)], EDGE, 1.5)
    for (name, lon, p, v, e, col), y in zip(records, ybase):
        c.text((39, y - 15), name, 24, col, True)
        c.text((40, y + 18), "φ₁ = " + f"{lon:+.2f}°", 20, MUTED)
        c.text((1120, y), f"{v:.1f} ± {e:.1f}", 24, WHITE, True, "rm")
        c.line([(grid(p), y - 15), (grid(v), y + 15)], GRAY, 2)
        diamond(grid(p), y - 15, 10)
        c.line([(grid(v - e), y + 15), (grid(v + e), y + 15)], col, 3)
        for x in [grid(v - e), grid(v + e)]:
            c.line([(x, y + 8), (x, y + 22)], col, 2)
        c.dot(grid(v), y + 15, 8, col)
    return c.done()


def pairsky(cache, epoch):
    """Overlay the projected Gaia positions and a measured velocity contrast on one PS1 cutout."""
    import datetime, hashlib, json

    f = cache / "extra_ps1.jpg"
    row = next(
        i
        for i in json.loads((BASE / "sources.json").read_text())["sloan_and_sky"]
        if i["name"] == f.name
    )
    if hashlib.sha256(f.read_bytes()).hexdigest() != row["sha256"]:
        raise ValueError("Expected PS1 input from sources.json")
    bg = Image.open(f).convert("RGB")
    assert bg.size == (900, 900)
    canvas = Canvas(*bg.size)
    canvas.im = Image.new("RGBA", (900 * S, 900 * S), (0, 0, 0, 0))
    canvas.draw = ImageDraw.Draw(canvas.im)
    c = canvas
    sky = rows("stars")
    a0 = math.radians(168.8725)
    d0 = math.radians(-12.0089)
    scale = 450.0 / math.tan(math.radians(0.116 / 2))

    def pixel(t):
        a = math.radians(float(t["ra"])) - a0
        d = math.radians(float(t["dec"]))
        f = math.sin(d) * math.sin(d0) + math.cos(d) * math.cos(d0) * math.cos(a)
        x = math.cos(d) * math.sin(a) / f
        y = (math.cos(d0) * math.sin(d) - math.sin(d0) * math.cos(d) * math.cos(a)) / f
        return 449.5 - scale * x, 449.5 - scale * y

    def ring(x, y, color, tag, dx, dy):
        c.dot(x, y, 25, None, INK, 6)
        c.dot(x, y, 25, None, color, 3)
        c.line([(x + 22 * dx, y + 13 * dy), (x + 53 * dx, y + 33 * dy)], color, 2)
        c.text((x + 74 * dx, y + 36 * dy), tag, 34, color, True, "mm")

    q = next(t for t in sky if t["fiber"] == "229")
    r = next(t for t in sky if t["fiber"] == "238")
    xa, ya = pixel(q)
    xc, yc = pixel(r)
    ring(xa, ya, AQUA, "A", -1, 1)
    ring(xc, yc, GOLD, "C", 1, -1)
    span = scale * math.tan(math.radians(1.0 / 60))
    c.text((42, 39), "1′", 23, WHITE, True)
    c.line([(42, 69), (42 + span, 69)], WHITE, 3)
    for x in [42, 42 + span]:
        c.line([(x, 63), (x, 75)], WHITE, 2)
    c.text((860, 52), "Pan-STARRS1", 21, MUTED, False, "rm")
    m = {
        t["star"]: t
        for t in rows("sloan_pixels")
        if t["model"] == "profiles" and int(t["mjd"]) == epoch and t["method"] == "All"
    }
    v = float(m["C"]["v"]) - float(m["A"]["v"])
    e = math.hypot(float(m["C"]["e"]), float(m["A"]["e"]))
    date = datetime.date(1858, 11, 17) + datetime.timedelta(days=epoch)
    when = date.strftime("%d %b %Y") if epoch else "Three nights"
    c.draw.rounded_rectangle(
        (35 * S, 739 * S, 865 * S, 866 * S),
        radius=18 * S,
        fill=(7, 18, 30, 235),
        outline=(53, 78, 97, 225),
        width=S,
    )
    c.text((58, 772), when, 25, WHITE, True)
    c.text((58, 822), "Sloan spectra", 20, MUTED)
    c.text((297, 775), "C − A", 22, WHITE, True)
    c.text((840, 775), f"{v:+.0f} ± {e:.0f} km/s", 29, WHITE, True, "rm")
    axis = lambda vel: 303 + 5.3 * vel
    c.line([(axis(0), 816), (axis(100), 816)], DIM, 3)
    for mark in [0, 50, 100]:
        x = axis(mark)
        c.line([(x, 810), (x, 822)], MUTED, 1)
        c.text((x, 843), str(mark), 17, MUTED, False, "mm")
    c.line([(axis(v - e), 816), (axis(v + e), 816)], GOLD, 4)
    for end in [v - e, v + e]:
        c.line([(axis(end), 807), (axis(end), 825)], GOLD, 3)
    c.dot(axis(v), 816, 10, GOLD, INK, 2)
    overlay = c.im.resize(bg.size, Image.Resampling.LANCZOS)
    return Image.alpha_composite(bg.convert("RGBA"), overlay).convert("RGB")


def render(folder, cache=None):
    folder.mkdir(parents=True, exist_ok=True)
    frames = (
        [pairsky(cache, i) for i in (0, 54565, 54568, 54569)]
        if cache
        else [starfield(i) for i in (-1, 0, 1, 2)]
    )
    file = folder / ("motions.webp" if cache else "gaia-map.webp")
    frames[0].save(
        file,
        save_all=True,
        append_images=frames[1:],
        duration=[3800, 2000, 2000, 2000],
        loop=0,
        quality=83,
        method=6,
    )
    velocities().save(folder / "spectra.webp", quality=92, method=6)
    for f in (file, folder / "spectra.webp"):
        print(f.name, f.stat().st_size)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument(
        "--cache",
        type=Path,
        help="Directory with the PS1 field. Omit for a Gaia-only sky map.",
    )
    args = p.parse_args()
    render(args.folder, args.cache)
