"""Local distance sanity checks using Gaia DR4 cluster members and DR3 RRab distances."""

import argparse
import numpy as np
import pandas as pd
from pathlib import Path
from geometry import ROOT as D, read, xyz, norm, rad


def stars(directory):
    ref = pd.read_csv(D / "cluster_refs.csv")
    out = []
    for a in ref.itertuples(index=False):
        d = pd.read_parquet(directory / f"cgaia{a.ngc}.parquet")
        r = norm(xyz(d.ra, d.dec) - xyz(a.ra, a.dec)) / rad
        off = np.hypot(d.pmra - a.u, d.pmdec - a.v)
        keep = (
            (r >= 0.04)
            & (r <= 0.28)
            & (off < 0.65)
            & (d.ruwe < 1.3)
            & (d.phot_g_mean_mag.between(12.0, 17.0))
        )
        p = d.loc[
            keep,
            ["source_id", "parallax", "parallax_error", "phot_g_mean_mag", "bp_rp"],
        ].copy()
        p["ngc"] = a.ngc
        p["prel"] = p.parallax - 1.0 / a.D
        p["pmr"] = off[keep]
        p["sep"] = r[keep]
        p["MG"] = p.phot_g_mean_mag - 5 * np.log10(a.D) - 10.0 - 2.7 * a.ebv
        p["c0"] = p.bp_rp - 1.3 * a.ebv
        out.append(p)
    return pd.concat(out, ignore_index=True)


def groups(d, verbose=True):
    for n, w in d.groupby("ngc"):
        a = w[w.phot_g_mean_mag.between(13.0, 16.2)]
        b = w[(abs(w.phot_g_mean_mag - 13.89) < 0.75) & (abs(w.bp_rp - 1.17) < 0.18)]
        v = w[w.c0.between(-0.17, 0.29) & w.MG.between(-0.5, 1.35)]
        x = w[w.c0.between(0.68, 1.9) & (abs(w.MG + 1.0) < 0.3)]
        print(
            n,
            "bright n, residual mas",
            len(a),
            a.prel.median().round(4),
            "twins n, residual mas",
            len(b),
            np.quantile(b.prel, [0.16, 0.5, 0.84]).round(4),
            "blue n, MG",
            len(v),
            round(v.MG.median(), 3),
            "red n,color",
            len(x),
            round(x.c0.median(), 3),
        )
    if verbose:
        q = d[(abs(d.phot_g_mean_mag - 13.89) < 0.75) & (abs(d.bp_rp - 1.17) < 0.18)]
        print(
            "Objects matched in apparent G and color",
            len(q),
            "p16/50/84",
            np.quantile(q.prel, [0.16, 0.5, 0.84]).round(4),
        )
        r = pd.read_csv(D / "bright_rvs.csv")
        t = pd.read_csv(D / "luminous_measured.csv")
        g = t[t.source_id == 3545978983024102528].iloc[0]
        comp = r[(r.known) & (r.q) & (abs(r.g - g.g) < 0.75) & (abs(r.c - g.c) < 0.18)]
        res = g.parallax - 10 ** ((10 - g.dm) / 5.0)
        print(
            "Candidate parallax",
            round(g.parallax, 4),
            "residual at C distance",
            round(res, 4),
            "cluster percentile",
            round((q.prel < res).mean() * 100, 1),
        )
        print(
            "Other published Ylgr candidates in the same magnitude and color window",
            len(comp),
            "median measured parallax",
            round(comp.parallax.median(), 4),
        )
        for _, z in comp.iterrows():
            print(
                z.source_id,
                round(z.g - g.g, 3),
                round(z.c - g.c, 3),
                round(z.parallax - g.parallax, 4),
                round(z.rv - g.rv, 2),
            )


def compare(cache=None):
    d = read("calibration_stars")
    if cache:
        raw = stars(cache).set_index("source_id").sort_index()
        ref = d.set_index("source_id").sort_index()
        assert np.array_equal(raw.index, ref.index)
        np.testing.assert_allclose(raw.to_numpy(), ref.to_numpy(), atol=0.000001)
        print("Checked", len(d), "bright targets against four Gaia DR4 cluster cones")
    groups(d)
    l = read("luminous_colors")
    blue = l[l.tag.str.startswith("blue")]
    print(
        "Six unverified blue candidates, range of absolute G at assumed distances",
        round(blue.MG.min(), 3),
        round(blue.MG.max(), 3),
    )
    rr = read("rr_parallaxes")
    subset = rr[
        (rr.source_id != 3545270347779216000) & rr.distance_kpc.between(5.0, 14.0)
    ]
    print(
        "Nearby RRab comparison",
        len(subset),
        "parallax residuals at 16%, median, 84%",
        np.round(np.quantile(subset.p4, [0.16, 0.5, 0.84]), 4),
    )


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cache", type=Path)
    compare(ap.parse_args().cache)
