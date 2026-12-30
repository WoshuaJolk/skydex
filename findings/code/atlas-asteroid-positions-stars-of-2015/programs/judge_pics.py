"""Mark 5, once: judge_pics.py PICS.jsonl"""
import json, sys, numpy as np
def fit(R, w=None, year=False):
    """measured = shift of the telescope + slope * (- motion * (year - 2015.5)); year=True: slope 1 held, year of the stars free. Returns the free number"""
    T = np.array([x["year"] - 2015.5 for x in R]); m = np.array([[x["pm_east"], x["pm_north"]] for x in R]); y = np.array([[x["east"], x["north"]] for x in R]); g = np.array([x["source"] for x in R]); u = np.unique(g); w0 = np.ones(len(R)) if w is None else w; w = w0
    X = [m.ravel() if year else (-m * T[:, None]).ravel()]; r = (y + m * T[:, None]).ravel() if year else y.ravel()
    for s in u:
        for a in (0, 1): z = np.zeros((len(R), 2)); z[g == s, a] = 1; X.append(z.ravel())
    A = np.stack(X, 1)
    for _ in range(15): W = np.repeat(w, 2); p = np.linalg.solve(A.T @ (A * W[:, None]) + 1e-9 * np.eye(A.shape[1]), A.T @ (W * r)); h = np.hypot(*(r - A @ p).reshape(-1, 2).T); q = np.sqrt(np.median(h[w0 > 0] ** 2) / 1.386); w = w0 * np.minimum(1, 2.5 * q / np.maximum(h, 1e-9))
    return p[0], q, dict(zip([f"{s} {a}" for s in u for a in ("east", "north")], np.round(p[1:], 1).tolist()))
def with_error(R, year=False, n=1000):
    rng = np.random.default_rng(7); g = np.array([x["source"] for x in R]); e = []
    for _ in range(n): i = np.concatenate([rng.choice(np.nonzero(g == s)[0], (g == s).sum()) for s in np.unique(g)]); e.append(fit(R, np.bincount(i, minlength=len(R)).astype(float), year)[0])
    return *fit(R, None, year), float(np.std(e))
if __name__ == "__main__":
    R = [x for x in map(json.loads, open(sys.argv[1])) if "useless" not in x]
    A = [x for x in R if x["source"].startswith("atlas")]; N = [x for x in A if x["year"] >= 2024]; L = [x for x in R if x["source"].startswith("catalina")]; enough = len(N) >= 24 and len(L) >= 10; print(len(N), "new and", len(A) - len(N), "old pictures of ATLAS,", len(L), "of Mt. Lemmon")
    k, q, s, e = with_error(N); a1 = 0.75 <= k <= 1.25 and k > 5 * e; print("ATLAS from 2024 on: slope %.3f +- %.3f, one picture scatters by %.0f mas, shifts %s" % (k, e, q, s), "passed" if a1 else "MISSED")
    y, q, s, e = with_error(A, True); a2 = abs(y) <= 1.0 and e < 0.6; print("all of ATLAS: the stars stand at %.2f +- %.2f" % (2015.5 + y, e), "passed" if a2 else "MISSED")
    k, q, s, e = with_error(L); a3 = abs(k) <= 0.25; print("Mt. Lemmon: slope %.3f +- %.3f, one picture scatters by %.0f mas, shifts %s" % (k, e, q, s), "passed" if a3 else "MISSED"); print("mark 5", "not done, too few pictures" if not enough else "passed" if a1 and a2 and a3 else "MISSED")
