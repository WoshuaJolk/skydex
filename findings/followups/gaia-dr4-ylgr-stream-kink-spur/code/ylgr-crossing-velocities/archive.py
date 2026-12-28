"""Optional raw-data cross-check. Network access requires --download.
Cache public source files and 53 TAP responses in a chosen working directory.
"""

import argparse, hashlib, io, json, tarfile, time
from pathlib import Path
from astropy.io import fits
import numpy as np
import pandas as pd
from scipy.spatial import cKDTree
from geometry import ROOT, PAR, Frame, fy, norm, read, unit, xyz, pmrot, rad
from population import src, make, transformed, loadp

MANIFEST = json.loads((ROOT / "sources.json").read_text())


def download(directory):
    import requests

    directory.mkdir(parents=True, exist_ok=True)
    for item in MANIFEST["archives"]:
        f = directory / item["name"]
        if f.is_file():
            continue
        url = item["url"]
        if url.startswith("https://pypi.org/"):
            listing = requests.get(url, timeout=60)
            listing.raise_for_status()
            url = next(
                z["url"]
                for z in listing.json()["urls"]
                if z["digests"]["sha256"] == item["sha256"]
            )
        res = requests.get(url, timeout=240)
        res.raise_for_status()
        if hashlib.sha256(res.content).hexdigest() != item["sha256"]:
            raise ValueError("Unexpected archive " + f.name)
        f.write_bytes(res.content)
    for item in MANIFEST["tap_responses"]:
        path = directory / (item["name"] + ".parquet")
        if path.is_file():
            continue
        url = MANIFEST["services"][item["service"]]
        params = dict(MANIFEST["tap_parameters"], QUERY=item["query"])
        r = requests.get(url, params=params, timeout=180)
        r.raise_for_status()
        if hashlib.sha256(r.content).hexdigest() != item["sha256"]:
            print(
                "Returned CSV differs in bytes, checking rows and derived measurements",
                path.name,
            )
        d = pd.read_csv(io.BytesIO(r.content), low_memory=False)
        if len(d) != item["rows"]:
            raise ValueError("Row count changed in " + path.name)
        d.to_parquet(path, index=False)
        time.sleep(0.5)


def verify_inputs(directory):
    for item in MANIFEST["archives"]:
        f = directory / item["name"]
        if hashlib.sha256(f.read_bytes()).hexdigest() != item["sha256"]:
            raise ValueError("Bad or obsolete file " + f.name)
    print("Public archive files match published checksums")
    for item in MANIFEST["tap_responses"]:
        f = directory / (item["name"] + ".parquet")
        if (
            len(
                pd.read_parquet(
                    f,
                    columns=[
                        (
                            "source_id"
                            if item["service"] == "gaia"
                            else (
                                "targetid"
                                if item["name"].startswith("mws_")
                                else "coadd_object_id"
                            )
                        )
                    ],
                )
            )
            != item["rows"]
        ):
            raise ValueError("Check exposure count in " + f.name)
    print("TAP response counts match")


def full_frame(directory):
    path = directory / "galstreams-1.2.1.tar.gz"
    with tarfile.open(path) as tar:

        def load(suffix):
            file = next(
                f for f in tar if f.name.endswith("track.st.Ylgr.ibata2024" + suffix)
            )
            return pd.read_csv(io.BytesIO(tar.extractfile(file).read()), comment="#")

        t = load(".summary.ecsv").iloc[0]
        a = load(".ecsv")
    f = Frame()
    m = xyz(t["mid.ra"], t["mid.dec"])
    p = xyz(t["pole.ra"], t["pole.dec"])
    u = unit(np.cross(p, m))
    v = unit(np.cross(u, p))
    f.m = np.stack((v, u, p))
    np.testing.assert_allclose(f.m, PAR["frame_icrs"], atol=2.0e-10)
    p, q, l, s = pmrot(a.ra.values, a.dec.values, f.m)
    a["phi1"] = p
    a["phi2"] = q
    a["mux"] = a.pm_ra_cosdec * l - a.pm_dec * s
    a["muy"] = a.pm_ra_cosdec * s + a.pm_dec * l
    f.t = a.sort_values("phi1").drop_duplicates("phi1")
    return f


def cut(a, stage="train", f=fy):
    if stage == "train":
        a = a[(a.random_index % 2 == 0) & a.radial_velocity_origin.isna()]
    elif stage == "holdout":
        a = a[(a.random_index % 2 != 0) & a.radial_velocity_origin.isna()]
    elif stage == "nonrv":
        a = a[a.radial_velocity_origin.isna()]
    elif stage == "rvs":
        a = a[a.radial_velocity_origin.notna()]
    elif stage != "all":
        raise ValueError
    a = f.transform(a)
    a["g"] = a.phot_g_mean_mag
    a["c"] = a.bp_rp
    a["psi"] = a.y - f.vals(a.x, "phi2")
    a["dx"] = a.mux - f.vals(a.x, "mux")
    a["dy"] = a.muy - f.vals(a.x, "muy")
    a["hxy"] = np.hypot(a.dx, a.dy)
    a["pchi"] = (a.parallax - 0.08) / np.hypot(a.parallax_error, 0.05)
    a["ce"] = 1.0857 * np.hypot(
        1 / a.phot_bp_mean_flux_over_error, 1 / a.phot_rp_mean_flux_over_error
    )
    return a


def quality(a):
    return a[
        (a.ruwe < 1.35)
        & (a.g < 20.5)
        & (abs(a.pchi) < 3)
        & (a.ce < 0.5)
        & (a.c.between(0.2, 1.5))
    ]


def sf(directory, include_vel=True):
    f = fits.getdata(directory / "streamfinder_gaiadr3.fits")
    z = f[f.Stream == 41]
    names = {
        "Gaia": "dr3_id",
        "RAdeg": "ra3",
        "DEdeg": "dec3",
        "pmRA": "a3",
        "pmDE": "d3",
        "Gmag": "g3",
        "B-R": "bp3",
    }
    if include_vel:
        names.update(VHel="rv3", e_VHel="e3", r_VHel="ref3")
    t = pd.DataFrame(
        {v: z[k].astype(z.dtype[k].newbyteorder("=")) for k, v in names.items()}
    )
    t["has_vel"] = (z.r_VHel != 0) & np.isfinite(z.VHel)
    t["x3"], t["y3"] = fy.rot(t.ra3, t.dec3)
    return t


def bright(directory, d, legacy, rv, f):
    from bright import assess, quality as rvs_quality, select as rvs_select

    z = fits.getdata(directory / "SDSSssppDR9_rerun122.fit.gz", 1)
    x, y = fy.rot(z["ra"], z["dec"])
    m = (abs(x) < 24.0) & (abs(y) < 5.5)
    dist, j = cKDTree(xyz(d.ra, d.dec)).query(xyz(z["ra"][m], z["dec"][m]), k=2)
    keep = (dist[:, 0] / rad * 3600 < 1.0) & (dist[:, 1] / rad * 3600 > 1.5)
    ids = np.unique(d.source_id.to_numpy()[j[keep, 0]])
    assert len(ids) == 426
    for name in ["even", "odd"]:
        s = read(name)
        assert np.array_equal(s.source_id.isin(ids), s.sdss == 1)
    a = d[
        (abs(d.x) < 10)
        & (abs(d.y) < 3.5)
        & (d.ruwe < 1.35)
        & (abs(d.pchi) < 3)
        & d.errx.between(0.001, 0.45)
        & d.erry.between(0.001, 0.45)
    ].copy()
    a["known"] = a.source_id.isin(legacy.source_id)
    a["sspp"] = a.source_id.isin(ids)
    a["used"] = a.source_id.isin(read("rvs_members").source_id)
    a["tagged"] = a.source_id.isin(read("rr_measured").source_id)
    a["new"] = ~a.known & ~a.sspp & ~a.used & ~a.tagged
    flags = "rv_expected_sig_to_noise rv_single_outlier_probability rv_nb_transits rv_assumed_sb2".split()
    t = a.merge(
        rv[["source_id", "radial_velocity", "radial_velocity_error"] + flags],
        on="source_id",
    )
    t = t.rename(columns={"radial_velocity": "rv", "radial_velocity_error": "e"})
    t["q"] = rvs_quality(t)
    u = read("bright_rvs")
    assert len(t) == len(u) == 323 and set(u.source_id) == set(t.source_id)
    t = t.set_index("source_id").loc[u.source_id]
    for col in (
        flags + "x y dx dy errx erry cov rv e q known sspp used tagged new".split()
    ):
        np.testing.assert_allclose(
            t[col].astype(float), u[col].astype(float), atol=0.000001
        )
    b = a[(a.g < 17.6) | a.radial_velocity_origin.notna()]
    r = assess(b[b.new])
    c = r[rvs_select(r)].set_index("source_id")
    frozen = read("lum_candidates")
    assert len(a) == 47499 and len(b) == 4563 and len(r) == 4431
    assert set(c.index) == set(frozen.source_id)
    cols = "k bestdist bestq bests gap pred".split()
    np.testing.assert_allclose(c.loc[frozen.source_id, cols], frozen[cols], atol=0.0001)
    assert set(read("blue").source_id) == set(
        a[(a.c < 0.43) & a.g.between(14.0, 16.5)].source_id
    )
    print(
        "Verified 323 RVS spectra, 426 SDSS IDs, 49 bright blue stars and",
        len(frozen),
        "frozen bright-star predictions",
    )

    # The external-latitude trial starts directly from the same two RVS query cones.
    e = f.transform(rv)
    e = e[
        (abs(e.y) >= 3.5)
        & (abs(e.x) < 10)
        & (e.ruwe < 1.35)
        & (abs(e.parallax - 0.08) < 3 * np.hypot(e.parallax_error, 0.05))
        & e.errx.between(0.001, 0.45)
        & e.erry.between(0.001, 0.45)
    ]
    e = e[(~e.source_id.isin(legacy.source_id)) & (~e.source_id.isin(ids))].copy()
    e["dx"] = e.mux - f.vals(e.x, "mux")
    e["dy"] = e.muy - f.vals(e.x, "muy")
    e = e.rename(columns={"radial_velocity": "rv", "radial_velocity_error": "e"})
    u = read("outer_rvs")
    assert set(e.source_id) == set(u.source_id)
    t = e.set_index("source_id").loc[u.source_id]
    for col in flags + "x y dx dy errx erry cov e rv".split():
        np.testing.assert_allclose(
            t[col].astype(float), u[col].astype(float), atol=0.000001
        )
    print("Checked", len(u), "exterior Gaia velocity targets")
    desi = read("desi_candidates")
    matches = pd.concat(
        [pd.read_parquet(g) for g in directory.glob("mws_*.parquet")], ignore_index=True
    )
    assert set(desi.source_id) == set(
        read("wing_candidates").query("survey=='desi'").source_id
    )
    assert set(desi.targetid).issubset(matches.targetid)
    print(
        "Verified public DESI target IDs,",
        len(desi),
        "see survey_checks.py for individual velocities",
    )


def motions(directory, f):
    a = pd.concat(
        [pd.read_parquet(p) for p in sorted(directory.glob("circle_*.parquet"))],
        ignore_index=True,
    ).drop_duplicates("source_id")
    d = cut(a, "all", f)
    print("Total DR4 sources after cone deduplication", len(d))
    # All legacy matches, regardless of velocity availability.
    legacy = sf(directory)
    r, i = cKDTree(xyz(d.ra, d.dec)).query(xyz(legacy.ra3, legacy.dec3), k=2)
    use = (r[:, 0] * 3600 / rad < 0.7) & (r[:, 1] * 3600 / rad > 1.0)
    legacy = legacy.loc[use].copy()
    legacy["source_id"] = d.source_id.to_numpy()[i[use, 0]]
    assert len(legacy) == 917
    q = read("legacy")
    vel = legacy[legacy.has_vel].set_index("source_id")
    assert set(vel.index) == set(q.source_id)
    np.testing.assert_allclose(
        vel.loc[q.source_id, ["rv3", "e3", "ref3"]].to_numpy(),
        q[["rv3", "e3", "ref3"]].to_numpy(),
        atol=0.0001,
    )
    print(
        "Legacy 919-member DR3 sample, 917 DR4 matches including 20 historical velocities"
    )
    # Compare broad sample ID by ID with published tables.
    w = quality(d[d.radial_velocity_origin.isna()])
    w = w[
        (abs(w.x) < 10)
        & (abs(w.y) < 3.5)
        & w.g.between(16.5, 20.5)
        & w.c.between(0.35, 1.12)
        & w.errx.between(0.001, 0.34)
        & w.erry.between(0.001, 0.34)
    ]
    w = w[(abs(w.dx) < 1.6) & (abs(w.dy - 0.85) < 2.45)].copy()
    for j, name in enumerate(["even", "odd"]):
        z = read(name)
        b = w[w.random_index % 2 == j].set_index("source_id")
        assert set(z.source_id) == set(b.index)
        cols = "x y mux muy dx dy errx erry cov g c".split()
        np.testing.assert_allclose(z[cols], b.loc[z.source_id, cols], atol=0.000002)
        assert set(z[z.published == 1].source_id) == set(z.source_id).intersection(
            legacy.source_id
        )
    print("DR4 proper motions, covariances and split verified for", len(w))
    # Reconstruct selection weights for the DECam calibration.
    g = transformed(w, 0.85, 2.45 / 1.6)
    model = make(src(g, PAR["extended_field"])[0], 3, correct=True)
    weights = model.calc(loadp(), "wt")
    w["wmax"] = weights.max(axis=1)
    w["group"] = weights.argmax(axis=1)
    rv = pd.concat(
        [pd.read_parquet(p) for p in sorted(directory.glob("rvgaia*.parquet"))],
        ignore_index=True,
    ).drop_duplicates("source_id")
    a = f.transform(rv)
    cuts = (
        (a.rv_expected_sig_to_noise > 3)
        & (a.rv_single_outlier_probability < 0.2)
        & ~a.rv_assumed_sb2
        & (a.rv_nb_transits >= 3)
        & a.radial_velocity_error.between(0, 10, inclusive="neither")
    )
    cuts &= (
        (abs(a.x) < 10)
        & (abs(a.y) < 3.5)
        & (a.ruwe < 1.35)
        & (abs(a.parallax - 0.08) < 3 * np.hypot(a.parallax_error, 0.05))
        & a.bp_rp.between(0.25, 1.7)
    )
    cuts &= (
        (abs(a.mux - f.vals(a.x, "mux")) < 1)
        & (abs(a.muy - f.vals(a.x, "muy")) < 1)
        & (abs(a.radial_velocity - f.vals(a.x, "radial_velocity")) < 70)
    )
    q = read("rvs_members")
    assert set(a.source_id[cuts]) == set(q.source_id)
    np.testing.assert_allclose(
        a.set_index("source_id").loc[q.source_id, "radial_velocity"], q.rv, atol=0.00001
    )
    print("Checked", len(q), "quality-filtered RVS velocities")
    bright(directory, d, legacy, rv, f)
    return d, w


def sdss(directory, d):
    z = fits.getdata(directory / "SDSSssppDR9_rerun122.fit.gz", 1)
    t = d[
        (abs(d.x) < 10)
        & (abs(d.y) < 3.5)
        & (d.ruwe < 1.35)
        & (abs(d.pchi) < 3)
        & d.c.between(0.2, 1.7)
        & (d.errx < 0.45)
        & (d.erry < 0.45)
    ].copy()
    dist, j = cKDTree(xyz(z["ra"], z["dec"])).query(xyz(t.ra, t.dec), k=2)
    t["sepd"] = dist[:, 0] / rad * 3600
    t["nextd"] = dist[:, 1] / rad * 3600
    t["index_sdss"] = j[:, 0]
    a = (
        t[(t.sepd < 1.0) & (t.nextd > 1.5)]
        .copy()
        .sort_values("sepd")
        .drop_duplicates("index_sdss")
    )
    u = read("sdss")
    assert set(a.source_id) == set(u.source_id)
    rows = a.set_index("source_id").loc[u.source_id].index_sdss.to_numpy()
    for col in [
        "plate",
        "mjd",
        "fiber",
        "radVel",
        "radVelErr",
        "FeH",
        "alphFe",
        "logg",
        "Teff",
    ]:
        np.testing.assert_allclose(z[col][rows].astype(float), u[col], atol=0.00001)
    print("Verified", len(rows), "stellar SDSS spectra and Gaia matches")
    n = read("wings_test")
    n = n[(n.survey == "sspp") & n.candidate].iloc[0]
    k = (z["plate"] == n.plate) & (z["fiber"] == n.fiber) & (z["mjd"] == n.mjd)
    np.testing.assert_allclose(z["radVel"][k].astype(float), n.rv, atol=0.00001)
    print(
        "Northern failed candidate",
        int(n.plate),
        int(n.mjd),
        int(n.fiber),
        float(z["radVel"][k][0]),
    )


def read_del(f):
    b = pd.read_parquet(f)
    for col in b.columns[3:]:
        b[col] = b[col].astype(
            "int32"
            if col in ("ext_xgb", "flags_gold", "flags_foreground")
            else "float32"
        )
    b = b.rename(
        columns={
            **{f"psf_mag_aper_8_{k}": "raw" + k for k in "gri"},
            **{f"psf_mag_err_aper_8_{k}": "err" + k for k in "gri"},
        }
    )
    b["g0"] = b.rawg - 3.186 * b.ebv_sfd98
    b["r0"] = b.rawr - 2.140 * b.ebv_sfd98
    b["i0"] = b.rawi - 1.569 * b.ebv_sfd98
    b["gr"] = b.g0 - b.r0
    b["ri"] = b.r0 - b.i0
    return b


def iterate(directory):
    for f in sorted(directory.glob("delve_*1.74.parquet")):
        yield read_del(f)


def match(directory, a):
    tree = cKDTree(xyz(a.ra.values, a.dec.values))
    rows = []
    for b in iterate(directory):
        i, j = tree.query(
            xyz(b.ra.values, b.dec.values), distance_upper_bound=0.7 * rad / 3600
        )
        ok = i < 0.7 * rad / 3600
        b = b[ok].copy()
        b["sep"] = i[ok] / rad * 3600
        b["source_id"] = a.source_id.to_numpy()[j[ok]]
        rows.append(b.drop(columns=["ra", "dec"]))
    d = (
        pd.concat(rows)
        .sort_values("sep")
        .drop_duplicates("source_id")
        .drop_duplicates("coadd_object_id")
    )
    return a.merge(d, on="source_id", how="left")


def select_photo(a):
    return (
        (a.ext_xgb.isin([0, 1]))
        & (a.flags_gold == 0)
        & (a.flags_foreground == 0)
        & (abs(a.x) < 7.2)
        & (abs(a.y) < 3.5)
    )


def clean(b):
    return b[
        select_photo(b)
        & b.errg.between(0.0001, 0.05)
        & b.errr.between(0.0001, 0.05)
        & b.erri.between(0.0001, 0.055)
        & (b.sep < 0.5)
    ].copy()


def select(b, w=0.7):
    m = b.r0 - 0.021 * b.x
    return (
        b[
            (b.wmax > w)
            & m.between(18.16, 20.49)
            & b.gr.between(0.04, 0.68)
            & b.ri.between(-0.09, 0.43)
        ]
        .copy()
        .reset_index(drop=True)
    )


def photometry(directory, w):
    b = select(clean(match(directory, w)))
    z = read("photomember")
    assert set(b.source_id) == set(z.source_id)
    for col in ["r0", "gr", "ri", "errg", "errr", "erri", "wmax"]:
        np.testing.assert_allclose(
            b.set_index("source_id").loc[z.source_id, col], z[col], atol=0.00001
        )
    print("Verified", len(z), "DELVE color matches")


def census(directory):
    """Nearest entries in the compilation associated with Stellar Streams in the Gaia Era."""
    from geometry import fromfit

    t = fits.getdata(directory / "all_streams_unique.fits", 1)
    use = ("source_id", "ra", "dec", "name", "reference", "Vr", "Vr_err", "d_orb")
    dtypes = {"source_id": "int64", "name": str, "reference": str}
    a = pd.DataFrame({k: t[k].astype(dtypes.get(k, "float64")) for k in use})
    y = a[a.name == "Ylgr"]
    assert len(a) == 80162 and a.name.nunique() == 92
    assert len(y) == 919 and set(y.reference) == {"Ibata2024"}
    s = read("legacy")
    old = y[y.Vr.notna()].set_index("source_id")
    assert len(s) == 20 and set(old.index) == set(s.dr3_id)
    np.testing.assert_allclose(
        old.loc[s.dr3_id, ["Vr", "Vr_err"]], s[["rv3", "e3"]], atol=1.0e-6
    )
    s = s[["source_id", "ra", "dec"]].copy()
    tags = read("stars")
    s["tag"] = s.source_id.map(tags.set_index("source_id").tag).fillna("legacy")
    sdss = tags[tags.tag.str.startswith("extra_")]
    giant = read("luminous_measured")
    giant = giant[giant.rv.notna()].copy()
    giant["tag"] = np.where(giant.q, "bright_C", "flagged")
    outer = read("outer_rvs")
    outer = outer[outer.keep].assign(tag="outer_C")
    z = pd.concat(
        [s, sdss[s.columns], giant[s.columns], outer[s.columns]], ignore_index=True
    )
    chord, j = cKDTree(xyz(a.ra, a.dec)).query(xyz(z.ra, z.dec))
    u = a.iloc[j].reset_index(drop=True)
    out = z[["source_id", "tag"]].copy()
    out["nearest_dr3"] = u.source_id
    out["arcsec"] = 2 * np.arcsin(chord / 2) / rad * 3600
    out["stream"] = u.name
    out["reference"] = u.reference
    match = out.arcsec < 1.0
    assert (
        len(out) == 25
        and match.sum() == 20
        and (out.nearest_dr3[match].values == read("legacy").dr3_id.values).all()
    )
    out[["Vr", "Vr_err", "d_orb"]] = u[["Vr", "Vr_err", "d_orb"]].where(match)
    for i in out[match & (out.tag != "legacy")].index:
        q = tags[tags.source_id == out.source_id[i]].iloc[0]
        out.loc[i, "alternate_rv"] = fromfit(
            int(q.branch), np.array([q.x]), np.array([q.y]), np.array([out.d_orb[i]])
        ).vr[0]
    return out


def check_census(directory):
    out = census(directory)
    pd.testing.assert_frame_equal(out, read("census"), atol=1.0e-6, rtol=1.0e-8)
    print(
        "Verified 20 historical velocities against the Bonaca and Price-Whelan compilation"
    )
    print(out[out.tag != "legacy"].round(3).to_string(index=False))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "directory", type=Path, help="Working directory outside this code package"
    )
    parser.add_argument(
        "--download", action="store_true", help="Fetch missing public archive files"
    )
    args = parser.parse_args()
    if args.download:
        download(args.directory)
    verify_inputs(args.directory)
    f = full_frame(args.directory)
    d, w = motions(args.directory, f)
    sdss(args.directory, d)
    photometry(args.directory, w)
    check_census(args.directory)
