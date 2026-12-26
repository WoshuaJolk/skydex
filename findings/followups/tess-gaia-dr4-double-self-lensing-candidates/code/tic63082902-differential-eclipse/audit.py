#!/usr/bin/env python3
"""TIC 63082902 • a differential ZTF eclipse and TESS pulse consistency test.

Requirements: Python 3.11+, astropy, numpy >=2, pandas, scipy, matplotlib.
Usage: python audit.py [--cache CACHE_DIRECTORY] [--out RESULTS_DIRECTORY]
The first run retrieves public data (~85 MB). Rerunning uses cached files.
No downloads of source code. No writing outside cache/results by this script.

The epochs and asteroid exclusion come from David Jimenez Alba's parent report,
section 3.1–3.2, DOI 10.5281/zenodo.25403884. K and masses from Motherway
et al., arXiv:2601.14378v2. See the accompanying note for the derivation.
"""

from pathlib import Path
from dataclasses import dataclass, replace
import argparse
import csv
import hashlib
import io
import time
import urllib.request
import zipfile
import numpy as np
import pandas as pd
from scipy.optimize import minimize_scalar
from astropy.coordinates import SkyCoord, get_body_barycentric
from astropy.time import Time
from astropy.constants import c as speed_of_light
from astropy.table import Table
from astropy.io import fits
from astropy.wcs import WCS

SECTORS = (44, 45, 46, 71, 72)
RA, DEC = 117.990508, 18.126386
PULSE, OCC, PERIOD = 3271.878147, 3266.814483, 10.2985747
ASTEROID = 2561.2739
TESSCUT = "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=117.990508&dec=18.126386&y=11&x=11&units=px&sector="

OIDS = (566106100005383, 1561113300000429)
MODELS = {
    190: (8500, 8.25),
    281: (10250, 8.25),
    320: (11000, 8.25),
    323: (11000, 9.0),
    346: (11500, 8.25),
    463: (13750, 8.25),
    791: (20000, 9.0),
    921: (30000, 9.0),
    1064: (80000, 9.0),
}


def sources():
    # Small field query contains both target OIDs and comparison stars.
    files = {
        "control_g.csv": (
            "https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?"
            "CIRCLE=117.990508%2018.126386%200.15&BANDNAME=g&MAG=13.5%2015.5"
            "&NOBS_MIN=30&COLLECTION=ztf_dr24&FORMAT=csv"
        ),
        "control_gaia.csv": (
            "https://gea.esac.esa.int/tap-server/tap/sync?REQUEST=doQuery&LANG=ADQL&FORMAT=csv"
            "&QUERY=SELECT%20source_id,ra,dec,phot_g_mean_mag,bp_rp%20FROM%20gaiadr3.gaia_source"
            "%20WHERE%201=CONTAINS(POINT(%27ICRS%27,ra,dec),CIRCLE(%27ICRS%27,117.990508,18.126386,0.16))"
            "%20AND%20phot_g_mean_mag%20BETWEEN%2010%20AND%2017"
        ),
        "xp.zip": (
            "https://gea.esac.esa.int/data-server/data?ID=668547707285277440&RELEASE=Gaia%20DR3"
            "&RETRIEVAL_TYPE=XP_SAMPLED&DATA_STRUCTURE=DATAMODEL_STANDARD&FORMAT=CSV&USE_ZIP_ALWAYS=true"
        ),
        "TESS.Red.xml": "https://svo2.cab.inta-csic.es/theory/fps/fps.php?ID=TESS/TESS.Red",
        "ZTF.g.xml": "https://svo2.cab.inta-csic.es/theory/fps/fps.php?ID=Palomar/ZTF.g",
    }
    for sec in SECTORS:
        files[f"tc-{sec}.zip"] = TESSCUT + str(sec)
    for fid in MODELS:
        files[f"k{fid}.xml"] = (
            "https://svo2.cab.inta-csic.es/theory/newov2/ssap.php?model=koester2&fid="
            + str(fid)
        )
    return files


def download(cache, out):
    rows = []
    for name, url in sources().items():
        p = cache / name
        if not p.exists():
            for attempt in range(3):
                try:
                    print("Retrieving", name, flush=True)
                    with urllib.request.urlopen(url, timeout=360) as res:
                        b = res.read(60_000_000)
                    if name.endswith(".zip"):
                        with zipfile.ZipFile(io.BytesIO(b)) as z:
                            assert (
                                len(z.infolist()) == 1
                                and z.infolist()[0].file_size < 100_000_000
                            )
                            assert z.testzip() is None
                    if name.endswith(".csv"):
                        assert b.startswith((b"oid,", b"source_id,"))
                    if name.endswith(".xml"):
                        assert b"<TABLEDATA>" in b
                    p.write_bytes(b)
                    time.sleep(1)
                    break
                except Exception:
                    if attempt == 2:
                        raise
                    time.sleep(5)
        # Archive metadata can vary from download to download. Hash the
        # local cache for provenance and check science content when read.
        rows.append(
            (name, p.stat().st_size, hashlib.sha256(p.read_bytes()).hexdigest())
        )
    writecsv(out / "inputs.csv", ["file", "bytes", "sha256"], rows)


def correct_time(t, tc):
    # TESScut has the detector-center correction, not the target correction.
    # Geocenter approximation leaves at most ~1.3 s from satellite location.
    tt = Time(t - tc, 2457000, format="jd", scale="tdb")
    xyz = get_body_barycentric("earth", tt, ephemeris="builtin").xyz
    n = SkyCoord(RA, DEC, unit="deg").cartesian.xyz
    return t - tc + (np.sum(xyz * n[:, None], axis=0) / speed_of_light).to_value("d")


def read_ffi(folder, sec, correct=True):
    with zipfile.ZipFile(folder / f"tc-{sec}.zip") as z:
        assert len(z.namelist()) == 1
        im = z.infolist()[0]
        assert im.filename.endswith(".fits") and im.file_size < 100_000_000
        with fits.open(io.BytesIO(z.read(im))) as h:
            h1 = h[1].header
            assert h[0].header["SECTOR"] == sec
            assert h1["TIMEREF"] == "SOLARSYSTEM" and h1["BJDREFI"] == 2457000
            d = h[1].data
            t = d["TIME"].astype(float)
            assert h1["TIMESYS"] == "TDB" and h1["TIMEPIXR"] == 0.5
            if correct:
                t = correct_time(t, d["TIMECORR"].astype(float))
            qual = d["QUALITY"].astype(np.int64)
            f = d["FLUX"].astype(float)
            assert f.shape[1:] == (11, 11)
            assert np.diff(t).min() > 0
            x, y = WCS(h[2].header).world_to_pixel_values(RA, DEC)
            assert 4 < x < 7 and 4 < y < 7
            return t, qual, f, float(x), float(y)


def extract(t, q, f, x, y):
    # The 36 faintest pixels outside a 2.5-pixel radius. Fit a common background
    # after removing the median image and rejecting isolated pixel outliers.
    ok = (q == 0) & np.isfinite(f).all(axis=(1, 2))
    yy, xx = np.indices(f.shape[1:])
    r = np.hypot(xx - x, yy - y)
    med = np.median(f[ok], axis=0)
    j = np.argsort(np.where(r > 2.5, med, np.inf).ravel())[:36]
    b0 = np.median(med.ravel()[j])
    sky = f.reshape(len(t), -1)[:, j] - med.ravel()[j]
    sky_med = np.median(sky, axis=1)
    dev = sky - sky_med[:, None]
    scale = 1.4826 * np.median(abs(dev), axis=1)
    w = abs(dev) < 5 * scale[:, None]
    b = b0 + np.sum(np.where(w, sky, 0), axis=1) / np.maximum(1, w.sum(axis=1))
    # Profile weight = empirical light profile divided by approximate shot noise variance.
    weights = {
        "profile": np.where(r < 1.65, np.maximum(med - b0, 0) / med, 0),
        "square": ((abs(xx - round(x)) <= 1) & (abs(yy - round(y)) <= 1)).astype(float),
        "core": (r < 1.15).astype(float),
    }
    data = {}
    a = f - b[:, None, None]
    for key, wt in weights.items():
        val = np.einsum("ijk,jk->i", a, wt)
        data[key] = val / np.median(val[ok])
    data["sky"] = b
    return data


def reduce_all(folder, correct=True):
    maps = {}
    for sec in SECTORS:
        t, q, f, x, y = read_ffi(folder, sec, correct)
        d = extract(t, q, f, x, y)
        dt = (600 if sec < 70 else 200) / 3600
        assert abs(np.median(np.diff(t)) * 24 - dt) < 1e-4
        maps[sec] = dict(t=t, q=q, dt=dt, **d)
    return maps


def robust_sigma(v):
    v = np.asarray(v)
    return np.median(abs(v - np.median(v))) * 1.4826022


@dataclass
class Event:
    sec: int
    k: int
    t0: float
    x: np.ndarray
    y: np.ndarray
    dt: float
    sig: float
    w: np.ndarray
    area: float
    err: float
    wing: np.ndarray
    model: np.ndarray
    displacement: float


def sector_data(maps, flux="profile", flags=0):
    """Return (time [BTJD], flux [relative], exposure [hours], scatter [relative])."""
    z = {}
    for s, a in maps.items():
        times, raw, dt = a["t"], a[flux], float(a["dt"])
        ok = (
            np.isfinite(raw) & (abs(times - ASTEROID) > 0.25) & ((a["q"] & ~flags) == 0)
        )
        t, v = times[ok], raw[ok]
        neighbor = np.diff(t) * 24 < 1.1 * dt
        sig = robust_sigma(np.diff(v)[neighbor]) / np.sqrt(2)
        z[s] = t, v, dt, sig
    return z


def event(
    s, k, t0, sector, hw=1.25, inner=2, outer=5, degree=1, wingfrac=0.65, shift=0
):
    t, v, dt, sig = sector
    mid = t0 + PERIOD * k + shift / 24.0
    ix = np.searchsorted(t, [mid - outer / 24, mid + outer / 24])
    x = (t[ix[0] : ix[1]] - mid) * 24
    raw = v[ix[0] : ix[1]]
    w = np.maximum(0, np.minimum(x + dt / 2, hw) - np.maximum(x - dt / 2, -hw))
    if w.sum() < 1.995 * hw:
        return None
    wing = abs(x) > inner
    X = np.column_stack([x**i for i in range(degree + 1)])
    for loop in range(2):
        if (
            min(sum(wing & (x > 0)), sum(wing & (x < 0))) * dt
            < (outer - inner) * wingfrac
        ):
            return None
        H = np.linalg.pinv(X[wing])
        fit = X @ (H @ raw[wing])
        if loop == 0:
            wing &= abs(raw - fit) < 4 * sig
    if fit.min() <= 0.5:
        return None
    # Divide area by the extrapolated baseline at the center, not point by point.
    base = H[0] @ raw[wing]
    y = (raw - fit) / base * 1e6
    scale = sig / base * 1e6
    p = w @ X @ H
    return Event(
        s,
        k,
        mid,
        x,
        y,
        dt,
        scale,
        w,
        float(w @ y),
        scale * np.sqrt(w @ w + p @ p),
        wing,
        fit,
        shift,
    )


def all_events(sectors, t0, shift=0, hint=None, **kw):
    E = []
    for s, a in sectors.items():
        span = (a[0][[0, -1]] - t0 - shift / 24) / PERIOD
        for k in range(int(np.ceil(span[0])), int(np.floor(span[1])) + 1):
            if hint is not None and (s, k) not in hint:
                continue
            e = event(s, k, t0, a, shift=shift, **kw)
            if e is not None:
                E.append(e)
    return E


def pool(events):
    areas = np.array([e.area for e in events])
    sig = np.array([e.err for e in events])
    return np.average(areas, weights=1 / sig**2), np.sum(1 / sig**2) ** -0.5


def profile_width(E):
    xx = np.concatenate([e.x for e in E])
    yy = np.concatenate([e.y for e in E])
    ww = np.concatenate([np.full(len(e.y), e.sig**-2) for e in E])
    dd = np.concatenate([np.full(len(e.y), e.dt) for e in E])

    def measures(width):
        m = np.clip((width / 2 - abs(xx)) / dd + 0.5, 0, 1)
        depth = -np.sum(m * ww * yy) / np.sum(m * m * ww)
        chi = np.sum((yy + m * depth) ** 2 * ww)
        return chi, depth

    r = minimize_scalar(
        lambda d: measures(d)[0],
        bounds=(1.5, 2.45),
        method="bounded",
        options={"xatol": 1e-7},
    )
    ybar = np.array([np.mean(e.y[abs(e.x) < 0.65]) for e in E])
    wbar = np.array([1 / e.err**2 for e in E])
    dalt = np.average([e.area for e in E], weights=wbar) / np.average(
        ybar, weights=wbar
    )
    return r.x, measures(r.x)[1], dalt


GM = 1.3271244e11
C = 299792.458
REARTH = 6378.1
ECC = 0.01606
OMEGA = 324.71
K = 73.03


def geometry(m=1.08, period=PERIOD, e=ECC, omega=OMEGA, K1=K):
    p = period * 86400
    f = p * K1**3 * (1 - e * e) ** 1.5 / (2 * np.pi * GM)
    mtot = np.sqrt(m**3 / f)
    a = (GM * mtot * (p / (2 * np.pi)) ** 2) ** (1 / 3)
    esw = e * np.sin(np.deg2rad(omega))
    v = 2 * np.pi * a / p / np.sqrt(1 - e * e)
    r = a * (1 - e * e) / (1 + esw)
    return np.sqrt(4 * GM * m * r / C**2), v * (1 + esw), v * (1 - esw)


def chord(u1=0.45, u2=0.20):
    # Ratio of mean surface brightness along a diameter to the disk mean.
    return (1 - u1 * (1 - np.pi / 4) - u2 * (5 / 3 - np.pi / 2)) / (1 - u1 / 3 - u2 / 6)


def limit(rwd, m=1.08, u1=0.45, u2=0.20, **kw):
    rE, vL, vO = geometry(m, **kw)
    x2 = (rwd * REARTH / rE) ** 2
    positive = rE * rE * np.where(x2 <= 1, 2 - x2, 1 / np.maximum(x2, 1))
    return 4 * chord(u1, u2) * positive * 1e6 / (vL * vO * 3600**2)


def check():
    # Independent check via positive radial point-source excess. The outer
    # image can be obscured only for Rwd>RE. Integrate image magnification
    # excess in units where the Einstein radius is one.
    from scipy.integrate import quad

    for x in [0, 0.1, 0.43, 0.9, 1.0, 1.1, 2.0, 4.0]:
        # 2*u*(A_plus-1) == 2*u*abs(A_minus).
        def integrand(u):
            v = np.hypot(u, 2)
            return 4 / (v * (u * u + 2 + u * v))

        edge = abs(x - 1 / x) if x > 0 else np.inf
        radial_area = quad(integrand, edge if x > 1 else 0, np.inf, epsabs=1e-11)[0]
        if x < 1:
            radial_area += quad(integrand, 0, edge, epsabs=1e-11)[0]
        theory = 2 - x * x if x <= 1 else x**-2
        assert np.isclose(radial_area, theory, atol=1e-10, rtol=0)


def control_bank(sectors, E, **kw):
    """Use complete windows displaced by integer cadences. Keep center phase shifts
    on a 20-minute grid. Avoid passing within 7 h of real conjunctions in either
    direction and preserve quality requirements and the same asteroid mask.
    Each real event has its own bank of controls no further than 5.15 days away.
    """
    controls = []
    for e in E:
        seq = []
        for h in range(-370, 371):
            delta = h / 3
            center = e.t0 + delta / 24
            if (
                min(
                    abs((center - t0 + 0.5 * PERIOD) % PERIOD - 0.5 * PERIOD) * 24
                    for t0 in (PULSE, OCC)
                )
                < 7
            ):
                continue
            c = event(
                e.sec, e.k, e.t0 - e.k * PERIOD, sectors[e.sec], shift=delta, **kw
            )
            if c is not None:
                seq.append(c)
        if not seq:
            raise RuntimeError("no controls")
        controls.append(seq)
    return controls


def pulse_test(E, bank, rng, n=30000):
    """Fixed real-event weights, resampled from same-event control bank."""
    z = 0.0
    w = np.array([1 / e.err**2 for e in E])
    w /= w.sum()
    for j, b in enumerate(bank):
        q = np.array([c.area for c in b])
        z += w[j] * rng.choice(q, size=n)
    return z


def eclipse_test(E, bank, rng, n=30000):
    """Bootstrap eclipse widths from empirical noise and injected eclipses.
    For every control, map residuals to the same subexposure phase as its
    associated real event. Within each eclipse compare box fits on a grid.
    """
    grid = np.linspace(1.65, 2.35, 351)
    width, depth, _ = profile_width(E)

    def step(x, dt, d):
        return np.clip((d / 2 - abs(x)) / dt + 0.5, 0, 1)

    # With fixed exposure phase per event, the squared model norm is deterministic.
    den = np.zeros_like(grid)
    num = np.zeros((n, len(grid)), dtype="f")
    for e, b in zip(E, bank):
        x = e.x[abs(e.x) < 1.25 + e.dt / 2]
        observed = []
        for c in b:
            delta = np.abs(c.x[:, None] - x)
            idx = delta.argmin(axis=0)
            if delta[idx, np.arange(len(idx))].max() < 0.1 * e.dt:
                observed.append(c.y[idx])
        assert len(observed) > 20
        y = np.array(observed) - depth * step(x, e.dt, width)[None, :]
        model = step(x[:, None], e.dt, grid[None, :])
        den += np.sum(model**2, axis=0) / e.sig**2
        cov = (y @ model) / e.sig**2
        num += cov[rng.integers(0, len(y), size=n)]
    idx = np.argmax(num**2 / den, axis=1)
    return grid[idx]


def sample_step(x, dt, D, ingress=0):
    if ingress == 0:
        return np.clip((D / 2 - abs(x)) / dt + 0.5, 0, 1)

    # Uniform WD disappearing behind a locally straight stellar limb.
    # D is time from half-depth to half-depth; 'ingress' is first-to-second contact.
    def anti(z):
        zz = np.clip(z, -1, 1)
        w = np.sqrt(1 - zz * zz)
        return z * (0.5 + (np.arcsin(zz) + zz * w) / np.pi) + 2 / (3 * np.pi) * w**3

    z = (D - 2 * abs(x)) / ingress
    return (anti(z + dt / ingress) - anti(z - dt / ingress)) * ingress / (2 * dt)


def width_signals(E, center, ingress):
    xx = np.concatenate([e.x for e in E]) - center
    yy = np.concatenate([e.y for e in E])
    ww = np.concatenate([np.full(len(e.y), e.sig**-2) for e in E])
    dd = np.concatenate([np.full(len(e.y), e.dt) for e in E])
    grid = np.linspace(1.60, 2.30, 701)
    keep = abs(xx) < 1.45
    template = sample_step(xx[keep, None], dd[keep, None], grid[None, :], ingress)
    coef = template.T @ (yy[keep] * ww[keep])
    den = (template**2).T @ ww[keep]
    j = np.argmax(coef**2 / den)
    return grid[j], -coef[j] / den[j]


def local_starspots(maps, E):
    # Empirical test for broad quasi-sinusoidal rotational variability leaking
    # into the pulse window. Estimate the maximum effect of a pure 6.04-day
    # sinusoid with 1% semi-amplitude through the linear continuum operator.
    aa = []
    norm = []
    for e in E:
        v = np.exp(2j * np.pi * e.x / (24 * 6.0429)) * 0.01 * 1e6
        X = np.column_stack([np.ones(len(e.x)), e.x])
        resid = v - X @ np.linalg.lstsq(X[e.wing], v[e.wing], rcond=None)[0]
        aa.append(abs(e.w @ resid))
        norm.append(np.mean(e.model))
    return max(aa), min(norm), max(norm)


def sensitivity(maps):
    """All tests retain original times and shift/vary a single choice only."""
    checks = []
    for flux, kw in [
        ("profile", {}),
        ("core", {}),
        ("square", {}),
        ("profile", dict(degree=2)),
        ("profile", dict(inner=1.75, outer=4.0)),
        ("profile", dict(inner=2.5, outer=6.0)),
        ("profile", dict(hw=1.0)),
        ("profile", dict(hw=1.5)),
        ("profile", dict(shift=-3 / 60)),
        ("profile", dict(shift=3 / 60)),
    ]:
        sectors = sector_data(maps, flux=flux)
        E = all_events(sectors, PULSE, **kw)
        occ_events = all_events(
            sectors, OCC, **{k: v for k, v in kw.items() if k not in ("shift", "hw")}
        )
        width, depth, eq = profile_width(occ_events)
        A, sig = pool(E)
        checks.append(
            [
                flux + " " + str(kw),
                len(E),
                round(A, 2),
                round(sig, 2),
                round(width, 4),
                round(eq, 4),
                round(depth, 1),
                round(A * width, 1),
            ]
        )
    return checks


def late_partial(maps):
    sec = sector_data(maps)[72]
    # The unpaired k=-1 event has no clean pre-wing at 2–5 h. Quantify how
    # little usable clean photometry is available; exclude from primary analysis.
    t, v, dt, sig = sec
    x = 24 * (t - (PULSE - PERIOD))
    return [int(sum((x > i) & (x < j))) for i, j in [(-5, -2), (-1.25, 1.25), (2, 5)]]


def check_coherence(sectors, E):
    # Apply a common phase shift to all 8 retained cycles, discarding trials
    # with fewer than 5 usable cycles. This is a sensitivity check, not an
    # independent archive or an independent shift-by-shift p-value.
    scores = []
    hint = {(e.sec, e.k) for e in E}
    for h in range(-370, 371):
        delta = h / 3
        if (
            abs(delta) < 7
            or abs(delta - (OCC - PULSE) * 24) < 7
            or abs(delta - (OCC - PULSE + PERIOD) * 24) < 7
        ):
            continue
        events = all_events(sectors, PULSE, shift=delta, hint=hint)
        if len(events) >= 5:
            a, s = pool(events)
            scores.append([delta, len(events), a / s])
    return np.array(scores)


def null_occultation(E, ctr, rng, n=30000):
    # Inject the measured common eclipse into random controls. Check estimated
    # depth scatter from varying stellar activity, background and systematics.
    D, depth, deq = profile_width(E)
    num = 0
    den = 0
    for e, b in zip(E, ctr):
        z = []
        for c in b:
            p = sample_step(c.x, c.dt, D)
            z.append((-c.y @ p, np.sum(p**2)))
        data = np.array(z)[rng.integers(len(z), size=n)]
        num += data[:, 0] / e.sig**2
        den += data[:, 1] / e.sig**2
    return depth - num / den


def check_clock(occ_events):
    rows = []
    for ingress in [0, 0.021, 0.046, 0.080]:
        for shift in [-2, 0, 2]:
            w, d = width_signals(occ_events, shift / 60, ingress)
            rows.append([ingress, shift, round(w, 4), round(d, 2)])
    return rows


def writecsv(p, cols, rows):
    with open(p, "w", newline="") as f:
        wr = csv.writer(f, lineterminator="\n")
        wr.writerow(cols)
        wr.writerows(rows)


def checks(maps, out):
    sectors = sector_data(maps)
    E = all_events(sectors, PULSE)
    occ_events = all_events(sectors, OCC)
    bank = control_bank(sectors, E)
    banko = control_bank(sectors, occ_events)
    width, depth, deq = profile_width(occ_events)
    table = []
    for t, label, bk in [(E, "pulse", bank), (occ_events, "occultation", banko)]:
        for e, a in zip(t, bk):
            table.append(
                [
                    label,
                    e.sec,
                    e.k,
                    round(e.t0, 6),
                    int(sum(e.w > 0)),
                    round(e.area, 2),
                    round(e.err, 2),
                    len(a),
                    round(np.std([c.area for c in a]), 2),
                ]
            )
    writecsv(
        out / "events.csv",
        [
            "event",
            "sector",
            "cycle",
            "btjd",
            "overlapping_cadences",
            "signed_ppm_h",
            "formal_sigma_ppm_h",
            "n_overlapping_controls",
            "control_rms_ppm_h",
        ],
        table,
    )
    s = sensitivity(maps)
    writecsv(
        out / "sensitivity.csv",
        [
            "configuration",
            "n",
            "signed_ppm_h",
            "formal_sigma_ppm_h",
            "width_h",
            "equivalent_h",
            "depth_ppm",
            "product_ppm_h2",
        ],
        s,
    )
    clock = check_clock(occ_events)
    writecsv(
        out / "timing.csv", ["ingress_h", "shift_min", "width_h", "depth_ppm"], clock
    )
    shifts = check_coherence(sectors, E)
    z = shifts[:, 2]
    print("Coherent shifts", len(z), "max formal SNR", z.max(), "std", z.std())
    print("Spot max ppm h, pulse local baseline min/max", local_starspots(maps, E))
    print("S72 k=-1 clean pre/in/post counts", late_partial(maps))
    print("LOO fluences", [round(pool([x for x in E if x is not e])[0], 1) for e in E])
    print(
        "Pulse fluence per exposure length",
        np.round(
            [pool([e for e in E if e.sec in ss])[0] for ss in [[44, 45, 46], [71, 72]]],
            1,
        ),
    )
    rng = np.random.default_rng(6712)
    occ_dist = null_occultation(occ_events, banko, rng)
    print("Fixed-width occultation depth and empirical scatter", depth, occ_dist.std())
    # Forward physical control using compact central chord and a small lens,
    # integrated over actual exposure durations. The large-source template
    # verifies the measurement operator, not the exact lens integral.
    for rad in [0.7, 1.54]:
        rE, vL, vO = geometry()
        Rs = vO * width * 3600 / 2
        inj = []
        for e in E:
            x = e.x[:, None] + e.dt * np.linspace(-0.4995, 0.4995, 1000)
            r = x * vL * 3600 / Rs
            mu = np.sqrt(np.maximum(0, 1 - r * r))
            brightness = np.where(
                abs(r) < 1,
                (1 - 0.45 * (1 - mu) - 0.20 * (1 - mu) ** 2)
                / (1 - 0.45 / 3 - 0.20 / 6),
                0,
            )
            inj.append(
                replace(
                    e,
                    area=e.w
                    @ brightness.mean(axis=1)
                    * 1e6
                    * (2 * rE**2 - (rad * REARTH) ** 2)
                    / Rs**2,
                )
            )
        print(
            "Synthetic central event: injected vs recovered",
            rad,
            limit(rad) / width,
            pool(inj)[0],
        )
    return occ_dist


def ztf_times(d):
    # HJD(UTC) to BJD(TDB), to much better than a minute.
    t = Time(d.hjd.to_numpy(), format="jd", scale="utc").tdb
    xyz = get_body_barycentric("sun", t, ephemeris="builtin").xyz
    n = SkyCoord(RA, DEC, unit="deg").cartesian.xyz
    bt = (
        t.jd
        - 2457000
        + (np.sum(xyz * n[:, None], axis=0) / speed_of_light).to_value("d")
    )
    return ((bt - OCC + 0.5 * PERIOD) % PERIOD - 0.5 * PERIOD) * 24


def colours(data, result, depth=3625.36):
    xp = pd.read_csv(data / "xp.zip")
    assert xp.source_id.eq(668547707285277440).all()
    inputs = {}
    for band in ["TESS.Red", "ZTF.g"]:
        tbl = Table.read(data / f"{band}.xml", format="votable")
        wl = np.array(tbl["Wavelength"]) / 10
        tx = np.array(tbl["Transmission"])
        src = np.interp(wl, xp.wavelength, xp.flux)
        tail = wl > xp.wavelength.max()
        src[tail] = np.median(xp.flux.values[-10:]) * (wl[tail] / 1011.0) ** -2
        inputs[band] = wl, tx, src, tail
    rows = []
    for fid, (temp, logg) in MODELS.items():
        tbl = Table.read(data / f"k{fid}.xml", format="votable")
        model_x = np.array(tbl["WAVELENGTH"]) / 10
        model_y = np.array(tbl["FLUX"])
        # SVO labels the TESS curve as energy response and ZTF.g as photon.
        # Also evaluate photon TESS and truncate both TESS integrals at 1020 nm.
        contrast = []
        for kind in ("nominal", "photon", "truncate"):
            q = []
            for band, (wl, tx, src, tail) in inputs.items():
                assert wl.min() >= model_x.min() and wl.max() <= model_x.max()
                w = tx * (wl if band == "ZTF.g" or kind == "photon" else 1.0)
                if kind == "truncate":
                    w = w * (~tail)
                model = np.interp(wl, model_x, model_y)
                q.append(np.trapezoid(w * model, wl) / np.trapezoid(w * src, wl))
            contrast.append(q[1] / q[0])
        rows.append(
            [
                fid,
                temp,
                logg,
                *np.round(contrast, 4),
                round(contrast[0] * depth / 10000, 4),
            ]
        )
    writecsv(
        result / "colours.csv",
        [
            "koester_id",
            "temperature_K",
            "log_g",
            "ratio",
            "photon_TESS",
            "cut_1020nm",
            "pred_g_pct",
        ],
        rows,
    )
    return np.array(rows)


def loadfield(data):
    m = pd.read_csv(data / "control_g.csv")
    assert m.filtercode.eq("zg").all()
    m = m[m.catflags == 0].copy()
    m["dt_h"] = ztf_times(m)
    m["active"] = abs(m.dt_h) < 0.9
    m["outside"] = abs(m.dt_h) > 2
    m["night"] = m.mjd.astype(int)
    ref = (
        m[m.outside]
        .groupby("oid")
        .agg(
            ra=("ra", "median"),
            dec=("dec", "median"),
            m=("mag", "median"),
            n=("mag", "size"),
            rms=("mag", "std"),
        )
    )
    g = pd.read_csv(data / "control_gaia.csv")
    cc = SkyCoord(g.ra, g.dec, unit="deg")
    match, sep, _ = SkyCoord(ref.ra, ref.dec, unit="deg").match_to_catalog_sky(cc)
    ref["sep"] = sep.arcsec
    ref["color"] = g.bp_rp.values[match]
    ref.loc[ref.sep > 1, "color"] = np.nan
    m["off"] = m.mag - m.oid.map(ref.m)
    for field in ("color", "rms", "m", "n"):
        m[field] = m.oid.map(ref[field])
    return m


def correct(m, ids=OIDS, mincolor=-10, lim=0.05, excl=None):
    t = m[m.oid.isin(ids)].copy()
    use = (m.rms < lim) & (m.n > 20) & ~m.oid.isin(OIDS) & ~m.oid.isin(ids)
    if mincolor > -10:
        use &= m.color >= mincolor
    if excl is not None:
        use &= ~m.oid.isin(excl)
    key = ["field", "ccdid", "qid", "expid"]
    stats = m[use].groupby(key).off.agg(common="median", nref="size")
    t = t.join(stats, on=key)
    t = t[t.nref >= 3].copy()
    t["rel"] = t.off - t.common
    t["rel0"] = t.rel - t.oid.map(t[t.outside].groupby("oid").rel.median())
    t["relc"] = t.rel0
    slopes = []
    for oid, y in t[t.outside].groupby("oid"):
        slope = np.polyfit(y.clrcoeff, y.rel0, 1)[0]
        pos = t.oid == oid
        t.loc[pos, "relc"] -= slope * (t.loc[pos, "clrcoeff"] - y.clrcoeff.median())
        slopes.append(float(slope))
    t["relc"] -= t.oid.map(t[t.outside].groupby("oid").relc.median())
    return t, slopes


def corrstats(t, name, n=30000):
    x = t.copy()
    x["d"] = 1 - 10 ** (-0.4 * x[name])
    y = x[x.active]
    night = y.groupby("night").d.mean()
    rng = np.random.default_rng(2852)
    z = 0.0
    for _, q in y.groupby("night"):
        b = x[x.outside & x.oid.isin(q.oid)].groupby("night").d.mean()
        z += rng.choice(b.to_numpy(), size=n) / len(night)
    return (
        night.mean(),
        np.std(z),
        night.values,
        np.quantile(night.mean() - z, [0.025, 0.975]),
    )


def make_figure(out, ep, area, width, products, raw, ztf, target, grid):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch

    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 11,
            "axes.linewidth": 0.65,
            "text.color": "#152b3b",
            "axes.labelcolor": "#203845",
            "xtick.color": "#3c5260",
            "ytick.color": "#3c5260",
            "axes.edgecolor": "#b4c0c9",
            "xtick.major.size": 0,
            "ytick.major.size": 0,
        }
    )
    fig, axes = plt.subplots(1, 2, figsize=(12.8, 5.7), dpi=140)
    fig.subplots_adjust(left=0.071, right=0.976, bottom=0.176, top=0.740, wspace=0.29)
    blue = "#00669c"
    red = "#b94821"
    gray = "#72889b"
    for ax in axes:
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(axis="y", c="#e4eaf0", lw=0.8, zorder=0)
        ax.set_axisbelow(True)
        ax.tick_params(axis="both", pad=8)
    fig.text(0.022, 0.938, "TIC 63082902", color=blue, fontsize=13, fontweight="bold")
    fig.text(
        0.153,
        0.938,
        "|    Eclipse depths and a test of the brightening at opposite conjunction",
        fontsize=13,
    )
    a, b = axes
    a.set_title(
        "Five eclipse nights in ZTF g",
        loc="left",
        fontsize=15,
        pad=33,
        fontweight="bold",
    )
    b.set_title(
        "Eight pulses and 11 eclipses in TESS",
        loc="left",
        fontsize=15,
        pad=33,
        fontweight="bold",
    )
    a.text(
        0,
        1.041,
        "Each pair uses the same exposures.",
        transform=a.transAxes,
        fontsize=10.5,
        color="#486171",
    )
    b.text(
        0,
        1.041,
        "Upper bound for a smooth K star and an opaque lens.",
        transform=b.transAxes,
        fontsize=10.5,
        color="#486171",
    )
    colors = [gray, blue]
    X = np.arange(len(raw[2]))
    a.vlines(X, ztf[2] * 100, raw[2] * 100, colors="#b2c4d0", lw=2.5)
    for (mean, _, values), cc, lab in zip(
        [raw, ztf], colors, ["Target only", "Differential"]
    ):
        a.scatter(X, values * 100, s=68, color=cc, edgecolor="white", lw=0.9, zorder=3)
        a.axhline(mean * 100, c=cc, ls=(0, (4, 3)), lw=1.2)
        a.text(
            4.42,
            mean * 100,
            f"{mean * 100:.2f}%",
            ha="left",
            va="center",
            fontweight="bold",
            color=cc,
            fontsize=11.7,
            bbox=dict(facecolor="white", lw=0, pad=2),
        )
    a.set_xlim(-0.43, 5.35)
    a.set_ylim(0, 7.0)
    a.set_ylabel("Light lost (%)")
    a.set_xticks(X, labels=target.night.unique().astype(str), fontsize=10)
    a.set_xlabel("Night (MJD, UTC)")
    a.legend(
        handles=[
            Line2D([], [], color=cc, marker="o", ls="", label=lab)
            for cc, lab in zip(colors, ["Target only", "Same-frame correction"])
        ],
        frameon=False,
        loc="lower left",
        fontsize=10.5,
        handletextpad=0.2,
        ncol=2,
        columnspacing=0.8,
    )
    rr = np.linspace(0, 1.85, 360)
    y = area * width / 1000
    err = np.std(products) / 1000
    b.axhspan(y - err, y + err, facecolor="#d6ebf6")
    b.axhline(y, c=blue, lw=1.8)
    b.text(
        0.035,
        y + 0.21,
        f"Measured  {y:.2f} ± {err:.2f}",
        c=blue,
        weight="bold",
        fontsize=10.8,
    )
    b.fill_between(rr, limit(rr, 1.02) / 1000, limit(rr, 1.14) / 1000, color="#f6d9c7")
    b.plot(rr, limit(rr) / 1000, color=red, lw=2.2)
    for r in [0.70, 1.54]:
        v = limit(r) / 1000
        b.scatter([r], [v], edgecolors="white", s=68, color=red, zorder=4)
        b.annotate(
            f"{r:.2f} R⊕",
            (r, v),
            xytext=(-3, -21),
            textcoords="offset points",
            ha="center",
            color=red,
            weight="bold",
        )
    b.set_ylim(0, 7)
    b.set_xlim(0, 1.85)
    b.set_xticks([0, 0.3, 0.6, 0.9, 1.2, 1.5, 1.8])
    b.set_ylabel("Pulse area × eclipse width (10³ ppm h²)")
    b.set_xlabel("White dwarf radius (Earth radii)")
    b.legend(
        handles=[
            Line2D([], [], color=red, lw=2.2, label="Bound at 1.08 M☉"),
            Patch(color="#f6d9c7", label="1.02–1.14 M☉"),
        ],
        frameon=False,
        loc="lower left",
        fontsize=10.5,
        handletextpad=0.5,
        ncol=2,
        columnspacing=1.0,
    )
    fig.text(
        0.07,
        0.023,
        "Dashed lines show equal-night means. The blue band shows empirical scatter. Model systematics are additional.",
        color="#4c6476",
        fontsize=10,
    )
    fig.savefig(out / "diagnostic.png", dpi=140)
    plt.close(fig)


def ztf_check(data, out):
    m = loadfield(data)
    t, slopes = correct(m)
    assert len(t) == 342 and sum(t.active) == 6 and sum(t.outside) == 335
    target = t[t.active].sort_values(["night", "expid"]).copy()

    def stats(label, t, variable):
        depth, scatter, bydate, bounds = corrstats(t, variable)
        print(
            label,
            "depth, empirical scatter, distribution of depth-noise (2.5,97.5%)",
            round(100 * depth, 3),
            round(100 * scatter, 3),
            np.round(100 * bounds, 3),
        )
        return depth, scatter, bydate

    raw = stats("Raw g", t, "off")
    ztf = stats("Differential g", t, "rel0")
    stats("Empirical colour slope g", t, "relc")
    for kw in ({"mincolor": 1.1}, {"mincolor": 0.9}, {"lim": 0.03}):
        d, _ = correct(m, **kw)
        assert sum(d.active) == 6
        stats(str(kw), d, "rel0")
    # The target has the reddest Gaia BP-RP in the sample. Extrapolation of
    # this robust line is a sensitivity test, not a calibration standard.
    from scipy.stats import theilslopes

    trial = t.copy()
    corrected = []
    for _, star in t.iterrows():
        rows = m[
            (m.expid == star.expid)
            & (m.ccdid == star.ccdid)
            & (m.qid == star.qid)
            & (m.field == star.field)
            & (m.n > 20)
            & (m.rms < 0.05)
            & ~m.oid.isin(OIDS)
            & m.color.notna()
        ]
        assert len(rows) >= 3
        slope, intercept, *_ = theilslopes(
            rows.off.values, rows.color.values, method="joint"
        )
        corrected.append(star.off - (intercept + slope * star.color))
    trial["residual"] = corrected
    trial["residual"] -= trial.oid.map(
        trial[trial.outside].groupby("oid").residual.median()
    )
    stats(
        "Extrapolating comparison offsets against Gaia BP-RP, Theil-Sen",
        trial,
        "residual",
    )
    target["theil_sen"] = trial.loc[target.index, "residual"]
    tlo = t[t.outside].copy()
    # Leave one reference out at a time and treat it as a pseudo-target.
    refs = []
    for oid in OIDS:
        b = target[target.oid == oid]
        comp = m[
            (m.field == b.field.iloc[0])
            & (m.ccdid == b.ccdid.iloc[0])
            & (m.qid == b.qid.iloc[0])
            & (~m.oid.isin(OIDS))
            & (m.n > 20)
            & (m.rms < 0.05)
            & m.expid.isin(b.expid)
        ]
        counts = comp.groupby("oid").size()
        assert len(comp) == b.nref.sum()
        print(
            "Field",
            b.field.iloc[0],
            "fainter references",
            sum(comp.off > 0),
            "of",
            len(comp),
            "median comparison offsets (mag)",
            np.round(b.common.values, 4),
        )
        v = tlo[tlo.oid == oid]
        print(
            "Uncorrected to differential scatter (mag)",
            round(v.off.std(), 5),
            round(v.rel0.std(), 5),
        )
        pseudo = []
        for other in counts[counts == len(b)].index:
            # Each comparison plays target once; the true target is always excluded.
            y, _ = correct(m, ids=[other])
            test = y[y.expid.isin(b.expid)]
            assert len(test) == len(b)
            depth = np.mean(1 - 10 ** (-0.4 * test.rel0))
            pseudo.append(depth)
            refs.append([b.field.iloc[0], other, len(b), round(100 * depth, 4)])
        print(
            "Control count, max pseudo-depth (%), target (%):",
            len(pseudo),
            round(100 * max(pseudo), 3),
            round(100 * np.mean(1 - 10 ** (-0.4 * b.rel0)), 3),
        )
    writecsv(
        out / "control_stars.csv",
        ["field", "oid", "n_frames", "mean_differential_depth_pct"],
        refs,
    )
    target[
        ["oid", "expid", "mjd", "dt_h", "nref", "off", "common", "rel0", "theil_sen"]
    ].to_csv(out / "ztf.csv", index=False, float_format="%.7f")
    return raw, ztf, target


def photometry(maps, out):
    sectors = sector_data(maps)
    ep = all_events(sectors, PULSE)
    eo = all_events(sectors, OCC)
    assert len(ep) == 8 and len(eo) == 11
    area, formal = pool(ep)
    width, depth, eq = profile_width(eo)
    print(
        "Fluence (ppm h), formal error, step width (h), depth (ppm), equivalent width (h)",
        np.round([area, formal, width, depth, eq], 4),
    )
    sect = [(44, 45, 46), (71, 72)]
    for group in sect:
        e = [v for v in ep if v.sec in group]
        q = [v for v in eo if v.sec in group]
        print(
            "Sectors",
            group,
            "fluence, formal error",
            np.round(pool(e), 1),
            "width, depth, equivalent width",
            np.round(profile_width(q), 4),
        )
    print("Local baselines use separate clipped wings. The parent ephemeris is fixed.")
    banks = control_bank(sectors, ep)
    banko = control_bank(sectors, eo)
    rng = np.random.default_rng(63082902)
    noise = pulse_test(ep, banks, rng)
    widths = eclipse_test(eo, banko, rng)
    products = (area - noise) * widths
    print(
        "Fluence control scatter and width injection scatter",
        round(noise.std(), 2),
        round(widths.std(), 4),
    )
    print(
        "Product, empirical scatter, central 95% of resamples (ppm h^2)",
        round(area * width, 2),
        round(products.std(), 2),
        np.round(np.quantile(products, [0.025, 0.975]), 1),
    )
    print(
        "Product bounds at 1.08 Msun: (0,0.7,1.54) Earth radii",
        np.round(limit(np.array([0, 0.70, 1.54])), 2),
    )
    print(
        "Bound at M=1.14, radius=1.47 and stronger limb darkening",
        round(limit(1.47, 1.14, 0.65, 0.25), 2),
    )
    return ep, eo, area, width, depth, products


def run(cache, out):
    check()
    maps = reduce_all(cache)
    ep, eo, area, width, depth, products = photometry(maps, out)
    checks(maps, out)
    raw, ztf, target = ztf_check(cache, out)
    grid = colours(cache, out, depth)
    print("Measured g to TESS depth ratio", round(ztf[0] * 1e6 / depth, 3))
    print("DA model g to TESS depth ratios and predicted g depths (%)")
    print(grid[:, [1, 2, 3, 6]])
    make_figure(out, ep, area, width, products, raw, ztf, target, grid)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, default=Path("tic63082902_cache"))
    parser.add_argument("--out", type=Path, default=Path("tic63082902_results"))
    args = parser.parse_args()
    args.cache.mkdir(parents=True, exist_ok=True)
    args.out.mkdir(parents=True, exist_ok=True)
    download(args.cache, args.out)
    run(args.cache, args.out)
