"""Which lost asteroids are stars? Rules and words: RULES.md. Reads what fetch.py downloaded and left_out.csv; writes the tables of this folder; two minutes."""
import json
from scipy.spatial import cKDTree
from fetch import *
OUT = os.environ.get("OUT", HERE); CLASSES = [0, .0005, .001, .002, .003, .005, .01, .02, .05]; NEAR = 60; FAR = 10; FAINT = 17, 3; HALF = 5; SINCE = 1930; FIT = -2.5, 1.5; PURE = .75, .85, .93
P62 = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"


def unpack(d):
    """J67F00A -> 1967 FA, PLS4505 -> 4505 P-L"""
    if d[:3] in ("PLS", "T1S", "T2S", "T3S"): return "%d %s" % (int(d[3:]), {"PLS": "P-L", "T1S": "T-1", "T2S": "T-2", "T3S": "T-3"}[d[:3]])
    n = P62.index(d[4]) * 10 + int(d[5]); return "%d %s%s%s" % (P62.index(d[0]) * 100 + int(d[1:3]), d[3], d[6], n or "")


def jd(l): y, m, d = int(l[15:19]), int(l[20:22]), float(l[23:32]); a = (14 - m) // 12; y, m = y + 4800 - a, m + 12 * a - 3; i = np.floor(d); return i + (153 * m + 2) // 5 + 365 * y + y // 4 - y // 100 + y // 400 - 32045.5 + (d - i)


class Lines:
    """positions (line = the 80 columns of the Minor Planet Center) and the stars around them"""

    def __init__(s, lines): s.line = lines; f = [fine(l) for l in lines]; s.fine = np.array([x is not None for x in f]); s.ra, s.de = np.array([x or (np.nan, np.nan) for x in f]).T; s.ut = np.array([jd(l) for l in lines]); s.code = np.array([l[77:80] for l in lines]); s.name = np.array([l[5:12].strip() for l in lines]); s.mag = np.array([float(l[65:70]) if l[65:70].strip() else np.nan for l in lines])

    def stars(s, name, dx=0., dy=0.):
        """{position: [[arcsec east, arcsec north, G, row]]} for the stars brighter than G = 19.5 within 40 arcsec, moved to the date of the position; and the rows"""
        rows = [r for r in csv.reader(open(path(name)))][1:]; a = np.array([[float(x or 0) for x in r[:6]] for r in rows]); i = a[:, 0].astype(int); c = np.cos(np.radians(s.de[i])); y = (s.ut[i] - 2457388.5) / 365.25 / 1000
        x = ((a[:, 1] - s.ra[i] - dx / 3600 / c + 180) % 360 - 180) * c * 3600 + a[:, 3] * y; z = (a[:, 2] - s.de[i]) * 3600 - dy + a[:, 4] * y; k = (np.hypot(x, z) < 40) & (a[:, 5] < 19.5); out = collections.defaultdict(list)
        for j in np.where(k)[0]: out[int(i[j])].append((x[j], z[j], a[j, 5], j))
        return {j: np.array(v) for j, v in out.items()}, rows


def marks(p):
    """a mark is a single position, or the trail through positions that one observatory measured of one object within 3.6 hours, each less than 30 arcsec from the one before"""
    by, out = collections.defaultdict(list), []
    for i in np.where(p.fine)[0]: by[p.name[i]].append(int(i))
    for v in by.values():
        v.sort(key=lambda i: p.ut[i]); cur = v[:1]
        for i in v[1:]:
            j = cur[-1]
            if p.code[i] == p.code[j] and p.ut[i] - p.ut[j] < .15 and np.hypot(((p.ra[i] - p.ra[j] + 180) % 360 - 180) * np.cos(np.radians(p.de[j])), p.de[i] - p.de[j]) * 3600 < 30: cur.append(i)
            else: out.append(cur); cur = [i]
        out.append(cur)
    return out


def distance(p, m, z):
    """arcsec between stars (east, north of the first position) and the mark; length of the trail"""
    if len(m) == 1: return np.hypot(z[:, 0], z[:, 1]), 0.
    X = np.array([[((p.ra[i] - p.ra[m[0]] + 180) % 360 - 180) * np.cos(np.radians(p.de[m[0]])) * 3600, (p.de[i] - p.de[m[0]]) * 3600] for i in m]); d, n = np.full(len(z), 1e9), 0.
    for a, b in zip(X, X[1:]): w = b - a; q = w @ w; t = np.clip(((z[:, :2] - a) @ w) / max(q, 1e-9), 0, 1); d = np.minimum(d, np.hypot(*(z[:, :2] - a - t[:, None] * w).T)); n += np.sqrt(q)
    return d, n


def nearest(p, M, S, dens, steps):
    """for every mark the star within 10 arcsec (3 arcsec if it is fainter than G = 17) that is hardest to explain by chance: expected number of stars at least as bright that lie as near; distance, G, row"""
    out = []
    for k, m in enumerate(M):
        z = S.get(m[0]); b = (9., np.nan, np.nan, -1)
        if z is not None: d, n = distance(p, m, z); r = np.maximum(d, 1.); e = np.interp(z[:, 2] + .25, steps, dens[k]) * (np.pi * r * r + 2 * r * n); e[(d > FAR) | (z[:, 2] > FAINT[0]) & (d > FAINT[1])] = 9; j = int(np.argmin(e)); b = (float(e[j]), float(d[j]), float(z[j, 2]), int(z[j, 3]))
        out.append(b)
    return np.array(out)


def probabilities(R, real, noted, code, kind):
    """R[k] = nearest() at place k. Takes place `real` as the measured one and all others (but 0) as controls. Sorts the marks into classes. Returns, for each mark, the share of the marks of its class that chance doesn't explain; the numbers of marks per class at the real place and at the control places;
    these shares per class; and the function that finds the class of any mark"""
    ctl = [k for k in range(1, len(R)) if k != real]; size = len(CLASSES); reliable = {}
    # how reliable is a star at this distance (below 5 arcsec or farther) at this observatory? The share of its marks with such a star (number expected by chance below 0.01) that chance doesn't explain; with 10 marks of the average added, so that few marks don't decide
    for f in (False, True):
        for o in set(kind):
            near = lambda j, q: (q & (R[j][:, 0] < .01) & ((R[j][:, 1] > HALF) == f)).sum(); q = kind == o; mean = np.mean([near(j, q) for j in ctl]) / max(near(real, q), 1)
            for c in set(code[q]): reliable[f, o, c] = int(np.digitize(1 - (np.mean([near(j, q & (code == c)) for j in ctl]) + 10 * mean) / (near(real, q & (code == c)) + 10), PURE))

    def find(r, noted, code, kind): d = r[:, 2] - noted; return np.digitize(r[:, 0], CLASSES) - 1, np.where(np.isnan(noted), 1, np.where((d > FIT[0]) & (d < FIT[1]), 0, 2)), np.array([reliable.get((bool(f), o, c), 0) for f, o, c in zip(r[:, 1] > HALF, kind, code)])
    cell = lambda k: find(R[k], noted, code, kind); n = np.zeros((size, 3, 4)); c = np.zeros((size, 3, 4)); np.add.at(n, cell(real), 1); [np.add.at(c, cell(k), 1 / len(ctl)) for k in ctl]; share = np.clip(1 - (c + .15) / (n + .15), 0, 1); share[-1] = 0; return share[cell(real)], n, c, share, find


def moved(p, M, rows):
    """Were the stars at the measured places in the year of the photograph, or where Gaia saw them in 2016? Marks with one position, stars of G 8 to 18. offset(f) = star in 2016 + f * (its motion from 2016 back to the photograph) - measured place. How often stars lie at which distance is taken
    from stars that moved less than 0.5 arcsec, and used for those that moved 0.5 to 8 arcsec. Returns their number and {f: ln likelihood}"""
    a = np.array([[float(x or 0) for x in r[:6]] for r in rows]); one = np.zeros(len(p.line), bool); one[[m[0] for m in M if len(m) == 1]] = True; i = a[:, 0].astype(int); q = one[i] & (a[:, 5] > 8) & (a[:, 5] < 18); a, i = a[q], i[q]
    y = (p.ut[i] - 2457388.5) / 365.25 / 1000; c = np.cos(np.radians(p.de[i])); w = a[:, 3:5] * y[:, None]; o = np.stack([((a[:, 1] - p.ra[i] + 180) % 360 - 180) * c, a[:, 2] - p.de[i]], 1) * 3600; n = np.hypot(*w.T); r = np.hypot(*(o + w / 2).T)
    e = np.array([0, .5, 1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10, 13, 16, 20, 25, 30]); h = np.histogram(r[n < .5], e)[0] / (e[1:] ** 2 - e[:-1] ** 2); ln = lambda x: np.interp(x, (e[1:] + e[:-1]) / 2, np.log(h)); q = (n > .5) & (n < 8) & (r < 15); return int(q.sum()), {f: float(ln(np.hypot(*(o + f * w)[q].T)).sum()) for f in np.arange(-2, 3.01, .25)}


def at_date(r, ut): a, d, u, v = (float(x or 0) for x in r[1:5]); y = (ut - 2457388.5) / 365.25 / 3.6e6; return (a + u * y / np.cos(np.radians(d))) % 360, d + v * y


def table(name, head, rows):
    with open(os.path.join(OUT, name), "w", newline="") as f: w = csv.writer(f, lineterminator="\n"); w.writerow(head.split(",")); w.writerows(rows)


if __name__ == "__main__":
    p = Lines(lost_lines()); skip = {r["lost_object"]: r["asteroid"] for r in csv.DictReader(open(os.path.join(HERE, "left_out.csv")))}; M = marks(p); first = np.array([m[0] for m in M]); code = p.code[first]; name = np.array([unpack(p.name[i]) for i in first]); per = collections.Counter(name)
    year = np.array([int(p.line[i][15:19]) for i in first]); times = collections.defaultdict(list); [times[unpack(d)].append(t) for d, t in zip(p.name, p.ut)]; nights = {d: 1 + int((np.diff(sorted(t)) > .5).sum()) for d, t in times.items()}            # of all positions, also the coarse ones
    kind = np.array([(5 if skip[d] else 6) if d in skip else 4 if y < SINCE else min(nights[d], 3) if nights[d] > 1 else int(per[d] > 1) for d, y in zip(name, year)]); lost = kind < 5; few = kind < 2            # one night: 0 one mark, 1 more marks; 2: two nights; 3: three or more nights; 4: before 1930; 5: known asteroids; 6: designation gone
    U = [m for m, x in zip(M, lost) if x]; print("lost objects", len(set(p.name)), "; left out", len(skip), "; others with a fine position", len(set(name[lost])), "; marks", len(U), "; trails", sum(len(m) > 1 for m in U), flush=True)
    noted = np.array([np.mean([p.mag[i] for i in m if p.mag[i] == p.mag[i]] or [np.nan]) for m in M]); S, rows = zip(*[p.stars("stars_%02d.csv" % k, *x) for k, x in enumerate(PLACES)]); steps = np.arange(8, 19.8, .25)
    # density of stars brighter than each step around every mark: control places of the 60 nearest marks
    cum = np.array([sum(((S[k][i][:, 2][:, None] < steps).sum(0) for k in range(1, len(S)) if i in S[k]), np.zeros(len(steps))) for i in first]); a, d = np.radians(p.ra[first]), np.radians(p.de[first]); xyz = np.stack([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)], 1); _, nb = cKDTree(xyz).query(xyz, NEAR); dens = np.maximum(cum[nb].sum(1), .5) / (NEAR * (len(S) - 1) * np.pi * 1600)
    R = [nearest(p, M, s, dens, steps) for s in S]; few_ = [r[few] for r in R]; take = lambda k: probabilities(few_, k, noted[few], code[few], kind[few]); prob, n, c, P, find = take(0)

    def objects(prob):
        q = collections.defaultdict(lambda: 1.)
        for d, x in zip(name[few], prob): q[d] *= 1 - x
        return {d: 1 - x for d, x in q.items()}
    Q = {d: round(float(x), 3) for d, x in objects(prob).items()}; V = np.array(list(Q.values())); print("objects of one night since 1930:", len(V), "; sum of the probabilities %.0f" % V.sum()); [print("  probability >= %.2f: %d objects, %.0f wrong ones expected" % (t, (V >= t).sum(), (1 - V[V >= t]).sum())) for t in (.98, .95, .9, .8, .5)]
    W = [np.array(list(objects(take(k)[0]).values())) for k in range(1, len(S))]; print("control places taken as the measured one: objects at 0.9 or more", [int((w >= .9).sum()) for w in W], "; sums", [round(float(w.sum())) for w in W])
    wrong = [int((np.array(list(objects(P[find(r, noted[few], code[few], kind[few])]).values())) >= .9).sum()) for r in few_[1:]]; print("classes of the real places used for the control places: objects at 0.9 or more", wrong)
    # classes made from one half of the objects and used for the other half: marks at 0.9 or more, wrong ones expected, and found at the control places
    half = np.unique(name[few], return_inverse=True)[1] % 2; cross = np.zeros(3)
    for h in (0, 1): a, b = half == h, half != h; *_, share, look = probabilities([r[a] for r in few_], 0, noted[few][a], code[few][a], kind[few][a]); x = [share[look(r[b], noted[few][b], code[few][b], kind[few][b])] for r in few_]; cross += (x[0] >= .9).sum(), (1 - x[0][x[0] >= .9]).sum(), np.mean([(y >= .9).sum() for y in x[1:]])
    print("one half against the other: marks at 0.9 or more %d, wrong ones expected %.0f, at control places %.0f" % tuple(cross))
    noted_motion = {d for d, l in zip(map(unpack, p.name), p.line) if re.fullmatch(r"[\d. ]{3}[+-][\d ]{3}[+ -]M|[\d. +-]{8}M", l[56:65])}; moving = np.array([d in noted_motion for d in name])            # notes such as 0.6-  3+M in columns 57 to 65: daily motion in right ascension (minutes) and declination (arcmin)
    # how many stars at which distance: lost objects, control places, numbered asteroids (per 10,000 positions)
    ring = np.arange(0, 41); near = lambda S, I: np.concatenate([S[i] for i in I if i in S]); G1 = lambda z: z[(z[:, 2] >= 13) & (z[:, 2] < 18)]; h = lambda z: np.histogram(np.hypot(z[:, 0], z[:, 1]), ring)[0]; F = np.array([i for m in U for i in m])
    # (stars are listed around the first position of a trail and around every single position alike, so each position is looked at on its own here)
    A = near(S[0], F); C = [near(s, F) for s in S[1:]]; q = Lines(numbered_lines()); SN, _ = q.stars("stars_numbered.csv"); N = near(SN, np.arange(len(q.line))); f = 1e4 / len(F); g = 1e4 / len(q.line)
    own = h(G1(N))[25:40].sum() * (2 * ring[:-1] + 1) / (40 ** 2 - 25 ** 2)            # chance for the numbered asteroids, from their own stars at 25 to 40 arcsec
    table("rings.csv", "arcsec,lost_objects,by_chance,numbered_asteroids,by_chance_for_numbered,lost_times_chance,numbered_times_chance", [(k + .5, *(round(x, 1) for x in (a * f, b * f, c * g, d * g)), round(a / b, 2), round(c / d, 2)) for k, (a, b, c, d) in enumerate(zip(h(G1(A)), np.mean([h(G1(z)) for z in C], 0), h(G1(N)), own))]); ex = (h(A[A[:, 2] < 19]) - np.mean([h(z[z[:, 2] < 19]) for z in C], 0)).cumsum()
    # the same classes for the numbered asteroids: how many of these real asteroids would be named as stars? Density of the stars from their own at 20 to 40 arcsec
    cum = np.array([(SN[i][np.hypot(SN[i][:, 0], SN[i][:, 1]) > 20][:, 2][:, None] < steps).sum(0) if i in SN else np.zeros(len(steps)) for i in range(len(q.line))]); a, d = np.radians(q.ra), np.radians(q.de); xyz = np.stack([np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)], 1); _, nb = cKDTree(xyz).query(xyz, NEAR)
    real = int((P[find(nearest(q, [[i] for i in range(len(q.line))], SN, np.maximum(cum[nb].sum(1), .5) / (NEAR * np.pi * 1200), steps), q.mag, q.code, np.zeros(len(q.line), int))] >= .9).sum()); print("positions of numbered asteroids that would be named as stars:", real, "of", len(q.line))
    print("positions", len(F), "; stars brighter than 19 that chance doesn't explain within 3, 10, 20 arcsec:", [round(ex[k - 1]) for k in (3, 10, 20)])
    # the same for groups of objects: those with more marks and those that turned out to be known asteroids are the controls
    low = lambda k: R[k][:, 0] < .01; cnt = lambda sel: (int(sel.sum()), int((low(0) & sel).sum()), round(float(np.mean([(low(j) & sel).sum() for j in range(1, len(S))])), 1)); G = []
    for t, sel in (("lost, one night, since 1930", kind < 2), ("lost, two nights, since 1930", kind == 2), ("lost, three or more nights, since 1930", kind == 3), ("lost, before 1930", kind == 4), ("lost, but found among the known asteroids (left_out.csv)", kind == 5), ("first row, only objects with a noted daily motion", few & moving)): I = [i for m, x in zip(M, sel) if x for i in m]; G.append((t, len(set(name[sel])), *cnt(sel), len(I), h(G1(near(S[0], I)))[:3].sum(), round(float(np.mean([h(G1(near(s, I)))[:3].sum() for s in S[1:]])), 1)))
    G.append(("numbered asteroids", len(set(q.line[i][:5] for i in range(len(q.line)))), "", "", "", len(q.line), h(G1(N))[:3].sum(), round(float(own[:3].sum()), 1))); table("groups.csv", "group,objects,marks,marks_with_a_star,by_chance,positions,stars_within_3_arcsec,stars_by_chance", G); [print("  ", *x) for x in G]
    # are the stars where they were in the year of the photograph?
    n_moved, L = moved(p, U, rows[0]); table("motion.csv", "share_of_the_motion_since_the_photograph,ln_likelihood", [(k, round(x - L[0.], 1)) for k, x in L.items()]); print("stars that moved 0.5 to 8 arcsec", n_moved, "; ln likelihood for the year of the photograph against 2016: %.1f" % (L[1.] - L[0.]))
    # brightness of the star minus the noted magnitude
    st = np.arange(-6, 6.1, .5); ok = (noted == noted) & lost; mg = lambda k: np.histogram((R[k][:, 2] - noted)[ok & low(k)], st)[0]; table("magnitudes.csv", "star_minus_noted_from,marks_with_a_star,by_chance", [(a, b, round(c, 1)) for a, b, c in zip(st, mg(0), np.mean([mg(k) for k in range(1, len(S))], 0))])
    fs = np.arange(-6, 6.01, .1); hd = lambda k: np.histogram((R[k][:, 2] - noted)[ok & low(k)], fs)[0]; cu = (hd(0) - np.mean([hd(k) for k in range(1, len(S))], 0)).cumsum(); med = float(np.interp(cu[-1] / 2, cu, fs[1:])); quarter = [round(float(np.interp(cu[-1] * x, cu, fs[1:])), 1) for x in (.25, .75)]; print("G minus noted magnitude of the stars that chance doesn't explain: median %.1f, quartiles" % med, quarter)
    names = {l[:3]: l[30:].strip() for l in re.sub(r"<[^>]*>", "", open(path("ObsCodes.html"), encoding="utf8", errors="replace").read()).split("\n")}; table("observatories.csv", "observatory,name,marks,with_a_star,by_chance", [(c, names.get(c, ""), *cnt(few & (code == c))) for c, k in collections.Counter(code[few]).most_common() if k >= 10])
    table("decades.csv", "from,marks,with_a_star,by_chance", [(y, *cnt(lost & (year >= y) & (year < y + 10))) for y in range(1870, 2000, 10) if (lost & (year >= y) & (year < y + 10)).any()])
    # trails: where along and across the trail is the star?  and is there another star at the other end?
    T = [m for m in U if len(m) > 1]; along, across, ends = collections.Counter(), collections.Counter(), collections.Counter()
    for k in range(len(S)):
        for m in T:
            z = S[k].get(m[0])
            if z is None: continue
            x, y = ((p.ra[m[-1]] - p.ra[m[0]] + 180) % 360 - 180) * np.cos(np.radians(p.de[m[0]])) * 3600, (p.de[m[-1]] - p.de[m[0]]) * 3600; D = np.hypot(x, y)
            if D < 4: continue
            u, w = (z[:, 0] * x + z[:, 1] * y) / D, (z[:, 0] * y - z[:, 1] * x) / D; b = z[:, 2] < 18.5; t = np.floor(u / D * 4 + .5) / 4
            for v in t[b & (abs(w) < 3) & (abs(t) <= 3)]: along[k > 0, float(v)] += 1
            for v in np.floor(w[b & (u > -2) & (u < D + 2)] / 3 + .5): across[k > 0, float(v * 3)] += 1
            if k == 0 and D >= 6:                                                                                   # a star (G < 18.5) within 2.5 arcsec of one end: is another star as near to the other end? The same with the trail turned around the first star's end
                e0, e1 = np.zeros(2), np.array([x, y]); d0, d1 = (np.where(b, np.hypot(*(z[:, :2] - e).T), 99) for e in (e0, e1))
                if d0.min() >= 2.5: e0, e1, d0 = e1, e0, d1
                if d0.min() < 2.5:
                    j, v = d0.argmin(), e1 - e0
                    for turn in range(0, 360, 30): c_, s_ = np.cos(np.radians(turn)), np.sin(np.radians(turn)); o = e0 + (v[0] * c_ - v[1] * s_, v[0] * s_ + v[1] * c_); d_ = np.where(b, np.hypot(*(z[:, :2] - o).T), 99); d_[j] = 99; ends[turn] += 1 + 1j * bool(d_.min() < 2.5)
    # single positions: does a star 5 to 10 arcsec away lie along the ecliptic, the way asteroids move, or across it?
    way = collections.Counter()
    for k in range(len(S)):
        for m in U:
            z = S[k].get(m[0])
            if z is None or len(m) > 1: continue
            a, d = np.radians(p.ra[m[0]]), np.radians(p.de[m[0]]); t = np.cross([0, -.39777716, .91748206], [np.cos(d) * np.cos(a), np.cos(d) * np.sin(a), np.sin(d)]); t /= np.linalg.norm(t); e_, n_ = t @ [-np.sin(a), np.cos(a), 0], t @ [-np.sin(d) * np.cos(a), -np.sin(d) * np.sin(a), np.cos(d)]
            r = np.hypot(z[:, 0], z[:, 1]); q = (r > 5) & (r < 10) & (z[:, 2] < 18); w = abs(z[q, 0] * e_ + z[q, 1] * n_) / r[q] > np.sqrt(.5); way[k > 0, "along"] += int(w.sum()); way[k > 0, "across"] += int((~w).sum())
    table("trails.csv", "where,position,stars,by_chance", [("5 to 10 arcsec from a single position, within 45 degrees of the direction of the ecliptic, and of the direction across it", x, way[False, x], round(way[True, x] / (len(S) - 1), 1)) for x in ("along", "across")] + [("along the trail (0 first position, 1 last)", v, along[False, v], round(along[True, v] / (len(S) - 1), 1)) for v in np.arange(-2, 3.1, .25)] + [("across the trail (arcsec)", v, across[False, v], round(across[True, v] / (len(S) - 1), 1)) for v in range(-30, 31, 3)] + [("another star at the other end, trail turned by (degrees)", t, int(z.imag), "") for t, z in sorted(ends.items())])
    best, X = {}, [(d, m, r, y) for d, m, r, y, x in zip(name, M, R[0], noted, few) if x]
    for (d, m, r, y), x in zip(X, prob):
        if x > 0 and (d not in best or x > best[d][0]): best[d] = x, m, r, y
    lines, near_star, out = collections.Counter(unpack(d) for d in p.name), collections.Counter(d for (d, m, r, y), x in zip(X, prob) if x >= .5), []
    for d, x in sorted(Q.items(), key=lambda t: p.ut[best[t[0]][1][0]] if t[0] in best else 0):
        if x >= .5: x1, m, r, y = best[d]; l = p.line[m[0]]; s = rows[0][int(r[3])]; out.append((d, "%.3f" % x, lines[d], per[d], near_star[d], l[77:80], l[15:32].strip(), l[32:44].strip(), l[44:56].strip(), len(m), "" if np.isnan(y) else "%.1f" % y, s[6], *("%.6f" % z for z in at_date(s, p.ut[m[0]])), "%.1f" % r[2], "%.1f" % r[1], "%.0e" % r[0]))
    table("stars.csv", "lost_object,probability,positions,marks,marks_on_a_star,observatory,date,ra,dec,positions_in_the_mark,noted_magnitude,gaia_dr3_star,star_ra,star_dec,star_g,arcsec_from_the_mark,expected_by_chance", out)
    table("classes.csv", "expected_by_chance_from,to,noted_magnitude,record_of_the_observatory,marks,marks_at_control_places,probability", [(CLASSES[a], CLASSES[a + 1], ("fits", "none", "doesn't fit")[b], ("below 75%", "75 to 85%", "85 to 93%", "above 93%")[e], int(n[a, b, e]), round(c[a, b, e], 2), round(float(np.clip(1 - (c[a, b, e] + .15) / (n[a, b, e] + .15), 0, 1)), 3)) for a in range(len(CLASSES) - 1) for b in range(3) for e in range(4)])
    json.dump(dict(lost=len(set(p.name)), left_out=len(skip), objects=len(set(name[lost])), of_one_night=len(Q), positions=len(F), marks=len(U), trails=len(T), trails_with_a_star_at_an_end=int(ends[0].real), objects_above_09=int((V >= .9).sum()), wrong_ones_expected=round(float((1 - V[V >= .9]).sum())), same_at_control_places=[int((w >= .9).sum()) for w in W], sum_of_probabilities=round(float(V.sum())), sum_at_control_places=[round(float(w.sum())) for w in W], control_places_with_the_real_classes=wrong, numbered_asteroids_that_would_be_named=real, one_half_against_the_other=[round(float(x)) for x in cross], excess_within_3_10_20_arcsec=[round(float(ex[k - 1])) for k in (3, 10, 20)], stars_that_moved=n_moved, star_minus_noted_median_quartiles=[round(med, 1), *quarter]), open(os.path.join(OUT, "counts.json"), "w"), indent=1); print(len(out), "rows in stars.csv")
