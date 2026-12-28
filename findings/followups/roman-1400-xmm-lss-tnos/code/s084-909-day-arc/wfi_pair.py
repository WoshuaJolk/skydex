"""Aperture photometry and a same-sky test for four archived WFI F213 images.

Evaluate the moving prediction at actual detector coordinates on each image.
At each expected position measure the same aperture in both other images
about five hours before or after. The two off-date apertures can overlap.
Use the translated four-image pattern as a unit throughout.
"""

from pathlib import Path
import numpy as np, pandas as pd, json
from wfi_transform import mapper
from scipy.optimize import least_squares
from astropy.time import Time
from wfi_source import out as parent

SEC = 180 * 3600 / np.pi


def grid():
    u = np.arange(-8.0, 8.001, 0.5)
    g = np.stack(np.meshgrid(u, u), axis=-1).reshape(-1, 2)
    rr = np.linalg.norm(g, axis=1)
    return np.vstack([np.zeros((1, 2)), g[(rr >= 0.75) & (rr <= 8.0)]])


def record(r, ref):
    path = parent / (r.id + "-" + r.exposure + ".npz")
    z = np.load(path)
    h = int(z["h"])
    origin = np.array([z["x"], z["y"]]).astype(float)
    fn = mapper(parent / (r.exposure + "_cal.asdf.MAST"))
    sc = np.array([3600.0 * np.cos(np.deg2rad(ref[1])), 3600.0])

    def v(pos):
        return (np.stack(fn(pos[..., 0], pos[..., 1]), axis=-1) - ref) * sc

    J = (v(origin + np.eye(2)) - v(origin - np.eye(2))) * 0.5
    obs = dict(
        exposure=r.exposure,
        filter=r.band,
        visit=r.visit,
        mjd=r.mjd_utc_mid,
        x=float(origin[0]),
        y=float(origin[1]),
        ra=r.ra_deg,
        dec=r.dec_deg,
        area=float(z["area"]),
        exposure_sec=float(z["exposure"]),
        conv=float(z["photmjsr"]),
    )
    obs["area_gwcs"] = abs(np.linalg.det(J)) / SEC**2
    obs["nJy_per_rate"] = float(z["photmjsr"]) * obs["area_gwcs"] * 1.0e15
    eastnorth = ([r.ra_deg, r.dec_deg] - ref) * sc

    def transform(coords):
        inv = np.linalg.inv(J)
        pred = origin + (coords - v(origin)) @ inv
        for j in range(3):
            pred += (coords - v(pred)) @ inv
        delta = np.max(np.abs(v(pred) - coords))
        if delta > 0.0002:
            raise ValueError("GWCS inversion")
        return pred - origin + h

    im = z["data"].astype(float)
    er = z["err"].astype(float)
    ok = (
        np.isfinite(im) & np.isfinite(er) & (er > 0) & (((z["dq"] | z["dq2"]) & 1) == 0)
    )
    return obs, im, er, ok, eastnorth, transform


def pixels(data, pts):
    obs, im, er, valid, _, _ = data
    y, x = np.mgrid[-8:9, -8:9].reshape(2, -1)
    p = np.rint(pts).astype(int)
    X = p[:, 0, None] + x
    Y = p[:, 1, None] + y
    inside = (X >= 0) & (Y >= 0) & (X < im.shape[1]) & (Y < im.shape[0])
    pX = np.clip(X, 0, im.shape[1] - 1)
    pY = np.clip(Y, 0, im.shape[0] - 1)
    ok = inside & valid[pY, pX]
    e = er[pY, pX]
    d = im[pY, pX]
    rr = np.hypot(X - pts[:, 0, None], Y - pts[:, 1, None])
    ann = ok & (rr >= 5.0) & (rr < 8.0)
    use = ann.sum(1) > 55
    bg = np.full(len(d), np.nan)
    bg[use] = np.nanmedian(np.where(ann[use], d[use], np.nan), axis=1)
    return rr, ok, use, (d - bg[:, None]) * obs["nJy_per_rate"], e * obs["nJy_per_rate"]


def samples(data, rad=2.4):
    rr, ok, use, D, e = data
    ap = np.clip(rad + 0.50 - rr, 0.0, 1.0)
    good = (np.sum(np.where(ok, ap, 0.0), axis=1) >= 0.90 * ap.sum(1)) & use
    f = np.where(good, np.where(ok, D * ap, 0.0).sum(1), np.nan)
    se = np.where(good, np.sqrt(np.where(ok, (e * ap) ** 2, 0.0).sum(1)), np.nan)
    return np.c_[f, se]


def reference(a):
    t = a[1:][np.isfinite(a[1:])]
    center = np.median(t)
    sd = 1.482602218 * np.median(abs(t - center))
    x = (a - center) / sd
    ctrl = (t - center) / sd
    return dict(
        source=a[0],
        median=center,
        scatter=sd,
        z=x[0],
        n=len(ctrl),
        min_ctrl=ctrl.min(),
        max_ctrl=ctrl.max(),
        exceed=int(sum(np.abs(ctrl) >= abs(x[0]))),
    )


def compare(name="S084", verbose=False):
    q = pd.read_csv(parent / (name + "-frozen-wfi.csv"))
    q = q[q.inside & q.band.eq("F213")].sort_values("tdb").reset_index(drop=True)
    assert len(q) == 4 and 4.9 < (q.tdb.iloc[2] - q.tdb.iloc[0]) * 24 < 5.2
    ref = q[["ra_deg", "dec_deg"]].mean().values
    data = [record(r, ref) for r in q.itertuples(index=False)]
    title = parent / (name + "-paired-f213")
    pd.DataFrame([d[0] for d in data]).to_csv(
        str(title) + "-calibration.csv", index=False
    )
    off = grid()
    n = len(off)
    loc = np.array([d[4] for d in data])
    pts = (off[None] + loc[:, None, :]).reshape((-1, 2))
    Z = []
    for item in data:
        detector = item[-1](pts)
        field = pixels(item, detector)
        Z.append(
            np.stack([samples(field, r) for r in [2.4, 1.6, 3.5]]).reshape(3, 4, n, 2)
        )
    raw = np.stack(Z)  # detector, aperture, sky-track, translation, flux/error
    results = []
    tables = []
    controls = []
    i = np.arange(4)
    for j, r in enumerate([2.4, 1.6, 3.5]):
        central = raw[i, j, i, :, 0]
        equal = raw[(i + 2) % 4, j, i, :, 0]
        other = raw[(i + 2) % 4 ^ 1, j, i, :, 0]
        both = (equal + other) * 0.5
        for detector in [0, 1, 2, 3]:
            tables.append(
                dict(
                    radius=r,
                    exposure=q.exposure.iloc[detector],
                    on=central[detector, 0],
                    off_same=equal[detector, 0],
                    off_other=other[detector, 0],
                    paired=(central - both)[detector, 0],
                    error=raw[detector, j, detector, 0, 1],
                )
            )
        # Evaluate the same complete tracks for on, off and difference diagnostics.
        complete = np.isfinite(central + both).all(0)
        assert complete[0]
        t = pd.DataFrame(
            dict(radius=r, east=off[:, 0], north=off[:, 1], usable=complete)
        )
        for key, z in [
            ("direct", central),
            ("off", both),
            ("paired", central - both),
            ("same_detector", central - equal),
            ("other_detector", central - other),
            ("first", (central - both)[:2]),
            ("last", (central - both)[2:]),
        ]:
            values = np.where(complete, z.mean(0), np.nan)
            t[key] = values
            res = reference(values)
            results.append(dict(radius=r, group=key, **res))
        controls.append(t)
    summary = pd.DataFrame(results)
    summary.to_csv(str(title) + "-results.csv", index=False)
    tab = pd.DataFrame(tables)
    tab.to_csv(str(title) + "-phot.csv", index=False)
    pd.concat(controls).to_csv(
        str(title) + "-translations.csv", index=False, float_format="%.8g"
    )
    print("separation arcsec", np.linalg.norm(loc[2:].mean(0) - loc[:2].mean(0)))
    print((tab if verbose else tab[tab.radius == 2.4]).round(3).to_string(index=False))
    print(
        (
            summary
            if verbose
            else summary[(summary.radius == 2.4) | (summary.group == "paired")]
        )
        .round(3)
        .to_string(index=False)
    )


if __name__ == "__main__":
    compare()
