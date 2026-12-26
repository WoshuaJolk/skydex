"""(888) Parysatis from TESS, 2024-12-22. Run geometry_inputs.py first."""

import csv
from functools import lru_cache
import numpy as np
import spiceypy as spice
from astropy.time import Time
from numpy.linalg import norm
from scipy.interpolate import CubicHermiteSpline, CubicSpline
from scipy.optimize import minimize_scalar
from scipy.spatial import ConvexHull
from scipy.spatial.transform import Rotation
from geometry_inputs import ROOT, SC, SRC

UTC = Time("2024-12-22T18:41:00", scale="utc")
ET = float((UTC.tdb.jd1 - 2451545.0 + UTC.tdb.jd2) * 86400.0)
MAS = np.pi / 648000000
AU, C, YEAR = 149597870.7, 299792.458, 31557600.0
D = 44.75


def rows(file):
    txt = (ROOT / (file + ".txt")).read_text().split("$$SOE")[1].split("$$EOE")[0]
    r = [line.split(",") for line in txt.strip().splitlines()]
    assert len(r) == 41 and "18:41" in r[21][1 if file != "angles" else 0]
    return r


times = 60 * (np.arange(41) - 21)
angles = rows("angles")
ra, dec = np.deg2rad(np.array([r[3:5] for r in angles], float)).T
ranges = AU * np.array([r[7] for r in angles], float)
observer = CubicSpline(
    times,
    ranges[:, None] * np.column_stack([np.cos(ra) * np.cos(dec), np.sin(ra) * np.cos(dec), np.sin(dec)]),
)


@lru_cache(None)
def vec(key):
    state = np.array([r[2:8] for r in rows(key)], float)
    t0 = Time("2024-12-22T18:41:00", scale="tdb")
    return CubicHermiteSpline(times + (t0 - UTC.tdb).sec, state[:, :3], state[:, 3:], extrapolate=False)


def gaia(rel):
    with (ROOT / f"gaia{rel}.csv").open() as stream:
        return next(s for s in csv.DictReader(stream) if int(s["source_id"]) == SRC)


def astro(s, t, x, bias):
    a, d = np.deg2rad([float(s["ra"]), float(s["dec"])])
    u = np.array([np.cos(a) * np.cos(d), np.sin(a) * np.cos(d), np.sin(d)])
    e = np.array([-np.sin(a), np.cos(a), 0.0])
    plane = np.array([e, np.cross(u, e)])
    yr = UTC.tcb.jyear + t / YEAR - float(s["ref_epoch"])
    pm = MAS * np.array([float(s["pmra"]), float(s["pmdec"])]) @ plane
    px = (float(s["parallax"]) - bias) * MAS / AU
    rv = float(s["radial_velocity"])
    ray = u + yr * (pm + u * px * rv / (1 + rv / C) * YEAR) - x * px
    return ray / norm(ray), plane, yr


def geometry(s, t, method, bias=0):
    earth = vec("earth")(t)
    x = earth + vec("te_rel")(t)
    if method.startswith("MAST"):
        x = earth + spice.spkgeo(-95, ET + t, "J2000", 399)[0][:3]
    if method == "mixed":
        x = vec("tess")(t)
    if method == "geocenter":
        x = earth
    u, plane, yr = astro(s, t, x, bias)
    if method == "OBSERVER":
        r = observer(t)
    elif method == "LT":
        r = vec("testess")(t)
    else:
        lag = 640.0
        for _ in range(5):
            r = vec("parysatis")(t - lag) - x
            lag = norm(r) / C
    delta = r - u * (r @ u)
    if method == "MAST+GR":
        # First-order difference between an infinitely distant star and finite body.
        a = x - vec("sun")(t)
        z = a @ u
        length = norm(r)
        delta -= (
            (2 * 132712440041.94 / C**2)
            * (a - z * u)
            * (2 * length)
            / ((norm(a) + z) * (norm(a) + length + norm(a + length * u)))
        )
    return plane @ delta, norm(r), plane, yr, x


def covariance(s, dist, plane, yr, x):
    keys = "ra dec parallax pmra pmdec".split()
    sig = np.array([s[k + "_error"] for k in keys], float)
    cor = np.eye(5)
    for i in range(5):
        for j in range(i):
            cor[i, j] = cor[j, i] = float(s[keys[j] + "_" + keys[i] + "_corr"])
    jac = np.column_stack([np.eye(2), -plane @ x / AU, yr * np.eye(2)]) * sig
    stellar = jac @ cor @ jac.T * (dist * MAS) ** 2
    A, B, theta = map(float, angles[21][11:14])
    rot = Rotation.from_euler("z", theta, degrees=True).as_matrix()[:2, :2]
    orbit = rot @ np.diag((np.array([A, B]) * 1000 * dist * MAS / 3) ** 2) @ rot.T
    return stellar, orbit


@lru_cache(None)
def model(k):
    with (ROOT / f"{k}_shape.txt").open() as f:
        nv = int(f.readline().split()[0])
        points = np.array([f.readline().split() for _ in range(nv)], float)
        faces = np.array([line.split() for line in f if line.strip()], int) - 1
    tri = points[faces]
    vol = np.abs(np.linalg.det(tri)) / 6
    centroid = np.average(tri.sum(axis=1) / 4, axis=0, weights=vol)
    scale = D / 2 * (4 * np.pi / (3 * vol.sum())) ** (1 / 3)
    with (ROOT / f"{k}_spin.txt").open() as f:
        lam, beta, period = map(float, f.readline().split())
        epoch, phi0 = map(float, f.readline().split())
    pole = Rotation.from_euler("XZY", [23.439291111, lam, 90 - beta], degrees=True).as_matrix()
    return (points - centroid) * scale, pole, period, epoch, phi0


def silhouette(k, plane, phi, area):
    vertices, pole, *_ = model(k)
    spin = Rotation.from_euler("z", phi, degrees=True).as_matrix()
    h = ConvexHull(vertices @ (plane @ pole @ spin).T)
    eq = h.equations.copy()
    if area:
        eq[:, 2] *= D / 2 * np.sqrt(np.pi / h.volume)
    return eq


def contacts(eq, b, v, scale=1.0):
    # Relative star in the projected silhouette at dt is -b - v*dt.
    lhs = -eq[:, :2] @ v
    dt = (np.asarray(b) @ eq[:, :2].T - eq[:, 2] * np.asarray(scale)[..., None]) / lhs
    return dt[..., lhs < 0].max(axis=-1), dt[..., lhs > 0].min(axis=-1)


def solve(method, rel, bias=False):
    s = gaia(rel)
    corr = float(s["tentative_parallax_bias"]) if bias else 0.0

    def G(t):
        return geometry(s, t, method, corr)

    t = minimize_scalar(lambda t: norm(G(t)[0]) ** 2, bounds=(-40, 85), method="bounded").x
    b, dist, plane, yr, x = G(t)
    v = G(t + 0.5)[0] - G(t - 0.5)[0]
    speed = norm(v)
    tangent = v / speed
    normal = np.array([tangent[1], -tangent[0]])
    star, orbit = covariance(s, dist, plane, yr, x)
    cov = star + orbit
    print(method, rel, "t", round(t, 5), "b", round(norm(b), 5), "v", v.round(6))
    if method == "MAST+GR" and not bias:
        print("Same-instant Earth offset km", norm(geometry(s, t, "geocenter")[0]))
        with (ROOT / "ap_xp.csv").open() as stream:
            xp = next(x for x in csv.DictReader(stream) if int(x["source_id"]) == SRC)
        diameter_mas = (
            2 * 695700 * float(xp["radius_gspphot"]) / AU * 1000 / float(xp["distance_gspphot"])
        )
        print("Stellar diameter mas, km", diameter_mas, diameter_mas * MAS * dist)
        print("Fresnel length km at 800 nm", np.sqrt(8e-10 * dist / 2))
    header = dict(
        method=method,
        DR=rel,
        px_correction_mas=-corr,
        utc_seconds_after_184100=t,
        b_km=norm(b),
        east_km=b[0],
        north_km=b[1],
        east_kms=v[0],
        north_kms=v[1],
        speed_kms=speed,
        lag_s=dist / C,
        sigma_t_s=np.sqrt(tangent @ cov @ tangent) / speed,
        sigma_b_km=np.sqrt(normal @ cov @ normal),
        gaia_sigma_b_km=np.sqrt(normal @ star @ normal),
        gaia_sigma_t_s=np.sqrt(tangent @ star @ tangent) / speed,
    )
    dt = np.sqrt((D / 2) ** 2 - norm(b) ** 2) / speed if norm(b) < D / 2 else np.nan
    rng = np.random.default_rng(888)
    samples = b + rng.multivariate_normal([0.0, 0.0], cov, 20000)
    scale = rng.normal(1, 0.37 / D, len(samples))
    sphere = 2 * np.sqrt(np.maximum(0, (D * scale / 2) ** 2 - (samples @ normal) ** 2))

    def row(shape, lo, hi, chords, phi="", bounds=("", "")):
        return dict(
            **header,
            model=shape,
            phi_deg=phi,
            ingress_s=t + lo,
            egress_s=t + hi,
            duration_s=hi - lo,
            chord_km=(hi - lo) * speed,
            **dict(zip(("q16_km", "q50_km", "q84_km"), np.quantile(chords, [0.16, 0.5, 0.84]))),
            phase_min_km=bounds[0],
            phase_max_km=bounds[1],
        )

    if method == "MAST+GR" and not bias:
        mid = t - (samples @ tangent) / speed
        draws = {"sphere": np.stack([mid - sphere / (2 * speed), mid + sphere / (2 * speed)], axis=1)}
    yield row("sphere", -dt, dt, sphere)
    if method not in ("MAST+GR", "OBSERVER") or rel != 4 or bias:
        return
    jd = 2451545.0 + (ET + t - dist / C) / 86400.0
    for k in [5820, 5821]:
        _, _, period, epoch, phi0 = model(k)
        phi = (phi0 + (jd - epoch) * 8640 / period) % 360
        for area in [False, True]:
            eq = silhouette(k, plane, phi, area)
            lo, hi = contacts(eq, b, v)
            ingress, egress = contacts(eq, samples, v, scale)
            if method == "MAST+GR":
                label = str(k) + ("_area" if area else "_volume")
                draws[label] = t + np.stack([ingress, egress], axis=1)
            lengths = []
            for p in np.arange(0, 360, 0.25):
                a, z = contacts(silhouette(k, plane, p, area), b, v)
                lengths.append(speed * (z - a))
            yield row(
                str(k) + ("_area" if area else "_volume"),
                lo,
                hi,
                speed * np.maximum(egress - ingress, 0),
                phi,
                (min(lengths), max(lengths)),
            )

    if method == "MAST+GR":
        np.savez("geometry_contacts.npz", **draws)


if __name__ == "__main__":
    spice.furnsh(str(ROOT / SC))
    out = []
    for rel in (3, 4):
        out.extend(solve("OBSERVER", rel))
    for key in ("LT", "mixed", "te_rel", "MAST", "MAST+GR"):
        out.extend(solve(key, 4))
    out.extend(solve("MAST+GR", 4, True))
    with open("geometry.csv", "w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(out[0]), lineterminator="\n")
        writer.writeheader()
        for row in out:
            writer.writerow(
                {
                    k: round(float(v), 6) if isinstance(v, (float, np.floating)) else v
                    for k, v in row.items()
                }
            )
    spice.unload(str(ROOT / SC))
