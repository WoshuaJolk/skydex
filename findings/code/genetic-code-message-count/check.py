"""Counts the main numbers of the entry again. Plain Python, no packages, no network, under a minute.
A smaller sample than in the entry, with a fixed seed. README.md explains the words used here."""
import csv, os, random, re, time
from array import array
HERE = os.path.dirname(os.path.abspath(__file__))
START = time.time()
FEW, MANY = 3000, 10000          # made-up tables with every choice of nucleon, and with proline's only


def read(name):
    with open(os.path.join(HERE, name), newline="") as f:
        return list(csv.DictReader(f))


failed = 0


def check(text, ok):
    global failed
    failed += not ok
    print(("ok    " if ok else "FAIL  ") + text, flush=True)


# ---- the table of life and the weights ----
words = [r["word"] for r in read("table-of-life.csv")]
real = [r["letter_of_block"] for r in read("table-of-life.csv")]
blocks = read("building-blocks.csv")
AA = [b["letter"] for b in blocks]
SIDE = [int(b["side_chain"]) for b in blocks]
STD = [int(b["standard_part"]) for b in blocks]
P = AA.index("P")
MASS = dict(H=1, C=12, N=14, O=16, S=32)


def mass(formula):
    return sum(MASS[e] * int(n or 1) for e, n in re.findall(r"([HCNOS])(\d*)", formula))


check("64 words, 20 building blocks, 3 words for Stop", len(words) == 64 and len(AA) == 20 and real.count("*") == 3)
check("side chain + standard part = nucleons of the whole building block, for all 20",
      all(mass(b["formula"]) == s + t for b, s, t in zip(blocks, SIDE, STD)))
place = [AA.index(a) if a != "*" else -1 for a in real]          # which building block a word stands for
family = [i // 4 for i in range(64)]                             # words that share their first two letters
once = [all(real[j] != real[i] for j in range(i - i % 4, i)) for i in range(64)]   # short table: one entry a label and family
groups = {}
for i in range(64):
    groups.setdefault((family[i], real[i]), []).append(i)


# ---- all balances that a list of questions can give ----
def row(which):
    v = [0] * 20
    for i in which:
        if place[i] >= 0:
            v[place[i]] += 1
    return v


def possible_balances(name):
    """{(kind, row): lowest grade}. kind 0: side chains of two halves. kind 1: side chains and standard parts of one part."""
    qs = [(int(r["grade"]), [c == "1" for c in r["yes_for_the_64_words"]]) for r in read("questions.csv") if r["list"] == name]
    qs = [(g, a) for g, a in qs if any(a) and not all(a)]
    found = {}

    def add(kind, v, g):
        if any(v):
            found[(kind,) + tuple(v)] = min(g, found.get((kind,) + tuple(v), 9))
    for short in (False, True):
        use = [i for i in range(64) if once[i] or not short]
        ask = [(g, a) for g, a in qs if not short or all(len({a[i] for i in s}) == 1 for s in groups.values())]
        for g, q in ask:
            picks = [(g, use)]
            for h, p in ask:
                if g + h <= 3:
                    picks += [(g + h, [i for i in use if p[i]]), (g + h, [i for i in use if not p[i]])]
            for grade, part in picks:
                yes, no = [i for i in part if q[i]], [i for i in part if not q[i]]
                if yes and no:
                    y, n = row(yes), row(no)
                    add(0, [a - b for a, b in zip(y, n)], grade)
                    add(1, y, grade)
                    add(1, n, grade)
    return found


# ---- counting balances that don't follow from each other ----
BIG = 1000003


def ranks(rows):
    """rows: [(grade, vector)]. How many are independent up to grade 1, 2, 3."""
    out, base, n = [0, 0, 0], {}, 0
    for grade, v in sorted(rows):
        v = [x % BIG for x in v]
        for k in range(len(v)):
            if v[k]:
                if k not in base:
                    inv = pow(v[k], BIG - 2, BIG)
                    base[k] = [x * inv % BIG for x in v]
                    n += 1
                    break
                b, m = base[k], v[k]
                v = [(x - m * y) % BIG for x, y in zip(v, b)]
        for t in range(grade, 4):
            out[t - 1] = n
    return tuple(out)


def exact(found, tables, every_nucleon):
    """tables[t][place] = building block. Yields for every table {choice of nucleon: rows in balance}.
    choice (block, -1): one nucleon from its side chain to its standard part, (block, +1): back, None: none moved."""
    # all tables at once: one long number a place, 16 bits a table
    pack = lambda w: [int.from_bytes(array("H", [w[t[j]] + 200 for t in tables]).tobytes(), "little") for j in range(20)]
    ones = int.from_bytes(array("H", [1] * len(tables)).tobytes(), "little")
    s, d = pack(SIDE), pack([a - b for a, b in zip(SIDE, STD)])
    hits = [{} for _ in tables]
    for (key, grade) in found.items():
        kind, v = key[0], key[1:]
        up = sum(c * x for c, x in zip(v, s if kind == 0 else d) if c)
        up += ones * (32768 - 200 * sum(v))
        vals = array("H")
        vals.frombytes(up.to_bytes(2 * len(tables), "little"))
        reach = max(map(abs, v)) * (1 + kind)
        lo, hi = 32768 - reach, 32768 + reach
        for t, x in enumerate(vals):
            if lo <= x <= hi:
                x -= 32768
                tab = tables[t]
                for j in range(20):
                    move = v[j] * (1 + kind)
                    if every_nucleon or tab[j] == P:
                        for sign in ((-1, 1) if every_nucleon else (-1,)):
                            if x + sign * move == 0:
                                hits[t].setdefault((tab[j], sign), []).append((grade, v))
                if every_nucleon and x == 0:
                    hits[t].setdefault(None, []).append((grade, v))
    return hits


CHOICES = [None] + [(b, s) for b in range(20) for s in (-1, 1)]


def as_well(c):
    """At least as unusual as the real table. It has 2 balances of grade 1. In our big sample 0.8 of 100 tables have
    as many, and 0.7 of 100 have 11 or more up to grade 2, so that counts as well. Up to grade 3 no number is that rare."""
    return c[0] >= 2 or c[1] >= 11


rng = random.Random(20261231)
made = [rng.sample(range(20), 20) for _ in range(MANY)]
asis = list(range(20))
lists = {n: possible_balances(n) for n in ("one", "two", "three")}
want = dict(one=(2, 4, 7), two=(2, 4, 12), three=(2, 4, 7))
for n, f in lists.items():
    got = ranks(exact(f, [asis], False)[0][(P, -1)])
    check("list %s: %d different balances are possible, the real table has %d / %d / %d (grade 1, up to 2, up to 3)" % ((n, len(f)) + got), got == want[n])
check("list one can give 141 different balances of grade 1", sum(g == 1 for g in lists["one"].values()) == 141)

# ---- which balances of the paper the lists reach ----
sel = lambda f: [i for i in range(64) if f(i)]
one_each = lambda f: row(sel(lambda i: once[i] and f(words[i], i)))
size = [real[i - i % 4:i - i % 4 + 4].count(real[i]) for i in range(64)]
double = lambda w: max(set(w), key=w.count)
two = lambda w: len(set(w)) == 2
named = {
    "figure 7b": (1, one_each(lambda w, i: size[i] < 4), 1),
    "figure 8a": (1, one_each(lambda w, i: w[0] in "TC"), 1),
    "figure 8b": (0, [a - b for a, b in zip(one_each(lambda w, i: w[0] in "TG" and w[1] in "TG"), one_each(lambda w, i: w[0] in "CA" and w[1] in "CA"))], 3),
    "figure 5b": (0, [a - b for a, b in zip(row(sel(lambda i: two(words[i]) and double(words[i]) in "TC")), row(sel(lambda i: two(words[i]) and double(words[i]) in "AG")))], None),
}
key_side = [s - (i == P) for i, s in enumerate(SIDE)]
key_std = [s + (i == P) for i, s in enumerate(STD)]
for n, (kind, v, grade) in named.items():
    total = sum(c * (s if kind == 0 else s - t) for c, s, t in zip(v, key_side, key_std))
    where = {l: f.get((kind,) + tuple(v), f.get((kind,) + tuple(-c for c in v))) for l, f in lists.items()}
    check("%s of the paper is an exact balance; in the three lists: %s" % (n, "grade %d" % grade if grade else "not reached"), total == 0 and set(where.values()) == {grade})

# ---- made-up tables, list one, proline's nucleon only ----
f = lists["one"]
counts = [ranks(h.get((P, -1), [])) for h in exact(f, made, False)]
n = sum(map(as_well, counts))
check("proline's nucleon: %d of %d made-up tables do as well, 1 in %.0f (entry: 1 in 68)" % (n, MANY, MANY / n), 55 <= MANY / n <= 85)
n = sum(c[0] >= 2 for c in counts)
check("   by grade 1 alone: 1 in %.0f (entry: 1 in 125)" % (MANY / n), 95 <= MANY / n <= 165)
mid = [sorted(c[t] for c in counts)[MANY // 2] for t in range(3)]
check("   the middle made-up table has %d / %d / %d balances (entry: 0 / 4 / 11)" % tuple(mid), mid == [0, 4, 11])
n = sum(c[2] >= 7 for c in counts)
check("   %.0f of 100 have seven or more up to grade 3 (entry: about 9 in 10)" % (100 * n / MANY), 0.90 <= n / MANY <= 0.94)

# ---- the same, every table with the nucleon that suits it best ----
hits = exact({k: g for k, g in f.items() if g < 3}, made[:FEW] + [asis], True)      # grade 3 never decides, see as_well
counts = [[ranks(h.get(c, [])) for c in CHOICES] for h in hits]
mine, counts = counts[-1], counts[:-1]
check("of all 41 choices only proline's nucleon makes the real table that unusual", [c for c, k in zip(CHOICES, mine) if as_well(k)] == [(P, -1)])
n = sum(any(map(as_well, cs)) for cs in counts)
check("best nucleon: %d of %d made-up tables do as well, 1 in %.1f (entry: 1 in 7)" % (n, FEW, FEW / n), 5.7 <= FEW / n <= 9)
n = sum(max(c[0] for c in cs) >= 2 for cs in counts)
check("   by grade 1 alone: 1 in %.0f (entry: 1 in 14)" % (FEW / n), 10 <= FEW / n <= 20)

# ---- the paper's four missing kinds of rules added, grade 1 only, proline's nucleon ----
extra = read("paper-rules.csv")
rules = [(v[1:], v[1:] if v[0] == 1 else (0,) * 20) for v, g in f.items() if g == 1]
for e in extra:
    a = [sum(int(c) for c, q in zip(e["left"], place) if q == j) for j in range(20)]
    b = [sum(int(c) for c, q in zip(e["right"], place) if q == j) for j in range(20)]
    rules.append((tuple(x - y for x, y in zip(a, b)), (0,) * 20) if e["compares_with"] == "side chains" else (tuple(a), tuple(b)))
rules = list(dict.fromkeys(rules))
whole = row(range(64))
charge = [dict(D=-1, E=-1, R=1, K=1).get(a, 0) for a in AA]      # molecules as they are in a cell


def with_extra(tables):
    s = [int.from_bytes(array("I", [key_side[t[j]] for t in tables]).tobytes(), "little") for j in range(20)]
    lots = int.from_bytes(array("I", [10 ** 6] * len(tables)).tobytes(), "little")
    got = [[] for _ in tables]
    for u, v in rules:
        up = sum(c * x for c, x in zip(u, s) if c) + lots
        vals = array("I")
        vals.frombytes(up.to_bytes(4 * len(tables), "little"))
        goal = 10 ** 6 + 74 * sum(v)                             # every standard part has 74 once proline's nucleon is moved
        for t, x in enumerate(vals):
            if x == goal:
                got[t].append((1, u + v))
    ring = [sum(c * (SIDE[b] + charge[b] - STD[b] + 18) for c, b in zip(whole, t)) == 0 for t in tables]
    return [ranks(g)[0] + r for g, r in zip(got, ring)]


check("with 286 balances of the paper's four missing kinds and its ring added, the real table has 6 of grade 1", len(extra) == 286 and with_extra([asis]) == [6])
got = with_extra(made)
check("   the most that any of %d made-up tables has: %d; %d have 4 or more (entry: about 1 in 1 million has 6)" % (MANY, max(got), sum(g >= 4 for g in got)), max(got) < 6)
print("%s, %.0f seconds" % ("all agree" if not failed else "%d DON'T AGREE" % failed, time.time() - START))
raise SystemExit(bool(failed))
