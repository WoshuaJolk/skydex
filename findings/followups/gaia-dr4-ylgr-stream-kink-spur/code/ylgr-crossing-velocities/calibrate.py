"""Optional multiple-stream and repeat-spectrum validation from the raw catalog files."""

import argparse
from pathlib import Path
from types import SimpleNamespace
from astropy.io import fits
import numpy as np
import pandas as pd
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree
from geometry import (
    PAR,
    Model,
    pmrot,
    xyz,
    rad,
    norm,
    unit,
    tangent,
    K,
    diagnostic,
    read,
)

FIELDS = ["radVel", "FeH", "alphFe", "Teff", "logg"]


def catalog(directory):
    f = fits.getdata(directory / "streamfinder_gaiadr3.fits")
    names = {
        "Gaia": "source_id",
        "RAdeg": "ra",
        "DEdeg": "dec",
        "pmRA": "pmra",
        "pmDE": "pmdec",
        "Gmag": "g",
        "B-R": "bp",
        "r_VHel": "ref",
        "Stream": "stream",
    }
    return pd.DataFrame(
        {v: f[k].astype(f.dtype[k].newbyteorder("=")) for k, v in names.items()}
    )


def coords(a):
    r = xyz(a.ra, a.dec)
    z = r[a.ref == 0]
    vals, vec = np.linalg.eigh(z.T @ z)
    p = vec[:, 0]
    ey = unit(np.cross(p, z.mean(axis=0)))
    ex = unit(np.cross(ey, p))
    R = np.stack([ex, ey, p])
    x, y, l, s = pmrot(a.ra.values, a.dec.values, R)
    if np.median((l * a.pmra - s * a.pmdec)[a.ref == 0]) < 0:
        R[1:] *= -1
    x, y, l, s = pmrot(a.ra.values, a.dec.values, R)
    a = a.copy()
    a["x"] = x
    a["y"] = y
    a["u"] = l * a.pmra - s * a.pmdec
    a["v"] = s * a.pmra + l * a.pmdec
    return a, SimpleNamespace(m=R)


def robust(o, z, w, minimum):
    B = np.c_[np.ones_like(z), z, z * z]
    wt = w
    for k in range(6):
        p = np.linalg.solve(
            B.T @ (wt[:, None] * B) + np.diag([1e-5, 1e-4, 0.015]), B.T @ (wt * o)
        )
        resid = o - B @ p
        s = np.maximum(minimum, np.sqrt(wt @ (resid**2) / wt.sum()))
        wt = w / np.sqrt(1 + (resid / (1.4 * s)) ** 2)
    return p, s


def probes(a, frame, D, sigma=5.0):
    d = a[a.ref == 0]
    b = a[a.ref != 0]
    rows = []
    for r in b.itertuples():
        z = ((d.x.to_numpy() - r.x + 180) % 360 - 180) / sigma
        w = np.exp(-0.5 * z * z)
        w[abs(z) > 2.6] = 0.0
        if w[z < 0].sum() < 5 or w[z > 0].sum() < 5 or w.sum() < 22:
            continue
        yp, sy = robust(d.y.to_numpy(), z, w, 0.13)
        up, su = robust(d.u.to_numpy(), z, w, 0.11)
        vp, sv = robust(d.v.to_numpy(), z, w, 0.11)
        if (
            abs(r.y - yp[0]) > 3 * sy + 0.30
            or abs(r.u - up[0]) > 3 * su + 0.30
            or abs(r.v - vp[0]) > 3 * sv + 0.30
        ):
            continue
        rows.append(
            [
                r.source_id,
                r.x,
                yp[0],
                up[0],
                vp[0],
                yp[1] / sigma,
                up[1] / sigma,
                vp[1] / sigma,
                sy,
                su,
                sv,
                w.sum(),
            ]
        )
    if not rows:
        return pd.DataFrame()
    t = pd.DataFrame(rows, columns="source_id x y u v yp up vp sy su sv n".split())
    m = Model()
    m.R = frame.m @ PAR["frame_icrs"].T @ PAR["frame_galactic"]
    e, n = tangent(t.x.to_numpy(), t.y.to_numpy())
    sun = m.R @ m.vs
    slope = t.yp.to_numpy() / np.cos(t.y.to_numpy() * rad)
    pm = t.v.to_numpy() - slope * t.u.to_numpy()
    proj = n @ sun - slope * (e @ sun)
    dd = -proj / (K * pm)
    t["Dgal"] = dd
    t["Dcat"] = D
    t["reflex"] = -xyz(t.x, t.y) @ sun
    t["pm"] = pm
    t["sun"] = proj
    for mode, dist in [("gal", dd), ("cat", np.full(len(t), D))]:
        ok = (
            np.isfinite(dist)
            & (dist > 2)
            & (dist < 30)
            & (abs(t.y) < 10)
            & (abs(t.u) > 1.0)
        )
        if mode == "gal":
            ok &= (abs(pm) > 0.5) & (abs(proj) > 40)
        out = diagnostic(
            m,
            t.x.to_numpy(),
            t.y.to_numpy(),
            np.where(ok, dist, 10.0),
            t.u.to_numpy(),
            t.v.to_numpy(),
            t.up.to_numpy(),
            t.vp.to_numpy(),
        )
        speed = np.hypot(out.xdot * np.cos(t.y * rad), out.ydot) * dist
        ok &= speed > 50.0
        t["pred_" + mode] = np.where(ok, out.vr, np.nan)
        t["speed_" + mode] = speed
    t["stream"] = a.stream.iloc[0]
    t["sigma"] = sigma
    return t


def forecasts(directory):
    a = catalog(directory)
    info = pd.read_csv(directory / "sf3_only_table.csv").set_index("SF3 Stream Index")
    rows = []
    for k, b in a.groupby("stream"):
        if k == 41 or (b.ref != 0).sum() < 5 or (b.ref == 0).sum() < 80:
            continue
        d, F = coords(b)
        D = info.loc[k, "Distance_kpc"] if k in info.index else np.nan
        for sigma in [5.0, 3.0, 8.0]:
            r = probes(d, F, D, sigma)
            if len(r):
                r["name"] = info.loc[k, "Stream"] if k in info.index else str(k)
                rows.append(r)
    return pd.concat(rows, ignore_index=True)


def repeat_stars(directory):
    data = fits.getdata(directory / "SDSSssppDR9_rerun122.fit.gz", 1)
    t = pd.DataFrame({k: data[k].astype("float64") for k in data.dtype.names})

    # Keep other survey regions, no source within the Ylgr corridor.
    t = t[~(t.ra.between(145.0, 195.0) & t.dec.between(-55.0, 12.0))].reset_index(
        drop=True
    )
    p = xyz(t.ra, t.dec)
    i, j = cKDTree(p).query_pairs(r=rad / 3600.0, output_type="ndarray").T
    N, g = connected_components(
        coo_matrix((np.ones(len(i)), (i, j)), shape=(len(p), len(p))), directed=False
    )
    t["grp"] = g
    t = t[t.grp.duplicated(keep=False)]
    a = t.sort_values(["SNR", "mjd", "plate", "fiber"])
    lo, hi = a.drop_duplicates("grp"), a.drop_duplicates("grp", keep="last")
    z = lo.merge(hi, on="grp", suffixes=("_lo", "_hi"))
    z["sep"] = norm(xyz(z.ra_lo, z.dec_lo) - xyz(z.ra_hi, z.dec_hi)) / rad * 3600
    z["gap"] = abs(z.mjd_lo - z.mjd_hi)
    z = z[(z.gap > 0) & (z.sep < 1)].copy()
    return z


def samples(z):
    high = (
        (z.SNR_hi >= 20)
        & (z.Teff_hi.between(5400, 6900))
        & z.FeH_hi.between(-2.4, -1.1)
        & z.logg_hi.between(2.8, 4.8)
    )
    low = (
        (z.SNR_hi >= 20)
        & (z.Teff_lo.between(5400, 6900))
        & z.FeH_lo.between(-2.4, -1.1)
        & z.logg_lo.between(2.8, 4.8)
    )
    out = {}
    for label, sel in [("high", high), ("low", low)]:
        out[label + "_C"] = z[sel & z.SNR_lo.between(14, 20)]
        out[label + "_A"] = z[sel & z.SNR_lo.between(10, 13)]
    out["pair"] = z[
        z.radVelErr_lo.between(4.0, 6.5)
        & (z.radVelErr_hi < 3)
        & z.Teff_hi.between(4800, 6700)
        & z.FeH_hi.between(-2.5, -1.1)
    ]
    out["pair_all"] = z[z.radVelErr_lo.between(4.0, 6.5) & (z.radVelErr_hi < 3)]
    out["pair_direct"] = z[
        z.radVelErr_lo.between(3.9, 6.5)
        & z.radVelErr_hi.between(3.9, 6.5)
        & z.Teff_hi.between(4800, 6700)
        & z.FeH_hi.between(-2.5, -1.1)
    ]
    out["extra_direct"] = z[
        z.radVelErr_lo.between(9.0, 15.0)
        & z.radVelErr_hi.between(6.0, 11.0)
        & z.Teff_hi.between(5400, 6900)
        & z.FeH_hi.between(-2.5, -1.1)
    ]
    out["alpha_low"] = z[low & (z.SNR_lo <= 20) & (z.alphFe_lo < 0)]
    out["alpha_near"] = z[low & (z.SNR_lo <= 20) & (z.alphFe_lo < 0.05)]
    out["alpha_high"] = z[low & (z.SNR_lo <= 20) & z.alphFe_lo.between(0.33, 0.41)]
    return out


def repeats(directory):
    z = repeat_stars(directory)
    s = samples(z)
    print(len(z), "repeat-star groups")
    for label, i, j in [("pair", "pair", "pair"), ("high", "high_C", "high_A")]:
        a, b = s[i], s[j]
        for col in (["radVel"] if i == j else FIELDS):
            x = (a[col + "_lo"] - a[col + "_hi"]).to_numpy()
            y = (b[col + "_lo"] - b[col + "_hi"]).to_numpy()
            e = x[:, None] - y[None, :]
            if i == j:
                e = e[~np.eye(len(x), dtype=bool)]
            q = np.quantile(np.abs(e), 0.68)
            t = read("repeat_contrasts")
            r = t[(t.tag == label) & (t.field == col)].iloc[0]
            np.testing.assert_allclose(q, r.q68, atol=0.0001)
            print(label, col, len(x), len(y), "68% absolute difference", round(q, 3))


def test(directory):
    z = fits.getdata(directory / "streamfinder_gaiadr3.fits")
    b = pd.DataFrame(
        dict(
            source_id=z.Gaia.astype("int64"),
            rv=z.VHel.astype(float),
            err=z.e_VHel.astype(float),
            stream=z.Stream.astype(int),
        )
    )
    b = b.sort_values("err", kind="stable").drop_duplicates(["source_id", "stream"])
    a = (
        forecasts(directory)
        .drop_duplicates(["source_id", "stream", "sigma"])
        .merge(b, on=["source_id", "stream"], how="left", validate="many_to_one")
    )
    f = a[(a.err > 0) & (a.err <= 20) & (a.sigma == 5) & a.pred_gal.notna()].copy()
    z = read("benchmark")
    joined = f.merge(z, on=["stream", "source_id"], validate="one_to_one")
    assert len(joined) == len(f) == len(z)
    np.testing.assert_allclose(joined.pred_gal_x, joined.pred_gal_y, atol=0.0001)
    f["error"] = abs(f.pred_gal - f.rv)
    f["baseline"] = abs(f.reflex - f.rv)
    print(
        "All stars",
        len(f),
        f.error.median().round(3),
        "solar reflex",
        f.baseline.median().round(3),
    )
    print(
        "Equal stream weighting, median",
        f.groupby("stream").error.median().median().round(3),
    )


def gravity(directory):
    """Compare Sloan atmospheric parameters with a fixed distance and stellar sequence."""
    from geometry import fy
    from scipy.interpolate import PchipInterpolator

    s = fits.getdata(directory / "SDSSssppDR9_rerun122.fit.gz", 1)
    names = "ra dec Ar rpsf gpsf SNR Teff TeffErr logg loggErr FeH radVel plate mjd fiber".split()
    t = pd.DataFrame({k: s[k].astype(float) for k in names})
    a = read("stars")
    g = read("clusters")
    g = g[g.name == "NGC_5272"].iloc[0]
    sep = norm(xyz(t.ra, t.dec) - xyz(*fy.sky(g.x, g.y))) / rad * 60 / g.r_h
    t["rh"] = sep
    control = t[
        (sep < 8.0)
        & (abs(t.radVel - g.rv) < 20)
        & (abs(t.FeH + 1.50) < 0.35)
        & (t.SNR >= 10)
        & (t.loggErr > 0)
        & (t.TeffErr > 0)
        & t.Teff.between(4500, 6600)
    ].copy()
    pairs = cKDTree(xyz(control.ra, control.dec)).query_pairs(
        1 / 3600.0 * rad, output_type="ndarray"
    )
    if len(pairs):
        i, j = pairs.T
        bad = np.where(control.SNR.values[i] < control.SNR.values[j], i, j)
        control = control.drop(control.index.values[bad])
    control["D"] = g.D
    control["tag"] = "M3"
    control["iso"] = 2
    control["r0"] = control.rpsf - control.Ar

    dist, i = cKDTree(xyz(t.ra, t.dec)).query(xyz(a.ra, a.dec))
    match = dist / rad * 3600 < 1.0
    assert np.array_equal(match, a.sdss_Teff.notna())
    y = (
        t.iloc[i]
        .reset_index(drop=True)
        .where(match[:, None].repeat(len(t.columns), axis=1))
    )
    y["tag"] = a.tag
    y["D"] = a.D
    y["r0"] = a.r0.fillna(y.rpsf - y.Ar)
    y["rh"] = np.nan
    y["iso"] = 0
    np.testing.assert_allclose(y.logg, a.sdss_logg, atol=0.0001, equal_nan=True)

    phot = pd.read_csv(directory / "asas_ylgr.csv").set_index("source_id")
    ids = fits.getdata(directory / "all_streams_unique.fits", 1)
    assert len(phot) == 887 and set(phot.index).issubset(
        set(ids["source_id"][ids["name"] == "Ylgr"])
    )
    for c in ["teff_gspphot", "logg_gspphot", "mh_gspphot"]:
        y[c] = a.source_id.map(phot[c])
    u = pd.concat([y, control], ignore_index=True)
    u["Mr"] = u.r0 - 5 * np.log10(u.D) - 10
    z = read("colors")
    for k in [0, 2]:
        ok = u.iso == k
        c = z[z.iso == k]
        for col in ("logTeff", "logg"):
            u.loc[ok, col + "_fit"] = PchipInterpolator(
                c.Mr, c[col], extrapolate=False
            )(u.Mr[ok])
    u["dlogg"] = u.logg - u.logg_fit
    u["dT"] = u.Teff - 10**u.logTeff_fit
    return u[
        "tag plate mjd fiber SNR FeH rh D r0 Mr iso Teff TeffErr logg loggErr logg_fit dlogg dT teff_gspphot logg_gspphot mh_gspphot".split()
    ]


def check_gravity(directory):
    u = gravity(directory)
    pd.testing.assert_frame_equal(
        u, read("gravity"), check_dtype=False, rtol=1.0e-8, atol=0.0001
    )
    m = u[u.tag == "M3"]
    print("M3 gravity offsets by absolute magnitude")
    print(
        m.groupby(pd.cut(m.Mr, [-4, 1.5, 3.5, 6]), observed=True)
        .dlogg.agg(["size", "median"])
        .round(3)
        .to_string()
    )
    print(
        u[u.tag != "M3"][["tag", "Mr", "logg", "dlogg", "dT", "logg_gspphot"]]
        .round(3)
        .to_string(index=False)
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("directory", type=Path)
    args = p.parse_args()
    test(args.directory)
    repeats(args.directory)
    check_gravity(args.directory)
