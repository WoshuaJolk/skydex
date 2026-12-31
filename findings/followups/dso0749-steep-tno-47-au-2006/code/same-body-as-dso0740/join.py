"""Do two position files (ADES, .psv) hold the same body? Fits one orbit to every single exposure.

python3 join.py FILE1.psv FILE2.psv [YEAR]
needs numpy, astropy, jplephem and naif-de440 (all from PyPI)

1. The orbit of FILE1 alone, carried to the exposures of FILE2.
2. One orbit for both files.
3. With YEAR: the exposures of that year left out, and the orbit of the rest carried to them.

Pulls: the Sun and eight planets (the Earth and the Moon as one), places from JPL's DE440.
Errors: rmsRA and rmsDec of the files, each exposure on its own."""
import glob, os, sys
import numpy as np, naif_de440
from astropy.coordinates import EarthLocation
from astropy.time import Time
from astropy.utils import iers
from jplephem.spk import SPK
iers.conf.auto_download = False  # the table that comes with astropy is enough
K = SPK.open(glob.glob(os.path.dirname(naif_de440.__file__) + "/**/*.bsp", recursive=True)[0])
AU, C, J, SEC = 149597870.7, 173.1446327, 2451545.0, np.radians(1 / 3600)
G = 0.01720209895**2
BODY = {10: 1., 1: 1 / 6023600., 2: 1 / 408523.72, 3: 1 / 328900.56, 4: 1 / 3098703.6, 5: 1 / 1047.3486, 6: 1 / 3497.898, 7: 1 / 22902.98, 8: 1 / 19412.24}
SITE = {"568": (-155.4689, 19.8253, 4204), "W84": (-70.8063, -30.1690, 2215)}
H = 10.0  # days a step

def read(f):
    rows, head = [], None
    for l in open(f, encoding="utf-8"):
        c = l.rstrip("\n").split("|")
        if l[0] in "#!" or len(c) < 5: continue
        if "obsTime" in c: head = c; continue
        r = dict(zip(head, c)); t = Time(r["obsTime"].rstrip("Z"), scale="utc")
        p, _ = EarthLocation.from_geodetic(*SITE[r["stn"]]).get_gcrs_posvel(t); jd = float(t.tdb.jd)
        o = (K[0, 3].compute(jd) + K[3, 399].compute(jd) + p.xyz.to_value("km")) / AU
        rows.append((jd - J, float(r["ra"]), float(r["dec"]), float(r["rmsRA"]), float(r["rmsDec"]), *o))
    return np.array(rows)

PLACES = {}
def pull(x, t):
    if t not in PLACES: PLACES[t] = [(m, np.array(K[0, n].compute(t + J)) / AU) for n, m in BODY.items()]
    return sum(G * m * (p - x) / np.sum((p - x)**2, -1, keepdims=True)**1.5 for m, p in PLACES[t])

def track(S, t0, n):
    """states S [k, 6] at t0, n steps of H days (n may be negative): [|n|+1, k, 6]"""
    out, x, v, h, t = [S], S[:, :3], S[:, 3:], H * np.sign(n), t0
    for _ in range(abs(n)):
        a = pull(x, t); b = pull(x + h / 2 * v, t + h / 2); c = pull(x + h / 2 * v + h * h / 4 * a, t + h / 2); d = pull(x + h * v + h * h / 2 * b, t + h)
        x, v, t = x + h * v + h * h / 6 * (a + b + c), v + h / 6 * (a + 2 * b + 2 * c + d), t + h
        out.append(np.concatenate([x, v], -1))
    return np.array(out)

def places(S, t0, D):
    """where the orbits S are seen at the exposures D, as misses east and north in arcseconds: [k, 2 M]"""
    lo, hi = int(np.floor((D[:, 0].min() - t0 - 1) / H)), int(np.ceil((D[:, 0].max() - t0) / H)) + 1
    lo, hi = min(lo, 0), max(hi, 0); T = np.concatenate([track(S, t0, lo)[::-1], track(S, t0, hi)[1:]]) if lo else track(S, t0, hi)
    ra, de = np.radians(D[:, 1]), np.radians(D[:, 2]); u = np.stack([np.cos(de) * np.cos(ra), np.cos(de) * np.sin(ra), np.sin(de)], -1)
    E = np.stack([-np.sin(ra), np.cos(ra), 0 * ra], -1); N = np.cross(u, E); out = []
    for k in range(len(S)):
        far = np.full(len(D), 45.)
        for _ in range(3):
            q = (D[:, 0] - far / C - t0) / H - lo; i = q.astype(int); s = (q - i)[:, None]; a, b = T[i, k], T[i + 1, k]
            y = (1 + 2 * s) * (1 - s)**2 * a[:, :3] + s * (1 - s)**2 * H * a[:, 3:] + s * s * (3 - 2 * s) * b[:, :3] + s * s * (s - 1) * H * b[:, 3:] - D[:, 5:8]
            far = np.linalg.norm(y, axis=-1)
        y /= far[:, None]; out.append(np.concatenate([np.sum(y * E, -1), np.sum(y * N, -1)]) / SEC)
    return np.array(out)

def fit(D, S, t0, rounds=30):
    w = np.concatenate([1 / D[:, 3], 1 / D[:, 4]]); h = np.array([1e-4] * 3 + [1e-7] * 3); lam = 1e-3; old = None
    for _ in range(rounds):
        P = places(np.vstack([S, S + np.diag(h)]), t0, D) * w; r = P[0]; M = ((P[1:] - r) / h[:, None]).T; g = np.linalg.norm(M, axis=0); M = M / g
        cov = np.linalg.inv(M.T @ M + 1e-13 * np.eye(6)) / np.outer(g, g)
        while True:
            d = -np.linalg.solve(M.T @ M + lam * np.eye(6), M.T @ r) / g; c = np.sum((places((S + d)[None], t0, D)[0] * w)**2)
            if c <= r @ r + 1e-9 or lam > 1e6: break
            lam *= 10
        S = S + d; lam /= 30
        if old is not None and abs(old - c) < 1e-5: break
        old = c
    return S, c, cov

def elements(S):
    """around the center of mass of the solar system"""
    x, v, G = S[:3], S[3:], 0.01720209895**2 * 1.0013418
    r = np.linalg.norm(x); a = 1 / (2 / r - v @ v / G); h = np.cross(x, v); e = np.linalg.norm(np.cross(v, h) / G - x / r); s, c = np.sin(np.radians(23.4392911)), np.cos(np.radians(23.4392911))
    return np.array([a, e, np.degrees(np.arccos((-s * h[1] + c * h[2]) / np.linalg.norm(h)))])

def errors(S, cov):
    d = np.diag([1e-5] * 3 + [1e-8] * 3); M = np.array([(elements(S + d[k]) - elements(S - d[k])) / (2 * d[k, k]) for k in range(6)]).T; return np.sqrt(np.diag(M @ cov @ M.T))

def tell(what, D, S, c, cov):
    m = places(S[None], T0, D)[0]; e, q = elements(S), errors(S, cov)
    print(f"{what}: {len(D)} exposures, {(D[:, 0].max() - D[:, 0].min()) / 365.25:.1f} years; chi-square {c:.1f} for {2 * len(D) - 6} free; typical miss {np.sqrt(np.mean(m**2)):.3f} arcsec")
    print(f"   a {e[0]:.3f} +- {q[0]:.3f} au, e {e[1]:.5f} +- {q[1]:.5f}, i {e[2]:.4f} +- {q[2]:.4f} deg (around the center of mass, epoch JD {T0 + J:.1f})")

def carry(where, S, cov, B):
    """where the orbit S puts the body at the exposures B, which it doesn't know"""
    m = places(S[None], T0, B)[0]; h = np.array([1e-4] * 3 + [1e-7] * 3); M = ((places(S + np.diag(h), T0, B) - m) / h[:, None]).T; n = len(B); j = n // 2; Q = M[[j, j + n]] @ cov @ M[[j, j + n]].T; ax = np.sqrt(np.linalg.eigvalsh(Q))
    print(f"   carried to {where}: the body stands {-m[:n].mean():+.2f} east, {-m[n:].mean():+.2f} north of the calculated place (arcsec, mean of {n}); that place is good to {ax[1]:.2f} along the orbit and {ax[0]:.2f} across")

A, B = read(sys.argv[1]), read(sys.argv[2]); T0 = round(float(A[0, 0]) / H) * H
k = 0; ra, de = np.radians(A[k, 1]), np.radians(A[k, 2]); u = np.array([np.cos(de) * np.cos(ra), np.cos(de) * np.sin(ra), np.sin(de)]); best = None
near = A[A[:, 0] < A[0, 0] + 100]
for d in (30, 38, 44, 48, 55, 70):  # start: circular speed at a few distances
    x = A[k, 5:8] + d * u; pole = np.cross(x, [0, -np.sin(np.radians(23.44)), np.cos(np.radians(23.44))]); v = -pole / np.linalg.norm(pole) * np.sqrt(G / np.linalg.norm(x))
    S, c, cov = fit(near, np.concatenate([x, v]), T0)
    if best is None or c < best[1]: best = (S, c)
S, c, cov = fit(A, best[0], T0); tell("first file alone", A, S, c, cov)
carry("the second file", S, cov, B)
D = np.vstack([A, B]); S, c, cov = fit(D, S, T0); tell("both files", D, S, c, cov); m = places(S[None], T0, D)[0]
for f, a, b in ((sys.argv[1], 0, len(A)), (sys.argv[2], len(A), len(D))): print(f"   misses in {os.path.basename(f)}: {np.sqrt(np.mean(np.r_[m[a:b], m[a + len(D):b + len(D)]]**2)):.3f} arcsec, largest {np.max(np.hypot(m[a:b], m[a + len(D):b + len(D)])):.2f}")
if len(sys.argv) > 3:
    year = lambda D: np.floor(2000 + D[:, 0] / 365.25) == int(sys.argv[3])
    for what, X in (("first file", A), ("both files", D)):
        S1, c, cov = fit(X[~year(X)], S, T0); tell(f"{what} without {sys.argv[3]}", X[~year(X)], S1, c, cov); carry(sys.argv[3], S1, cov, D[year(D)])
