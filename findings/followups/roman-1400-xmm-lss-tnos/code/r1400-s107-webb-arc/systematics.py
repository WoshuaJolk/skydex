"""Stability of the two-epoch link under nuisance models and correlated offsets."""

from dynamics import *
import sys


def shift(d, mask, vector):
    d = d.copy()
    d.loc[mask, "ra"] += vector[0] / 3600 / np.cos(np.radians(d.loc[mask, "de"]))
    d.loc[mask, "de"] += vector[1] / 3600
    return d


def cases():
    d = make_obs()
    jw = d.source == "JWST"
    yield "base", d, Errors()
    for key, err in [
        (
            "no_common",
            Errors(roman_common=0, roman_group=0, webb_common=0, webb_group=0),
        ),
        ("lowfloor", Errors(0.005, 0.004, 0.004, 0.004, 0.003, 0.003)),
        ("cautious", Errors(0.016, 0.014, 0.015, 0.018, 0.012, 0.012)),
        ("large_visit", Errors(0.012, 0.010, 0.015, 0.015, 0.025, 0.025)),
    ]:
        yield key, make_obs(err), err
    m = pd.read_csv(base / "horizons.csv").set_index("obs_id")
    v = d.copy()
    v.loc[jw, ["ox", "oy", "oz"]] = m.loc[d.label[jw], ["ox", "oy", "oz"]].values
    yield "horizons", v, Errors()
    raw = Errors(webb_group=0.025, webb_common=0.020)
    yield "raw", make_obs(raw, raw=True), raw
    for key, f in [
        ("visit1_only", lambda x: x.visit.str.endswith("001")),
        ("omit1", lambda x: ~x.visit.str.endswith("001")),
        ("omit2", lambda x: ~x.visit.str.endswith("002")),
        ("omit12", lambda x: ~x.visit.str.endswith("012")),
        ("training", lambda x: x["subset"].eq("train")),
        ("interleaved_only", lambda x: x.idx % 2 == 1),
        ("even_only", lambda x: x.idx % 2 == 0),
        ("F140M", lambda x: x.band.eq("F140M")),
        ("F162M", lambda x: x.band.eq("F162M")),
        ("F182M", lambda x: x.band.eq("F182M")),
        ("F210M", lambda x: x.band.eq("F210M")),
    ]:
        yield key, make_obs(subset=f), Errors()
    for key in d.loc[~jw, "group"].unique():
        yield "omit_" + key, d[d.group != key], Errors()
    # In the nominal solution each Roman pass/filter has an independent shift.
    # Here two filters from the same pass share the full term.
    u = d.copy()
    u.loc[~jw, "group"] = u.loc[~jw, "group"].str[:3]
    yield "pass_term", u, Errors()
    # All Roman observations from the same civil UTC night share the term.
    u.loc[~jw, "group"] = (
        pd.read_csv(base / "roman.csv").mjd_utc_mid.astype(int).astype(str).values
    )
    yield "utc_night_term", u, Errors()
    for axis, v in [("E", [0.025, 0]), ("N", [0, 0.025])]:
        for s in (-1, 1):
            yield f"common_{axis}{s:+d}", shift(d, jw, np.array(v) * s), Errors()
            mask = d.group.str.endswith("012")
            yield f"v12_{axis}{s:+d}", shift(d, mask, np.array(v) * s), Errors()
    stars = pd.read_csv(base / "stars.csv").groupby("id")[["ax", "ay"]].median()
    for k, a in stars.iterrows():
        yield f"only_gaia_{k}", shift(d, jw, (stars.median() - a).values), Errors()
    cat = pd.read_csv(base / "parallax.csv")
    _, e, n = axes(cat.ra.values, cat.dec.values)
    ob = d.loc[jw, ["ox", "oy", "oz"]].mean().values
    parallax = -np.c_[e @ ob, n @ ob] * cat.parallax.values[:, None] / 1000.0
    print("Omitted Gaia parallax correction in mas", np.round(parallax * 1000, 4))
    yield "parallax", shift(d, jw, np.median(parallax, axis=0)), Errors()
    for key, mask in [("only_webb_geo", jw), ("both_geo", d.source.notna())]:
        u = d.copy()
        earth = pd.read_csv(base / "earth_all.csv")
        assert earth.label.tolist() == d.label.tolist()
        u.loc[mask, ["ox", "oy", "oz"]] = (
            earth.loc[mask, ["ex", "ey", "ez"]].values / au
        )
        yield key, u, Errors()


def stress():
    results = []
    z0, _, truth = fitall()
    for label, d, err in cases():
        z, b, f = joint(d, z0, err)
        sim = element_draw(z, b)
        el = elements(z[None, :])[0]
        row = dict(name=label, chi2=f.chi2.sum(), dof=2 * len(f) - 6)
        for target, k in zip(el, sim):
            row[k + "_fit"] = target
            for q, s in zip([0.025, 0.50, 0.975], ["_lo", "", "_hi"]):
                row[k + s] = sim[k].quantile(q)
        m = truth[~truth.label.isin(f.label)].copy()
        if len(m):
            h, e, n = axes(m.ra.values, m.de.values)
            delta = tangent(directions(z, m) - h, e, n)
            row.update(
                withheld=len(m),
                withheld_median=np.median(norm(delta)),
                withheld_max=np.max(norm(delta)),
            )
        results.append(row)
    x = pd.DataFrame(results)
    x.to_csv("stress.csv", index=False)
    print(
        x[
            [
                "name",
                "chi2",
                "dof",
                "radius",
                "a_lo",
                "a",
                "a_hi",
                "q_fit",
                "i",
                "withheld_max",
            ]
        ]
        .round(4)
        .to_string(index=False)
    )


def bootstrap(n):
    """Perturb both coordinates using nominal coupled noise and refit each draw."""
    z, _, truth = fitall()
    rng = np.random.default_rng(1400107)
    sample = []
    for label, err in [
        ("base", Errors()),
        ("cautious", Errors(0.016, 0.014, 0.015, 0.018, 0.012, 0.012)),
    ]:
        d = make_obs(err)
        L = np.linalg.cholesky(covmat(d, err))
        ra, de = tosky(z, d)
        for j in range(n):
            noise = L @ rng.normal(size=(len(d), 2))
            s = d.copy()
            s["ra"] = ra + noise[:, 0] / 3600 / np.cos(np.radians(de))
            s["de"] = de + noise[:, 1] / 3600
            zz, b, r = joint(s, z, err)
            sample.append([label, j, r.chi2.sum(), *elements(zz[None, :])[0]])
            if (j + 1) % 64 == 0:
                print(label, j + 1, flush=True)
    q = pd.DataFrame(
        sample, columns=["model", "draw", "chi2", "radius", "a", "q", "e", "i"]
    )
    print(
        q.groupby("model")[["radius", "a", "q", "e", "i"]]
        .quantile([0.025, 0.50, 0.975])
        .round(4)
        .to_string()
    )
    q.to_csv("bootstrap.csv", index=False)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        bootstrap(int(sys.argv[1]))
    else:
        stress()
