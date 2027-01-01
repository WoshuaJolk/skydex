"""Numbers behind the chart (chart.csv) and the sky cutouts of sector 38, cycle -23 (north up, east left, real TESS pixels)."""
import csv, json, os
import numpy as np
from PIL import Image
import orbit as O
import phot as H

HERE = os.path.dirname(os.path.abspath(__file__))
SLUG = os.path.basename(HERE)
ASSETS = os.path.join(HERE, "..", "..", "assets", SLUG)
p = np.load(os.path.join(HERE, "best.npy"))
dB = O.phases(p)["dB"]


def curves(kind, width=.5):
    """Percent of light missing against hours from mid-eclipse, with each event's fitted level removed."""
    D, F = O.read()
    out = {}
    for d in D:
        s, k, c = d["key"]
        if k != kind:
            continue
        f = p[10 + O.SEC.index(s)]
        m = O.smeared(p, d["t"], d["w"]) * f
        B = np.stack([np.ones(len(m)), d["t"] - d["t"].mean()], -1)
        y = d["y"] - B @ np.linalg.lstsq(B, d["y"] - m, rcond=None)[0]
        h = (d["t"] - p[0] - c * p[1] - (dB if k == "B" else 0)) * 24
        b = np.round(h / width) if width else np.arange(len(h))
        out[s, c] = np.array([(h[b == v].mean(), -100 * y[b == v].mean() / f, (b == v).sum()) for v in np.unique(b)])
    return out


def cutouts():
    z = H.load(38)
    h = (z["t"] - p[0] + 23 * p[1] - dB) * 24
    sky = np.median(z["F"][:, np.hypot(H.xx - z["x"], H.yy - z["y"]) > 4], 1)
    F = z["F"] - sky[:, None, None]
    before, middle = np.median(F[(h > 13) & (h < 22)], 0), np.median(F[np.abs(h) < 1.5], 0)
    n, fov = 512, 210.0
    g = (np.arange(n) + .5) / n - .5
    east, north = np.meshgrid(-g * fov, -g * fov)                   # arcsec, column 0 is east, row 0 is north
    ra = H.RA + east / 3600 / np.cos(np.radians(H.DEC))
    px, py = z["w"].all_world2pix(ra.ravel(), (H.DEC + north / 3600).ravel(), 0)
    i, j = np.clip(np.round(py), 0, 14).astype(int), np.clip(np.round(px), 0, 14).astype(int)
    os.makedirs(ASSETS, exist_ok=True)
    top = before[np.hypot(H.xx - z["x"], H.yy - z["y"]) < 1.5].max()          # full scale = this star outside eclipse; brighter neighbours saturate
    for name, im, lo, hi in (("outside", before, 0, top), ("middle", middle, 0, top), ("lost", before - middle, -5, (before - middle).max())):
        v = np.clip((im - lo) / (hi - lo), 0, 1) ** .8
        Image.fromarray((v[i, j].reshape(n, n) * 255).astype(np.uint8)).save(os.path.join(ASSETS, name + ".webp"), lossless=True)


if __name__ == "__main__":
    C = curves("B")
    x = np.round(np.arange(-14, 14.01, .25), 2)
    model = -100 * O.lost(p, p[0] + dB + x / 24)
    cols = {38: "sector_38", 65: "sector_65", 12: "sector_12", 103: "sector_103"}
    with open(os.path.join(HERE, "chart.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["hours", *cols.values(), "model"])
        for (s, c), v in C.items():
            for h, y, n in v:
                if abs(h) <= 14:
                    w.writerow([round(h, 2), *[round(y, 2) if k == s else "" for k in cols], ""])
        for h, y in zip(x, model):
            w.writerow([h, "", "", "", "", round(float(y), 2)])
    cutouts()
