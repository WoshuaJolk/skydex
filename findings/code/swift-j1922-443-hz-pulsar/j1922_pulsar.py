#!/usr/bin/env python3
"""443.06 Hz pulsations and a 2.71 h orbit in the neutron-star X-ray binary Swift J1922.7-1716.

Reads public data only, from the HEASARC copy on AWS (bucket nasa-heasarc). No HEASoft needed.

    python j1922_pulsar.py nicer    2024 outburst: orbit search, phase-connected fit, tests
    python j1922_pulsar.py rxte     21 Oct 2005 (needs the result file of the first step)
    python j1922_pulsar.py all

Needs numpy, scipy, astropy, jplephem, numba, requests and skyfield-data (for the DE421 file).
Changed on 2027-01-01: particle flares of NICER are cut out (12-15 keV count rate above 2 per second), after the follow-up
"photon-audit" by Tharindu Jayasinghe, who found that the bright event of 7 April 2024 is a flare of electrons and not an X-ray burst.

Times are barycentric dynamical time (TDB). Orbit: delay(t) = A sin(2 pi (t - Tasc) / P).
"""
import gzip, io, json, os, sys, time, re
import numpy as np, requests
import xml.etree.ElementTree as ET
from concurrent.futures import ProcessPoolExecutor
from astropy.io import fits
from astropy.time import Time
from astropy.coordinates import get_body_barycentric, solar_system_ephemeris
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize
from scipy.special import gammaincc
from numba import njit, prange

BUCKET = "https://nasa-heasarc.s3.amazonaws.com/"
HEAD = {"User-Agent": "python-requests (citizen astronomy research)"}
RA, DEC = 290.65415, -17.28363          # Swift/UVOT, GCN 12522, 0.61 arcsec (90 %)
C = 299792.458                          # km/s
NICER_REF = 56658.000777592592593       # MJD (TT) of NICER mission time zero
RXTE_REF = 49353.000696574074           # MJD (TT) of RXTE mission time zero
OUT = "j1922_result.json"


# ---------------------------------------------------------------- reading
def get(key):
    for k in range(4):
        r = requests.get(BUCKET + key, headers=HEAD, timeout=600)
        if r.status_code == 200:
            return r.content
        time.sleep(3)
    raise IOError(key)


def listing(prefix):
    dirs, files, tok = [], [], None
    ns = {"a": "http://s3.amazonaws.com/doc/2006-03-01/"}
    while True:
        p = {"list-type": "2", "prefix": prefix, "delimiter": "/", "max-keys": "1000"}
        if tok:
            p["continuation-token"] = tok
        x = ET.fromstring(requests.get(BUCKET, params=p, headers=HEAD, timeout=60).content)
        dirs += [y.find("a:Prefix", ns).text for y in x.findall("a:CommonPrefixes", ns)]
        files += [y.find("a:Key", ns).text for y in x.findall("a:Contents", ns)]
        tok = x.findtext("a:NextContinuationToken", namespaces=ns)
        if not tok:
            return dirs, files


def table(raw, name):
    raw = gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw
    with fits.open(io.BytesIO(raw)) as h:
        for e in h[1:]:
            if e.name.upper().startswith(name):
                return e.header, np.array(e.data)
    raise KeyError(name)


# ---------------------------------------------------------------- barycentre
def bary(t, t_orb, xyz_km, mjdref):
    """Correction in s (Roemer of spacecraft and Earth, Einstein, Shapiro) for TT seconds t."""
    import skyfield_data
    eph = os.path.join(skyfield_data.get_skyfield_data_path(), "de421.bsp")
    a, d = np.radians([RA, DEC])
    n = np.array([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)])
    u, i = np.unique(t_orb, return_index=True)
    sat = CubicSpline(u, xyz_km[i] @ n / C)
    g = np.arange(t.min() - 20000, t.max() + 20000, 3600.0)
    day = np.floor(mjdref)
    T = Time(np.full(len(g), day), mjdref - day + g / 86400, format="mjd", scale="tt")
    with solar_system_ephemeris.set(eph):
        earth = get_body_barycentric("earth", T).xyz.to_value("km").T
        sun = get_body_barycentric("sun", T).xyz.to_value("km").T
    einstein = ((T.tdb.jd1 - T.tt.jd1) + (T.tdb.jd2 - T.tt.jd2)) * 86400
    s = earth - sun
    shapiro = 9.8509819e-6 * np.log(1 + (s @ n) / np.linalg.norm(s, axis=1))
    rest = CubicSpline(g, earth @ n / C + einstein + shapiro)
    return sat(t) + rest(t)


def without_flares(gti, t, pi, step=16.0, limit=2.0):
    """Good time without particle flares: 16 s bins with more than 2 counts per second at 12-15 keV, and their neighbours, are left out."""
    hard = t[(pi >= 1200) & (pi < 1500)]
    out, cut = [], 0.0
    for a, b in gti:
        n = max(1, int(np.ceil((b - a) / step)))
        e = np.minimum(a + step * np.arange(n + 1), b)
        c = np.diff(np.searchsorted(hard, e)) / np.maximum(np.diff(e), 1.0)
        bad = c > limit
        bad = bad | np.r_[bad[1:], False] | np.r_[False, bad[:-1]]
        cut += np.diff(e)[bad].sum()
        for i in np.flatnonzero(~bad):
            if out and abs(out[-1][1] - e[i]) < 1e-6:
                out[-1][1] = e[i + 1]
            else:
                out.append([e[i], e[i + 1]])
    return np.array(out).reshape(-1, 2), cut


def one_nicer(path):
    """All 0.2-12 keV events of one observation: time (TT s), correction, energy channel, detector."""
    obs = path.rstrip("/").split("/")[-1]
    try:
        raw = get(f"{path}xti/event_cl/ni{obs}_0mpu7_cl.evt.gz")
        h, ev = table(raw, "EVENTS")
        _, gti = table(raw, "GTI")
        _, o = table(get(f"{path}auxil/ni{obs}.orb.gz"), "ORBIT")
    except (IOError, KeyError) as e:
        return obs, None, repr(e)
    if len(ev) == 0:
        return obs, None, "empty"
    zero = float(h.get("TIMEZERO", 0))                                  # -1 s in NICER event files, 0 in the orbit files
    t = ev["TIME"].astype(float) + zero
    k = np.argsort(t, kind="stable")
    xyz = np.stack([o["X"], o["Y"], o["Z"]], 1).astype(float) if "X" in o.dtype.names else o["POSITION"].astype(float)
    if np.median(np.linalg.norm(xyz, axis=1)) > 1e6:
        xyz = xyz / 1000
    grid = np.arange(max(np.floor(t.min()) - 1, o["TIME"].min()), min(t.max() + 2, o["TIME"].max()), 1.0)
    corr = np.interp(t[k], grid, bary(grid, o["TIME"].astype(float), xyz, NICER_REF))
    g = np.stack([gti["START"], gti["STOP"]], 1).astype(float) + zero
    pi = ev["PI"][k].astype(int)
    g, cut = without_flares(g, t[k], pi)
    return obs, dict(t=t[k], c=corr, pi=pi, det=ev["DET_ID"][k].astype(int), gti=g, cut=cut), "ok"


def pieces(E, lo, hi, tref, longest=600.0, shortest=60.0, nmin=100):
    """Cut good time into pieces of at most 600 s, take 0.01 keV channels lo..hi, cut X-ray bursts out."""
    P = []
    for obs, e in E:
        s = (e["pi"] >= lo) & (e["pi"] <= hi)
        t, x, d = e["t"][s], e["t"][s] - tref + e["c"][s], e["det"][s]
        for a, b in e["gti"]:
            n = max(1, int(np.ceil((b - a) / longest)))
            for k in range(n):
                a0, a1 = a + (b - a) * k / n, a + (b - a) * (k + 1) / n
                if a1 - a0 < shortest:
                    continue
                i, j = np.searchsorted(t, [a0, a1])
                if j - i < nmin:
                    continue
                sec = (t[i:j] - a0).astype(int)
                c = np.bincount(sec)
                m = np.median(c)
                bad = c > max(1.8 * m, m + 8 * np.sqrt(m + 2))
                keep = np.ones(j - i, bool)
                if bad.any():
                    keep = ~(np.convolve(bad, np.ones(5), "same") > 0)[sec]
                if keep.sum() >= nmin:
                    P.append(dict(obs=obs, mjd=NICER_REF + a0 / 86400, L=a1 - a0, x=x[i:j][keep], det=d[i:j][keep]))
    return P


# ---------------------------------------------------------------- statistics
@njit(parallel=True, fastmath=True)
def _amp(x, ofs, P, A, Ta, f, harm):
    n = len(ofs) - 1
    re_, im_ = np.zeros(n), np.zeros(n)
    for i in prange(n):
        r = 0.0
        m = 0.0
        for k in range(ofs[i], ofs[i + 1]):
            y = (x[k] - Ta) / P
            e = f * (x[k] - A * np.sin(2 * np.pi * (y - np.floor(y))))
            u = 2 * np.pi * harm * (e - np.floor(e))
            r += np.cos(u)
            m -= np.sin(u)
        re_[i], im_[i] = r, m
    return re_, im_


class Data:
    def __init__(self, P):
        self.x = np.concatenate([p["x"] for p in P])
        self.ofs = np.r_[0, np.cumsum([len(p["x"]) for p in P])]
        self.n = np.diff(self.ofs).astype(float)
        self.t = np.array([p["x"].mean() for p in P])

    def amp(self, P, A, Ta, f, harm=1):
        r, i = _amp(self.x, self.ofs, P, A, Ta, f, harm)
        return r + 1j * i

    def powers(self, *a, **k):
        return 2 * np.abs(self.amp(*a, **k)) ** 2 / self.n


def logp(S, m):
    return float(np.log10(max(gammaincc(m, S / 2), 1e-300)))


@njit(parallel=True, fastmath=True)
def _orbit_scan(Q, t, f0, df, per, phi, K, F):
    n, m = Q.shape
    R = np.zeros((len(per), 4))
    for a in prange(len(per)):
        best = -1e9
        x = 2 * np.pi * (t / per[a] - np.floor(t / per[a]))
        for p in phi:
            v = np.cos(x + p)
            for k in K:
                for f in F:
                    s = 0.0
                    for i in range(n):
                        j = int(np.floor((f + k * v[i] - f0) / df + 0.5))
                        if 0 <= j < m:
                            s += Q[i, j]
                    if s > best:
                        best = s
                        R[a, 0], R[a, 1], R[a, 2], R[a, 3] = s, p, k, f
    return R


def orbit_search(D, f_lo, f_hi, pmin=1500.0, pmax=50400.0):
    """Semi-coherent search over circular orbits. Returns the best (sum of excess power, period, phase, K, f)."""
    df, w = 1 / 2400.0, 0.06
    fc = 0.5 * (f_lo + f_hi)
    fr = np.arange(fc - w, fc + w, df)
    Q = np.empty((len(D.n), len(fr)))
    for i in range(len(D.n)):                                   # powers of each piece on a fine frequency grid
        x = D.x[D.ofs[i]:D.ofs[i + 1]]
        z = np.exp(-2j * np.pi * ((fc * x) % 1.0))
        b = ((x - D.t[i]) * 2).astype(int)
        b0 = b.min()
        H = np.bincount(b - b0, z.real) + 1j * np.bincount(b - b0, z.imag)
        tc = (np.arange(len(H)) + b0 + 0.5) / 2
        Q[i] = 2 * np.abs(np.exp(-2j * np.pi * (fr - fc)[:, None] * tc[None]) @ H) ** 2 / D.n[i] - 2
    t = D.t - D.t.min()
    nu = np.arange(1 / pmax, 1 / pmin, 0.12 / t.max())
    R = _orbit_scan(Q, t, fr[0], df, 1 / nu, np.arange(14) * 2 * np.pi / 14,
                    np.array([.008, .011, .014, .017, .020, .023]), np.arange(f_lo, f_hi, 1 / 1024.0))
    i = int(R[:, 0].argmax())
    return R[i, 0], 1 / nu[i], R[i, 1], R[i, 2], R[i, 3], len(nu) * 14 * 6 * len(np.arange(f_lo, f_hi, 1 / 1024.0))


def groups(t, gap):
    return np.r_[0, np.cumsum(np.diff(t) > gap)]


def refine(D, P, A, Ta, f):
    """1) sum of piece powers, 2) pieces joined over longer and longer gaps, 3) one phase for the whole outburst."""
    w = np.minimum(D.n, 60000.0)
    semi = lambda q: -(((D.powers(q[0], q[1] / 100, Ta + q[2], f + q[3] / 1e4) - 2) * w).sum()) / np.sqrt(4 * (w ** 2).sum())
    q, best = np.array([P, A * 100, 0.0, 0.0]), None
    rng = np.random.default_rng(1)
    for k in range(10):
        s = q + rng.normal(0, 1, 4) * [1.0, .15, 200.0, 2.0] * (k > 0)
        r = minimize(semi, s, method="Nelder-Mead", options=dict(maxfev=260, xatol=1e-7, fatol=1e-4,
                     initial_simplex=[s] + [s + np.eye(4)[j] * v for j, v in enumerate((1.5, .2, 250.0, 5.0))]))
        if best is None or r.fun < best.fun:
            best = r
    P, A, Ta, f = best.x[0], best.x[1] / 100, Ta + best.x[2], f + best.x[3] / 1e4
    print(f"semi-coherent: z = {-best.fun:.1f}  P = {P:.3f} s  A = {A:.5f} lt-s  f = {f:.6f} Hz")
    sc = dict(P=P, A=A, Ta=Ta, f=f, S=float(D.powers(P, A, Ta, f).sum()), m=len(D.n))

    def joined(q, gap, dfs, full=False):
        F = D.amp(q[0], q[1] / 100, Ta + q[2], f)
        g = groups(D.t, gap)
        m = g.max() + 1
        n = np.bincount(g, D.n)
        c = np.bincount(g, D.t * D.n) / n
        E = np.exp(-2j * np.pi * dfs[:, None] * (D.t - c[g])[None]) * F[None]
        S = sum(2 * np.abs(E[:, g == j].sum(1)) ** 2 / n[j] for j in range(m))
        i = int(S.argmax())
        return (S[i], dfs[i], m) if full else -S[i]

    best = None
    dfs = np.arange(-2.0e-4, 2.0e-4, 6e-7)
    for k in range(30):
        s = np.array([P, A * 100, 0.0]) + rng.normal(0, 1, 3) * [.1, .03, 25.0] * (k > 0)
        r = minimize(joined, s, args=(30000.0, dfs), method="Nelder-Mead", options=dict(maxfev=60, xatol=1e-6, fatol=.05,
                     initial_simplex=[s, s + [.12, 0, 0], s + [0, .03, 0], s + [0, 0, 20.0]]))
        if best is None or r.fun < best.fun:
            best = r
    q = best.x
    df = joined(q, 30000.0, dfs, True)[1]
    for gap in (30000.0, 9e4, 1.8e5, 3e5, 5e5):
        dfs = np.arange(df - 6e-6, df + 6e-6, 1e-7)
        r = minimize(joined, q, args=(gap, dfs), method="Nelder-Mead", options=dict(maxfev=90, xatol=1e-7, fatol=.02,
                     initial_simplex=[q, q + [.03, 0, 0], q + [0, .012, 0], q + [0, 0, 6.0]]))
        q = r.x
        S, df, m = joined(q, gap, dfs, True)
        print(f"gaps < {gap:8.0f} s joined: {m:2d} groups, sum of powers {S:.1f} (noise {2 * m})")
    c0 = float((D.t * D.n).sum() / D.n.sum())
    X = D.t - c0

    return dict(P=q[0], A=q[1] / 100, Ta=Ta + q[2], f=f + df, fdot=0.0, t0=c0), sc


def joint(D, s, free_fdot=False, starts=60, w=None, seed=0):
    """One phase for all pieces: maximum of Z2(fundamental) + Z2(second harmonic) over f, P, A, Tasc (and the spin change)."""
    X = D.t - s["t0"]
    M = design(X, s)
    w = np.ones(len(X)) if w is None else w
    F = [D.amp(s["P"], s["A"], s["Ta"], s["f"], h) * np.exp(-1j * np.pi * h * s["fdot"] * X * X) * w for h in (1, 2)]
    N = (D.n * w).sum()
    scale = np.array([2e-8, 3e-14 * free_fdot, 3e-5, 2.0, .01])           # f, fdot, A, Tasc, P
    M = M[:, 1:6] * scale

    def Z(u, each=False):
        e = np.exp(-2j * np.pi * (M @ u))
        z = [2 * abs((f * e ** h).sum()) ** 2 / N for f, h in zip(F, (1, 2))]
        return z if each else -sum(z)

    rng, best = np.random.default_rng(seed), None
    for k in range(starts):
        r = minimize(Z, rng.normal(0, 2, 5) * (k > 0), method="BFGS")
        if best is None or r.fun < best.fun - 1e-6:
            best = r
    d = best.x * scale
    o = dict(s, f=s["f"] + d[0], fdot=s["fdot"] + d[1], A=s["A"] + d[2], Ta=s["Ta"] + d[3], P=s["P"] + d[4])
    o["Z1"], o["Z2h"] = Z(best.x, True)
    return o


def bootstrap(D, s, n=300):
    """Scatter of the fit when the observing days are drawn again at random."""
    g = groups(D.t, 30000.0)
    rng = np.random.default_rng(5)
    R = []
    for i in range(n):
        c = np.bincount(rng.integers(0, g.max() + 1, g.max() + 1), minlength=g.max() + 1).astype(float)
        o = joint(D, s, starts=4, w=c[g], seed=i)
        R.append([o["f"], o["P"], o["A"], o["Ta"]])
    R = np.array(R)
    lo, hi = np.percentile(R, [16, 84], axis=0)
    return dict(zip(("f", "P", "A", "Ta"), (hi - lo) / 2))


def design(X, s, ecc=False):
    x = X + s["t0"]
    th = 2 * np.pi * (x - s["Ta"]) / s["P"]
    c = [np.ones(len(X)), X, .5 * X * X, -s["f"] * np.sin(th), s["f"] * s["A"] * 2 * np.pi / s["P"] * np.cos(th),
         s["f"] * s["A"] * 2 * np.pi * (x - s["Ta"]) / s["P"] ** 2 * np.cos(th)]
    if ecc:
        c += [-s["f"] * s["A"] / 2 * np.sin(2 * th), s["f"] * s["A"] / 2 * np.cos(2 * th)]
    return np.stack(c, 1)


def errors(D, s, ecc=False):
    """1-sigma errors from the phases of the pieces, scaled by sqrt(reduced chi2) of the day-by-day phases."""
    X = D.t - s["t0"]
    F = D.amp(s["P"], s["A"], s["Ta"], s["f"]) * np.exp(-1j * np.pi * s["fdot"] * X * X)
    F = F * np.exp(-1j * np.angle(F.sum()))
    a = abs(F.sum()) / D.n.sum()
    M = design(X, s, ecc)
    H = (M * (2 * a * a * D.n)[:, None]).T @ M * (2 * np.pi) ** 2
    d = np.sqrt(np.diag(H))
    cov = np.linalg.inv(H / np.outer(d, d)) / np.outer(d, d)
    b, k = np.zeros(M.shape[1]), 2 * a * np.abs(F)
    for _ in range(40):
        b += cov @ (M.T @ (k * np.sin(np.angle(F * np.exp(-2j * np.pi * (M @ b))))) * 2 * np.pi)
    lnL = (k * np.cos(np.angle(F * np.exp(-2j * np.pi * (M @ b))))).sum()
    g = groups(D.t, 30000.0)
    m = g.max() + 1
    Fg = np.array([F[g == j].sum() for j in range(m)])
    n = np.bincount(g, D.n)
    Pg = 2 * np.abs(Fg) ** 2 / n
    ph, sg = np.angle(Fg) / 2 / np.pi, 1 / np.sqrt(2 * n) / a / 2 / np.pi
    ok = Pg > 9
    chi2 = float(((ph[ok] / sg[ok]) ** 2).sum()), int(ok.sum()) - 6
    day = [(float(NICER_REF + (TREF + (D.t * D.n)[g == j].sum() / n[j]) / 86400), float(ph[j]), float(sg[j]), float(Pg[j])) for j in range(m)]
    return np.sqrt(np.diag(cov)), cov, 2 * a, chi2, day, b, lnL


# ---------------------------------------------------------------- the two telescopes
TREF = 0.0


def nicer():
    global TREF
    paths = [p for mon in ("02", "03", "04", "05", "06", "07") for p in listing(f"nicer/data/obs/2024_{mon}/")[0]
             if re.search(r"/(6204180|7204180)\d{3}/$", p)]
    with ProcessPoolExecutor(6) as ex:
        R = list(ex.map(one_nicer, paths))
    E = sorted([(o, e) for o, e, s in R if e], key=lambda z: z[1]["t"][0])
    print("NICER:", len(paths), "observations,", len(E), "with events; not used:", [(o, s) for o, e, s in R if not e])
    print("cut out as particle flares, s:", {o: round(e["cut"]) for o, e in E if e["cut"] > 0})
    TREF = float(np.floor(np.median(np.concatenate([e["t"] for _, e in E]))))
    PP = pieces(E, 50, 1000, TREF)
    D = Data(PP)
    print(f"{len(D.n)} pieces, {int(D.n.sum())} events 0.5-10 keV, {sum(p['L'] for p in PP):.0f} s")
    big = Data([p for p in PP if p["L"] > 80])
    b = orbit_search(big, 443.045, 443.085)
    print(f"blind orbit scan ({b[5]:.1e} trials): excess power {b[0]:.0f}, P = {b[1]:.1f} s, K = {b[3]:.3f} Hz, f = {b[4]:.4f} Hz")
    P, A = b[1], b[3] * b[1] / 2 / np.pi / b[4]                          # K cos(w t + p) = -A w f cos(w (t - Ta))
    Ta = big.t.min() - (b[2] + np.pi) * P / 2 / np.pi
    s, sc = refine(D, P, A, Ta, b[4])
    bright = [p for p in PP if p["mjd"] < 60425]                         # the outburst; later the star is down to a few counts/s
    B = Data(bright)
    s["t0"] = float((B.t * B.n).sum() / B.n.sum())
    k = round((s["t0"] - s["Ta"]) / s["P"])                              # ascending node next to the middle of the data
    s["Ta"] += k * s["P"]
    s = joint(B, s)
    s = joint(B, s)
    er = bootstrap(B, s)
    fr = joint(B, s, True)
    _, _, amp, chi2, day, _, _ = errors(B, s)
    _, cov8, _, _, _, b8, l8 = errors(B, s, True)
    Zall = [2 * abs(D.amp(s["P"], s["A"], s["Ta"], s["f"], h).sum()) ** 2 / D.n.sum() for h in (1, 2)]
    f_m = 4 * np.pi ** 2 * s["A"] ** 3 / (4.925490947e-6 * s["P"] ** 2)
    res = dict(ra=RA, dec=DEC, spin_hz=s["f"], spin_err=er["f"], epoch_mjd_tdb=NICER_REF + (TREF + s["t0"]) / 86400,
               period_s=s["P"], period_err=er["P"], asini_ls=s["A"], asini_err=er["A"],
               tasc_mjd_tdb=NICER_REF + (TREF + s["Ta"]) / 86400, tasc_err_s=er["Ta"], mass_function=f_m, Z2=s["Z1"], Z2_second_harmonic=s["Z2h"],
               Z2_with_faint_days=Zall, fdot_if_free=fr["fdot"], gain_if_fdot_free=fr["Z1"] + fr["Z2h"] - s["Z1"] - s["Z2h"], period_if_fdot_free=fr["P"],
               amplitude_percent=100 * amp, chi2=chi2, esinw=b8[6], ecosw=b8[7], e_err=float(np.sqrt(cov8[6, 6])), semi=sc, pieces=len(D.n), pieces_outburst=len(B.n), days=day)
    print(json.dumps({k: v for k, v in res.items() if k not in ("days",)}, indent=1, default=float))
    par = (s["P"], s["A"], s["Ta"])
    print("sum of piece powers at f:", {h: (round(float(D.powers(*par, s["f"] * h).sum()), 1), round(logp(D.powers(*par, s["f"] * h).sum(), len(D.n)), 1)) for h in (.5, 1, 1.5, 2)}, "noise", 2 * len(D.n))
    off = np.r_[np.arange(-3, -.05, .037), np.arange(.05, 3, .037)]
    S = np.array([D.powers(*par, s["f"] + o).sum() for o in off])
    print(f"same orbit, {len(off)} other frequencies within 3 Hz: mean {S.mean():.1f}, sigma {S.std():.1f}, max {S.max():.1f}")
    # observations split in two: orbit from one half, power in the other
    ob = [p["obs"] for p in PP]
    half = np.array([sorted(set(ob)).index(o) % 2 for o in ob])
    w = np.minimum(D.n, 60000.0)
    for h in (0, 1):
        fun = lambda q: -(((D.powers(q[0], q[1] / 100, s["Ta"] + q[2], s["f"] + q[3] / 1e4) - 2) * w)[half == h]).sum()
        q0 = np.array([s["P"] + .1, s["A"] * 100 + .05, 30.0, .5])
        r = minimize(fun, q0, method="Nelder-Mead", options=dict(maxfev=400, initial_simplex=[q0] + [q0 + np.eye(4)[j] * v for j, v in enumerate((.3, .05, 40.0, 1.0))]))
        q = r.x
        o = D.powers(q[0], q[1] / 100, s["Ta"] + q[2], s["f"] + q[3] / 1e4)[half != h]
        print(f"orbit from half {h}: P = {q[0]:.3f}; other half: sum {o.sum():.1f} for {len(o)} pieces, log10 p = {logp(o.sum(), len(o)):.1f}")
    # energy, source brightness, detector units
    X = lambda d: d.t - s["t0"]
    coh = lambda d, h=1: (d.amp(*par, s["f"], h) * np.exp(-1j * np.pi * h * s["fdot"] * X(d) ** 2))
    a0 = np.angle(coh(D).sum())
    for h in (1, 2, 3):
        c = coh(D, h).sum()
        print(f"harmonic {h}: Z2 = {2 * abs(c) ** 2 / D.n.sum():.1f}, semi-amplitude {200 * abs(c) / D.n.sum():.2f} %")
    res["energy"] = []
    for lo, hi in ((30, 80), (80, 120), (120, 160), (160, 220), (220, 350), (350, 700)):
        d = Data(pieces(E, lo, hi, TREF, nmin=20))
        c = coh(d).sum()
        z = 2 * abs(c) ** 2 / d.n.sum()
        res["energy"].append((lo / 100, hi / 100, 200 * abs(c) / d.n.sum(), 100 * np.sqrt(2 / d.n.sum()), (np.angle(c) - a0) / 2 / np.pi, 1 / 2 / np.pi / np.sqrt(z)))
        print("%.1f-%.1f keV: %.2f +- %.2f %%, phase %+.3f +- %.3f" % tuple(res["energy"][-1]))
    rate = np.array([len(p["x"]) / p["L"] for p in PP])
    L = np.array([p["L"] for p in PP])
    c = (coh(D) * np.exp(-1j * a0)).real
    res["flux"] = []
    for lo, hi in ((0, 5), (5, 30), (30, 45), (45, 62), (62, 72), (72, 80), (80, 95), (95, 400)):
        g = (rate >= lo) & (rate < hi)
        if not g.any():
            continue
        res["flux"].append((D.n[g].sum() / L[g].sum(), 2 * c[g].sum() / L[g].sum(), np.sqrt(2 * D.n[g].sum()) / L[g].sum()))
        print("rate %5.1f /s: pulsed rate %.2f +- %.2f /s" % res["flux"][-1])
    res["units"] = []
    for u in range(7):
        q = [dict(p, x=p["x"][p["det"] // 10 == u]) for p in PP]
        d = Data([p for p in q if len(p["x"]) > 20])
        res["units"].append(2 * abs(coh(d).sum()) ** 2 / d.n.sum())
    print("Z2 in the 7 detector units:", np.round(res["units"], 1))
    ph = np.zeros(32)
    for i in range(len(D.n)):
        x = D.x[D.ofs[i]:D.ofs[i + 1]]
        e = x - s["A"] * np.sin(2 * np.pi * (x - s["Ta"]) / s["P"])
        u = (s["f"] * e + .5 * s["fdot"] * (e - s["t0"]) ** 2 + a0 / 2 / np.pi) % 1
        ph += np.bincount((u * 32).astype(int) % 32, minlength=32)
    res["profile"] = ph.tolist()
    turn = np.array([((p["x"].mean() - s["Ta"]) / s["P"]) % 1 for p in PP])
    res["tone"] = []                                                     # the frequency along the orbit, 12 parts of the orbit
    for i in range(12):
        g = np.flatnonzero((turn * 12).astype(int) == i)
        o = tone([PP[j]["x"] for j in g], s["f"])
        w = np.array([len(PP[j]["x"]) for j in g])
        res["tone"].append((float((turn[g] * w).sum() / w.sum()),) + tuple(map(float, o)) + (len(g),))
        print("orbit %.3f: %+6.2f +- %.2f mHz, summed power %.1f of %d pieces" % res["tone"][-1])
    json.dump(res, open(OUT, "w"), default=float)


def tone(xs, f, width=0.016, step=1e-4):
    """Strongest common frequency of several pieces within +- width of f, no orbit removed: offset, 1-sigma error (mHz), power."""
    d = np.arange(-width, width + step / 2, step)
    S = np.zeros(len(d))
    for x in xs:
        b = ((x - x.mean()) * 4).astype(int)
        z = np.exp(-2j * np.pi * ((f * x) % 1.0))
        H = np.bincount(b - b.min(), z.real) + 1j * np.bincount(b - b.min(), z.imag)
        t = (np.arange(len(H)) + b.min() + .5) / 4
        S += 2 * np.abs(np.exp(-2j * np.pi * d[:, None] * t[None]) @ H) ** 2 / len(x)
    i = int(S.argmax())
    lo, hi = i, i
    while lo > 0 and S[lo] > S[i] - 1:
        lo -= 1
    while hi < len(d) - 1 and S[hi] > S[i] - 1:
        hi += 1
    return 1e3 * d[i], 1e3 * (d[hi] - d[lo]) / 2, S[i]


def rxte_piece(name, day="4311", lo=1, hi=16):
    base = "xte/data/archive/AO10/P91430/" + name[0] + "/"
    h, e = table(get(base + "pca/" + name[1]), "XTE_SE")
    _, o = table(get(base + "orbit/FPorbit_Day" + day), "")
    n = {c.lower(): c for c in o.dtype.names}
    t = e["Time"].astype(float) if "Time" in e.dtype.names else e["TIME"].astype(float)
    t = t + float(h["TIMEZERO"])
    xyz = np.stack([o[n["x"]], o[n["y"]], o[n["z"]]], 1).astype(float) / 1000
    x = t + bary(t, o[n["time"]].astype(float), xyz, RXTE_REF)
    return x, e["PHA"].astype(int), e["PCUID"].astype(int)


def rxte():
    r = json.load(open(OUT))
    P, A, f = r["period_s"], r["asini_ls"], r["spin_hz"]
    S = [rxte_piece(("91430-01-02-00", "SE7_1633f050-1633fe33.evt.gz")), rxte_piece(("91430-01-02-00", "SE7_16340680-163407d1.evt.gz"))]
    x0 = S[0][0][0]
    sel = [((p >= 1) & (p <= 16)) for _, p, _ in S]                      # 64-channel index 1..16, about 2-12 keV
    ev = [x[g] - x0 for (x, _, _), g in zip(S, sel)]
    pw = lambda x, Ta, ff, A_=A, h=1: 2 * abs(np.exp(-2j * np.pi * h * ((ff * (x - A_ * np.sin(2 * np.pi * (x - Ta) / P))) % 1.0)).sum()) ** 2 / len(x)
    T = np.arange(0, P, 40.0)
    dfs = np.arange(-4e-4, 4.1e-4, 1e-4)
    G = np.array([[pw(ev[0], Ta, f + d) for d in dfs] for Ta in T])
    i, j = np.unravel_index(G.argmax(), G.shape)
    m = minimize(lambda q: -pw(ev[0], q[0], f + q[1] * 1e-5), [T[i], dfs[j] * 1e5], method="Nelder-Mead")
    Ta, df = m.x[0], m.x[1] * 1e-5
    print(f"RXTE 91430-01-02-00: {len(ev[0])} events in {ev[0][-1]:.0f} s; best power {-m.fun:.1f} after {G.size} trials (p = {G.size * np.exp(m.fun / 2):.1e}); f - f(NICER) = {df:+.1e} Hz")
    fx = max((pw(ev[0], t, f), t) for t in np.arange(Ta - 60, Ta + 61, 2.0))
    print(f"frequency fixed at the NICER value: power {fx[0]:.1f}")
    print("orbit size changed:", {a: round(float(max(pw(ev[0], t, f + d, a) for t in np.arange(Ta - 200, Ta + 201, 25.0) for d in dfs)), 1) for a in (0.0, .03, .04, round(A, 4), .054, .064)})
    print("next 337 s, nothing fitted:", round(pw(ev[1], Ta, f + df), 1))
    print("half and double frequency:", round(pw(ev[0], Ta, (f + df) / 2), 1), round(pw(ev[0], Ta, 2 * (f + df)), 1))
    print("detectors:", {int(k): round(float(pw((S[0][0] - x0)[sel[0] & (S[0][2] == k)], Ta, f + df)), 1) for k in np.unique(S[0][2])})
    rng = np.random.default_rng(4)
    other = [max(pw(ev[0], t, f + d) for t in T[::2]) for d in rng.uniform(5, 60, 16) * rng.choice([-1, 1], 16)]
    print("16 other frequencies, best of", len(T[::2]), "orbital phases:", np.round(other, 1))
    tasc = RXTE_REF + (x0 + Ta) / 86400
    N = (r["tasc_mjd_tdb"] - tasc) * 86400 / P
    link = (r["tasc_mjd_tdb"] - tasc) * 86400 / round(N)
    print(f"ascending node MJD {tasc:.5f} TDB (with the NICER frequency: {fx[1] - Ta:+.0f} s); orbits to 2024: {N:.3f} +- {abs(N) * r['period_err'] / P:.3f}; "
          f"period if it is constant and the count is {round(N)}: {link:.4f} +- {abs(fx[1] - Ta) / round(N):.4f} s")
    r["rxte"] = dict(power=-m.fun, trials=int(G.size), f=f + df, tasc_mjd_tdb=tasc, orbits=N, period_linked=link,
                     phase_scan=[T.tolist(), G.max(1).tolist()], second=pw(ev[1], Ta, f + df))
    cut = [ev[0][(ev[0] >= a) & (ev[0] < a + ev[0][-1] / 6)] for a in np.arange(6) * ev[0][-1] / 6] + [ev[1]]
    r["rxte"]["tone"] = [(float(((x.mean() - Ta) / P) % 1),) + tuple(map(float, tone([x], f))) + (1,) for x in cut]
    for o in r["rxte"]["tone"]:
        print("RXTE, orbit %.3f: %+6.2f +- %.2f mHz, power %.1f" % o[:4])
    json.dump(r, open(OUT, "w"), default=float)
    with open("doppler.csv", "w") as F:
        F.write("orbit,nicer_mhz,rxte_mhz,error,model_mhz\n")
        for o in r["tone"]:
            F.write("%.4f,%.2f,,%.2f,\n" % tuple(o[:3]))
        for o in r["rxte"]["tone"]:
            F.write("%.4f,,%.2f,%.2f,\n" % tuple(o[:3]))
        for o in np.linspace(0, 1, 61):
            F.write("%.4f,,,,%.3f\n" % (o, -1e3 * f * A * 2 * np.pi / P * np.cos(2 * np.pi * o)))


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("nicer", "all"):
        nicer()
    if what in ("rxte", "all"):
        rxte()
