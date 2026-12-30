"""Second witnesses for one asteroid: the plate logs of Bucharest and Tokyo (in the Wide-Field Plate Database) and of Heidelberg, read from the GAVO data centre; and the archive itself, which
has other asteroids that the same observatory photographed in the same field and night."""
import collections, csv, datetime, re
import numpy as np
from scipy.stats import chi2
from search import *
MINUTE = 1 / 1440.; csv.field_size_limit(10 ** 8)
RADIUS = {"BUC038": 2.5, "TOK020": 7, "TOK016": 9, "HEI": 6}; LOG = {"073": ("BUC038",), "388": ("TOK020", "TOK016"), "024": ("HEI",)}                     # degrees from the centre of the plate; observatory codes
iso = lambda s: 2440587.5 + (datetime.datetime.fromisoformat(s) - datetime.datetime(1970, 1, 1)).total_seconds() / 86400
_P = collections.defaultdict(list)
for r in csv.DictReader(open(path("wfpdb.csv"))):
    if r["epoch"] and not r["time_problem"] and r["raj2000"] and r["dej2000"]: t = 2451545 + (float(r["epoch"]) - 2000) * 365.25; _P[r["instr_id"]].append((t, t + float(r["exptime"] or 0) / 86400, float(r["raj2000"]), float(r["dej2000"]), r["wfpdbid"], r["object"]))
for r in csv.DictReader(open(path("heidelberg.csv"))):
    if r["startTime"] and r["endTime"] and r["centerAlpha"] and r["centerDelta"]: _P["HEI"].append((iso(r["startTime"]), iso(r["endTime"]), float(r["centerAlpha"]), float(r["centerDelta"]), r["plateID"], r["object"]))
_P = {k: sorted(v) for k, v in _P.items()}; _S = {k: np.array([x[0] for x in v]) for k, v in _P.items()}


_N = {k: sorted((int(re.search(r"\d+", x[4].split()[-1]).group()), x[0]) for x in v) for k, v in _P.items() if k != "HEI"}


def order(plate, change):
    """the log has the printed time. Do the numbers of the plates before and after fit that time, or the changed one?"""
    k, n = plate.split(); L = _N[k]; n = int(re.search(r"\d+", n).group()); i = [q for q, x in enumerate(L) if x[0] == n][0]; fits = lambda t: L[i - 1][1] <= t <= L[i + 1][1]; a, b = fits(L[i][1]), fits(L[i][1] + change); return "both" if a and b else "changed" if b else "printed" if a else "none"


def plates(p, i, within=.35):
    """(middle, length, name, object) of the logged plates of that field around the printed time; only those that name the asteroid, if any does"""
    out = []; a, d = np.radians(p.ra[i]), np.radians(p.de[i])
    for k in LOG.get(p.code[i], ()):
        for t, u, b, f, n, o in _P[k][np.searchsorted(_S[k], p.ut[i] - within - .4):np.searchsorted(_S[k], p.ut[i] + within + .4)]:
            b, f = np.radians(b), np.radians(f)
            if np.sin(d) * np.sin(f) + np.cos(d) * np.cos(f) * np.cos(a - b) > np.cos(np.radians(RADIUS[k])): out.append(((t + u) / 2, u - t, n, o or ""))
    own = [q for q in out if str(p.num[i]) in re.findall(r"\d{1,5}", q[3])]; return own or out, bool(own)


def verdict(p, v):
    """does the log have the changed time (within 3 errors, 5 to 12 minutes) or the printed one (within 5 minutes)?"""
    tol = min(max(3 * v["es"], 5 * MINUTE), 12 * MINUTE); yes, no, mean = [], [], p.ut[v["rows"]].mean()
    for i in v["rows"]:
        for m, u, n, o in plates(p, i)[0]:
            for t in (p.ut[i], mean):
                if abs(m - t - v["s"]) <= tol: yes.append((abs(m - t - v["s"]), (m - t) * 24, n))
                if abs(m - t) <= 5 * MINUTE: no.append((abs(m - t), (m - t) * 24, n))
    return ("both" if yes and no else "changed" if yes else "printed" if no else "", (sorted(yes) or sorted(no) or [(0, 0, "")])[0][1:])


def best_time(p, skip, sign, times, turn=0, least=10 * MINUTE):
    """series of one asteroid that is off, and stands right at another known time of the same night. times(series) gives (change, name, gain asked for). sign=-1: the opposite change; turn: the offsets turned (controls)"""
    G = collections.defaultdict(list); C = []
    for i in np.where(p.ok & ~p.rough)[0]: G[p.code[i], p.night[i], p.num[i]].append(i)
    for k in G.values():
        if p.off[k].all() and not set(k) & skip: C += [(k, sign * s, n, g) for s, n, g in times(k) if max(least, p.step[k].max()) <= abs(s) <= .5]
    if not C: return []
    T = Tracks(p, np.concatenate([c[0] for c in C]), turn); w = np.repeat(np.arange(len(C)), [len(c[0]) for c in C]); j = np.arange(len(w)); sx, sy = p.sx[T.rows], p.sy[T.rows]; best = {}
    a, b = (np.bincount(w, (x / sx) ** 2 + (y / sy) ** 2) for x, y in (T(j, 0.), T(j, np.array([c[1] for c in C])[w])))
    for (k, s, n, g), c0, c1 in zip(C, a, b):
        if chi2.sf(c1, 2 * len(k)) > 1e-3 and c0 - c1 > g and c1 < best.get(k[0], dict(fit=1e9))["fit"]: best[k[0]] = dict(rows=[int(i) for i in k], known=float(s), fit=float(c1), n=len(k), asteroids=1, plate=n)
    V = list(best.values()); m = len(V)
    if not m: return V
    own = np.repeat(np.arange(m), [v["n"] for v in V]); s, es, c = refine(Tracks(p, np.concatenate([v["rows"] for v in V]), turn), own, m, np.array([v["known"] for v in V]))
    for v, a, b, x in zip(V, s, es, c): v.update(s=float(a), es=float(b * max(1, (x / (2 * v["n"] - 1)) ** .5)), fit=float(x))
    return [v for v in V if abs(v["s"] - v["known"]) <= max(3 * v["es"], 5 * MINUTE)]


def by_log(p, skip, sign=1, turn=0):
    """the time is in the observatory's log, and the printed one isn't. Changes below 20 minutes aren't taken from a log: good positions differ from it by that much now and then"""
    def times(k):
        if p.code[k[0]] not in LOG: return
        q, own = plates(p, k[np.argmin(p.ut[k])]); f = {p.ut[k].min(), p.ut[k].mean()}
        if not any(abs(m - t) <= 5 * MINUTE for m, *_ in q for t in f): yield from ((m - t, n, 25 if own else 75) for m, u, n, o in q for t in sorted(f))
    return best_time(p, skip, sign, times, turn, 20 * MINUTE)


def misprint(a, b):
    """do two printed times differ by a whole number of hours, or in one single digit?"""
    a, b = (str(x)[15:32].strip() for x in (a, b)); d, e = float(a[8:]), float(b[8:]); h = (e - d) * 24; one = len(a) == len(b) and sum(x != y for x, y in zip(a, b)) == 1
    return a[:7] == b[:7] and min(len(a), len(b)) >= 15 and (one or abs(h - round(h)) < .001 + 24. * 10 ** -(min(len(a), len(b)) - 11.))


def by_neighbour(p, skip, sign=1, turn=0):
    """the archive itself has the time: another asteroid of the same field (5 degrees) and night stands right (within 3 sigma, finely printed) at its own printed time, which is the time that this one
    needs, and which differs from the printed one by whole hours or in a single digit"""
    good = {}; k = np.where(p.ok & ~p.rough & (p.r < 3 * p.sigma))[0]; k = k[np.argsort(p.ut[k])]
    for c in set(p.code[k]): good[c] = k[p.code[k] == c]
    def times(k):
        g = good.get(p.code[k[0]]); i = k[0]
        if g is None: return
        g = g[np.searchsorted(p.ut[g], p.ut[i] - .6):np.searchsorted(p.ut[g], p.ut[i] + .6)]; g = g[p.num[g] != p.num[i]]; a, d, b, f = (np.radians(x) for x in (p.ra[i], p.de[i], p.ra[g], p.de[g])); g = g[np.sin(d) * np.sin(f) + np.cos(d) * np.cos(f) * np.cos(a - b) > np.cos(np.radians(5))]
        yield from sorted({(round(float(p.ut[x] - p.ut[j]), 5), "(%d) at %s" % (p.num[x], str(p.line[x])[15:32].strip()), 75) for x in g for j in k if misprint(p.line[j], p.line[x])})
    return best_time(p, skip, sign, times, turn)
