"""Counts the numbers of the page again from the tables beside this file. Plain Python 3, no packages, no network, about ten seconds.
README.md explains the columns and the two rules."""
import csv, os, random, statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))
RATIO = 1.46                                   # usual height in Gaia's light / in OGLE's light
SPANS = [("O", 2001, 2009), ("O", 2010, 2019), ("G", 2014, 2019)]


def load(ratio=RATIO):
    """star -> tone, beat, years [(year, telescope, height, error, spread)], all in OGLE's light"""
    S = {}
    for r in csv.DictReader(open(os.path.join(HERE, "stars.csv"))):
        S[r["star"]] = dict(tone=r["tone"], beat=float(r["beat_days"]), I=r["ogle_I"], G=r["gaia_G"], years=[])
    for name in ("ogle-2001-2009", "ogle-2010-2019", "gaia", "control"):
        for r in csv.DictReader(open(os.path.join(HERE, f"years-{name}.csv"))):
            for c, v in r.items():
                if c != "star" and v:
                    k = 1000000 * (ratio if c[0] == "G" else 1)
                    S[r["star"]]["years"].append((int(c[1:]), c[0], *(int(x) / k for x in v.split("/"))))
    # Gaia's years count only if its mean light fits OGLE's: within 0.4 magnitudes of the usual difference
    for tone in ("overtone", "ground"):
        T = [s for s in S.values() if s["tone"] == tone]
        usual = st.median(float(s["G"]) - float(s["I"]) for s in T if s["G"] and s["I"])
        for s in T:
            if not (s["G"] and s["I"] and abs(float(s["G"]) - float(s["I"]) - usual) <= .4):
                s["years"] = [y for y in s["years"] if y[1] == "O"]
            s["years"].sort(key=lambda y: (y[0], y[1] == "O"))
    return S


def full_height(Y, repaired):
    v = sorted((y[2] for y in Y), reverse=True)
    R = v[1] if len(v) > 1 else None
    while repaired and R:                      # second strongest of the good years, until it stays
        v = sorted((y[2] for y in Y if y[3] <= R / 12), reverse=True)
        new = v[1] if len(v) > 1 else None
        if new == R:
            break
        R = new
    return R


def judge(S, tone, repaired, line=3, leave_out=()):
    """star -> (beat, full height, good years [(year, telescope, asleep)])"""
    O = {}
    for name, s in S.items():
        if s["tone"] != tone or name in leave_out:
            continue
        Y = s["years"]
        R = full_height(Y, repaired)
        if not R or R < .04:
            continue
        strong = st.median(y[4] for y in Y if y[2] >= .7 * R)
        good = [(y, y[2] + 2 * y[3] <= R / line and y[4] <= .5 * strong) for y in Y if y[3] <= R / 12]
        # left out if the telescopes contradict each other in a shared year
        if not good or any(a[0] == b[0] and a[1] != b[1] and za and b[2] > .5 * R for a, za in good for b, _ in good):
            continue
        O[name] = (s["beat"], R, [(y[0], y[1], z) for y, z in good])
    return O


def cells(O):
    return [[v for t, a, b in SPANS for v in (sum(z for y, q, z in G if q == t and a <= y <= b), sum(1 for y, q, z in G if q == t and a <= y <= b))] for _, _, G in O.values()]


def joined(O):
    k, n = sum(z for _, _, G in O.values() for _, _, z in G), sum(len(G) for _, _, G in O.values())
    return k, n, round(n / k) if k else None


def ranges(O, draws=3000):
    """95 percent ranges: whole stars are drawn again, because the years of one star hang together"""
    rng, rows, q = random.Random(20270101), cells(O), [[], [], [], []]
    for _ in range(draws):
        t = [sum(c) for c in zip(*rng.choices(rows, k=len(rows)))]
        for j in range(3):
            q[j].append(t[2 * j] / t[2 * j + 1])
        q[3].append((t[0] + t[2] + t[4]) / (t[1] + t[3] + t[5]))
    out = []
    for v in q:
        v.sort()
        lo, hi = v[int(.025 * draws)], v[int(.975 * draws)]
        out.append((round(1 / hi), round(1 / lo) if lo else None))
    return out


def long_ones(O, turned):
    """sleeps of two or more good years that span four calendar years or more, began within the light and haven't ended; turned = film backward"""
    n = total = 0
    for beat, _, G in O.values():
        if beat < 1:
            continue
        H = [(-y, z) for y, _, z in reversed(G)] if turned else [(y, z) for y, _, z in G]
        awake = [y for y, z in H if not z]
        if awake:
            total += max(0, H[-1][0] - 3 - awake[0])
            tail = [y for y, z in H if y > awake[-1] or (y == awake[-1] and z)]
            n += len(tail) > 1 and tail[-1] - tail[0] >= 3
    return n, total


bad = 0


def check(what, got, want):
    global bad
    ok = got == want
    bad += not ok
    print("ok   " if ok else "WRONG", what, got, "" if ok else f"(page: {want})")


S = load()
first, mended = judge(S, "overtone", False), judge(S, "overtone", True)
asleep = lambda O: sorted(n for n, (_, _, G) in O.items() if any(z for _, _, z in G))
check("overtone stars, first and repaired rule", (len(first), len(mended)), (3226, 3203))
check("first rule, asleep and good star-years", [sum(c) for c in zip(*cells(first))], [29, 18067, 25, 16841, 15, 11554])
check("repaired rule", [sum(c) for c in zip(*cells(mended))], [19, 18002, 12, 16777, 13, 11419])
check("joined", (joined(first), joined(mended)), ((69, 46462, 673), (44, 46198, 1050)))
check("stars asleep at some time", (len(asleep(first)), len(asleep(mended))), (20, 14))
print("      ", " ".join(asleep(mended)))
check("only by the first rule", sorted(set(asleep(first)) - set(asleep(mended))), ["LMC-0748", "LMC-1275", "LMC-1638", "LMC-1775", "LMC-4204", "SMC-2949"])
check("of OGLE's good years after 2015", sum(1 for _, _, G in mended.values() for y, t, _ in G if t == "O" and y > 2015), 72)
for name, O in (("first", first), ("repaired", mended)):
    print("       95 percent ranges,", name, "rule (they move a little with the drawing):", "; ".join(f"1 in {a} to {b}" for a, b in ranges(O)))

print("\nOther settings, repaired rule")
check("at most a half, a quarter of the full height", tuple(joined(judge(S, "overtone", True, line=x))[2] for x in (2, 4)), (550, 2431))
check("without SMC-2046", joined(judge(S, "overtone", True, leave_out=("SMC-2046",))), (34, 46181, 1358))
check("without SMC-4685, which wasn't asleep", joined(judge(S, "overtone", True, leave_out=("SMC-4685",)))[0], 43)
check("every star counts the same", round(1 / st.mean(sum(z for _, _, z in G) / len(G) for _, _, G in mended.values())), 950)
check("ratio Gaia to OGLE 1.3, 1.65", tuple(joined(judge(load(x), "overtone", True))[2] for x in (1.3, 1.65)), (1019, 1018))

print("\nGround-tone Cepheids")
g1, g2 = judge(S, "ground", False), judge(S, "ground", True)
check("first rule: stars, asleep, good years", (len(g1), *joined(g1)[:2], asleep(g1)), (491, 5, 5688, ["LMC-4677"]))
check("repaired rule", (len(g2), *joined(g2)[:2]), (482, 0, 5264))

print("\nLong sleeps, beats of a day or longer, repaired rule")
for name, turned in (("falls", False), ("wakes", True)):
    n, years = long_ones(mended, turned)
    check(f"long {name}, star-years", (n, round(years, -3)), (1, 31000))
    print(f"       one per {years / n:,.0f} years; 95 percent: {years / 5.572:,.0f} to {years / .02532:,.0f}")

print("\nSingle stars: height in magnitudes of OGLE's light, * asleep, ? too rough")
for name in asleep(mended):
    z = {(y, t): q for y, t, q in mended[name][2]}
    print(" ", name, f"full height {mended[name][1]:.3f}:", " ".join(f"{t}{y % 100:02d} {h:.3f}" + ("?" if (y, t) not in z else "*" if z[y, t] else "") for y, t, h, _, _ in S[name]["years"]))
print("\nall as on the page" if not bad else f"\n{bad} WRONG")
raise SystemExit(bad > 0)
