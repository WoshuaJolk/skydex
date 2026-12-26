"""ALFALFA pair offsets from the Cornell, Yu et al. and MPA-JHU archives.

Run with --fetch for the first pass, --optical to add the DR7 check and
--verify to cross-check nearest pairs using an Astropy spherical search.
No input spectra or full source catalogs are distributed with these files.
"""

from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

from astropy.coordinates import SkyCoord, search_around_sky
from astropy.io import fits
import astropy.units as u
import numpy as np
import pandas as pd
from scipy.spatial import cKDTree
from scipy.stats import binomtest, spearmanr


RAD = 180 * 3600 / np.pi
C = 299792.458
FILES = {
    "alfalfa.csv": (
        "https://egg.astro.cornell.edu/alfalfa/data/a100files/a100.code12.table2.190808.csv",
        "a029d2786d0c41098777f1c2a17d2a4c993d1654a5144618b7998a537d6bdcd6",
    ),
    "yu22.txt": (
        "https://content.cld.iop.org/journals/0067-0049/261/2/21/revision1/apjsac626bt2_mrt.txt",
        "061b1560f8b4ba15e15f3e0f49ec71d6b6dc1cdeee580cea1f81a43d1ba7b03f",
    ),
    "gal_info_dr7_v5_2.fit.gz": (
        "https://wwwmpa.mpa-garching.mpg.de/SDSS/DR7/Data/gal_info_dr7_v5_2.fit.gz",
        "e0a6d2d1697d6b4cbd5c160ea7cb6a4eb2fdea239d4076b6b5aa9c9ff71f90f1",
    ),
}


def files(data, fetch, sdss):
    data.mkdir(exist_ok=True, parents=True)
    for name, (url, digest) in FILES.items():
        if name.endswith(".fit.gz") and not sdss:
            continue
        path = data / name
        if not path.exists() and fetch:
            print("Fetching", name, flush=True)
            body = subprocess.check_output(
                [
                    "curl",
                    "-q",
                    "-fsSL",
                    "--proto",
                    "=https",
                    "--proto-redir",
                    "=https",
                    "--max-time",
                    "900",
                    "--max-filesize",
                    "85000000",
                    url,
                ]
            )
            if hashlib.sha256(body).hexdigest() != digest:
                raise ValueError(f"Unexpected download for {name}")
            path.write_bytes(body)
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f"Input has changed: {name}")


def load_yu(data):
    # Human-readable 1-based inclusive byte ranges in Yu et al. Table 2.
    fields = {"AGCNr": (5, 10), "Vc": (42, 46), "comment": (150, 154)}
    yu = pd.read_fwf(
        data / "yu22.txt",
        skiprows=46,
        colspecs=[(a - 1, b) for a, b in fields.values()],
        names=list(fields),
    )
    assert len(yu) == 29958 and yu.AGCNr.is_unique
    assert (
        yu.iloc[0].AGCNr == 1 and yu.iloc[0].Vc == 5832 and yu.iloc[0].comment == "1p"
    )
    return yu


def xyz(ra, dec):
    r, d = np.deg2rad(ra), np.deg2rad(dec)
    return np.column_stack((np.cos(r) * np.cos(d), np.sin(r) * np.cos(d), np.sin(d)))


def sep(a, b):
    return 2 * np.arcsin(np.linalg.norm(a - b, axis=1) / 2)


def sample(data):
    alfa = pd.read_csv(data / "alfalfa.csv")
    yd = load_yu(data)
    assert len(alfa) == 31502
    assert yd.AGCNr.is_unique and alfa.AGCNr.is_unique
    cat = alfa.join(yd.set_index("AGCNr"), on="AGCNr")
    sky = xyz(cat.RAdeg_OC, cat.DECdeg_OC)
    radio = xyz(cat.RAdeg_HI, cat.DECdeg_HI)
    cat["offset"] = sep(sky, radio) * RAD
    cat["DA"] = cat.Dist / (1 + cat.Vhelio / C) ** 2
    cat["avgV"] = (cat.Vc + cat.Vhelio) / 2
    cat["D"] = (cat.Vc - cat.Vhelio) / cat.W50
    sel = (
        (cat.HIcode == 1)
        & ((cat.RAdeg_OC != 0) | (cat.DECdeg_OC != 0))
        & (cat.W50 > 0)
        & (cat.SNR >= 6.5)
    )
    sel &= cat.Vhelio.between(1000, 15000) & (cat.Dist > 0) & (cat.offset < 120)
    sel &= cat.comment.isin(["1", "1p"])
    out = cat[sel].sort_values(["DA", "AGCNr"]).reset_index(drop=True)
    print(
        "Catalog",
        len(cat),
        "eligible",
        len(out),
        "distance",
        out.DA.min(),
        out.DA.max(),
    )
    return out


def all_candidates(cat, rmax=500):
    # Distance in kpc on the sky per angular radian. Nearest members first.
    da = cat.DA.values * 1000
    x = xyz(cat.RAdeg_OC, cat.DECdeg_OC)
    search = cKDTree(x)
    edges = []
    for i, neighbors in enumerate(search.query_ball_point(x, rmax / da)):
        edges.extend((i, j) for j in neighbors if i < j)
    i, j = np.array(edges).T
    theta = sep(x[i], x[j])
    rp = 0.5 * (da[i] + da[j]) * theta
    m = (rp <= rmax) & (theta > 0)
    return pd.DataFrame(dict(i=i[m], j=j[m], theta=theta[m] * RAD / 60, rp=rp[m]))


def mutual(cat, links, velocity="Vhelio", lo=50, hi=350):
    v = cat[velocity].values
    dv = abs(v[links.i] - v[links.j])
    pairs = links[(dv >= lo) & (dv <= hi)].sort_values("rp").copy()
    edges = pairs.reset_index(drop=True)
    # First appearance of each vertex identifies its nearest partner.
    end = np.array([edges.i, edges.j]).T.ravel()
    _, first = np.unique(end, return_index=True)
    mutual = np.bincount(first // 2, minlength=len(edges)) == 2
    out = edges[mutual].reset_index(drop=True)
    assert len(set(out.i) | set(out.j)) == 2 * len(out)
    return out


def project(cat, edges, other_v="Vhelio"):
    pos = xyz(cat.RAdeg_OC, cat.DECdeg_OC)
    loc = xyz(cat.RAdeg_HI, cat.DECdeg_HI)
    x, y = edges.i.values, edges.j.values
    measured = edges.copy()
    for n, (i, j) in enumerate(((x, y), (y, x)), 1):
        a, b = pos[i], pos[j]
        vec = loc[i] - a
        normal = np.cross(a, b)
        normal /= np.linalg.norm(normal, axis=1)[:, None]
        toward = np.cross(normal, a)
        m = np.sum(vec * toward, axis=1) * RAD
        t = np.sum(vec * normal, axis=1) * RAD
        assert np.max(abs(np.hypot(m, t) - cat.offset.values[i])) < 0.0001
        for key, arr in dict(
            radial=m,
            orth=t,
            D=cat.D.values[i]
            * np.sign(cat[other_v].values[j] - cat[other_v].values[i]),
        ).items():
            measured[key + str(n)] = arr
        for key in [
            "AGCNr",
            "SNR",
            "W50",
            "Vhelio",
            "Vc",
            "HIflux",
            "offset",
            "RAdeg_OC",
            "DECdeg_OC",
        ]:
            measured[key + str(n)] = cat[key].values[i]
    measured["dv"] = abs(cat[other_v].values[x] - cat[other_v].values[y])
    measured["overlap"] = measured.dv < 0.5 * (measured.W501 + measured.W502)
    measured["spring"] = measured.RAdeg_OC1.between(100, 270)
    return measured


def contrast(t, label, clip):
    x, y = t[label + "1"].values, t[label + "2"].values
    return 0.5 * (np.clip(x, -clip, clip) + np.clip(y, -clip, clip))


def test(arr, seed=7712, nmc=19999):
    n = len(arr)
    if not n:
        return {"n": 0}
    rng = np.random.default_rng(seed)
    measured = arr.mean()
    flips = []
    boot = []
    for k in range(0, nmc, 300):
        size = (min(300, nmc - k), n)
        flips.extend((rng.choice([-1, 1], size=size) @ arr) / n)
        boot.extend(arr[rng.integers(n, size=size)].mean(axis=1))
    pflip = (np.sum(np.abs(flips) >= abs(measured) - 1e-10) + 1) / (len(flips) + 1)
    nsign = int(np.sum(arr != 0))
    pos = int(np.sum(arr > 0))
    return dict(
        n=n,
        mean=measured,
        median=np.median(arr),
        pflip=pflip,
        ci=np.quantile(boot, [0.025, 0.975]).tolist(),
        npositive=pos,
        nnonzero=nsign,
        psign=binomtest(pos, nsign).pvalue if nsign else None,
    )


def optical(cat, data):
    path = data / "gal_info_dr7_v5_2.fit.gz"
    with fits.open(path) as f:
        r = f[1].data
        good = (
            (r["Z_WARNING"] == 0) & (r["Z"] > 0) & (r["Z_ERR"] > 0) & (r["Z"] < 0.055)
        )
        # Choose highest-S/N spectrum in case of repeats at the same position.
        order = np.flatnonzero(good)
        order = order[np.argsort(-r["SN_MEDIAN"][order], kind="stable")]
        z = r["Z"][order].astype(float) * C
        sig = r["Z_ERR"][order].astype(float) * C
        ra = r["RA"][order].astype(float)
        dec = r["DEC"][order].astype(float)
        p = xyz(ra, dec)
    x = xyz(cat.RAdeg_OC, cat.DECdeg_OC)
    neighbors = cKDTree(p).query_ball_point(x, 5 / RAD)
    v = np.full(len(x), np.nan)
    err = v.copy()
    distance = v.copy()
    spec_ra = v.copy()
    spec_dec = v.copy()
    vel = cat.Vhelio.values
    for i, opts in enumerate(neighbors):
        if not opts:
            continue
        ii = np.array(opts)
        dd = sep(p[ii], x[i]) * RAD
        valid = np.flatnonzero(abs(z[ii] - vel[i]) < 300)
        if not len(valid):
            continue
        best = valid[np.lexsort((ii[valid], dd[valid]))[0]]
        v[i] = z[ii[best]]
        distance[i] = dd[best]
        err[i] = sig[ii[best]]
        spec_ra[i], spec_dec[i] = ra[ii[best]], dec[ii[best]]
    print(
        "Optical matches",
        np.isfinite(v).sum(),
        "position",
        np.nanpercentile(distance, [50, 90, 99]),
        "error",
        np.nanpercentile(err, [50, 90, 99]),
    )
    cat["spec_ra"] = spec_ra
    cat["spec_dec"] = spec_dec
    cat["optical"] = v
    cat["optical_err"] = err
    cat["optical_sep"] = distance


def region(t, near=True):
    return (
        t[(t.theta >= 3.5) & (t.theta < 7)]
        if near
        else t[(t.theta >= 7) & (t.theta <= 30)]
    )


def prep(cat, pair, v="Vhelio"):
    t = project(cat, pair, v)
    t["gap"] = t.dv - 0.5 * (t.W501 + t.W502)
    for n, m in [(1, 2), (2, 1)]:
        idx = t["i" if n == 1 else "j"].values
        opp = t["j" if n == 1 else "i"].values
        sign = np.sign(cat[v].values[opp] - cat[v].values[idx])
        t["dvraw" + str(n)] = (t["Vc" + str(n)] - t["Vhelio" + str(n)]) * sign
        if "optical" in cat:
            t["optical" + str(n)] = cat.optical.values[idx]
            t["midpoint_opt" + str(n)] = (
                t["Vhelio" + str(n)] - cat.optical.values[idx]
            ) * sign
            t["centroid_opt" + str(n)] = (
                t["Vc" + str(n)] - cat.optical.values[idx]
            ) * sign
    t["R"] = contrast(t, "radial", 60)
    t["T"] = contrast(t, "orth", 60)
    t["V"] = contrast(t, "D", 0.15)
    t["km"] = contrast(t, "dvraw", 40)
    t["Rfrac"] = t.R / (t.theta * 60)
    t["Vfrac"] = t.km / t.dv
    t["fluxR"] = np.maximum(t.HIflux1, t.HIflux2) / np.minimum(t.HIflux1, t.HIflux2)
    return t


def block_boot(t, size=5, sims=12000, seed=3134):
    # Resample occupied sky areas as units, with pair-weighted means.
    blocks = (
        np.floor(t.RAdeg_OC1 / size) * 1000 + np.floor(t.DECdeg_OC1 / size)
    ).astype(int)
    g = t.groupby(blocks)
    vals = g[["R", "T", "V", "km"]].sum().to_numpy()
    n = g.size().values
    rng = np.random.default_rng(seed)
    out = []
    for k in range(0, sims, 250):
        j = rng.integers(len(n), size=(min(250, sims - k), len(n)))
        out.append(vals[j].sum(1) / n[j].sum(1)[:, None])
    return len(n), np.quantile(np.vstack(out), [0.025, 0.975], axis=0).T


def separation_check(cat, t):
    # Direct great-circle compression independent of tangent-plane projection.
    a = cat.iloc[t.i]
    b = cat.iloc[t.j]

    def point(z, k):
        return SkyCoord(z["RAdeg_" + k].values, z["DECdeg_" + k].values, unit="deg")

    oa, ob, ra, rb = point(a, "OC"), point(b, "OC"), point(a, "HI"), point(b, "HI")
    d0 = oa.separation(ob).arcsec
    d1 = ra.separation(rb).arcsec
    assert np.max(abs(t.theta * 60 - d0)) < 1e-6
    delta = (d0 - d1) / 2
    t = t.copy()
    t["exact"] = delta
    t["net_pct"] = 200 * delta / d0
    for j, (x, y, z) in enumerate(((oa, ra, ob), (ob, rb, oa)), 1):
        projected = x.separation(y).arcsec * np.cos(
            x.position_angle(y).rad - x.position_angle(z).rad
        )
        assert abs(projected - t["radial" + str(j)]).max() < 0.0001
    print("Direct separation decrease per galaxy, percent reduction, positional signal")
    print(t[["exact", "net_pct", "R"]].mean().to_dict())
    return t


def test_deflections(t, sims=19999, seed=787):
    # Keep each pair's offset magnitudes and inter-offset angle, rotate both
    # vectors together about their local optical coordinates.
    rng = np.random.default_rng(seed)
    x = t[["radial1", "radial2"]].values
    y = t[["orth1", "orth2"]].values
    d = t.theta.values * 60
    out = []
    for k in range(0, sims, 200):
        a = rng.uniform(0, 2 * np.pi, size=(min(200, sims - k), len(x), 1))
        shifted = x * np.cos(a) + y * np.sin(a)
        clipped = np.clip(shifted, -60, 60).mean(axis=2)
        # Conservative selection trial. Retain only mock pairs with radio
        # centers >= 3.5 arcmin apart in the tangent plane.
        parallel = shifted.sum(axis=2)
        transverse = (y * np.cos(a) - x * np.sin(a)).sum(axis=2)
        sep = np.hypot(d - parallel, transverse)
        accept = sep >= 210
        out.append(
            np.c_[
                clipped.mean(axis=1),
                np.mean(accept, axis=1),
                (clipped * accept).sum(axis=1) / accept.sum(axis=1),
            ]
        )
    r = np.vstack(out)
    print("Rotated offsets: 95%, p, acceptance, mean after minimum separation cut")
    print(
        np.round(np.quantile(r[:, 0], [0.025, 0.975]), 3),
        (np.sum(abs(r[:, 0]) >= abs(t.R.mean())) + 1) / (sims + 1),
        round(r[:, 1].mean(), 3),
        round(r[:, 2].mean(), 3),
    )


def stratified(t):
    s = t[(t.theta >= 3.5) & (t.theta <= 30)].copy()
    s["near"] = s.theta < 7
    s["low_snr"] = np.minimum(s.SNR1, s.SNR2) < 10
    # Fixed bins in projected separation and profile overlap. Distance
    # and angular separation cannot both be held fixed at constant rp.
    z = s.groupby(["near", s.rp // 75, "overlap", "low_snr"])
    d = z[["R", "V", "km"]].mean()
    n = z.size().unstack(level="near").dropna()
    delta = (d.xs(True, level="near") - d.xs(False, level="near")).loc[n.index]
    print(
        "Strata",
        len(n),
        "of",
        int(s.near.sum()),
        "near pairs",
        int(n[True].sum()),
        "weighted difference",
        np.round(np.average(delta, axis=0, weights=n[True]), 4),
    )
    for key, part in s.groupby(s.rp // 100):
        print(
            "100 kpc bin",
            key,
            "near and wide means R,V",
            *[
                np.round(region(part, r)[["R", "V"]].mean().values, 5)
                for r in (True, False)
            ],
        )


def brute(cat):
    # 500 kpc / 7.937 Mpc < 4 deg
    pos = SkyCoord(cat.RAdeg_OC.values, cat.DECdeg_OC.values, unit="deg")
    assert cat.DA.min() > 7.2
    # memory limit: work in sky slices
    chunks = []
    for k in range(0, len(cat), 1500):
        i, j, theta, _ = search_around_sky(pos[k : k + 1500], pos, 4 * u.deg)
        i += k
        rp = 500 * (cat.DA.values[i] + cat.DA.values[j]) * theta.rad
        keep = (rp > 0) & (rp <= 500)
        chunks.append(pd.DataFrame(dict(i=i[keep], j=j[keep], rp=rp[keep])))
    return pd.concat(chunks, ignore_index=True)


def nearest(cat, edges, v, lo, hi):
    dv = abs(cat[v].values[edges.i] - cat[v].values[edges.j])
    selected = edges[(dv >= lo) & (dv <= hi)]
    one = selected.loc[selected.groupby("i").rp.idxmin()]
    both = one.merge(one.rename(columns={"i": "j", "j": "i"}), on=["i", "j"])
    return set((i, j) for i, j in zip(both.i, both.j) if i < j)


def sanity(cat):
    # Synthetic pair across RA=0. Both radio positions point 12" inwards,
    # with the first source 4" north of the joining great circle.
    d = cat.iloc[:2].copy()
    d["RAdeg_OC"] = [359.95, 0.05]
    d["DECdeg_OC"] = 0.0
    d["RAdeg_HI"] = [359.95 + 12 / 3600, 0.05 - 12 / 3600]
    d["DECdeg_HI"] = [4 / 3600, 0]
    d["Vhelio"] = [4000.0, 4200.0]
    d["D"] = [0.05, -0.05]
    d["offset"] = sep(xyz(d.RAdeg_OC, d.DECdeg_OC), xyz(d.RAdeg_HI, d.DECdeg_HI)) * RAD
    p = project(d, pd.DataFrame({"i": [0], "j": [1]}))
    assert np.allclose(
        p[["radial1", "radial2", "orth1", "orth2"]], [12.0, 12.0, 4.0, 0.0], atol=0.0001
    )
    assert np.isclose(contrast(p, "D", 0.15)[0], 0.05)


def report(t, label, sdss=False):
    print("\n", label, "pairs", len(t))
    out = {}
    cols = ["R", "T", "V", "km"]
    if sdss:
        cols += ["Vm", "Vc"]
    if "exact" in t:
        cols += ["exact", "net_pct"]
    for k in cols:
        # Fixed seed per statistic for comparability to the original tests.
        seed = 7712 if label == "main_wide" else 4401
        r = test(t[k].values, seed=seed)
        print(k, round(r["mean"], 5), np.round(r["ci"], 5), r["npositive"], r["psign"])
        out[k] = r
    return out


def extra(z, summary):
    print("Pairs with overlapping half-height intervals and other cuts")
    cuts = {
        "overlap": z.overlap,
        "separate": ~z.overlap,
        "gap50": z.gap > 50,
        "sn10": (z.SNR1 >= 10) & (z.SNR2 >= 10),
        "spring": z.spring,
        "fall": ~z.spring,
        "offset60": (z.offset1 < 60) & (z.offset2 < 60),
    }
    for label, keep in cuts.items():
        if keep.sum():
            print(
                label,
                int(keep.sum()),
                "R, T, V",
                np.round(z.loc[keep, ["R", "T", "V"]].mean().values, 5),
            )
    print(
        "R at clipping 30,60,none",
        np.round([contrast(z, "radial", m).mean() for m in [30, 60, np.inf]], 5),
    )
    print("Within-pair sample rho(R,V)", spearmanr(z.R, z.V))
    for size in (5, 10, 20):
        n, ci = block_boot(z, size=size)
        summary["blocks" + str(size)] = {"n": n, "ci_R_T_V_km": ci.tolist()}
        print("Block", size, "degrees, n", n, "R interval", np.round(ci[0], 3))
    test_deflections(z)


def alternate_geometry(cat, mode="radio"):
    """Select pairs on a different sky grid, then repeat the comparison."""
    alt = cat.copy()
    if mode == "radio":
        alt["RAdeg_OC"] = alt.RAdeg_HI
        alt["DECdeg_OC"] = alt.DECdeg_HI
        velocity = "Vhelio"
    else:
        alt["RAdeg_OC"] = alt.spec_ra
        alt["DECdeg_OC"] = alt.spec_dec
        alt = alt.dropna(subset=["optical"]).reset_index(drop=True)
        alt["offset"] = (
            sep(xyz(alt.RAdeg_OC, alt.DECdeg_OC), xyz(alt.RAdeg_HI, alt.DECdeg_HI))
            * RAD
        )
        cat = alt
        velocity = "optical"
    links = all_candidates(alt)
    for lo, hi in [(50, 350)] if mode == "spectra" else [(50, 350), (1500, 4000)]:
        t = region(prep(cat, mutual(alt, links, velocity, lo, hi), velocity))
        print(mode, lo, "n and R", len(t), t.R.mean())
    if mode == "radio":
        used = np.zeros(len(alt), dtype=bool)
        for v in ("Vhelio", "Vc", "avgV"):
            p = mutual(alt, links, v)
            used[p.i] = True
            used[p.j] = True
        remaining = alt.loc[~used].reset_index(drop=True)
        p = mutual(remaining, all_candidates(remaining), lo=0, hi=49)
        t = region(prep(cat.loc[~used].reset_index(drop=True), p))
        print(mode, "newly selected low-velocity galaxies, n and R", len(t), t.R.mean())


def run(args):
    files(args.data, args.fetch, args.optical)
    cat = sample(args.data)
    assert len(cat) == 21250
    sanity(cat)
    links = all_candidates(cat)
    ref = brute(cat) if args.verify else None
    used = np.zeros(len(cat), dtype=bool)
    pmain = None
    # Three distinct nearest-pair searches. Mark every participant,
    # including those outside the plotted angular bins.
    for v in ("Vhelio", "Vc", "avgV"):
        p = mutual(cat, links, v)
        if args.verify:
            assert set(zip(p.i, p.j)) == nearest(cat, ref, v, 50, 350)
        used[p.i] = True
        used[p.j] = True
        if v == "Vhelio":
            pmain = p
        else:
            z = region(prep(cat, p, v))
            print("Alternative", v, len(z), "mean R, V", z.R.mean(), z.V.mean())
    assert used.sum() == 4447
    left = cat.loc[~used].reset_index(drop=True)
    slow = mutual(left, all_candidates(left), lo=0, hi=49)
    projected = mutual(cat, links, lo=1500, hi=4000)
    if args.verify:
        assert set(zip(projected.i, projected.j)) == nearest(
            cat, ref, "Vhelio", 1500, 4000
        )
        remaining = ref[~used[ref.i] & ~used[ref.j]].copy()
        relabel = np.cumsum(~used) - 1
        for col in ("i", "j"):
            remaining[col] = relabel[remaining[col]]
        assert set(zip(slow.i, slow.j)) == nearest(left, remaining, "Vhelio", 0, 49)
        print("Astropy nearest-pair sets identical")
    lists = [
        ("main", cat, pmain, 498),
        ("holdout", left, slow, 167),
        ("projected", cat, projected, 293),
    ]
    if args.optical:
        optical(cat, args.data)
        lists.append(("optical", cat, mutual(cat, links, "optical"), 230))
    summary = {}
    records = []
    for name, c, p, count in lists:
        use_opt = name == "optical"
        t = prep(c, p, "optical" if use_opt else "Vhelio")
        if use_opt:
            t["Vm"] = contrast(t, "midpoint_opt", 60)
            t["Vc"] = contrast(t, "centroid_opt", 60)
        print("\n", name, "selection")
        stratified(t)
        z = separation_check(c, region(t))
        assert len(z) == count
        if name == "holdout":
            ids = set(z.AGCNr1) | set(z.AGCNr2)
            assert len(ids) == 2 * count and not ids.intersection(
                cat.AGCNr.values[used]
            )
        summary[name] = report(z, name, use_opt)
        extra(z, summary[name])
        if not use_opt:
            flag = (c.comment.values[z.i] == "1") & (c.comment.values[z.j] == "1")
            print("Strictly Yu 1, n and R", int(flag.sum()), z.R[flag].mean())
        wide = region(t, False)
        summary[name + "_wide"] = report(wide, name + "_wide", use_opt)
        core = z[
            [
                "AGCNr1",
                "AGCNr2",
                "theta",
                "rp",
                "dv",
                "overlap",
                "R",
                "T",
                "V",
                "km",
                "net_pct",
            ]
        ].copy()
        core.insert(0, "sample", name)
        records.append(core)
        if name == "main":
            print("<3.5 arcmin", len(t[t.theta < 3.5]), t.R[t.theta < 3.5].mean())
    # Wider controls. All edges can reuse an object. The isolated subset
    # excludes third eligible galaxies inside either member's search window.
    dv = abs(cat.Vhelio.values[links.i] - cat.Vhelio.values[links.j])
    cnt = np.bincount(np.r_[links.i[dv <= 350], links.j[dv <= 350]], minlength=len(cat))
    for lo, hi in ((0, 49), (50, 350)):
        a = links[(dv >= lo) & (dv <= hi)]
        for name, q in [
            ("all", a),
            ("isolated", a[(cnt[a.i] == 1) & (cnt[a.j] == 1)]),
            ("full_mutual", mutual(cat, links, "Vhelio", lo, hi)),
        ]:
            z = region(prep(cat, q))
            print(name, lo, hi, "n and mean R", len(z), z.R.mean())
    if args.verify:
        alternate_geometry(cat)
        if args.optical:
            alternate_geometry(cat, mode="spectra")
    for j, d in enumerate(records):
        ids = set(d.AGCNr1) | set(d.AGCNr2)
        for e in records[j + 1 :]:
            print(
                "AGCs shared by",
                d["sample"].iloc[0],
                e["sample"].iloc[0],
                len(ids & (set(e.AGCNr1) | set(e.AGCNr2))),
            )
    args.output.mkdir(exist_ok=True, parents=True)
    pd.concat(records).to_csv(
        args.output / "pairs.csv", index=False, float_format="%.6f"
    )
    (args.output / "statistics.json").write_text(json.dumps(summary, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=Path("alfalfa-data"))
    parser.add_argument("--output", type=Path, default=Path("alfalfa-results"))
    parser.add_argument(
        "--fetch",
        action="store_true",
        help="Download missing public catalogs with curl",
    )
    parser.add_argument(
        "--optical", action="store_true", help="Include MPA-JHU DR7 spectroscopic test"
    )
    parser.add_argument(
        "--verify", action="store_true", help="Verify nearest-pair sets with Astropy"
    )
    run(parser.parse_args())
