"""Timing tools for the photon audit of Swift J1922.7-1716. Written without the finding's functions.

Orbit: arrival delay = A sin(2 pi (t - Tasc) / P). Times are TDB seconds from REF_MJD at the barycentre.
"""
from pathlib import Path
import numpy as np
from numba import njit, prange
from scipy.optimize import minimize
from scipy.stats import chi2
import photons as H

REF_MJD = 60396.0
TAU = 2 * np.pi


# ------------------------------------------------------------------ selection
def monitors(cache, observations):
    """Particle and light monitors from the filter files, on the event time scale."""
    out = []
    for o in observations:
        name = next(Path(cache).glob(f"*{o}_0mpu7_cl.evt.gz")).name
        month = "_".join(name.split("obs_")[1].split("_")[:2])
        with H.fetch(f"nicer/data/obs/{month}/{o}/auxil/ni{o}.mkf.gz", Path(cache)) as h:
            d, z = h[1].data, float(h[1].header.get("TIMEZERO", 0))
            out.append(np.stack([np.array(d[c], float) + (z if c == "TIME" else 0) for c in ("TIME", "FPM_OVERONLY_COUNT", "FPM_UNDERONLY_COUNT", "COR_SAX", "SAT_LAT")], 1))
    m = np.concatenate(out)
    m = m[np.argsort(m[:, 0])]
    return m[np.unique(m[:, 0], return_index=True)[1]]


def screened(N, mon, over=1.5, under=200.0, hard=2.0, step=8.0):
    """Good-time pieces without particle flares and light leaks.

    A step of 8 s is dropped when the overshoot rate is above `over` per detector, the undershoot rate above `under`,
    or the 12-15 keV rate, where the mirrors have almost no area, above `hard` per second."""
    good = []
    hot = np.sort(N["t"][N["pi"] >= 1200])
    gti = N["gti"][np.argsort(N["gti"][:, 0])]
    for a, b in gti:
        k = int((b - a) // step)
        if k < 2:
            continue
        e = a + np.arange(k + 1) * step
        e[-1] = b
        ov, un = (np.interp((e[1:] + e[:-1]) / 2, mon[:, 0], mon[:, c]) for c in (1, 2))
        h = np.diff(np.searchsorted(hot, e)) / np.diff(e)
        ok = (ov < over) & (un < under) & (h < hard)
        ok &= np.r_[True, ok[:-1]] & np.r_[ok[1:], True]
        i = 0
        while i < k:
            if ok[i]:
                j = i
                while j + 1 < k and ok[j + 1]:
                    j += 1
                good.append((e[i], e[j + 1]))
                i = j + 1
            else:
                i += 1
    return np.array(good)


class Pieces:
    """Photons of one energy band cut into pieces of at most `longest` seconds."""

    def __init__(self, N, good, lo=50, hi=1000, longest=300.0, shortest=40.0, nmin=30):
        ref = (REF_MJD - N["ref"][0] - N["ref"][1]) * 86400
        s = (N["pi"] >= lo) & (N["pi"] <= hi)
        t = N["t"][s]
        x = (t - ref) + N["corr"][s]
        lev, obs = N["lever"][s], N["obs"][s]
        X, L, V, O, T0 = [], [], [], [], []
        for a, b in good:
            m = max(1, int(np.ceil((b - a) / longest)))
            for q in range(m):
                u, v = a + (b - a) * q / m, a + (b - a) * (q + 1) / m
                i, j = np.searchsorted(t, [u, v])
                if v - u < shortest or j - i < nmin:
                    continue
                X.append(x[i:j]); L.append(v - u); V.append(lev[i:j].mean(0)); O.append(obs[i]); T0.append(u)
        self.x, self.ofs = np.concatenate(X), np.r_[0, np.cumsum([len(q) for q in X])]
        self.n = np.diff(self.ofs).astype(float)
        self.t = np.array([q.mean() for q in X])
        self.len, self.lever, self.obs, self.start = np.array(L), np.array(V), np.array(O), np.array(T0)
        self.rate = self.n / self.len

    def pick(self, keep):
        p = object.__new__(Pieces)
        idx = np.flatnonzero(keep)
        p.x = np.concatenate([self.x[self.ofs[i]:self.ofs[i + 1]] for i in idx])
        for k in ("n", "t", "len", "lever", "obs", "start", "rate"):
            setattr(p, k, getattr(self, k)[idx])
        p.ofs = np.r_[0, np.cumsum(p.n).astype(int)]
        return p


# ------------------------------------------------------------------ sums over photons
@njit(parallel=True, fastmath=True, cache=True)
def _sums(x, ofs, P, A, Ta, f, h):
    m = len(ofs) - 1
    c, s = np.zeros(m), np.zeros(m)
    for i in prange(m):
        a = b = 0.0
        for k in range(ofs[i], ofs[i + 1]):
            y = (x[k] - Ta) / P
            ph = f * (x[k] - A * np.sin(TAU * (y - np.floor(y))))
            u = TAU * h * (ph - np.floor(ph))
            a += np.cos(u)
            b += np.sin(u)
        c[i], s[i] = a, b
    return c, s


def sums(p, q, h=1.0):
    """Sum of exp(-2 pi i phase) over each piece for q = (f, P, A, Tasc): a change dq turns it by exp(-2 pi i partials . dq).

    h is a whole number for a harmonic; for another frequency change q[0] instead."""
    c, s = _sums(p.x, p.ofs, q[1], q[2], q[3], q[0], h)
    return c - 1j * s


def powers(p, q, h=1.0):
    return 2 * np.abs(sums(p, q, h)) ** 2 / p.n


# ------------------------------------------------------------------ orbit search without phases
def spectra(p, lo, hi, df=1 / 1500):
    """Power minus 2 of each piece on a common frequency grid."""
    fr = np.arange(lo, hi, df)
    mid = 0.5 * (lo + hi)
    Q = np.empty((len(p.n), len(fr)), np.float32)
    for i in range(len(p.n)):
        x = p.x[p.ofs[i]:p.ofs[i + 1]]
        z = np.exp(-1j * TAU * ((mid * x) % 1.0))
        k = np.floor((x - p.t[i]) * 4).astype(int)
        k0 = k.min()
        B = np.bincount(k - k0, z.real) + 1j * np.bincount(k - k0, z.imag)
        u = (np.arange(len(B)) + k0 + 0.5) / 4
        Q[i] = 2 * np.abs(np.exp(-1j * TAU * np.outer(fr - mid, u)) @ B) ** 2 / p.n[i] - 2
    return fr, Q


@njit(parallel=True, fastmath=True, cache=True)
def _scan(Q, t, f0, df, nus, phases, Ks, fs):
    n, m = Q.shape
    out = np.zeros((len(nus), 4))
    for a in prange(len(nus)):
        best = -1e9
        c, s = np.cos(TAU * nus[a] * t), np.sin(TAU * nus[a] * t)
        for p in phases:
            v = c * np.cos(p) - s * np.sin(p)
            for K in Ks:
                off = (K * v - f0) / df + 0.5
                for f in fs:
                    g = f / df
                    tot = 0.0
                    for i in range(n):
                        j = int(g + off[i])
                        if 0 <= j < m:
                            tot += Q[i, j]
                    if tot > best:
                        best = tot
                        out[a, 0], out[a, 1], out[a, 2], out[a, 3] = tot, p, K, f
    return out


def search(p, f_lo, f_hi, Kmax=0.04, pmin=1500.0, pmax=60000.0):
    """Best circular orbit by summed power. No start values from the finding. Returns (excess, (f, P, A, Tasc), trials)."""
    fr, Q = spectra(p, f_lo - Kmax - 0.003, f_hi + Kmax + 0.003)
    t0 = p.t.min()
    nus = np.arange(1 / pmax, 1 / pmin, 0.15 / np.ptp(p.t))
    phases, Ks, fs = np.arange(12) * TAU / 12, np.arange(0.0, Kmax + 1e-9, 0.0025), np.arange(f_lo, f_hi, 1 / 900)
    R = _scan(Q, p.t - t0, fr[0], fr[1] - fr[0], nus, phases, Ks, fs)
    i = int(R[:, 0].argmax())
    P, K, f = 1 / nus[i], R[i, 2], R[i, 3]
    # frequency f + K cos(2 pi nu t + phase) is an arrival delay A sin(2 pi (t - Tasc) / P) with A = K P / (2 pi f)
    Ta = t0 - (R[i, 1] - np.pi) / TAU * P
    return float(R[i, 0]), (f, P, K * P / TAU / f, Ta), len(nus) * len(phases) * len(Ks) * len(fs)


def polish(p, q, tries=8, seed=0):
    """Climb the summed power of the pieces from q (no phases joined)."""
    rng = np.random.default_rng(seed)
    step = np.array([4e-4, 1.5, 1.5e-3, 150.0])
    best = None
    for k in range(tries):
        s = np.array(q) + step * rng.normal(0, 0.7, 4) * (k > 0)
        r = minimize(lambda v: -(powers(p, np.array(q) + step * v) - 2).sum(), (s - np.array(q)) / step, method="Nelder-Mead",
                     options=dict(maxfev=400, xatol=1e-3, fatol=1e-2, initial_simplex=np.vstack([(s - np.array(q)) / step] + [(s - np.array(q)) / step + e for e in np.eye(4)])))
        if best is None or r.fun < best.fun:
            best = r
    return np.array(q) + step * best.x, -best.fun


# ------------------------------------------------------------------ joining phases
def partials(p, q, extra=()):
    """d(phase)/d(parameter) at the piece centres: f, P, A, Tasc, then optional extras."""
    f, P, A, Ta = q
    th = TAU * (p.t - Ta) / P
    M = [p.t - A * np.sin(th), f * A * TAU * (p.t - Ta) / P ** 2 * np.cos(th), -f * np.sin(th), f * A * TAU / P * np.cos(th)]
    for e in extra:
        if isinstance(e, str) and e == "fdot":
            M.append(0.5 * (p.t - p.t.mean()) ** 2)
        elif isinstance(e, str) and e == "ecc":
            M += [f * A / 2 * np.sin(2 * th), f * A / 2 * np.cos(2 * th)]
        else:                                      # a unit vector change of the star per arcsec
            M.append(f * (p.lever @ e))
    return np.stack(M, 1)


SCALE = {"f": 1e-7, "P": 0.02, "A": 5e-5, "Ta": 2.0}


def climb(F, n, M, scale, start=None, tries=1, spread=1.0, seed=0):
    """Maximise 2 |sum F exp(-2 pi i M v)|^2 / N over v."""
    rng = np.random.default_rng(seed)
    G = M * scale
    N = n.sum()

    def fun(u):
        e = F * np.exp(-1j * TAU * (G @ u))
        S = e.sum()
        dS = -1j * TAU * (G.T @ e)
        return -2 * abs(S) ** 2 / N, -4 * np.real(np.conj(S) * dS) / N

    best = None
    for k in range(tries):
        u0 = (np.zeros(G.shape[1]) if start is None else start / scale) + spread * rng.normal(size=G.shape[1]) * (k > 0)
        r = minimize(fun, u0, jac=True, method="BFGS")
        if best is None or r.fun < best.fun:
            best = r
    return best.x * scale, -best.fun


def join(p, q, say=print, starts=(4000, 1500, 800, 800, 800), seed=0):
    """From a summed-power orbit to one phase: join pieces over longer and longer gaps, each time from many random starts.

    The piece sums are taken once per stage; small changes of f, P, A and Tasc then only turn their phases."""
    q = np.array(q, float)
    rng = np.random.default_rng(seed)
    spread = np.array([1.0e-4, 0.15, 3e-4, 30.0])
    for gap, tries in zip((1.2e4, 3e4, 9e4, 3e5, 1e9), starts):
        g = np.r_[0, np.cumsum(np.diff(p.t) > gap)]
        m = g.max() + 1
        ng = np.bincount(g, p.n)
        for again in range(2):
            F, M = sums(p, q), partials(p, q)
            M = M - (M * p.n[:, None]).sum(0) / p.n.sum()
            G = M * spread

            def fun(u):
                e = F * np.exp(-1j * TAU * (G @ u))
                S = np.bincount(g, e.real) + 1j * np.bincount(g, e.imag)
                w = np.conj(S / ng)[g] * e
                return -2 * (np.abs(S) ** 2 / ng).sum(), -4 * np.real(-1j * TAU * (G.T @ w))

            best = None
            for k in range(tries if again == 0 else 50):
                u0 = rng.normal(size=4) * (k > 0) * (1.0 if again == 0 else 0.1)
                r = minimize(fun, u0, jac=True, method="L-BFGS-B")
                if best is None or r.fun < best.fun:
                    best = r
            q = q + spread * best.x
        say(f"  gaps below {gap:10.0f} s joined: {m:3d} groups, power {-best.fun:6.1f}, noise {2 * m}, f {q[0]:.7f} P {q[1]:.3f} A {q[2]:.6f}")
        spread = spread * np.array([0.12, 0.6, 0.6, 0.6])
    return q


def solve(p, q, extra=(), rounds=4, tries=20):
    """Coherent fit of f, P, A, Tasc (and extras). Returns parameters, power, extras."""
    q = np.array(q, float)
    x = np.zeros(sum(2 if (isinstance(e, str) and e == "ecc") else 1 for e in extra))
    sc = [1e-8, 0.01, 3e-5, 1.0]
    for e in extra:
        sc += [3e-14] if isinstance(e, str) and e == "fdot" else [1e-3, 1e-3] if isinstance(e, str) else [0.3]
    sc = np.array(sc)
    for k in range(rounds):
        F = sums(p, q)
        M = partials(p, q, extra)
        M = M - (M * p.n[:, None]).sum(0) / p.n.sum()
        v, z = climb(F, p.n, M, sc, np.r_[np.zeros(4), x], tries if k == 0 else 3, 2.0, k)
        q, x = q + v[:4], v[4:]
    return q, z, x


def simulate(p, q, amp, sets=300, extra=(), seed=0):
    """Refit made-up data with the real windows and counts: amplitude `amp`, no eccentricity and no spin change."""
    rng = np.random.default_rng(seed)
    M = partials(p, q, extra)
    M = M - (M * p.n[:, None]).sum(0) / p.n.sum()
    sc = np.r_[1e-8, 0.01, 3e-5, 1.0, [3e-14 if e == "fdot" else 1e-3 for e in extra for _ in range(2 if e == "ecc" else 1)]]
    out = []
    for k in range(sets):
        F = p.n * amp / 2 + np.sqrt(p.n / 2) * (rng.normal(size=len(p.n)) + 1j * rng.normal(size=len(p.n)))
        v, z = climb(F, p.n, M, sc, None, 3, 1.5, k)
        out.append(np.r_[v, z])
    return np.array(out)


def tail(total, dof):
    """log10 of the chance that a chi2 sum of dof is this high."""
    return chi2.logsf(total, dof) / np.log(10)
