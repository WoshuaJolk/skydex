"""Our own finder of magnesium doublets, and the fake clouds that measure what it misses.
Spectra are cut-outs on the grid 4400 + 0.8 i Angstrom. usage: python finder.py PART NPARTS   (needs the files of fetch_desi.py)"""
import os, sys, time, pathlib
import numpy as np
from numba import njit

L0, DL, NP = 4400.0, 0.8, 1626
MG, RATIO, WRONG = 2796.354, 2803.531 / 2796.354, 1.0070  # wrong pair: no magnesium, iron, calcium or C IV pair lies near this distance
WID = np.array([1.1, 2.0, 3.6])  # Gaussian widths tried, Angstrom
KM = 299792.458


@njit(cache=True)
def continuum(f, w, n=NP):
    """Running median of 91 pixels (73 Angstrom), then once more without pixels that lie far below it, then smoothed."""
    step, half = 8, 45
    m = n // step + 1
    good = w > 0
    c = np.zeros(n)
    use = good.copy()
    for it in range(3):
        node = np.full(m, np.nan)
        for a in range(m):
            k = min(a * step, n - 1)
            x = f[max(0, k - half) : k + half + 1][use[max(0, k - half) : k + half + 1]]
            if len(x) > 25:
                node[a] = np.median(x)
        last = np.nan
        for a in range(m):
            if np.isnan(node[a]):
                node[a] = last
            else:
                last = node[a]
        for a in range(m - 1, -1, -1):
            if np.isnan(node[a]):
                node[a] = last
            else:
                last = node[a]
        s = np.zeros(m)
        for a in range(m):
            s[a] = np.mean(node[max(0, a - 1) : a + 2])
        for k in range(n):
            a = min(k // step, m - 2)
            t = (k - a * step) / step
            c[k] = s[a] * (1 - t) + s[a + 1] * t
        if it < 2:  # smooth the misfit over 5 pixels, drop what is 2.5 sigma low
            for k in range(n):
                num, den = 0.0, 0.0
                for j in range(max(0, k - 2), min(n, k + 3)):
                    num += (f[j] - c[j]) * w[j]
                    den += w[j]
                use[k] = good[k] and (den > 0) and (num / np.sqrt(den) > -2.5)
    return c


@njit(cache=True, fastmath=True)
def line_strength(f, w, c, n=NP):
    """Equivalent width and its error at every pixel for each width: best-fitting Gaussian line of unit area."""
    W, E = np.zeros((3, n)), np.full((3, n), 1e9)
    u, v, g = np.zeros(n), np.zeros(n), np.zeros(n)
    for i in range(n):
        if w[i] > 0 and c[i] > 0:
            u[i] = w[i] * c[i] * c[i]
            v[i] = (1 - f[i] / c[i]) * u[i]
            g[i] = 1.0
    for q in range(3):
        s = WID[q] / DL
        h = int(np.ceil(3 * s))
        T = np.exp(-0.5 * (np.arange(-h, h + 1) / s) ** 2) / (s * np.sqrt(2 * np.pi) * DL)
        T2 = T * T
        for k in range(150, n - h - 1):  # 4520 Angstrom and up
            a, b, m = 0.0, 0.0, 0.0
            for j in range(2 * h + 1):
                i = k - h + j
                a += T[j] * v[i]
                b += T2[j] * u[i]
                m += g[i]
            if b > 0 and m > 1.5 * h:
                W[q, k], E[q, k] = a / b, 1 / np.sqrt(b)
    return W, E


@njit(cache=True)
def sideband(f, w, c, k, q, ratio):
    """Mean depth of the 16 Angstrom on both sides of the pair, clear of its lines: how far the continuum is off here."""
    g = 3 * WID[q] / DL
    p = ((L0 + DL * k) * ratio - L0) / DL
    a, b = 0.0, 0.0
    for lo, hi in ((k - g - 20, k - g), (p + g, p + g + 20)):
        for i in range(max(0, int(lo)), min(len(f), int(hi) + 1)):
            if w[i] > 0 and c[i] > 0:
                u = w[i] * c[i] * c[i]
                a += (1 - f[i] / c[i]) * u
                b += u
    return a / b if b > 0 else 0.0


@njit(cache=True)
def pairs(f, w, c, W, E, ratio, s1min, s2min, k0, k1, out):
    """Pairs of lines at the given distance. out rows: pixel, width number, W1, e1, W2, e2. Strongest first, 8 Angstrom apart."""
    n = W.shape[1]
    best, wid, w2, x2 = np.zeros(n), np.zeros(n, np.int64), np.zeros(n), np.zeros(n)
    for k in range(k0, k1):
        p = ((L0 + DL * k) * ratio - L0) / DL
        i = int(p)
        t = p - i
        if i + 1 >= n:
            break
        for q in range(3):
            b, d = W[q, i] * (1 - t) + W[q, i + 1] * t, max(E[q, i], E[q, i + 1])
            a, e = W[q, k], E[q, k]
            if a < s1min * e or b < s2min * d:
                continue
            r = b / a
            dr = r * np.sqrt((e / a) ** 2 + (d / b) ** 2)
            if r + dr < 0.35 or r - dr > 1.25:
                continue
            s = (a / e) ** 2 + (b / d) ** 2
            if s > best[k]:
                best[k], wid[k], w2[k], x2[k] = s, q, b, d
    m = 0
    while m < len(out):
        k = np.argmax(best)
        if best[k] <= 0:
            break
        q = wid[k]
        off = sideband(f, w, c, k, q, ratio) * 2 * np.sqrt(np.pi) * WID[q]  # what a shifted continuum adds to a line's strength
        a, b = W[q, k] - off, w2[k] - off
        if a >= s1min * E[q, k] and b >= s2min * x2[k]:
            out[m, 0], out[m, 1], out[m, 2], out[m, 3], out[m, 4], out[m, 5] = k, q, a, E[q, k], b, x2[k]
            m += 1
        g = int(8 / DL)
        best[max(0, k - g) : k + g + 1] = 0
        for r in (ratio, 1 / ratio):  # the partner line is not a cloud of its own
            p = int(((L0 + DL * k) * r - L0) / DL)
            best[max(0, p - 5) : max(0, p + 6)] = 0
    return m


@njit(cache=True)
def add_cloud(f, c, z, w1, r, sv):
    """Put a doublet of rest strength w1 into a spectrum: two Gaussian optical depths, seen at DESI's resolution."""
    g = f.copy()
    for lam, wr in ((MG * (1 + z), w1), (MG * RATIO * (1 + z), w1 * r)):
        s = np.sqrt((sv / KM * lam) ** 2 + 0.6**2)
        k = int((lam - L0) / DL)
        a, b = max(0, k - 60), min(NP, k + 61)
        x = (L0 + DL * np.arange(a, b) - lam) / s
        shape = np.exp(-0.5 * x * x)
        lo, hi = 0.0, 200.0
        for _ in range(25):  # optical depth that gives the wanted strength
            t = 0.5 * (lo + hi)
            if np.sum(1 - np.exp(-t * shape)) * DL < wr * (1 + z):
                lo = t
            else:
                hi = t
        g[a:b] -= c[a:b] * (1 - np.exp(-lo * shape))
    return g


@njit(cache=True)
def search(f, w, ratio, k0, k1, s1min, s2min, out):
    c = continuum(f, w)
    r = (f - c) * np.sqrt(w)
    ok = w > 0
    if ok.sum() < 800:
        return 0, c, 0.0, np.zeros((3, NP)), np.full((3, NP), 1e9)
    x = r[ok]
    md = np.median(x)
    scale = max(1.0, 1.4826 * np.median(np.abs(x - md)))  # noise at least as large as the scatter that is really there
    W, E = line_strength(f, w / scale**2, c)
    return pairs(f, w / scale**2, c, W, E, ratio, s1min, s2min, k0, k1, out), c, scale, W, E


ZB = np.linspace(0.622, 0.982, 25)  # nodes of the noise curve kept for each spectrum


@njit(cache=True)
def run(F, V, zinj, winj, rinj, vinj, z0, z1, s1min, s2min):
    n = len(F)
    nodes = np.round(((MG * (1 + ZB)) - L0) / DL).astype(np.int64)
    k0, k1 = int((MG * (1 + z0) - L0) / DL) - 2, int((MG * (1 + z1) - L0) / DL) + 3
    noise, fake = np.full((n, len(ZB)), 1e9, np.float32), np.zeros((n, 7), np.float32)
    R, B = [], []
    buf = np.zeros((40, 6))
    for i in range(n):
        f, w = F[i].astype(np.float64), V[i].astype(np.float64)
        m, c, s, W, E = search(f, w, RATIO, k0, k1, s1min, s2min, buf)
        if s == 0:
            continue
        for a in range(len(ZB)):
            noise[i, a] = np.median(E[1, max(0, nodes[a] - 6) : nodes[a] + 7])
        for j in range(m):
            R.append((float(i), buf[j, 0], buf[j, 1], buf[j, 2], buf[j, 3], buf[j, 4], buf[j, 5]))
        m = pairs(f, w / s**2, c, W, E, WRONG, s1min, s2min, k0, k1, buf)
        for j in range(m):
            B.append((float(i), buf[j, 0], buf[j, 1], buf[j, 2], buf[j, 3], buf[j, 4], buf[j, 5]))
        g = add_cloud(f, c, zinj[i], winj[i], rinj[i], vinj[i])
        m, c, s, W, E = search(g, w, RATIO, k0, k1, s1min, s2min, buf)
        k = (MG * (1 + zinj[i]) - L0) / DL
        for j in range(m):
            if abs(buf[j, 0] - k) < 4:
                fake[i, 0] = 1
                fake[i, 1:] = buf[j].astype(np.float32)
                break
    return noise, fake, R, B


def main(part, nparts):
    WORK = pathlib.Path(os.environ["ARC_WORK"])
    out = WORK / os.environ.get("FOUND", "found")
    out.mkdir(exist_ok=True)
    files = sorted((f for f in (WORK / os.environ.get("SPECTRA", "spectra")).glob("[0-9]*.npz") if f.stem.isdigit()), key=lambda f: int(f.stem))
    files = [f for f in files if int(f.stem) % nparts == part and not (out / f.name).exists()]
    t0, n = time.time(), 0
    for f in files:
        d = np.load(f)
        if not len(d["tid"]):
            continue
        rng = np.random.default_rng(int(f.stem))
        m = len(d["tid"])
        z, w = rng.uniform(0.625, 0.98, m), np.exp(rng.uniform(np.log(0.2), np.log(4), m))
        r, v = rng.uniform(0.55, 1.0, m), (15 + 27 * w) * np.exp(rng.normal(0, 0.25, m))
        noise, fake, R, B = run(d["flux"].astype(np.float32), d["ivar"].astype(np.float32), z, w, r, v, 0.622, 0.982, 3.0, 1.5)
        np.savez(out / f.name, tid=d["tid"], noise=noise, fake=fake, inj=np.stack([z, w, r, v], 1), real=np.array(R).reshape(-1, 7), wrong=np.array(B).reshape(-1, 7))
        n += m
        if time.time() - t0 > float(os.environ.get("SEC", 1e9)):
            break
    print(part, n, "spectra", round(time.time() - t0), "s")


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]))
