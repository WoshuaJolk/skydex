"""Repeat the independent aperture check and same-sky comparisons.
Run after rebuild.py in the same cache directory. Reference photons can enter
several comparisons. The translated grids preserve this reuse.
"""

from rebuild import *
import rebuild as rb
from flux import summarize_fit


def scatter(x, axis=0):
    return 1.4826022 * np.nanmedian(
        np.abs(x - np.nanmedian(x, axis=axis, keepdims=True)), axis=axis
    )


def readchip(tile, ra, de):
    with fits.open(cache / (tile + ".fits")) as f:
        a = f[1].data
        w = WCS(f[1].header)
        coords = [ra, de] + grid() / [3600.0 * np.cos(np.deg2rad(de)), 3600.0]
        xy = w.all_world2pix(coords, 0)
        x, y = xy.T
        xx, yy = np.rint(x).astype(int), np.rint(y).astype(int)
        ny, nx = a.shape
        ok = (xx >= 11) & (xx < nx - 11) & (yy >= 11) & (yy < ny - 11)
        v, u = np.mgrid[-11:12, -11:12].reshape(2, -1)
        raw = a[yy[ok, None] + v, xx[ok, None] + u]
        dist = np.hypot(
            u[None, :] - (x - xx)[ok, None], v[None, :] - (y - yy)[ok, None]
        )
        scale = 0.263
        sky = (dist * scale >= 1.60) & (dist * scale <= 2.60)
        level = np.nanmedian(np.where(sky, raw, np.nan), axis=1)
        ap = np.clip(0.70 / scale + 0.50 - dist, 0.0, 1.0)
        ok2 = np.isfinite(raw).all(1) & np.isfinite(level)
        flux = np.full_like(x, np.nan)
        sdev = flux.copy()
        flux[ok] = np.where(ok2, np.sum((raw - level[:, None]) * ap, axis=1), np.nan)
        sdev[ok] = np.where(ok2, np.nanstd(raw, axis=1), np.nan)
        return flux, sdev


def statistic(y, q):
    days = np.unique(q.date)
    obs = []
    multi = []
    for date in days:
        g = y[q.date.to_numpy() == date]
        c = np.sum(np.isfinite(g), axis=0)
        obs.append(
            np.where(
                c > 0,
                np.nansum(np.clip(g, -3.5, 3.5), axis=0) / np.sqrt(np.maximum(c, 1)),
                np.nan,
            )
        )
        multi.append(c)
    a = np.array(obs)
    counts = np.sum(multi, axis=0)
    days = np.sum(np.isfinite(a), axis=0)
    positive = (a > 0).sum(0)
    S = np.nansum(np.clip(a, -4.6, 4.6), axis=0) / np.maximum(days, 1) ** 0.5
    return S, counts, days, positive


def reference_grid(q, p):
    indices = pd.Index(q.tile).get_indexer(p.on)
    assert np.all(indices >= 0)
    on = np.full((3, len(q), len(grid())), np.nan, dtype="f4")
    ref = np.full((3, len(p), len(grid())), np.nan, dtype="f4")
    for r in q.itertuples():
        a = np.load(bank / (r.tile + ".npz"))
        z0 = 10 ** (0.4 * (r.z0 - 24.0))
        on[0, r.Index] = (a["flux"] - r.med * a["error"]) / z0
        on[1, r.Index] = r.noise_scale * a["error"] / z0
        on[2, r.Index] = a["rms"]
    for tile, df in p.groupby("off"):
        entry = rb.manifest.loc[tile]
        meta, psf = recalc(entry)
        _, hdr, im = load(entry)
        w = WCS(hdr)
        zp = 10 ** (0.4 * (entry.z0 - 24.0))
        for j in df.index:
            r = q.iloc[indices[j]]
            assert abs(r.mjd - entry.mjd) > 0.7 and entry.band == r.band
            scale = np.array([3600.0 * np.cos(np.deg2rad(r.dec0)), 3600.0])
            pos = [r.rom0, r.dec0] + grid() / scale
            xy = w.all_world2pix(pos, 0) + [meta["dx"], meta["dy"]]
            F, E, R = phot(im, psf, *xy.T, meta["skysig"], np.nanmedian(im[::9, ::9]))
            z = F / E
            valid = np.isfinite(z) & np.isfinite(E)
            med = np.nanmedian(z[1:])
            sig = max(1.0, robust(z[1:]))
            ref[0, j] = np.where(valid, (F - med * E) / zp, np.nan)
            ref[1, j] = np.where(valid, sig * E / zp, np.nan)
            ref[2, j] = R
    if np.isfinite(ref[0, :, 0]).any():
        compare("other-date flux", ref[0, :, 0], p.offflux.values, 2.0e-5)
        compare("other-date error", ref[1, :, 0], p.offerr.values, 2.0e-5)
    return on, ref, indices


def check(stage, include_aperture=True):
    global bank
    bank = cache / ("replay-" + stage)
    d = base / stage
    q = pd.read_csv(d / "frames.csv")
    q = q[np.isfinite(q.S)].copy().reset_index(drop=True)
    p = pd.read_csv(d / "reference_pairs.csv")
    orig = pd.read_csv(d / "translated.csv")
    on, ref, idx = reference_grid(q, p)
    fg, eg = on[:2].astype("f8")
    w = np.where(np.isfinite(ref[1]) & (ref[1] > 0), ref[1].astype("f8") ** -2, 0.0)
    u = np.nan_to_num(ref[0]) * w
    num = np.zeros_like(fg)
    den = np.zeros_like(fg)
    np.add.at(num, idx, u)
    np.add.at(den, idx, w)
    val = np.where(den > 0.0, num / np.maximum(den, 1.0e-12), np.nan)
    err = np.where(den > 0.0, np.sqrt(eg**2 + 1.0 / np.maximum(den, 1.0e-12)), np.nan)
    z = (fg - val) / err
    weights = q.band.map({"r": 10 ** (-0.2), "i": 1.0}).to_numpy()[:, None] / err
    s, n, days, *_ = daily(q, z[:, None], weights[:, None])
    compare("paired control score", s[0], orig.paired.values, 3.0e-4)
    assert np.array_equal(n[0], orig.n_paired.values)
    print(stage, "same-sky score", round(s[0, 0], 4), len(p), "pairs", flush=True)
    if include_aperture:
        data = np.stack(
            [readchip(r.tile, r.rom0, r.dec0)[0] for r in q.itertuples(index=False)]
        ).astype("f4")
        med = np.nanmedian(data[:, 1:], axis=1)
        scale = scatter(data[:, 1:], axis=1)
        z = (data - med[:, None]) / scale[:, None]
        sv = statistic(z, q)[0]
        compare("aperture control score", sv, orig.aperture.values, 5.0e-4)
        print(stage, "aperture score", round(sv[0], 4), flush=True)
    # Exclude frames that have no same-field partners from the photometric jackknife.
    mask = q.tile.isin(p.on).to_numpy()
    q = q[mask].copy().reset_index(drop=True)
    ix = pd.Index(q.tile).get_indexer(p.on)
    np.savez_compressed(
        cache / (stage + ".npz"),
        on=on[:, mask],
        ref=ref,
        inds=ix,
        day=np.floor(q.mjd).astype(int),
        dates=np.floor(p.mjd).astype(int),
        band=q.band.to_numpy(dtype=str),
        tiles=q.tile.to_numpy(dtype=str),
        offtiles=p.off.to_numpy(dtype=str),
        offset=grid(),
    )


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(
            "Usage: python samefield.py CACHE_DIR [search test2024 late test2023]"
        )
    use_cache(sys.argv[1])
    cache = rb.cache
    stages = sys.argv[2:] or [
        k
        for k in ["search", "test2024", "late", "test2023"]
        if (base / k / "frames.csv").exists()
    ]
    for s in stages:
        check(s)
