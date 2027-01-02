#!/usr/bin/env python3
"""The 0.394 s X-ray pulsar RX J0043.1+4112 in the Andromeda galaxy.

Needs Python 3 and numpy, nothing else. Run: python3 analyze.py   (about ten seconds)
It reads the tables beside it, prints every number of the entry and writes
spin_history.csv, the table behind the chart.

Photon times are seconds after the start of each visit (visits.csv, MJD), moved
to the centre of the Solar System. The weight is the chance that a photon comes
from this source and not from its neighbours or from the background.

Strength of a beat of frequency f in one visit:
    2 |sum w exp(2 pi i f t)|^2 / sum w^2
Noise gives 2 on average and follows chi-square with 2 degrees of freedom.
Strengths of several visits are added.
"""
import csv
import math
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DAY = 86400.0
REF = 57774.5      # MJD: zero of every time below (21 January 2017, 12:00)
F0 = 2.5352        # Hz: offsets of the beat are counted from here
P0 = 6432.93       # s: starting value of the orbit, 107 minutes


def read(name):
    with open(os.path.join(HERE, name)) as f:
        return list(csv.DictReader(f))


def photons(*names):
    a = [np.loadtxt(os.path.join(HERE, n), delimiter=",", skiprows=1) for n in names]
    return np.concatenate(a)


VIS = {int(r["visit"]): r for r in read("visits.csv")}


class Set:
    """All visits of one telescope, as one list of photons."""

    def __init__(self, *names):
        a = photons(*names)
        self.v = np.unique(a[:, 0]).astype(int)
        zero = np.array([(float(VIS[int(k)]["zero_mjd"]) - REF) * DAY for k in a[:, 0]])
        self.t, self.w = zero + a[:, 1], a[:, 2]
        self.i = np.searchsorted(a[:, 0], self.v)
        self.j = np.searchsorted(a[:, 0], self.v, side="right")
        self.mid = np.array([(self.t[i] + self.t[j - 1]) / 2 for i, j in zip(self.i, self.j)])
        self.len = np.array([self.t[j - 1] - self.t[i] for i, j in zip(self.i, self.j)])
        self.year = 2000.0 + (self.mid / DAY + REF - 51544.5) / 365.25
        self.w2 = np.array([(self.w[i:j] ** 2).sum() for i, j in zip(self.i, self.j)])

    def power(self, t, f, n, df):
        """Highest strength of every visit over f + m df, |m| <= n, and where it lies."""
        best = np.zeros(len(self.v))
        off = np.zeros(len(self.v))
        for k, (i, j) in enumerate(zip(self.i, self.j)):
            x = t[i:j] - self.mid[k]
            z = self.w[i:j] * np.exp(2j * np.pi * (((f[k] - n * df) * x) % 1.0))
            step = np.exp(2j * np.pi * df * x)
            s = np.empty(2 * n + 1)
            for m in range(2 * n + 1):
                s[m] = abs(z.sum()) ** 2
                z *= step
            m = int(s.argmax())
            best[k], off[k] = 2 * s[m] / self.w2[k], (m - n) * df
        return best, off


def emitted(t, p):
    """Take the orbit out. p = size (light-seconds), period (s), node (s after REF), growth (s/s)."""
    a, per, node, grow = p
    n = (t - node) / per - 0.5 * grow / per ** 2 * (t - node) ** 2
    return t - a * np.sin(2 * np.pi * n)


def simplex(fun, x0, step, rounds=260):
    """Nelder and Mead's search for a minimum."""
    x0, step = np.array(x0, float), np.array(step, float)
    s = [np.zeros(len(x0))] + [e for e in np.eye(len(x0))]
    f = [fun(x0 + q * step) for q in s]
    for _ in range(rounds):
        o = np.argsort(f)
        s, f = [s[k] for k in o], [f[k] for k in o]
        if f[-1] - f[0] < 0.01 and max(abs(s[-1] - s[0])) < 0.01:
            break
        c = np.mean(s[:-1], axis=0)
        r = 2 * c - s[-1]
        fr = fun(x0 + r * step)
        if fr < f[0]:
            e = 3 * c - 2 * s[-1]
            fe = fun(x0 + e * step)
            s[-1], f[-1] = (e, fe) if fe < fr else (r, fr)
        elif fr < f[-2]:
            s[-1], f[-1] = r, fr
        else:
            q = 0.5 * (c + (r if fr < f[-1] else s[-1]))
            fq = fun(x0 + q * step)
            if fq < min(fr, f[-1]):
                s[-1], f[-1] = q, fq
            else:
                s = [s[0]] + [0.5 * (s[0] + y) for y in s[1:]]
                f = [f[0]] + [fun(x0 + y * step) for y in s[1:]]
    k = int(np.argmin(f))
    return x0 + s[k] * step, f[k]


def line(x, y, e):
    """Straight line with errors; slope and value at x = 0."""
    return np.polyfit(x, y, 1, w=1 / e, cov="unscaled")


def chance(s, dof):
    """log10 of the chance that noise gives a summed strength of s (chi-square, even dof)."""
    h, n = s / 2, dof // 2
    lg = [k * math.log(h) - math.lgamma(k + 1) for k in range(n)]
    top = max(lg)
    return (-h + top + math.log(sum(math.exp(q - top) for q in lg))) / math.log(10)


def spin_error(strength, length):
    """1 sigma of a visit's beat (Hz), with 8 microhertz of wobble of the star added."""
    return np.hypot(np.sqrt(3.0 / strength) / (np.pi * length), 8e-6)


def main():
    xmm, cha = Set("xmm_photons_a.csv", "xmm_photons_b.csv"), Set("chandra_photons.csv")
    nus = Set("nustar_photons.csv")
    print(f"XMM-Newton: {len(xmm.v)} visits, {len(xmm.t)} photons, {xmm.w.sum():.0f} from the source, "
          f"{xmm.year.min():.1f} to {xmm.year.max():.1f}")
    print(f"Chandra: {len(cha.v)} visits, {len(cha.t)} photons, {cha.w.sum():.0f} from the source, "
          f"{cha.year.min():.1f} to {cha.year.max():.1f}")
    scale = [0.004, 0.002, 15.0, 1e-11]
    rng = np.random.default_rng(8)

    print("\n1. XMM-Newton alone")
    slope, at0 = 1.757e-12, 2.5352197 - F0          # start; replaced below by XMM-Newton's own line
    px = [0.13, P0, START_NODE, 5e-11]
    for _ in range(2):
        f = F0 + at0 + slope * xmm.mid
        px, v = simplex(lambda p: -xmm.power(emitted(xmm.t, p), f, 15, 2e-6)[0].sum(), px, scale)
        s, o = xmm.power(emitted(xmm.t, px), f, 60, 1e-6)
        g = s > 15
        (slope, at0), cov = line(xmm.mid[g], (f + o)[g] - F0, spin_error(s, xmm.len)[g])
    print(f"   orbit: size {px[0]:.4f} light-seconds, period {px[1]:.4f} s, node MJD {REF + px[2] / DAY:.5f}, "
          f"growth {px[3]:.2e} s/s; summed strength {-v:.1f} in {len(xmm.v)} visits")
    print(f"   spin line through {g.sum()} visits: {slope:.3e} Hz/s, {F0 + at0:.7f} Hz at MJD {REF}")
    xline = lambda t: F0 + at0 + slope * np.asarray(t)

    print("\n2. Chandra at exactly the beat and orbit that XMM-Newton predicts, nothing adjusted")
    tc = emitted(cha.t, px)
    at = lambda o, t=tc: cha.power(t, xline(cha.mid) + o, 0, 1e-6)[0]
    s = at(0.0)
    early = cha.year < 2017.1
    for name, q in (("2001 to 2024", early | ~early), ("2001 to 2012", early), ("2021 to 2024", ~early)):
        print(f"   {name}: {q.sum()} visits, strength {s[q].sum():.1f}, noise {2 * q.sum()}, "
              f"log10 chance {chance(s[q].sum(), 2 * int(q.sum())):.1f}")
    off = rng.uniform(0.002, 0.3, 600) * rng.choice([-1, 1], 600)
    wrong = np.array([at(o).sum() for o in off])
    print(f"   600 wrong beats: mean {wrong.mean():.1f}, highest {wrong.max():.1f}")
    print(f"   right beat with the orbit left in: {at(0.0, cha.t).sum():.1f}")

    print("\n3. Both telescopes together")
    fx, fc = xline(xmm.mid), xline(cha.mid)
    both = lambda p: -(xmm.power(emitted(xmm.t, p), fx, 15, 2e-6)[0].sum()
                       + cha.power(emitted(cha.t, p), fc, 15, 2e-6)[0].sum())
    pj, v = simplex(both, px, scale)
    step = np.array([0.0015, 0.0012, 8.0, 4e-12])
    e = np.eye(4)
    fun = lambda q: -both(pj + q * step)
    h = np.zeros((4, 4))
    up, dn = [fun(k) for k in e], [fun(-k) for k in e]
    for i in range(4):
        h[i, i] = up[i] + dn[i] + 2 * v
        for j in range(i):
            h[i, j] = h[j, i] = (fun(e[i] + e[j]) - fun(e[i] - e[j]) - fun(e[j] - e[i]) + fun(-e[i] - e[j])) / 4
    err = np.sqrt(np.diag(np.linalg.inv(-h / 2))) * step
    p0, v0 = min((simplex(lambda q: both([q[0], q[1], q[2], 0.0]), [0.13, per, pj[2] + d], scale[:3])
                  for per in (P0 - 0.010, P0) for d in (-60.0, 60.0)), key=lambda q: q[1])
    print(f"   size {pj[0]:.4f} +- {err[0]:.4f} light-seconds")
    print(f"   period {pj[1]:.4f} +- {err[1]:.4f} s")
    print(f"   node MJD {REF + pj[2] / DAY:.5f} +- {err[2] / DAY:.5f}")
    print(f"   growth ({pj[3] * 1e11:.2f} +- {err[3] * 1e11:.2f})e-11 s/s")
    print(f"   summed strength {-v:.1f}; best orbit of constant length {-v0:.1f}")

    fm = 4 * math.pi ** 2 * pj[0] ** 3 / (GMSUN * pj[1] ** 2)
    fme = 3 * err[0] / pj[0] * fm
    print(f"   mass function ({fm * 1e4:.2f} +- {fme * 1e4:.2f})e-4 solar masses")
    for tilt in (90, 60, 30):
        m = 0.1
        for _ in range(60):
            m = (fm * (1.4 + m) ** 2) ** (1 / 3) / math.sin(math.radians(tilt))
        print(f"   partner for a neutron star of 1.4 solar masses, orbit tilted {tilt} degrees: {m:.3f} solar masses")

    print("\n4. Spin, visit by visit")
    rows = []
    for name, d in (("XMM-Newton", xmm), ("Chandra", cha)):
        s, o = d.power(emitted(d.t, pj), xline(d.mid), 60, 1e-6)
        g = (s > 15) | ((d.year > 2020) & (s > 9))
        rows += [(name, *r) for r in zip(d.mid[g], (xline(d.mid) + o)[g], spin_error(s, d.len)[g], d.year[g], s[g])]
    x, y, q = (np.array([r[k] for r in rows]) for k in (1, 2, 3))
    keep = np.ones(len(x), bool)
    for _ in range(8):
        c, cov = line(x[keep], y[keep] - F0, q[keep])
        new = abs((y - F0 - np.polyval(c, x)) / q) < 4
        if (new == keep).all():
            break
        keep = new
    fit = lambda t: F0 + np.polyval(c, t)
    print(f"   {keep.sum()} visits: spin-up ({c[0] * 1e12:.4f} +- {math.sqrt(cov[0, 0]) * 1e12:.4f})e-12 Hz/s, "
          f"time scale {fit(0.0) / c[0] / DAY / 365.25:.0f} years")
    gm, p1 = 1.4 * GMSUN * LIGHT ** 3, 1 / fit(0.0)                       # cm^3 / s^2, s
    rco = (gm * p1 ** 2 / (4 * math.pi ** 2)) ** (1 / 3)
    need = 2 * math.pi * 1e45 * c[0] / math.sqrt(gm * rco)                # g / s
    print(f"   this spin-up needs at least {need:.1e} g/s of infalling gas, {gm * need / 1e6:.1e} erg/s "
          f"(1.4 solar masses, 10 km, moment of inertia 1e45 g cm2)")
    print(f"   X-ray power at {DISTANCE:.0f} kpc for {FLUX:.2e} erg/s/cm2: {4 * math.pi * (DISTANCE * 3.0857e21) ** 2 * FLUX:.2e} erg/s")
    s, o = xmm.power(emitted(xmm.t, pj), fit(xmm.mid), 15, 1e-6)
    q = s > 15
    depth = math.sqrt(2 * (s[q].sum() - 2 * q.sum()) / xmm.w2[q].sum())
    print(f"   half the swing of the beat (XMM-Newton, {q.sum()} visits): {depth:.2f} of the mean brightness")
    for year in (2000.5, 2017.05, 2024.7):
        t = ((year - 2000.0) * 365.25 + 51544.5 - REF) * DAY
        print(f"   {year}: one turn in {1 / fit(t):.6f} s on the line")
    k = [r for r in rows if r[0] == "XMM-Newton" and abs(r[4] - 2017.05) < 0.06]
    w = np.array([1 / r[3] ** 2 for r in k])
    f17 = (w * np.array([r[2] for r in k])).sum() / w.sum()
    print(f"   measured in January 2017 ({len(k)} visit{'s' * (len(k) > 1)}): {1 / f17:.6f} +- {w.sum() ** -0.5 / f17 ** 2:.6f} s")

    print("\n5. NuSTAR, 3 to 12 keV: highest strength within 20 microhertz of the line")
    tn = emitted(nus.t, pj)
    s, o = nus.power(tn, fit(nus.mid), 20, 1e-6)
    off = rng.uniform(0.003, 0.2, 2000) * rng.choice([-1, 1], 2000)
    wrong = np.array([nus.power(tn, fit(nus.mid) + z, 20, 1e-6)[0] for z in off])
    for k, n in enumerate(nus.v):
        print(f"   {VIS[int(n)]['date']}: {nus.j[k] - nus.i[k]} photons, strength {s[k]:.1f} at {o[k] * 1e6:+.0f} microhertz; "
              f"{(wrong[:, k] >= s[k]).sum()} of 2,000 wrong beats reach that")

    print("\n6. The orbit's clock: shift against an orbit of constant length")
    clock = read("orbit_clock.csv")
    for how in ("beat", "dimming", "both"):
        r = [z for z in clock if how in ("both", z["method"])]
        x = np.array([float(z["year"]) - 2009.0 for z in r])
        y, q = (np.array([float(z[k]) for z in r]) for k in ("shift_s", "error_s"))
        c2, cv = np.polyfit(x, y, 2, w=1 / q, cov="unscaled")
        kk = 2 * P0 / (365.25 * DAY) ** 2
        print(f"   {how}: growth ({c2[0] * kk * 1e11:.2f} +- {math.sqrt(cv[0, 0]) * kk * 1e11:.2f})e-11 s/s, "
              f"time scale {P0 / (c2[0] * kk) / DAY / 365.25 / 1e6:.2f} million years")

    print("\n7. The chart: highest peak anywhere between 2.5342 and 2.5358 Hz")
    out = []
    s, o = xmm.power(emitted(xmm.t, px), np.full(len(xmm.v), 2.5350), 400, 2e-6)
    for k in np.where(s > 20)[0]:
        fr = 2.5350 + o[k]
        out.append([xmm.year[k], 1000 / fr, 1000 * spin_error(s[k], xmm.len[k]) / fr ** 2, "", ""])
    miss = [1000 * (q[1] / 1000 - 1 / xline(((q[0] - 2000.0) * 365.25 + 51544.5 - REF) * DAY)) for q in out]
    print(f"   XMM-Newton: {len(out)} of {len(xmm.v)} visits above 20; farthest from the line {max(map(abs, miss)) * 1000:.1f} microseconds")
    grid = np.arange(-400, 401) * 2e-6
    tot = np.array([cha.power(tc, xline(cha.mid) + z, 0, 1e-6)[0] for z in grid])
    for a, b in ((2001, 2005.95), (2006, 2008.3), (2008.4, 2010.4), (2010.6, 2012.8), (2021, 2025)):
        q = (cha.year > a) & (cha.year < b)
        u = tot[:, q].sum(1)
        m, second = int(u.argmax()), np.sort(u[abs(grid - grid[u.argmax()]) > 40e-6])[-1]
        yr = (cha.year[q] * tot[m][q]).sum() / tot[m][q].sum()
        t = ((yr - 2000.0) * 365.25 + 51544.5 - REF) * DAY
        out.append([yr, "", "", 1000 / (xline(t) + grid[m]), ""])
        print(f"   Chandra {cha.year[q].min():.1f} to {cha.year[q].max():.1f}: {q.sum()} visits, strength {u[m]:.1f} at "
              f"{grid[m] * 1e6:+.0f} microhertz from XMM-Newton's line, next highest {second:.1f}, noise {2 * q.sum()}")
    for year in np.arange(2000, 2025.1, 1.0):
        out.append([year, "", "", "", 1000 / xline(((year - 2000.0) * 365.25 + 51544.5 - REF) * DAY)])
    with open(os.path.join(HERE, "spin_history.csv"), "w", newline="") as f:
        wr = csv.writer(f)
        wr.writerow(["year", "xmm_newton_ms", "error_ms", "chandra_ms", "line_ms"])
        for r in sorted(out, key=lambda q: q[0]):
            wr.writerow([f"{r[0]:.3f}"] + [f"{q:.5f}" if q != "" else "" for q in r[1:]])
    print("   written: spin_history.csv")


START_NODE = 2503.0       # s after REF: node from our search over all phases of the orbit
GMSUN = 4.925490947e-6    # s: mass of the Sun times G / c^3
LIGHT = 2.99792458e10     # cm / s
FLUX = 1.91e-13           # erg/s/cm2, 0.2 to 12 keV: mean of the XMM-Newton pipeline source lists
DISTANCE = 776.0          # kpc: Andromeda galaxy

if __name__ == "__main__":
    main()
