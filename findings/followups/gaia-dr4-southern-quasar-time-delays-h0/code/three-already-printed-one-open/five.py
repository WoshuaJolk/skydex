"""How far do the five delays move if the memory of the flicker is fixed? (needs numpy)

  python3 five.py          all five, writes memory.csv and profile.csv (some minutes)
  python3 five.py J1206    one of them, printed only

Own program, written for this check. Model: the same random walk in both images, the second one
shifted, with zero points, slow drift and extra scatter of its own. For each memory the strength
(8 values) and the scatter of each image (4 values each) are averaged over, not fixed.
Drift: a straight line, and once more with a curve (second power).
"""
import csv
import math
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DELAYS = np.arange(-150.0, 250.1, 2.0)
MEMORIES = (150, 300, 600, 1000, 2000)
STRENGTHS = np.exp(np.linspace(math.log(0.04), math.log(0.8), 8))
SCATTERS = (0.0, 0.015, 0.035, 0.07)


def curves():
    with open(os.path.join(HERE, "curves.csv"), newline="") as f:
        out = {}
        for r in csv.DictReader(f):
            out.setdefault(r["name"], []).append(
                np.array([[float(x) for x in r[k].split()] for k in ("days", "magnitudes", "errors")]))
    return out


def likelihood(T, y, var, slow, memory, strength):
    n = len(y)
    K = strength ** 2 * np.exp(-abs(T[:, :, None] - T[:, None, :]) / memory) + slow
    i = np.arange(n)
    K[:, i, i] += var
    L = np.linalg.cholesky(K)
    z = np.linalg.solve(L, np.broadcast_to(y[None, :, None], (len(T), n, 1)))[:, :, 0]
    return -0.5 * (z * z).sum(1) - np.log(L[:, i, i]).sum(1)


def profile(A, B, power):
    "ln likelihood of every delay, one row for each memory"
    na, nb = A.shape[1], B.shape[1]
    y = np.r_[A[1] - np.median(A[1]), B[1] - np.median(B[1])]
    years = (B[0] - B[0].mean()) / 1000.0
    X = np.zeros((na + nb, 2 + power))
    X[:na, 0] = 0.5                       # zero points free within about half a magnitude
    X[na:, 1] = 0.5
    for k in range(power):
        X[na:, 2 + k] = 0.2 * years ** (k + 1)   # drift of about 0.2 magnitudes in 1,000 days
    slow = X @ X.T
    T = np.array([np.r_[A[0], B[0] - d] for d in DELAYS])
    out = []
    for m in MEMORIES:
        P = [likelihood(T, y, np.r_[A[2] ** 2 + a * a, B[2] ** 2 + b * b], slow, float(m), s)
             for s in STRENGTHS for a in SCATTERS for b in SCATTERS]
        out.append(np.logaddexp.reduce(np.array(P), 0) - math.log(len(P)))
    return np.array(out)


def summary(p):
    w = np.exp(p - p.max())
    c = np.cumsum(w / w.sum())
    q = [DELAYS[np.searchsorted(c, x)] for x in (0.16, 0.84, 0.025, 0.975)]
    return [int(DELAYS[p.argmax()])] + [int(x) for x in q]


if __name__ == "__main__":
    only = sys.argv[1] if len(sys.argv) > 1 else ""
    table, lines = [], []
    for name, (A, B) in curves().items():
        if only not in name:
            continue
        both = []
        for power, drift in ((1, "line"), (2, "curve")):
            P = profile(A, B, power)
            both.append(np.logaddexp.reduce(P, 0) - math.log(len(P)))
            for m, p in zip(MEMORIES, P):
                table.append([name, drift, m] + summary(p) + ["%.1f" % (p.max() - P.max())])
                print(*table[-1], flush=True)
            table.append([name, drift, "all"] + summary(both[-1]) + [""])
            print(*table[-1], flush=True)
        lines += [[name, int(d), "%.2f" % a, "%.2f" % b] for d, a, b in
                  zip(DELAYS, both[0] - both[0].max(), both[1] - both[1].max())]
    if not only:
        for file, head, data in (
                ("memory.csv", "name,drift,memory_days,best,low68,high68,low95,high95,ln_against_best_memory", table),
                ("profile.csv", "name,delay_days,ln_likelihood_line,ln_likelihood_curve", lines)):
            with open(os.path.join(HERE, file), "w", newline="") as f:
                csv.writer(f, lineterminator="\n").writerows([head.split(",")] + data)
