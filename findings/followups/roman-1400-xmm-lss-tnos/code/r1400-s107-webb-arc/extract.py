"""Re-extract the 36 short-wave NIRCam positions from the public MAST archive.
Use a separate, writable work directory. Restarts reuse completed detector stamps.
"""

from pathlib import Path
import sys, os, json, hashlib, io, time, warnings, itertools, shutil
import pandas as pd, numpy as np, requests
from astropy.wcs import WCS
from astropy.io import fits
from astropy.time import Time
from scipy.ndimage import gaussian_filter, maximum_filter, map_coordinates
from scipy.signal import fftconvolve
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
from dynamics import base, au

work = Path("meas")


def med(x):
    return np.median(x[np.isfinite(x)])


def mad(x):
    return 1.4826 * med(abs(x - med(x)))


def gaussian(s, m):
    u = np.arange(-m, m + 1)
    v = np.exp(-0.5 * (u / s) ** 2)
    return v[:, None] * v[None, :]


def trail(w, r, h):
    s = np.sqrt(h["PIXAR_SR"]) * 206264.806247
    b = np.hypot(0.0155 * r.um / s, 0.42)
    c = np.cos(np.radians(r.s_dec))
    dx, dy = np.linalg.solve(w.pixel_scale_matrix, np.array([r.vr, r.vd]) / 3600) * (
        r.t_exptime / 3600
    )
    # slope fit downweights flux at first and last ramp samples
    M = int(np.ceil(np.hypot(dx, dy) / 2 + 4 * b + 1))
    M = min(M, 50)
    u = np.arange(-M, M + 1)
    p = np.zeros((len(u), len(u)))
    for m in np.linspace(-0.5, 0.5, 19):
        x = np.exp(-0.5 * ((u - m * dx) / b) ** 2)
        y = np.exp(-0.5 * ((u - m * dy) / b) ** 2)
        p += y[:, None] * x[None, :] * (1.0 - 3 * m * m)
    p /= p.sum()
    sig = max(M * 0.6, 2.5)
    bkg = gaussian(sig, M)
    bkg /= bkg.sum()
    k = p - bkg
    k /= np.sum(k * p)
    return p.astype("f4"), k.astype("f4"), float(dx), float(dy), float(b), float(s)


def centers(key="S107"):
    q = pd.read_csv("jwchecks/" + key + "-other.csv")
    return q[q.inside].sort_values("mjd").reset_index(drop=True)


def references(img, w, sig, bkg):
    good = np.isfinite(img)
    base = np.nan_to_num(img - bkg, nan=0.0)
    v = gaussian_filter(np.clip(base, -5 * sig, 1.0e3 * sig), 0.84)
    y, x = np.where((v > 7.0 * sig) & (v == maximum_filter(v, 7)) & good)
    sel = (x > 9) & (x < 2038) & (y > 9) & (y < 2038)
    y, x = y[sel], x[sel]
    n = 6
    u = np.arange(-n, n + 1)
    Y, X = np.meshgrid(u, u, indexing="ij")
    data = base[y[:, None, None] + Y, x[:, None, None] + X].astype("f4")
    valid = good[y[:, None, None] + Y, x[:, None, None] + X]
    data -= np.median(data[:, X**2 + Y**2 >= 23], axis=1)[:, None, None]
    dx = np.zeros(len(x))
    dy = np.zeros(len(x))
    for it in range(4):
        a = X - dx[:, None, None]
        b = Y - dy[:, None, None]
        r2 = a * a + b * b
        weights = np.exp(-0.5 * r2 / 1.7**2)
        peak = weights * data
        total = np.maximum(3.0 * sig, peak.sum((1, 2)))
        dx += np.clip(1.3 * (peak * a).sum((1, 2)) / total, -0.35, 0.35)
        dy += np.clip(1.3 * (peak * b).sum((1, 2)) / total, -0.35, 0.35)
    size = np.sqrt(np.maximum(0, (peak * r2).sum((1, 2)) / total / 2))
    frac = (weights * valid).sum((1, 2)) / weights.sum((1, 2))
    ra, de = w.all_pix2world(x + dx, y + dy, 0)
    return pd.DataFrame(
        dict(
            x=x + dx,
            y=y + dy,
            ra=ra,
            de=de,
            peak=v[y, x] / sig,
            flux=total,
            size=size,
            frac=frac,
        )
    )


def readmeas(r):
    assert r.obs_release_date <= "2026-12-27"
    url = (
        "https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:JWST/product/"
        + r.obs_id
        + "_cal.fits"
    )
    nbytes = 50760000
    with requests.get(
        url, stream=True, headers={"Range": f"bytes=0-{nbytes-1}"}, timeout=115
    ) as resp:
        resp.raise_for_status()
        b = bytearray()
        for chunk in resp.iter_content(131072):
            b.extend(chunk)
            if len(b) >= nbytes:
                break
        raw = bytes(b[:nbytes])
    assert raw.startswith(b"SIMPLE"), raw[:85]
    with fits.open(io.BytesIO(raw), lazy_load_hdus=True) as h:
        assert h[1].name == "SCI" and h[2].name == "ERR" and h[3].name == "DQ"
        a = h[0].header.copy()
        w = h[1].header.copy()
        img = h[1].data.astype("f4")
        err = h[2].data.astype("f4")
        dq = h[3].data.astype("u4")
        assert w["BUNIT"] == "MJy/sr" and abs(a["EXPMID"] - r.mjd) < 1 / 86400
    return (
        a,
        w,
        img,
        err,
        dq,
        hashlib.sha256(raw).hexdigest(),
        hashlib.sha256(raw[:17280000]).hexdigest(),
    )


def compact(r):
    f = work / (r.obs_id + ".npz")
    if f.exists():
        return json.loads(f.with_suffix(".json").read_bytes())
    a, h, im, err, dq, digest, sci_digest = readmeas(r)
    w = WCS(h)
    p, k, vx, vy, b, pix = trail(w, r, h)
    x, y = w.all_world2pix([[r.pra, r.pde]], 0)[0]
    M = int(np.ceil(6.3 / pix))
    x1 = max(0, int(np.floor(x)) - M)
    x2 = min(2048, int(np.ceil(x)) + M + 1)
    y1 = max(0, int(np.floor(y)) - M)
    y2 = min(2048, int(np.ceil(y)) + M + 1)
    if x2 <= x1 or y2 <= y1:
        raise ValueError("not actually on detector")
    sky = med(im[::3, ::3])
    sig = mad(im[::3, ::3])
    good = np.isfinite(im)
    cut = np.s_[y1:y2, x1:x2]
    st = im[cut].copy()
    scene = np.nan_to_num(im - sky, nan=0.0)
    flux = fftconvolve(np.clip(scene, -sig * 500, sig * 500), k, mode="same")
    noise = mad(flux[::3, ::3])
    cov = fftconvolve(good.astype("f4"), p, mode="same")
    stats = references(im, w, sig, sky)
    refs = stats[(stats["size"] > 0.38) & (stats["size"] < 1.8) & (stats.frac > 0.75)]
    refs.to_csv(f.with_suffix(".csv.gz"), index=False, float_format="%.10g")
    allheader = a.tostring(sep="\n", endcard=True, padding=False)
    sciheader = h.tostring(sep="\n", endcard=True, padding=False)
    zj = flux[cut] / noise
    frac = cov[cut]
    info = dict(
        obs_id=r.obs_id,
        source="mast:JWST/product/" + r.obs_id + "_cal.fits",
        sha256_first50760000=digest,
        sha256_first17280000=sci_digest,
        program=a["PROGRAM"],
        visit=a["VISIT"],
        exptime=a["EFFEXPTM"],
        mid=a["EXPMID"],
        detector=r.detector,
        filter=a["FILTER"],
        pupil=a["PUPIL"],
        ra0=r.pra,
        de0=r.pde,
        det_x=x,
        det_y=y,
        x1=x1,
        y1=y1,
        pix=pix,
        pixar_sr=h["PIXAR_SR"],
        photmjsr=h.get("PHOTMJSR"),
        dx=vx,
        dy=vy,
        psf=b,
        sky=sky,
        sig=sig,
        noise=noise,
        noise_njy=noise * h["PIXAR_SR"] * 1.0e15,
        snr0=map_coordinates(zj, [[y - y1], [x - x1]], order=1, cval=np.nan)[0],
        coverage=map_coordinates(frac, [[y - y1], [x - x1]], order=1, cval=0)[0],
        nrefs=len(refs),
        calversion=a["CAL_VER"],
        date=a["DATE"],
    )
    np.savez_compressed(
        f,
        im=st,
        njy=st * h["PIXAR_SR"] * 1.0e15,
        err=err[cut],
        dq=dq[cut],
        z=np.clip(np.round(zj * 20), -32767, 32767).astype("i2"),
        coverage=np.clip(np.round(frac * 250), 0, 250).astype("u1"),
        header=sciheader,
        primary=allheader,
        p=p,
        k=k,
    )
    f.with_suffix(".json").write_text(json.dumps(info, default=float))
    return info


def unpack(r):
    f = work / (r.obs_id + ".npz")
    q = np.load(f)
    p = json.loads(f.with_suffix(".json").read_bytes())
    w = WCS(fits.Header.fromstring(q["header"].item(), sep="\n"))
    return (
        p,
        w,
        q["im"],
        q["z"].astype("f4") / 20.0,
        q["coverage"].astype("f4") / 250.0,
        q["p"],
        q["k"],
    )


ref0 = np.array([34.4945, -5.2725])
xydeg = np.array([np.cos(np.deg2rad(ref0[1])), 1]) * 3600.0


def xy(ra, de):
    return (np.column_stack([ra, de]) - ref0) * xydeg


def prepare(q):
    q = q[(q.peak >= 12) & (q["size"] < 1.53) & (q.frac > 0.80)].copy()
    pts = xy(q.ra.values, q.de.values)
    # Limit target, nearby blends, galaxies with a close bright knot
    v = (abs(pts[:, 0]) > 0.8) | (abs(pts[:, 1]) > 7.5)
    sep = cKDTree(pts).query(pts, k=2)[0][:, 1]
    v &= sep > 0.35
    return q[v], pts[v]


def points(obs_id):
    return prepare(pd.read_csv(work / (obs_id + ".csv.gz")))


def gaia():
    q = pd.read_csv(base / "gaia.csv")
    q = q[(q.ruwe < 1.45) & np.isfinite(q.pmra)]
    offset = (61060.45 - 57388.5) / 365.25
    p = xy(q.ra.values, q.dec.values) + offset * q[["pmra", "pmdec"]].values / 1000.0
    return q, p


def match(stars, ref, tol=0.13):
    if not len(stars) or not len(ref):
        return np.array([], int), np.array([], int)
    delta, ii = cKDTree(stars).query(ref)
    _, jj = cKDTree(ref).query(stars)
    take = (jj[ii] == np.arange(len(ref))) & (delta < tol)
    return ii[take], np.flatnonzero(take)


def robustmean(z):
    med = np.median(z, axis=0)
    sel = np.ones(len(z), bool)
    for _ in range(3):
        r = np.linalg.norm(z - med, axis=1)
        sigma = np.median(r[sel]) / 1.17741
        sel = r < min(0.08, max(0.015, 3.2 * sigma))
        if sel.sum() < 2:
            break
        med = np.mean(z[sel], axis=0)
    return med, sigma, sel


def astrom(key="S107", long=False):
    q = centers(key)
    q = q[(q.um > 2.2) == long].reset_index(drop=True)
    q = q[[(work / (u + ".json")).exists() for u in q.obs_id]].reset_index(drop=True)
    N = len(q)
    frames = [points(u) for u in q.obs_id]
    ga, g = gaia()
    terms = []
    data = []
    sig = []
    source = []
    pairs = []
    anchors = []
    for i, j in itertools.combinations(range(N), 2):
        a, p = frames[i]
        b, t = frames[j]
        m, n = match(p, t, 0.14)
        if len(m) < 6:
            continue
        # Measured position - reference position.
        dx, f, sel = robustmean(p[m] - t[n])
        if sel.sum() < 5:
            continue
        row = np.zeros(N)
        row[i] = 1.0
        row[j] = -1.0
        sigma = np.hypot(0.0035, f / np.sqrt(sel.sum()))
        terms.append(row)
        data.append(dx)
        sig.append(sigma)
        source.append("pair")
        pairs.append(
            dict(i=i, j=j, n=sel.sum(), dx=dx[0], dy=dx[1], scatter=f, sig=sigma)
        )
    # Gaia per target frame, accounting for repeated stars below.
    for j, (s, p) in enumerate(frames):
        m, n = match(p, g, 0.18)
        for a, b in zip(m, n):
            r = s.iloc[a]
            ref = ga.iloc[b]
            if r.peak < 35:
                continue
            dx = p[a] - g[b]
            anchors.append(
                dict(
                    j=j,
                    id=int(ga.source_id.iloc[b]),
                    star_ra=ref.ra,
                    star_dec=ref.dec,
                    obs=q.obs_id[j],
                    peak=r.peak,
                    size=r["size"],
                    frac=r.frac,
                    dx=dx[0],
                    dy=dx[1],
                )
            )
    anchor = pd.DataFrame(anchors)
    if not len(anchor):
        raise ValueError("No anchor")
    # First solve relative graph with gauge sum zero. Then equal Gaia-source weights.
    A = np.asarray(terms)
    b = np.asarray(data)
    sigma = np.asarray(sig)

    def solve(A, b, w):
        return np.linalg.lstsq(A * w[:, None], b * w[:, None], rcond=None)[0]

    w = 1.0 / sigma
    rel = solve(A, b, w)
    assert np.linalg.matrix_rank(A) == N - 1
    for _ in range(4):
        dd = np.linalg.norm(b - A @ rel, axis=1)
        wf = w / np.sqrt(1 + (dd / sigma / 2.5) ** 2)
        rel = solve(A, b, wf)
    anchor[["ax", "ay"]] = anchor[["dx", "dy"]].values - rel[anchor.j.values]
    avg = anchor.groupby("id")[["ax", "ay"]].median()
    translation = avg.median().values
    absolute = rel + translation
    q[["rel_x", "rel_y"]] = rel
    q[["d_e", "d_n"]] = absolute
    q["gaia_n"] = anchor.groupby("j").size().reindex(q.index).fillna(0).astype(int)
    q[["gaia_e", "gaia_north"]] = (
        anchor.groupby("j")[["dx", "dy"]].median().reindex(q.index).values
    )
    dkey = key + ("-lw" if long else "-sw")
    anchor.to_csv("ties/" + dkey + "-gaia.csv", index=False)
    q.to_csv("ties/" + dkey + "-registration.csv", index=False)
    pair = pd.DataFrame(pairs)
    pair[["errx", "erry"]] = b - A @ rel
    pair.to_csv("ties/" + dkey + "-pairs.csv", index=False)
    print(
        "registration",
        key,
        len(q),
        "frames",
        len(pair),
        "pairs",
        len(anchor),
        "Gaia links",
        len(avg),
        "Gaia stars",
        "offsets in mas",
    )
    print(
        (q.groupby("visit")[["d_e", "d_n", "gaia_e", "gaia_north"]].median() * 1.0e3)
        .round(2)
        .to_string()
    )
    print("anchor resid mas", ((avg - translation) * 1.0e3).round(2).to_string())
    print(
        "pairs med s",
        round(np.median(pair.scatter) * 1000, 3),
        "med n",
        np.median(pair.n),
        "RMS error",
        np.round(np.sqrt((pair[["errx", "erry"]] ** 2).mean().values) * 1.0e3, 2),
    )
    return q, pair, anchor


def loads(r):
    f = work / (r.obs_id + ".npz")
    a = np.load(f)
    d = json.loads(f.with_suffix(".json").read_bytes())
    h = fits.Header.fromstring(a["header"].item(), sep="\n")
    w = WCS(h)
    return a, d, h, w


def peak(a, d, r, limit=0.1):
    # Testing the position in detector pixels at a priori angular radius.
    x, y = d["det_x"] - d["x1"], d["det_y"] - d["y1"]
    period = limit / d["pix"]
    z = a["z"].astype(float) / 20.0
    frac = a["coverage"].astype(float) / 250
    maxz = maximum_filter(z, size=5)
    rows, cols = np.where((frac > 0.55) & (z == maxz) & (z > 0.0))
    inrange = (
        (rows > 0) & (rows < z.shape[0] - 1) & (cols > 0) & (cols < z.shape[1] - 1)
    )
    u = cols[inrange]
    v = rows[inrange]

    def sub(a, b, c):
        return np.clip(0.5 * (a - c) / np.minimum(a + c - 2 * b, -1.0e-4), -0.7, 0.7)

    du = sub(z[v, u - 1], z[v, u], z[v, u + 1])
    dv = sub(z[v - 1, u], z[v, u], z[v + 1, u])
    dist = np.hypot(u + du - x, v + dv - y) * d["pix"]
    ok = dist < limit
    if not ok.any():
        return dict(found=False, snr_peak=np.nan, px=np.nan, py=np.nan, sep_peak=np.nan)
    j = np.argmax(z[v, u] * ok)
    return dict(
        found=bool(z[v[j], u[j]] > 4.5),
        snr_peak=z[v[j], u[j]],
        px=u[j] + du[j] + d["x1"],
        py=v[j] + dv[j] + d["y1"],
        sep_peak=dist[j],
    )


def fitted(a, d, h, w, r, det_x=None, det_y=None, style="strict", shape=1.0):
    x = d["det_x"] if det_x is None else det_x
    y = d["det_y"] if det_y is None else det_y
    xi = int(round(x))
    yi = int(round(y))
    xx = xi - d["x1"]
    yy = yi - d["y1"]
    sl = np.s_[yy - 9 : yy + 10, xx - 9 : xx + 10]
    image = a["im"][sl].astype("f8")
    err = a["err"][sl].astype("f8")
    dq = a["dq"][sl]
    uy, ux = np.mgrid[-9:10, -9:10].astype("f8")
    ux += xi - x
    uy += yi - y
    valid = np.isfinite(image) & np.isfinite(err) & (err > 0)
    if style == "strict":
        valid &= dq == 0
    else:
        valid &= (dq & 1) == 0
    if valid.sum() < 90 or (valid & (np.hypot(ux, uy) < 4)).sum() < 20:
        return None
    q = (np.hypot(ux, uy) < 6.6) & valid
    sig = d["sig"]
    data = (image[q] - d["sky"]) / sig
    u, v = ux[q], uy[q]
    noise = np.clip(err[q] / np.median(err[q]), 0.65, 2.0)
    # Trail in local WCS rather than the chip-center approximation.
    c = np.cos(np.deg2rad(d["de0"]))
    t = np.array([-0.5, 0.5]) * d["exptime"] / 3600
    endpoints = np.column_stack(
        [d["ra0"] + t * r.vr / 3600 / c, d["de0"] + t * r.vd / 3600]
    )
    dx, dy = np.diff(w.all_world2pix(endpoints, 0), axis=0)[0]
    phase = np.linspace(-0.5, 0.5, 21)
    weights = 1 - 3.8 * phase**2
    weights /= weights.sum()
    if shape == 0:
        dx = dy = 0.0
        shape = 1.0
    b = d["psf"] * abs(shape)

    def model(x, y):
        xx = u[:, None] - x - dx * phase
        yy = v[:, None] - y - dy * phase
        z = (xx * xx + yy * yy) / b**2
        return np.exp(-0.5 * z) @ weights / (2 * np.pi * b * b)

    def init(x, y):
        p = model(x, y)
        M = np.column_stack([p, np.ones_like(p), u, v])
        par = np.linalg.lstsq(M / noise[:, None], data / noise, rcond=None)[0]
        res = (M @ par - data) / noise
        return np.r_[res @ res, x, y, par]

    starts = np.stack([init(i, j) for i in [-1.8, 0, 1.8] for j in [-1.8, 0, 1.8]])
    starts[starts[:, 3] < 0, 0] += 1.0e4
    z = starts[np.argmin(starts[:, 0]), 1:]
    z[2] = max(1, z[2])

    def fun(z):
        a, b, f, b0, g, h = z
        return (model(a, b) * f + b0 + g * u + h * v - data) / noise

    out = least_squares(
        fun,
        z,
        bounds=(
            [-3.5, -3.5, 0, -np.inf, -np.inf, -np.inf],
            [3.5, 3.5, np.inf, np.inf, np.inf, np.inf],
        ),
        loss="soft_l1",
        f_scale=2.5,
        max_nfev=32,
    )
    a, b, F, B, g, j = out.x
    z0 = np.array([0, 0, 0, 0, 0, 0])
    fn = fun(z0)
    cov = np.linalg.pinv(out.jac.T @ out.jac)
    formal = np.sqrt(np.maximum(0, np.diag(cov)))
    ra, de = w.all_pix2world([[x + a, y + b]], 0)[0]
    cor_ra = ra - r.d_e / (3600 * np.cos(np.deg2rad(de)))
    cor_de = de - r.d_n / 3600.0
    ex = (ra - d["ra0"]) * 3600 * np.cos(np.deg2rad(de))
    no = (de - d["de0"]) * 3600.0
    fwhm = b
    return dict(
        x=x + a,
        y=y + b,
        amp=F * sig,
        ra_wcs=ra,
        de_wcs=de,
        ra=cor_ra,
        de=cor_de,
        dx=ex,
        dy=no,
        offset=np.hypot(ex, no),
        snr=F * sig / d["noise"],
        flux=F * sig * d["pixar_sr"] * 1.0e15,
        noise=d["noise_njy"],
        sigma_x=formal[0] * d["pix"],
        sigma_y=formal[1] * d["pix"],
        amp_error=formal[2] * sig * d["pixar_sr"] * 1.0e15,
        redchi2=out.fun @ out.fun / (len(out.fun) - 6),
        n_good=len(u),
        frac_dq0=np.mean(dq[np.hypot(ux - a, uy - b) < 3] == 0),
        trail_x=dx,
        trail_y=dy,
        peak_offset=np.hypot(a, b),
        loss=out.cost,
    )


def analyze(r, limits=(0.060, 0.100)):
    a, d, h, w = loads(r)
    v = np.array([h[k] for k in ("JWST_X", "JWST_Y", "JWST_Z")]) / au
    assert abs(h["EPH_TIME"] - d["mid"]) < 1.0 / 86400
    subset = (
        "train"
        if r.visit.endswith("001") and r.idx % 2 == 0
        else "test" if r.visit.endswith("001") else "visit"
    )
    rad = limits[0] if subset == "test" else limits[1]
    label = dict(
        obs_id=r.obs_id,
        visit=r.visit,
        detector=r.detector,
        band=d["filter"] if d["pupil"] == "CLEAR" else d["pupil"],
        idx=r.idx,
        subset=subset,
        limit=rad,
        mjd=d["mid"],
        exptime=d["exptime"],
        ox=v[0],
        oy=v[1],
        oz=v[2],
        pra=d["ra0"],
        pde=d["de0"],
        pwcs_e=r.d_e,
        pwcs_n=r.d_n,
        snr0=d["snr0"],
        coverage=d["coverage"],
    )
    hit = peak(a, d, r, rad)
    row = {**label, **hit}
    if d["coverage"] < 0.55:
        return row
    fit = fitted(a, d, h, w, r)
    if fit is None:
        return row
    row.update(fit)
    if hit["found"]:
        row["center_sep"] = (
            np.hypot(fit["x"] - hit["px"], fit["y"] - hit["py"]) * d["pix"]
        )
    v1 = fitted(a, d, h, w, r, style="loose")
    v2 = fitted(a, d, h, w, r, shape=0)
    v3 = fitted(a, d, h, w, r, shape=1.20)
    v4 = fitted(a, d, h, w, r, shape=0.85)
    for n, t in [("dq", v1), ("point", v2), ("wide", v3), ("narrow", v4)]:
        if t is None:
            continue
        row[n + "_snr"] = t["snr"]
        row[n + "_shift"] = np.hypot(t["x"] - fit["x"], t["y"] - fit["y"]) * d["pix"]
        row[n + "_loss"] = t["loss"]
    return row


def run(key="S107"):
    q = pd.read_csv("ties/" + key + "-sw-registration.csv")
    q["idx"] = q.groupby("visit").cumcount()
    rows = []
    for r in q.itertuples(index=False):
        rows.append(analyze(r))
    d = pd.DataFrame(rows)
    d.to_csv("jwchecks/" + key + "-astrometry.csv", index=False)
    print(
        d.groupby(["visit", "subset"])
        .agg(
            n=("idx", "size"),
            on=("snr", "count"),
            strong=("found", "sum"),
            med0=("snr0", "median"),
            med1=("snr_peak", "median"),
            med2=("snr", "median"),
            offset=("offset", "median"),
            e=("dx", "median"),
            n0=("dy", "median"),
            resid=("redchi2", "median"),
        )
        .round(4)
        .to_string()
    )
    print(
        "low or missing",
        d[~d.found][
            ["obs_id", "snr0", "coverage", "snr_peak", "snr", "offset", "center_sep"]
        ]
        .round(4)
        .to_string(index=False),
    )
    print(
        d[
            [
                "dq_shift",
                "point_shift",
                "wide_shift",
                "narrow_shift",
                "sigma_x",
                "sigma_y",
                "center_sep",
            ]
        ]
        .quantile([0.5, 0.95, 1])
        .round(4)
        .to_string()
    )
    return d


def peaks(r):
    a, d, h, w = loads(r)
    z = a["z"].astype("f4") / 20.0
    frac = a["coverage"].astype("f4") / 250.0
    v, u = np.where((z > 4.5) & (z == maximum_filter(z, 5)) & (frac > 0.55))
    m = (u > 0) & (u < z.shape[1] - 1) & (v > 0) & (v < z.shape[0] - 1)
    u, v = u[m], v[m]

    def sub(x, y, w):
        return np.clip(0.5 * (x - w) / np.minimum(x + w - 2.0 * y, -1.0e-5), -0.7, 0.7)

    x = u + sub(z[v, u - 1], z[v, u], z[v, u + 1]) + d["x1"]
    y = v + sub(z[v - 1, u], z[v, u], z[v + 1, u]) + d["y1"]
    ra, de = w.all_pix2world(x, y, 0)
    ex = (ra - r.pra) * 3600 * np.cos(np.deg2rad(r.pde))
    no = (de - r.pde) * 3600
    pp = pd.DataFrame(
        dict(
            obs_id=r.obs_id,
            ra=ra,
            de=de,
            east=ex,
            north=no,
            snr=z[v, u],
            coverage=frac[v, u],
        )
    )
    return pp, w, d, frac


def local(key="S107"):
    d = pd.read_csv("jwchecks/" + key + "-astrometry.csv")
    # Non-independent grid sampling a 0.35–5.5 arcsec annulus uniformly in projected area.
    v = np.arange(-220, 221) * 0.025
    Y, X = np.meshgrid(v, v)
    rho = np.hypot(X, Y)
    take = (rho >= 0.35) & (rho <= 5.5)
    test = np.vstack([np.zeros((1, 2)), np.column_stack([X[take], Y[take]])])
    response = []
    cov = []
    catalog = []
    trees = []
    for r in d.itertuples(index=False):
        p, w, info, frac = peaks(r)
        tree = cKDTree(p[["east", "north"]].to_numpy())
        trees.append(tree)
        catalog.append(p)
        dist = tree.query(test, distance_upper_bound=r.limit)[0]
        response.append(np.isfinite(dist))
        vel = w.all_world2pix(
            [
                [r.pra + 1.0 / 3600 / np.cos(np.deg2rad(r.pde)), r.pde],
                [r.pra, r.pde + 1.0 / 3600],
            ],
            0,
        )
        xy = test @ (vel - [info["det_x"], info["det_y"]]) + [
            info["det_x"] - info["x1"],
            info["det_y"] - info["y1"],
        ]
        c = map_coordinates(frac, [xy[:, 1], xy[:, 0]], order=1, cval=0)
        cov.append(c > 0.55)
    allp = pd.concat(catalog, ignore_index=True)
    allp.to_csv("jwchecks/" + key + "-localpeaks.csv.gz", index=False)
    measure = np.asarray(response).T
    valid = np.asarray(cov).T
    assert (measure[0] == d.found.values).all(), d[measure[0] != d.found.values]
    tests = {
        "discovery": d.subset == "train",
        "interleaved": d.subset == "test",
        "visit002": d.visit.str.endswith("002"),
        "visit012": d.visit.str.endswith("012"),
        "joint_test": d.subset != "train",
        "all": d.subset.notna(),
    }
    tab = []
    hist = []
    for name, ix in tests.items():
        matches = measure[:, ix].sum(axis=1)
        on = valid[:, ix].sum(axis=1)
        control = matches[1:]
        good = on[1:] >= on[0]
        j = int(np.argmax(control)) + 1
        tab.append(
            dict(
                set=name,
                frames=ix.sum(),
                usable=on[0],
                target=matches[0],
                n=len(control),
                max=control.max(),
                n_samecoverage=good.sum(),
                max_samecoverage=control[good].max(),
                n_eqgreater=np.sum(control >= matches[0]),
                best_e=test[j, 0],
                best_n=test[j, 1],
            )
        )
        for z in range(ix.sum() + 1):
            hist.append(
                [name, z, int(np.sum(control == z)), int(np.sum((control == z) & good))]
            )
    summary = pd.DataFrame(tab)
    summary.to_csv("jwchecks/" + key + "-translations.csv", index=False)
    pd.DataFrame(hist, columns=["set", "matches", "count", "equal_coverage"]).to_csv(
        "jwchecks/" + key + "-histogram.csv", index=False
    )
    print(summary.to_string(index=False))
    rows = []
    for angle in [*np.arange(0, 360, 15), "stationary", "reverse_order"]:
        check = np.zeros(len(d), bool)
        for _, g in d.groupby("visit"):
            xy = (
                np.column_stack(
                    [
                        (g.pra - g.pra.mean()) * np.cos(np.deg2rad(g.pde)),
                        g.pde - g.pde.mean(),
                    ]
                )
                * 3600.0
            )
            if angle == "stationary":
                rot = np.zeros_like(xy)
            elif angle == "reverse_order":
                rot = xy[::-1]
            else:
                c, s = np.cos(np.deg2rad(angle)), np.sin(np.deg2rad(angle))
                rot = xy @ np.array([[c, s], [-s, c]])
            for j, q in zip(g.index, rot - xy):
                check[j] = trees[j].query(q)[0] < d.limit.iloc[j]
        rows.append(
            {"angle": angle, **{k: int(check[v].sum()) for k, v in tests.items()}}
        )
    a = pd.DataFrame(rows)
    print(a.iloc[[0, 1, 2, 6, 12, 18, -3, -2, -1]].to_string(index=False))
    a.to_csv("jwchecks/" + key + "-rotations.csv", index=False)


def quant(summary, mask, label):
    test = summary[0]
    a = summary[1:][mask]
    med = float(np.nanmedian(a))
    mad = 1.4826 * float(np.nanmedian(abs(a - med)))
    return {
        label: test,
        label + "_med": med,
        label + "_mad": mad,
        label + "_relative": (test - med) / mad,
        label + "_max": np.max(a),
        label + "_eqgreater": int(np.sum(a >= test)),
    }


def controls(key="S107"):
    d = pd.read_csv("jwchecks/" + key + "-astrometry.csv")
    v = np.arange(-220, 221) * 0.025
    Y, X = np.meshgrid(v, v)
    rho = np.hypot(X, Y)
    take = (rho >= 0.35) & (rho <= 5.5)
    test = np.vstack([np.zeros((1, 2)), np.column_stack([X[take], Y[take]])])
    f = []
    m = []
    rotation = []
    for r in d.itertuples(index=False):
        a, info, h, w = loads(r)
        z = a["z"].astype("f4") / 20.0
        frac = a["coverage"].astype("f4") / 250.0
        s = d[d.visit == r.visit]
        g = s[s.idx == (len(s) - 1 - r.idx)].iloc[0]
        reverse = (
            (g.pra - r.pra) * 3600 * np.cos(np.deg2rad(r.pde)),
            (g.pde - r.pde) * 3600,
        )
        dx, dy = (s.pra.mean() - r.pra) * 3600 * np.cos(np.deg2rad(r.pde)), (
            s.pde.mean() - r.pde
        ) * 3600
        extras = np.array(
            [
                reverse,
                [dx, dy],
                [2 * dx, 2 * dy],
                [dx - dy, dy + dx],
                [dx + dy, dy - dx],
            ]
        )
        allxy = np.vstack([test, extras])
        xy0 = np.array([info["det_x"], info["det_y"]])
        vel = w.all_world2pix(
            [
                [r.pra + 1.0 / 3600 / np.cos(np.deg2rad(r.pde)), r.pde],
                [r.pra, r.pde + 1.0 / 3600],
            ],
            0,
        )
        xy = allxy @ (vel - xy0) + xy0 - [info["x1"], info["y1"]]
        cov = map_coordinates(frac, [xy[:, 1], xy[:, 0]], order=1, cval=0)
        score = map_coordinates(z, [xy[:, 1], xy[:, 0]], order=1, cval=0)
        score[0] = r.snr0
        usable = cov > 0.55
        f.append(score)
        m.append(usable)
    f = np.stack(f, axis=1)
    m = np.stack(m, axis=1)
    assert np.all(m[0] == d.coverage.gt(0.55).values)
    f[~m] = 0.0
    tests = {
        "discovery": d.subset == "train",
        "interleaved": d.subset == "test",
        "visit002": d.visit.str.endswith("002"),
        "visit012": d.visit.str.endswith("012"),
        "joint_test": d.subset != "train",
        "all": d.subset.notna(),
    }
    records = []
    rows = []
    for name, sel in tests.items():
        n = m[:, sel].sum(1)
        count = n[0]
        good = n[1 : len(test)] >= count
        x = f[:, sel]
        den = np.sqrt(np.maximum(1, n))
        total = x.sum(axis=1) / den
        clipped = np.clip(x, -6, 6).sum(axis=1) / den
        pos = (x > 0).sum(axis=1)
        over = (x > 4.5).sum(axis=1)
        info = dict(
            name=name,
            on=int(n[0]),
            positive=int(pos[0]),
            gt45=int(over[0]),
            forced_min=x[0, m[0, sel]].min(),
            forced_max=x[0, m[0, sel]].max(),
            n_controls=int(good.sum()),
            **quant(total[: len(test)], good, "raw"),
            **quant(clipped[: len(test)], good, "clip6"),
        )
        records.append(info)
        for j, k in enumerate(
            ["reverse_time", "stationary", "negated", "right_angle", "left_angle"]
        ):
            rows.append(
                dict(
                    name=name,
                    control=k,
                    on=n[-5 + j],
                    gt45=over[-5 + j],
                    raw=total[-5 + j],
                    clip6=clipped[-5 + j],
                )
            )
    tab = pd.DataFrame(records)
    tab.to_csv("jwchecks/" + key + "-forced.csv", index=False)
    ctr = pd.DataFrame(rows)
    ctr.to_csv("jwchecks/" + key + "-wrong.csv", index=False)
    print(
        tab[
            [
                "name",
                "on",
                "positive",
                "gt45",
                "forced_min",
                "forced_max",
                "raw",
                "raw_max",
                "clip6",
                "clip6_relative",
                "clip6_max",
                "clip6_eqgreater",
            ]
        ]
        .round(3)
        .to_string(index=False)
    )
    print(ctr[ctr.name == "joint_test"].round(3).to_string(index=False))


def ingest(bands="short"):
    frames = centers()
    if bands == "short":
        frames = frames[frames.um <= 2.2]
    elif bands == "long":
        frames = frames[frames.um > 2.2]
    else:
        raise ValueError("Choose short or long")
    expected = pd.read_csv(
        base / ("archives.csv" if bands == "short" else "color_archives.csv")
    ).set_index("obs_id")
    for r in frames.itertuples(index=False):
        for attempt in range(4):
            try:
                stamp = compact(r)
                break
            except (requests.RequestException, OSError) as e:
                if attempt == 3:
                    raise
                print("Retrying", r.obs_id, str(e)[:160], flush=True)
                time.sleep(6 * 2**attempt)
        if r.obs_id in expected.index:
            original = expected.loc[r.obs_id, "sha256_first50760000"]
            if stamp["sha256_first50760000"] != original:
                raise ValueError(
                    f"{r.obs_id} changed calibration or data. Verify MAST version before comparing."
                )
        print(r.obs_id, stamp["filter"], round(stamp["snr0"], 3), flush=True)


def main():
    scratch = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("scratch")
    scratch.mkdir(exist_ok=True, parents=True)
    os.chdir(scratch)
    for folder in [work, Path("jwchecks"), Path("ties")]:
        folder.mkdir(exist_ok=True)
    shutil.copyfile(base / "predictions.csv", "jwchecks/S107-other.csv")
    ingest()
    astrom()
    d = run()
    local()
    controls()
    original = pd.read_csv(base / "nircam.csv")
    assert d.obs_id.tolist() == original.obs_id.tolist()
    assert np.array_equal(d.found, original.found)
    assert d.band.tolist() == original.band.tolist()
    for key, tolerance in (
        ("ra", 3.0e-7),
        ("de", 3.0e-7),
        ("snr0", 0.05),
        ("coverage", 0.003),
        ("pwcs_e", 0.001),
        ("pwcs_n", 0.001),
    ):
        np.testing.assert_allclose(
            d[key], original[key], atol=tolerance, rtol=0, equal_nan=True
        )
    print("Centroids, matched-filter detections and offsets reproduced.")


if __name__ == "__main__":
    main()
