"""Marks 1 to 4 of the exam, from positions of asteroids against Gaia's paths.  exam_asteroids.py RESIDUALS.npz [without.npz: leave out asteroids of this set]"""
import sys, numpy as np
def pix(ra, dec, ns=8):
    """healpix cell (nested, equator system, radians)"""
    z = np.sin(dec); za = np.abs(z); tt = (ra % (2 * np.pi)) / (np.pi / 2); eq = za <= 2 / 3; t1 = ns * (0.5 + tt); t2 = ns * z * 0.75; jp = np.floor(t1 - t2).astype(int); jm = np.floor(t1 + t2).astype(int); p, m = jp // ns, jm // ns
    f1 = np.where(p == m, p % 4 + 4, np.where(p < m, p % 4, m % 4 + 8)); x1 = jm % ns; y1 = ns - 1 - jp % ns; nt = np.minimum(np.floor(tt).astype(int), 3); tp = tt - nt; q = ns * np.sqrt(3 * (1 - za)); jp = np.minimum(np.floor(tp * q).astype(int), ns - 1); jm = np.minimum(np.floor((1 - tp) * q).astype(int), ns - 1)
    f = np.where(eq, f1, np.where(z >= 0, nt, nt + 8)); x = np.where(eq, x1, np.where(z >= 0, ns - 1 - jm, jp)); y = np.where(eq, y1, np.where(z >= 0, ns - 1 - jp, jm)); o = 0
    for b in range(5): o = o + ((x >> b & 1) << 2 * b) + ((y >> b & 1) << 2 * b + 1)
    return f * ns * ns + o
def motions(f="pm8.csv"): P = np.genfromtxt(f, delimiter=",", skip_header=1); M = np.zeros((768, 2)); M[P[:, 0].astype(int)] = P[:, 1:3]; return M
def fit(z, k, a, year=False):
    """distance = shift - K * motion * (year - 2015.5); with year=True K = 1 is held and the year in which the stars stand is free. Outliers get less weight; errors count each asteroid once"""
    T = 2000 + (z["jd"][k] - 2451545) / 365.25 - 2015.5; n = len(T); o, O = np.ones(n), np.zeros(n); a = a[k]; r = np.r_[z["dra"][k], z["dde"][k]]; A = np.stack([np.r_[-a[:, 0] * T, -a[:, 1] * T], np.r_[o, O], np.r_[O, o]], 1)
    if year: r = r - A[:, 0]; A[:, 0] = np.r_[a[:, 0], a[:, 1]]
    w = o
    for _ in range(10): W = np.r_[w, w]; p = np.linalg.solve(A.T @ (A * W[:, None]), A.T @ (W * r)); h = np.hypot(*(r - A @ p).reshape(2, -1)); s = np.sqrt(np.median(h ** 2) / 1.386); w = np.minimum(1, 2 * s / np.maximum(h, 1e-9)); w = np.where(h > 6 * s, 0, w)
    u, inv = np.unique(z["number"][k], return_inverse=True); W = np.r_[w, w]; G = np.linalg.inv(A.T @ (A * W[:, None])); g = A * (W * (r - A @ p))[:, None]; S = np.stack([np.bincount(np.r_[inv, inv], g[:, j]) for j in range(3)], 1); e = np.sqrt(np.diag(G @ (S.T @ S) @ G)); return p, e, np.mean(np.minimum(h, 3 * s) ** 2) ** .5, len(u)
if __name__ == "__main__":
    z = dict(np.load(sys.argv[1])); 
    if len(sys.argv) > 2: k = ~np.isin(z["number"], np.unique(np.load(sys.argv[2])["number"])); z = {c: v[k] for c, v in z.items()}
    base = np.hypot(z["dra"], z["dde"]) < 1500; M = motions(); a = M[pix(z["ra"], z["dec"])]; is_ = lambda *c: base & np.isin(z["code"], [x.encode() for x in c]); print(len(np.unique(z["number"])), "asteroids", base.sum(), "positions"); ok = {}
    A5, C4 = ("T05", "T08", "M22", "W68", "R17"), ("G96", "F51", "F52", "V00"); K = {}
    for c in A5 + C4 + ("I41",): p, e, s, n = fit(z, is_(c), a); K[c] = p[0]; print(c, is_(c).sum(), "positions", n, "asteroids: k %.3f +- %.3f, shift %+.1f %+.1f mas" % (p[0], e[0], p[1], p[2]))
    inside = [c for c in A5 if 0.80 <= K[c] <= 1.15]; ok[1] = len(inside) >= 4 and all(0.6 <= K[c] <= 1.4 for c in A5); print('outside 0.80 to 1.15:', [c for c in A5 if c not in inside]); ok[3] = all(abs(K[c]) <= 0.25 for c in C4)
    p, e, _, _ = fit(z, is_(*A5), a, True); y0 = 2015.5 + p[0]; ok[2] = abs(y0 - 2015.5) <= 0.5; print("the stars stand at %.2f +- %.2f" % (y0, e[0]))
    S = {t: fit(z, is_("T05", "T08"), M[pix(z["ra"] + np.radians(t), z["dec"])]) for t in (0, 60, 120, 180, 240, 300)}; print("scatter with the map turned:", {t: round(float(v[2]), 3) for t, v in S.items()}, "k", {t: round(float(v[0][0]), 2) for t, v in S.items()}); ok[4] = min(S, key=lambda t: S[t][2]) == 0 and all(S[t][0][0] < 0.65 for t in S if t)
    print("marks", {i: "passed" if v else "MISSED" for i, v in sorted(ok.items())})
