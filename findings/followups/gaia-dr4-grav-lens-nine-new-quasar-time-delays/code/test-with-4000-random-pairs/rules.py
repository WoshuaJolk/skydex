"""The page's rules on the attached light curves (needs numpy).

  python3 rules.py nine        the page's nine through all six rules (one minute)
  python3 rules.py passing     the pairs that passed at least five rules, once more in full
  python3 rules.py all         all 4,000 pairs through rules 1 to 5 (some minutes), against pairs.csv
  python3 rules.py new 1 4000  draws 4,000 fresh pairs with seed 1 and judges them (seven minutes)
  python3 rules.py zero        the nine: how much better is a delay than no delay, if memory, strength
                               and scatter of the flicker are fitted (page's own table, some minutes)

Shift: positive if the second curve comes later. Likelihood as on the page: random walk with memory,
one zero point for each curve, a straight line for the slow drift of the second.
"""
import csv
import math
import os
import sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(HERE, *[".."] * 4, "code", "gaia-dr4-grav-lens-nine-new-quasar-time-delays",
                    "platinum9_gaia_lc.csv")
FINE = np.arange(-450.0, 451.0, 2.0)
COARSE = np.arange(-450.0, 451.0, 4.0)


def rows(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


def curves():
    out = {}
    for r in rows("curves.csv"):
        out[r["gaia_lens"], r["image"]] = np.array(
            [[float(x) for x in r[k].split()] for k in ("days", "magnitudes", "errors")])
    return out


def likelihood(T, y, var, X, memory, strength):
    "ln likelihood for a stack of time lists T, zero points and drift (columns of X) solved for"
    n = len(y)
    K = strength ** 2 * np.exp(-abs(T[:, :, None] - T[:, None, :]) / memory)
    i = np.arange(n)
    K[:, i, i] += var
    L = np.linalg.cholesky(K)
    M = np.broadcast_to(np.column_stack([X, y]), (len(T), n, X.shape[1] + 1))
    W = np.linalg.solve(L, M)
    A = np.einsum("lni,lnj->lij", W, W)
    p = X.shape[1]
    b = np.linalg.solve(A[:, :p, :p], A[:, :p, p][:, :, None])[:, :, 0]
    chi = A[:, p, p] - (A[:, :p, p] * b).sum(1)
    return -0.5 * chi - np.log(L[:, i, i]).sum(1) - 0.5 * n * math.log(2 * math.pi)


def design(A, B, terms=1):
    na, nb = A.shape[1], B.shape[1]
    X = np.zeros((na + nb, 2 + terms))
    X[:, 0] = 1
    X[na:, 1] = 1
    for k in range(terms):
        X[na:, 2 + k] = ((B[0] - 0.5 * (A[0].mean() + B[0].mean())) / 1000) ** (k + 1)
    return X


def gain(A, B, shifts, memory=300.0, drift=True):
    "ln likelihood of each shift minus that of two curves which have nothing to do with each other"
    s = max(0.06, math.sqrt(0.5 * (A[1].var() + B[1].var())))
    apart = sum(likelihood(C[0][None], C[1], C[2] ** 2 + 0.0004, np.ones((C.shape[1], 1)), memory, s)[0]
                for C in (A, B))
    T = np.column_stack([np.broadcast_to(A[0], (len(shifts), A.shape[1])), B[0] - shifts[:, None]])
    return likelihood(T, np.r_[A[1], B[1]], np.r_[A[2], B[2]] ** 2 + 0.0004,
                      design(A, B, int(drift)), memory, s) - apart


def best(A, B, **k):
    return COARSE[gain(A, B, COARSE, **k).argmax()]


def without_seasons(C):
    w = 2 * math.pi * C[0] / 365.25
    X = np.column_stack([np.ones(len(w)), np.sin(w), np.cos(w), np.sin(2 * w), np.cos(2 * w)])
    b = np.linalg.lstsq(X, C[1], rcond=None)[0]
    return np.array([C[0], C[1] - X[:, 1:] @ b[1:], C[2]])


def judge(A, B, rng=None, limit=25):
    "number of rules passed (6: all), best shift, gain, how many of 1,000 invented pairs do as well"
    g = gain(A, B, FINE)
    k = int(g.argmax())
    shift, top = FINE[k], g[k]
    if top < 8:
        return 0, shift, top, None
    if top - g[len(FINE) // 2] < 5.3:
        return 1, shift, top, None
    others = [best(A, B, drift=False), best(A, B, memory=150.0), best(A, B, memory=500.0)]
    if max(abs(x - shift) for x in others) > limit:
        return 2, shift, top, None
    if abs(best(without_seasons(A), without_seasons(B)) - shift) > 25:
        return 3, shift, top, None
    left = [best(np.delete(A, j, 1), B) for j in range(A.shape[1])]
    left += [best(A, np.delete(B, j, 1)) for j in range(B.shape[1])]
    if np.mean([abs(x - shift) <= 25 for x in left]) < 0.96:
        return 4, shift, top, None
    if rng is None:
        return 5, shift, top, None
    s = max(0.06, math.sqrt(0.5 * (A[1].var() + B[1].var())))
    F = []
    for C in (A, B):
        K = s * s * np.exp(-abs(C[0][:, None] - C[0]) / 300.0)
        K[np.diag_indices(len(K))] += C[2] ** 2 + 0.0004
        F.append(np.linalg.cholesky(K))
    hits = 0
    for _ in range(1000):
        a, b = (np.array([C[0], f @ rng.normal(size=len(f)), C[2]]) for C, f in zip((A, B), F))
        hits += gain(a, b, COARSE).max() >= top
    return (6 if hits <= 5 else 5), shift, top, int(hits)


def zero():
    "best shift against no shift, each with its own best memory, strength and scatter"
    D = {}
    with open(PAGE, newline="") as f:
        for r in csv.DictReader(f):
            D.setdefault(r["name"], {"A": [], "B": []})[r["component"]].append(
                (float(r["t_tcb_day"]), float(r["g_mag"]), float(r["g_err"])))
    G = np.arange(-448.0, 449.0, 4.0)
    none = len(G) // 2
    for name, d in D.items():
        A, B = (np.array(sorted(d[k])).T for k in "AB")
        T = np.column_stack([np.broadcast_to(A[0], (len(G), A.shape[1])), B[0] - G[:, None]])
        y, e2 = np.r_[A[1], B[1]], np.r_[A[2], B[2]] ** 2
        out = []
        for terms in (1, 2):
            X = design(A, B, terms)
            top = np.max([likelihood(T, y, e2 + j * j, X, float(m), s)
                          for m in (80, 150, 300, 600, 1200, 2500)
                          for s in np.exp(np.linspace(math.log(0.03), 0, 12))
                          for j in (0, 0.01, 0.02, 0.04, 0.07)], axis=0)
            out += ["%d" % G[top.argmax()], "%.1f" % (top.max() - top[none])]
        print(",".join([name] + out), flush=True)


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "nine"
    if what == "zero":
        print("name,shift_line,over_no_shift_line,shift_parabola,over_no_shift_parabola")
        zero()
        sys.exit()
    C = curves()
    if what == "new":
        seed, many = int(sys.argv[2]), int(sys.argv[3])
        kind = {r["gaia_lens"]: r["class"] for r in rows("curves.csv")}
        name = {r["gaia_lens"]: r["name"] for r in rows("curves.csv")}
        images = {}
        for lens, image in C:
            images.setdefault(lens, []).append(image)
        K = sorted(images)
        rng = np.random.default_rng(seed)
        count = [[0] * 7, [0] * 7]
        for i in range(many):
            a, b = (K[j] for j in rng.choice(len(K), 2, replace=False))
            p, q = (sorted(images[x])[rng.integers(len(images[x]))] for x in (a, b))
            k, shift, top, hits = judge(C[a, p], C[b, q], np.random.default_rng([seed, i]))
            sure = "unclassified pair" not in (kind[a], kind[b])
            count[sure][k] += 1
            if k == 6:
                print(name[a], p, name[b], q, "shift %d, gain %.1f" % (shift, top), flush=True)
        print("known lenses:", sum(count[1]), "pairs,", count[1][6], "pass | all:", many, "pairs,",
              count[0][6] + count[1][6], "pass")
    elif what == "nine":
        for r in [r for r in rows("curves.csv") if r["class"] == "page" and r["image"] == "1"]:
            A, B = C[r["gaia_lens"], "1"], C[r["gaia_lens"], "2"]
            print("%-16s rules %d, shift %d, gain %.1f, as good of 1,000: %s"
                  % ((r["name"],) + judge(A, B, np.random.default_rng(1))), flush=True)
    else:
        n = same = 0
        for p in rows("pairs.csv"):
            if what == "passing" and int(p["rules_passed"]) < 5:
                continue
            A, B = C[p["first_lens"], p["first_image"]], C[p["second_lens"], p["second_image"]]
            k, shift, top, hits = judge(A, B, np.random.default_rng(int(p["pair"])) if what == "passing" else None)
            n += 1
            good = min(k, 5) == min(int(p["rules_passed"]), 5) and shift == float(p["shift_days"])
            same += good
            if what == "passing" or not good:
                print(p["pair"], "table: rules", p["rules_passed"], "shift", p["shift_days"], "gain", p["gain"],
                      "| here: rules", k, "shift %d" % shift, "gain %.2f" % top, "as good of 1,000:", hits, flush=True)
        print(n, "pairs,", same, "with the same shift and the same number of rules (1 to 5)")
