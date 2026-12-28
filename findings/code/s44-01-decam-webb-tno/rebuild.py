"""Optional DECam retrieval, image reduction and centroid replication.
Use from the directory containing the tables. The cache can be populated in advance.
"""

from pathlib import Path
import argparse, os, hashlib, sys
import requests
import numpy as np, pandas as pd
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates, spline_filter
from scipy.optimize import least_squares


def norm(x):
    return np.linalg.norm(x, axis=-1)


sec = 206264.806247


def axes(a, d):
    a, d = np.deg2rad([a, d])
    return [np.array([np.cos(a) * np.cos(d), np.sin(a) * np.cos(d), np.sin(d)])]


def path(r):
    return Path("cache") / (r.key + "-" + str(r.hdu) + ".fits")


D = None


def astrometry(r):
    name = r.key + "-" + str(r.hdu)
    k = np.load(D / (name + ".npz"))
    p = k["kernel"].astype(float)
    f = spline_filter(p)
    d = k["stamps"][0]
    yy, xx = np.mgrid[-8:9, -8:9]
    sy = d[46 + yy, 46 + xx]
    M = np.column_stack([np.ones(xx.size), xx.ravel(), yy.ravel()])

    def fun(v, fit=False):
        u = map_coordinates(
            f, [yy + 11.0 - v[1], xx + 11.0 - v[0]], order=3, prefilter=False
        )
        a = np.column_stack([M, u.ravel()])
        beta = np.linalg.lstsq(a, sy.ravel(), rcond=None)[0]
        if fit:
            return beta[-1]
        return (sy.ravel() - a @ beta) / r.sigma

    opt = least_squares(fun, [0.0, 0.0], bounds=(-3.5, 3.5), diff_step=1.0e-4)
    da, db = opt.x
    w = WCS(fits.getheader(path(r), 1))
    x, y = r.x + da, r.y + db
    ra, de = w.all_pix2world([[x, y]], 0)[0]
    pred = w.all_pix2world([[r.x, r.y]], 0)[0]
    assert norm(axes(*pred)[0] - axes(r.pra, r.pde)[0]) * sec < 0.005
    east = (ra - r.pra) * 3600 * np.cos(np.deg2rad(r.pde))
    north = (de - r.pde) * 3600.0
    flux = fun(opt.x, True)
    return dict(
        key=r.key,
        hdu=r.hdu,
        date=r.date,
        mjd=r.mjd,
        ra=ra,
        dec=de,
        x=x,
        y=y,
        pra=r.pra,
        pde=r.pde,
        dx=da,
        dy=db,
        east=east,
        north=north,
        snr=r.s,
        mag=r.magzero - 2.5 * np.log10(max(1.0, flux)),
        flux=flux,
        sci=r.psf,
        ref=r.psfr,
        stat=r.alt,
        origin=r.test,
        limit=any(abs(opt.x) > 3.49),
    )


def download(url, p, sha=None):
    p.parent.mkdir(exist_ok=True)
    if not p.exists():
        print("fetching", p, flush=True)
        with requests.get(url, stream=True, timeout=150) as res:
            res.raise_for_status()
            tmp = p.with_suffix(".partial")
            h = hashlib.md5()
            with tmp.open("wb") as out:
                for b in res.iter_content(1 << 20):
                    out.write(b)
                    h.update(b)
            if sha is None and h.hexdigest() != url.rstrip("/").split("/")[-1]:
                raise ValueError(p)
            with fits.open(tmp) as af:
                assert len(af) > 1
            tmp.replace(p)
    if sha and hashlib.sha256(p.read_bytes()).hexdigest() != sha:
        raise ValueError("changed archive " + str(p))


def frames(keys):
    names = set()
    for r in keys.itertuples():
        names.update(k + "-" + str(r.hdu) + ".fits" for k in [r.key, r.ref])
    table = pd.read_csv("archives.csv")
    assert names <= set(table.file)
    for r in table[table.file.isin(names)].itertuples():
        download(r.url, Path("cache") / r.file, r.sha256)


def measure(tab):
    import json
    from fixed44 import fixed

    global D
    out = []
    for r in tab.itertuples():
        D = Path("products") / r.source
        D.mkdir(exist_ok=True, parents=True)
        name = D / (path(r).stem + ".json")
        if not name.exists():
            fixed(r, r.ref, D)
        a = json.loads(name.read_bytes())
        if r.source in ("newr", "previous-r", "early-r", "ext2024") and np.isfinite(
            a["s"]
        ):
            out.append(astrometry(type("Row", (), a)))
    if out:
        df = pd.DataFrame(out)
        df["passed"] = (df.snr >= 3) & (df.stat >= 2) & ~df.limit
        df.to_csv("products/recalculated.csv", index=False)
        k = pd.read_csv("astrometry.csv").merge(
            df[df.passed], on="key", suffixes=("", "_rebuilt")
        )
        print(
            "Match count and largest coordinate change in arcsec",
            len(k),
            3600 * np.hypot(k.ra - k.ra_rebuilt, k.dec - k.dec_rebuilt).max(),
        )


def discover(plant=False):
    from process import run
    from solar import injectlist
    from fastlink import prod
    from fastfit import fit
    from confirm import projections

    q = pd.read_csv("choices.csv")
    for r in q.itertuples():
        download(
            "https://astroarchive.noirlab.edu/api/retrieve/" + r.md5sum + "/",
            Path("mosaics") / (r.key + ".fits.fz"),
        )
    if plant:
        injectlist(q)
    for r in q[q.role.eq("science")].itertuples():
        run(r, tests=plant)
    for tab in ["raw", "plant"] if plant else ["raw"]:
        prod("S44", tab, "base", 0)
        root = Path("links") / ("S44-" + tab + "-base-11")
        for sign in [1, -1]:
            fit(root, sign)
            if tab == "raw":
                projections(root, sign)


def tie(r, ga):
    from astropy.time import Time
    from scipy.spatial import cKDTree
    from orbit import axes
    import sep

    file = path(r)
    with fits.open(file) as f:
        w = WCS(f[1].header)
        x0, y0 = max(0, int(r.x) - 535), max(0, int(r.y) - 535)
        z = f[1].data[y0 : int(r.y) + 536, x0 : int(r.x) + 536].astype("f4")
    z[~np.isfinite(z)] = 0
    bg = sep.Background(z)
    bg.subfrom(z)
    d = sep.extract(z, 6.0, err=bg.globalrms, minarea=5)
    xy = np.c_[d["x"], d["y"]]
    m = (
        (d["flag"] == 0)
        & (d["peak"] < 34000)
        & (d["peak"] > bg.globalrms * 18)
        & (d["b"] > 1.0)
        & (d["b"] > 0.65 * d["a"])
    )
    near = cKDTree(xy).query(xy, k=2)[0][:, 1]
    m &= near > 11
    pixel = xy[m] + [x0, y0]
    sc = np.array([3600.0 * np.cos(np.radians(r.dec)), 3600.0])
    pos = (w.all_pix2world(pixel, 0) - [r.ra, r.dec]) * sc
    g = ga[(abs(ga.dec - r.dec) < 0.037) & (abs(ga.ra - r.ra) < 0.042)]
    u, e, n = axes(g.ra.values, g.dec.values)
    vec = np.array([r.ox, r.oy, r.oz])
    para = (
        g.parallax.clip(lower=0).fillna(0.0).values[:, None] * np.c_[e @ vec, n @ vec]
    )
    gpos = (g[["ra", "dec"]].values - [r.ra, r.dec]) * sc + (
        (Time(r.mjd, format="mjd").jyear - 2016.0) * g[["pmra", "pmdec"]].values - para
    ) / 1000.0
    dist, idx = cKDTree(gpos).query(pos)
    delta = pos - gpos[idx]
    ok = dist < 0.6
    for hi in [0.22, 0.13, 0.085]:
        center = np.median(delta[ok], axis=0)
        ok = np.linalg.norm(delta - center, axis=1) < hi
    return [
        r.key,
        len(pixel),
        ok.sum(),
        *np.median(delta[ok], axis=0),
        *np.std(delta[ok], axis=0),
    ]


def ground_ties():
    data = pd.read_csv("astrometry.csv")
    frames(pd.read_csv("measurements.csv").query("key in @data.key"))
    queries = [
        (
            "gd-gaia0",
            "SELECT source_id,ra,dec,pmra,pmdec,phot_g_mean_mag,ruwe,parallax FROM gaiadr3.gaia_source WHERE phot_g_mean_mag BETWEEN 14.5 AND 19.2 AND ruwe<1.4 AND (1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',265.2837181,-29.7286289,0.035)) OR 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',265.1419129,-29.7209200,0.035)) OR 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',264.5693113,-29.6717591,0.035)) OR 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',264.5685404,-29.6715753,0.035)) OR 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',264.5001760,-29.6635024,0.035)) OR 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',264.4997141,-29.6635070,0.035)) OR 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',264.4321487,-29.6550072,0.035)) OR 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',264.4316373,-29.6549100,0.035)) OR 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',264.3690519,-29.6465400,0.035)) OR 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',264.3685215,-29.6464517,0.035)))",
        ),
        (
            "gd-gaia1",
            "SELECT source_id,ra,dec,pmra,pmdec,phot_g_mean_mag,ruwe,parallax FROM gaiadr3.gaia_source WHERE phot_g_mean_mag BETWEEN 14.5 AND 19.2 AND ruwe<1.4 AND (1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',264.3061104,-29.6374794,0.035)) OR 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',264.2858245,-29.6344630,0.035)) OR 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',264.2853886,-29.6343278,0.035)) OR 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',264.2646412,-29.6312296,0.035)) OR 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',263.8138990,-29.5326732,0.035)) OR 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',267.6757023,-29.2860500,0.035)) OR 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',267.7024041,-29.2903775,0.035)) OR 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',267.7025667,-29.2903943,0.035)) OR 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',267.6258177,-29.3431402,0.035)) OR 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',267.5903043,-29.3454386,0.035)))",
        ),
        (
            "gd-gaia2",
            "SELECT source_id,ra,dec,pmra,pmdec,phot_g_mean_mag,ruwe,parallax FROM gaiadr3.gaia_source WHERE phot_g_mean_mag BETWEEN 14.5 AND 19.2 AND ruwe<1.4 AND (1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',267.5507520,-29.3474986,0.035)) OR 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',267.4310490,-29.3512266,0.035)) OR 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',267.1890705,-29.3520165,0.035)) OR 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',267.1274946,-29.3511758,0.035)) OR 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',267.1064384,-29.3507846,0.035)) OR 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',267.0633018,-29.3498045,0.035)) OR 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',266.9982075,-29.3481721,0.035)) OR 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',266.9316200,-29.3460173,0.035)) OR 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',266.8632792,-29.3435105,0.035)) OR 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',266.7698401,-29.3393083,0.035)))",
        ),
        (
            "gd-gaiaX30",
            "SELECT source_id,ra,dec,pmra,pmdec,phot_g_mean_mag,ruwe,parallax FROM gaiadr3.gaia_source WHERE phot_g_mean_mag BETWEEN 14.5 AND 19.2 AND ruwe<1.4 AND (1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',266.7693229,-29.3392974,0.036)) OR 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',266.5079706,-29.3241072,0.036)))",
        ),
        (
            "gd-gaiaY32",
            "SELECT source_id,ra,dec,pmra,pmdec,phot_g_mean_mag,ruwe,parallax FROM gaiadr3.gaia_source WHERE phot_g_mean_mag BETWEEN 14.5 AND 19.2 AND ruwe<1.4 AND (1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',266.4362116,-29.3188952,0.038)) OR 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',266.4356064,-29.3188361,0.038)) OR 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',266.3645679,-29.3133114,0.038)) OR 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',266.2925478,-29.3072793,0.038)))",
        ),
        (
            "gd-gaiaY36",
            "SELECT source_id,ra,dec,pmra,pmdec,phot_g_mean_mag,ruwe,parallax FROM gaiadr3.gaia_source WHERE phot_g_mean_mag BETWEEN 14.5 AND 19.2 AND ruwe<1.4 AND (1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',266.2921661,-29.3072501,0.038)) OR 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',266.2242494,-29.3010698,0.038)) OR 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',266.2236222,-29.3010018,0.038)) OR 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',266.1523534,-29.2940039,0.038)))",
        ),
    ]
    catalog = []
    for tag, q in queries:
        file = Path("cache") / (tag + ".csv")
        if not file.exists():
            resp = requests.get(
                "https://gea.esac.esa.int/tap-server/tap/sync",
                params=dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", QUERY=q),
                timeout=120,
            )
            resp.raise_for_status()
            assert resp.content.startswith(b"source_id")
            file.write_bytes(resp.content)
        catalog.append(pd.read_csv(file))
    gaia = pd.concat(catalog).drop_duplicates("source_id")
    original = pd.read_csv("ground-ties.csv")
    rep = pd.DataFrame(
        [tie(r, gaia) for r in data.itertuples()], columns=original.columns
    )
    rep.to_csv("repeated-ties.csv", index=False)
    assert rep.key.equals(original.key)
    print(
        "Maximum displacement change, arcsec",
        np.max(abs((rep[["east", "north"]] - original[["east", "north"]]).to_numpy())),
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "mode", choices=["all", "figures", "ties", "acquire", "search", "injections"]
    )
    opt = parser.parse_args()
    os.chdir(Path(__file__).resolve().parent)
    if opt.mode == "ties":
        ground_ties()
    elif opt.mode in ["search", "injections"]:
        discover(opt.mode == "injections")
    else:
        q = pd.read_csv("measurements.csv")
        if opt.mode == "figures":
            q = q[
                q.date.isin(
                    [
                        "2024-06-02",
                        "2024-06-08",
                        "2024-07-08",
                        "2025-06-21",
                        "2025-06-27",
                        "2025-06-30",
                    ]
                )
            ]
        frames(q)
        if opt.mode != "acquire":
            measure(q)
            from figures import make

            make(*map(Path, ["products", "cache", "."]))
