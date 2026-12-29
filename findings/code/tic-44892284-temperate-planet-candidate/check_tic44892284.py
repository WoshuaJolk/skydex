#!/usr/bin/env python3
"""A separate test of the 13.74-day dips of the red dwarf TIC 44892284, starting from NASA's raw TESS images.

It shares no code with the search that found the dips.

Inputs
  TESS images   13 x 13 pixels around the star, sectors 4, 5, 31, 32 and 106 to 109, fetched from MAST's TESScut service
  gaia_looks.csv   the star's G-band readings published in Gaia DR4 (next to this file)
Method
  A "reading" is taken every 15 minutes: the light 1.2 to 6 hours before and after (straight line) minus the light within 0.75 hours.
  Every pixel gives its own reading. The pixels are combined with the weights that give the least noise, learned from all the
  other readings of the same sector, so that sky glow and pointing errors, which hit many pixels at once, cancel out.
  The star's image is a round spot, fitted to the average picture of each sector.
  Fixed rules: 5 x 5 pixels; stretches with more than twice the sector's lowest noise are left out; no single reading counts for
  more than 4.5 times its noise in the blind search.
Steps
  1. blind search for repeating dips, 2 to 20 days, and the same search on the readings turned upside down; both once with all
     readings and once without those less than a day from a break in observing, where TESS sees the most stray light
  2. the light lost in each predicted crossing, and halfway between crossings (a second dip there would betray a pair of stars)
     and the crossings that are more than a day from any break in observing (TESS circles the Earth in 13.7 days, nearly the period
     tested here, so a fault that comes back every orbit has to be ruled out)
  3. the same stack at every other start time
  4. Gaia: readings that fall inside a predicted crossing, and halfway
Writes results.json and phase_fold.csv next to this file. Needs numpy, scipy and astropy.

usage: python3 check_tic44892284.py [folder for the downloaded images]
"""
import csv, glob, io, json, os, sys, urllib.request, zipfile
import numpy as np
from astropy.io import fits
from scipy.special import erf

HERE = os.path.dirname(os.path.abspath(__file__))
RA, DEC, SECTORS = 63.406167, -25.939180, (4, 5, 31, 32, 106, 107, 108, 109)
URL = "https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra=%.6f&dec=%.6f&y=13&x=13&units=px&sector=%d"
BAD = 4 | 8 | 16 | 32 | 128 | 16384              # quality flags that rule a picture out
IN, NEAR, FAR = 0.75 / 24, 1.2 / 24, 6.0 / 24   # inside the dip; surroundings from NEAR to FAR (days)
STEP = 0.25 / 24


def rstd(x):
    x = np.asarray(x); x = x[np.isfinite(x)]
    return 1.4826 * np.median(np.abs(x - np.median(x)))


def load(folder, sector):
    """times (BJD - 2457000) and 13 x 13 pictures, averaged to 10 minutes"""
    f = glob.glob(os.path.join(folder, "tess-s%04d-*_astrocut.fits" % sector))
    if not f:
        z = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(URL % (RA, DEC, sector), timeout=300).read()))
        f = [os.path.join(folder, os.path.basename(n)) for n in z.namelist() if n.endswith(".fits")]
        open(f[0], "wb").write(z.read([n for n in z.namelist() if n.endswith(".fits")][0]))
    with fits.open(f[0]) as h:
        d = h[1].data
        ok = ((d["QUALITY"] & BAD) == 0) & (d["TIME"] > 0) & np.isfinite(d["FLUX"][:, 6, 6]) & (d["FLUX"][:, 6, 6] != 0)
        t, p = d["TIME"][ok].astype(float), d["FLUX"][ok].astype(float)
    b = np.floor((t - t[0]) * 144 + 1e-6).astype(int); _, i, n = np.unique(b, return_index=True, return_counts=True)
    keep = n >= max(1, int(round(600 / 86400 / np.median(np.diff(t)))) - 1)
    return (np.add.reduceat(t, i) / n)[keep], (np.add.reduceat(p, i, axis=0) / n[:, None, None])[keep]


def star_image(cx, cy, width):
    e = np.arange(14) - 0.5
    g = lambda c: 0.5 * (erf((e[1:] - c) / width / 2 ** 0.5) - erf((e[:-1] - c) / width / 2 ** 0.5))
    return np.outer(g(cy), g(cx))


def fit_star(p):
    """place, width and brightness of the star on the average picture"""
    m = np.median(p, axis=0); yy, xx = np.mgrid[:13, :13]
    y0, x0 = max(((m[a, b], a, b) for a in (5, 6, 7) for b in (5, 6, 7)))[1:]
    u = np.hypot(xx - x0, yy - y0) < 2.0; best = None
    for w in np.arange(0.55, 0.81, 0.05):
        for cx in x0 + np.arange(-0.5, 0.51, 0.1):
            for cy in y0 + np.arange(-0.5, 0.51, 0.1):
                g = star_image(cx, cy, w); q = np.linalg.lstsq(np.c_[g[u], np.ones(u.sum())], m[u], rcond=None)[0]
                e = np.sum((m[u] - q[0] * g[u] - q[1]) ** 2)
                if best is None or e < best[0]:
                    best = (e, cx, cy, w, q[0])
    return best[1:]


def reading_weights(t, good, moments):
    """for each moment the weights in time that turn a pixel's light into (surroundings - inside)"""
    W = np.zeros((len(moments), len(t)), "f4"); ok = np.zeros(len(moments), bool); step = np.median(np.diff(t))
    inside, side = 0.65 * 2 * IN / step, 0.65 * (FAR - NEAR) / step      # at least 65 % of the pictures that a complete record would have
    for j, c in enumerate(moments):
        a, b = np.searchsorted(t, [c - FAR, c + FAR]); x = t[a:b] - c; g = good[a:b]
        i, o = (np.abs(x) < IN) & g, (np.abs(x) > NEAR) & g
        if i.sum() < inside or (o & (x < 0)).sum() < side or (o & (x > 0)).sum() < side:
            continue
        L = np.linalg.pinv(np.c_[np.ones(o.sum()), x[o]]); w = np.zeros(b - a)
        w[o] = L[0] + L[1] * x[i].mean(); w[i] -= 1 / i.sum(); W[j, a:b] = w; ok[j] = True
    return W, ok


class Sector:
    def __init__(self, folder, s):
        self.s = s; self.t, p = load(folder, s); cx, cy, w, light = fit_star(p); g = star_image(cx, cy, w) * light
        yy, xx = np.mgrid[:13, :13]; med = np.median(p, axis=0); r = np.hypot(xx - cx, yy - cy)
        use = (np.abs(xx - round(cx)) <= 2) & (np.abs(yy - round(cy)) <= 2)
        sky = (r > 3.2) & (med <= np.median(med[r > 3.2])); bk = np.median(p[:, sky], axis=1)
        core = np.where(r < 2.2, g, 0); f = np.tensordot(p - med, core, axes=((1, 2), (0, 1))) / np.sum(core * g) - (bk - np.median(bk)) * core.sum() / np.sum(core * g)
        near = np.array([np.median(f[a:b]) for a, b in zip(np.searchsorted(self.t, self.t - 0.15), np.searchsorted(self.t, self.t + 0.15))])
        self.good = np.abs(f - near) < 4.5 * rstd(f - near)          # flares and cosmic rays: single 10-minute points, both signs
        X = np.vstack([p[:, use].T, bk]); self.X = X - np.median(X, axis=1, keepdims=True); self.pattern = np.r_[g[use], 0.0]
        self.grid = np.arange(self.t[0], self.t[-1], STEP); W, self.ok = reading_weights(self.t, self.good, self.grid); self.G = W @ self.X.T

    def learn(self, avoid=()):
        """weights of the pixels, learned from the readings at least an hour away from the moments under test"""
        far = self.ok.copy()
        for c in avoid:
            far &= np.abs(self.grid - c) > 1.5 / 24
        sc = np.array([rstd(x) for x in self.G[far].T]); Z = np.clip(self.G[far] / sc, -5, 5)
        K = 0.98 * Z.T @ Z / len(Z); K += 0.02 * np.eye(len(K)) * np.trace(K) / len(K)
        w = np.linalg.solve(K, self.pattern / sc); self.w = w / (w @ (self.pattern / sc)) / sc
        self.zero = np.median((self.G @ self.w)[far]); a = np.where(self.ok, self.G @ self.w - self.zero, np.nan)
        # noise of the readings within 1.5 days
        k = np.arange(0, len(self.grid), 24); q = np.where(far, a, np.nan); n = np.full(len(k), np.nan)
        for j, i in enumerate(k):
            v = q[np.abs(self.grid - self.grid[i]) < 1.5]; v = v[np.isfinite(v)]
            if len(v) > 60:
                n[j] = rstd(v)
        e = np.interp(self.grid, self.grid[k][np.isfinite(n)], n[np.isfinite(n)]); calm = e < 2 * np.nanpercentile(n, 10)
        return self.grid[self.ok & calm], a[self.ok & calm], e[self.ok & calm]

    def light(self):
        """light curve made with the learned weights (share of the star's light)"""
        return self.t[self.good], (self.w @ self.X)[self.good]


def readings(S, avoid=()):
    x = [s.learn(avoid) for s in S]
    return [np.concatenate(v) for v in zip(*x)] + [np.concatenate([np.full(len(a[0]), s.s) for a, s in zip(x, S)])]


def stack(R, P, T0):
    """weighted mean of the readings nearest to T0 + n P"""
    t, a, e, s = R; n = np.arange(np.floor((t[0] - T0) / P), np.ceil((t[-1] - T0) / P) + 1); c = T0 + n * P
    i = np.clip(np.searchsorted(t, c), 1, len(t) - 1); i = np.where(np.abs(t[i - 1] - c) < np.abs(t[i] - c), i - 1, i); k = np.abs(t[i] - c) < 0.2 / 24
    if k.sum() < 3:
        return np.nan, np.nan, []
    i, c = i[k], c[k]; w = 1 / e[i] ** 2
    return np.sum(w * a[i]) / w.sum(), w.sum() ** -0.5, [(int(s[j]), x, a[j], e[j]) for j, x in zip(i, c)]


def blind(R, sign=1, pmin=2.0, pmax=20.0, top=5):
    t, a, e, s = R; z = np.clip(sign * a / e, -4.5, 4.5); w = 1 / e ** 2; wa = z / e; t0 = t.min(); span = np.ptp(t)
    f = np.arange(1 / pmax, 1 / pmin, 1 / 24 / span / 4); best = np.zeros(len(f)); ph = np.zeros(len(f))
    for i, q in enumerate(f):
        nb = max(1, int(round(1 / q / STEP))); k = ((t - t0) * q % 1 * nb).astype(int)
        N = np.bincount(k, None, nb); v = np.where(N >= 3, np.bincount(k, wa, nb) / np.sqrt(np.maximum(np.bincount(k, w, nb), 1e-9)), 0)
        j = int(v.argmax()); best[i], ph[i] = v[j], (j + 0.5) / nb / q
    out = []; Rc = [t, z * e, e, s]
    for i in np.argsort(best)[::-1][:4000]:                       # sharpen the strongest ones, then keep the distinct periods
        if any(abs(f[i] * o[0] - 1) < 0.01 for o in out) or len(out) == 8 * top:
            continue
        P, T, b = 1 / f[i], t0 + ph[i], -9.
        for dP in np.linspace(-1, 1, 41) * 0.5 / 24 * P / span * 1.5:
            for dT in np.linspace(-0.5, 0.5, 17) / 24:
                m, er, _ = stack(Rc, P + dP, T + dT)
                if np.isfinite(m) and m / er > b:
                    b, keep = m / er, (P + dP, T + dT)
        out.append((keep[0], b, keep[1]))
    return sorted(out, key=lambda o: -o[1])[:top]


def far_from_breaks(R, S, days=1.0):
    """only the readings more than a day from the start and end of each unbroken stretch of observing"""
    t, a, e, s = R; k = np.ones(len(t), bool)
    for x in S:
        g = np.flatnonzero(np.diff(x.t) > 0.3); edge = np.r_[x.t[0], x.t[g], x.t[g + 1], x.t[-1]]; q = s == x.s
        k[q] &= np.abs(t[q][:, None] - edge).min(1) > days
    return [x[k] for x in R]


def main():
    folder = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "downloaded")
    os.makedirs(folder, exist_ok=True); S = [Sector(folder, s) for s in SECTORS]; out = {}
    R = readings(S); up, down = blind(R), blind(R, -1)
    print("1. blind search, 2 to 20 days: period and strength (mean dip over its error)")
    print("   dips        ", "  ".join("%.4f d %.1f" % o[:2] for o in up)); print("   upside down ", "  ".join("%.4f d %.1f" % o[:2] for o in down))
    Q = far_from_breaks(R, S); fu, fd = blind(Q), blind(Q, -1)
    print("   without the readings less than a day from a break in observing"); print("   dips        ", "  ".join("%.4f d %.1f" % o[:2] for o in fu)); print("   upside down ", "  ".join("%.4f d %.1f" % o[:2] for o in fd))
    out["blind_search_far_from_breaks"] = [dict(period_days=round(o[0], 4), strength=round(o[1], 2)) for o in fu]; out["blind_search_far_from_breaks_upside_down"] = [dict(period_days=round(o[0], 4), strength=round(o[1], 2)) for o in fd]
    out["blind_search"] = [dict(period_days=round(o[0], 4), strength=round(o[1], 2)) for o in up]; out["blind_search_upside_down"] = [dict(period_days=round(o[0], 4), strength=round(o[1], 2)) for o in down]
    P, _, T = up[0]
    # the clock: maximum of the stack around the best period
    PP, TT = P + np.linspace(-6e-4, 6e-4, 121), T + np.round((2881.4 - T) / P) * P + np.linspace(-0.06, 0.06, 65); Z = np.array([[(lambda m: m[0] / m[1])(stack(R, p, x)) for x in TT] for p in PP]); L = np.exp((np.nan_to_num(Z) ** 2 - np.nanmax(Z) ** 2) / 2); L /= L.sum()
    P, T = (L.sum(1) @ PP), (L.sum(0) @ TT); dP, dT = np.sqrt(L.sum(1) @ (PP - P) ** 2), np.sqrt(L.sum(0) @ (TT - T) ** 2)
    print("   clock: period %.5f +- %.5f days, a crossing at BJD %.4f +- %.4f" % (P, dP, T + 2457000, dT)); out["clock"] = dict(period_days=round(P, 5), period_error=round(dP, 5), mid_bjd=round(T + 2457000, 4), mid_error=round(dT, 4))
    tested = T + np.arange(-120, 120) * P; R = readings(S, np.r_[tested, tested + P / 2]); (a, ea, la), (h, eh, lh) = stack(R, P, T), stack(R, P, T + P / 2)
    off = np.arange(2.5 / 24, P - 2.5 / 24, STEP); off = off[np.abs(off - P / 2) > 2.5 / 24]; o = [stack(R, P, T + x) for x in off]; o = np.array([x[0] / x[1] for x in o if len(x[2]) >= 0.6 * len(la)])
    print("2. light lost, percent of the star's light")
    for name, m, e, l in (("crossings", a, ea, la), ("halfway", h, eh, lh)):
        print("   %-9s %d readings: %.2f +- %.2f  (%.1f)" % (name, len(l), 100 * m, 100 * e, m / e)); print("      " + "  ".join("%.2f: %+.2f+-%.2f" % (x[1] + 2457000, 100 * x[2], 100 * x[3]) for x in l))
        out[name] = dict(readings=len(l), dip_percent=round(100 * m, 3), error_percent=round(100 * e, 3), strength=round(m / e, 2), each=[dict(sector=x[0], bjd=round(x[1] + 2457000, 3), dip_percent=round(100 * x[2], 2), error_percent=round(100 * x[3], 2)) for x in l])
    m, e, l = stack(far_from_breaks(R, S), P, T)
    print("   crossings more than a day from any break: %d readings: %.2f +- %.2f  (%.1f)" % (len(l), 100 * m, 100 * e, m / e))
    out["crossings_far_from_breaks"] = dict(readings=len(l), dip_percent=round(100 * m, 3), error_percent=round(100 * e, 3), strength=round(m / e, 2), bjd=[round(x[1] + 2457000, 3) for x in l])
    d = (a - h) / np.hypot(ea, eh); share = np.mean(o >= h / eh)
    print("   the crossings are deeper than the halfway readings by %.1f times the error" % d)
    print("3. other start times: %d stacks, scatter %.2f, strongest %.1f; as strong as halfway or stronger: %.1f %%" % (len(o), rstd(o), o.max(), 100 * share))
    out["halfway"]["crossings_deeper_by_sigma"] = round(d, 1); out["other_start_times"] = dict(stacks=len(o), scatter=round(float(rstd(o)), 2), strongest=round(float(o.max()), 2), share_as_strong_as_halfway_percent=round(100 * float(share), 1))

    # Gaia passes over the star several times a day for a day or so, then not for weeks. The star's level wanders over months, so each
    # reading is compared with the median of the other readings within a day of it (at least three, all more than 1.2 hours from the moment).
    q = list(csv.DictReader(open(os.path.join(HERE, "gaia_looks.csv")))); t = np.array([float(x["bjd"]) for x in q]) - 2457000
    f, e = (np.array([float(x[k]) for x in q]) for k in ("g_flux", "g_flux_error")); g = np.full(len(t), np.nan); lev = g.copy()
    dist = np.abs((t - T + P / 2) % P - P / 2) * 24
    for i in range(len(t)):
        k = (np.abs(t - t[i]) < 1.0) & (dist > 1.2); k[i] = False
        if k.sum() >= 3:
            lev[i] = np.median(f[k]); g[i] = 100 * (f[i] / lev[i] - 1)
    e = 100 * e / f; usual = rstd(g[dist > 1.2])
    print("4. Gaia: %d readings, %d with a level; usual scatter %.2f %%; those within 1.5 hours of a predicted moment (a crossing lasts 1.75 hours)" % (len(t), np.isfinite(g).sum(), usual))
    out["gaia"] = dict(readings=len(t), with_level=int(np.isfinite(g).sum()), usual_scatter_percent=round(float(usual), 2), as_faint_as_minus_0_8_percent=int(np.sum(g < -0.8)))
    print("   readings more than 0.8 %% below their level: %d of %d" % (np.sum(g < -0.8), np.isfinite(g).sum()))
    for name, c in (("crossings", T), ("halfway", T + P / 2)):
        n = np.round((t - c) / P); x = (t - c - n * P) * 24; u = 24 * np.hypot(n * dP, dT); out["gaia"][name] = []
        for i in np.flatnonzero(np.abs(x) < 1.5):
            print("   %-9s BJD %.3f, %+.2f +- %.2f hours from the middle: light %+.2f +- %.2f %%" % (name, t[i] + 2457000, x[i], u[i], g[i], e[i]))
            out["gaia"][name].append(dict(bjd=round(t[i] + 2457000, 3), hours_from_middle=round(x[i], 2), clock_error_hours=round(u[i], 2), light_percent=round(g[i], 2) if np.isfinite(g[i]) else None, error_percent=round(e[i], 2)))

    # folded light curve for the plot: surroundings of every crossing (and halfway moment) levelled with a straight line
    with open(os.path.join(HERE, "phase_fold.csv"), "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["where", "hours_from_middle", "light_percent", "error_percent"])
        for name, l in (("crossings", la), ("halfway", lh)):
            H, F, V = [], [], []
            for s, c, _, er in l:
                tt, ff = [x for x in S if x.s == s][0].light(); x = (tt - c) * 24; k = np.abs(x) < 6; oo = k & (np.abs(x) > 1.2)
                y = ff[k] - np.polyval(np.polyfit(x[oo], ff[oo], 1), x[k]); H.append(x[k]); F.append(y); V.append(np.full(k.sum(), rstd(ff[oo] - np.polyval(np.polyfit(x[oo], ff[oo], 1), x[oo])) ** 2))
            H, F, V = map(np.concatenate, (H, F, V))
            for lo in np.arange(-5.125, 5.1, 0.25):
                k = (H >= lo) & (H < lo + 0.25); u = 1 / V[k]; w.writerow([name, round(lo + 0.125, 3), round(100 * np.sum(u * F[k]) / u.sum(), 3), round(100 * u.sum() ** -0.5, 3)])
    json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
