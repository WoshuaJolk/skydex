"""What if the paper's own four missing kinds of rules counted as plain rules, for every table alike? Needs numpy.
python3 added.py SECONDS SEED    (made after the result was open, see README.md)"""
import csv, os, sys, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
read = lambda n: list(csv.DictReader(open(os.path.join(HERE, n), newline="")))
real = [r["letter_of_block"] for r in read("table-of-life.csv")]
B = read("building-blocks.csv")
AA = [b["letter"] for b in B]
side = np.array([int(b["side_chain"]) for b in B])
std = np.array([int(b["standard_part"]) for b in B])
place = np.array([AA.index(a) if a != "*" else -1 for a in real])
once = np.array([all(real[j] != real[i] for j in range(i - i % 4, i)) for i in range(64)])
count = lambda w: np.array([w[place == j].sum() for j in range(20)])
zero = np.zeros(20, int)
rules = set()
for r in read("questions.csv"):                                  # list one, grade 1: one question, full and short table
    if r["list"] != "one" or r["grade"] != "1":
        continue
    a = np.array([c == "1" for c in r["yes_for_the_64_words"]])
    same = all(a[j] == a[i] for i in range(64) for j in range(i - i % 4, i) if real[i] == real[j])
    for use in [np.ones(64, bool)] + [once] * same:
        y, n = count((a & use) * 1), count((~a & use) * 1)
        for u, v in ((y - n, zero), (y, y), (n, n)):
            if u.any():
                rules.add((tuple(u), tuple(v)))
print("balances of grade 1 in list one:", len(rules))
for r in read("paper-rules.csv"):
    x, y = (count(np.array(list(map(int, r[k])))) for k in ("left", "right"))
    rules.add((tuple(x - y), tuple(zero)) if r["compares_with"] == "side chains" else (tuple(x), tuple(y)))
U, V = (np.array([r[k] for r in sorted(rules)]) for k in (0, 1))
print("with the added ones:", len(U), "and the ring")
whole = count(np.ones(64, int))
charge = np.array([dict(D=-1, E=-1, R=1, K=1).get(a, 0) for a in AA])
ring = lambda P: (side + charge)[P] @ whole == (std - 18)[P] @ whole       # the ring takes proline as it is


def many(hit, extra):
    n = hit.sum(0) + extra
    for t in np.flatnonzero(n > 4):                              # only here it matters whether one follows from the others
        n[t] = np.linalg.matrix_rank(np.hstack([U[hit[:, t]], V[hit[:, t]]]).astype(float)) + extra[t]
    return n


def score(P, every):
    base, extra = U @ side[P].T - V @ std[P].T, ring(P)
    if not every:                                                # proline's nucleon goes from the side chain to the standard part
        at = np.argmax(P == AA.index("P"), 1)
        return many(base - (U + V)[:, at] == 0, extra)
    best = many(base == 0, extra)
    for j in range(20):
        for sign in (1, -1):
            best = np.maximum(best, many(base + sign * (U + V)[:, j:j + 1] == 0, extra))
    return best


if __name__ == "__main__":
    seconds, seed = float(sys.argv[1]), int(sys.argv[2])
    me = np.arange(20)[None]
    six = score(me, False)[0]
    print("real table:", six, "| with its best nucleon:", score(me, True)[0])
    rng = np.random.default_rng(seed)
    for every in (False, True):
        t0, n, h = time.time(), 0, np.zeros(40, int)
        while time.time() - t0 < seconds:
            P = np.argsort(rng.random((20000, 20)), 1)
            h += np.bincount(score(P, every), minlength=40)
            n += len(P)
        k = h[six:].sum()
        print("best nucleon" if every else "proline's nucleon", "|", n, "made-up tables with 0, 1, 2 ... balances:", h[:9].tolist(), "|", k, "have", six, "or more", "" if not k else "= 1 in %d" % (n / k), flush=True)
