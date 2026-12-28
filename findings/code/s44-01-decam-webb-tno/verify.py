"""Offline replay from individual measurements. Run with Python 3."""

from orbit import *
import hashlib, warnings


def read(k):
    return pd.read_csv(base / (k + ".csv"))


def fixed(q, label, stat):
    raw = read(label + "-" + stat)
    assert len(raw) == 1361 and set(q.key) == set(raw.columns)
    assert np.allclose(
        raw.iloc[0].values,
        q.set_index("key").loc[raw.columns, "s" if stat == "sc" else "alt"].values,
        atol=0.00001,
    )
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        nights = np.stack(
            [
                np.nanmean(np.clip(raw[n.key].values, -6, 6), axis=1)
                for _, n in q.groupby("date")
            ]
        )
    valid = np.isfinite(nights).sum(0)
    score = np.nansum(nights, 0) / np.sqrt(np.maximum(1, valid))
    ctrl = score[1:][valid[1:] >= 0.82 * len(nights)]
    print(
        label,
        stat,
        len(q),
        len(nights),
        sum(nights[:, 0] > 0),
        round(score[0], 4),
        "max abs",
        round(abs(ctrl).max(), 4),
        "n",
        len(ctrl),
    )
    assert np.all(nights[:, 0] > 0) and score[0] > np.max(abs(ctrl))


def verify():
    q = read("measurements")
    for k in ["newr", "newz", "ext2024"]:
        v = q[(q.source == k) & (q.test != "calibration")]
        for name in ["sc", "alt"]:
            fixed(v, k, name)
    assert len(read("accepted1")) == 4 and len(read("accepted-1")) == 0
    assert len(read("initial-fit")) == 8
    assert set(q[q.test == "independent-r"].date).isdisjoint(read("choices").date)
    p = read("previous-r-peaks")
    print(
        "2024 r tile, strongest positive control, count",
        p.positive[0],
        p.positive[1:].max(),
        p.positive[1:].count(),
    )
    assert p.positive[0] > 11 and p.positive[1:].max() < 8.13
    for k in ["previous", "early"]:
        z = read(k + "-z-held").groupby("date").score.mean().dropna()
        print(
            k, "z", len(z), sum(z > 0), round(z.clip(-6, 6).sum() / np.sqrt(len(z)), 3)
        )
    d = read("astrometry")
    q = read("all")
    m = read("exterior")
    u = pd.concat([q, m], ignore_index=True)
    use = (u.snr >= 3) & (u.stat >= 2) & ~u.limit
    assert set(u[use].key) == set(d.key) and d.key.is_unique
    z = read("states").set_index("set").loc["joint"].values
    r = review(d, z)
    assert np.allclose(read("sensitivity").a, r.a, atol=0.0003)
    assert len(d) == 40 and d.date.nunique() == 30
    p = read("mpc")
    print(
        "Nearest nominal MPCORB matches (arcsec)",
        p["first"].min(),
        p["second"].min(),
        p.combined.min(),
    )
    print("Smallest ITF miss (arcsec)", read("itf-nearest").sep.min())
    print(
        "Nearest JPL first/last positions (arcsec)",
        read("first_obs").miss.min(),
        read("last_obs").miss.min(),
    )
    print("Replayed 40 positions and all fixed tracks.")


if __name__ == "__main__":
    verify()


def space():
    d = read("astrometry")
    w = read("space")
    native = read("native44").iloc[:4]
    assert np.allclose(w.ra, native.ra, rtol=0, atol=1.0e-9)
    assert np.allclose(w.dec, native.de, rtol=0, atol=1.0e-9)
    a = pd.concat([d, w], ignore_index=True)
    assert len(a) == 44
    state = read("states").set_index("set").loc["combined"].values
    x, res, chi, cov = fit(a, state)
    assert np.max(abs(x - read("space-state").iloc[0].values)) < 0.00001
    start = read("webb").query("margin>0")
    start = start[start.tag.str.endswith("nrca4")].copy()
    v = np.array([np.cos(np.deg2rad(w.dec.mean())), 1]) * 3600.0
    design = start[["ra", "de"]].values
    yy = w[["ra", "dec"]].values
    displacement = lambda q: np.linalg.norm(v * (q[-1] - q[0]))
    print(
        "Webb motion, measured and predicted in arcseconds",
        displacement(yy),
        displacement(design),
    )
    print(
        "Positions, joint arc, chi2/dof, R a q e i",
        len(a),
        np.ptp(a.mjd.values),
        chi,
        2 * len(a) - 6,
        elements(x[None])[0],
    )
    print("Maximum residual (Webb)", np.max(norm(res[-4:])))
    print(
        "Split integrations per frame",
        len(read("split44")) / len(w),
        "minimum fitted flux / estimated error",
        read("split44").snr.min(),
    )
    for sign in ["1", "-1"]:
        g = read("gridnative" + sign)
        good = (
            (g.nfit == 4)
            & (g.mx < 1.59)
            & (g.pixels >= 27)
            & (g.peak >= 4.0)
            & (g.flo >= 0.33 * g.fhi)
            & (g.scatter < 0.025)
        )
        print("Sign, searched and passed", sign, len(g), good.sum())
        assert good.sum() == (sign == "1")
        if good.any():
            assert np.allclose(g[good][["e", "n"]].values, [1.02, 0.99])
    print("Combined fit and retrospective checks passed.")


if __name__ == "__main__":
    space()


def further():
    t = read("further")
    f = read("further-controls")
    for fresh in [True, False]:
        g = t[(t.fresh == fresh) & t.s.notna()]
        for k, col in [("sc", "s"), ("alt", "alt")]:
            scores = g[col].clip(-6.0, 6.0).groupby(g.date).mean()
            central = scores.sum() / np.sqrt(len(scores))
            a = f[(f.fresh == fresh) & (f.kind == k)]
            assert abs(central - a.score.iloc[0]) < 0.00001
            other = a[(a.idx > 0) & (a["count"] >= 0.82 * len(scores))]
            print(
                "Ancillary DECam, fresh subset",
                fresh,
                col,
                len(g),
                len(scores),
                round(central, 3),
                "higher controls",
                (other.score >= central).sum(),
                len(other),
            )


if __name__ == "__main__":
    further()


def gaia_test():
    """Local WCS translation sensitivity check on all 40 Blanco positions."""
    ties = read("ground-ties").set_index("key")
    d = read("astrometry").set_index("key")
    assert ties.index.equals(d.index) and ties.matches.min() >= 50
    d.ra -= ties.east / 3600.0 / np.cos(np.deg2rad(d.dec))
    d.dec -= ties.north / 3600.0
    start = read("space-state").iloc[0].values
    print(
        "Reference stars per frame",
        ties.matches.min(),
        ties.matches.median(),
        ties.matches.max(),
    )
    for sample in [d, pd.concat([d, read("space").set_index("key")])]:
        x, dr, chi, C = fit(sample.reset_index(), start)
        el = elements(x[None])[0]
        print("Gaia offset sensitivity", len(sample), chi, el.round(6))
    assert abs(chi - 101.935) < 0.01 and abs(el[0] - 40.183044) < 1.0e-5


if __name__ == "__main__":
    gaia_test()
