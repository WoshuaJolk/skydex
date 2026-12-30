"""The fits of more_fits.py once more, by the writer of the page, with a program of its own that was written before looking at the other one.
more_fits_again.py EXAM.npz PRACTICE.npz star_motions.csv OUT.csv   (the two .npz come from residuals.py and are too large for this folder)
Distance = shift - part * star motion * (year - since) [+ clock error * speed of the asteroid].
What differs from more_fits.py: exact borders of the parts of the sky (HEALPix), another weight for positions far off (Cauchy, for each direction alone, with the scatter of each telescope), more rounds."""
import csv, sys, numpy as np
EXAM, PRACTICE, MOTIONS, OUT = sys.argv[1:5]
A5 = ("T05", "T08", "M22", "W68", "R17"); NAME = {"U": "Gaia 1", "V": "Gaia 2", "X": "Gaia 3"}
M = np.zeros((768, 2), "f4")
for r in csv.DictReader(open(MOTIONS)): M[int(r["cell"])] = float(r["motion_east_mas_per_year"]), float(r["motion_north_mas_per_year"])
Z = np.load(EXAM); CODE, CAT = Z["code"], Z["cat"]; FRESH = ~np.isin(Z["number"], np.unique(np.load(PRACTICE)["number"]))

def cell(ra, dec, n=8):
    """part of the sky (HEALPix, nested order), radians"""
    z = np.sin(dec); a = np.abs(z); t = (ra / (np.pi / 2)) % 4; o = np.empty(len(ra), "i4"); mix = lambda f, x, y: f * n * n + sum(((x >> b & 1) << 2 * b) + ((y >> b & 1) << 2 * b + 1) for b in range(3))
    e = a <= 2 / 3; u, v = n * (.5 + t[e]), .75 * n * z[e]; p, m = np.floor(u - v).astype(int), np.floor(u + v).astype(int); q, r = p // n, m // n
    o[e] = mix(np.where(q == r, q % 4 + 4, np.where(q < r, q % 4, r % 4 + 8)), m % n, n - 1 - p % n)
    e = ~e; q = np.minimum(t[e].astype(int), 3); g = t[e] - q; s = n * np.sqrt(3 * (1 - a[e])); p, m = np.minimum((g * s).astype(int), n - 1), np.minimum(((1 - g) * s).astype(int), n - 1); up = z[e] >= 0
    o[e] = mix(np.where(up, q, q + 8), np.where(up, n - 1 - m, p), np.where(up, n - 1 - p, m)); return o

def load(codes, letter):
    k = np.nonzero(FRESH & np.isin(CODE, [c.encode() for c in codes]) & (CAT == letter.encode()))[0]; k = k[np.hypot(Z["dra"][k], Z["dde"][k]) < 1500]
    d = {c: Z[c][k].astype("f4") for c in ("dra", "dde", "vra", "vde")}; d["number"] = np.unique(Z["number"][k], return_inverse=True)[1].astype("i4")
    d["t"] = (2000 + (Z["jd"][k] - 2451545) / 365.25).astype("f8"); d["cell"] = cell(Z["ra"][k], Z["dec"][k]); d["tel"] = np.unique(CODE[k], return_inverse=True)[1].astype("i4"); return d

def fit(d, own="telescope", clock=False, sides=(0, 1), since=2015.5):
    g = {"telescope": d["tel"], "part": d["tel"] * 768 + d["cell"], "year": d["tel"] * 40 + np.floor(d["t"] - 2000).astype(int)}[own]; g = np.unique(g, return_inverse=True)[1].astype("i4"); G, K, n = g.max() + 1, d["tel"].max() + 1, 1 + clock
    y = [d[("dra", "dde")[j]] for j in sides]; X = [[-M[d["cell"], j] * (d["t"] - since).astype("f4")] + ([d[("vra", "vde")[j]]] if clock else []) for j in sides]; w = [np.ones(len(g), "f4") for _ in sides]; old = np.zeros(n)
    for step in range(40):
        H, b, R, S = np.zeros((n, n)), np.zeros(n), [], np.zeros((d["number"].max() + 1, n)); xs = []
        for i in range(len(sides)):
            s = np.bincount(g, w[i], G); off = lambda v: (v - (np.bincount(g, w[i] * v, G) / s)[g]).astype("f4"); x = [off(v) for v in X[i]]; r = off(y[i]); xs.append(x); R.append(r)
            for a in range(n):
                b[a] += np.sum(x[a] * w[i] * r, dtype="f8")
                for c in range(n): H[a, c] += np.sum(x[a] * w[i] * x[c], dtype="f8")
        p = np.linalg.solve(H, b); R = [r - sum(q * v for q, v in zip(p, x)) for r, x in zip(R, xs)]
        if np.abs(p - old).max() < 1e-5: break
        old = p
        for i, r in enumerate(R): s = np.array([1.4826 * np.median(np.abs(r[d["tel"] == k])) for k in range(K)])[d["tel"]]; w[i] = (1 / (1 + (r / (2.385 * s)) ** 2)).astype("f4")
    for i, r in enumerate(R):
        for a in range(n): S[:, a] += np.bincount(d["number"], xs[i][a] * w[i] * r, len(S))
    B = np.linalg.inv(H); return p, np.sqrt(np.diag(B @ (S.T @ S) @ B))

out = csv.writer(open(OUT, "w", newline=""), lineterminator="\n"); out.writerow("test telescopes star_list positions asteroids part_missing error clock_error_s its_error_s".split())
def line(test, c, l, d=None, until=None, **q):
    d = load(c, l) if d is None else d
    if until: d = {a: v[k] for k in [d["t"] < until] for a, v in d.items()}
    p, e = fit(d, **q); out.writerow([test, " ".join(c), NAME[l], len(d["t"]), len(np.unique(d["number"])), "%.3f" % p[0], "%.3f" % e[0], *("%.2f" % v for v in (*p[1:], *e[1:]))])
for c, l in ((("T05", "T08"), "U"), (A5, "V"), (("G96",), "U"), (("G96",), "V"), (("F51", "F52"), "U"), (("F51", "F52"), "X"), (("V00",), "V")): line("by star list", c, l)
for c, l in ((("F51",), "U"), (("F52",), "U"), (("F51",), "X"), (("F52",), "X"), *(((c,), "V") for c in A5)): line("by star list, single telescope", c, l)
for c in (("T05", "T08"), ("G96",), ("F51", "F52"), ("F51",), ("F52",)): line("by star list, counted from 2015.0", c, "U", since=2015.0)
for c in A5: line("clock error left free", (c,), "V", clock=True)
d = load(A5, "V")
line("own shift for each telescope and year", A5, "V", d, own="year"); line("own shift for each telescope and part of the sky", A5, "V", d, own="part")
line("east only", A5, "V", d, sides=(0,)); line("north only", A5, "V", d, sides=(1,)); line("until January 2020, while Gaia still measured the asteroids", A5, "V", d, until=2020.05)
