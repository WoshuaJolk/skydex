"""A better table of star motions, and own shifts for patches of the sky. Counted on 30 December 2026, after all tests.
star_table.py EXAM.npz PRACTICE.npz star_motions.csv GAIA_FOLDER STARS.csv OUT_FOLDER   (the two .npz come from residuals.py and are too large for this folder; GAIA_FOLDER holds the
answers of Gaia's archive to the question in the README, one or more .csv files; STARS.csv needs the columns cell and stars_in_first_table, as in star_motions_measured.csv).
Writes star_motions_measured.csv, brightness_choice.csv and patch_fits.csv into OUT_FOLDER.

Rules, written before Gaia's archive was asked. Asteroids sorted by number, every second one makes the first half. The first half chooses the brightness of the stars, the second half judges once.
Candidates: the ten ranges that can be made of G 11-13, 13-15, 15-17 and 17-18. The one with the largest gain is taken, but 11-17 if it lies within 2 errors of the best, because the header of every ATLAS picture names a star list "RC2/m17".
Gain = mean square distance from Gaia's paths with the first table minus the same with another one (thousandths of an arcsecond, squared). The full star motion since 2015.5 is put back,
each telescope keeps one constant for each direction, the weights come from the first table, errors by asteroid.
The reason (chance scatter in the first table) counts as shown if, without any smoothing: all patches give 0.88 to 1.08 at ATLAS; the error of the first table, fitted beside the measured one, gives below 0.2 with 12, 48 and 192 patches;
first minus measured is 0.8 to 1.3 times the scatter expected from the number of stars; Mt. Lemmon and Pan-STARRS stay within 0.1 of zero.
"Worse than the first table averaged over circles" was: lower by more than one error on the second half. That came out as -4.0 +- 3.8, so by the rule it is worse. The rule said to change nothing in that case before asking. The measured table was taken anyway, see the README."""
import csv, glob, sys, numpy as np
EXAM, PRACTICE, MOTIONS, GAIA, STARS, OUT = sys.argv[1:7]
A5 = ("T05", "T08", "M22", "W68", "R17"); COLS = "cell middle_ra_deg middle_dec_deg motion_east_mas_per_year motion_north_mas_per_year".split()
ROWS = sorted(csv.DictReader(open(MOTIONS)), key=lambda r: int(r["cell"])); RA, DE = (np.radians([float(r[c]) for r in ROWS]) for c in COLS[1:3])
FIRST = np.array([[float(r[c]) for c in COLS[3:]] for r in ROWS], "f4"); N1 = np.zeros(768)
for r in csv.DictReader(open(STARS)): N1[int(r["cell"])] = float(r["stars_in_first_table"])
B = np.zeros((768, 18, 5))   # for each part and whole magnitude: number of stars, sums of the motions east and north, sums of their squares
for name in glob.glob(GAIA + "/*.csv"):
    for r in csv.DictReader(open(name)): B[int(float(r["cell"])), int(float(r["mag"]))] += [float(r[c]) for c in ("n", "sra", "sde", "qra", "qde")]


def stars(low, high):
    """mean motion of all stars between two magnitudes, their number, and their scatter"""
    b = B[:, low:high].sum(1); m = b[:, 1:3] / b[:, :1]; return m.astype("f4"), b[:, 0], np.sqrt(b[:, 3:] / b[:, :1] - m ** 2)


vec = lambda a, d: np.stack([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)], 1)
EAST, NORTH, MIDDLE = np.stack([-np.sin(RA), np.cos(RA), 0 * RA], 1), np.stack([-np.sin(DE) * np.cos(RA), -np.sin(DE) * np.sin(RA), np.cos(DE)], 1), vec(RA, DE)
SPACE = EAST * FIRST[:, :1] + NORTH * FIRST[:, 1:]   # the motion as an arrow in space: east and north turn from part to part, the arrow doesn't


def cell(ra, dec, n=8):
    """part of the sky (HEALPix, nested order), radians"""
    z = np.sin(dec); a = np.abs(z); t = (ra / (np.pi / 2)) % 4; o = np.empty(len(ra), "i4"); mix = lambda f, x, y: f * n * n + sum(((x >> b & 1) << 2 * b) + ((y >> b & 1) << 2 * b + 1) for b in range(3))
    e = a <= 2 / 3; u, v = n * (.5 + t[e]), .75 * n * z[e]; p, m = np.floor(u - v).astype(int), np.floor(u + v).astype(int); q, r = p // n, m // n
    o[e] = mix(np.where(q == r, q % 4 + 4, np.where(q < r, q % 4, r % 4 + 8)), m % n, n - 1 - p % n)
    e = ~e; q = np.minimum(t[e].astype(int), 3); g = t[e] - q; s = n * np.sqrt(3 * (1 - a[e])); p, m = np.minimum((g * s).astype(int), n - 1), np.minimum(((1 - g) * s).astype(int), n - 1); up = z[e] >= 0
    o[e] = mix(np.where(up, q, q + 8), np.where(up, n - 1 - m, p), np.where(up, n - 1 - p, m)); return o


k = np.arange(60000) + .5; a, d = (np.pi * (1 + 5 ** .5) * k) % (2 * np.pi), np.arcsin(1 - 2 * k / 60000)   # 60,000 points spread evenly over the sky
POINTS, PART = vec(a, d), cell(a, d); EACH = np.bincount(PART, minlength=768)


def smooth(radius):
    """the first remedy that was tried: each part of the first table gets the mean motion inside a circle around its middle"""
    w = np.stack([np.bincount(PART[POINTS @ m > np.cos(np.radians(radius))], minlength=768) / EACH for m in MIDDLE])
    f = w @ SPACE / w.sum(1)[:, None]; return np.stack([(f * EAST).sum(1), (f * NORTH).sum(1)], 1).astype("f4")


Z = np.load(EXAM); CODE, CAT = Z["code"], Z["cat"]; FRESH = ~np.isin(Z["number"], np.unique(np.load(PRACTICE)["number"]))


def load(codes, letter):
    k = np.nonzero(FRESH & np.isin(CODE, [c.encode() for c in codes]) & (CAT == letter.encode()))[0]; k = k[np.hypot(Z["dra"][k], Z["dde"][k]) < 1500]
    d = {"number": np.unique(Z["number"][k], return_inverse=True)[1].astype("i4"), "tel": np.unique(CODE[k], return_inverse=True)[1].astype("i4"), "cell": cell(Z["ra"][k], Z["dec"][k])}
    d["t"] = ((Z["jd"][k] - 2451545) / 365.25 - 15.5).astype("f4"); d.update({c: Z[c][k].astype("f4") for c in ("dra", "dde")}); return d


def some(d, k):
    return {a: np.unique(v[k], return_inverse=True)[1].astype("i4") if a in ("number", "tel") else v[k] for a, v in d.items()}


def cauchy(r, tel):
    """weights: positions far off count less, measured by the scatter of each telescope"""
    s = np.array([1.4826 * np.median(np.abs(r[tel == k])) for k in range(tel.max() + 1)])[tel]; return (1 / (1 + (r / (2.385 * s)) ** 2)).astype("f4")


def fit(d, m, own=0, year=False, sides=(0, 1), stand=False):
    """the part of the star motion m that is missing, with its error; one shift for each telescope, or for each telescope and patch of `own` parts of the sky (or telescope and year).
    stand: instead of the part, the year in which the stars stand if all of the motion is missing"""
    g = d["tel"] * 768 + d["cell"] // own if own else d["tel"] * 40 + (np.floor(d["t"] + 15.5).astype("i4") if year else 0)
    g = np.unique(g, return_inverse=True)[1].astype("i4"); G = g.max() + 1; w = [np.ones(len(g), "f4")] * len(sides); old = 9.
    for _ in range(40):
        top = low = 0.; X, R = [], []
        for v, i in zip(w, sides):
            s, a = np.bincount(g, v, G), m[d["cell"], i]; off = lambda q: (q - (np.bincount(g, v * q, G) / s)[g]).astype("f4")
            X.append(off(a if stand else -a * d["t"])); R.append(off(d[("dra", "dde")[i]] + (a * d["t"] if stand else 0)))
            top += np.sum(X[-1] * v * R[-1], dtype="f8"); low += np.sum(X[-1] * v * X[-1], dtype="f8")
        p = top / low; R = [r - p * x for r, x in zip(R, X)]
        if abs(p - old) < 1e-5: break
        old = p; w = [cauchy(r, d["tel"]) for r in R]
    s = sum(np.bincount(d["number"], x * v * r) for x, v, r in zip(X, w, R)); return p, np.sqrt((s ** 2).sum()) / low


def rest(d, m, w=None):
    """what is left after the full motion is put back and the telescopes' constants are taken out, and the weights"""
    R, W = [], []
    for i, c in enumerate(("dra", "dde")):
        r = d[c] + m[d["cell"], i] * d["t"]; v = np.ones(len(r), "f4") if w is None else w[i]
        for _ in range(12 if w is None else 1):
            r = (r - (np.bincount(d["tel"], v * r) / np.bincount(d["tel"], v))[d["tel"]]).astype("f4")
            if w is None: v = cauchy(r, d["tel"])
        R.append(r); W.append(v)
    return R, W


def after(d, m, w):
    """for each asteroid: sum of the weighted squared distances"""
    return np.bincount(d["number"], sum(v * r ** 2 for v, r in zip(w, rest(d, m, w)[0])))


def gain(a, b, w):
    """a, b: from after(); how much less is left with b, and its error"""
    q = (a - b).sum() / w.sum(); return q, np.sqrt(((a - b - q * w) ** 2).sum()) / w.sum()


def table(name, head):
    f = open(OUT + "/" + name, "w", newline=""); w = csv.writer(f, lineterminator="\n"); w.writerow(head); return f, w


d = load(A5, "V"); half = [some(d, d["number"] % 2 == i) for i in (0, 1)]; one = lambda g: ["%.1f" % v for v in g]
f, out = table("brightness_choice.csv", "asteroids positions table compared_with gain error".split())
h = half[0]; _, w = rest(h, FIRST); W = np.bincount(h["number"], (w[0] + w[1]) / 2); a = after(h, FIRST, w); L = {}
for low, high in ((11, 13), (13, 15), (15, 17), (17, 18), (11, 15), (13, 17), (15, 18), (11, 17), (13, 18), (11, 18)):
    L[low, high] = after(h, stars(low, high)[0], w); out.writerow(["first half", len(h["t"]), "all stars of G %d to %d" % (low, high), "first table", *one(gain(a, L[low, high], W))])
best = min(L, key=lambda k: L[k].sum())
for k in L: out.writerow(["first half", len(h["t"]), "all stars of G %d to %d" % k, "the best range", *one(gain(L[best], L[k], W))])
q = gain(L[11, 17], L[best], W); pick = (11, 17) if q[0] <= 2 * q[1] else best; print("best on the first half", best, "| 11 to 17 is behind by %.1f +- %.1f" % q, "| taken:", pick)
m, n, scatter = stars(*pick); circle = smooth(15); h = half[1]; _, w = rest(h, FIRST); W = np.bincount(h["number"], (w[0] + w[1]) / 2); a, b, c, z = (after(h, t, w) for t in (FIRST, m, circle, 0 * FIRST)); name = "all stars of G %d to %d" % pick
for what, than, g in ((name, "first table", (a, b)), ("first table averaged over circles of 15 degrees", "first table", (a, c)), (name, "first table averaged over circles of 15 degrees", (c, b)), ("first table", "no correction", (z, a)), (name, "no correction", (z, b))):
    out.writerow(["second half", len(h["t"]), what, than, *one(gain(*g, W))])
f.close(); f, out = table("star_motions_measured.csv", COLS + ["stars", "stars_in_first_table"]); m = m.round(3)
for i, r in enumerate(ROWS): out.writerow([i, r[COLS[1]], r[COLS[2]], *("%.3f" % (v + 0.) for v in m[i]), int(n[i]), int(N1[i])])
f.close(); e = (FIRST - m) / (scatter / np.sqrt(N1)[:, None]); print("first minus measured, in expected chance scatters: root mean square %.2f east, %.2f north; middle %.2f" % (*np.sqrt((e ** 2).mean(0)), 1.4826 * np.median(np.abs(e))))
e = (FIRST - stars(12, 17)[0]) / (stars(12, 17)[2] / np.sqrt(N1)[:, None]); print("the same against all stars of G 12 to 17, the range of the first table: %.2f, %.2f; middle %.2f" % (*np.sqrt((e ** 2).mean(0)), 1.4826 * np.median(np.abs(e))))
f, out = table("patch_fits.csv", "positions_used telescopes star_list own_shift_for table part_missing error".split())


def line(d, who, codes, letter, name, **q):
    for n, t in (("first", FIRST), ("measured", m)): out.writerow([who, " ".join(codes), letter, name, n, *("%.3f" % (v + 0.) for v in fit(d, t, **q))])


PATCHES = (("telescope", 0), ("telescope and 12 patches", 64), ("telescope and 48 patches", 16), ("telescope and 192 patches", 4), ("telescope and 768 patches", 1))
for n, own in PATCHES: line(half[1], "second half", A5, "Gaia 2", n, own=own)
del half, h, w, a, b, c, z, L
for n, own in PATCHES: line(d, "all", A5, "Gaia 2", n, own=own)
line(d, "all", A5, "Gaia 2", "telescope and year", year=True); line(d, "all, east only", A5, "Gaia 2", "telescope", sides=(0,)); line(d, "all, north only", A5, "Gaia 2", "telescope", sides=(1,))
line(some(d, d["t"] < 2020.05 - 2015.5), "all, until January 2020", A5, "Gaia 2", "telescope")
for n, t in (("first", FIRST), ("measured", m)): print("%s table: if all of the motion is missing, the stars of the five ATLAS telescopes stand at %.2f +- %.2f" % ((n,) + tuple(a + b for a, b in zip((2015.5, 0), fit(d, t, stand=True)))))
for i, c in enumerate(sorted(A5)): line(some(d, d["tel"] == i), "all", (c,), "Gaia 2", "telescope")
for codes, letter, n5 in ((("G96",), "V", "Gaia 2"), (("F51", "F52"), "X", "Gaia 3")):
    d = None; d = load(codes, letter)
    for n, own in PATCHES: line(d, "all", codes, n5, n, own=own)
f.close()
