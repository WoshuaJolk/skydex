"""Measure stationary light in OmegaCAM at another date in the same band.

The original archived chips can be streamed again by SHA, one at a time.
A single position may have multiple correlated references. Preserve each.
"""

from omega_cache import read_chip, coordinates, basis
from omega_source import *
from omega_score import fitone, cal, grid
from astropy.wcs import WCS

off = folder / "ref"
off.mkdir(exist_ok=True)


def make(r, tasks, table):
    key = detector(r)
    path = raw / (key + ".fits")
    h, im, valid, meta = read_chip(r, path)
    with np.load(cal / (key + ".npz")) as x:
        n = int(x["N"])
        G = x["G"]
        psf = x["psf"]
    w = WCS(h)

    def loc(q):
        p = w.all_world2pix(np.atleast_2d(q), 0)
        return p + basis(p, n) @ G

    rows = []
    scores = []
    small = []
    masks = []
    for j, row in tasks.reset_index(drop=True).iterrows():
        u = table[row.on]
        base = np.array([u.predra, u.predde])
        sc = np.array([np.cos(np.deg2rad(u.predde)), 1.0]) * 3600.0
        offset = loc(base)[0]
        J = (loc(base + np.eye(2) / sc) - loc(base - np.eye(2) / sc)) * 0.5
        x, y = np.rint(offset).astype(int)
        m = min(x - 48, 2095 - x, y - 100, 4099 - y)
        a = 180
        X, Y = np.meshgrid(np.arange(x - a, x + a + 1), np.arange(y - a, y + a + 1))
        inside = (X >= 48) & (X < 2096) & (Y >= 100) & (Y < 4100)
        Y = np.clip(Y, 0, 4199)
        X = np.clip(X, 0, 2143)
        raw0 = im[Y, X]
        mask = valid[Y, X] & inside
        attrs = dict(
            raw=raw0,
            mask=mask,
            ctr=offset - np.array([x, y]) + a,
            J=J,
            psf=psf,
            cov=np.array([[u.cee, u.cen], [u.cen, u.cnn]]),
            trail=np.array([u.east_trail, u.north_trail]),
            sigma=meta["sigma"],
        )
        sn, c = fitone(attrs, grid(), "main")
        score = sn * c["scatter"]
        scores.append(score)
        small.append(raw0[a - 24 : a + 25, a - 24 : a + 25])
        masks.append(mask[a - 24 : a + 25, a - 24 : a + 25])
        rows.append(
            dict(**row.to_dict(), off_x=offset[0], off_y=offset[1], dist=m, j=j, **c)
        )
    file = off / (key + ".npz")
    pd.DataFrame(rows).to_csv(file.with_suffix(".csv"), index=False)
    np.savez_compressed(file, score=scores, small=small, mask=masks)
    probe = np.load(file)
    assert np.array_equal(probe["score"], np.stack(scores), equal_nan=True)
    assert (
        digest(path.read_bytes())
        == json.loads((folder / "receipt" / (key + ".json")).read_bytes())["sha256"]
    )
