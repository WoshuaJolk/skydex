"""Optional raw-image rerun. Use a scratch working directory."""

from pathlib import Path
import json, hashlib, sys, subprocess, requests, os
from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context
import pandas as pd, numpy as np
from export import save_tables

base = Path(__file__).resolve().parent
source = base.parents[3] / "code" / "s44-01-decam-webb-tno"
sys.path.insert(0, str(source))
tab = pd.read_csv(base / "blind.csv")
sci = tab.query('test=="trial"').reset_index(drop=True)
used = pd.read_csv(base / "used.csv")


def fetch():
    cache = Path("cache")
    cache.mkdir(exist_ok=True)
    for line in (base / "manifest.jsonl").read_text().splitlines():
        row = json.loads(line)
        path = cache / row["file"]
        if not path.exists():
            res = requests.get(row["uri"], timeout=180)
            res.raise_for_status()
            path.write_bytes(res.content)
        if hashlib.sha256(path.read_bytes()).hexdigest() != row["sha256"]:
            raise ValueError(f"Check archived file {path} before continuing")


def one(i):
    import fixed44 as fx
    from matching import diff, mad, fitsio, ndi

    r = next(sci.iloc[[i]].itertuples())
    p = used.iloc[i]
    key = r.key + "-" + str(r.hdu)
    assert p.key == key

    def score(ref, folder):
        path = folder / (key + ".npz")
        if not path.exists():
            fx.fixed(r, ref=ref, save=folder)
        with np.load(path) as x:
            return np.stack([x["sc"], x["alt"]])

    first = score(p.ref, fx.hold)
    second = None if pd.isna(p.ref2) else score(p.ref2, Path("alternate"))
    center = np.array([r.pra, r.pde])
    scale = np.array([3600 * np.cos(np.deg2rad(r.pde)), 3600])
    mid = sci.loc[sci.date == r.date, ["pra", "pde"]].mean().to_numpy()
    offsets = fx.shifts[None, :, :] + np.arange(3)[:, None, None] * (
        (mid - center) * scale
    )
    offsets = np.concatenate((offsets, [fx.shifts + [p.ground_e, p.ground_n]]))
    template = Path("cache") / (p.ref + "-" + str(r.hdu) + ".fits")
    with fitsio.FITS(str(template), "r") as f, fitsio.FITS(str(fx.path(r)), "r") as g:
        sub, _, tpl, w, _, _ = diff(f, g, 1, idx=1)
        x, y = w.all_world2pix(offsets.reshape(-1, 2) / scale + center, 0).T
        ok = (x >= 15) & (y >= 15) & (x < sub.shape[1] - 15) & (y < sub.shape[0] - 15)
        ok[ok] &= tpl[np.rint(y[ok]).astype(int), np.rint(x[ok]).astype(int)] != 0
        a = ndi.map_coordinates(sub, [y, x], order=1, cval=np.nan)
        a[~ok] = np.nan
        a = a.reshape(4, -1)
        loc, sd = np.nanmedian(a[0]), mad(a[0])
        z = (a - loc) / sd
        np.testing.assert_allclose(z[0], first[0], atol=1.0e-4)
        iy, ix = np.mgrid[-32:33, -32:33]
        v = np.stack([-ix.ravel(), iy.ravel()], axis=1) * 0.125
        X, Y = w.all_world2pix(v / scale + center, 0).T
        stamp = ndi.map_coordinates(sub, [Y, X], order=1, cval=np.nan)
        stamp[ndi.map_coordinates(tpl, [Y, X], order=0, cval=0) == 0] = np.nan
        stamp = (stamp.reshape(iy.shape) - loc) / sd
    return first, second, z, stamp


if __name__ == "__main__":
    assert Path.cwd() != base, "Choose a scratch directory"
    fetch()
    subprocess.run(
        [
            "g++",
            "-O3",
            "-march=native",
            "-std=c++17",
            "-shared",
            "-fPIC",
            str(source / "image.cpp"),
            "-o",
            "image.so",
        ],
        check=True,
    )
    Path("alternate").mkdir(exist_ok=True)
    import fixed44 as fx

    with ProcessPoolExecutor(
        max_workers=int(os.environ.get("WORKERS", "1")), mp_context=get_context("spawn")
    ) as pool:
        rows = list(pool.map(one, range(len(sci))))
    keys = used.key.to_numpy(dtype=str)
    a = np.stack([x[0] for x in rows])
    b = np.stack([x[1] for x in rows if x[1] is not None])
    z = np.stack([x[2] for x in rows])
    im = np.stack([x[3] for x in rows])
    tests = np.clip(z[:, :3], -4, 4)
    tests = np.where(np.isfinite(tests).all(1)[:, None, :], tests, np.nan)
    np.savez(
        "new-controls.npz",
        scores=a,
        days=sci.date.to_numpy(dtype=str),
        shifts=fx.shifts,
        keys=keys,
    )
    np.savez("reference.npz", scores=b, keys=keys[used.ref2.notna()])
    np.savez("motion.npz", values=tests, keys=sci.key.to_numpy(dtype=str))
    np.savez(
        "orbit-compare.npz",
        keys=keys,
        group=sci.pair.to_numpy(),
        mjd=sci.mjd.to_numpy(),
        im=im,
        z=z[:, [0, 3]],
    )
    save_tables(Path.cwd(), Path.cwd())
