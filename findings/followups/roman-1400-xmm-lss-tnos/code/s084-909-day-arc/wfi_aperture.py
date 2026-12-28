"""A fixed-position audit of late public WFI imaging for R1400-S084.
These observations are never fed back to the orbital fit. Pass 73 F129 is a
positive control. Flux units are the original count rates within the aperture.
"""

from pathlib import Path
import numpy as np, pandas as pd
from wfi_transform import mapper
from scipy.optimize import least_squares
from astropy.time import Time
from wfi_source import manifest, out as parent


def sky_grid():
    u = np.arange(-4.5, 4.501, 0.5)
    g = np.stack(np.meshgrid(u, u), axis=-1).reshape(-1, 2)
    rr = np.linalg.norm(g, axis=1)
    return np.vstack([np.zeros((1, 2)), g[(rr >= 0.75) & (rr <= 4.5)]])


def sky2xy(r, z):
    h = int(z["h"])
    ref = np.array([z["x"], z["y"]]).astype(float)
    fn = mapper(parent / (r.exposure + "_cal.asdf.MAST"))
    rd = np.array([r.ra_deg, r.dec_deg])
    sc = np.array([3600.0 * np.cos(np.deg2rad(rd[1])), 3600.0])

    def v(pos):
        return (np.stack(fn(pos[..., 0], pos[..., 1]), axis=-1) - rd) * sc

    J = (v(ref + np.eye(2)) - v(ref - np.eye(2))) * 0.5
    inv = np.linalg.inv(J)
    eastnorth = sky_grid()
    pred = ref + (eastnorth - v(ref)) @ inv
    for j in range(3):
        pred += (eastnorth - v(pred)) @ inv
    assert np.max(np.abs(v(pred) - eastnorth)) < 0.0002
    return pred - ref + h, J


def measure(r, z):
    pts, J = sky2xy(r, z)
    y, x = np.mgrid[-8:9, -8:9].reshape(2, -1)
    p = np.rint(pts).astype(int)
    X = p[:, 0, None] + x
    Y = p[:, 1, None] + y
    im = z["data"].astype(float)
    er = z["err"].astype(float)
    inside = (X >= 0) & (Y >= 0) & (X < im.shape[1]) & (Y < im.shape[0])
    pX = np.clip(X, 0, im.shape[1] - 1)
    pY = np.clip(Y, 0, im.shape[0] - 1)
    dq = z["dq"][pY, pX].astype(np.uint64)
    dq2 = z["dq2"][pY, pX].astype(np.uint64)
    e = er[pY, pX]
    D = im[pY, pX]
    ok = inside & np.isfinite(D) & np.isfinite(e) & (e > 0) & (((dq | dq2) & 1) == 0)
    rr = np.hypot(X - pts[:, 0, None], Y - pts[:, 1, None])
    ann = ok & (rr >= 5.0) & (rr < 8.0)
    bg = np.nanmedian(np.where(ann, D, np.nan), axis=1)
    ap = np.maximum(0.0, np.minimum(1.0, 2.90 - rr))
    good = (np.sum(np.where(ok, ap, 0.0), axis=1) >= 0.90 * ap.sum(1)) & (
        ann.sum(1) > 55
    )
    f = np.where(good, np.where(ok, (D - bg[:, None]) * ap, 0.0).sum(1), np.nan)
    se = np.where(good, np.sqrt(np.where(ok, (e * ap) ** 2, 0.0).sum(1)), np.nan)
    ctr = f[1:][good[1:]]
    med = np.median(ctr) if len(ctr) else np.nan
    sigma = np.median(abs(ctr - med)) * 1.482602 if len(ctr) else np.nan
    zp = (f - med) / sigma
    ind0 = rr[0] < 2.4
    count = int(ok[0, ind0].sum())
    c = dict(
        exposure=r.exposure,
        visit=r.visit,
        filter=r.band,
        utc=r.mjd_utc_mid,
        x=float(pts[0, 0] + z["x"] - z["h"]),
        y=float(pts[0, 1] + z["y"] - z["h"]),
        valid=bool(good[0]),
        goodpix=count,
        npix=int(ind0.sum()),
        dq=int(np.bitwise_or.reduce(dq[0, ind0])),
        dq2=int(np.bitwise_or.reduce(dq2[0, ind0])),
        sky=bg[0],
        rate=f[0],
        formal=se[0],
        nctrl=len(ctr),
        med=med,
        spread=sigma,
        S=zp[0],
        s_formal=(f[0] - med) / se[0],
        ctrl_exceeds=int((abs(ctr - med) >= abs(f[0] - med)).sum()) if good[0] else -1,
    )
    inner = ok[0] & (rr[0] < 4.0)
    if inner.sum() > 24:
        v = D[0, inner] - bg[0]
        u = X[0, inner] - pts[0, 0]
        w = Y[0, inner] - pts[0, 1]

        def fun(a):
            A, b, c, s, h = a
            return A * np.exp(-0.5 * ((u - b) ** 2 + (w - c) ** 2) / s**2) + h - v

        a = least_squares(
            fun,
            [max(np.max(v), 0.01), 0.0, 0.0, 0.82, 0.0],
            bounds=([0.0, -1.0, -1.0, 0.35, -np.inf], [np.inf, 1.0, 1.0, 2.0, np.inf]),
        )
        shift = a.x[1:3] @ J
        c.update(
            fitdx=a.x[1], fitdy=a.x[2], east=shift[0], north=shift[1], fitwidth=a.x[3]
        )
    return c, zp


def run(k="S084"):
    d = manifest()
    d = d[d.on]
    rows = []
    arrays = []
    for r in d.itertuples(index=False):
        g = parent / (r.id + "-" + r.exposure + ".npz")
        if not g.exists():
            continue
        c, z = measure(r, np.load(g))
        rows.append(c)
        arrays.append(z)
    q = pd.DataFrame(rows)
    q.to_csv(parent / (k + "-apertures.csv"), index=False)
    if not len(q):
        return
    print(
        q[
            [
                "exposure",
                "goodpix",
                "npix",
                "dq",
                "dq2",
                "nctrl",
                "S",
                "s_formal",
                "ctrl_exceeds",
                "east",
                "north",
            ]
        ]
        .round(4)
        .to_string(index=False)
    )
    a = np.stack(arrays)
    for (visit, band), h in q.groupby(["visit", "filter"]):
        v = a[h.index]
        n = np.isfinite(v).sum(0)
        if n[0] == 0:
            continue
        s = np.nansum(np.clip(v, -5.0, 5.0), axis=0) / np.maximum(1, n) ** 0.5
        null = s[(np.arange(len(s)) > 0) & (n == n[0])]
        if len(null):
            print(
                visit,
                band,
                n[0],
                round(s[0], 3),
                len(null),
                round(max(abs(null)), 3),
                int((abs(null) >= s[0]).sum()),
            )
    np.savez_compressed(parent / (k + "-apertures.npz"), S=a, offset=sky_grid())


if __name__ == "__main__":
    run()
