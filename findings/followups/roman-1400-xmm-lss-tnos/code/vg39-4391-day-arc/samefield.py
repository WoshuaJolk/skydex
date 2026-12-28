"""Optional check for stars or galaxies fixed on the sky, using different dates.
Run after raw.py has populated a local cache of measured HDUs.
"""

from pathlib import Path
import sys
from astropy.io import fits
from astropy.wcs import WCS
import pandas as pd, numpy as np
from scipy.ndimage import map_coordinates
from scoring import base, read, summed
from raw import grid, phot
from compact import load_chips

v = Path("products")


def project(r, W, directions):
    return W.all_world2pix(directions, 0) + [r.regx, r.regy]


def stamp(record, center, W, img):
    y, x = np.mgrid[-36:37, -36:37]
    ra, de = center
    shift = -np.stack([x, y], axis=-1).reshape((-1, 2)) * 0.13
    rd = center + shift / [np.cos(np.deg2rad(de)) * 3600, 3600.0]
    xy = project(record, W, rd)
    pixel = np.rint(xy[len(xy) // 2]).astype(int)
    ix, iy = pixel
    cut = img[iy - 23 : iy + 24, ix - 23 : ix + 24].copy()
    assert cut.shape == (47, 47)
    p = xy - pixel + 23.0
    t = map_coordinates(cut, [p[:, 1], p[:, 0]], order=3, mode="nearest").reshape(
        x.shape
    )
    ring = (np.hypot(x, y) > 23) & (np.hypot(x, y) < 35)
    return (t - np.nanmedian(t[ring])) / record.sky


def main(cache):
    frames = []
    on_score = {}
    on_err = {}
    key = "final" if (base / "final_chips.csv").exists() else "pilot"
    table = pd.read_csv(base / (key + "_chips.csv"))
    model = load_chips()["psf"]
    psf = dict(zip(table.tile, model))
    for label in ["train", "check", "new", "repeat"]:
        if not (base / "profiles" / (label + ".csv")).exists():
            continue
        m, a, z, w = read(label, np.load(Path("products") / (label + ".npz")))
        j = list(a["labels"]).index("offset-1.2")
        frames.append(m)
        for k, r in enumerate(m.itertuples()):
            on_score[r.tile] = z[k, j]
            on_err[r.tile] = 1 / w[k, j]
    d = pd.concat(frames, ignore_index=True)

    def file(r):
        return cache / (r.tile + ".fits")

    W = {r.tile: WCS(fits.getheader(file(r), 1)) for r in d.itertuples()}
    rows = []
    on = []
    off = []
    dd = []
    ww = []
    for r in d[d.step != "repeat"].sort_values("date").itertuples():
        center = np.array([r.selected_ra, r.selected_de])
        cand = []
        for b in d.itertuples():
            if (
                r.date == b.date
                or abs(b.selected_ra - center[0]) > 0.42
                or abs(b.selected_de - center[1]) > 0.42
            ):
                continue
            x, y = project(b, W[b.tile], [center])[0]
            edge = 0.263 * min(x, y, 2045.0 - x, 4093.0 - y)
            dist = (
                np.hypot(
                    (b.selected_ra - center[0]) * np.cos(np.deg2rad(center[1])),
                    b.selected_de - center[1],
                )
                * 3600.0
            )
            if edge < 8.5 or dist < 9.0:
                continue
            cand.append((b.band != r.band, -edge, b.tile, b))
        if not cand:
            continue
        b = min(cand)[-1]
        offimg = fits.getdata(file(b), 1).astype("f4")
        onimg = fits.getdata(file(r), 1).astype("f4")
        X = stamp(r, center, W[r.tile], onimg)
        Y = stamp(b, center, W[b.tile], offimg)
        on.append(X)
        off.append(Y)
        rd = center + grid() / [np.cos(np.deg2rad(center[1])) * 3600, 3600.0]
        coords = project(b, W[b.tile], rd)
        F, E, _ = phot(
            offimg, psf[b.tile], *coords.T, b.sky, np.nanmedian(offimg[::9, ::9])
        )
        z = (F / E - b.med) / b.noise_scale
        e = E * b.noise_scale / b.weight_adu
        v1, v2 = on_err[r.tile], e
        total = np.hypot(v1, v2)
        diff = (on_score[r.tile] * v1 - z * v2) / total
        dd.append(diff)
        ww.append(1.0 / total)
        rows.append(
            dict(
                date=r.date,
                tile=r.tile,
                band=r.band,
                ref=b.tile,
                ref_band=b.band,
                same_filter=r.band == b.band,
                score=on_score[r.tile][0],
                background=z[0],
                difference=diff[0],
            )
        )
    return pd.DataFrame(rows), np.stack(on), np.stack(off), np.stack(dd), np.stack(ww)


def analyze(q, z, w):
    rows = []
    for name, mask in [
        ("all", np.ones(len(q), bool)),
        ("same_filter", q.same_filter.values),
    ]:
        if not mask.any():
            continue
        s, n, d, p, ok = summed(q[mask], z[mask, None], w[mask, None])
        high = np.max(abs(s[ok])) if ok.sum() else np.nan
        rows.append(
            dict(
                kind=name,
                score=s[0, 0],
                count=n[0, 0],
                days=d[0, 0],
                positive=p[0, 0],
                nctrl=ok.sum(),
                maximum=high,
            )
        )
    return pd.DataFrame(rows)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python samefield.py <cache_directory>")
    q, x, y, z, w = main(Path(sys.argv[1]))
    q.to_csv(v / "pairs.csv", index=False)
    np.savez_compressed(
        v / "samefield.npz", on=x, off=y, z=z.astype("f4"), w=w.astype("f4")
    )
    stats = analyze(q, z, w)
    stats.to_csv(v / "paired_stats.csv", index=False)
    print(q.round(2).to_string(index=False))
    print(stats.round(3).to_string(index=False))
