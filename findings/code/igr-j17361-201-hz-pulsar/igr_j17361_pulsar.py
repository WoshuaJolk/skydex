#!/usr/bin/env python3
"""200.84 Hz pulsations and a 45.9 minute orbit in IGR J17361-4441, globular cluster NGC 6388.

Reads the photon list of XMM-Newton observation 0679380301 (23 September 2011, EPIC-pn in Timing mode) and
the source list of its MOS images from the HEASARC copy on AWS. No SAS or HEASoft needed.

    python igr_j17361_pulsar.py            everything (about 15 minutes on 8 cores)
    python igr_j17361_pulsar.py quick      without the control frequencies and the bootstrap

Needs numpy, scipy, numba and requests. xmm_position.csv holds the place of the telescope against
the solar-system barycentre (the satellite's own orbit file plus the Earth from JPL Horizons); it is
made again if the file is missing. Times are barycentric dynamical time (TDB).
Orbit: delay(t) = A sin(2 pi (t - Tasc) / P).
"""
import gzip, json, os, re, sys, time
import numpy as np, requests
from numba import njit, prange
from scipy.interpolate import CubicHermiteSpline, CubicSpline
from scipy.optimize import minimize, brentq
from scipy.special import jv
from scipy.stats import chi2 as chi2_law

DATA = "https://nasa-heasarc.s3.amazonaws.com/xmm/data/rev0/0679380301/PPS/P0679380301"
URL = DATA + "PNS003TIEVLI0000.FTZ"
SOURCES = DATA + "EPX000OBSMLI0000.FTZ"       # sources in the images of the MOS cameras, same observation
ORBIT = "https://nasa-heasarc.s3.amazonaws.com/xmm/data/rev0/0679380301/ODF/2159_0679380301_SCX00000ROS.ASC.gz"
TT_UTC = 66.184                        # s, in 2011
HEAD = {"User-Agent": "python-requests (citizen astronomy research)"}
RA, DEC = 264.072575, -44.734994       # Chandra (Pooley et al. 2011, ATel 3627)
C = 299792.458                         # km/s
REF = 50814.0                          # MJD (TT) of XMM mission time zero
COLUMN, HALF = 38, 3                   # brightest detector column and half-width used
E_LO, E_HI = 500, 2500                 # eV
HERE = os.path.dirname(os.path.abspath(__file__))


# ---------------------------------------------------------------- reading
def tables(raw):
    """binary tables of a FITS file as (name, header, record array)"""
    kind = {"D": ">f8", "E": ">f4", "J": ">i4", "I": ">i2", "K": ">i8", "B": "u1", "L": "u1", "X": "u1", "A": "S1"}
    p, out = 0, []
    while p + 2880 <= len(raw):
        h, end = {}, False
        while not end:
            for i in range(0, 2880, 80):
                c = raw[p + i:p + i + 80].decode("latin1")
                if c[:8] == "END     ":
                    end = True
                    break
                if c[8:10] == "= ":
                    v = c[10:]
                    h[c[:8].strip()] = (v.split("'")[1] if v.lstrip().startswith("'") else v.split("/")[0]).strip()
            p += 2880
        size = abs(int(h.get("BITPIX", 8))) // 8 * int(np.prod([int(h[f"NAXIS{k}"]) for k in range(1, int(h["NAXIS"]) + 1)])) if int(h["NAXIS"]) else 0
        size += int(h.get("PCOUNT", 0))
        if h.get("XTENSION") == "BINTABLE":
            dt = []
            for k in range(1, int(h["TFIELDS"]) + 1):
                f = h[f"TFORM{k}"]
                n = int("".join(x for x in f if x.isdigit()) or 1)
                t = [x for x in f if x.isalpha()][0]
                dt.append((h[f"TTYPE{k}"], kind[t]) if n == 1 else (h[f"TTYPE{k}"], kind[t], (n,)))
            dt = np.dtype(dt)
            out.append((h.get("EXTNAME", ""), h, np.frombuffer(raw, dt, int(h["NAXIS2"]), p)))
        p += -(-size // 2880) * 2880
    return out


def telescope():
    """seconds since mission time zero (TDB) and position in km against the solar-system barycentre:
    the Earth from JPL Horizons plus the orbit of the satellite from its own orbit file.
    Horizons also has XMM-Newton itself (-125989), but that orbit is wrong: by 250 km here and by
    130,000 km in 2015 (see the corrections in the record)."""
    f = os.path.join(HERE, "xmm_position.csv")
    if not os.path.exists(f):
        mjd, state = [], []
        for x in gzip.decompress(requests.get(ORBIT, headers=HEAD, timeout=120).content).decode("latin1").splitlines():
            if x[:3] == "260":                                   # epoch, days from MJD 51544.0 (UTC)
                mjd.append(float(x.split()[3]) + 51544.0 + TT_UTC / 86400)
            elif x[:3] == "300":                                 # X Y Z (km) and velocity (km/s), J2000
                state.append([float(v) for v in re.findall(r"-?\d+\.\d+", x)[:6]])
        mjd, state = np.array(mjd), np.array(state)
        orbit = CubicHermiteSpline(mjd, state[:, :3], state[:, 3:] * 86400)
        q = dict(format="text", COMMAND="'399'", CENTER="'500@0'", MAKE_EPHEM="YES", EPHEM_TYPE="VECTORS",
                 START_TIME="'2011-09-23 08:30'", STOP_TIME="'2011-09-23 22:30'", STEP_SIZE="'2 m'",
                 REF_PLANE="FRAME", OUT_UNITS="KM-S", CSV_FORMAT="YES", VEC_TABLE="1")
        r = requests.get("https://ssd.jpl.nasa.gov/api/horizons.api", params=q, headers=HEAD, timeout=120).text
        rows = [x.split(",") for x in r[r.index("$$SOE") + 5:r.index("$$EOE")].strip().splitlines()]
        with open(f, "w") as o:
            o.write("mjd_tdb,x_km,y_km,z_km\n")
            for x in rows:
                day = float(x[0]) - 2400000.5
                o.write("%.9f,%.3f,%.3f,%.3f\n" % (day, *(np.array([float(v) for v in x[2:5]]) + orbit(day))))
    a = np.genfromtxt(f, delimiter=",", skip_header=1)
    return (a[:, 0] - REF) * 86400, a[:, 1:4]


def tdb_minus_tt(mjd):
    g = np.radians(357.53 + 0.9856003 * (mjd - 51544.5))
    return 0.001657 * np.sin(g) + 0.000014 * np.sin(2 * g)


def read():
    f = os.path.join(HERE, "events.fits.gz")
    if not os.path.exists(f):
        open(f, "wb").write(requests.get(URL, headers=HEAD, timeout=900).content)
    tab = tables(gzip.decompress(open(f, "rb").read()))
    h, e = [(x[1], x[2]) for x in tab if x[0] == "EVENTS"][0]
    t = e["TIME"].astype("f8")
    gti = max((x[2] for x in tab if x[0].startswith("STDGTI")), key=len)
    keep = np.zeros(len(t), bool)
    for a, b in zip(gti[gti.dtype.names[0]].astype("f8"), gti[gti.dtype.names[1]].astype("f8")):
        keep |= (t >= a) & (t <= b)
    keep &= e["PATTERN"] <= 4
    o = np.argsort(t[keep], kind="stable")
    t, pi, col, single = [x[keep][o] for x in (t, e["PI"].astype(int), e["RAWX"].astype(int), e["PATTERN"] == 0)]
    tt, xyz = telescope()
    n = np.array([np.cos(np.radians(DEC)) * np.cos(np.radians(RA)), np.cos(np.radians(DEC)) * np.sin(np.radians(RA)), np.sin(np.radians(DEC))])
    roemer = CubicSpline(tt, xyz @ n / C)
    tb = t + tdb_minus_tt(REF + t / 86400)
    tb = tb + roemer(tb)
    read.local = t
    print("XMM-Newton %s, %s, %s mode, %s; %d good events" % (h["OBS_ID"], h["DATE-OBS"], h["SUBMODE"], h["OBJECT"], len(t)))
    return tb, pi, col, single


def neighbours():
    """strongest other source in the field, as a share of the star's count rate (MOS images)"""
    f = os.path.join(HERE, "sources.fits.gz")
    if not os.path.exists(f):
        open(f, "wb").write(requests.get(SOURCES, headers=HEAD, timeout=300).content)
    s = [x[2] for x in tables(gzip.decompress(open(f, "rb").read())) if x[0] == "SRCLIST"][0]
    d = np.hypot((s["RA"] - RA) * np.cos(np.radians(DEC)), s["DEC"] - DEC) * 3600
    spread = s["EP_EXTENT"] > 0              # the wings of the star itself and stray light from 4U 1735-44, not point sources
    out = []
    for cam in ("M1_TOT", "M2_TOT"):
        with np.errstate(invalid="ignore"):
            r = np.nan_to_num(s[cam].astype(float))
        k = np.where((d > 30) & ~spread, r, 0).argmax()
        out.append((r[k] / r[d.argmin()], d[k]))
    return out


# ---------------------------------------------------------------- powers
def amplitudes(x, f):
    out = np.empty(len(f), complex)
    for i in range(0, len(f), 16):
        out[i:i + 16] = np.exp(-2j * np.pi * np.outer(f[i:i + 16], x)).sum(1)
    return out


def raw_scan(t, T=512, rate=4096, lo=60, hi=1200):
    """power of all T-second pieces added, no orbit: strongest windows of 1 to 16 channels"""
    k = np.floor(t / T).astype(int)
    S, M = 0.0, 0
    for j in np.unique(k):
        x = t[k == j] - j * T
        if x[-1] - x[0] < .6 * T:
            continue
        v = np.bincount((x * rate).astype(int), minlength=T * rate)[:T * rate].astype(np.float32)
        S = S + np.abs(np.fft.rfft(v)[lo * T:hi * T]) ** 2 * 2 / len(x)
        M += 1
    f = np.arange(lo * T, hi * T) / T
    near = lambda q, c: abs(q - c * round(q / c)) < .15
    hits = []
    S = S.astype(float) * 2 * M / S.mean()            # noise level: 2 per piece
    cs = np.r_[0, np.cumsum(S - 2 * M)]
    for w in (1, 2, 3, 4, 6, 8, 12, 16):
        z = (cs[w:] - cs[:-w]) / (2 * np.sqrt(w * M))
        for i in np.argsort(-z)[:400]:
            hits.append((z[i], f[i], f[i + w - 1]))
    hits.sort(key=lambda x: -x[0])
    out = []
    for z, a, b in hits:
        if all(a > y[2] + .5 or b < y[1] - .5 for y in out):
            m = (a + b) / 2
            out.append((z, a, b, "instrument" if near(m, 167.644) or 1134 < m < 1143 else ""))
    return out[:12], M


def one_transform(t, rate=4096, lo=60, hi=1200):
    """highest peaks of a single Fourier transform of the whole observation, no orbit"""
    from scipy.fft import rfft, next_fast_len
    N = next_fast_len(int(np.ceil(t[-1] * rate)) + 1, real=True)
    A = rfft(np.bincount((t * rate).astype(np.int64), minlength=N).astype(np.float32), workers=-1)
    a, b = int(lo * N / rate), int(hi * N / rate)
    p = 2 * np.abs(A[a:b]) ** 2 / len(t)
    return [((i + a) * rate / N, float(p[i])) for i in np.argsort(-p)[:6]], b - a


def orbit_search(t, f1, f2, T=512, Kmax=.006, dK=.0006, Pmin=900., Pmax=90000., over=4):
    """add the power of T-second pieces along f0 + K cos(2 pi t / P + phi); returns [z, P, K, phi, f0]"""
    df = 1 / (T * over)
    fr = np.arange(f1 - Kmax - .002, f2 + Kmax + .002, df)
    k = np.floor(t / T).astype(int)
    tk, P2 = [], []
    for j in np.unique(k):
        x = t[k == j] - j * T
        if len(x) < 60 or x[-1] - x[0] < .6 * T:
            continue
        P2.append(2 * np.abs(amplitudes(x, fr)) ** 2 / len(x) - 2)
        tk.append((j + .5) * T)
    P2, tk = np.array(P2), np.array(tk)
    N, span, u = len(tk), tk[-1] - tk[0], tk - tk.mean()
    grid, P = [], Pmin
    while P < Pmax:
        grid.append(P)
        P += max(.12 * P * P / span, .005 * P) if P < span else .1 * P
    phi = np.linspace(0, 2 * np.pi, 16, endpoint=False)
    f0 = np.arange(f1 - .002, f2 + .002, df)
    j0 = np.round((f0 - fr[0]) / df).astype(int)
    best, n = [], 0
    for P in grid:
        c = np.cos(2 * np.pi * u[None] / P + phi[:, None])
        for K in np.arange(0, Kmax + 1e-9, dK):
            d = np.round(K * c / df).astype(int)
            S = sum(P2[i][j0[None, :] + d[:, i][:, None]] for i in range(N))
            m = int(S.argmax())
            n += S.size
            best.append((S.flat[m] / (2 * np.sqrt(N)), P, K, phi[m // len(j0)], f0[m % len(j0)]))
    best.sort(key=lambda z: -z[0])
    return best, tk.mean(), n


@njit(fastmath=True, parallel=True)
def joined(t, piece, f, A, P, Ta, tc, n):
    """sum over pieces of (Z2 - 2): inside a piece the phases are connected"""
    w, nt = 2 * np.pi / P, 8
    B = (len(t) + nt - 1) // nt
    S = np.zeros((nt, n, 3))
    for q in prange(nt):
        for i in range(q * B, min((q + 1) * B, len(t))):
            x = f * (t[i] - A * np.sin(w * (t[i] - Ta)) - tc)
            x = (x - np.floor(x)) * 2 * np.pi
            S[q, piece[i], 0] += np.cos(x)
            S[q, piece[i], 1] += np.sin(x)
            S[q, piece[i], 2] += 1
    out = 0.0
    for k in range(n):
        c = s = m = 0.0
        for q in range(nt):
            c += S[q, k, 0]
            s += S[q, k, 1]
            m += S[q, k, 2]
        if m > 30:
            out += 2 * (c * c + s * s) / m - 2
    return out


def climb(t, p, steps=(512, 1024, 2048, 4096, 8192, 16384, 1e9), it=250):
    """follow one orbit from short connected pieces to the whole observation"""
    span, tc = t[-1] - t[0], (t[0] + t[-1]) / 2
    p = np.array(p, float)
    for T in steps:
        L = min(T, span + 10)
        piece = ((t - t[0]) // L).astype(np.int64)
        n = int(piece.max()) + 1
        ms = np.array([.5 / L, 5e-4, 4., .04 * p[2]])
        g = lambda q: -joined(t, piece, p[0] + q[0] * ms[0], abs(p[1] + q[1] * ms[1]), p[2] + q[2] * ms[2], p[3] + q[3] * ms[3], tc, n)
        best = None
        for s in ([0, 0, 0, 0], [.5, 0, 0, 0], [-.5, 0, 0, 0]):
            s = np.array(s, float)
            r = minimize(g, s, method="Nelder-Mead", options=dict(maxiter=it, xatol=1e-3, fatol=1e-3, initial_simplex=np.vstack([s] + [s + .5 * np.eye(4)[i] for i in range(4)])))
            if best is None or r.fun < best.fun:
                best = r
        p = np.array([p[0] + best.x[0] * ms[0], abs(p[1] + best.x[1] * ms[1]), p[2] + best.x[2] * ms[2], p[3] + best.x[3] * ms[3]])
    return -best.fun + 2, p


def starts(best, tm, n):
    out = []
    for z, P, K, phi, f0 in best:
        w = 2 * np.pi / P
        p = (f0, max(K, 3e-4) / (f0 * w), P, tm - (phi + np.pi) / w)
        if all(abs(p[2] - x[2]) > .004 * p[2] or abs(p[0] - x[0]) > 4e-4 for x in out):
            out.append(p)
        if len(out) >= n:
            break
    return out


def solve(t, f1, f2, n=4):
    best, tm, trials = orbit_search(t, f1, f2)
    sol = max((climb(t, p) for p in starts(best, tm, n)), key=lambda s: s[0])
    return sol, best, trials


def phase(t, p, harm=1):
    return harm * p[0] * (t - p[1] * np.sin(2 * np.pi / p[2] * (t - p[3])) - p[4])


def Z2(ph):
    return 2 * np.abs(np.exp(2j * np.pi * ph).sum()) ** 2 / max(len(ph), 1)


def amp(z, n):
    return 100 * np.sqrt(2 * max(z - 2, 0) / n)


@njit(fastmath=True)
def ell(t, f, A, P, Ta, tc, e1, e2):
    w, c, s = 2 * np.pi / P, 0.0, 0.0
    for i in range(len(t)):
        F = w * (t[i] - Ta)
        x = f * (t[i] - A * (np.sin(F) + .5 * e2 * np.sin(2 * F) - .5 * e1 * np.cos(2 * F)) - tc)
        x = (x - np.floor(x)) * 2 * np.pi
        c += np.cos(x)
        s += np.sin(x)
    return 2 * (c * c + s * s) / len(t)


def fit(t, p, free=4, it=600):
    g = lambda q: -ell(t, p[0] + q[0] * 1e-5, p[1] + q[1] * 1e-4, p[2] + q[2], p[3] + q[3] * 10, p[4], *(q[4:] * .01 if free > 4 else (0., 0.)))
    r = minimize(g, np.zeros(free), method="Nelder-Mead", options=dict(maxiter=it, xatol=1e-3, fatol=1e-3, initial_simplex=np.vstack([np.zeros(free), np.eye(free) * .5])))
    q = r.x
    return -r.fun, np.array([p[0] + q[0] * 1e-5, p[1] + q[1] * 1e-4, p[2] + q[2], p[3] + q[3] * 10, p[4]]), q[4:] * .01


# ---------------------------------------------------------------- everything
def main(quick=False):
    sys.stdout.reconfigure(line_buffering=True)
    t0 = time.time()
    res = {}
    tb, pi, col, single = read()
    on = (np.abs(col - COLUMN) <= HALF) & (pi >= E_LO) & (pi <= E_HI)
    t = tb[on]
    zero = t[0]
    tb = tb - zero
    t = t - zero
    span = t[-1]
    mjd = lambda x: REF + (x + zero) / 86400
    print("star: %d photons of 0.5-2.5 keV in columns %d-%d, %.0f s, from MJD %.6f TDB" % (len(t), COLUMN - HALF, COLUMN + HALF, span, mjd(0)))

    print("\n1. Power of 512 s pieces added, no orbit, 60-1200 Hz (z = excess in standard deviations)")
    top, M = raw_scan(t)
    for z, a, b, w in top[:8]:
        print("   %10.4f-%.4f Hz  z = %5.2f  %s" % (a, b, z, w))
    first = [x for x in top if not x[3]][0]
    res["raw"] = [dict(f1=a, f2=b, z=round(z, 2), note=w) for z, a, b, w in top[:8]]
    peaks, nf = one_transform(t)
    print("   one Fourier transform of the whole observation, no orbit, %d frequencies; highest peaks:" % nf)
    for f, pw in peaks:
        print("   %12.6f Hz  power %.1f" % (f, pw))
    res["one_transform"] = dict(n=nf, peaks=[[round(f, 6), round(pw, 1)] for f, pw in peaks])

    print("\n2. Circular orbits of 15 minutes to 25 hours around that frequency")
    (Zm, p), best, trials = solve(t, first[1], first[2])
    print("   %d trial orbits; power along the best one: z = %.2f (no orbit: %.2f)" % (trials, best[0][0], first[0]))
    tc = span / 2
    p = np.r_[p, tc]
    p[3] = p[3] % p[2]
    Zb, p, _ = fit(t, p)
    print("   phases connected over the whole observation: Z2 = %.1f (noise: 2)" % Zb)
    res.update(z_raw=round(first[0], 2), z_orbit=round(best[0][0], 2), trials=trials, Z2=round(Zb, 1))

    print("\n3. Pulsar")
    Ze, _, e = fit(t, p, 6, 1500)
    G, Ms = 6.6743e-11, 1.98841e30
    fm = 4 * np.pi ** 2 * (p[1] * C * 1e3) ** 3 / (G * p[2] ** 2) / Ms
    mc = lambda M1, i: brentq(lambda m: (m * np.sin(np.radians(i))) ** 3 / (M1 + m) ** 2 - fm, 1e-5, 2)
    sd = np.full(4, np.nan)
    if not quick:
        rng = np.random.default_rng(7)
        B = np.array([fit(np.sort(t[rng.integers(0, len(t), len(t))]), p, 4, 300)[1][:4] for _ in range(300)])
        sd = B.std(0)
    sep = (G * 1.4 * Ms * (p[2] / 2 / np.pi) ** 2) ** (1 / 3) / 1e3
    print("   frequency      %.7f +- %.7f Hz at MJD %.5f TDB" % (p[0], sd[0], mjd(tc)))
    print("   orbital period %.2f +- %.2f s = %.2f min" % (p[2], sd[2], p[2] / 60))
    print("   A              %.3f +- %.3f light-ms" % (p[1] * 1e3, sd[1] * 1e3))
    print("   Tasc           MJD %.5f +- %.5f TDB" % (mjd(p[3]), sd[3] / 86400))
    print("   eccentric orbit: Z2 = %.1f for 2 more parameters, e = %.3f" % (Ze, np.hypot(*e)))
    print("   mass function  %.3g solar masses; companion at least %.4f (1.4) or %.4f (2.0), %.4f at 60 deg, %.4f at 26 deg" % (fm, mc(1.4, 90), mc(2., 90), mc(1.4, 60), mc(1.4, 25.84)))
    print("   distance between the two stars %.0f km" % sep)
    res.update(f=p[0], f_err=sd[0], epoch_mjd=mjd(tc), P=p[2], P_err=sd[2], A_ms=p[1] * 1e3, A_err=sd[1] * 1e3, Tasc_mjd=mjd(p[3]), Tasc_err_d=sd[3] / 86400,
               mass_function=fm, m_min=mc(1.4, 90), m_60=mc(1.4, 60), separation_km=sep, ecc=float(np.hypot(*e)), Z2_ecc=Ze)

    print("\n4. Tests")
    for h in (.5, 1.5, 2, 3):
        z = max(Z2(phase(t, p, h) + d * (t - tc)) for d in np.arange(-6, 7) * .25 / span)
        print("   %.1f x the frequency: Z2 = %.1f at the best of 13 frequencies within 1.5 / span" % (h, z))
        res["Z2_x%.1f" % h] = round(z, 1)
    print("   2.0 x the frequency exactly: Z2 = %.1f" % Z2(phase(t, p, 2)))
    beta = 2 * np.pi * p[0] * p[1]
    comb = np.arange(-8, 9)
    power = lambda f: 2 * np.abs(np.exp(-2j * np.pi * f * (t - tc)).sum()) ** 2 / len(t)
    side = np.array([power(p[0] + k / p[2]) for k in comb])
    rest = [sum(power(p[0] + q * .0137 + k / p[2]) for k in comb) for q in range(-60, 61) if abs(q) > 2]
    print("   no orbit removed: power at the frequency and at 8 orbital side lines on each side, added: %.0f (noise %.0f, highest of %d other places %.0f), lg p = %.1f"
          % (side.sum(), np.mean(rest), len(rest), max(rest), chi2_law.logsf(side.sum(), 2 * len(comb)) / np.log(10)))
    print("      measured " + " ".join("%.0f" % x for x in side) + "; a circular orbit gives " + " ".join("%.0f" % x for x in Zb * jv(comb, beta) ** 2 + 2))
    res.update(side_lines=[round(float(x), 1) for x in side], side_sum=round(float(side.sum()), 1), side_noise_max=round(float(max(rest)), 1))
    tl = read.local[on]
    tl = tl - tl[0]
    zl = [Z2((p[0] + d) * (tl - p[1] * np.sin(2 * np.pi / p[2] * (tl - p[3])) - tc)) for d in np.arange(-.035, .0351, .35 / span)]
    print("   clock of the spacecraft, motion of the Earth and the telescope not removed: Z2 = %.0f at the best of %d frequencies within 0.035 Hz" % (max(zl), len(zl)))
    res["Z2_spacecraft_clock"] = round(max(zl), 1)
    one = single[on]
    for nm, g in (("single", one), ("double", ~one)):
        z = Z2(phase(t[g], p))
        print("   %s-pixel events: %6d photons, Z2 = %5.1f, amplitude %.1f %%" % (nm, g.sum(), z, amp(z, g.sum())))
        res["Z2_" + nm] = round(z, 1)
    ph = phase(t, p)
    a0 = np.angle(np.exp(2j * np.pi * ph).sum())
    cut = np.minimum((t / span * 16).astype(int), 15)
    oc = []
    for q in range(16):
        c = np.exp(2j * np.pi * ph[cut == q]).sum()
        err = 1 / (2 * np.pi) / np.sqrt(max(2 * abs(c) ** 2 / (cut == q).sum() - 2, 1))
        oc.append((((np.angle(c) - a0) / (2 * np.pi) + .5) % 1 - .5, err))
    chi = sum((a / b) ** 2 for a, b in oc)
    print("   phase in 16 pieces of time: chi2 = %.1f, largest offset %.3f turns" % (chi, max(abs(a) for a, b in oc)))
    res["phase_by_time"] = [[round(a, 3), round(b, 3)] for a, b in oc]
    for q in range(4):
        g = (t >= q * span / 4) & (t < (q + 1) * span / 4)
        z = Z2(phase(t[g], p))
        print("   quarter %d of the observation: %6d photons, Z2 = %5.1f, amplitude %.1f %%" % (q + 1, g.sum(), z, amp(z, g.sum())))
        res["quarter%d" % (q + 1)] = round(z, 1)
    for nm, a, b in (("first", 0, .5), ("second", .5, 1)):
        g = (t >= a * span) & (t < b * span)
        x = t[g]
        (z1, q1), _, _ = solve(x, first[1], first[2], 3)
        q1 = np.r_[q1, (x[0] + x[-1]) / 2]
        y = t[~g]
        z2 = Z2(phase(y, q1))
        print("   orbit and frequency from the %s half alone: P = %.1f s, Z2 = %.1f; the other half with nothing fitted: Z2 = %.1f" % (nm, q1[2], z1, z2))
        res["half_" + nm] = [round(q1[2], 1), round(z1, 1), round(z2, 1)]
    soft = (pi >= E_LO) & (pi <= E_HI)
    print("   by detector column (the star falls on column %d):" % COLUMN)
    rows = []
    for c0 in range(14, 62, 3):
        g = soft & (col >= c0) & (col < c0 + 3)
        rows.append((c0, int(g.sum()), round(Z2(phase(tb[g], p)), 1)))
    print("     " + "  ".join("%d-%d: %.0f" % (a, a + 2, z) for a, n, z in rows))
    g = soft & (np.abs(col - COLUMN) > 12) & (col > 8) & (col < 62)
    sky = g.sum() / len(np.unique(col[g]))
    print("     all columns more than 12 away together: %d photons, Z2 = %.1f" % (g.sum(), Z2(phase(tb[g], p))))
    res["columns"] = rows
    res["Z2_off_star"] = round(Z2(phase(tb[g], p)), 1)
    bg = sky * (2 * HALF + 1)
    a0 = amp(Zb, len(t))
    print("   semi-amplitude %.1f %% of all photons, %.1f %% of the star's own (background %.0f of %d)" % (a0, a0 * len(t) / (len(t) - bg), bg, len(t)))
    res.update(amplitude=round(a0, 2), amplitude_star=round(a0 * len(t) / (len(t) - bg), 2))
    nb = neighbours()
    print("   strongest other point source in the images of the two MOS cameras: %.1f %% and %.1f %% of the star's light" % (100 * nb[0][0], 100 * nb[1][0]))
    res["neighbours"] = [[round(a, 4), round(b)] for a, b in nb]
    near = np.abs(col - COLUMN) <= HALF
    far = (np.abs(col - COLUMN) > 12) & (col > 8) & (col < 62)
    nfar = len(np.unique(col[far]))
    res["energy"] = []
    for a, b in ((300, 600), (600, 1000), (1000, 1500), (1500, 2000), (2000, 2500), (2500, 3000), (3000, 5000), (5000, 10000)):
        g = near & (pi >= a) & (pi < b)
        n, z = int(g.sum()), Z2(phase(tb[g], p))
        sk = (far & (pi >= a) & (pi < b)).sum() / nfar * (2 * HALF + 1)
        s, e_ = amp(z, n) * n / (n - sk), 100 * np.sqrt(2 / n) * n / (n - sk)
        print("   %.1f-%.1f keV: %6d photons, Z2 = %5.1f, star %.1f +- %.1f %%" % (a / 1e3, b / 1e3, n, z, s, e_))
        res["energy"].append([a, b, n, round(z, 1), round(s, 1), round(e_, 1)])

    if not quick:
        print("\n5. The same search at 100 other frequencies (noise)")
        rng = np.random.default_rng(1)
        zs, Zs = [], []
        while len(zs) < 100:
            f = rng.uniform(80, 1100)
            if abs(f - p[0]) < 1 or abs(f - 167.644 * round(f / 167.644)) < 1 or 1130 < f < 1145:
                continue
            w = first[2] - first[1]
            if len(zs) < 30:
                (Z, _), b, _ = solve(t, f, f + w, 2)
                Zs.append(Z)
            else:
                b, _, _ = orbit_search(t, f, f + w)
            zs.append(b[0][0])
        print("   power along the best orbit: median z = %.2f, highest %.2f; pulsar %.2f" % (np.median(zs), max(zs), best[0][0]))
        print("   phases connected (30 of them): median Z2 = %.0f, highest %.0f; pulsar %.0f" % (np.median(Zs), max(Zs), Zb))
        res.update(control_z=[round(float(np.median(zs)), 2), round(float(max(zs)), 2)], control_Z2=[round(float(np.median(Zs)), 1), round(float(max(Zs)), 1)])

    # delay of the pulse around the orbit: frequency fixed, orbit NOT removed
    place = ((t - p[3]) / p[2]) % 1
    raw = p[0] * (t - tc)
    ref = np.angle(np.exp(2j * np.pi * phase(t, p)).sum())
    lines, chi = ["orbit,delay_ms,error_ms,model_ms"], []
    for k in range(16):
        g = (place >= k / 16) & (place < (k + 1) / 16)
        z = np.exp(2j * np.pi * raw[g]).sum()
        m = p[1] * 1e3 * np.sin(2 * np.pi * (k + .5) / 16)
        off = (((np.angle(z) - ref) / (2 * np.pi) - m / 1e3 * p[0] + .5) % 1 - .5) * 1e3 / p[0]
        err = 1 / (2 * np.pi) / np.sqrt(max(2 * abs(z) ** 2 / g.sum() - 2, 1)) * 1e3 / p[0]
        lines.append("%.4f,%.2f,%.2f," % ((k + .5) / 16, m + off, err))
        chi.append(off / err)
    for k in range(61):
        lines.append("%.4f,,,%.3f" % (k / 60, p[1] * 1e3 * np.sin(2 * np.pi * k / 60)))
    open(os.path.join(HERE, "delay.csv"), "w").write("\n".join(lines) + "\n")
    print("\n6. Delay of the pulse around the orbit written to delay.csv (chi2 = %.1f for 16 points, 5 fitted parameters)" % np.sum(np.square(chi)))
    H = np.histogram(phase(t, p) % 1, 20, (0, 1))[0]
    res["profile_20_bins"] = H.tolist()
    res["delay_chi2"] = round(float(np.sum(np.square(chi))), 1)
    json.dump(res, open(os.path.join(HERE, "igr_j17361_result.json"), "w"), indent=1, default=float)
    print("done in %.0f s" % (time.time() - t0))


if __name__ == "__main__":
    main("quick" in sys.argv)
