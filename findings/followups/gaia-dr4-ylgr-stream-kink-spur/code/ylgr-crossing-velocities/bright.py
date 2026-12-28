"""Extended RVS selection. The scores here never use the line-of-sight velocity."""

import argparse
import numpy as np
import pandas as pd
from geometry import read, coeff3, icov, invnorm, fy, fvel, fromfit, PAR, loadp
from population import prepare, src, make, multistart, transformed, preds


def assess(a):
    p = coeff3()
    z = a.copy()
    for k, v in enumerate(p):
        du, dv = fvel(v, z.x, z.y)
        z["dist" + str(k)] = np.hypot(z.dx - du, z.dy - dv)
        c0, c1, c2 = icov(v)
        z["q" + str(k)] = invnorm(
            z.dx - du, z.dy - dv, c0 + z.errx**2, c1 + z.erry**2, c2 + z["cov"]
        )
        z["s" + str(k)] = (z.y - np.polyval(v[3:6][::-1], z.x / 10)) / np.exp(v[6])
    scores = (
        z[["q0", "q1", "q2"]].to_numpy() ** 2 + z[["s0", "s1", "s2"]].to_numpy() ** 2
    )
    z["k"] = np.argmin(scores, axis=1)
    z["score"] = np.sqrt(scores.min(axis=1))
    z["gap"] = np.sort(scores, axis=1)[:, 1] - np.sort(scores, axis=1)[:, 0]
    for q in ["dist", "q", "s"]:
        z["best" + q] = np.choose(z.k, [z[q + str(k)] for k in range(3)])
    z["pred"] = np.choose(
        z.k,
        [fromfit(k, z.x.to_numpy(), z.y.to_numpy()).vr.to_numpy() for k in range(3)],
    )
    if "e" in z:
        z["matched"] = z.e.notna()
    return z


def quality(a):
    return (
        (a.rv_expected_sig_to_noise > 3)
        & (a.rv_single_outlier_probability < 0.2)
        & ~a.rv_assumed_sb2
        & (a.rv_nb_transits >= 3)
        & a.e.between(0, 10, inclusive="neither")
    )


def select(b):
    return (b.bestq < 3.25) & (abs(b.bests) < 2.5) & (b.bestdist < 0.46)


def check():
    d = read("bright_rvs")
    z = assess(d)
    np.testing.assert_allclose(
        z[["k", "gap", "bestdist", "bestq", "bests", "pred"]],
        d[["k", "gap", "bestdist", "bestq", "bests", "pred"]],
        rtol=0.000002,
        atol=0.00001,
    )
    assert np.array_equal(quality(d), d.q)
    assert np.array_equal(select(z), d.keep)
    assert np.array_equal(~d.known & ~d.sspp & ~d.used & ~d.tagged, d.new)
    frozen = read("lum_candidates")
    cand = z[z.new & z.keep]
    assert set(cand.source_id) == set(frozen[frozen.matched].source_id)
    print(
        len(z),
        "RVS stars,",
        sum(z.q),
        "pass quality,",
        sum(z.q & z.new),
        "after removing earlier targets",
    )
    print(
        cand[
            [
                "source_id",
                "k",
                "q",
                "bestq",
                "bestdist",
                "bests",
                "gap",
                "pred",
                "rv",
                "e",
            ]
        ]
        .round(3)
        .to_string(index=False)
    )
    measured = read("luminous_measured")
    u = measured[measured.e.notna()].copy().set_index("source_id").loc[cand.source_id]
    np.testing.assert_allclose(u.track, fy.vals(u.x, "radial_velocity"), atol=0.00001)
    np.testing.assert_allclose(
        u[["rv", "e", "pred"]], cand[["rv", "e", "pred"]], atol=0.00001
    )
    g = u.loc[cand[cand.q].source_id.iloc[0]]
    assert g.rv == z[z.q].rv.max()
    print(
        "Track offsets, latitude (deg), motion (mas/yr), velocity (km/s)",
        np.round([g.y - fy.vals(g.x, "phi2"), np.hypot(g.dx, g.dy), g.rv - g.track], 3),
    )
    ctr = z[z.q & z.new & ~z.keep]
    print("Other quality RVS maximum", ctr.rv.max())
    _, _, full, _ = prepare()
    model = make(src(full, PAR["extended_field"])[0], 3, correct=True)
    full["wC"] = model.calc(loadp(), "wt")[:, 2]
    # Match the legacy markers used in the spectroscopic neighborhood check.
    q = full[(full.published == 0) & (full.sdss == 0)].copy()
    q["separation"] = np.hypot(q.x - g.x, q.y - g.y)
    for R in [0.5, 2.0]:
        w = q[q.separation < R]
        print(
            "Radius",
            R,
            "deg, noncatalog, non-SDSS",
            len(w),
            "C weight above 0.7",
            sum(w.wC > 0.70),
        )
    return g


def outside():
    # Original motion and RVS selection applied just outside the chosen latitude limit.
    d = read("outer_rvs")
    frozen = read("far_rvs").set_index("source_id").loc[d.source_id]
    q = assess(d)
    mask = select(q)
    assert len(q) == 129 and sum(q.q) == 73
    assert np.array_equal(mask, frozen.keep)
    assert np.array_equal(quality(q), frozen.q)
    np.testing.assert_allclose(
        q[["pred", "bestdist", "bestq", "bests"]],
        frozen[["pred", "bestdist", "bestq", "bests"]],
        rtol=0.000002,
        atol=0.00001,
    )
    print(
        "Outside the core,",
        sum(mask),
        "selected,",
        sum(mask & q.q),
        "passing RVS quality",
    )
    print(
        q[mask][["source_id", "q", "pred", "rv", "e", "resid"]]
        .round(3)
        .to_string(index=False)
    )
    print(
        "Other exterior velocities within 35 km/s of that prediction",
        sum((~mask) & (abs(q.rv - q.pred[mask].iloc[0]) < 35)),
    )


def shifted():
    a = read("blue")
    b = read("bright_rvs")
    a = a[a.new]
    b = b[b.new & b.q]
    counts = []
    for du in [-1.6, -0.8, 0.0, 0.8, 1.6]:
        for dv in [-1.6, -0.8, 0.0, 0.8, 1.6]:
            vals = []
            for z in [a, b]:
                q = assess(z.assign(dx=z.dx - du, dy=z.dy - dv))
                c = q[select(q)]
                vals.append(len(c))
                if "rv" in z:
                    vals.append(sum(abs(c.rv - c.pred) < 35.0))
            counts.append([du, dv, *vals])
    t = pd.DataFrame(counts, columns="du dv blue rvs v35".split())
    n = t[(t.du == 0) & (t.dv == 0)].iloc[0]
    ctrl = t[(t.du != 0) | (t.dv != 0)]
    print("Exploratory adjacent proper-motion windows")
    print(
        "Channel, selected, mean per control, max per control, summed over 24 overlapping controls"
    )
    for key in ["blue", "rvs", "v35"]:
        print(
            key,
            int(n[key]),
            round(ctrl[key].mean(), 3),
            ctrl[key].max(),
            ctrl[key].sum(),
        )
    return t


def leave_out(g):
    # Three starts, one borrowed from the all-star fit. This is a sensitivity check.
    _, _, d, t = prepare()
    u = d[
        (d.published == 0) & (d.sdss == 0) & (np.hypot(d.x - g.x, d.y - g.y) > 2.0)
    ].reset_index(drop=True)
    z = read("luminous_measured")
    z = z[z.source_id == g.name].copy()
    z["branch"] = z.k
    z["tag"] = "giant_C"
    b = transformed(z, 0.85, 2.45 / 1.6)
    m, r, fp, loss = multistart(u)
    w = preds(b, u, r.x, fp)
    print(
        "Excluding legacy entries, SDSS and two degrees around target, n",
        len(u),
        "losses",
        np.round(loss, 2),
    )
    print(
        w[["tag", "branch", "nearest", "d2", "pred2", "rv"]]
        .round(3)
        .to_string(index=False)
    )
    return w


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refit", action="store_true")
    a = parser.parse_args()
    g = check()
    shifted()
    outside()
    if a.refit:
        leave_out(g)
