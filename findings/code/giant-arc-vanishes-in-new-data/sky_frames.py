"""The pictures. Four of the arc's place: as reported, as new light would show a real arc (simulated), as new light does
show it, and DESI's galaxies. Two of all groups on top of each other in Planck's map of all matter: with the mass that
their first light suggests (simulated), and as observed. usage: python sky_frames.py OUTPUT_FOLDER"""

import pathlib, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy.ndimage import gaussian_filter
from lib import *

N, FIELD = 1536, 21.0  # pixels, width in degrees
GOLD, BLUE, DIM = (1.0, 0.66, 0.28), (0.36, 0.68, 1.0), (0.45, 0.52, 0.66)
INK, SUB = (243, 244, 248), (176, 184, 200)
OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
P = arc_parts()
X, HULL = np.concatenate(P), Shape(P)
east = np.cross([0, 0, 1.0], HULL.c)
east /= np.linalg.norm(east)
north = np.cross(HULL.c, east)


def px(v):  # sky to pixels, north up, east left
    q = v @ HULL.c
    x, y = np.degrees(v @ east / q), np.degrees(v @ north / q)
    return np.stack([N / 2 - x * N / FIELD, N / 2 - (y - 0.2) * N / FIELD], 1)


def in_view(v):
    return v @ HULL.c / np.linalg.norm(v, axis=1) > np.cos(np.radians(FIELD))


def dots(img, p, size, colour, strength):
    L, i = np.zeros((N, N), np.float32), np.round(p).astype(int)
    i = i[(i >= 0).all(1) & (i < N).all(1)]
    np.add.at(L, (i[:, 1], i[:, 0]), strength)
    img += (gaussian_filter(L, size, truncate=4) * (2 * np.pi * size**2))[..., None] * np.array(colour, np.float32)


def lines(img, segments, blur, colour, strength, width):
    m = Image.new("L", (N, N))
    d = ImageDraw.Draw(m)
    for p, q in segments:
        d.line([tuple(p), tuple(q)], fill=255, width=width)
    img += (gaussian_filter(np.asarray(m, np.float32) / 255, blur) * strength)[..., None] * np.array(colour, np.float32)


def base():
    y, x = np.mgrid[0:N, 0:N]
    r = np.hypot(x - N / 2, y - N / 2) / N
    return np.array([0.030, 0.040, 0.066], np.float32) * (1.25 - 0.8 * r[..., None]).astype(np.float32)


def outline(img):
    for V in HULL.V:
        q = px(V.pts)
        s = q[ConvexHull(q).vertices]
        lines(img, list(zip(s, np.roll(s, -1, 0))), 1.6, (0.95, 0.62, 0.35), 0.55, 3)


def font(size, style):
    f = subprocess.run(["fc-match", "-f", "%{file}", f"Inter:style={style}"], capture_output=True, text=True).stdout
    return ImageFont.truetype(f, size)


def finish(img, title, text, name, tag=None, note=None, ready=False):
    im = img if ready else 1 - np.exp(-1.35 * np.clip(img, 0, None))
    im = Image.fromarray((np.clip(im, 0, 1) * 255).astype(np.uint8)).resize((1024, 1024), Image.LANCZOS)
    d = ImageDraw.Draw(im, "RGBA")
    bar = 1024 / FIELD * np.degrees(306.6 / np.linalg.norm(X, axis=1).mean())  # 1 billion light-years = 306.6 Mpc
    if note:  # dark plates behind the text, and the outline drawn sharply on top of the crowded picture
        for V in HULL.V:
            q = px(V.pts) * 1024 / N
            s = q[ConvexHull(q).vertices]
            d.line([tuple(p) for p in np.r_[s, s[:2]]], fill=(255, 150, 66, 255), width=6, joint="curve")
        d.rounded_rectangle([1024 - 60 - max(bar, 330), 905, 1010, 996], 14, fill=(8, 11, 18, 225))
        d.rounded_rectangle([20, 20, 640, 196], 14, fill=(8, 11, 18, 215))
    d.text((40, 36), title, font=font(52, "SemiBold"), fill=INK)
    d.text((40, 104), text, font=font(33, "Medium"), fill=SUB)
    d.line([(984 - bar, 972), (984, 972)], fill=SUB, width=4)
    d.text((984 - bar / 2, 958), "1 billion light-years", font=font(28, "Medium"), fill=SUB, anchor="mb")
    if tag:
        d.text((40, 972), tag, font=font(30, "SemiBold"), fill=(243, 200, 120), anchor="ls")
    if note:
        d.text((40, 150), note, font=font(27, "Medium"), fill=SUB)
    im.resize((512, 512), Image.LANCZOS).save(OUT / f"{name}.webp", "WEBP", quality=86, method=6)
    print(name, (OUT / f"{name}.webp").stat().st_size // 1024, "KB")


def clouds_around(img, v):  # clouds outside the arc's volume
    dots(img, px(v), 3.2, DIM, 0.55)
    dots(img, px(v), 9, DIM, 0.05)


def clouds_inside(img, v):
    dots(img, px(v), 5.2, (0.9, 0.97, 1), 1.5)
    dots(img, px(v), 18, BLUE, 0.40)


# 1. the arc as reported
Z = discovery_sightlines()
old = Z["ax"][in_view(Z["ax"])]
links = [(q[i], q[j]) for V in HULL.V for q in [px(V.X)] for i, j in V.pairs]
im = base()
clouds_around(im, old[cKDTree(X).query(old)[0] > 1])
lines(im, links, 2.0, GOLD, 0.75, 4)
lines(im, links, 14, GOLD, 0.9, 10)
dots(im, px(X), 5.5, (1, 0.95, 0.85), 1.6)
dots(im, px(X), 20, GOLD, 0.42)
finish(im, "The Giant Arc, as reported", "55 gas clouds in a chain", "1_reported")

# 2 and 3. new sightlines through the same volume
ra, de, _, _ = arc_members()
G = new_sightlines(near=vec(ra, de))
new = G["ax"]
inside, (found, expected) = HULL.inside(new), HULL.count(G)
outside = new[~inside & in_view(new)]
extra, rng = [], np.random.default_rng(12)  # simulated: the average number plus 130%, the extra clouds strewn along the chain
main = np.r_[np.ones(len(P[0]), bool), np.zeros(len(P[1]), bool)]
while len(extra) < round(2.3 * expected) - found:
    V = HULL.V[0] if main[rng.integers(len(X))] else HULL.V[1]
    a, b = V.pairs[rng.integers(len(V.pairs))]
    t = rng.random()
    p = V.X[a] * (1 - t) + V.X[b] * t + rng.normal(0, 13, 3)
    if HULL.inside(p[None])[0]:
        extra.append(p)
im = base()
outline(im)
clouds_around(im, outside)
clouds_inside(im, np.concatenate([new[inside], np.array(extra)]))
finish(im, "If the arc were real", f"new light should show {found + len(extra)} clouds", "2_if_real_simulated", tag="SIMULATED")
im = base()
outline(im)
clouds_around(im, outside)
clouds_inside(im, new[inside])
finish(im, "New light, same place", f"{found} clouds found, {expected:.0f} on an average sky", "3_new_light")

# 3b. our own search of DESI's public spectra (second round)
from own_gas import Search, package

G = package(Search(), near=vec(ra, de))
own, inside, (found, expected) = G["ax"], HULL.inside(G["ax"]), HULL.count(G)
seen = np.zeros((N, N), np.float32)
dots(seen[..., None], px(G["v"][in_view(G["v"])]), 16, (1.0,), 1.0)
im = base() + np.clip(1.2 - seen / np.median(seen[seen > 0]) * 6, 0, 1)[..., None] * np.array([0.05, 0.056, 0.068], np.float32)
outline(im)
clouds_around(im, own[~inside & in_view(own)])
clouds_inside(im, own[inside])
finish(im, "Our own search of the spectra", f"{found} clouds found, {expected:.0f} on an average sky", "7_own_search", tag="GREY: NO DESI SPECTRA YET")

# 4. DESI's luminous red galaxies in the same slice, all drawn alike; the grey part of the sky has no DESI galaxies yet
g = read_cat("desi/LRG_NGC_clustering.dat.fits", ZLO, ZHI)
v = PAPER.xyz(g["RA"], g["DEC"], g["Z"])
v = v[in_view(v)]
r = read_cat("desi/LRG_NGC_0_clustering.ran.fits", ZLO, ZHI)
r = vec(r["RA"], r["DEC"])
seen = np.zeros((N, N), np.float32)  # where the random points of the survey fall
dots(seen[..., None], px(r[in_view(r)]), 9, (1.0,), 1.0)
im = base() + np.clip(1.2 - seen / np.median(seen[seen > 0]) * 6, 0, 1)[..., None] * np.array([0.05, 0.056, 0.068], np.float32)
dots(im, px(v), 2.0, (1, 0.74, 0.6), 0.62)
dots(im, px(v), 7, (1, 0.5, 0.32), 0.03)
k = HULL.inside(v).sum()
finish(im, "DESI's galaxies there", f"{k:,} galaxies, 4.5% above average", "4_desi_galaxies", note="grey: sky not observed yet")

# 5 and 6. all groups on top of each other in the lensing map (weigh.py stack), same scale of size and of colour in both
S = [np.load(WORK / f"stack_{k}.npz") for k in range(1, 6)]
W = sum(s["weight"] for s in S)
M, claim = sum(s["out"] for s in S) / W, sum(s["claim"] for s in S) / W[0]
noise, number = M[1:].std(), sum(int(s["groups"]) for s in S)
print(
    f"stack of {number} groups: predicted peak {claim.max() / noise:.0f} times the noise, seen at the centre {M[0][118:138, 118:138].mean() / noise:+.1f}, largest anywhere {M[0].max() / noise:.1f}"
)
RAMP = np.array([[7, 9, 18], [26, 22, 52], [74, 34, 92], [142, 48, 92], [214, 88, 62], [250, 170, 84], [255, 244, 214]]) / 255.0


def mass(m, title, text, name, tag=None):
    big = lambda a: np.asarray(Image.fromarray(a.astype(np.float32)).resize((N, N), Image.BICUBIC))
    t = np.clip((big(m) / noise + 4) / (claim.max() / noise + 4), 0, 1) * (len(RAMP) - 1)
    im = np.stack([np.interp(t, np.arange(len(RAMP)), RAMP[:, k]) for k in range(3)], -1).astype(np.float32)
    e = Image.fromarray(((big(claim) > claim.max() / 2) * 255).astype(np.uint8)).filter(ImageFilter.FIND_EDGES)
    ring = gaussian_filter(np.asarray(e, np.float32) / 255, 1.6)
    im += (np.clip(ring * 2.2, 0, 1) * 0.8)[..., None] * np.array([1.0, 0.62, 0.3], np.float32)
    finish(np.clip(im, 0, 1), title, text, name, tag=tag, ready=True)


mass(claim + M[1], f"{number} giants, if they were real", "stacked: the extra mass they should have", "5_mass_if_real_simulated", tag="SIMULATED")
mass(M[0], f"{number} giants, weighed", "stacked: the mass that Planck's map shows", "6_mass_observed")
