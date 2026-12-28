"""Reconstruct the later velocity and chemistry tests from public DESI and Gaia archives.

The earlier 29 positions and assignments were frozen in wing_candidates.csv.
For the second sample and its controls the code starts again from Gaia and DESI metadata.
"""

from pathlib import Path
import argparse, hashlib
from astropy.io import fits
from scipy.interpolate import CubicSpline
from scipy.spatial import cKDTree
from geometry import (
    np,
    pd,
    PAR,
    read,
    rad,
    xyz,
    fy,
    Model,
    K,
    nominal,
    diagnostic,
    tangent,
    invnorm,
)
from archive import MANIFEST, full_frame, cut, sf


def fetch(directory, download=False):
    if download:
        import requests

        directory.mkdir(exist_ok=True, parents=True)
    for item in MANIFEST["mws_tiles"]:
        f = directory / item["filename"]
        if not f.is_file() and download:
            r = requests.get(item["url"], timeout=150)
            r.raise_for_status()
            if hashlib.sha256(r.content).hexdigest() != item["sha256"]:
                raise ValueError(f.name)
            f.write_bytes(r.content)
        if hashlib.sha256(f.read_bytes()).hexdigest() != item["sha256"]:
            raise ValueError(f.name)
    dfs = {}
    for item in MANIFEST["extra_queries"]:
        name = item["name"]
        f = directory / (name + ".csv")
        p = directory / (name + ".parquet")
        if not f.is_file() and not p.is_file() and download:
            r = requests.get(item["url"], params=item["spec"], timeout=360)
            r.raise_for_status()
            if "csv" not in r.headers.get("Content-Type", ""):
                raise ValueError("Check TAP result for " + name)
            f.write_bytes(r.content)
        if f.is_file():
            if hashlib.sha256(f.read_bytes()).hexdigest() != item["sha256"]:
                print("Changed TAP bytes, checking key measurements", name)
            dfs[name] = pd.read_csv(f, low_memory=False)
        else:
            dfs[name] = pd.read_parquet(p)
        if len(dfs[name]) != item["rows"]:
            raise ValueError("Check row count in " + name)
    return dfs


def atmosphere(q):
    a = pd.concat([q["ap11_0"], q["ap11_45"]])
    b = q["gaia_outer10"]
    c = "source_id radial_velocity radial_velocity_error rv_nb_transits rv_expected_sig_to_noise teff_gspphot logg_gspphot mh_gspphot".split()
    data = a.merge(
        b[c].rename(columns={name: name + "_dr3" for name in c[1:]}),
        on="source_id",
        how="left",
        validate="one_to_one",
    )
    data = data.sort_values("source_id").reset_index(drop=True)
    pd.testing.assert_frame_equal(
        data, read("gaia_parameters"), check_dtype=False, atol=1.0e-6
    )
    print(
        "Atmospheric values for",
        len(data),
        "Gaia DR4 sources and",
        len(b),
        "earlier lookups",
    )


def stellar_velocities(q, directory):
    t = read("desi")
    first = q["desius"]
    top = first[first.zcat_primary == "t"]
    assert len(top) == 29 and set(top.targetid) == set(read("desi_candidates").targetid)
    near = q["mws10north"]
    keep = near.targetid.isin(set(t.targetid) - set(top.targetid))
    out = [top, near[keep]]
    keys = "TARGETID TARGET_RA TARGET_DEC SN_R VRAD VRAD_ERR FEH FEH_ERR LOGG TEFF RVS_WARN SUCCESS".split()
    for item in MANIFEST["mws_tiles"]:
        path = directory / item["filename"]
        _, survey, program, _ = path.stem.split("-")
        ids = t[
            (t.target_dec < -6)
            & ~t.targetid.isin(top.targetid)
            & (t.program == program)
            & (t.survey == survey)
        ].targetid
        with fits.open(path) as file:
            dat = file[1].data
            w = dat[np.isin(dat["TARGETID"], ids)]
            d = pd.DataFrame(
                {
                    k.lower(): w[k].astype(
                        "int64"
                        if k in ("TARGETID", "SUCCESS", "RVS_WARN")
                        else "float64"
                    )
                    for k in keys
                }
            )
        assert len(d) == item["nIDs"]
        d["survey"] = survey
        d["program"] = program
        out.append(d)
    u = pd.concat(out, ignore_index=True)
    assert u.targetid.is_unique and set(t.targetid) == set(u.targetid)
    f = u.set_index("targetid").loc[t.targetid]
    for k in keys[1:]:
        np.testing.assert_allclose(f[k.lower()], t[k.lower()], rtol=2.0e-7, atol=1.0e-6)
    for k in ["survey", "program"]:
        assert np.all(f[k].to_numpy() == t[k].to_numpy())
    print(
        "Primary velocity records",
        len(u),
        "including",
        len(near[keep]),
        "in the northern query and",
        len(u) - len(near[keep]) - len(top),
        "from MWS coadd tables",
    )
    print("Additional nonprimary records among the first 29", len(first) - len(top))


SHIFT = 0.85
SCALE = 2.45 / 1.6


class Curve:
    def __init__(self, shift=SHIFT, scale=SCALE):
        self.shift = shift
        self.scale = scale
        self.knots = np.linspace(-24, 24, 9)
        self.p = PAR["wing_curve"]
        self.alpha = self.p[:12]
        b = self.p[12:].reshape(3, 52)
        self.coef = b[:, :45].reshape(3, 5, 9).copy()
        self.tail = b[:, 45:].copy()
        self.coef[:, 4] *= scale
        self.coef[:, 4] += shift
        self.tail[:, 2:4] *= scale
        self.tail[:, 5] += np.log(scale)
        self.spline = CubicSpline(
            self.knots, np.moveaxis(self.coef, 2, 0), bc_type="natural"
        )

    def vals(self, x, y, k):
        v = self.spline(x)[:, k]
        d = self.spline(x, 1)[:, k]
        ridge = v[:, 1]
        dy = y - ridge
        pu, pv = self.tail[k, :4].reshape(2, 2) @ np.stack([np.ones(len(x)), x / 24])
        u = v[:, 3] + pu * dy
        w = v[:, 4] + pv * dy
        ux = d[:, 3] - pu * d[:, 1] + self.tail[k, 1] * dy / 24
        vx = d[:, 4] - pv * d[:, 1] + self.tail[k, 3] * dy / 24
        su, sv = np.exp(self.tail[k, 4:6])
        cov = np.tanh(self.tail[k, 6]) * su * sv
        return ridge, d[:, 1], np.exp(v[:, 2]), u, w, ux, vx, pu, pv, su, sv, cov

    def predict(self, a, k, dm=None, m=None):
        if m is None:
            m = Model()
        x = a.x.to_numpy()
        y = a.y.to_numpy()
        t = pd.DataFrame(index=np.arange(len(a)))
        b, s, sy, u, v, ux, vx, pu, pv, su, sv, c = self.vals(x, y, k)
        c0 = a.errx.to_numpy() ** 2 + su**2 + 0.02**2
        c1 = a.erry.to_numpy() ** 2 + sv**2 + 0.02**2
        c2 = a["cov"].to_numpy() + c
        du = a.dx.to_numpy() - u
        dv = a.dy.to_numpy() - v
        t["q"] = invnorm(du, dv, c0, c1, c2)
        t["r"] = np.hypot(du, dv)
        t["eta"] = (y - b) / sy
        t["ridge"] = b
        t["slope"] = s
        t["width"] = sy
        t["mu_x"] = u + fy.vals(x, "mux")
        t["mu_y"] = v + fy.vals(x, "muy")
        t["chi"] = t.q**2 + t.eta**2
        if dm is None:
            d = nominal(x, k)
        else:
            d = 10 ** ((dm - 10) / 5.0)

        def deriv(name):
            lo = np.maximum(x - 0.10, fy.t.phi1.min())
            hi = np.minimum(x + 0.10, fy.t.phi1.max())
            return (fy.vals(hi, name) - fy.vals(lo, name)) / (hi - lo)

        mu = t.mu_x.to_numpy()
        mv = t.mu_y.to_numpy()
        q = diagnostic(m, x, y, d, mu, mv, ux + deriv("mux"), vx + deriv("muy"), pu, pv)
        t["ds"] = d
        t["pred"] = q.vr
        t["ref"] = fy.vals(x, "radial_velocity")
        t["dref"] = fy.vals(x, "distance")
        t["cross"] = (
            d * (q.ydot - s * q.xdot) / np.sqrt(1.0 + (s / np.cos(y * rad)) ** 2)
        )
        e, n = tangent(x, y)
        S = m.R @ m.vs
        sl = e @ S
        sb = n @ S
        g = s / np.cos(y * rad)
        t["dgal"] = (g * sl - sb) / (K * (mv - g * mu))
        t["kapp"] = (
            -np.cos(y * rad) * (pv * mu - pu * mv) / (mu**2 * rad)
            - np.sin(y * rad) * mv / mu
        )
        return t

    def assign(self, a):
        z = a.copy().reset_index(drop=True)
        p = [self.predict(z, k) for k in range(3)]
        score = np.array([q.chi.to_numpy() for q in p])
        z["winner"] = np.argmin(score, axis=0)
        z["gap"] = np.diff(np.sort(score, axis=0)[:2], axis=0)[0]
        for c in p[0].columns:
            z["fit_" + c] = np.choose(z.winner, [q[c].to_numpy() for q in p])
        z["candidate"] = (z.fit_q < 3) & (abs(z.fit_eta) < 2.5) & (z.fit_r < 0.35)
        z["confident"] = z.candidate & (z.gap > 4)
        return z


def positions(directory):
    frame = full_frame(directory)
    fy.t = frame.t
    a = pd.concat(
        [pd.read_parquet(p) for p in sorted(directory.glob("circle_*.parquet"))],
        ignore_index=True,
    ).drop_duplicates("source_id")
    g = cut(a, "all", frame)
    search = cKDTree(xyz(g.ra, g.dec))

    def match(ra, dec, bound, next_limit):
        dist, j = search.query(xyz(ra, dec), k=2)
        ok = (dist[:, 0] < rad * bound / 3600.0) & (
            dist[:, 1] > rad * next_limit / 3600.0
        )
        return g.source_id.to_numpy()[j[ok, 0]]

    l = sf(directory)
    legacy = match(l.ra3, l.dec3, 0.7, 1.0)
    s = fits.getdata(directory / "SDSSssppDR9_rerun122.fit.gz", 1)
    x, y = frame.rot(s["ra"], s["dec"])
    k = (abs(x) < 24) & (abs(y) < 5.5)
    sloan = match(s["ra"][k], s["dec"][k], 1.0, 1.5)
    w = pd.concat(
        [pd.read_parquet(p) for p in sorted(directory.glob("mws_*.parquet"))],
        ignore_index=True,
    )
    d, j = search.query(xyz(w.target_ra, w.target_dec))
    w = w.copy()
    w["source_id"] = g.source_id.to_numpy()[j]
    w["sep"] = d * 3600 / rad
    w = w[w.sep < 1].merge(g, on="source_id")
    first = read("desi_candidates")
    unknown = w[~w.source_id.isin(np.r_[first.source_id, legacy, sloan])]
    a = unknown
    a = a[
        (a.ruwe < 1.35)
        & (abs(a.pchi) < 3)
        & a.c.between(0.35, 1.3)
        & a.g.between(15.0, 20.5)
        & (a.errx < 0.36)
        & (a.erry < 0.36)
        & (abs(a.x) <= 24.0)
        & (abs(a.y) < 5.45)
    ]
    a = a[(a.rvs_warn == 0) & (a.success == 1) & (a.sn_r >= 5) & (a.sep < 0.5)].copy()
    a = (
        a.sort_values("sn_r", ascending=False)
        .drop_duplicates("source_id")
        .reset_index(drop=True)
    )
    assert len(a) == 4526, len(a)
    desi = read("desi")
    w1 = w.drop_duplicates(["targetid", "source_id", "program", "survey"]).copy()
    comparison = desi.merge(
        w1, on=["targetid", "source_id", "program", "survey"], validate="one_to_one"
    )
    assert len(comparison) == len(desi)
    assert (comparison.zcat_primary_y == "t").all()
    for col in ["x", "y", "c", "g", "sn_r", "sep"][:-1]:
        np.testing.assert_allclose(
            comparison[col + "_x"], comparison[col + "_y"], atol=1.0e-5
        )
    print(
        "First-sample match separation maximum",
        round(
            comparison.loc[comparison.source_id.isin(first.source_id), "sep"].max(), 3
        ),
        "arcsec",
    )
    print(
        "Merged abundance records",
        len(comparison),
        "second pool",
        len(a),
        "legacy masks",
        len(set(legacy)),
        len(set(sloan)),
    )
    return a, w1


def test(a, w):
    f = Curve()
    lock = read("wing_candidates")
    lock = lock[lock.survey == "desi"].reset_index(drop=True)
    m = lock[["source_id", "arm"]].merge(
        w.drop_duplicates("source_id"), on="source_id", validate="one_to_one"
    )
    assert len(m) == 29
    h = [f.predict(m, k) for k in range(3)]
    for col in ["pred", "ref", "q", "r", "eta"]:
        v = np.choose(m.arm, [d[col].to_numpy() for d in h])
        np.testing.assert_allclose(v, lock["fit_" + col], atol=1.0e-6)
    result = []
    for r in (0.0, 1.0, 1.5, 2.0):
        for j in range(12 if r else 1):
            angle = j * np.pi / 6
            u = a.copy()
            u["dx"] -= r * np.cos(angle)
            u["dy"] -= r * np.sin(angle)
            b = f.assign(u)
            b["eligible"] = b.candidate
            b["loose"] = (
                (b.fit_q < 4.0)
                & (b.fit_r < 0.60)
                & (abs(b.fit_eta) < 3)
                & (b.gap > 2.0)
            )
            b["offset"] = r
            b["angle_index"] = j
            result.append(b[b.loose | b.eligible])
    t = pd.concat(result, ignore_index=True).rename(columns={"winner": "arm"})
    ref = read("desi_tests")
    ref = ref[ref["sample"].isin(["control", "second"])]
    k = "source_id offset angle_index".split()
    rows = t.merge(ref, on=k, suffixes=("", "_fixed"), validate="one_to_one")
    assert len(rows) == len(ref) == len(t), (len(rows), len(ref), len(t))
    for col in "fit_q fit_r fit_eta fit_pred fit_ref arm gap".split():
        np.testing.assert_allclose(rows[col], rows[col + "_fixed"], atol=1.0e-5)
    for col in ("eligible", "loose"):
        assert (rows[col] == rows[col + "_fixed"]).all()
    print(
        "All",
        len(t),
        "second-sample and shifted-control assignments checked plus the original 29 individual predictions",
    )


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("directory", type=Path)
    ap.add_argument("--download", action="store_true")
    args = ap.parse_args()
    q = fetch(args.directory, args.download)
    atmosphere(q)
    stellar_velocities(q, args.directory)
    test(*positions(args.directory))
