"""Recreate the catalogue cut, actual sky footprints, cap test and counts."""

from pathlib import Path
import sys
import hashlib
import numpy as np
import pandas as pd
from astropy.io import fits
from astropy.wcs import WCS
from astropy.coordinates import SkyCoord
from scipy.spatial import cKDTree
from tess_stars2px import TESS_Spacecraft_Pointing_Data

here = Path(__file__).resolve().parent


def load(root):
    f = root / "all.tsv"
    k = next(i for i, line in enumerate(f.open()) if line.startswith("GLADE+"))
    t = pd.read_csv(
        f,
        sep="\t",
        skiprows=list(range(k)) + [k + 1, k + 2],
        comment="#",
        low_memory=False,
    )
    assert (
        t["GLADE+"].is_unique
        and t.dL.between(3, 150).all()
        and (t.DEJ2000 >= -20).all()
    )
    assert t.Type.value_counts().to_dict() == {"G": 166265, "Q": 22}
    return t.sort_values("GLADE+").reset_index(drop=True)


def vec(a, d):
    return SkyCoord(a, d, unit="deg").cartesian.xyz.value.T


def sky(d):
    s = TESS_Spacecraft_Pointing_Data()
    sel = np.isin(s.sectors, [*range(14, 27), *range(40, 49)])
    centers = {
        (int(n), i + 1): vec(ra, dec)
        for i in range(4)
        for n, ra, dec in zip(s.sectors[sel], s.camRa[i, sel], s.camDec[i, sel])
    }
    assert len(centers) == 88
    v = vec(d.RAJ2000, d.DEJ2000)
    r, j = cKDTree(np.stack(list(centers.values()))).query(v)
    d["offset"] = 2 * np.degrees(np.arcsin(r / 2))
    d.nlargest(30, "offset")[
        ["GLADE+", "Type", "RAJ2000", "DEJ2000", "dL", "offset"]
    ].to_csv("outside.csv", index=False, float_format="%.10g")
    return centers, cKDTree(v)


def project(root, d, centers, tree):
    files = pd.read_csv(here / "images.csv")
    rows = []
    summary = []
    for rec in files.itertuples():
        name = rec.name
        path = root / "tessh" / name
        assert hashlib.sha256(path.read_bytes()).hexdigest() == rec.sha256
        with path.open("rb") as f:
            fits.Header.fromfile(f)
            h = fits.Header.fromfile(f)
        assert rec.cam == h["CAMERA"] and rec.ccd == h["CCD"]
        if rec.use != 1:
            continue
        w = WCS(h, fix=False)
        assert w.has_celestial
        m = vec(*w.all_pix2world(1068.5, 1024.5, 1))
        a = np.linspace(0, 2048, 41)
        b = np.zeros_like(a)
        edges = vec(
            *w.all_pix2world(
                np.r_[a, b + 2048, a, b] + 44.5, np.r_[b, a, b + 2048, a] + 0.5, 1
            )
        )
        cam_dist = np.degrees(
            np.arccos((edges @ centers[rec.sec, rec.cam]).clip(-1, 1))
        ).max()
        edge = np.degrees(np.arccos((edges @ m).clip(-1, 1))).max()
        assert edge < 10 and cam_dist < 20
        idx = np.array(
            tree.query_ball_point(m, 2 * np.sin(np.radians(10) / 2)), dtype=int
        )
        x, y = w.all_world2pix(
            d.RAJ2000.values[idx], d.DEJ2000.values[idx], 1, maxiter=60
        )
        ux = x - 44.5
        uy = y - 0.5
        good = (ux >= 0) & (ux < 2048) & (uy >= 0) & (uy < 2048)
        q = d.iloc[idx[good]].copy()
        q["sec"], q["cam"], q["ccd"] = rec.sec, rec.cam, rec.ccd
        q["x"], q["y"] = ux[good], uy[good]
        q["cell"] = (q.x // 2) * 1024 + (q.y // 2)
        q["margin"] = np.minimum(
            np.minimum(q.x, q.y), np.minimum(2048 - q.x, 2048 - q.y)
        )
        rows.append(q)
        summary.append(
            [
                rec.sec,
                rec.cam,
                rec.ccd,
                rec.epoch,
                len(q),
                q.cell.nunique(),
                edge,
                cam_dist,
            ]
        )
    info = pd.DataFrame(
        summary, columns="sec cam ccd epoch hits cells edge_deg camera_deg".split()
    )
    info.to_csv("detectors.csv", index=False, float_format="%.9g")
    print(info.describe().loc[["min", "max"]].to_string(index=False))
    return pd.concat(rows, ignore_index=True)


def run(root):
    d = load(root)
    centers, tree = sky(d)
    t = project(root, d, centers, tree)
    print("selected", len(d), "distinct targets with any hit", t["GLADE+"].nunique())
    t = t.sort_values(["dL", "GLADE+"])

    def tab(x, label):
        return [
            label,
            x["GLADE+"].nunique(),
            len(x),
            x.sec.isin([22, 23]).sum(),
            (x.dL <= 60).sum(),
            (x.dL <= 100).sum(),
            x.loc[x.Type == "Q", "GLADE+"].nunique(),
        ]

    rows = [tab(t, "all_hits")]
    for margin in [0, 5, 10, 15, 20, 25]:
        q = t[t.margin >= margin].drop_duplicates(["sec", "cam", "ccd", "cell"])
        rows.append(tab(q, "cell_" + str(margin)))
        if margin == 0:
            rows.append(tab(q[q.Type == "G"], "cell_0_G"))
            rows.append(tab(q[q.sec.isin([42, 43, 44])], "cell_0_42to44"))
            rows.append(
                tab(
                    q[
                        q.set_index(["sec", "cam", "ccd"]).index.isin(
                            pd.read_csv("detectors.csv")
                            .query('epoch=="middle"')
                            .set_index(["sec", "cam", "ccd"])
                            .index
                        )
                    ],
                    "cell_0_mid",
                )
            )
    y = pd.DataFrame(
        rows, columns="selection unique_ID hits pilot within60 within100 Q_ID".split()
    )
    y.to_csv("sensitivity.csv", index=False)
    print(y.to_string(index=False))
    d["hits"] = d["GLADE+"].map(t.groupby("GLADE+").sec.nunique()).fillna(0).astype(int)
    d["in20"] = d.offset <= 20
    d["in30"] = d.offset <= 30
    d["dec"] = 5 * np.floor(d.DEJ2000 / 5).astype(int) + 2.5
    d["hit"] = d.hits > 0
    f = (
        d.groupby("dec")
        .agg(
            selected=("Type", "size"),
            on_detector=("hit", "sum"),
            in20=("in20", "sum"),
            in30=("in30", "sum"),
        )
        .reset_index()
    )
    f.to_csv("latitude.csv", index=False)
    print(f.sum().to_dict())
    a = d.groupby(["Type", "hits"]).size().reset_index(name="ids")
    a.to_csv("repeats.csv", index=False)
    print(a[a.hits == 0].to_string(index=False))


if __name__ == "__main__":
    run(Path(sys.argv[1]))
