"""Join Pantheon+ releases, preserving distance file order."""

import hashlib
import io
import sys
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
from astropy.coordinates import SkyCoord
from scipy.integrate import quad
from scipy.linalg import cho_factor, cho_solve

from check import C, compatible
from refit import stress


def source(root):
    manifest = pd.read_csv(Path(__file__).with_name("inputs.csv"))
    for f, sha in zip(manifest.file, manifest.sha256):
        with open(root / f, "rb") as h:
            assert hashlib.file_digest(h, "sha256").hexdigest() == sha
    d = pd.read_csv(root / "dist.dat", sep=r"\s+")
    v = pd.read_csv(root / "VPEC.dat", sep=r"\s+").iloc[:, 1:]
    h = pd.read_csv(root / "REDSHIFT_CMB.dat", sep=r"\s+").iloc[:, 1:]
    r = pd.read_csv(root / "r.csv")
    r.SNID = r.SNID.str.strip()
    overrides = h.merge(v, validate="1:1")
    t = r.merge(overrides, left_on="SNID", right_on="CID", validate="1:1")
    assert len(t) == len(r) == 2287 and len(overrides) == 2333
    t["expected"] = t.zcmb_group.fillna(t.zcmb)
    t["error"] = t.REDSHIFT_CMB - t.expected
    print(t.loc[abs(t.error) > 1.001e-6, ["CID", "REDSHIFT_CMB", "expected"]])
    assert (t.in_group == t.zcmb_group.notna()).all()
    assert list(t.loc[abs(t.error) > 1.001e-6, "CID"]) == ["1981B"]
    t[["CID", "in_group", "zcmb", "zcmb_group", "REDSHIFT_CMB"]].to_csv(
        "audit.csv", index=False
    )
    pairs = t[t.in_group == 1].copy()
    assert (abs(pairs.VPEC - pairs.PV_group) <= 0.5).all()
    for p in ["PV", "PV_group"]:
        ok = compatible(pairs.zcmb_group, pairs.zHD_group, pairs[p])
        print(p, "compatible", sum(ok), "of", len(pairs))
    pairs["implied"] = C * ((1 + pairs.zcmb_group) / (1 + pairs.zHD_group) - 1)
    pairs[
        ["CID", "PV", "PV_group", "VPEC", "zcmb_group", "zHD_group", "implied"]
    ].to_csv("groups.csv", index=False, float_format="%.10g")
    chart = pd.DataFrame(
        {
            "predicted": pairs.PV - pairs.PV_group,
            "auxiliary": pairs.implied - pairs.PV_group,
            "release": pairs.VPEC - pairs.PV_group,
        }
    )
    chart.to_csv("velocities.csv", index=False, float_format="%.7g")
    # Every final row has an exact override ID, including aliases.
    y = d.merge(overrides, on="CID", suffixes=("", "_override"), validate="m:1")
    assert y.CID.equals(d.CID) and (abs(y.zCMB - y.REDSHIFT_CMB) < 5.01e-6).all()
    assert (abs(y.VPEC - y.VPEC_override) < 0.00051).all()
    d["source"] = d.CID
    missing = ~d.CID.isin(r.SNID)
    q = d[missing].drop_duplicates("CID")

    def coords(a, dec):
        return SkyCoord(a.RA, a[dec], unit="deg")

    j, x, _ = coords(q, "DEC").match_to_catalog_sky(coords(r, "Dec"))
    _j2, x2, _ = coords(q, "DEC").match_to_catalog_sky(coords(r, "Dec"), nthneighbor=2)
    print("alias max and next nearest min in arcsec", x.arcsec.max(), x2.arcsec.min())
    assert x.arcsec.max() < 2 and x2.arcsec.min() > 2
    alias = dict(zip(q.CID, r.SNID.to_numpy()[j]))
    d.loc[missing, "source"] = d.loc[missing, "CID"].map(alias)
    pd.DataFrame(
        {
            "CID": q.CID,
            "source": r.SNID.to_numpy()[j],
            "separation_arcsec": x.arcsec,
            "next_arcsec": x2.arcsec,
        }
    ).to_csv("aliases.csv", index=False, float_format="%.7g")
    d["alternative"] = d.source.map(pairs.set_index("CID").zHD_group)
    u = d[d.alternative.notna()]
    assert (abs(u.VPEC - u.source.map(pairs.set_index("CID").PV_group)) <= 0.5).all()
    assert (
        abs(u.zCMB - u.source.map(pairs.set_index("CID").zcmb_group)) < 6.01e-6
    ).all()
    print(
        "Group rows, groups as IDs, discrepant rows, IDs",
        len(u),
        u.source.nunique(),
        sum(abs(u.alternative - u.zHD) > 1.1e-5),
        u[abs(u.alternative - u.zHD) > 1.1e-5].source.nunique(),
    )
    u[
        [
            "source",
            "CID",
            "IDSURVEY",
            "zCMB",
            "VPEC",
            "zHD",
            "alternative",
            "IS_CALIBRATOR",
            "USED_IN_SH0ES_HF",
        ]
    ].to_csv("linked.csv", index_label="row")
    lc = (root / "1981B.dat").read_text().splitlines()
    record = d[d.CID == "1981B"].iloc[0]
    assert record.IS_CALIBRATOR == 1 and record.zHEL == 0.00236
    assert (
        float(next(l.split()[1] for l in lc if l.startswith("REDSHIFT_HELIO:")))
        == 0.006011
    )
    assert (
        float(next(l.split()[1] for l in lc if l.startswith("REDSHIFT_CMB:")))
        == 0.0071566
    )
    return d, t


def radio(root, t):
    target = t[t.CID == "1981B"].iloc[0]
    c = SkyCoord(target.RA_host, target.Dec_host, unit="deg")
    rows = []
    for name, ra, dec, ident, v, width in [
        ("a100.csv", "RAdeg_HI", "DECdeg_HI", "AGCNr", "Vhelio", "W50"),
        ("dr2.csv", "ra", "dec", "fashi_id", "v_opt", "W_50"),
    ]:
        a = pd.read_csv(root / name, skipinitialspace=True)
        sep = c.separation(SkyCoord(a[ra], a[dec], unit="deg")).arcsec
        i, j = np.argsort(sep)[:2]
        rows.append(
            [
                name,
                int(a[ident].iloc[i]),
                a[ra][i],
                a[dec][i],
                sep[i],
                sep[j],
                a[v][i],
                a[width][i],
            ]
        )
        if name == "a100.csv":
            assert (
                c.separation(SkyCoord(a.RAdeg_OC[i], a.DECdeg_OC[i], unit="deg")).arcsec
                < 3
            )
        else:
            assert abs(a[v][i] - (1420.40575177 / a.freq[i] - 1) * C) < 0.05
    print(rows)
    pd.DataFrame(
        rows,
        columns=[
            "file",
            "id",
            "ra",
            "dec",
            "arcsec",
            "next_arcsec",
            "optical_cz",
            "W50",
        ],
    ).to_csv("host.csv", index=False, float_format="%.8g")


def lever(root, d, dm):
    cov = np.loadtxt(root / "both.cov", skiprows=1).reshape(len(d), len(d))
    assert abs(cov - cov.T).max() < 1e-7
    cov = (cov + cov.T) / 2
    with zipfile.ZipFile(root / "order.zip") as z:
        order = pd.read_csv(
            io.BytesIO(z.read("cov_order/pantheonplus_cov_permutation.csv"))
        )
    assert (d.CID.to_numpy()[order.data_row] == order.CID).all()
    perm = np.arange(len(d))
    perm[order.data_row] = order.cov_row
    assert np.array_equal(np.sort(perm), np.arange(len(d)))
    cal = d.IS_CALIBRATOR.to_numpy(bool)
    hf = d.USED_IN_SH0ES_HF.to_numpy(bool)
    one = (d.CID == "1981B").to_numpy()
    assert one.sum() == 1 and cal[one].all() and not hf[one].any()
    z0 = d.zHD.to_numpy()
    z1 = d.alternative.fillna(d.zHD).to_numpy()

    def base(z):
        distance = np.array(
            [quad(lambda x: (0.3 * (1 + x) ** 3 + 0.7) ** (-0.5), 0, x)[0] for x in z]
        )
        mu = 25 + 5 * np.log10(C / 70 * distance * (1 + d.zHEL.to_numpy()))
        return np.where(cal, d.CEPH_DIST, mu)

    y = d.m_b_corr.to_numpy() - base(z0)
    y1 = d.m_b_corr.to_numpy() - base(z1)
    X = np.column_stack([np.ones(len(d)), ~cal])
    rows = []
    for tag, c in [
        ("file", cov),
        ("issue17", cov[np.ix_(perm, perm)]),
        ("diagonal", np.diag(np.diag(cov))),
    ]:

        def solve(mask, target, c=c):
            design = X[mask]
            p = cho_solve(cho_factor(c[np.ix_(mask, mask)]), design)
            coeff = np.linalg.solve(p.T @ design, p.T @ target[mask])
            return 70 * 10 ** (-0.2 * coeff[1])

        for name, sel in [("flow", hf | cal), ("wide", (z0 > 0.01) | cal)]:
            alt = sel if name == "wide" else sel & (cal | (z1 > 0.0233))
            h = solve(sel, y)
            if tag == "file" and name == "flow":
                B = X[sel]
                WX = cho_solve(cho_factor(c[np.ix_(sel, sel)]), B)
                coeff = np.linalg.solve(WX.T @ B, WX.T)[1]
                pd.DataFrame(
                    {
                        "row": d.index[sel],
                        "CID": d.CID[sel],
                        "residual": y[sel],
                        "delta": (y1 - y)[sel],
                        "weight": coeff,
                    }
                ).to_csv("influence.csv", index=False, float_format="%.12g")
            rows.append(
                [
                    tag,
                    name,
                    sel.sum(),
                    h,
                    solve(sel, y1) - h,
                    solve(alt, y1) - h,
                    solve(sel & ~one, y) - h,
                    solve(sel, y + 0.01 * one) - h,
                    solve(sel, y + dm * one) - h,
                ]
            )
    out = pd.DataFrame(
        rows,
        columns=[
            "covariance",
            "sample",
            "rows",
            "baseline",
            "groups",
            "groups_cut",
            "omit_1981B",
            "plus_0.01mag",
            "refit_scenario",
        ],
    )
    print(out.round(6).to_string(index=False))
    out.to_csv("sensitivity.csv", index=False, float_format="%.10g")


if __name__ == "__main__":
    root = Path(sys.argv[1])
    d, t = source(root)
    radio(root, t)
    lever(root, d, stress(root))
