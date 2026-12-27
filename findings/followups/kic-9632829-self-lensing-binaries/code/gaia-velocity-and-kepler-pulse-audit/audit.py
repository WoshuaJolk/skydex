"""Reproduce the KIC 9632829 follow-up from MAST, ESA Gaia DR4 and Sychev (2026).
Python 3.11+ with numpy, scipy, matplotlib, astropy and requests.
python audit.py [--cache PATH] [--out PATH] [--offline]
All output goes into --out, by default ./audit-results. User-supplied cache can
be retained to repeat offline. No part of the deposited fitting code is run.
"""

from pathlib import Path
import argparse
import hashlib
import json
import zipfile
import io
import os
import time
from concurrent.futures import ThreadPoolExecutor

for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"
import requests
import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import minimize_scalar, minimize
from astropy.io import fits
from astropy.time import Time
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

SOURCE = {
    9632829: "2107435040768890368",
    5015667: "2053253616018994304",
    2161250: "2051797656466491520",
    4751561: "2053227910631778816",
}
QUARTERS = """2009166043257 2009259160929 2009350155506 2010078095331
2010174085026 2010265121752 2010355172524 2011073133259 2011177032512
2011271113734 2012004120508 2012088054726 2012179063303 2012277125453
2013011073258 2013098041711 2013131215648""".split()
ZEN = "kepler-self-lensing-gaia-dr4"
DIGEST = "f8028e13d17ef9f1f42d8a8cfbbb41ebc6333ee016a25077add0113985def32f"


def prepare(folder, offline):
    folder.mkdir(exist_ok=True, parents=True)

    def get(name, url, marker, params=None):
        f = folder / name
        if not f.exists():
            if offline:
                raise FileNotFoundError(f)
            for attempt in range(5):
                try:
                    r = requests.get(url, params=params, timeout=100)
                    r.raise_for_status()
                    if not r.content.startswith(marker):
                        raise ValueError(f"Unexpected response for {name}")
                    if marker == b"PK":
                        with zipfile.ZipFile(io.BytesIO(r.content)) as zz:
                            assert zz.testzip() is None
                    f.write_bytes(r.content)
                    break
                except (requests.RequestException, ValueError, zipfile.BadZipFile):
                    if attempt == 4:
                        raise
                    time.sleep(2**attempt)
        with f.open("rb") as h:
            assert h.read(len(marker)) == marker, f
        return f

    fp = get(
        ZEN + ".zip", "https://zenodo.org/api/records/25673438/files/" + ZEN + ".zip/content", b"PK"
    )
    assert hashlib.sha256(fp.read_bytes()).hexdigest() == DIGEST
    root = folder / ZEN
    names = [
        "data/templates.csv",
        "data/gaia_epoch_spectra_KOI-3278.zip",
        "data/gaia_epoch_spectra_KIC9632829.zip",
    ]
    for star in SOURCE:
        names.append(f"data/gaia_epoch_astrometry_KIC{star}.fits")
        names.extend(f"results/posterior_KIC{star}_{m}.npz" for m in ["joint", "circ"])
    with zipfile.ZipFile(fp) as z:
        for name in names:
            f = root / name
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_bytes(z.read(ZEN + "/" + name))
    get(
        "inv.txt",
        "https://exoplanetarchive.ipac.caltech.edu/data/KeplerData/Simulated/kplr_dr25_inv_tces.txt",
        b"\\",
    )
    get(
        "robovetter.txt",
        "https://raw.githubusercontent.com/nasa/kepler-robovetter/master/kplr_dr25_inv_robovetter_output.txt",
        b"#",
    )
    jobs = []
    for star in SOURCE:
        key = f"{star:09d}"
        for q in range(1, 18) if star == 9632829 else [9 if star == 4751561 else 8]:
            for kind, end, magic in [
                ("target_pixel_files", "lpd-targ.fits.gz", b"\x1f\x8b"),
                ("lightcurves", "llc.fits", b"SIMPLE"),
            ]:
                if kind == "lightcurves" and star != 9632829:
                    continue
                name = f"kplr{key}-{QUARTERS[q - 1]}_{end}"
                url = (
                    f"https://stpubdata.s3.us-east-1.amazonaws.com/kepler/public/{kind}/{key[:4]}/{key}/"
                    + name
                )
                jobs.append((name, url, magic))
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(lambda job: get(*job), jobs))

    def direct(star):
        params = {
            "RELEASE": "Gaia DR4",
            "ID": SOURCE[star],
            "RETRIEVAL_TYPE": "EPOCH_SPECTRUM_RVS",
            "DATA_STRUCTURE": "DATAMODEL_STANDARD",
            "FORMAT": "fits",
        }
        f = get(f"drv{star}.zip", "https://gea.esac.esa.int/data-server/data", b"PK", params)
        with zipfile.ZipFile(f) as z:
            assert all(SOURCE[star] in name for name in z.namelist())

    with ThreadPoolExecutor(2) as pool:
        list(pool.map(direct, SOURCE))
    return root


K = 9632829
P, T = 20.76663, 136.337
singles = {
    5015667: (754.183, 17.0, 1026),
    2161250: (797.478, 25.8, 1222),
    4751561: (879.648, 16.9, 1180),
}
bad = (
    1 | 2 | 4 | 8 | 16 | 32 | 64 | 128 | 256 | 2048 | 4096 | 8192 | 16384 | 32768 | 65536 | 1048576
)


def lc(folder, k):
    cols = []
    for f in sorted(folder.glob(f"kplr{k:09d}-*_llc.fits")):
        with fits.open(f) as h:
            assert h[0].header["KEPLERID"] == k and h[1].header["BJDREFI"] == 2454833
            q = h[0].header["QUARTER"]
            d = h[1].data
            keep = (d.SAP_QUALITY & bad == 0) & np.isfinite(d.TIME + d.SAP_FLUX + d.PDCSAP_FLUX)
            cols.append(
                np.c_[
                    d.TIME[keep],
                    d.SAP_FLUX[keep],
                    d.PDCSAP_FLUX[keep],
                    np.full(sum(keep), q),
                    d.SAP_QUALITY[keep],
                ]
            )
    return np.concatenate(cols).T


def extract(data, t0=T, period=P, w=0.65, degree=2):
    t, sap, pdc, q, qual = data
    events = []
    residuals = []
    for n in range(-1, 72):
        mid = t0 + n * period
        a, b = t.searchsorted([mid - w, mid + w])
        x = t[a:b] - mid
        left = x < -0.155
        right = x > 0.155
        on = abs(x) < 5.3 / 48
        if min(sum(left), sum(right)) < 9 or sum(on) < 7 or np.ptp(q[a:b]) > 0:
            continue
        side = left | right
        y = np.c_[sap[a:b], pdc[a:b]]
        y = (y / np.median(y[side], axis=0) - 1) * 1e6
        A = np.vander(x, degree + 1)
        coef = np.linalg.lstsq(A[side], y[side], rcond=None)[0]
        r = y - A @ coef
        # Independent aperture & corrected flux; no clipping of pulses.
        events.append([n, q[a], sum(on), *r[on].mean(0), sum(qual[a:b][on] != 0)])
        residuals.append(np.c_[n + 0 * x, x, r])
    return np.array(events), np.concatenate(residuals)


def stats(y):
    return np.array([len(y), y.mean(), y.std(ddof=1) / np.sqrt(len(y)), np.median(y), sum(y > 0)])


def refine(r):
    # Least squares trapezoid with one cadence of edge smearing on folded residuals.
    n, x, sap, y = r.T
    keep = abs(x) < 0.25

    def cost(b):
        h, t0, dp, dur = b
        m = h * np.clip(0.5 + (dur / 2 - abs(x * 24 - t0 - n * dp)) / 0.4904, 0, 1)
        return np.mean((y[keep] - m[keep]) ** 2)

    opt = minimize(
        cost, [225, 0, 0, 5.3], method="Nelder-Mead", options={"maxiter": 1500, "xatol": 1e-7}
    )
    h, t0, dp, dur = opt.x
    return [h, T + t0 / 24, P + dp / 24, dur]


def pix(folder, k):
    t0, dur, per = singles[k]
    with fits.open(next(folder.glob(f"kplr{k:09d}-*_lpd-targ.fits*"))) as h:
        head = h[1].header
        d = h[1].data
        mask = (h[2].data & 2) > 0
        x, y = np.indices(mask.shape)[::-1]
        f = d.FLUX.astype(float)
        good = (d.QUALITY & bad == 0) & np.isfinite(d.TIME) & np.isfinite(f[:, mask]).all(axis=1)
        t = d.TIME[good]
        f = f[good]
        valid = np.isfinite(f).all(axis=0)
        ref = np.array([head["1CRPX5"] - 1, head["2CRPX5"] - 1])

        def delta(tc):
            a = (t - tc) / (dur / 24)
            side = (abs(a) > 0.70) & (abs(a) < 1.65)
            on = abs(a) < 0.45
            if min(sum(on), sum(side & (a < 0)), sum(side & (a > 0))) < 0.65 * dur / 0.491:
                return
            B = np.c_[np.ones(len(a)), a]
            mov = np.where(valid, f, 0)
            bg = np.linalg.lstsq(B[side], mov[side].reshape(sum(side), -1), rcond=None)[0]
            diff = mov[on].mean(0) - (B[on].mean(0) @ bg).reshape(mask.shape)
            return diff, bg[0].reshape(mask.shape), sum(on)

        diff, base, count = delta(t0)
        null = np.stack(
            [
                d[0]
                for tc in np.arange(t.min(), t.max(), dur / 24)
                if abs(tc - t0) > 2 * dur / 24 and (d := delta(tc)) is not None
            ]
        )

        def center(m):
            return np.array([(m * x).sum(), (m * y).sum()]) / m.sum()

        loc = center(diff)
        err = np.array([center(diff + m) for m in null])
        # Compare with an aperture-restricted centroid to expose crowding dependence.
        ap_loc = center(diff * mask)
        return dict(
            aperture_offset_pix=np.linalg.norm(ap_loc - ref),
            n=count,
            sap_ppm=diff[mask].sum() / base[mask].sum() * 1e6,
            n_ctrl=len(null),
            n_higher=int((null[:, mask].sum(1) >= diff[mask].sum()).sum()),
            nominal_xy=ref,
            delta_xy=loc - ref,
            offset_pix=np.linalg.norm(loc - ref),
            offset_scatter_pix=np.percentile(np.linalg.norm(err - loc, axis=1), 68),
            peak_on_target=bool(mask[np.unravel_index(diff.argmax(), mask.shape)]),
        ), diff


def stack_pixels(folder, e):
    out = []
    for f in sorted(folder.glob(f"kplr{K:09d}-*_lpd-targ.fits*")):
        with fits.open(f) as h:
            q = h[0].header["QUARTER"]
            mask = h[2].data & 2 > 0
            d = h[1].data
            good = (
                (d.QUALITY & bad == 0)
                & np.isfinite(d.TIME)
                & np.all(np.isfinite(d.FLUX[:, mask]), axis=1)
            )
            t = d.TIME[good]
            y = d.FLUX[good][:, mask].astype(float)
            for n in e[e[:, 1] == q, 0]:
                x = t - T - n * P
                o = (abs(x) < 0.65) & (abs(x) > 0.155)
                pulse = abs(x) < 5.3 / 48
                if min(sum(o & (x < 0)), sum(o & (x > 0))) < 9 or sum(pulse) < 7:
                    continue
                base = (
                    np.vander(x[pulse], 3)
                    @ np.linalg.lstsq(np.vander(x[o], 3), y[o], rcond=None)[0]
                )
                y0 = base.mean(0)
                diff = y[pulse].mean(0) - y0
                core = y0 >= np.median(y0)
                out.append(
                    [
                        n,
                        q,
                        diff[core].sum() / y0[core].sum(),
                        diff[~core].sum() / y0[~core].sum(),
                        diff.sum() / y0.sum(),
                        y0[core].sum() / y0.sum(),
                    ]
                )
    r = np.array(out)
    return dict(
        n=len(r),
        bright_half_ppm=stats(r[:, 2] * 1e6),
        faint_half_ppm=stats(r[:, 3] * 1e6),
        difference_ppm=stats((r[:, 2] - r[:, 3]) * 1e6),
        aperture_ppm=stats(r[:, 4] * 1e6),
        flux_fraction_bright=np.mean(r[:, 5]),
    )


def loadrv(zfile):
    rows = []
    with zipfile.ZipFile(zfile) as z:
        for n in z.namelist():
            if not n.endswith(".fits"):
                continue
            with fits.open(io.BytesIO(z.read(n))) as h:
                d = h[1].data
                head = h[1].header
                t = (
                    Time(
                        float(head["MJDREF"]), float(head["TMID"]), format="jd", scale="tcb"
                    ).tdb.jd
                    - 2454833
                )
                wave, F, S = [d[col].astype(float) for col in ("wavelength", "flux", "flux_error")]
                rows.append((t, wave, F, S))
    rows.sort(key=lambda x: x[0])
    t, ws, f, s = map(np.array, zip(*rows))
    return t, ws, f, s


def spec(zfile, width=18):
    t, ws, f, s = loadrv(zfile)
    v = np.arange(-300, 301)
    scores = []
    for line in (850.035, 854.444, 866.452):
        x = 299792.458 * (ws / line - 1)
        cols = abs(x[0]) < 420
        good = np.isfinite(f + s) & (s > 0) & (abs(f - 1) < 6 * s + 1)
        e = np.ma.median(np.ma.masked_where(~good[:, cols], s[:, cols]), axis=1).filled(np.inf)
        y = np.where(good[:, cols], 1 - f[:, cols], 0)
        diff = x[0, cols, None] - v

        # zero area filter for the absorption core, with local continuum
        def kernel(w):
            a = np.exp(-0.5 * (diff / w) ** 2)
            return a / a.sum(0)

        scores.append(np.nan_to_num((y @ (kernel(width) - kernel(90))) / e[:, None] ** 2))
    return t, np.array(scores), v


def orbit(sine, curves, v, step=1, klim=120, glim=125):
    k = np.arange(-klim, klim + 1, step)
    g = np.arange(-glim, glim + 1, step)
    ind = np.rint(-sine[:, None] * k).astype(int)[:, :, None] + g[None, None, :] - v[0]
    score = curves[np.arange(len(sine))[:, None, None], ind]
    return k, g, score


def best(k, g, a):
    total = a.sum(0)
    i, j = np.unravel_index(total.argmax(), total.shape)
    return k[i], g[j], round(total.max() - total[len(k) // 2].max(), 3)


def broad(file, temp):
    t, ws, f, s = loadrv(file)
    v = np.arange(-300, 301)
    # weight by typical noise per epoch, mask pixels with poor errors and large excursions
    cut = (ws[0] > 847) & (ws[0] < 869)
    X = ws[0, cut]
    Y = f[:, cut]
    S = s[:, cut]
    good = np.isfinite(Y + S) & (S > 0) & (abs(Y - 1) < 5 * S + 1)
    e = np.nanmedian(np.where(good, S, np.nan), axis=1)
    good &= S < 3 * e[:, None]
    WT = good / e[:, None] ** 2
    yw = np.where(good, Y - 1, 0) * WT
    template = np.array(
        [np.interp(X / (1 + vel / 299792.458), temp[:, 0], temp[:, 1:].mean(1)) for vel in v]
    )
    template -= gaussian_filter1d(template, 10, axis=1)
    Q = yw @ template.T - 0.5 * WT @ (template.T**2)
    return t, Q, v


def block(t):
    return np.cumsum(np.r_[False, np.diff(t) > 1])


def calc(t, R, v, period, t0, seed=436, repeat=2000):
    si = np.sin(2 * np.pi * (t - t0) / period)
    k, g, score = orbit(si, R, v, step=2, klim=120, glim=150)

    def arg(a):
        i, j = np.unravel_index(a.argmax(), a.shape)
        return k[i], g[j]

    group = block(t)
    ns = group.max() + 1
    rng = np.random.default_rng(seed)
    w = rng.multinomial(ns, [1 / ns] * ns, repeat)
    bt = (w[:, group] @ score.reshape(len(t), -1)).argmax(1)
    bk = k[bt // len(g)]
    bgg = g[bt % len(g)]
    jk = (score.sum(0).reshape(1, -1) - np.eye(ns)[group].T @ score.reshape(len(t), -1)).argmax(1)
    return dict(
        k_gamma=arg(score.sum(0)),
        gain=score.sum(0).max() - score.sum(0)[len(k) // 2].max(),
        n=len(t),
        n_blocks=ns,
        bootstrap_k=np.percentile(bk, [2.5, 16, 50, 84, 97.5]),
        bootstrap_gamma=np.percentile(bgg, [16, 50, 84]),
        leave_group_k=np.unique(k[jk // len(g)])[[0, -1]],
    )


def used(mask):
    # Some Astropy versions return literal FITS F/T bytes (70/84), both truthy.
    a = np.asarray(mask)
    if a.dtype.kind in "iu" and np.all(np.isin(a, [70, 84])):
        return a == 84
    if a.dtype.kind in "SU":
        return np.char.strip(a.astype(str)) == "T"
    assert np.all(np.isin(a, [0, 1]))
    return a.astype(bool)


def transits(path):
    rows = []
    with fits.open(path) as h:
        d = h[1].data
        for row in d:
            use = used(row["used_by_agis_al"])
            if not use.any():
                continue
            wt = row["centroid_pos_error_al"][use].astype(float) ** -2

            def avg(n):
                return np.average(row[n][use], weights=wt)

            t = (avg("obs_time_tcb") + row["obs_time_bary_corr"]) / 86400e9
            rows.append(
                [
                    t,
                    avg("centroid_pos_al"),
                    wt.sum() ** -0.5,
                    np.deg2rad(avg("scan_pos_angle")),
                    row["parallax_factor_al"],
                    row["blended"],
                ]
            )
        nb = int(d["blended"].sum())
    t, y, s, a, f, b = np.array(sorted(rows)).T
    t = Time(2455197.5, t, format="jd", scale="tcb").tdb.jd - 2454833
    return t, y, s, a, f, len(d), nb, int(b.sum())


def ast(path, p, t0, main=False):
    t, y, s, a, f, n, nb, nub = transits(path)
    scan = np.c_[np.sin(a), np.cos(a)]
    base = np.c_[scan, scan * ((t - t.mean()) / 365.25)[:, None], f]

    def design(per, fixed=False):
        phi = 2 * np.pi * (t - t0) / per
        A = np.c_[base, scan * np.sin(phi[:, None])]
        return A if fixed else np.c_[A, scan * np.cos(phi[:, None])]

    def fit(A, j, idx=slice(None)):
        var = s[idx] ** 2 + j * j
        w = var**-0.5
        M = A[idx] * w[:, None]
        v = y[idx] * w
        beta = np.linalg.lstsq(M, v, rcond=None)[0]
        loss = np.sum((v - M @ beta) ** 2 + np.log(var))
        return loss, beta

    def jj(A):
        return minimize_scalar(lambda j: fit(A, j)[0], bounds=(0, 0.6), method="bounded").x

    # Without photometric phase constraint, free orientation and period.
    j = jj(base)

    def at(per):
        return fit(design(per), j)[0]

    grid = 1 / np.linspace(
        1 / (500 if main else 3000), 1 / (3 if main else 15), 16000 if main else 4000
    )
    i = np.argmin([at(x) for x in grid])
    pp = minimize_scalar(
        at, bounds=sorted([grid[max(0, i - 1)], grid[min(i + 1, len(grid) - 1)]]), method="bounded"
    ).x

    # Re-optimize with excess noise profiled locally, without any Kepler phase constraint.
    def profile(per):
        B = design(per)
        return fit(B, jj(B))[0]

    pp = minimize_scalar(
        profile,
        bounds=(pp * (0.999 if main else 0.93), pp * (1.001 if main else 1.07)),
        method="bounded",
    ).x
    free = design(pp)
    edge = design(p, True)
    jf = jj(free)
    je = jj(edge)
    lf, bf = fit(free, jf)
    le, be = fit(edge, je)
    A = bf[5:].reshape(2, 2)
    sm = np.linalg.svd(A, compute_uv=False)
    tilt = np.degrees(np.arcsin(sm[1] / sm[0]))
    loss0 = fit(base, jj(base))[0]
    out = dict(
        n_total=n,
        n_used=len(t),
        blended=nb,
        blended_used=nub,
        free_circular_P=pp,
        free_scale_mas=sm[0],
        free_tilt_deg=tilt,
        forced_edge_scale_mas=np.linalg.norm(be[5:]),
        delta_2lnL_free_minus_edge=le - lf,
        delta_2lnL_edge_minus_no_orbit=loss0 - le,
        jitter_mas=je,
        plx_fit=be[4],
    )
    if main:
        # Resample visits, not CCDs, and keep the fitted noise term fixed.
        group = np.cumsum(np.r_[0, np.diff(t) > 1])
        ng = group.max() + 1
        idx = [np.flatnonzero(group == u) for u in range(ng)]
        rng = np.random.default_rng(679)
        a = np.array(
            [
                fit(edge, je, np.concatenate([idx[i] for i in sample]))[1]
                for sample in rng.integers(0, ng, (3000, ng))
            ]
        )
        alpha = np.linalg.norm(a[:, 5:], axis=1)
        px = a[:, 4] + 0.056
        k = alpha / px * 2 * np.pi * 149597870.7 / (p * 86400)
        leave = np.array([np.linalg.norm(fit(edge, je, group != u)[1][5:]) for u in range(ng)])
        out.update(
            blocks=ng,
            alpha_16_50_84=np.percentile(alpha, [16, 50, 84]),
            ast_K_16_50_84=np.percentile(k, [16, 50, 84]),
            alpha_delete_range=[leave.min(), leave.max()],
        )
    return out


def posterior(path, t0):
    arr = np.load(path, allow_pickle=False)["X"]
    a = arr.reshape(-1, arr.shape[-1]).astype(float)
    p = np.exp(a[:, 4])
    w = np.arctan2(a[:, 6], a[:, 5])
    e = a[:, 5] ** 2 + a[:, 6] ** 2

    def M(theta):
        nu = theta - w
        E = 2 * np.arctan2(np.sqrt(1 - e) * np.sin(nu / 2), np.sqrt(1 + e) * np.cos(nu / 2))
        return E - e * np.sin(E)

    days = 2454833 + t0 + a[:, 7] + p * 311

    def quant(x):
        return np.percentile(x, [2.5, 16, 50, 84, 97.5])

    def times(d):
        return quant(d)

    out = dict(
        e95=np.percentile(e, 95),
        M2=quant(a[:, 3]),
        e=quant(e),
        epoch=quant(a[:, 7]),
        period=quant(p),
    )
    for label, theta, q in [("approach", np.pi, 0.25), ("recession", 2 * np.pi, 0.75)]:
        phase = ((M(theta) - M(np.pi / 2)) / (2 * np.pi) - q + 0.5) % 1 - 0.5 + q
        out[label] = times(days + phase * p)
        out[label + "_e0"] = times(days + q * p)
        out[label + "_calendar_tdb"] = Time(out[label], format="jd", scale="tdb").iso
        out[label + "_e0_calendar_tdb"] = Time(out[label + "_e0"], format="jd", scale="tdb").iso

    # Propagate the same posterior into the velocity difference at the two
    # published rounded BJD dates. The systemic velocity cancels.
    def shape(bjd):
        mean = M(np.pi / 2) + 2 * np.pi * (bjd - days) / p
        E = mean.copy()
        for _ in range(10):
            E -= (E - e * np.sin(E) - mean) / (1 - e * np.cos(E))
        true = 2 * np.arctan2(np.sqrt(1 + e) * np.sin(E / 2), np.sqrt(1 - e) * np.cos(E / 2))
        return np.cos(true + w) + e * np.cos(w)

    m = a[:, 0] + a[:, 3]
    semiaxis = (m * (p / 365.25) ** 2) ** (1 / 3)
    vel = 2 * np.pi * semiaxis * 149597870.7 * a[:, 3] / (m * p * 86400 * np.sqrt(1 - e**2))
    # Jan 27.5 and Feb 6.8 TDB, 2027
    out["scheduled_bjd"] = [2461433.0, 2461443.3]
    out["recession_minus_approach_kms"] = quant(vel * (shape(2461443.3) - shape(2461433.0)))
    return out


def permute(t, R, v, p, t0, reps=2000):
    """Exchange entire groups of adjacent epochs only among groups of identical size."""
    si = np.sin(2 * np.pi * (t - t0) / p)
    k, g, score = orbit(si, R, v, step=4, klim=120, glim=148)
    orig = score.sum(0)
    grp = block(t)
    blocks = [np.flatnonzero(grp == j) for j in range(grp.max() + 1)]
    classes = [np.stack([b for b in blocks if len(b) == n]) for n in sorted(set(map(len, blocks)))]
    # Shuffling the phase vector within each class preserves visit structure.
    rng = np.random.default_rng(205)
    index = np.rint(-si[:, None] * k).astype(int) - v[0]
    true = orig.max() - orig[len(k) // 2].max()
    sims = np.empty(reps)
    windows = np.lib.stride_tricks.sliding_window_view(R, 2 * 148 + 1, axis=1)[:, :, ::4]
    for i in range(reps):
        ids = np.arange(len(t))
        for c in classes:
            ids[c] = rng.permutation(c)
        a = windows[np.arange(len(t))[:, None], index[ids] - 148].sum(0)
        sims[i] = a.max() - a[len(k) // 2].max()
    return dict(
        n_perm=reps,
        n_ge=int((sims >= true - 1e-9).sum()),
        gain_4kmps=true,
        shuffle_p99=np.percentile(sims, 99),
        shuffle_max=sims.max(),
    )


def beams(data):
    out = []
    t, sap, pdc, q, qual = data
    for j in np.unique(q):
        sel = (q == j) & (qual == 0) & (abs(((t - T) / P + 0.25) % 0.5 - 0.25) * P > 1)
        if sum(sel) < 80:
            continue
        a = 2 * np.pi * (t[sel] - T) / P
        A = np.c_[
            np.vander((t[sel] - t[sel].mean()) / 45, 4),
            np.sin(a),
            np.cos(a),
            np.sin(2 * a),
            np.cos(2 * a),
        ]
        c = np.linalg.lstsq(A, (pdc[sel] / np.median(pdc[sel]) - 1) * 1e6, rcond=None)[0]
        out.append(c[-4:])
    return dict(per_quarter_ppm=np.array(out), sine_ppm=stats(np.array(out)[:, 0]))


def phot_checks(data, folder):
    e, r = extract(data)
    null = np.array([extract(data, T + dt)[0][:, 4].mean() for dt in np.linspace(1, P - 1, 80)])
    sel = e[:, 0]
    result = dict(
        n_cadence=data.shape[1],
        sap_ppm=stats(e[:, 3]),
        pdc_ppm=stats(e[:, 4]),
        n_off=len(null),
        ge=int((null >= e[:, 4].mean()).sum()),
        max_off=null.max(),
        opposite_ppm=stats(extract(data, T + P / 2)[0][:, 4]),
        skipped=sorted(set(range(71)) - set(map(int, sel))),
        trapezoid=refine(r),
        odd_ppm=stats(e[sel % 2 == 1, 4]),
        even_ppm=stats(e[sel % 2 == 0, 4]),
        early_ppm=stats(e[sel < 35, 4]),
        late_ppm=stats(e[sel >= 35, 4]),
        all_inpulse_flags_zero_ppm=stats(e[e[:, 5] == 0, 4]),
        cubic_085d_ppm=stats(extract(data, w=0.85, degree=3)[0][:, 4]),
        quadratic_050d_ppm=stats(extract(data, w=0.5, degree=2)[0][:, 4]),
        beaming=beams(data),
        aperture=stack_pixels(folder, e),
    )
    return result, e, r


def rv_check(file, temp, p, t0, run_ca=True):
    t, R, v = broad(file, temp)
    fit = calc(t, R, v, p, t0)
    fit.update(permute(t, R, v, p, t0))
    if run_ca:
        t, D, v = spec(file)
        ca = D.sum(0)
        fit["calcium"] = calc(t, ca, v, p, t0)
        fit["calcium"].update(permute(t, ca, v, p, t0))
        ss = np.sin(2 * np.pi * (t - t0) / p)
        kk, gg, sc = orbit(ss, ca, v, step=2, klim=120, glim=150)
        halves = np.array_split(sc, 2)
        fit["calcium"]["chronological_K"] = [best(kk, gg, w)[0] for w in halves]
        fit["calcium"]["per_line_K"] = [
            best(*orbit(ss, d, v, step=2, klim=120, glim=150))[0] for d in D
        ]
    return fit


def figures(out, r, res, maps):
    ink = "#142f46"
    slate = "#536b7c"
    teal = "#007c70"
    orange = "#b84c12"
    blue = "#275a9f"
    plt.rcParams.update(
        {
            "font.size": 11,
            "text.color": ink,
            "axes.labelcolor": ink,
            "xtick.color": slate,
            "ytick.color": slate,
            "axes.edgecolor": "#c3cfd6",
            "axes.spines.right": False,
            "axes.spines.top": False,
            "font.family": "DejaVu Sans",
        }
    )
    fig = plt.figure(figsize=(11, 7.1), dpi=130)
    fig.text(
        0.065, 0.928, "KIC 9632829    /    One period, three tests", fontsize=20, weight="bold"
    )
    fig.text(
        0.065,
        0.878,
        "Kepler Q1–Q17 and Gaia DR4     •     20.76663 days     •     Candidate self-lensing binary",
        fontsize=12,
        color=slate,
    )
    ax = fig.add_axes([0.089, 0.512, 0.396, 0.26])
    ax2 = fig.add_axes([0.644, 0.512, 0.31, 0.26])
    ax3 = fig.add_axes([0.22, 0.142, 0.73, 0.2])
    a = res[str(K)]
    s = a["spectra"]
    ax.set_title("A    Kepler pulse", loc="left", pad=13, fontweight="bold")
    n, x, _, y = r.T
    ax.axhline(0, c="#94aabb", lw=1)
    ax.axvspan(-2.65, 2.65, color=teal, alpha=0.08, lw=0)
    for test, col, shift, lab in [
        (n < 35, blue, -0.08, "First half"),
        (n >= 35, orange, 0.08, "Second half"),
    ]:
        pts = []
        for h in np.arange(-9, 10):
            u = y[test & (np.abs(x * 24 - h) < 0.5)]
            pts.append([h + shift, u.mean(), u.std(ddof=1) / len(u) ** 0.5])
        ax.errorbar(*np.array(pts).T, fmt="o", ms=4, c=col, elinewidth=1.1, label=lab)
    ax.set(
        xlabel="Hours from predicted center",
        ylabel="Excess flux (ppm)",
        xlim=(-9.7, 9.7),
        xticks=[-8, -4, 0, 4, 8],
        ylim=(-150, 385),
    )
    ax.legend(loc="upper left", frameon=False, fontsize=9, handletextpad=0.3)
    ax2.set_title("B    Orbital speed estimates", loc="left", pad=13, fontweight="bold")
    ax2.grid(axis="x", color="#e1e8ec")
    rows = [
        (s["k_gamma"][0], s["bootstrap_k"][1::2], blue),
        (s["calcium"]["k_gamma"][0], s["calcium"]["bootstrap_k"][1::2], teal),
        (a["physics"]["k_from_astrometry_km_s"], a["astrometry"]["ast_K_16_50_84"][::2], orange),
    ]
    for j, (bestk, ab, col) in enumerate(rows):
        ax2.plot(ab, [2 - j, 2 - j], lw=4, color=col, solid_capstyle="round")
        ax2.scatter(bestk, 2 - j, c=col, s=75, ec="white", zorder=4)
        ax2.text(ab[-1] + 2, 2 - j, f"{bestk:.0f}", va="center", color=col, weight="bold")
    ax2.set(
        yticks=[0, 1, 2],
        yticklabels=["Astrometry", "Ca II only", "Full band"],
        xlim=(41, 109),
        ylim=(-0.5, 2.5),
        xlabel="Velocity semi-amplitude (km/s)",
    )
    ax3.set_title(
        "C    When should spectra show the largest shifts?", loc="left", pad=13, fontweight="bold"
    )
    ax3.axvline(0, color="#b3c5cf", lw=1, zorder=0)
    for j, which in enumerate(["approach", "recession"]):
        for mode, lw, c, dy in [(which, 4, teal, 0.10), (which + "_e0", 4, slate, -0.10)]:
            z = (a["joint"][mode] - a["joint"][which + "_e0"][2]) * 24
            ax3.plot(z[1:4:2], [1 - j + dy] * 2, c=c, lw=lw, solid_capstyle="round")
            ax3.scatter(z[2], 1 - j + dy, c=c, s=50, ec="white", zorder=3)
    ax3.set(
        xlim=(-25, 25),
        ylim=(-0.56, 1.56),
        yticks=[0, 1],
        yticklabels=["Feb 6   Receding", "Jan 27   Approaching"],
        xlabel="Hours from the circular prediction in 2027",
        xticks=[-24, -18, -12, -6, 0, 6, 12, 18, 24],
    )
    ax3.text(15.5, 1.03, "Free eccentricity", color=teal, weight="bold", fontsize=10)
    ax3.text(15.5, 0.66, "Circular timing", color=slate, weight="bold", fontsize=10)
    fig.text(
        0.065,
        0.024,
        "A   Hourly means ± standard error      B   Best fits and visit bootstrap ranges      C   Posterior medians and ranges      •      Ranges span 16–84%",
        color=slate,
        fontsize=9,
    )
    fig.savefig(out / "diagnostic.png", facecolor="white")
    plt.close(fig)
    fig = plt.figure(figsize=(11, 4.7), dpi=130)
    fig.text(0.05, 0.887, "Where did each single pulse appear?", weight="bold", fontsize=18)
    fig.text(
        0.05,
        0.812,
        "Kepler difference images     •     Detector coordinates     •     White cross = catalog position     •     Ring = flux centroid",
        color=slate,
    )
    for i, k in enumerate(singles):
        m = maps[k]
        a = res[str(k)]["pixel"]
        ax = fig.add_axes([0.05 + 0.316 * i, 0.238, 0.27, 0.43])
        ax.imshow(
            m,
            origin="lower",
            cmap="inferno",
            interpolation="nearest",
            vmin=-0.1 * m.max(),
            vmax=m.max(),
        )
        x, y = a["nominal_xy"]
        u, v = a["delta_xy"]
        ax.scatter(x + u, y + v, facecolors="none", edgecolors="#39edfd", s=210, lw=1.7)
        ax.scatter(x, y, c=ink, s=152, marker="+", lw=4)
        ax.scatter(x, y, c="white", s=130, marker="+", lw=1.8)
        ax.set_title(f"KIC {k}", fontsize=12, weight="bold", pad=8)
        ax.axis("off")
        ax.text(
            0.5,
            -0.18,
            f"Offset {a['offset_pix']:.2f} pixel   /   scatter {a['offset_scatter_pix']:.2f}",
            transform=ax.transAxes,
            ha="center",
            fontsize=10,
        )
    fig.text(
        0.05,
        0.045,
        "Each stamp uses its own linear flux scale. Scatter is the 68th percentile of displacements after adding off-event difference images.",
        fontsize=10,
        color=slate,
    )
    fig.savefig(out / "pixels.png", facecolor="white")
    plt.close(fig)


def compare_physics(out):
    # Dark, edge-on circular binary. Angles and parallaxes are both in mas.
    per = P * 86400
    m1, m2, r1 = 1.0, 1.22, 1.83
    au = 149597870.7
    a = ((m1 + m2) * (P / 365.25) ** 2) ** (1 / 3)
    A = out["astrometry"]
    px = A["plx_fit"] + 0.056
    ast_k = 2 * np.pi * au * A["forced_edge_scale_mas"] / px / per
    v = out["spectra"]["k_gamma"][0]
    re_sq = 4 * 1.4766 * m2 * a * au
    wd = 695700 * 0.0112 * np.sqrt((1.44 / m2) ** (2 / 3) - (m2 / 1.44) ** (2 / 3))
    return dict(
        adopted_M1=m1,
        adopted_M2=m2,
        adopted_R1=r1,
        relative_a_AU=a,
        parallax_mas=px,
        k_from_astrometry_km_s=ast_k,
        alpha_from_spectra_mas=v * per / (2 * np.pi * au) * px,
        expected_k_km_s=2 * np.pi * a * au * m2 / (m1 + m2) / per,
        uniform_disc_height_ppm=1e6 * (2 * re_sq - wd**2) / (695700 * r1) ** 2,
        central_duration_h=24 * P / np.pi * np.arcsin(695700 * r1 / (a * au)),
    )


def serial(v):
    if isinstance(v, np.ndarray):
        return v.tolist()
    if isinstance(v, np.generic):
        return v.item()
    raise TypeError(type(v).__name__)


def run():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--cache", type=Path, default=Path("audit-cache"))
    args.add_argument("--out", type=Path, default=Path("audit-results"))
    args.add_argument("--offline", action="store_true")
    a = args.parse_args()
    folder = a.cache
    a.out.mkdir(exist_ok=True, parents=True)
    root = prepare(folder, a.offline)
    temp = np.loadtxt(root / "data/templates.csv", skiprows=1, delimiter=",")
    inv = [
        s.split()
        for s in (folder / "inv.txt").read_text(encoding="ascii", errors="replace").splitlines()
        if s.strip() and s.strip()[0].isdigit()
    ]
    assert len(inv) >= 19531 and any(
        row[0] == "009632829-01" for row in inv
    )  # header overstates rows
    out = dict(
        notes={
            "stats": "N, mean, standard error across windows, median, N positive",
            "trapezoid": "plateau ppm, epoch BKJD, period d, mid-ingress to mid-egress h",
            "posterior_and_bootstrap_k": "2.5,16,50,84,97.5 percentiles. Time predictions in BJD TDB.",
            "velocity": "km/s. Signed search over positive and negative amplitudes, fixed photometric phase.",
            "permutation": "Number of block shuffles at least as good as observed at fixed ephemeris.",
            "archive_row": "identifier, KIC, disposition, score, four flags, days, BKJD, expected MES, MES, N, ppm, hours",
        }
    )
    robo = [
        r.split()[0]
        for r in (folder / "robovetter.txt").read_text(encoding="ascii").splitlines()
        if r and r[0].isdigit()
    ]
    out["inverted_data"] = {
        "metrics_rows": len(inv),
        "robovetter_rows": len(robo),
        "robo_only": sorted(set(robo) - {r[0] for r in inv}),
    }
    maps = {}
    for k, (t0, dur, p) in {K: (T, 5.3, P), **singles}.items():
        print("Checking KIC", k, flush=True)
        obj = out[str(k)] = dict(
            gaia=SOURCE[k],
            period_input=p,
            epoch_input=t0,
            dr25_inverted=[s[:15] for s in inv if s[1] == str(k)],
        )
        path = folder / f"drv{k}.zip"
        obj["astrometry"] = ast(root / f"data/gaia_epoch_astrometry_KIC{k}.fits", p, t0, k == K)
        obj["spectra"] = rv_check(path, temp, p, t0, k == K)
        for mode in ("joint", "circ"):
            fp = root / f"results/posterior_KIC{k}_{mode}.npz"
            if k == K:
                obj[mode] = posterior(fp, 136.3371876)
            else:
                x = np.load(fp, allow_pickle=False)["X"]
                obj[mode + "_M2_16_50_84"] = np.percentile(x[:, :, 3], [16, 50, 84])
        if k == K:
            arch = loadrv(root / "data/gaia_epoch_spectra_KIC9632829.zip")
            obj["matches_deposit"] = all(
                np.array_equal(x, y, equal_nan=True) for x, y in zip(arch, loadrv(path))
            )
            obj["physics"] = compare_physics(obj)
            obj["photometry"], e, r = phot_checks(lc(folder, K), folder)
            np.savetxt(
                a.out / "events.csv",
                e,
                delimiter=",",
                fmt=["%d", "%d", "%d", "%.4f", "%.4f", "%d"],
                header="cycle,quarter,n_in,sap_ppm,pdc_ppm,n_flagged_in",
                comments="",
            )
        else:
            obj["pixel"], maps[k] = pix(folder, k)
    out["KOI3278"] = rv_check(root / "data/gaia_epoch_spectra_KOI-3278.zip", temp, 88.189, 164.21)
    (a.out / "results.json").write_text(
        json.dumps(out, indent=2, default=serial, allow_nan=False) + "\n", encoding="utf8"
    )
    figures(a.out, r, out, maps)
    print("Results in", a.out)


if __name__ == "__main__":
    run()
