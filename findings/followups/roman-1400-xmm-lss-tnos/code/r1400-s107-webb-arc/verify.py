"""Run the offline astrometric, holdout and control tests from the supplied tables."""

from dynamics import *
from scipy.spatial import cKDTree
import hashlib


def read(name):
    return pd.read_csv(base / (name + ".csv"))


def compare(a, b, atol):
    np.testing.assert_allclose(a, b, rtol=0, atol=atol, equal_nan=True)


def solve(d, z0, report=False, maxiter=15):
    t = d.tdb.values
    ob = np.ascontiguousarray(d[["ox", "oy", "oz"]].to_numpy())
    h, e, n = axes(d.ra.values, d.de.values)
    err = d.sig.values[:, None]

    def calc(z):
        return tangent(pred(z, t, ob) - h, e, n) / err

    def raw(z):
        return calc(z).ravel()

    def jac(z):
        ds = np.array([1.0e-6] * 3 + [1.0e-8] * 3)
        return np.column_stack(
            [(raw(z + v) - raw(z - v)) / (2 * s) for v, s in zip(np.diag(ds), ds)]
        )

    result = least_squares(
        raw, z0, jac=jac, x_scale="jac", max_nfev=maxiter, xtol=2.0e-14, ftol=1.0e-12
    )
    z = result.x
    res = calc(z)
    J = result.jac
    l, s, hv = np.linalg.svd(J, full_matrices=False)
    basis = hv.T / s
    d = d.copy().reset_index(drop=True)
    d[["dra", "dde"]] = res * err
    d["chi2"] = (res * res).sum(axis=1)
    if report:
        print(
            "orbit",
            len(d),
            round(d.chi2.sum(), 2),
            "dof",
            2 * len(d) - 6,
            "aeq",
            np.round(elements(z[None, :])[0], 5),
            "nfev",
            result.nfev,
            flush=True,
        )
    return z, basis, d


def mean_anchor(d):
    # A single JWST position at the mean time. No local rates used.
    g = d[d.group == "jw07814001001"]
    j = observations(
        np.mean(g.tdb),
        g[["ox", "oy", "oz"]].mean().to_numpy(),
        np.mean(g.ra),
        np.mean(g.de),
        0.012,
        "mean_001",
    )
    j["group"] = "jw07814001001"
    j["source"] = "JWST"
    return pd.concat([d[d.source == "Roman"], j], ignore_index=True)


def forecasts():
    digests = {
        "visit1": "21d0c9b565334e56a362f690042d30e1be796487cec848b4f39f33fefc273a34",
        "predictions": "44397f9d33d4c16871696885dd88b22cc1d352ed8b4a60bd5cd94545b6d29535",
    }
    for name, s in digests.items():
        assert (
            hashlib.sha256(
                (base / (name + ".csv")).read_bytes().replace(b"\r\n", b"\n")
            ).hexdigest()
            == s
        )
    d = read("nircam")
    original = read("visit1")
    forecasts = read("predictions")
    h = read("initial")
    assert len(set(h.label)) == 5
    assert not set(h.label) & set(d.obs_id[d.subset.ne("train")])
    assert set(h.label) == set(d.obs_id[(d.subset == "train") & d.found])
    assert len(d) == 36 and d.obs_id.nunique() == 36
    assert set(d.obs_id) == set(
        forecasts.obs_id[forecasts.inside & forecasts.um.le(2.2)]
    )
    assert np.all(forecasts.obs_release_date < "2026-12-27")
    assert set(original.obs_id) == set(d.obs_id[d.visit.str.endswith("001")])
    compare(original[["pra", "pde"]], d.iloc[:12][["pra", "pde"]], 1.0e-12)
    assert (original.train2.values == d.iloc[:12].subset.eq("train")).all()
    compare(
        forecasts.set_index("obs_id").loc[d.obs_id, ["pra", "pde"]],
        d[["pra", "pde"]],
        1.0e-12,
    )
    roman = make_obs().iloc[:8][h.columns]
    start = read("states").set_index("set").loc["seed"].to_numpy()
    z, b, fit = solve(pd.concat([roman, h], ignore_index=True), start)
    ra, de = tosky(z, read("horizons").set_index("obs_id").loc[d.obs_id])
    error = np.hypot((ra - d.pra) * np.cos(np.deg2rad(de)), de - d.pde) * 3600
    assert error.max() < 0.0001
    print(
        "Roman and five search centroids reproduce the forecasts within",
        round(error.max() * 1000, 6),
        "mas",
    )
    return d


def holdout(d):
    y, x = np.mgrid[-220:221, -220:221] * 0.025
    r = np.hypot(x, y)
    ok = (r >= 0.35) & (r <= 5.5)
    # Retain historical ordering of grid coordinates.
    offsets = np.vstack([np.zeros((1, 2)), np.column_stack([y[ok], x[ok]])])
    peaks = read("local_peaks")
    assert (peaks.snr > 4.5).all() and (peaks.coverage > 0.55).all()
    trees = []
    response = []
    for row in d.itertuples(index=False):
        p = peaks[peaks.obs_id == row.obs_id]
        tree = cKDTree(p[["east", "north"]].values)
        trees.append(tree)
        hits = tree.query(offsets, distance_upper_bound=row.limit)[0] < row.limit
        response.append(hits)
    response = np.stack(response, axis=1)
    assert np.array_equal(response[0], d.found)
    assert np.array_equal(d.coverage.gt(0.55), d.found)
    assert d.found.sum() == 34
    assert np.all(d.snr_peak[d.found] > 4.5)
    sets = {
        "discovery": d.subset == "train",
        "interleaved": d.subset == "test",
        "visit002": d.visit.str.endswith("002"),
        "visit012": d.visit.str.endswith("012"),
        "joint_test": d.subset != "train",
        "all": d.subset.notna(),
    }
    ref = read("translations").set_index("set")
    frc = read("forced").set_index("name")
    rows = []
    for name, sel in sets.items():
        n = response[:, sel].sum(1)
        j = n[1:].argmax() + 1
        score = d.snr0[sel & d.coverage.gt(0.55)]
        a = ref.loc[name]
        f = frc.loc[name]
        compare(
            [n[0], n[j], len(n) - 1, *offsets[j]],
            [a.target, a["max"], a.n, a.best_e, a.best_n],
            1.0e-9,
        )
        compare(
            [
                len(score),
                (score > 0).sum(),
                (score > 4.5).sum(),
                score.sum() / np.sqrt(len(score)),
                np.clip(score, -6, 6).sum() / np.sqrt(len(score)),
            ],
            [f.on, f.positive, f.gt45, f.raw, f.clip6],
            1.0e-5,
        )
        rows.append(
            [
                name,
                sel.sum(),
                len(score),
                f.positive,
                f.gt45,
                n[0],
                n[j],
                round(f.raw, 2),
                round(f.clip6, 2),
                round(f.clip6_max, 2),
            ]
        )
    print(
        pd.DataFrame(
            rows,
            columns=[
                "set",
                "frames",
                "usable",
                "positive",
                "forced_gt4.5",
                "peaks",
                "control_max",
                "sum",
                "clip",
                "clip_control_max",
            ],
        ).to_string(index=False)
    )
    for row in read("rotations").itertuples(index=False):
        matched = np.zeros(len(d), bool)
        for _, g in d.groupby("visit"):
            v = (
                np.column_stack(
                    [
                        (g.pra - g.pra.mean()) * np.cos(np.deg2rad(g.pde)),
                        g.pde - g.pde.mean(),
                    ]
                )
                * 3600
            )
            if row.angle == "stationary":
                q = np.zeros_like(v)
            elif row.angle == "reverse_order":
                q = v[::-1]
            else:
                a = np.deg2rad(float(row.angle))
                c, s = np.cos(a), np.sin(a)
                q = v @ np.array([[c, s], [-s, c]])
            for j, delta in zip(g.index, q - v):
                matched[j] = trees[j].query(delta)[0] < d.limit.iloc[j]
        for key, sel in sets.items():
            assert matched[sel].sum() == getattr(row, key)
    return sets


def controls(d):
    # Numerical check of the Gaia-anchored frame graph.
    stars = read("stars")
    pairs = read("pairs")
    assert len(pairs) == 630 and len(stars) == 29 and stars.id.nunique() == 2
    shifts = d[["pwcs_e", "pwcs_n"]].values
    compare(
        pairs[["dx", "dy"]].values - (shifts[pairs.i] - shifts[pairs.j]),
        pairs[["errx", "erry"]],
        1.0e-10,
    )
    ref = stars[["dx", "dy"]].values - shifts[stars.j]
    compare(
        pd.DataFrame(ref).groupby(stars.id).median().median().to_numpy(),
        [0.0, 0.0],
        1.0e-10,
    )
    on = d[d.found]
    compare(
        on.ra_wcs - on.pwcs_e / 3600 / np.cos(np.deg2rad(on.de_wcs)), on.ra, 1.0e-10
    )
    compare(on.de_wcs - on.pwcs_n / 3600, on.de, 1.0e-10)
    obs = pd.read_csv(base / "astrometry.psv", comment="#", sep="|")
    assert len(obs) == 34 and obs.obsSubID.is_unique and (obs.stn == 274).all()
    assert (obs.remarks.str.split().str[2].to_numpy() == on.obs_id.to_numpy()).all()
    compare(obs[["ra", "dec"]], on[["ra", "de"]], 5.1e-9)
    compare(
        Time(obs.obsTime.values.astype(str), format="isot", scale="utc").mjd,
        on.mjd,
        0.00051 / 86400,
    )
    earth = read("earth").set_index("obs_id").loc[on.obs_id, ["ex", "ey", "ez"]].values
    compare(
        obs[["pos1", "pos2", "pos3"]].values + earth,
        on[["ox", "oy", "oz"]].values * au,
        0.0001,
    )
    print("Frame alignment offsets, times and spacecraft vectors verified.")


def orbit():
    z, b, d = fitall()
    original = read("fit")
    assert d.label.tolist() == original.label.tolist()
    compare(d[["dra", "dde"]], original[["dra", "dde"]], 1.0e-6)
    compare(d.chi2.sum(), original.chi2.sum(), 0.001)
    arc = read("roman").mjd_utc_mid.max() - read("nircam").mjd.min()
    print(
        "Linked arc (d), chi2, dof",
        round(arc, 6),
        round(d.chi2.sum(), 5),
        2 * len(d) - 6,
    )
    print("Barycentric radius, a, q, e, i", np.round(elements(z[None, :])[0], 5))
    sim = element_draw(z, b)
    pct = sim.quantile([0.025, 0.5, 0.975])
    print("Local conditional draws")
    print(pct.round(5).to_string())
    # Terminate with a fresh orbit using just one visit-1 position and no measured JWST rate.
    q = d[d.source == "JWST"]
    single = mean_anchor(d)
    z1, b1, r = joint(single, z)
    h, e, n = axes(q.ra.values, q.de.values)
    delta = tangent(directions(z1, q) - h, e, n)
    pos = tangent(h, *axes(q.ra.mean(), q.de.mean())[1:])
    dt = (q.tdb.values - q.tdb.mean()) * 24
    slope = np.linalg.lstsq(
        np.c_[np.ones(len(q)), dt], np.column_stack([pos, delta]), rcond=None
    )[0][1]
    compare(
        slope,
        read("experiments")
        .set_index("experiment")
        .loc["one_anchor", ["ve", "vn", "dve", "dvn"]]
        .astype(float),
        1.0e-5,
    )
    print(
        "JWST displacement and elapsed hours",
        round(norm(pos[-1] - pos[0]), 4),
        round(np.ptp(dt), 5),
    )
    print(
        "Measured rate and predicted minus observed (east, north, arcsec/h)",
        np.round(slope, 6),
    )
    print("Maximum separation using one anchor (arcsec)", round(norm(delta).max(), 5))


def survey():
    if not (base / "trials.csv").exists():
        return
    groups = read("trials")
    tests = read("directions")
    valid = groups.plan == groups.n
    assert set(tests.group) == set(groups.group[valid])
    assert (tests.groupby("group").angle.nunique() == 18).all()
    target = tests[tests.angle == 0]
    assert target.n5.sum() == 3 and tests.loc[tests.angle != 0, "n5"].sum() == 0
    assert set(target.group[target.n5 > 0]) == {
        "S107-jw07814001001-nrca1",
        "S107-jw07814001002-nrca3",
        "S107-jw07814001012-nrcb4",
    }
    print(
        "Attempted groups, complete groups, direction checks",
        len(groups),
        valid.sum(),
        len(tests),
    )
    print(tests.groupby("angle")[["n", "nwide", "nrobust", "n5"]].sum().to_string())


def diagnostic_checks():
    d = read("nircam")
    spectra = read("archives")
    assert spectra.obs_id.tolist() == d.obs_id.tolist()
    labels = np.where(spectra.pupil == "CLEAR", spectra["filter"], spectra.pupil)
    assert np.array_equal(d.band, labels)
    q = d[d.found]
    assert len(q) == 34 and q.snr_peak.min() == 4.65
    print(
        "Smallest usable peak",
        q.snr_peak.min(),
        "median DQ centroid shift in mas",
        round(q.dq_shift.median() * 1.0e3, 3),
    )
    signed = read("signed")
    pair = signed[signed.group == "joint_test"].sort_values("sign")
    assert pair.peaks.tolist() == [0, 29] and pair.best.tolist() == [4, 3]
    n = read("localnoise")
    assert n[n.finite == 0].ncenter.tolist() == [32, 32]
    assert sum(n.peak.gt(4.5)) == 34
    f = read("field_scores")
    sub = f[f.group.eq("joint_test") & f.sign.eq(1)].iloc[0]
    assert sub.gt45 == 26 and sub.gt45_max == 5
    ids = read("identifications")
    assert (
        len(ids) == 221 and ids.name.nunique() == 221 and ids.iloc[0]["name"] == "S107"
    )
    assert ids.iloc[1].chi2 > 1600.0
    print("Two lowest chi-squared values among Roman trials")
    print(ids.iloc[:2][["name", "n", "chi2", "dof"]].round(3).to_string(index=False))
    print("Nominal Distant.txt nearest angular distances (arcsec)")
    print(read("neighbors").groupby("source").sep_arcsec.min().round(1).to_string())
    known = read("mpc_check")
    assert len(known) == len(read("mpc_obs")) == read("mpc_receipts").n.sum() == 697
    print(
        "Smallest separation from 697 actual MPC positions",
        round(known.sep_arcsec.min(), 2),
        "arcsec",
    )
    itf = read("itf_nearest")
    itf = itf[itf.metric < 5]
    assert len(itf) == 14 and itf.key.nunique() == 4
    print("ITF positions inside broad screen, measured and predicted rates (arcsec/h)")
    for name, g in itf.groupby("key"):
        a, b = g.sort_values("mjd").iloc[[0, -1]].to_dict("records")

        def rate(x, y):
            dx = (b[x] - a[x]) * np.cos(np.radians(a[y]))
            return np.hypot(dx, b[y] - a[y]) * 3600 / (b["mjd"] - a["mjd"]) / 24

        u = rate("ra", "de")
        v = rate("projected_ra", "projected_de")
        print(name, len(g), round(u, 3), round(v, 3))
        assert u > 11 and v < 3
    print(
        "Largest displacement with direct numerical propagation (mas)",
        read("integration").offset_mas.max(),
    )
    stress = read("stress").set_index("name")
    assert stress.loc[["omit1", "omit2", "omit12"], "withheld_max"].max() < 0.022
    print(
        stress.loc[
            ["base", "cautious", "large_visit", "raw", "both_geo"],
            ["chi2", "dof", "radius", "a_lo", "a_hi"],
        ]
        .round(3)
        .to_string()
    )
    if (base / "bootstrap.csv").exists():
        print(
            read("bootstrap")
            .groupby("model")[["radius", "a", "q", "e", "i"]]
            .quantile([0.025, 0.5, 0.975])
            .round(4)
            .to_string()
        )
    print(
        "Search combinations, available, distinct products, delivered products and total peak rows"
    )
    survey = read("search")
    print(
        len(survey),
        survey.digest.count(),
        survey.obs_id.nunique(),
        survey[survey.digest.notna()].obs_id.nunique(),
        survey.peaks.sum(),
    )
    print("Sequences retained by initial loose cut", len(read("sequences")))


if __name__ == "__main__":
    d = forecasts()
    holdout(d)
    controls(d)
    orbit()
    survey()
    diagnostic_checks()
    from omitgroups import evaluate
    folds = evaluate()
    assert folds.miss.max() < 0.044
    assert np.allclose(folds.miss, read("omitgroups").miss, atol=1e-5)
    print("All checks passed.")
