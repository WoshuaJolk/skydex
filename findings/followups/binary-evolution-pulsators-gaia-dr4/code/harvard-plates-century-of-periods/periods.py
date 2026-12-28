"""Pulsation periods of V1047 Cas and V0739 Pup on Harvard plates (DASCH DR7), against ASAS-SN g of 2018-2026.

    uv run --with numpy,pandas python periods.py     # about two minutes; reads only the csv files beside it

One window of years gets one constant period: least squares with two harmonics and a free zero point for every plate
series (or camera), trial periods within 30 s of the reference. "Gain" is the drop in chi-square, scaled to the scatter.
The error is the larger of two: the scatter when whole nights are resampled, and the scatter of the period found when a
wave of constant period is planted on shuffled magnitudes at the same plate times. Neither includes the star's own
wandering inside the window.
"""
import json
from pathlib import Path
import numpy as np
import pandas as pd

H = Path(__file__).resolve().parent
NAME = dict(v1047cas="V1047 Cas", v0739pup="V0739 Pup", tsex="T Sex", sxuma="SX UMa", tvboo="TV Boo")
START = dict(v1047cas=0.3344056, v0739pup=0.3357121, tsex=0.324698, sxuma=0.3071178, tvboo=0.3125609)  # only the centre of the search
BLOCKS = ((1880, 1922), (1922, 1954), (1954, 1995))
WINDOWS = dict(v1047cas=((1895, 1910), (1910, 1922), (1922, 1930), (1930, 1938), (1938, 1946), (1946, 1954), (1963, 1980), (1980, 1991)),
               v0739pup=((1895, 1910), (1910, 1922), (1922, 1930), (1930, 1938), (1938, 1946), (1946, 1954), (1980, 1991)))
WINDOWS["tsex"] = WINDOWS["v1047cas"]
year = lambda t: 2000 + (t - 2451544.5) / 365.25


def read(kind, star):
    d = pd.read_csv(H / f"{kind}_{star}.csv")
    mag, grp, floor = ("blue_mag", "series", 0.10) if kind == "plates" else ("mag", "camera" if kind == "asassn" else "dataset", 0.02)
    return pd.DataFrame(dict(t=d.bjd_tdb, m=d[mag], g=d[grp].astype(str), e=np.hypot(d.err, floor), y=year(d.bjd_tdb), band=d.get("band", "-")))


def cut(d, a, b, least=8):
    """rows of the years a to b, from series (or cameras) with enough rows there"""
    d = d[(d.y >= a) & (d.y < b)]
    return d[d.g.map(d.g.value_counts()) >= least]


def gain(d, P, shifts, Y=None):
    """chi-square gain for each trial shift (s) of the period; Y may hold several magnitude columns"""
    t, w = d.t.to_numpy(), 1 / d.e.to_numpy()
    u = t - t.mean()
    Q = np.linalg.qr((d.g.to_numpy()[:, None] == np.unique(d.g)[None, :]) * w[:, None])[0]
    Y = (d.m.to_numpy()[:, None] if Y is None else Y) * w[:, None]
    Y = Y - Q @ (Q.T @ Y)
    G = np.empty((len(shifts), Y.shape[1]))
    for i, s in enumerate(shifts):
        a = 2 * np.pi * u / (P + s / 86400)
        X = np.c_[np.cos(a), np.sin(a), np.cos(2 * a), np.sin(2 * a)] * w[:, None]
        X -= Q @ (Q.T @ X)
        q = np.linalg.qr(X)[0]
        G[i] = ((q.T @ Y) ** 2).sum(0)
    return G / (((Y**2).sum(0) - G.max(0)) / (len(t) - Q.shape[1] - 4))


def measure(d, P, half=30, seed=1, boots=40):
    """best shift (s), its error, gain, best separate peak"""
    s = np.arange(-half, half + 0.05, 0.1)
    g = gain(d, P, s)[:, 0]
    fine = s[g.argmax()] + np.arange(-0.1, 0.101, 0.01)
    f = gain(d, P, fine)[:, 0]
    best = fine[f.argmax()]
    far = np.where(abs(s - best) > 2, g, -1)
    rng, night = np.random.default_rng(seed), np.unique(np.floor(d.t + 0.5), return_inverse=True)[1]
    rows = [np.flatnonzero(night == k) for k in range(night.max() + 1)]
    near = best + np.arange(-1.5, 1.51, 0.05)
    b = [near[gain(d.iloc[np.concatenate([rows[k] for k in rng.integers(0, len(rows), len(rows))])], P, near)[:, 0].argmax()] for _ in range(boots)]
    return best, np.std(b), f.max(), s[far.argmax()], far.max()


def scrambled(d, P, n=300, seed=1):
    """highest gain anywhere in the search range among n copies with magnitudes shuffled inside each series"""
    rng, m, g = np.random.default_rng(seed), d.m.to_numpy(), d.g.to_numpy()
    Y = np.tile(m[:, None], (1, n))
    for s in np.unique(g):
        i = np.flatnonzero(g == s)
        for j in range(n):
            Y[i, j] = m[rng.permutation(i)]
    return gain(d, P, np.arange(-30, 30.01, 0.2), Y).max()


def planted(d, P, shift, n=30, seed=5):
    """scatter of the shift found for a wave of constant period planted on shuffled magnitudes"""
    rng, m, g, got = np.random.default_rng(seed), d.m.to_numpy(), d.g.to_numpy(), []
    a = 2 * np.pi * (((d.t.to_numpy() - 2459361.1) / (P + shift / 86400)) % 1)
    s = np.arange(-6, 6.01, 0.1)
    for _ in range(n):
        z = m.copy()
        for k in np.unique(g):
            i = np.flatnonzero(g == k)
            z[i] = z[rng.permutation(i)]
        got.append(s[gain(d, P, s, (z + 0.16 * np.cos(a) + 0.045 * np.cos(2 * a + 1))[:, None])[:, 0].argmax()])
    return float(np.std(got))


def tail(d, P, n=400, seed=3):
    """middle 68% and full scatter of the shift when nights, or years, are resampled and 6 s to either side are searched"""
    rng, s, out = np.random.default_rng(seed), np.arange(-6, 6.01, 0.1), []
    for key in (np.floor(d.t + 0.5), np.floor(d.y)):
        k = np.unique(key, return_inverse=True)[1]
        rows = [np.flatnonzero(k == j) for j in range(k.max() + 1)]
        b = [s[gain(d.iloc[np.concatenate([rows[j] for j in rng.integers(0, len(rows), len(rows))])], P, s)[:, 0].argmax()] for _ in range(n)]
        out.append((*np.percentile(b, [16, 84]), np.std(b), 100 * np.mean(np.array(b) <= 0)))
    return out


def third_body(dP, P, years, m=1.5):
    """least companion mass (Msun) if the change were a circular orbit seen over half a turn; m = mass of the known pair"""
    dv = dP / 86400 / P * 299792.458
    f = 1.0361e-7 * (dv / 2) ** 3 * 2 * years * 365.25
    x = np.linspace(0.1, 500, 200000)
    return dv, x[np.argmax(x**3 / (x + m) ** 2 > f)]


out = {}
for star, P0 in START.items():
    print(f"\n== {NAME[star]}")
    z, o = 0.0, dict(blocks=[], windows=[], modern=[])
    if (H / f"asassn_{star}.csv").exists():
        A = read("asassn", star)
        G = cut(A[A.band == "g"], 2017, 2028)
        z = measure(G, P0, 10)[0]
        print(f"ASAS-SN g {G.y.min():.1f}-{G.y.max():.1f}: period now {P0 + z / 86400:.7f} d (n = {len(G)}); shifts below are seconds longer than this")
        for band, a, b in (("V", 2014.5, 2019), ("g", 2017, 2022.5), ("g", 2022.5, 2028)):
            x = cut(A[A.band == band], a, b)
            r = measure(x, P0, 10)
            o["modern"].append((float(x.y.mean()), float(r[0] - z), float(r[1]), float(x.y.min()), float(x.y.max())))
            print(f"   ASAS-SN {band} {x.y.min():.1f}-{x.y.max():.1f}: {r[0] - z:+.2f} +- {r[1]:.2f} s")
    if star == "v0739pup":
        x = cut(read("asas3", star), 2000, 2010)
        r = measure(x, P0, 10)
        o["modern"].insert(0, (float(x.y.mean()), float(r[0] - z), float(r[1]), float(x.y.min()), float(x.y.max())))
        print(f"   ASAS-3 V {x.y.min():.1f}-{x.y.max():.1f}: {r[0] - z:+.2f} +- {r[1]:.2f} s (n = {len(x)})")
    D = read("plates", star)
    for a, b in BLOCKS:
        x = cut(D, a, b)
        r = list(measure(x, P0))
        r[1] = max(r[1], planted(x, P0, z))
        o["blocks"].append((float(x.y.mean()), float(r[0] - z), float(r[1]), float(x.y.min()), float(x.y.max())))
        print(f"plates {x.y.min():.0f}-{x.y.max():.0f} (mean {x.y.mean():.1f}, n = {len(x)}): {r[0] - z:+.2f} +- {r[1]:.2f} s, period {P0 + r[0] / 86400:.7f} d; gain {r[2]:.0f}, next peak {r[4]:.0f} at {r[3] - z:+.1f} s, best of 300 scrambles {scrambled(x, P0):.0f}", flush=True)
    for a, b in WINDOWS.get(star, ()):
        x = cut(D, a, b, 6)
        r = list(measure(x, P0, 10))
        r[1] = max(r[1], planted(x, P0, z))
        o["windows"].append((float(x.y.mean()), float(r[0] - z), float(r[1]), float(x.y.min()), float(x.y.max())))
        print(f"   {a}-{b} (mean {x.y.mean():.1f}, n = {len(x)}): {r[0] - z:+.2f} +- {r[1]:.2f} s, gain {r[2]:.0f}, next {r[4]:.0f}")
    k = o["blocks"]
    print(f"change on the plates, {k[0][0]:.0f} to {k[2][0]:.0f}: {k[2][1] - k[0][1]:+.2f} s")
    if star in ("v1047cas", "v0739pup"):
        now = float(G.y.mean())
        rate = 0.105 if star == "v1047cas" else 0.121  # ASAS-SN g 2018-2026, Joshua Wolk's follow-up of 2026-12-19
        print(f"a steady -{rate} s/yr, carried back from {now:.1f} to {k[0][0]:.1f}, would give {rate * (now - k[0][0]):+.1f} s")
        print("as a third body: %.0f km/s and at least %.0f solar masses" % third_body(k[0][1], P0, now - k[0][0]))
        n = pd.read_csv(H / f"plates_{star}.csv").plate.str[-1].astype(int).to_numpy() % 2 == 0
        for a, b in BLOCKS:
            print(f"   {a}-{b}: even plates {measure(cut(D[n], a, b, 5), P0, 10, boots=2)[0] - z:+.2f} s, odd plates {measure(cut(D[~n], a, b, 5), P0, 10, boots=2)[0] - z:+.2f} s")
    if star == "v0739pup":
        x = cut(D[(D.y < 1925) | (D.y >= 1928)], 1922, 1954)
        print(f"   1922-1954 without 1925-1927 (the southern telescopes moved from Peru to South Africa): {measure(x, P0, 10, boots=2)[0] - z:+.2f} s")
        for what, (lo, hi, sd, share) in zip(("nights", "years"), tail(cut(D, 1954, 1995), P0 + z / 86400)):
            print(f"   1954-1995, {what} resampled, wide search: middle 68% {lo:+.1f} to {hi:+.1f} s, full scatter {sd:.2f} s, {share:.0f}% at or below today's period")
    out[star] = o
json.dump(out, open(H / "periods.json", "w"), indent=0)
