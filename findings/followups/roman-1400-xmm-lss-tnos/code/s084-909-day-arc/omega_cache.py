"""Preserve calibrated OmegaCAM target fields, empirical PSFs and all stellar inputs."""

from omega_ast import *


def model_psf(image, valid, stars1, noise):
    t = stars1.copy()
    t["psf_used"] = False
    t["psf_counts"] = np.nan
    size = t[t.kept].size2.median()
    keep = (
        t.kept
        & (t.Fpeak < 41000.0)
        & (t.F > 350.0 * noise)
        & (t.ell < 0.24)
        & (np.abs(t.size2 / size - 1.0) < 0.34)
    )
    q = t[keep]
    y, x = np.mgrid[-20:21, -20:21]
    rr = np.hypot(x, y)
    idx = []
    profiles = []
    for j, r in q.iterrows():
        i, k = round(r.mx), round(r.my)
        if i < 74 or i > 2068 or k < 130 or k > 4068:
            continue
        raw0 = image[k - 24 : k + 25, i - 24 : i + 25]
        if not valid[k - 18 : k + 19, i - 18 : i + 19].all():
            continue
        field = map_coordinates(raw0, [24 + y + r.my - k, 24 + x + r.mx - i], order=3)
        sky = np.median(field[(rr >= 12.0) & (rr < 18.0)])
        signal = field - sky
        if robust(signal[(rr >= 12.0) & (rr < 18.0)]) > 1.8 * noise:
            continue
        counts = signal[rr <= 10.0].sum()
        if counts < 350.0 * noise or counts < r.F * 0.85 or counts > r.F * 3.0:
            continue
        t.loc[j, "psf_counts"] = counts
        t.loc[j, "psf_used"] = True
        profiles.append(signal / counts)
        idx.append(j)
    if len(profiles) < 5:
        raise ValueError("too few clean PSF stars " + str(len(profiles)))
    p = np.median(np.array(profiles), axis=0)
    p = p - np.median(p[(rr >= 14.0) & (rr < 18.0)])
    p *= np.maximum(0.0, np.minimum(1.0, (18.0 - rr) / 6.0))
    p /= p[rr < 10.0].sum()
    return t, p


def coordinates(r, h, N, G):
    w = WCS(h)

    def fn(a):
        z = w.all_world2pix(np.atleast_2d(a), 0)
        return z + basis(z, N) @ G

    main = np.array([r.predra, r.predde])
    alt = np.array([r.alt_ra, r.alt_de])
    sc = np.array([np.cos(np.deg2rad(main[1])), 1.0]) * 3600.0
    ctr = fn(main)[0]
    other = fn(alt)[0]
    step = 1.0
    J = (fn(main + np.eye(2) * step / sc) - fn(main - np.eye(2) * step / sc)) / (
        2.0 * step
    )
    grid = np.linspace(-26.0, 26.0, 5)
    xy = np.stack(np.meshgrid(grid, grid), axis=-1).reshape(-1, 2)
    err = np.max(np.linalg.norm(fn(main + xy / sc) - ctr - xy @ J, axis=1))
    return ctr, other, J, err


def save(r, table):
    key = detector(r)
    dest = cal / (key + ".npz")
    if dest.exists():
        return
    h, im, valid, meta, t, N, G = pilot(r, table, False)
    t, p = model_psf(im, valid, t, meta["sigma"])
    ctr, other, J, err = coordinates(r, h, N, G)
    t.to_csv(stars / (key + ".csv"), index=False)
    # Apply quality criteria only to the stellar solution, before target photometry.
    quality = (
        t.kept.sum() >= 10
        and t.loo_px.median() < 0.60
        and t.psf_used.sum() >= 5
        and err < 0.15
    )
    if not quality:
        raise ValueError(
            "frame quality "
            + str((t.kept.sum(), t.loo_px.median(), t.psf_used.sum(), err))
        )
    x, y = np.rint(ctr).astype(int)
    a = 180
    u, v = np.meshgrid(np.arange(x - a, x + a + 1), np.arange(y - a, y + a + 1))
    inside = (u >= 48) & (u < 2096) & (v >= 100) & (v < 4100)
    rows = np.clip(v, 0, 4199)
    cols = np.clip(u, 0, 2143)
    pix = im[rows, cols]
    mask = valid[rows, cols] & inside
    receipt = json.loads(
        (globals()["folder"] / "receipt" / (key + ".json")).read_bytes()
    )
    val = dict(
        **meta,
        mainx=ctr[0],
        mainy=ctr[1],
        altx=other[0],
        alty=other[1],
        deriv_err=err,
        nreg=int(t.kept.sum()),
        npsf=int(t.psf_used.sum()),
        loo_mas=t.loo_px.median() * 213.43,
        star_radius=round(float(t[t.kept].size2.median()), 4),
        dx=ctr[0] - r.x,
        dy=ctr[1] - r.y,
        margin=min(ctr[0] - 48.0, 2095.0 - ctr[0], ctr[1] - 100.0, 4099.0 - ctr[1]),
        name=key,
        source_sha256=receipt["sha256"]
    )
    focus = ctr - [x, y] + a
    attrs = dict(
        raw=pix,
        mask=mask,
        ctr=focus,
        alt=other - [x, y] + a,
        cov=np.array([[r.cee, r.cen], [r.cen, r.cnn]]),
        altcov=np.array([[r.alt_cee, r.alt_cen], [r.alt_cen, r.alt_cnn]]),
        J=J,
        psf=p,
        trail=np.array([r.east_trail, r.north_trail]),
        N=N,
        G=G,
        sigma=meta["sigma"],
    )
    path = dest.with_suffix(".part.npz")
    np.savez_compressed(path, **attrs)
    with np.load(path) as z:
        for k, v0 in attrs.items():
            assert np.array_equal(z[k], v0, equal_nan=True)
    dest.with_suffix(".json").write_text(json.dumps(val, indent=2))
    path.replace(dest)
    print(
        "cached",
        key,
        round(val["loo_mas"], 2),
        val["npsf"],
        round(val["margin"], 1),
        flush=True,
    )
