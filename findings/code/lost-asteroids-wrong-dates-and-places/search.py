"""The search: which lost designations are known asteroids with one simple error in the date or the place? Rules and words: RULES.md. Writes work/found.json; two hours on two cores."""
import collections, itertools, json, os, pickle, re, subprocess, time
import numpy as np
from ephem import *; from ephem import _start
from fetch import unpack
WORK = os.environ.get("WORK", os.path.join(HERE, "work")); wpath = lambda n: os.path.join(WORK, n); [os.makedirs(wpath(d), exist_ok=True) for d in ("near", "orbits")]; say = lambda *a: print(*a, flush=True)
SHIFTS = np.array([-3., -1.5, 0., 1.5, 3.]); FAR, NEAR, COARSE, GROUPS, SKIES, UNN, AS = 3400., 20., 60., 8, 20, 10 ** 7, 206264.806
TRIED = {"as printed": 1, "one day": 2, "one or two months": 4, "ten or twenty days": 4, "years": 28, "other date": 65, "precession over 50 years": 2, "precession over 25 years": 2}       # the 8 groups, and how many changes each one tries
EPOCHS = {-50: (2000, 1950), 50: (1950, 2000), -25: (2000, 1975), 25: (1975, 2000)}


# ---------------------------------------------------------------------------------------------------------------- places and dates
def tangent(ra, de, ra0, de0):
    """offset from (ra0, de0) in the tangent plane, arcsec east and north"""
    a, d, a0, d0 = map(np.radians, (ra, de, ra0, de0)); c = np.sin(d0) * np.sin(d) + np.cos(d0) * np.cos(d) * np.cos(a - a0); return np.cos(d) * np.sin(a - a0) / c * AS, (np.cos(d0) * np.sin(d) - np.sin(d0) * np.cos(d) * np.cos(a - a0)) / c * AS


def precess(ra, de, y0, y1):
    """IAU 1976 precession from the equinox of year y0 to that of year y1"""
    u, t = (y0 - 2000) / 100, (y1 - y0) / 100; w = 2306.2181 + 1.39656 * u; z, e, h = (w * t + .30188 * t * t + .017998 * t ** 3) / 3600, (w * t + 1.09468 * t * t + .018203 * t ** 3) / 3600, np.radians(((2004.3109 - .8533 * u) * t - .42665 * t * t - .041833 * t ** 3) / 3600)
    a, d = np.radians(ra + z), np.radians(de); x, y, q = np.cos(h) * np.cos(d) * np.cos(a) - np.sin(h) * np.sin(d), np.cos(d) * np.sin(a), np.sin(h) * np.cos(d) * np.cos(a) + np.cos(h) * np.sin(d); return (np.degrees(np.arctan2(y, x)) + e) % 360, np.degrees(np.arcsin(q))


def calendar(t):
    z = np.floor(t + .5); f = t + .5 - z; a = int((z - 1867216.25) / 36524.25); a = z + 1 + a - a // 4; b = a + 1524; c = int((b - 122.1) / 365.25); d = int(365.25 * c); e = int((b - d) / 30.6001); m = e - 1 if e < 14 else e - 13; return int(c - 4716 if m > 2 else c - 4715), int(m), b - d - int(30.6001 * e) + f


def degrees_apart(a, d, a2, d2): a, d, a2, d2 = map(np.radians, (a, d, a2, d2)); return np.degrees(np.arccos(np.clip(np.sin(d) * np.sin(d2) + np.cos(d) * np.cos(d2) * np.cos(a - a2), -1, 1)))


class Lost:
    """The positions of the lost designations (line = the 80 columns of the Minor Planet Center). A unit is what one observatory measured of one designation in one night, with places good to about 5 arcsec."""

    def __init__(s):
        C = {}
        for l in re.sub(r"<[^>]*>", "", open(path("ObsCodes.html"), encoding="utf8", errors="replace").read()).split("\n"):
            try: C[l[:3]] = tuple(float(l[a:b]) for a, b in ((4, 13), (13, 21), (21, 30)))
            except ValueError: C[l[:3]] = (0., 0., 0.)
        A = [l.rstrip("\n") for l in open(path("lost.txt"), encoding="latin1")]; L = [l for l in A if l[14] not in "sSrRvVxX"]; s.all = collections.defaultdict(list); [s.all[l[5:12].strip()].append(l.rstrip()) for l in A]; s.line = np.array(L); s.name = np.array([l[5:12].strip() for l in L]); s.code = np.array([l[77:80] for l in L])
        s.site = np.array([C.get(c, (0, 0, 0)) for c in s.code], float); s.ut = np.array([jd(int(l[15:19]), int(l[20:22]), float(l[23:32])) for l in L]); a, b = np.array([angle(l[32:44]) for l in L]).T, np.array([angle(l[44:56]) for l in L]).T; s.ra, s.de = a[0] * 15, b[0]
        s.year = np.array([int(l[15:19]) for l in L]); s.round = .29 * np.hypot(a[1] * 54000 * np.cos(np.radians(s.de)), b[1] * 3600); s.night = np.floor(s.ut + s.site[:, 0] / 360).astype(int); s.of = collections.defaultdict(list); u = collections.defaultdict(list)
        for i in np.argsort(s.ut, kind="stable"):
            s.of[s.name[i]].append(int(i))
            if s.round[i] <= 5: u[s.name[i], s.code[i], s.night[i]].append(int(i))
        s.unit = [v for k, v in sorted(u.items())]; s.first = np.array([v[0] for v in s.unit]); s.size = np.array([len(v) for v in s.unit]); s.loose = np.array([max(4.5, 3 * np.hypot(1., s.round[v].max())) for v in s.unit]); s.units = collections.defaultdict(list); s.plate = collections.defaultdict(set)
        for k, v in enumerate(s.unit):
            s.units[s.name[v[0]]].append(k); [s.plate[s.code[i], round(s.ut[i], 4)].add(k) for i in v]
        # time (days) and place (arcsec) of the positions of a unit relative to its first one
        s.rel = [(s.ut[v] - s.ut[v[0]],) + tangent(s.ra[v], s.de[v], s.ra[v[0]], s.de[v[0]]) for v in map(np.array, s.unit)]
        T = json.load(open(path("today.json"))); f, g = T["first_name"], T["first_name_today"]; s.linked = {d: v["main"] for d, v in T["lost"].items() if v and v["main"] != unpack(d)}; s.named = {d: n if n.isdigit() else g.get(n) for d, n in f.items()}


p, K_ = Lost(), Positions(); order = np.argsort(K_.ut); KT = K_.ut[order]                                              # K_: positions of numbered asteroids with their distance from the computed place
for r in (dict(zip(j["fields"], x)) for j in [json.load(open(path("orbits_unn.json")))] for x in j["data"]):          # asteroids without a number, if seen over at least 700 days, are counted from UNN on
    if r["data_arc"] and r["H"] and float(r["epoch"]) == EPOCH and int(r["data_arc"]) >= 700: n = UNN + len(NAME); ORBIT[n] = [float(r[k]) for k in ("e", "a", "i", "om", "w", "ma")]; HG[n] = (float(r["H"]), .15); NAME[n] = r["pdes"]
ALL = np.array(sorted(n for n, e in ORBIT.items() if e[1] * (1 - e[0]) >= 1)); HMAG = np.array([HG[n][0] for n in ALL])


# ---------------------------------------------------------------------------------------------------------------- the coarse search
def near(ut, ra, de, site, nums, h, vmax):
    """near.c: all asteroids nums (absolute magnitudes h) brighter than vmax within a degree of the places at the times: query, asteroid, offsets at five times, magnitude; sorted by query"""
    d, exe = wpath("near"), wpath("near.exe"); t = tt(ut); nd = np.rint((EPOCH - t) / 8).astype(int); od = np.argsort(nd, kind="stable"); S = int(nd.max()); s, v = K[0, 10].compute_and_differentiate(EPOCH - 8. * np.arange(S + 1)); np.concatenate([s.T / AU, v.T / AU], 1).tofile(d + "/sun.bin")
    if not os.path.exists(exe): subprocess.run(["cc", "-O3", "-march=native", "-ffast-math", "-fopenmp", os.path.join(HERE, "near.c"), "-o", exe, "-lm"], check=True)
    def eye(ut): t, th, g = tt(ut), np.radians(sidereal(ut) + site[:, 0]), 6378.137 / AU; return body(0, 3, t) + body(3, 399, t) + np.stack([g * site[:, 1] * np.cos(th), g * site[:, 1] * np.sin(th), g * site[:, 2]], 1) - body(0, 10, t)
    a, b = np.radians(ra), np.radians(de); np.concatenate([nd[:, None], (t - EPOCH + 8 * nd)[:, None], eye(ut), np.stack([np.cos(b) * np.cos(a), np.cos(b) * np.sin(a), np.sin(b)], 1)] + [eye(ut + e) for e in SHIFTS], 1)[od].tofile(d + "/lines5.bin")
    from scipy.integrate._ivp import dop853_coefficients as rk
    f = d + "/planets.bin"
    if not os.path.exists(f) or os.path.getsize(f) < S * 12 * 11 * 24:
        with open(f, "wb") as o:
            for q in range(0, S, 500): T = (EPOCH - 8. * (np.arange(q, min(S, q + 500))[:, None] + rk.C[:12][None, :])).ravel(); e = body(0, 3, T); np.stack([body(0, 10, T), body(0, 1, T), body(0, 2, T), e + body(3, 399, T), e + body(3, 301, T)] + [body(0, i, T) for i in range(4, 10)], 1).tofile(o)
    np.concatenate([rk.A[:12, :12].ravel(), rk.B]).astype("f8").tofile(d + "/rk.bin"); SHIFTS.tofile(d + "/shifts.bin"); _start(nums).tofile(d + "/start.bin"); np.asarray(h, float).tofile(d + "/hmag.bin")
    subprocess.run([exe, d, str(S), str(len(nums)), "-8", str(len(ut)), "3600", str(vmax)], check=True, stderr=subprocess.DEVNULL); r = np.fromfile(d + "/near5.bin", dtype=np.dtype([("q", "i4"), ("a", "i4"), ("o", "f4", (5, 2)), ("D", "f4"), ("h", "f4")])); q = od[r["q"]]; s = np.argsort(q, kind="stable"); r = r[s]
    return q[s], nums[r["a"]], r["o"].astype(float), np.asarray(h)[r["a"]] + 5 * np.log10(r["D"] * r["h"]) + .3


def weights(t): t = np.asarray(t, float); return np.stack([np.prod([(t - SHIFTS[m]) / (SHIFTS[k] - SHIFTS[m]) for m in range(5) if m != k], 0) for k in range(5)], -1)      # Lagrange, times x 5


def together(u, O, e):
    """asteroids (offsets O at the five times) against the positions of unit u when the time is changed by e days: mean offset, and how far the positions scatter around it"""
    dt, x, y = p.rel[u]; W = weights(e + dt); X, Y = O[:, :, 0] @ W.T - x, O[:, :, 1] @ W.T - y; mx, my = X.mean(1), Y.mean(1); return mx, my, np.hypot(X - mx[:, None], Y - my[:, None]).max(1)


def windows(u):
    """the changes of the date that are tried: (change in days at the middle of a window, does it stand for six whole days?)"""
    t = p.ut[p.first[u]]; y, m, d = calendar(t); w = [(6. * k, True) for k in range(-5, 6)] + [(jd(y, k, d) - t, False) for k in range(1, 13) if abs(k - m) > 1] + [(jd(y + k, m, d) - t, False) for k in [*range(-10, 0), *range(1, 11), -50, -40, -30, -20, 20, 30, 40, 50]]
    return [x for x in w if jd(1850, 1, 1.) < t + x[0] < jd(1994, 1, 1.)]


tried = lambda u: [m + e for m, six in windows(u) for e in ((-2., -1., 0., 1., 2., 3.) if six else (0.,)) if abs(m + e) > .01]      # all changes of the date


def group(u, s):
    if abs(s) < .01: return "as printed"
    if abs(abs(s) - 1) < .01: return "one day"
    (y, m, d), (Y, M, D) = calendar(p.ut[p.first[u]]), calendar(p.ut[p.first[u]] + s); k = (Y - y) * 12 + M - m
    if abs(D - d) < .01 and k: return "one or two months" if abs(k) < 3 else "years" if M == m else "other date"
    return "ten or twenty days" if k == 0 and min(abs(abs(s) - 10), abs(abs(s) - 20)) < .01 else "other date"


def matches(u, q0, q1, N, O, V, e, sky, dx, dy):
    """asteroids of the pairs q0:q1 that stay near all positions of unit u, once (dx, dy) is taken off; how many asteroids at least as bright move alike"""
    mx, my, sc = together(u, O[q0:q1], e); same = sc < p.loose[u]; far = np.hypot(mx, my) < FAR; r = np.hypot(mx - dx, my - dy); return [(sky, u, int(N[q0 + j]), dx, dy, int((same & far & (V[q0:q1] <= V[q0 + j] + .3)).sum())) for j in np.where(same & (r < COARSE))[0]]


def coarse():
    """all matches within 60 arcsec: (sky, unit, asteroid, offset of the sky, alike, change of the date in days, years of precession). Sky 0 is the real one; in the others every place is moved."""
    rng = np.random.default_rng(20261231); out = []; move = lambda: (lambda a, r: (r * np.cos(a), r * np.sin(a)))(rng.uniform(0, 2 * np.pi), rng.uniform(600, 2700)); n = len(p.unit); f = p.first; t0 = time.time()
    # the printed date: asteroids of any size brighter than 20
    q, a, O, V = near(p.ut[f], p.ra[f], p.de[f], p.site[f], ALL, HMAG, 20.); st = np.searchsorted(q, np.arange(n + 1)); pickle.dump((a, O, V, st), open(wpath("printed.pkl"), "wb")); say("printed date:", len(q), "pairs,", round(time.time() - t0), "s")
    for years in (0, *EPOCHS):
        true = tangent(*precess(p.ra[f], p.de[f], *EPOCHS[years]), p.ra[f], p.de[f]) if years else (np.zeros(n),) * 2
        for sky in range(SKIES + 1):
            dx, dy = true if sky == 0 else [np.full(n, z) for z in move()]
            for u in range(n):
                k = slice(st[u], st[u + 1])
                if k.stop > k.start and (np.hypot(O[k, 2, 0] - dx[u], O[k, 2, 1] - dy[u]) < COARSE + 30).any(): out += [m + (0., years) for m in matches(u, k.start, k.stop, a, O, V, 0., sky, float(dx[u]), float(dy[u]))]
    say("  matches", len(out)); big = HMAG < 17.2; moves = [(0., 0.)] + [move() for _ in range(SKIES)]
    # other dates: asteroids with an absolute magnitude below 17.2, brighter than 19
    W = [(u,) + w for u in range(n) for w in windows(u)]; say("dates to look at:", len(W), "; asteroids", big.sum())
    for q0 in range(0, len(W), 80000):
        w = W[q0:q0 + 80000]; U, S, six = np.array([x[0] for x in w]), np.array([x[1] for x in w]), np.array([x[2] for x in w]); g = f[U]; q, a, O, V = near(p.ut[g] + S, p.ra[g], p.de[g], p.site[g], ALL[big], HMAG[big], 19.); st = np.searchsorted(q, np.arange(len(w) + 1))
        for e in (0., -2., -1., 1., 2., 3.):
            k = weights([e])[0]; X, Y = O[:, :, 0] @ k, O[:, :, 1] @ k; use = six[q] if e else np.ones(len(q), bool)
            for sky, (dx, dy) in enumerate(moves):
                for j in np.unique(q[use & (np.hypot(X - dx, Y - dy) < COARSE + 12)]):
                    if abs(S[j] + e) > .01: out += [m + (float(S[j] + e), 0) for m in matches(int(U[j]), st[j], st[j + 1], a, O, V, e, sky, dx, dy)]
        say(" ", min(q0 + 80000, len(W)), "of", len(W), "dates;", len(out), "matches,", round(time.time() - t0), "s")
    return out


# ---------------------------------------------------------------------------------------------------------------- the exact offsets
def exact(rows):
    """rows = [(positions, asteroid, change of the date, dx, dy)]; offsets of every position from the full orbit model (ephem.py) after the change, and the magnitude of the asteroid"""
    it = [(n, i, s) for v, n, s, dx, dy in rows for i in v]; num, I, sh = (np.array(x) for x in zip(*it)); out, V = np.empty((len(it), 2)), np.empty(len(it)); nd = node(p.ut[I] + sh); u, w = np.unique(num, return_inverse=True)
    for q in range(0, len(u), 8000):
        k = np.where((w >= q) & (w < q + 8000))[0]; ra, de, D, h, _ = place(states(u[q:q + 8000], w[k] - q, nd[k], wpath("orbits")), nd[k], p.ut[I[k]] + sh[k], p.site[I[k]]); out[k] = np.stack(tangent(ra, de, p.ra[I[k]], p.de[I[k]]), 1); V[k] = [HG[n][0] for n in num[k]] + 5 * np.log10(D * h) + .3
    e, j = [], 0
    for v, n, s, dx, dy in rows: m = len(v); e.append((out[j:j + m] - np.stack([np.broadcast_to(dx, m), np.broadcast_to(dy, m)], 1), float(V[j]))); j += m
    return e


chance = lambda r, alike: (alike + 1) * (max(3., r) / FAR) ** 2                                                        # how many asteroids as bright, moving alike, one expects as near as r by chance


def known(code, t, w=.0001):
    """positions of numbered asteroids by one observatory within w days of the time t"""
    a, b = np.searchsorted(KT, [t - w, t + w]); return [int(i) for i in order[a:b] if K_.code[i] == code]


right = lambda i, a, d, field=8.: K_.r[i] < 8 and degrees_apart(K_.ra[i], K_.de[i], a, d) < field                   # known asteroids that stand right, in the same field


LIMIT = {}


def too_faint(u, V):
    """more than a magnitude fainter than all but one in a thousand of the right positions of the same observatory within ten years"""
    k = p.code[p.first[u]], p.year[p.first[u]]
    if k not in LIMIT: m = K_.mag[(K_.code == k[0]) & (K_.r < 8) & (abs(K_.year - k[1]) <= 10)]; LIMIT[k] = np.percentile(m, 99.9) + 1 if len(m) > 20 else 99.
    return V > LIMIT[k]


class Witness:
    """known asteroids measured by the same observatory at the changed time (within 9 seconds), right and in the same field"""

    def __init__(s): s.n, s.dates = {}, {}

    def at(s, u, days):
        k = u, round(days, 1)
        if k not in s.n: s.n[k] = min(sum(right(j, p.ra[i], p.de[i]) for j in known(p.code[i], p.ut[i] + days)) for i in p.unit[u])
        return s.n[k]

    def changes(s, u):
        """for how many of the dates tried is there such a witness?"""
        if u not in s.dates: s.dates[u] = max(1, sum(s.at(u, x) > 0 for x in tried(u)))
        return s.dates[u]


wit = Witness()


def twice(u, n, days, years):
    """Did the same observatory measure the asteroid itself at the changed time (within 52 s)? None = no; True = at the same place, within 5 arcsec: one measurement, twice in the archive; False = elsewhere, so the lost object is something else"""
    i = p.first[u]; a, d = precess(p.ra[i], p.de[i], *EPOCHS[years]) if years else (p.ra[i], p.de[i]); k = [j for j in known(p.code[i], p.ut[i] + days, .0006) if K_.num[j] == n]; return any(degrees_apart(K_.ra[j], K_.de[j], a, d) * 3600 < 5 for j in k) if k else None


def unlike(u, mean):
    """Do the known asteroids of the same plate (at least three) stand elsewhere, by more than 5 arcsec and more than 3.5 times their scatter?"""
    k = [j for j in known(p.code[p.first[u]], p.ut[p.first[u]], .0002) if K_.r[j] < 8]
    if len(k) < 3: return False
    for z, m in ((-K_.X[k], mean[0]), (-K_.Y[k], mean[1])):
        c = np.median(z)
        if abs(m - c) > max(5., 3.5 * 1.4826 * np.median(abs(z - c))): return True
    return False


def accept(M):
    """M: refined matches of one sky. The rules of RULES.md; returns {designation: ...}"""
    by, unit = collections.defaultdict(lambda: collections.defaultdict(dict)), collections.defaultdict(list)
    for m in M:
        u, n, s, years = m["unit"], m["asteroid"], m["days"], m["years"]; m["r"] = float(np.hypot(*m["mean"])); m["group"] = "precession over %d years" % abs(years) if years else group(u, s); m["witness"] = wit.at(u, s) if abs(s) > .01 else 0; m["l"] = chance(m["r"], m["alike"])
        m["E"] = GROUPS * (min(TRIED[m["group"]], wit.changes(u)) if m["witness"] else TRIED[m["group"]]) * m["l"]; k = n, round(s, 1), years; d = p.name[p.first[u]]
        if u not in by[d][k] or m["r"] < by[d][k][u]["r"]: by[d][k][u] = m
        unit[u].append(m)
    out, fits = {}, collections.defaultdict(list)
    for d, ks in by.items():
        for (n, s, years), g in ks.items():
            b = min(g.values(), key=lambda m: m["E"]); u = b["unit"]; i0 = p.first[u]; why = []
            if abs(s) > .01 and any(right(j, p.ra[i0], p.de[i0]) for j in known(p.code[i0], p.ut[i0], .00006)): continue      # the printed date is right: a known asteroid of the same field stands where it should
            same = twice(u, n, s, years)
            if same is False or (b["group"] == "as printed" and unlike(u, b["mean"])) or too_faint(u, b["V"]): continue
            fits[d].append((b["E"], n, s, years)); same and why.append("measured twice")
            if b["E"] < 1e-4: why.append("place")
            if len(g) > 1 and sorted(m["l"] for m in g.values())[1] < 1e-4: why.append("other night")
            mates = set()
            if abs(s) > .01 or years:
                for i in p.unit[u]:
                    P = p.plate[p.code[i], round(p.ut[i], 4)]; mates |= {(str(p.name[p.first[v]]), m["asteroid"]) for v in P if p.name[p.first[v]] != d for m in unit[v] if m["years"] == years and abs(m["days"] - s) < .05 and m["l"] * len(P) < 1e-3}
            if mates: why.append("same plate")
            if p.named.get(d) == str(n) or p.named.get(d) == NAME.get(n): why.append("first name")
            if b["E"] < 1e-4 or b["E"] < 1e-2 and len(why) > 0:
                c = dict(asteroid=n, group=b["group"], days=s, years=years, E=b["E"], why=why, mates=sorted(m[0] for m in mates), witness=b["witness"], best=u, units=sorted(g), offsets={int(v): m["off"].tolist() for v, m in g.items()}, r=b["r"], V=b["V"], alike=b["alike"])
                if d not in out or (len(why), -c["E"]) > (len(out[d]["why"]), -out[d]["E"]): out[d] = c
    for d, c in out.items():
        c["rivals"] = [x for x in fits[d] if x[0] < 1e-2 and x[1:] != (c["asteroid"], c["days"], c["years"])]; i = p.first[c["best"]]; k = [j for j in known(p.code[i], p.ut[i] + c["days"], .0002) if K_.r[j] < 20 and K_.num[j] != c["asteroid"] and degrees_apart(K_.ra[j], K_.de[j], p.ra[i], p.de[i]) < 8]; m = np.mean(c["offsets"][c["best"]], 0)
        if k: c.update(known=len(k), by_the_others=float(np.hypot(m[0] + np.median(K_.X[k]), m[1] + np.median(K_.Y[k]))))      # distance from where the known asteroids of the plate, with their median error, would put it
    return out


# ---------------------------------------------------------------------------------------------------------------- plates on which the places of known asteroids are off as well
def bad_plates(pairs):
    """Palomar 1985-1987 (only the right ascension is wrong) and Caussols 1985-1987 (a smooth distortion that grows towards the edge); units with two or more positions"""
    N, O, V, st = pairs; rng = np.random.default_rng(41); moves = [(0., 0.)] + [(lambda a, r: (r * np.cos(a), r * np.sin(a)))(rng.uniform(0, 2 * np.pi), rng.uniform(900, 2700)) for _ in range(2 * SKIES)]; rows = []; code, year = p.code[p.first], p.year[p.first]
    for u in np.where(np.isin(code, ("675", "010")) & (year >= 1985) & (year <= 1987) & (p.size > 1))[0]:
        k = slice(st[u], st[u + 1])
        if k.stop == k.start: continue
        mx, my, sc = together(u, O[k], 0.); same = (sc < p.loose[u]) & (np.hypot(mx, my) < FAR)
        for sky, (dx, dy) in enumerate(moves): rows += [(int(u), int(N[k][j]), 0., dx, dy, sky, int((same & (V[k] <= V[k][j] + .3)).sum())) for j in np.where((sc < 5.5) & (np.hypot(mx - dx, my - dy) < 430) & (V[k] < 19.3))[0]]
    M = [dict(unit=r[0], asteroid=r[1], sky=r[5], alike=r[6], off=o, mean=o.mean(0), V=v, scatter=float(np.hypot(*(o - o.mean(0)).T).max())) for r, (o, v) in zip(rows, exact([(p.unit[r[0]],) + r[1:5] for r in rows]))]; M = [m for m in M if m["scatter"] < 5 and m["V"] < 19]
    on = lambda u: [j for j in known(p.code[p.first[u]], p.ut[p.first[u]], .0004) if K_.r[j] < 400]; own = lambda m: m["asteroid"] in {int(K_.num[j]) for j in known(p.code[p.first[m["unit"]]], p.ut[p.first[m["unit"]]], .45)}
    share = lambda alike, area: GROUPS * (alike + 1) * area / (np.pi * FAR ** 2)                                      # expected number of asteroids as bright, moving alike, in this area by chance
    out, best, P = {}, [{} for _ in moves], collections.defaultdict(lambda: collections.defaultdict(list)); base = lambda m, **k: dict(asteroid=m["asteroid"], days=0., years=0, why=["plate"], mates=[], witness=0, best=m["unit"], units=[m["unit"]], offsets={m["unit"]: m["off"].tolist()}, r=float(np.hypot(*m["mean"])), V=m["V"], alike=m["alike"], **k)
    # Palomar: declination right within 6 arcsec, right ascension off by 8 to 400, and known asteroids of the same plate that are off in the same way
    for m in M:
        u = m["unit"]; x, y = np.abs(m["mean"])
        if code[u] == "675" and y < 6 and 8 < x < 400 and not (m["sky"] == 0 and own(m)):
            k = on(u); same = [j for j in k if abs(K_.X[j]) > 6 and abs(K_.Y[j]) < 6 and abs(K_.X[j]) > 3 * abs(K_.Y[j])]; e = share(m["alike"], 4 * x * max(3., y))
            if same and e < 1e-2 and (u not in best[m["sky"]] or e < best[m["sky"]][u][0]): best[m["sky"]][u] = e, m, len(k), len(same)
    for u, (e, m, k, same) in best[0].items():
        d = str(p.name[p.first[u]]); c = base(m, group="right ascension off (Palomar)", E=e, known=k, known_same=same)
        if d in out and out[d]["asteroid"] == m["asteroid"]: out[d]["units"].append(u); out[d]["offsets"][u] = m["off"].tolist()
        elif d not in out or e < out[d]["E"]: out[d] = c
    say("Palomar, right ascension only: units", len(best[0]), "; in the control skies %.2f" % np.mean([len(x) for x in best[1:]]))
    # Caussols: one polynomial through the errors of all known asteroids and lost objects of a plate; every lost object must stand where the others put it, else it is taken out and the rest is tried again
    for m in M:
        if m["sky"] == 0 and code[m["unit"]] == "010" and 8 < np.hypot(*m["mean"]) < 420 and m["V"] < 18.7 and not own(m): P[round(p.ut[p.first[m["unit"]]], 4)][m["unit"]].append(m)
    doubt = {}
    for t, us in sorted(P.items()):
        k = on(next(iter(us))); bad = int((K_.r[k] > 5).sum())
        if len(k) < 5: continue
        a0, d0 = np.median(K_.ra[k]), np.median(K_.de[k]); xy = lambda a, d: np.stack(tangent(a, d, a0, d0), -1) / 3600; err = -np.stack([K_.X[k], K_.Y[k]], 1)
        while us:
            fit = None
            for combo in itertools.product(*us.values()):
                z = np.concatenate([xy(K_.ra[k], K_.de[k]), [xy(p.ra[p.first[m["unit"]]], p.de[p.first[m["unit"]]]) for m in combo]]); e = np.concatenate([err, [m["mean"] for m in combo]]); deg = 3 if len(z) > 13 else 2 if len(z) > 7 else 1
                A = np.stack([z[:, 0] ** a * z[:, 1] ** b for a in range(deg + 1) for b in range(deg + 1 - a)], 1); H = A @ np.linalg.pinv(A); left = e - H @ e; s = np.sqrt((left ** 2).sum() / max(1, 2 * (len(z) - A.shape[1])))
                if fit is None or s < fit[0]: fit = s, deg, combo, np.hypot(*(left / (1 - np.diag(H))[:, None]).T)[len(k):]
            s, deg, combo, others = fit; q = [share(m["alike"], np.pi * max(3., f) ** 2) for m, f in zip(combo, others)]; w = int(np.argmax(q))
            if q[w] < 1e-2: break
            m = combo[w]; doubt[str(p.name[p.first[m["unit"]]])] = base(m, group="distorted plate (Caussols)", E=q[w], known=len(k), known_same=bad, by_the_others=float(others[w]), doubt="too far from where the other objects of the plate put it"); us = {u: v for u, v in us.items() if u != m["unit"]}
        for m, f, e in zip(combo, others, q) if us else ():
            c = base(m, group="distorted plate (Caussols)", E=e, known=len(k), known_same=bad, by_the_others=float(f)); d = str(p.name[p.first[m["unit"]]]); say("  Caussols", str(p.line[p.first[m["unit"]]][15:32]).strip(), "known", len(k), "off", bad, "degree", deg, "scatter %.1f" % s, d, m["asteroid"], "off by %.0f, predicted by the others within %.1f, expected %.1e" % (np.hypot(*m["mean"]), f, e))
            if bad > 1: out[d] = c
            else: doubt[d] = dict(c, doubt="the known asteroids of the plate are right")
    return out, doubt, [len(x) for x in best]


def every(found):
    """all positions of the found designations, also the coarsely printed ones: offset before and after the change. A position fits if the asteroid is within 20 arcsec (plus three times the rounding), or if it is one of the units found on a bad plate.
    minutes: what else has to be added to the time for the best fit, and the error of that"""
    rows = []
    for d, c in found.items():
        v = p.of[d]; dx, dy = tangent(*precess(p.ra[v], p.de[v], *EPOCHS[c["years"]]), p.ra[v], p.de[v]) if c["years"] else (0., 0.); rows += [(v, c["asteroid"], 0., 0., 0.), (v, c["asteroid"], c["days"], dx, dy), (v, c["asteroid"], c["days"] + .005, dx, dy)]
    e = exact(rows)
    for j, (d, c) in enumerate(found.items()):
        a, b, m = (e[3 * j + k][0] for k in range(3)); on = {i for u in c["units"] for i in p.unit[u]}; c["positions"] = [dict(line=str(p.line[i]), before=x.tolist(), after=y.tolist(), fits=bool(i in on if "plate" in c["why"] else np.hypot(*y) < NEAR + 3 * p.round[i])) for i, x, y in zip(p.of[d], a, b)]; c["complete"] = all(x["fits"] for x in c["positions"])
        r = (m - b) / .005; t = -(b * r).sum() / (r * r).sum(); c["minutes"] = [float(t * 1440), float(max(1., np.sqrt(((b + r * t) ** 2).sum() / max(1, 2 * len(b) - 1))) / np.sqrt((r * r).sum()) * 1440)]


if __name__ == "__main__":
    say("lost designations", len(p.all), "; linked since June", len(p.linked), "; with a place good to 5 arcsec", len(p.units), "; units", len(p.unit), "; positions", int(p.size.sum())); f = wpath("coarse.pkl")
    if not os.path.exists(f): pickle.dump(coarse(), open(f + ".part", "wb")); os.rename(f + ".part", f)
    C = pickle.load(open(f, "rb")); seen = {}
    for sky, u, n, dx, dy, alike, s, years in C:                                                                       # only what could pass the rules at zero distance
        g = "precession over %d years" % abs(years) if years else group(u, s)
        if GROUPS * TRIED[g] * chance(0, alike) < 1e-2 or p.named.get(p.name[p.first[u]]) == str(n) or (abs(s) > .01 and wit.at(u, s)): seen.setdefault((sky, u, n, round(s, 1), years), (sky, u, n, dx, dy, alike, s, years))
    R = list(seen.values()); say("coarse matches", len(C), "; to compute exactly", len(R)); f = wpath("exact.pkl"); M = []
    if not os.path.exists(f): pickle.dump(exact([(p.unit[u], n, s, dx, dy) for sky, u, n, dx, dy, alike, s, years in R]), open(f, "wb"))
    for (sky, u, n, dx, dy, alike, s, years), (off, V) in zip(R, pickle.load(open(f, "rb"))):
        mean = off.mean(0); sc = float(np.hypot(*(off - mean).T).max())
        if np.hypot(*mean) < NEAR and sc < p.loose[u] and V < 20.5: M.append(dict(sky=sky, unit=u, asteroid=n, days=s, years=years, alike=alike, off=off, mean=mean, scatter=sc, V=V))
    say("within 20 arcsec", len(M)); A = [accept([m for m in M if m["sky"] == sky]) for sky in range(SKIES + 1)]; found, doubt, palomar = bad_plates(pickle.load(open(wpath("printed.pkl"), "rb")))
    for d, c in A[0].items(): found[str(d)] = c
    linked = {d: found.pop(d) for d in list(found) if d in p.linked}; every(found); every(doubt); fits = {(m["sky"], str(p.name[p.first[m["unit"]]]), round(m["days"])) for m in M if m["years"] == 0 and abs(m["days"]) < 33.5 and p.size[m["unit"]] > 1 and np.hypot(*m["mean"]) < 8 and m["V"] < 18 and m["alike"] < 16}; hist = collections.Counter((sky > 0, s) for sky, d, s in fits)
    say("found:", len(found), "; all positions fit:", sum(c["complete"] for c in found.values()), "; in the control skies", [len(a) for a in A[1:]], "; linked by the Minor Planet Center since June and found here:", len(linked), "of", len(p.linked), "; another match below 0.01:", [d for d, c in found.items() if c.get("rivals")])
    J = dict(found=found, doubt=doubt, controls=[dict(collections.Counter(c["group"] for c in a.values())) for a in A], palomar=palomar, histogram=[[s, hist[False, s], hist[True, s] / SKIES] for s in range(-32, 34)], names={str(c["asteroid"]): NAME[c["asteroid"]] for c in [*found.values(), *doubt.values(), *linked.values()]},
             linked={d: dict(today=p.linked[d], found=NAME[linked[d]["asteroid"]] if d in linked and linked[d]["asteroid"] >= UNN else linked[d]["asteroid"] if d in linked else None) for d in p.linked},
             counts=dict(witness_on_another_date_by_chance=round(sum(np.mean([wit.at(c["best"], x) > 0 for x in tried(c["best"]) if abs(x - c["days"]) > .01]) for c in found.values() if c["complete"] and c["days"]), 4), lost=len(p.all), linked_since=len(p.linked), designations=len(p.units), units=len(p.unit), positions=int(p.size.sum()), asteroids_printed_date=len(ALL), asteroids_other_dates=int((HMAG < 17.2).sum()), dates=sum(len(windows(u)) for u in range(len(p.unit)))))
    json.dump(J, open(wpath("found.json"), "w"), default=lambda o: o.item() if hasattr(o, "item") else str(o)); say("groups", dict(collections.Counter(c["group"] for c in found.values())))
