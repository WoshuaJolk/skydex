"""For the picture on the page: how many years of star motion are missing, for each station and calendar year. In every year an own constant shift; distance = shift - missing * motion. by_year.py EXAM.npz PRACTICE.npz OUT.csv"""
import csv, sys, numpy as np
from exam_asteroids import pix, motions
z = dict(np.load(sys.argv[1])); k = ~np.isin(z["number"], np.unique(np.load(sys.argv[2])["number"])) & (np.hypot(z["dra"], z["dde"]) < 1500); z = {c: v[k] for c, v in z.items()}; M = motions()[pix(z["ra"], z["dec"])]; Y = np.floor(2000 + (z["jd"] - 2451544.5) / 365.25).astype(int); w = csv.writer(open(sys.argv[3], "w")); w.writerow(["group", "year", "middle", "missing_years", "error", "positions", "asteroids"])
G = {"ATLAS Hawaii": ("T05", "T08"), "ATLAS South Africa, Chile, Tenerife": ("M22", "W68", "R17"), "Mt. Lemmon": ("G96",), "Pan-STARRS": ("F51", "F52"), "ZTF": ("I41",)}
for g, c in G.items():
    s = np.isin(z["code"], [x.encode() for x in c])
    for y in range(2015, 2027):
        k = s & (Y == y); u, inv = np.unique(z["number"][k], return_inverse=True)
        if len(u) < 30 or k.sum() < 400: continue
        n = k.sum(); O = np.ones(n), np.zeros(n); A = np.stack([np.r_[-M[k, 0], -M[k, 1]], np.r_[O[0], O[1]], np.r_[O[1], O[0]]], 1); r = np.r_[z["dra"][k], z["dde"][k]]; q = np.ones(n)
        for _ in range(10): W = np.r_[q, q]; p = np.linalg.solve(A.T @ (A * W[:, None]), A.T @ (W * r)); h = np.hypot(*(r - A @ p).reshape(2, -1)); m = np.sqrt(np.median(h ** 2) / 1.386); q = np.where(h > 6 * m, 0, np.minimum(1, 2 * m / np.maximum(h, 1e-9)))
        W = np.r_[q, q]; B = np.linalg.inv(A.T @ (A * W[:, None])); f = A * (W * (r - A @ p))[:, None]; S = np.stack([np.bincount(np.r_[inv, inv], f[:, j]) for j in range(3)], 1); e = np.sqrt(np.diag(B @ (S.T @ S) @ B))[0]
        w.writerow([g, y, round(2000 + (z["jd"][k].mean() - 2451545) / 365.25, 2), round(p[0], 2), round(e, 2), n, len(u)])
