"""Afterwards, by the reader of the page, with a fit of its own: the part of the star motion that is missing, by star list, and with other causes left free.
more_fits.py EXAM.npz PRACTICE.npz star_motions.csv OUT.csv   (the two .npz come from residuals.py and are too large for this folder)
Distance = shift - part * star motion * (year - 2015.5) [+ clock error * speed of the asteroid]. For Gaia's first list also counted from 2015.0, the year for which its places hold. Far ones count less, each asteroid counts once for the error."""
import csv, sys, numpy as np
E = np.load(sys.argv[1]); keep = ~np.isin(E["number"], np.unique(np.load(sys.argv[2])["number"])) & (np.hypot(E["dra"], E["dde"]) < 1500)
z = {c: E[c][keep] for c in ("number", "jd", "dra", "dde", "vra", "vde", "ra", "dec", "code", "cat")}; S = np.genfromtxt(sys.argv[3], delimiter=",", skip_header=1)
vec = lambda a, d: np.stack([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)], 1); C = vec(np.radians(S[:, 1]), np.radians(S[:, 2])); u = vec(z["ra"], z["dec"])
cell = np.concatenate([(u[i:i + 5000] @ C.T).argmax(1) for i in range(0, len(u), 5000)]); M = S[cell][:, 3:5]; T = 2000 + (z["jd"] - 2451545) / 365.25 - 2015.5; month = np.floor((z["jd"] - 2451544.5) / 365.25 * 12).astype(int)
def off(x, g, w): s = np.bincount(g, w); s[s == 0] = 1; return x - (np.bincount(g, w * x) / s)[g]
def fit(k, own="telescope", clock=False, sides=(0, 1), since=2015.5):
    t = np.unique(z["code"][k], return_inverse=True)[1]; g = {"telescope": t, "part": t * 768 + cell[k], "year": t * 40 + np.floor(T[k] + 20).astype(int)}[own]; g = np.unique(g, return_inverse=True)[1]; w = np.ones(k.sum())
    r = [z["dra"][k], z["dde"][k]]; X = [np.stack([-M[k, j] * (T[k] + 2015.5 - since)] + ([z[("vra", "vde")[j]][k]] if clock else []), 1) for j in (0, 1)]
    for _ in range(8):
        Y = {j: off(r[j], g, w) for j in sides}; Z = {j: np.stack([off(x, g, w) for x in X[j].T], 1) for j in sides}; A = sum(Z[j].T @ (Z[j] * w[:, None]) for j in sides); p = np.linalg.solve(A, sum(Z[j].T @ (w * Y[j]) for j in sides))
        h = np.sqrt(sum((Y[j] - Z[j] @ p) ** 2 for j in sides)); s = np.sqrt(np.median(h ** 2) / (1.386 if len(sides) == 2 else .4549)); w = np.where(h > 6 * s, 0, np.minimum(1, 2 * s / np.maximum(h, 1e-9)))
    f = sum(Z[j] * (w * (Y[j] - Z[j] @ p))[:, None] for j in sides); i = np.unique(z["number"][k], return_inverse=True)[1]; Q = np.stack([np.bincount(i, c) for c in f.T], 1); B = np.linalg.inv(A); return p, np.sqrt(np.diag(B @ (Q.T @ Q) @ B)), i.max() + 1
A5 = ("T05", "T08", "M22", "W68", "R17"); is_ = lambda c, l, more=True: np.isin(z["code"], [x.encode() for x in c]) & np.isin(z["cat"], [x.encode() for x in l]) & more; name = {"U": "Gaia 1", "V": "Gaia 2", "X": "Gaia 3"}
out = csv.writer(open(sys.argv[4], "w", newline=""), lineterminator="\n"); out.writerow("test telescopes star_list first_month last_month positions asteroids part_missing error clock_error_s its_error_s".split())
def line(test, c, l, more=True, **q):
    k = is_(c, l, more); p, e, n = fit(k, **q); a = ["%d-%02d" % (2000 + m // 12, m % 12 + 1) for m in (month[k].min(), month[k].max())]
    out.writerow([test, " ".join(c), name[l], *a, k.sum(), n, *("%.3f" % v for v in (p[0], e[0])), *("%.2f" % v for v in (p[1:].tolist() + e[1:].tolist()))])
for c, l in ((("T05", "T08"), "U"), (A5, "V"), (("G96",), "U"), (("G96",), "V"), (("F51", "F52"), "U"), (("F51", "F52"), "X"), (("V00",), "V")): line("by star list", c, l)
for c, l in ((("F51",), "U"), (("F52",), "U"), (("F51",), "X"), (("F52",), "X"), *(((c,), "V") for c in A5)): line("by star list, single telescope", c, l)
for c in (("T05", "T08"), ("G96",), ("F51", "F52"), ("F51",), ("F52",)): line("by star list, counted from 2015.0", c, "U", since=2015.0)
line("own shift for each telescope and year", A5, "V", own="year"); line("own shift for each telescope and part of the sky", A5, "V", own="part")
for c in A5: line("clock error left free", (c,), "V", clock=True)
line("until January 2020, while Gaia still measured the asteroids", A5, "V", T < 4.55)
line("east only", A5, "V", sides=(0,)); line("north only", A5, "V", sides=(1,))
