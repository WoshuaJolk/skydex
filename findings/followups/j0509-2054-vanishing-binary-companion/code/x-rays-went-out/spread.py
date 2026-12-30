"""How wide is the blur of XMM-Newton's sweeps really? Measured on the photons of 293 other X-ray sources in the same sweeps (control_photons.csv),
then used for the star and the quasar. Added after the look. Plain Python, two seconds:   python3 spread.py"""
import contextlib, io, math
with contextlib.redirect_stdout(io.StringIO()):
    import check as c

r = [math.hypot(float(q["east_arcsec"]), float(q["north_arcsec"])) for q in c.table("control_photons.csv")]
r2 = [x * x / 2 for x in r]; EMPTY = 1 / (math.pi * 60 ** 2)


def fit(shape):
    "ln likelihood of all control photons: this blur plus a flat background within 60 arcseconds, its share left free"
    v = [(w, s * s + c.SHIFT ** 2) for w, s in shape]; inside = sum(w * (1 - math.exp(-1800 / s)) for w, s in v)
    f = [sum(w * math.exp(-x / s) / (2 * math.pi * s) for w, s in v) / inside for x in r2]; share = .7
    for _ in range(25): share = sum(share * y / (share * y + (1 - share) * EMPTY) for y in f) / len(f)
    return sum(math.log(share * y + (1 - share) * EMPTY) for y in f)


if __name__ == "__main__":
    print("%d photons within 60 arcseconds; within 10, 20, 30: %s" % (len(r), [sum(x < k for x in r) for k in (10, 20, 30)]))
    groups = {}
    for q in c.table("control_photons.csv"):
        x, y = float(q["east_arcsec"]), float(q["north_arcsec"])
        if math.hypot(x, y) <= 30: groups.setdefault((q["sweep"], q["source"]), []).append((x, y))
    off = sorted(math.hypot(sum(p[0] for p in g) / len(g), sum(p[1] for p in g) / len(g)) for g in groups.values() if len(g) >= 4)
    print("%d sources with four photons or more: their middle is at most %.1f arcseconds off, typically %.1f" % (len(off), off[-1], off[len(off) // 2]))
    fixed = fit([(1, c.BLUR)]); print("star against quasar with the blur that fits these photons best, for three sizes of the common shift of a sweep (5.7 was fixed before):")
    for c.SHIFT in (4.0, 5.7, 7.0):
        grid = [(fit([(1 - w, s), (w, t)]), s, w, t) for s in range(1, 10) for w in (.1, .2, .3, .4) for t in (15, 20, 25, 30)]; top = max(grid)
        good = [[(1 - g[2], g[1]), (g[2], g[3])] for g in grid if g[0] > top[0] - 2]; a, b = [c.odds(s) for s in good], [c.odds(s, exactly_one=True) for s in good]
        print("  shift %.1f: blur %d and a share of %.1f spread over %d, ln likelihood %.0f better than 9 and 5.7; %.0f to %.0f to 1; with exactly one background photon %.0f to %.0f to 1"
              % (c.SHIFT, top[1], top[2], top[3], top[0] - fixed, min(a), max(a), min(b), max(b)))
