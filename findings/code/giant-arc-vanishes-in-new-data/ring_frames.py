"""Two pictures of the Giant Ring's place, in the plane in which its authors drew it: the clouds they plotted, and clouds they never used.
usage: python ring_frames.py OUTPUT_FOLDER"""
import subprocess
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter
from rings import *
import giant_ring
from lib import _in_box

N, WIDTH = 1536, 1500.0  # pixels, Mpc
OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
A, LO, HI, CLAIM = volumes()["Giant Ring"]
INK, SUB, DIM = (243, 244, 248), (176, 184, 200), (0.45, 0.52, 0.66)
GOLD, BLUE = (1.0, 0.66, 0.28), (0.36, 0.68, 1.0)
px = lambda q: np.stack([N / 2 + (q[:, 0] - A.x) * N / WIDTH, N * 0.515 - (q[:, 1] - A.y) * N / WIDTH], 1)


def dots(img, p, size, colour, strength):
    L, i = np.zeros((N, N), np.float32), np.round(p).astype(int)
    i = i[(i >= 0).all(1) & (i < N).all(1)]
    np.add.at(L, (i[:, 1], i[:, 0]), strength)
    img += (gaussian_filter(L, size, truncate=4) * (2 * np.pi * size**2))[..., None] * np.array(colour, np.float32)


def frame(clouds, inside, colour, title, text, name):
    y, x = np.mgrid[0:N, 0:N]
    img = np.array([0.030, 0.040, 0.066], np.float32) * (1.25 - 0.8 * (np.hypot(x - N / 2, y - N / 2) / N)[..., None]).astype(np.float32)
    t, m = np.linspace(0, 2 * np.pi, 721), Image.new("L", (N, N))
    band = []
    for s in (A.half, -A.half):
        p, q = (A.a + s) * np.cos(t), (A.b + s) * np.sin(t)
        band.append([tuple(v) for v in px(np.stack([A.x + p * np.cos(A.t) - q * np.sin(A.t), A.y + p * np.sin(A.t) + q * np.cos(A.t)], 1))])
    fill, d = Image.new("L", (N, N)), ImageDraw.Draw(m)
    f = ImageDraw.Draw(fill)
    f.polygon(band[0], fill=255)
    f.polygon(band[1], fill=0)
    for b in band:
        d.line(b, fill=255, width=3)
    img += (gaussian_filter(np.asarray(m, np.float32) / 255, 1.6) * 0.55)[..., None] * np.array((0.95, 0.62, 0.35), np.float32)
    img += (np.asarray(fill, np.float32) / 255 * 0.035)[..., None] * np.array((0.95, 0.62, 0.35), np.float32)
    p = px(clouds)
    dots(img, p[~inside], 3.2, DIM, 0.55)
    dots(img, p[inside], 5.2, (1, 0.95, 0.85) if colour is GOLD else (0.9, 0.97, 1), 1.5)
    dots(img, p[inside], 18, colour, 0.42)
    im = Image.fromarray((np.clip(1 - np.exp(-1.35 * np.clip(img, 0, None)), 0, 1) * 255).astype(np.uint8)).resize((1024, 1024), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    font = lambda s, w: ImageFont.truetype(subprocess.run(["fc-match", "-f", "%{file}", f"Inter:style={w}"], capture_output=True, text=True).stdout, s)
    d.rectangle([0, 0, 1024, 156], fill=(8, 11, 18))
    d.text((40, 36), title, font=font(52, "SemiBold"), fill=INK)
    d.text((40, 104), text, font=font(33, "Medium"), fill=SUB)
    bar = 306.6 * 1024 / WIDTH  # 1 billion light-years
    d.rounded_rectangle([984 - 330, 905, 1010, 996], 14, fill=(8, 11, 18))
    d.line([(984 - bar, 972), (984, 972)], fill=SUB, width=4)
    d.text((984 - bar / 2 - 30, 958), "1 billion light-years", font=font(28, "Medium"), fill=SUB, anchor="mb")
    im.resize((512, 512), Image.LANCZOS).save(OUT / f"{name}.webp", "WEBP", quality=86, method=6)
    print(name, (OUT / f"{name}.webp").stat().st_size // 1024, "KB")


R = {r["volume"]: r for r in csv_rows(TAB / "rings_repaired.csv")}["Giant Ring"]
P = giant_ring.paper_clouds()
i = A.inside(P)
frame(A.flat(P), i, GOLD, "The Giant Ring, as reported", f"{i.sum()} gas clouds, 67 on an average sky", "ring_reported")
S = samples(LO, HI)
T = read_table("ring_clouds.csv")
pv, pz = vec(*(np.array([float(r[k]) for r in T]) for k in ("ra", "dec"))), np.array([float(r["z"]) for r in T])
a = 2.0 / 206265
G = S["left out"]
used = np.isfinite(cKDTree(np.c_[pv, pz * a / 0.004]).query(np.c_[G["v"][G["ap"]], G["az"] * a / 0.004], distance_upper_bound=a, p=np.inf)[0])
Q = np.concatenate([S["DESI"]["ax"], G["ax"][~used]])
ra, de = radec(Q)
Q = Q[_in_box(ra, de, (180, 250, 30, 60))]  # the field of the paper's figure
i = A.inside(Q)
assert i.sum() == int(R["found"])
frame(A.flat(Q), i, BLUE, "Clouds its authors never used", f"{i.sum()} found, {float(R['expected']):.0f} on an average sky, {float(R['if_real']):.0f} if real", "ring_new_light")
