"""Gaia DR4 colour factor against time, from ESA's bulk files (no login). Writes the curves behind audit.py.

python pipeline.py fetch rrl|contact|constant [N]    positions and light of the stars in stars_*.csv (N: only N stars, spread over the list)
python pipeline.py fit                               writes colour_factor_data/curves.json; then: python audit.py colour_factor_data/curves.json

Needs numpy, pandas, pyarrow, datafusion. A full fetch takes about 20 minutes for each list of variable stars and 2 for the constant stars; the fit takes 1 minute and a few GB of memory.

Positions: one per visit, the weighted mean of the CCDs of the astrometric field that AGIS used, ungated, without processing flags 0x50 and within
5 sigma of their median; at least 4 of them; no multi-peak or blended visits. G < 16 only, the limit of the bulk epoch astrometry.
Own terms of each star: place, motion, parallax, an offset per field of view, a constant error of the assumed colour; for stars that vary also a blend term
(1 / flux x sin, cos of the scan angle) and one constant colour (contact binaries: brightness) term per field, so that only changes with time are measured.
Shared terms: one factor per field and time block for the colour change (mas um) and one for the brightness change (mas / mag).
Sign as in the archive: an error d of the assumed nu_eff moves centroid_pos_al by -colour_factor_al x d.

How the stars were chosen (all brighter than G = 16):
stars_rrl.csv       RRab and RRc stars that are not in the entry, G amplitude > 0.4 mag (5 to 95%), at least 25 visits of photometry; all with 13 < G < 15, 4500 random ones fainter
stars_contact.csv   Gaia's eclipsing binaries with periods of 0.2-0.8 d, both eclipses deep (> 0.35 and > 0.3 mag) and long (> 0.3 of a period), RUWE < 1.4, BP-RP < 1.4;
                    all with 13 < G < 15, 3000 random ones fainter
stars_constant.csv  RUWE < 1.25, no variability flag, ipd_frac_multi_peak <= 2, ipd_frac_odd_win = 0, at least 35 matched visits, no other Gaia source within 3 arcsec, extra scatter < 0.25 mas.
                    dnu = nu_eff from BP-RP (less 0.01) - 1.43. "wrong": the whole sky, nu_eff_used_in_astrometry = 1.43 and |dnu| > 0.07.
                    "right": 220 random files of the source table, nu_eff_used_in_astrometry within 0.012 of the one from BP-RP, 0.07 < |dnu| < 0.16.
"""
import io
import json
import sys
import time
import urllib.request
import uuid
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

HERE, OUT = Path(__file__).resolve().parent, Path("colour_factor_data")
HOST, DR4 = "https://cdn.gea.esac.esa.int", "/Gaia/gdr4/"
SKY, LIGHT = "Golden_sample/EpochAstrometryGoldenSample/", "Photometry/EpochPhotometry/"
ARRAYS = ("obs_time_tcb", "scan_pos_angle", "colour_factor_al", "centroid_pos_al", "centroid_pos_error_al", "used_by_agis_al", "ccd_proc_flags", "gates")
SINGLE = ("source_id", "transit_id", "obs_time_bary_corr", "parallax_factor_al", "nu_eff_used_in_astrometry", "multipeak", "blended")
BASE, YEAR = 230_000_000_000_000_000, 365.25 * 86400e9  # ns
E0, E1, NB = 2014.55, 2020.07, 20  # the entry's time blocks
PRIOR = 0.012  # 1/um, error of the true colour of a constant star
HUES = (1.3, 1.5, 1.54, 1.57, 1.59, 1.61, 1.75)  # mean nu_eff of RR Lyrae stars, 1/um


# ---------------------------------------------------------------- reading


def web(path, first=None, last=None):
    head = {"User-Agent": "python"}
    if first is not None:
        head["Range"] = f"bytes={first}-{last}"
    for i in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(HOST + DR4 + path, headers=head), timeout=60) as f:
                return f.read()
        except OSError as e:
            err = e
            time.sleep(2 * (i + 1))
    raise err


class Table:
    """A bulk table. Files are named after a HEALPix region and are in order of source ID inside it, so a few footers lead to the right one."""

    def __init__(self, name):
        import datafusion
        from datafusion.object_store import Http

        self.name, self.ends, self.by = name, {}, defaultdict(list)
        self.size = {r.split()[0][2:]: int(r.split()[1]) for r in web(name + "_data_file_sizes.txt").decode().splitlines() if r.strip()}
        for n in sorted(self.size):
            self.by[Path(n).stem.split("_")[1]].append(n)
        c = datafusion.SessionConfig().with_target_partitions(1)
        for k in ("pushdown_filters", "reorder_filters"):
            c = c.set("datafusion.execution.parquet." + k, "true")
        self.c = datafusion.SessionContext(c.set("datafusion.execution.collect_statistics", "false"))
        self.c.register_object_store("https://", Http(HOST), HOST[8:])

    def span(self, n):
        import pyarrow.parquet as pq

        if n not in self.ends:
            tail = 65536
            while True:
                t = web(self.name + n, max(self.size[n] - tail, 0), self.size[n] - 1)
                k = int.from_bytes(t[-8:-4], "little") + 8
                if k <= len(t):
                    break
                tail = k
            m = pq.read_metadata(io.BytesIO(b"PAR1" + t[-k:]))
            j = next(j for j in range(m.num_columns) if m.schema.column(j).path == "source_id")
            q = [m.row_group(g).column(j).statistics for g in range(m.num_row_groups)]
            self.ends[n] = min(x.min for x in q), max(x.max for x in q)
        return self.ends[n]

    def find(self, s):
        k, digits = int(s) >> 35, []
        for _ in range(12):
            digits.append(str(k & 3))
            k >>= 2
        region = "0123456789AB"[k] + "".join(digits[::-1])
        for n in range(len(region), 1, -1):
            f = self.by.get(region[:n])
            if f:
                lo, hi = 0, len(f) - 1
                while lo < hi:
                    mid = (lo + hi) // 2
                    lo, hi = (mid + 1, hi) if self.span(f[mid])[1] < s else (lo, mid)
                return f[lo]
        return None

    def rows(self, ids, columns, reduce):
        with ThreadPoolExecutor(32) as p:
            jobs = defaultdict(list)
            for s, n in zip(ids, p.map(self.find, ids), strict=True):
                if n:
                    jobs[n].append(s)

            def one(job):
                name, some = job
                for i in range(5):
                    t = "t" + uuid.uuid4().hex
                    try:
                        self.c.register_parquet(t, HOST + DR4 + self.name + name)
                        r = self.c.sql(f"select {','.join(columns)} from {t} where " + " or ".join(f"source_id={s}" for s in some)).to_arrow_table()
                        self.c.deregister_table(t)
                        return reduce(r)
                    except Exception as e:  # the server drops connections now and then
                        err = e
                        time.sleep(3 * (i + 1))
                raise err

            return pd.concat([d for d in p.map(one, sorted(jobs.items())) if d is not None], ignore_index=True)


def visits(table):
    """One along-scan position per visit"""
    rows = [r for r in table.to_pylist() if not (r["multipeak"] or r["blended"])]
    if not rows:
        return None
    g = {}
    for k in ARRAYS:
        g[k] = np.full((len(rows), 10), np.nan)
        for i, r in enumerate(rows):
            v = [np.nan if x is None else float(x - BASE) if k == "obs_time_tcb" else float(x) for x in r[k] or []][:10]
            g[k][i, : len(v)] = v
    y, e, cf = g["centroid_pos_al"], g["centroid_pos_error_al"], g["colour_factor_al"]
    ok = (g["used_by_agis_al"] > 0.5) & np.isfinite(y) & np.isfinite(e) & np.isfinite(cf) & (np.nan_to_num(g["gates"]) == 0)
    ok &= (np.nan_to_num(g["ccd_proc_flags"]).astype(np.int64) & 0x50) == 0
    ok[:, 0] = False  # the sky mapper
    med = np.array([np.median(a[o]) if o.any() else np.nan for a, o in zip(y, ok, strict=True)])
    ok &= (ok.sum(1) >= 4)[:, None] & (np.abs(y - med[:, None]) < 5 * np.hypot(e, 0.05))
    w = np.where(ok, 1 / np.where(ok, e, 1) ** 2, 0.0)
    total = np.maximum(w.sum(1), 1e-9)
    mean = lambda x: (w * np.where(ok, x, 0)).sum(1) / total  # noqa: E731
    off = lambda x: np.where(ok, x - mean(x)[:, None], 0)  # noqa: E731
    a = np.radians(g["scan_pos_angle"])
    d = pd.DataFrame({k: [r[k] for r in rows] for k in ("source_id", "transit_id", "parallax_factor_al", "nu_eff_used_in_astrometry")})
    bary = np.array([r["obs_time_bary_corr"] or 0.0 for r in rows])
    d = d.assign(t=2010 + (mean(g["obs_time_tcb"]) + BASE + bary) / YEAR, theta=np.arctan2(mean(np.sin(a)), mean(np.cos(a))), y=mean(y), sig=total**-0.5, cf=mean(cf))
    d["cc"], d["cy"] = (w * off(cf) ** 2).sum(1), (w * off(cf) * off(y)).sum(1)  # within the visit, for extra_checks.py
    d["fov"] = 1 + ((d.transit_id.to_numpy("int64") >> 15) & 3)
    return d[ok.sum(1) >= 4].dropna()


def fetch(kind, n=None):
    OUT.mkdir(exist_ok=True)
    ids = pd.read_csv(HERE / f"stars_{kind}.csv").source_id.tolist()
    ids = ids[:: max(1, len(ids) // n)][:n] if n else ids
    d = Table(SKY).rows(ids, SINGLE + ARRAYS, visits)
    d.to_parquet(OUT / f"{kind}_sky.parquet", index=False)
    print(d.source_id.nunique(), "of", len(ids), "stars,", len(d), "visits")
    if kind != "constant":
        q = Table(LIGHT).rows(ids, ("source_id", "transit_id", "g_mag", "bp_mag", "rp_mag"), lambda r: r.to_pandas())
        q.to_parquet(OUT / f"{kind}_light.parquet", index=False)
        print(q.source_id.nunique(), "stars with light,", len(q), "visits")


# ---------------------------------------------------------------- fitting


def nu_eff(c):
    """Lindegren et al. (2021), A&A 649, A2"""
    return 1.76 - 1.61 / np.pi * np.arctan(0.531 * c)


def colour_curve(g, c):
    """BP-RP as a robust quadratic of G"""
    ok = np.isfinite(g) & np.isfinite(c)
    if ok.sum() < 15:
        return None
    g0 = np.median(g[ok])
    x = g[ok] - g0
    a, w = np.column_stack([np.ones_like(x), x, x * x]), np.ones(ok.sum())
    for _ in range(20):
        k = np.linalg.lstsq(a * w[:, None] ** 0.5, c[ok] * w**0.5, rcond=None)[0]
        r = c[ok] - a @ k
        w = 1 / np.maximum(1, np.abs(r) / (1.5 * (1.4826 * np.median(np.abs(r - np.median(r))) + 1e-4)))
    return g0, k, g[ok].min(), g[ok].max()


def spread(v, d):
    """-v x [field, time block]"""
    u = np.zeros((len(d), 2 * NB))
    b = np.clip(((d.t.to_numpy() - E0) / (E1 - E0) * NB).astype(int), 0, NB - 1)
    u[np.arange(len(d)), (d.fov.to_numpy() - 1) * NB + b] = -v
    return u


def clean(own, rest, sig, test, prior=0.0):
    """Take the star's own columns out of `rest` (last column: positions). The scatter per visit makes chi-square equal to its degrees of
    freedom in a fit of `test` (own terms, plus a free size of the column for constant stars) to the last column plus test[1]."""
    a, extra = test
    keep, more = np.ones(len(rest), bool), 0.05
    basis = lambda m: (lambda u, s: u[:, s > 1e-7 * s[0]])(*np.linalg.svd(m / np.maximum(np.linalg.norm(m, axis=0), 1e-12), full_matrices=False)[:2])  # noqa: E731
    for _ in range(12):
        for _ in range(12):
            w = 1 / np.hypot(sig[keep], more)
            u, z = basis(a[keep] * w[:, None]), (rest[keep, -1] + extra[keep]) * w
            z = z - u @ (u.T @ z)
            dof = keep.sum() - u.shape[1]
            if dof < 8:
                return None
            new = np.sqrt(max(((sig[keep] ** 2 + more**2) * (z @ z) / dof).mean() - (sig[keep] ** 2).mean(), 1e-6))
            if abs(new - more) < 1e-4:
                break
            more = new
        bad = np.abs(z) > 5
        if not bad.any():
            break
        keep[np.flatnonzero(keep)[bad]] = False
    n, z = own[keep] * w[:, None], rest[keep] * w[:, None]
    if prior:
        row = np.zeros((1, own.shape[1]))
        row[0, 5] = 1 / prior
        n, z = np.vstack([n, row]), np.vstack([z, np.zeros((1, z.shape[1]))])
    u = basis(n)
    z = z - u @ (u.T @ z)
    return z.T @ z


def star(d, light=None, dnu=None, kind="rrl"):
    """Products of [colour (40), brightness (40), the column's own shift, positions] of one star; for stars that vary also the mean nu_eff and its change per mag"""
    if light is not None:
        m = light.set_index("transit_id")
        q = colour_curve(m.g_mag.to_numpy(float), (m.bp_mag - m.rp_mag).to_numpy(float))
        if q is None:
            return None
        g0, k, lo, hi = q
        g = m.g_mag.reindex(d.transit_id).to_numpy(float)
        ok = np.isfinite(g) & (g > lo - 0.05) & (g < hi + 0.05)
        d, g = d[ok], g[ok]
    if len(d) < 30 or d.nu_eff_used_in_astrometry.std() > 1e-5:
        return None
    s, c, t, f, cf = np.sin(d.theta.to_numpy()), np.cos(d.theta.to_numpy()), d.t.to_numpy() - 2017.5, d.fov.to_numpy(), d.cf.to_numpy()
    own = [s, c, d.parallax_factor_al.to_numpy(), t * s, t * c, cf, f == 1, f == 2]
    if light is None:
        rest = np.column_stack([spread(np.full(len(d), dnu), d), spread(np.zeros(len(d)), d), -cf * dnu, d.y])
        own = np.column_stack(own).astype(float)
        return clean(own, rest, d.sig.to_numpy(), (np.column_stack([own, -cf * dnu * (f == 1)]), cf * dnu), PRIOR)
    x = g - g0
    nu, dg, u = nu_eff(k[0] + k[1] * x + k[2] * x * x), g - g.mean(), 10 ** (0.4 * x)
    dn, u = nu - nu.mean(), u - u.mean()
    v = dn if kind == "rrl" else dg
    own = np.column_stack([*own, u * s, u * c, v * (f == 1), v * (f == 2)]).astype(float)
    q = clean(own, np.column_stack([spread(dn, d), spread(dg, d), -cf * dn, d.y]), d.sig.to_numpy(), (own, np.zeros(len(d))))
    return None if q is None else (q, nu.mean(), np.polyfit(dg, dn, 1)[0])


def solve(q, part, column=0.0):
    """All stars together: coefficients of the shared columns `part`, their covariance from the scatter between stars, and the column through the same fit"""
    f, b, p = q[:, part, part], q[:, part, -1] - column * q[:, part, -2], q[:, part, -2]
    h = f.sum(0)
    a = np.linalg.pinv(h, rcond=1e-9, hermitian=True)
    k = a @ b.sum(0)
    s = b - f @ k
    return k, a @ (s.T @ s) @ a, a @ p.sum(0), np.diag(h)


def curves(k, cov, c, w, fields=(0, 1)):
    """Each field's curve, its covariance and the column's curve, relative to their mean with weights w"""
    for j in fields:
        i, u = slice(j * NB, (j + 1) * NB), w[j * NB : (j + 1) * NB]
        m = np.eye(NB) - np.outer(np.ones(NB), u / u.sum())
        yield m @ k[i], m @ cov[i, i] @ m.T, m @ c[i]


def load(kind):
    sky = pd.read_parquet(OUT / f"{kind}_sky.parquet")
    if kind == "constant":
        s = pd.read_csv(HERE / "stars_constant.csv").set_index("source_id")
        r = [(s.group[i], star(d, dnu=s.dnu[i])) for i, d in sky.groupby("source_id")]
        return {g: np.array([q for h, q in r if h == g and q is not None]) for g in s.group.unique()}
    light = dict(list(pd.read_parquet(OUT / f"{kind}_light.parquet").dropna(subset=["g_mag"]).drop_duplicates("transit_id").groupby("source_id")))
    r = [q for i, d in sky.groupby("source_id") if i in light and (q := star(d, light[i], kind=kind)) is not None]
    return (np.array(x) for x in zip(*r, strict=True))


def multiples(r, b):
    """Best multiple of the column in each field for the RR Lyrae stars r, with the brightness term b of the contact binaries taken out"""
    q = r[:, : 2 * NB, : 2 * NB]
    y = r[:, : 2 * NB, -1] - r[:, : 2 * NB, 2 * NB : 4 * NB] @ b
    h = q.sum(0)
    a = np.linalg.pinv(h, rcond=1e-9, hermitian=True)
    k = a @ y.sum(0)
    s = y - q @ k
    out = []
    for m, v, c in curves(k, a @ (s.T @ s) @ a, a @ r[:, : 2 * NB, -2].sum(0), np.diag(h)):
        w = np.linalg.pinv(v, rcond=1e-8, hermitian=True)
        out.append(c @ w @ m / (c @ w @ c))
    return out


def fit():
    old = json.loads((HERE / "curves.json").read_text())
    out = {k: v for k, v in old["curves"].items() if k.startswith("entry")}  # from the entry's own results file
    near = lambda x: np.round(x, 7).tolist()  # noqa: E731
    colour, light = slice(0, 2 * NB), slice(2 * NB, 4 * NB)
    r, nu, slope = load("rrl")
    e, *_ = load("contact")
    k, cov, _, w = solve(np.concatenate([r, e]), slice(0, 4 * NB), 1.0)
    alone = solve(r, colour)
    c = alone[2]
    for j, ((d, v, x), (d0, v0, _)) in enumerate(zip(curves(k, cov, c, w), curves(*alone), strict=True), 1):
        out[f"rrl_new_{j}"] = dict(n=len(r), measured=near(d + x), column=near(x), cov=near(v))
        out[f"rrl_new_colour_only_{j}"] = dict(n=len(r), measured=near(d0), column=near(x), cov=near(v0))
    for j, (d, v, _) in enumerate(curves(k[light], cov[light, light], 0 * k[light], np.ones(2 * NB)), 1):
        out[f"brightness_{j}"] = dict(n=len(e), measured=near(d), cov=near(v))
    for g, q in load("constant").items():
        if len(q):
            kind, hue = g.split("_")
            for j, (d, v, x) in enumerate(curves(*solve(q, colour)), 1):
                out[f"constant_{hue}_{kind}_{j}"] = dict(n=len(q), measured=near(d), cov=near(v)) | (dict(column=near(x)) if kind == "wrong" else {})
    b = solve(e, light, 1.0)[0]
    b = np.concatenate([d for d, _, _ in curves(b, np.zeros((2 * NB, 2 * NB)), b, np.ones(2 * NB))])
    rng, table = np.random.default_rng(0), []
    for lo, hi in zip(HUES[:-1], HUES[1:], strict=True):
        i = np.flatnonzero((nu > lo) & (nu < hi))
        if len(i) > 50:
            m, s = multiples(r[i], b), np.std([multiples(r[rng.choice(i, len(i))], b) for _ in range(20)], axis=0)
            table.append([len(i), *np.round([np.median(nu[i]), m[0], s[0], m[1], s[1]], 3).tolist()])
    new = {k: old[k] for k in ("time_block_edges_jyear", "unit")} | dict(slope=float(np.median(slope)), by_colour=table, curves=out)
    (OUT / "curves.json").write_text(json.dumps(new, separators=(",", ":")))
    print("wrote", OUT / "curves.json")


if __name__ == "__main__":
    if sys.argv[1:2] == ["fetch"]:
        fetch(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else None)
    else:
        fit()
