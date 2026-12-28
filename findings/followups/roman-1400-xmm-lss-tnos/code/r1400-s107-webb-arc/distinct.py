"""Refit the same January JWST track to each accepted or known Roman track.
This is a test among published alternatives and does not test uncatalogued objects.
"""

from dynamics import *


def seeds(d, alt):
    r = d[d.source.eq("Roman")]
    w = d[d.source.eq("JWST")]

    # Fit one Cartesian straight line in barycentric ICRS, using both arcs.
    def tangentfit():
        h, e, n = axes(d.ra.values, d.de.values)
        u = d.tdb.values - T
        ob = d[["ox", "oy", "oz"]].values
        m = np.vstack([np.c_[a, a * u[:, None]] for a in [e, n]])
        b = np.hstack([(a * ob).sum(1) for a in [e, n]])
        wt = np.tile(1.0 / d.sig.values, 2)
        x = np.linalg.lstsq(m * wt[:, None], b * wt, rcond=None)[0]
        x[:3] += x[3:] * norm(x[:3]) / 173.14463267
        return x

    # Second seed from two mean sightlines at a common approximate distance.
    def eq_dist(distance=45.0):
        def approx(g):
            t = g.tdb.mean() - distance / 173.14463267
            return (
                t,
                g[["ox", "oy", "oz"]].mean().values
                + distance * axes(g.ra.mean(), g.de.mean())[0],
            )

        tr, xr = approx(r)
        tw, xw = approx(w)
        v = (xr - xw) / (tr - tw)
        return np.r_[xr + (T - tr) * v, v]

    z = tangentfit()
    if 10.0 < norm(z[:3]) < 140.0:
        yield z
    yield eq_dist()
    if alt:
        yield eq_dist(22.0)
        yield eq_dist(84.0)


def attempt(j, q, alt=False):
    q = q.copy()
    q["sig"] = np.hypot(q.err.values * 0.001, 0.009)
    q["source"] = "Roman"
    q["label"] = q.name + "_" + q["group"]
    d = pd.concat([q[j.columns], j], ignore_index=True)
    scores = []
    for v in seeds(d, alt):
        try:
            z, b, res = joint(d, v)
        except (AssertionError, ValueError, np.linalg.LinAlgError):
            continue
        a = elements(z[None, :])[0]
        scores.append(
            dict(
                name=q.name.iloc[0],
                n=len(q),
                chi2=res.chi2.sum(),
                dof=2 * len(res) - 6,
                median_arcsec=res.separation.median(),
                radius=a[0],
                a=a[1],
                q=a[2],
            )
        )
    if not scores:
        raise RuntimeError(q.name.iloc[0])
    return min(scores, key=lambda s: s["chi2"])


def main(alt=False):
    j = make_obs()
    j = j[j.source.eq("JWST")].reset_index(drop=True)
    rows = []
    for name, q in pd.read_csv(base / "others.csv").groupby("name"):
        rows.append(attempt(j, q, alt))
    result = pd.DataFrame(rows).sort_values("chi2")
    print(result.head(10).round(4).to_string(index=False))
    return result


if __name__ == "__main__":
    import sys

    d = main("--all" in sys.argv)
    d.to_csv("identifications.csv", index=False)
