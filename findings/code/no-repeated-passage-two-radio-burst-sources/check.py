"""Does a row of radio flashes ever come back with the same gaps? Counts the main numbers of the entry again.

  python3 check.py                     second source only (its list lies in this folder)
  python3 check.py LIST                both sources. LIST: the text of arXiv 2107.08205, whose last table prints the
                                       1,652 flashes of the first source, or a table "number,time in days,dispersion"
Plain Python, no packages, no network. README.md explains the words and says what isn't counted again here."""
import bisect, csv, math, os, random, re, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
WINDOWS = (30., 100., 300., 1200.)    # seconds after the first flash of a passage
TOLERANCE = .009                      # seconds: a gap counts as the same up to here
JOIN = .1                             # flashes closer than this count as one
BACK = 3                              # so many flashes after the first must come back
MARK = 10.                            # a passage "comes back" from this score on
ONE_FLASH = .002                      # scatter of single times in the hiding test


def read(path):
    """number, whole day, thousand-millionths of a day, dispersion"""
    text = open(path, encoding="utf-8", errors="replace").read()
    if "supplementary table 1: The properties" in text:
        text = text[text.index("supplementary table 1: The properties"):]
    rows = re.findall(r"(?<![\d.])(\d{1,4})[\s,]+(5\d{4})\.(\d{9})[\s,]+(\d{3}\.\d+)", text)
    return [(int(n), int(d), int(f), float(dm)) for n, d, f, dm in rows]


def seconds(rows):
    """Times in seconds. Each flash goes back to one dispersion for the whole list: middle of the band 1.25 GHz, times given at 1.5 GHz."""
    dm = sorted(r[3] for r in rows)[len(rows) // 2]
    factor = 4.148808e-3 * (1.25 ** -2 - 1.5 ** -2)
    t = sorted((r[1] - rows[0][1]) * 86400 + r[2] * 86400e-9 + factor * (r[3] - dm) for r in rows)
    return [t[0]] + [b for a, b in zip(t, t[1:]) if b - a >= JOIN]


def sessions(t):
    """a new session begins after a pause of more than 30 minutes"""
    out = [[t[0]]]
    for a, b in zip(t, t[1:]):
        if b - a > 1800:
            out.append([])
        out[-1].append(b)
    return out


def stretches(t, window, n=10):
    """first flashes of separate stretches with n or more flashes in the window"""
    i, out = 0, []
    while i < len(t):
        j = bisect.bisect_right(t, t[i] + window)
        if j - i >= n:
            out.append(i)
            i = j
        else:
            i += 1
    return out


def score(k, mean):
    """minus the logarithm of the chance (Poisson) for k or more flashes at the same gaps when chance alone gives `mean`"""
    head, s, term, j = -mean + k * math.log(mean) - math.lgamma(k + 1), 1., 1., k
    while term > 1e-17 * s:
        j += 1
        term *= mean / j
        s += term
    return -(head + math.log(s)) / math.log(10)


def after(t, window):
    return [bisect.bisect_right(t, x + window) - i - 1 for i, x in enumerate(t)]


def common(t, delay=None):
    """for every pair of flashes (a, b) at least 1 s apart: the gaps after a that come again after b. With `delay`: only pairs that far apart"""
    gaps = sorted((t[j] - t[i], i) for i in range(len(t)) for j in range(i + 1, bisect.bisect_right(t, t[i] + WINDOWS[-1])))
    found, low = {}, 0
    for x, (g, i) in enumerate(gaps):
        while gaps[low][0] < g - TOLERANCE:
            low += 1
        for h, k in gaps[low:x]:
            a, b, gap = (i, k, g) if i < k else (k, i, h)
            apart = t[b] - t[a]
            if apart >= 1 and (delay is None or abs(apart - delay) < .1):
                found.setdefault((a, b), set()).add(gap)
    return found


def count(t, delay=None):
    """best cases: score, window, flashes that came back (with the first), first times of both passages"""
    out, n = [], {w: after(t, w) for w in WINDOWS}
    for (a, b), gaps in common(t, delay).items():
        if len(gaps) < BACK:
            continue
        for w in WINDOWS:
            k = sum(g <= w for g in gaps)
            if k >= BACK:
                out.append((score(k, n[w][a] * n[w][b] * 2 * TOLERANCE / w), w, k + 1, t[a], t[b]))
    return sorted(out, reverse=True)


def shuffled(t, rng):
    """the same list, gaps mixed in blocks of ten inside each session: no passage survives, busy and quiet minutes stay"""
    out = []
    for s in sessions(t):
        gaps = [b - a for a, b in zip(s, s[1:])]
        for i in range(0, len(gaps), 10):
            block = gaps[i:i + 10]
            rng.shuffle(block)
            gaps[i:i + 10] = block
        out.append(s[0])
        for g in gaps:
            out.append(out[-1] + g)
    return out


def hide(t, first, window, k, rng, stretch=0.):
    """k flashes of a real stretch come back at another moment of the listening time. Best score at that delay"""
    pick = [t[i] for i in sorted(rng.sample(range(first, bisect.bisect_right(t, t[first] + window)), k))]
    span = pick[-1] - pick[0]
    free = [(s[0], s[-1] - s[0] - span) for s in sessions(t) if s[-1] - s[0] > span]
    start = pick[0]
    while abs(start - pick[0]) < 1.5:
        u = rng.random() * sum(f for _, f in free)
        for begin, f in free:
            if u < f:
                start = begin + u
                break
            u -= f
    copy = [start + (x - pick[0]) * (1 + stretch) + rng.gauss(0, ONE_FLASH * 2 ** .5) for x in pick]
    new = sorted(t + copy)
    new = [new[0]] + [b for a, b in zip(new, new[1:]) if b - a >= JOIN]
    best = count(new, abs(start - pick[0]))
    return best[0][0] if best else 0.


def expected(t, window=WINDOWS[-1]):
    """how many pairs of flashes chance gives with two or more, and with three or more, flashes back"""
    n, two, three = after(t, window), 0., 0.
    size = {x: n.count(x) for x in set(n)}
    for x, a in size.items():
        for y, b in size.items():
            m = x * y * 2 * TOLERANCE / window
            p = [math.exp(-m) * m ** k / math.factorial(k) for k in range(2, 30)]
            two += a * b / 2 * sum(p)
            three += a * b / 2 * sum(p[1:])
    return two, three


def source(name, rows, tries):
    t0, rng, t = time.time(), random.Random(20261231), seconds(rows)
    s = sessions(t)
    print("%s: %d flashes, numbered 1 to %d without a gap: %s" % (name, len(rows), len(rows), [r[0] for r in rows] == list(range(1, len(rows) + 1))))
    print("  %d left after joining those closer than 0.1 s, in %d sessions" % (len(t), len(s)))
    print("  separate stretches with ten or more flashes in 100 / 300 / 1,200 s:", " / ".join(str(len(stretches(t, w))) for w in WINDOWS[1:]))
    best = count(t)
    seen = [len(v) for v in common(t).values()]
    print("  pairs of flashes with two or more others back: %d (chance: %.1f), with three or more: %d (chance: %.2f)" % (
        (sum(x >= 2 for x in seen), expected(t)[0], sum(x >= 3 for x in seen), expected(t)[1])))
    print("  best match:", "none with four or more flashes" if not best else "score %.1f, %d flashes within %.0f s" % (best[0][0], best[0][2], best[0][1]), "| mark", MARK)
    twins = [(count(shuffled(t, rng)) or [(0.,)])[0][0] for _ in range(100)]
    print("  100 shuffled lists: highest score %.1f, none with four or more in %d" % (max(twins), sum(x == 0 for x in twins)))
    top = stretches(t, WINDOWS[-1])
    hidden = {k: [hide(t, i, WINDOWS[-1], k, rng) for i in top for _ in range(tries)] for k in (10, 6)}
    for k, v in hidden.items():
        print("  hidden on purpose, %d flashes of a real stretch back: found %d of %d" % (k, sum(x >= MARK for x in v), len(v)))
    v = [hide(t, i, WINDOWS[-1], 10, rng, 10 / 299792.458) for i in top for _ in range(tries)]
    print("  the same with ten back, sender 10 km/s faster or slower: found %d of %d" % (sum(x >= MARK for x in v), len(v)))
    print("  %.0f seconds" % (time.time() - t0))
    return [(name, "real", best[0][0] if best else 0.)] + [(name, "shuffled", x) for x in twins] + [(name, "hidden", x) for x in hidden[10]]


if __name__ == "__main__":
    out = []
    if len(sys.argv) > 1:
        out += source("FRB 20121102A", read(sys.argv[1]), 2)
    else:
        print("FRB 20121102A: list not given, so its numbers aren't counted here (see README.md)")
    out += source("FRB 20201124A", read(os.path.join(HERE, "flashes-frb20201124a.csv")), 13)
    if len(sys.argv) > 2:                      # second word: write the scores for the picture
        with open(sys.argv[2], "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["source", "kind", "score"])
            w.writerows((a, b, "%.2f" % c) for a, b, c in out)
