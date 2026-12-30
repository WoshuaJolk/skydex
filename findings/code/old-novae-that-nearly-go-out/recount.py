"""Finds the faint spells of the old novae again, from the attached nights. Plain Python 3, no packages.   usage: python3 recount.py"""
import csv, datetime, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
read = lambda name: list(csv.DictReader(open(os.path.join(HERE, name), newline="")))
date = lambda day: (datetime.date(1858, 11, 17) + datetime.timedelta(days=int(day))).isoformat()


def middle(x, part=0.5):
    "median, or the value that `part` of all values stay below"
    x = sorted(x)
    p = part * (len(x) - 1)
    i = int(p)
    return x[i] + (p - i) * (x[min(i + 1, len(x) - 1)] - x[i])


def shares(nights):
    "light of each night as a share of the usual light, and the usual light as a magnitude"
    light = {k: 10 ** (-0.4 * (m - 18)) for k, m in nights.items()}
    blocks = {}
    for k, x in light.items():
        blocks.setdefault(k // 30, []).append(x)
    usual = middle([middle(b) for b in blocks.values() if len(b) >= 3], 0.8)
    return {k: x / usual for k, x in light.items()}, 18 - 2.5 * math.log10(usual)


def windows(F, a=-1e9, z=1e9):
    "all stretches of 30 days with at least 4 nights that begin on a night from a to z"
    K = sorted(k for k in F if a <= k < z)
    for k in K:
        w = [F[x] for x in K if k <= x < k + 30]
        if len(w) >= 4:
            yield w


def reaches(F, a, z, part):
    return any(middle(w) >= part for w in windows(F, a, z))


def spells(F, limit=0.4):
    "faint spells (first night, last night, light left, state at the end); a star that only sinks slowly has none"
    K, found = sorted(F), []
    for k in K:
        if F[k] >= limit:
            continue
        w = [x for x in K if k <= x < k + 30]
        low = [x for x in w if F[x] < limit]
        if len(w) >= 4 and len(low) >= 0.7 * len(w):
            if found and k <= found[-1][1] + 30:
                found[-1][1] = max(found[-1][1], low[-1])
            else:
                found.append([k, low[-1]])
    joined = []
    for a, z in [s for s in found if s[1] - s[0] >= 15]:
        if joined and not reaches(F, joined[-1][1] + 1, a, 0.6):
            joined[-1][1] = z
        else:
            joined.append([a, z])
    out = []
    for a, z in joined:
        if K[0] < a - 60 and not reaches(F, a - 730, a, 0.8):
            continue
        out.append((a, z, middle([F[k] for k in K if a <= k <= z]), "back" if reaches(F, z + 1, 1e9, 0.6) else "still faint"))
    return out


def chance(k, n, p):
    return sum(math.comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(k + 1))


def solve(f):
    a, z = 0.0, 1.0
    for _ in range(60):
        m = (a + z) / 2
        a, z = (m, z) if f(m) else (a, m)
    return 100 * a


def share(k, n):
    "share in percent with the range that holds in 95 of 100 cases (Clopper and Pearson)"
    low = solve(lambda p: 1 - chance(k - 1, n, p) < 0.025) if k else 0
    return "%d of %d, %.0f%%, range %.0f to %.0f%%" % (k, n, 100 * k / n, low, solve(lambda p: chance(k, n, p) > 0.025))


def load(name):
    stars = {}
    for r in read(name):
        stars.setdefault(r["nova"], {})[int(r["night_mjd"])] = float(r["magnitude"])
    return stars


if __name__ == "__main__":
    novae = read("novae.csv")
    counted = [r for r in novae if r["group"] == "counted before"]
    print("Novae on the list:", len(counted), "|", {s: sum(r["state"] == s for r in counted) for s in ("judged", "too faint", "too few nights")})
    light = {n: shares(x) for n, x in load("nights.csv").items()}
    S = {n: spells(F) for n, (F, _) in light.items()}
    print("\nFaint spells among", len(S), "judged novae")
    for n in S:
        for a, z, left, state in S[n]:
            print("  %-7s %s to %s  %2.0f%% of the usual light, %s" % (n, date(a), date(z), 100 * left, state))
    faint = [n for n in S if S[n]]
    print("Share:", share(len(faint), len(S)))
    print("Without these four and IV Cep:", share(0, len(S) - 5))

    F, usual = light["DK Lac"]
    print("\nDK Lac, usual light %.2f in red" % usual)
    for y in range(2018, 2026):
        x = [v for k, v in F.items() if date(k)[:4] == str(y)]
        print("  %d  %3d nights  %3.0f%%" % (y, len(x), 100 * middle(x)))
    late = [v for k, v in F.items() if date(k) >= "2024"]
    print("  2024 and 2025 together %.1f%%, that is %.1f magnitudes below the usual light" % (100 * middle(late), -2.5 * math.log10(middle(late))))
    for color, level in (("red", 17.00), ("green", 17.08)):
        x = [10 ** (-0.4 * (float(r["magnitude_of_the_star"]) - level)) for r in read("dk-lac-alerts.csv") if r["color"] == color and r["date_utc"] >= "2026"]
        print("  alerts of 2026 in %s: %d nights, %.0f to %.0f%%, middle %.0f%%" % (color, len(x), 100 * min(x), 100 * max(x), 100 * middle(x)))

    print("\nFaintest 30 days, share of the usual light")
    for low, n in sorted((min(middle(w) for w in windows(F)), n) for n, (F, _) in light.items()):
        print("  %-9s %3.0f%%%s" % (n, 100 * low, "  faint spell" if S[n] else ""))

    print("\nIf the limit is moved")
    for limit in (0.25, 0.30, 0.35, 0.38, 0.40, 0.42, 0.45, 0.50):
        x = [n for n, (F, _) in light.items() if spells(F, limit)]
        print("  %.0f%%: %d  %s" % (100 * limit, len(x), ", ".join(x)))

    print("\nStars judged after the count")
    more = {n: shares(x) for n, x in load("nights-added.csv").items()}
    for n, (F, _) in more.items():
        print("  %-9s" % n, "; ".join("%s to %s, %.0f%%, %s" % (date(a), date(z), 100 * p, s) for a, z, p, s in spells(F)) or "no faint spell")
    print("With the four novae among them:", share(len(faint), len(S) + 4))

    second = [(r["nova"], r["first_faint_night"], r["last_faint_night"]) for r in read("second-count.csv") if r["first_faint_night"]]
    first = [(n, date(a), date(z)) for n in S for a, z, _, _ in S[n]]
    print("\nSecond count without names finds the same spells, to the night:", sorted(second) == sorted(first))
