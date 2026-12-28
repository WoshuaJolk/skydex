"""Screen seven stars for direct encounters with 147 catalogued globular clusters.

Use --sources BAUMGARDT HARRIS to check the derived columns against downloaded
public tables. Use only a shared library compiled from the included source.
"""

import argparse
import hashlib
import itertools
import json
import ctypes as ct
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.spatial import cKDTree
from geometry import ROOT, T, Model, fy, pmrot, read, xyz, rad


def setup_library(path):
    lib = ct.CDLL(str(path.resolve()))
    dbl = np.ctypeslib.ndpointer(dtype=np.float64, flags="C_CONTIGUOUS")
    lib.encounters.argtypes = [
        dbl,
        dbl,
        ct.c_int,
        ct.c_int,
        ct.c_int,
        ct.c_double,
        ct.c_int,
        ct.c_double,
    ] + 7 * [dbl]
    lib.encounters.restype = None
    return lib


def potential(q=1.0, vc=233.0, md=6.5, ad=3.0, bd=0.28, mb=0.5, ab=0.5, rc=9.0, rs=8.2):
    v2disk = 43009.1727 * md * rs * rs / (rs**2 + (ad + bd) ** 2) ** 1.5
    v2bul = 43009.1727 * mb * rs / (rs + ab) ** 2
    v2h = (vc**2 - v2disk - v2bul) * (1 + rc**2 / rs**2)
    assert v2h > 0
    return np.array([ad, bd, md, ab, mb, rc, q, v2h])


def spec():
    yield dict()
    for q, vc, md, rc, rs in itertools.product(
        [0.8, 1.0, 1.2], [221.0, 233.0, 245.0], [5.5, 7.5], [6.0, 13.0], [8.1, 8.3]
    ):
        yield dict(
            q=q, vc=vc, md=md, rc=rc, vs=(11.1, vc + 12.0, 7.25), origin=(-rs, 0, 0.021)
        )


def galaxy(options):
    m = Model()
    p = options.copy()
    m.origin = np.array(p.pop("origin", (-8.2, 0.0, 0.021)))
    m.vs = np.array(p.pop("vs", (11.1, 248.0, 7.25)))
    m.pot = potential(rs=-m.origin[0], **p)
    return m


def load(path):
    n = [
        "name",
        "ra",
        "dec",
        "l",
        "b",
        "D",
        "eD",
        "R0",
        "rv",
        "erv",
        "pmra",
        "epmra",
        "pmdec",
        "epmdec",
        "corr",
        "X",
        "eX",
        "Y",
        "eY",
        "Z",
        "eZ",
        "U",
        "eU",
        "V",
        "eV",
        "W",
        "eW",
        "Rper",
        "eRper",
        "Rapo",
        "eRapo",
    ]
    a = pd.read_csv(path, sep=r"\s+", comment="#", names=n)
    a["x"], a["y"], c, s = pmrot(a.ra.to_numpy(), a.dec.to_numpy(), fy.m)
    a["mux"] = a.pmra * c - a.pmdec * s
    a["muy"] = a.pmra * s + a.pmdec * c
    return a


def harris(path):
    lines = path.read_text().splitlines()

    def val(k):
        return float(k) if k.strip() else np.nan

    q = []
    for x, y, z in zip(lines[72:229], lines[252:409], lines[433:590]):
        if x[:11] != y[:11] or y[:11] != z[:11]:
            raise ValueError("Harris tables out of order")
        a, b, c, d, e, f = x[24:50].split()
        ra = 15 * (float(a) + float(b) / 60 + float(c) / 3600)
        dec = (abs(float(d)) + float(e) / 60 + float(f) / 3600) * (
            -1 if "-" in d else 1
        )
        q.append(
            [x[:11].strip().replace(" ", "_"), ra, dec, val(y[47:54]), val(z[65:71])]
        )
    return pd.DataFrame(q, columns="id ra dec Mv rh".split())


def catalog(bao, hpath):
    h = harris(hpath)
    d = load(bao)
    a, b = cKDTree(xyz(h.ra, h.dec)).query(xyz(d.ra, d.dec))
    ok = a / rad * 60 < 3
    d["h"] = h.id.to_numpy()[b]
    d["sep"] = a / rad * 60
    d["Mv"] = h.Mv.to_numpy()[b]
    d["rh"] = h.rh.to_numpy()[b]
    d = d[ok & d.Mv.notna() & d.rh.notna()].copy()
    d["r_h"] = d.rh
    d["sep_arcsec"] = 60 * d.sep
    return d[read("clusters").columns].reset_index(drop=True)


def verify(paths):
    refs = json.loads((ROOT / "sources.json").read_text())["external_references"]
    for f, item in zip(paths, refs):
        assert hashlib.sha256(f.read_bytes()).hexdigest() == item["sha256"]
    y = catalog(*paths)
    pd.testing.assert_frame_equal(y, read("clusters"), atol=1.0e-8, rtol=1.0e-9)
    print(
        "Verified positions, photometry and formal uncertainty inputs for",
        len(y),
        "clusters",
    )


def observed():
    d = read("six_stars")
    a = d[(d.phase == "strict") & (d.j == 22)].copy()
    b = read("outer_rvs")
    b = b[b.keep].copy()
    b["mux"] = b.dx + fy.vals(b.x, "mux")
    b["muy"] = b.dy + fy.vals(b.x, "muy")
    b["D"] = 10 ** ((14.74 + 0.020 * b.x - 10.0) / 5)
    b["tag"] = "outer_C"
    b["erv"] = b.e
    assert len(a) == 6 and len(b) == 1
    return pd.concat([a, b], ignore_index=True)


def state(m, d):
    return m.state(*d[["x", "y", "D", "mux", "muy", "rv"]].to_numpy().T)


def draw(a, c, rng):
    t = a.copy()
    g = c.copy()
    dmag = (
        rng.normal() * 0.16
        + np.asarray(t.tag.str.endswith("_C")) * rng.normal() * 0.09
        + rng.normal(size=len(t)) * 0.12
    )
    t["D"] *= 10 ** (dmag / 5.0)
    t["rv"] += rng.normal(size=len(t)) * t.erv
    x, y = rng.normal(size=(2, len(t)))
    t["mux"] += x * t.errx
    t["muy"] += x * t["cov"] / t.errx + y * np.sqrt(
        t.erry**2 - (t["cov"] / t.errx) ** 2
    )
    i, j = rng.normal(size=(2, len(g)))
    u = i * g.epmra
    v = (g["corr"] * i + np.sqrt(np.maximum(0.0, 1.0 - g["corr"] ** 2)) * j) * g.epmdec
    _, _, l, s = pmrot(*fy.sky(g.x.values, g.y.values), fy.m)
    g["mux"] += l * u - s * v
    g["muy"] += s * u + l * v
    g["rv"] += rng.normal(size=len(g)) * g.erv
    g["D"] += rng.normal(size=len(g)) * g.eD
    return t, g


def move(lib, m, X, Y, mass, scale, time=1000.0, step=0.25, sub=1):
    count = int(round(time / step))
    h = -time / count
    z = np.ascontiguousarray(np.concatenate([X, Y]), dtype=np.float64)
    n, a = len(X), len(Y)
    d, v, k, imp, total = (np.zeros((n, a)) for i in range(5))
    lib.encounters(
        z,
        m.pot,
        n,
        a,
        count,
        float(h * T),
        sub,
        1.0,
        np.ascontiguousarray(mass),
        np.ascontiguousarray(scale),
        d,
        v,
        k,
        imp,
        total,
    )
    return d, v, -h * k, imp, total


def check(lib, m, targets, gcs, age=1000.0, step=0.25, sub=1, angles=(0.0,)):
    G = state(m, gcs)
    X = state(m, targets)
    stretch = []
    for theta in angles:
        c = np.cos(theta)
        s = np.sin(theta)
        R = np.array([[c, s, 0.0], [-s, c, 0.0], [0.0, 0.0, 1.0]])
        stretch.append(np.c_[X[:, :3] @ R, X[:, 3:] @ R])

    mass = 2 * 10 ** ((4.83 - gcs.Mv) / 2.5)
    scale = gcs.D * np.deg2rad(gcs.r_h / 60)
    b, v, t, imp, total = move(
        lib, m, np.vstack(stretch), G, mass, scale, age, step, sub
    )
    p = imp.reshape(len(angles), -1).argmax(axis=1)
    i, j = np.unravel_index(p, (len(targets), len(gcs)))
    idx = (i + np.arange(len(angles)) * len(targets), j)
    info = pd.DataFrame(
        dict(
            angle_index=np.arange(len(angles)),
            target=targets.tag.to_numpy()[i],
            gc=gcs.name.to_numpy()[j],
            b=b[idx],
            v=v[idx],
            t=t[idx],
            imp=imp[idx],
            segments=total.reshape(len(angles), -1).sum(axis=1).astype(int),
        )
    )
    info.loc[info.imp == 0, ["target", "gc"]] = "none"
    return info


def run(lib, verify_results=True):
    g = read("clusters")
    t = observed()
    r = np.random.default_rng(2450087)
    angles = np.arange(8) * np.pi / 4
    summaries = []
    for j, options in enumerate(spec()):
        m = galaxy(options)
        for trial in range(3):
            a, c = (t, g) if trial == 0 else draw(t, g, r)
            q = check(lib, m, a, c, 1000.0, 0.25, 1, angles)
            q["trial"] = trial
            q["j"] = j
            summaries.append(q)
            if trial == 0 and j in (0, 4, 17, 22, 42, 47):
                v = check(lib, m, a, c, 1000.0, 0.125, 2)
                print(
                    "High-resolution check",
                    j,
                    "standard",
                    round(q.imp[0], 5),
                    "fine",
                    round(v.imp[0], 5),
                    flush=True,
                )
    u = pd.concat(summaries, ignore_index=True)
    if verify_results:
        pd.testing.assert_frame_equal(u, read("passages"), atol=1.0e-4, rtol=1.0e-5)
    for label, df in [
        ("all", u[u.angle_index == 0]),
        ("perturbed", u[(u.angle_index == 0) & (u.trial > 0)]),
        ("rotated", u[u.angle_index != 0]),
    ]:
        print(
            label,
            len(df),
            "maximum impulses at 16/50/84/95/99/100 percentiles",
            np.quantile(df.imp, [0.16, 0.5, 0.84, 0.95, 0.99, 1]).round(3),
        )
        print(df.nlargest(3, "imp").round(3).to_string(index=False))
    return u


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("library", type=Path)
    p.add_argument("--sources", nargs=2, type=Path)
    args = p.parse_args()
    if args.sources:
        verify(args.sources)
    run(setup_library(args.library))
