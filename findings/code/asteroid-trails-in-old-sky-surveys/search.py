"""The search: every asteroid brighter than the limit on every photograph, and what the archive lists around it from that photograph alone. Rules and words: RULES.md.

1. pairs.npz      asteroid and photograph: the place at the middle of the exposure, first quickly (near.c), then exactly (integrate.c)
2. objects/*.npz  objects of the SuperCOSMOS archive seen on one photograph only, around these places (GAVO data centre, 1,138 questions, about 1.5 hours)
3. pairs2, objects2  the same again for photographs whose middle turned out to be more than 6 minutes off, and for those of other_times.csv, at the right time
python3 search.py          everything
python3 search.py 40       only 40 photographs, drawn at random (a quick test)"""
import collections, csv, io, json, queue, sys, threading, time, urllib.request
from orbits import *; from rules import *
WORK = os.environ.get("WORK", os.path.join(HERE, "work")); wpath = lambda *n: os.path.join(WORK, *n)
BAND = {1: "b", 2: "r2", 3: "i", 4: "r1", 5: "r1", 6: "b", 7: "r2", 8: "i", 9: "r1"}                                  # survey of the archive: which of its four columns
LIMIT = {1: 20.0, 2: 19.8, 3: 18.8, 4: 19.8, 5: 18.6, 6: 20.0, 7: 19.8, 8: 18.8, 9: 18.6}                            # faintest asteroid (computed V) looked for
FIRST_PALOMAR = (5, 9)                                                                                                # these are known by their date in the archive, not by their number
MARGIN = 14.                                                                                                          # arcsec beyond the ends of the trail
BLUE = {327996: 10., 590324: 10., 328475: 12., 328759: 13.}      # fields 316, 500, 795, 1079 of the first Palomar survey: the archive has the blue photograph in place of the red one (RULES.md); minutes of exposure


class Plates:
    def __init__(s, pick=None):
        s.all = json.load(open(path("plates.json"))); g = lambda k: np.array([p[k] for p in s.all]); s.id, s.survey, s.ra, s.de, s.mjd, s.exp, s.number, s.field, s.sitename = (g(k) for k in ("plate", "survey", "ra", "de", "mjd", "exp", "number", "field", "site")); s.site = np.array([SITE[x] for x in s.sitename]); s.listed, s.listed_exp, s.exp = s.mjd.copy(), s.exp, np.array([BLUE.get(int(i), e) for i, e in zip(s.id, s.exp)])
        s.half = np.where(np.isin(s.survey, FIRST_PALOMAR), 3.35, 3.25) * 3600; s.year = (s.mjd - 51544.5) / 365.25 + 2000; s.limit = np.array([LIMIT[x] for x in s.survey]); s.pick = np.arange(len(s.all)) if pick is None else pick
        first, seen = np.isin(s.survey, FIRST_PALOMAR), set(); s.again = np.array([bool(f and n in seen or (f and seen.add(n))) for f, n in zip(first, s.number)])      # 60 photographs of the first Palomar survey stand in the list twice


def weights(t): t = np.asarray(t, float); return np.stack([np.prod([(t - SHIFTS[m]) / (SHIFTS[k] - SHIFTS[m]) for m in range(5) if m != k], 0) for k in range(5)], -1)


def sky(x, y, ra0, de0):
    """tangent plane around (ra0, de0), arcsec east and north, to right ascension and declination"""
    x, y = x / AS, y / AS; a, d = np.radians(ra0), np.radians(de0); c = np.cos(d) - y * np.sin(d); return (np.degrees(np.arctan2(x, c)) + ra0) % 360, np.degrees(np.arctan2(np.sin(d) + y * np.cos(d), np.hypot(x, c)))


def pairs(p, o, name="pairs"):
    f = wpath(name + ".npz")
    if os.path.exists(f): return dict(np.load(f))
    big = np.where((o.el[:, 6] < 18) & (o.el[:, 1] * (1 - o.el[:, 0]) >= 1))[0]; k = p.pick; q, a, O, V = near(o.el[big], p.mjd[k] + 2400000.5, p.ra[k], p.de[k], p.site[k], 20.3, 4.55 * 3600); q = k[q]; O = O.astype(float); r = {}
    for name, h in (("0", 0.), ("1", 1 / 24.)): w = weights(np.zeros(len(q)) + h); r["x" + name], r["y" + name] = (O[:, :, 0] * w).sum(1), (O[:, :, 1] * w).sum(1)
    k = np.where((abs(r["x0"]) < p.half[q]) & (abs(r["y0"]) < p.half[q]) & (V < p.limit[q]))[0]; q = q[k]; row = big[a[k]]; ra, de = sky(r["x0"][k], r["y0"][k], p.ra[q], p.de[q]); r1, d1 = sky(r["x1"][k], r["y1"][k], p.ra[q], p.de[q])
    A = dict(plate=q, ast=o.id[row], near_ra=ra, near_de=de, rate=np.hypot(wrap(r1 - ra) * np.cos(np.radians(de)), d1 - de) * 3600); print(len(q), "pairs of an asteroid and a photograph,", len(np.unique(row)), "asteroids", flush=True)
    u, w = np.unique(row, return_inverse=True); X = np.empty((len(q), 5)); pull = o.el[o.row(BIG)]; ut = p.mjd[q] + 2400000.5
    for z in range(0, len(u), 12000): k = np.where((w >= z) & (w < z + 12000))[0]; X[k] = np.stack(exact(o.el[u[z:z + 12000]], pull, w[k] - z, ut[k], p.site[q[k]]), 1)
    A.update(ra=X[:, 0], de=X[:, 1], mx=X[:, 2], my=X[:, 3], V=X[:, 4]); os.makedirs(WORK, exist_ok=True); np.savez(f, **A); return A


def ask(rows, c):
    """objects of the archive from one photograph only, in column c, around the places rows = [(id, right ascension, declination, radius in degrees)]"""
    b = "asteroid-trails"; t = "".join("<TR><TD>%d</TD><TD>%.6f</TD><TD>%.6f</TD><TD>%.6f</TD></TR>" % r for r in rows); F = "".join('<FIELD name="%s" datatype="%s"/>' % f for f in (("id", "int"), ("ra", "double"), ("de", "double"), ("rad", "double")))
    vo = '<?xml version="1.0"?><VOTABLE version="1.3" xmlns="http://www.ivoa.net/xml/VOTable/v1.3"><RESOURCE><TABLE name="t">' + F + "<DATA><TABLEDATA>" + t + "</TABLEDATA></DATA></TABLE></RESOURCE></VOTABLE>"
    Q = "SELECT t.id, s.objid{0}, s.epoch, s.raj2000, s.dej2000, s.classmag{0}, s.ellip{0} FROM tap_upload.t AS t JOIN supercosmos.sources AS s ON 1 = CONTAINS(POINT(s.raj2000, s.dej2000), CIRCLE(t.ra, t.de, t.rad)) WHERE s.nplates = 1 AND s.objid{0} IS NOT NULL".format(c)
    P = (("REQUEST", "doQuery"), ("LANG", "ADQL"), ("FORMAT", "csv"), ("MAXREC", "3000000"), ("UPLOAD", "t,param:up"), ("QUERY", Q)); T = "".join('--%s\r\nContent-Disposition: form-data; name="%s"\r\n\r\n%s\r\n' % (b, n, v) for n, v in P)
    T += '--%s\r\nContent-Disposition: form-data; name="up"; filename="t.xml"\r\nContent-Type: application/x-votable+xml\r\n\r\n%s\r\n--%s--\r\n' % (b, vo, b)
    for k in range(8):
        try: r = urllib.request.urlopen(urllib.request.Request("https://dc.g-vo.org/tap/sync", T.encode(), {"Content-Type": "multipart/form-data; boundary=" + b}), timeout=400).read().decode(); break
        except OSError as e: err = e; time.sleep(10 * (k + 1))
    else: raise err
    L = [x for x in list(csv.reader(io.StringIO(r)))[1:] if len(x) == 7]; f = lambda i: np.array([float(x[i]) if x[i] else np.nan for x in L]); return dict(id=np.array([int(x[0]) for x in L], "i4"), o=np.array([int(x[1]) for x in L], "i8"), ep=f(2), ra=f(3), de=f(4), m=f(5).astype("f4"), e=f(6).astype("f4"))


def objects(p, A, name="objects", size=600, threads=4):
    os.makedirs(wpath(name), exist_ok=True); jobs, left = queue.Queue(), []; s = p.survey[A["plate"]]
    for c in ("b", "r2", "r1", "i"):
        k = np.where(np.isin(s, [z for z in BAND if BAND[z] == c]))[0]
        for j in range(0, len(k), size):
            f = wpath(name, "%s%04d.npz" % (c, j // size)); left.append(f)
            if not os.path.exists(f): jobs.put((f, c, k[j:j + size]))
    def work():
        while True:
            try: f, c, k = jobs.get_nowait()
            except queue.Empty: return
            r = np.minimum(A["rate"][k] * p.exp[A["plate"][k]] / 120 + MARGIN, 75.) / 3600; g = ask([(int(i), float(A["near_ra"][i]), float(A["near_de"][i]), float(x)) for i, x in zip(k, r)], c); np.savez_compressed(f + ".part.npz", **g); os.rename(f + ".part.npz", f)
            if jobs.qsize() % 50 == 0: print(jobs.qsize(), "questions left", flush=True)
    T = [threading.Thread(target=work) for _ in range(threads)]; [t.start() for t in T]; [t.join() for t in T]
    Z = [np.load(f) for f in left]; return {c: np.concatenate([z[c] for z in Z]) for c in ("id", "o", "ep", "ra", "de", "m", "e")}


def on_track(p, A, H):
    """the objects of the right photograph only: minutes along the asteroid's track after the assumed middle, arcsec across it"""
    i = H["id"]; q = A["plate"][i]; s = H["o"] >> 48; first = np.isin(p.survey[q], FIRST_PALOMAR); late = H["ep"] - p.year[q]; own = np.where(first, np.isin(s, FIRST_PALOMAR) & (late > -.003) & (late < .0095), (H["o"] >> 32) == p.id[q]); H = {c: v[own] for c, v in H.items()}
    # the archive gives every object a date: only those with the usual date of the photograph count (about one in twenty has another one)
    i = H["id"]; q = A["plate"][i]; d = np.rint(H["ep"] * 1000).astype(int); u, w, c = np.unique(q.astype("i8") * 10 ** 7 + d, return_inverse=True, return_counts=True); k = np.lexsort((-c, u // 10 ** 7)); z, f = np.unique((u // 10 ** 7)[k], return_index=True); usual = np.zeros(len(p.id), int); usual[z] = (u % 10 ** 7)[k][f]; own = d == usual[q]; H = {c: v[own] for c, v in H.items()}
    i = H["id"]; dx, dy = wrap(H["ra"] - A["ra"][i]) * np.cos(np.radians(A["de"][i])) * 3600, (H["de"] - A["de"][i]) * 3600; mx, my = A["mx"][i], A["my"][i]; v = np.hypot(mx, my); H.update(plate=A["plate"][i], along=(dx * mx + dy * my) / v / v * 60, across=(dx * my - dy * mx) / v)
    k = np.lexsort((H["along"], i, H["plate"])); return {c: v[k] for c, v in H.items()}


def usual(p, A, H):
    """archive's magnitude minus computed V, median of each survey, from objects that are alone on their track and as elongated as a whole trail. For a small sample of photographs the published values are taken"""
    f = os.path.join(HERE, "counts.json")
    if len(np.unique(A["plate"])) < 1000 and os.path.exists(f): d = json.load(open(f))["usual_magnitude_difference"]; return np.array([d.get(str(z), np.nan) for z in range(10)])
    q = A["plate"][H["id"]]; V = A["V"][H["id"]]; k = np.where((abs(H["across"]) < 1.5) & (V > 16) & (V < 19) & np.isfinite(H["m"]))[0]; i = H["id"][k]; q, V = q[k], V[k]; ok = (np.bincount(i, minlength=len(A["ast"]))[i] == 1) & (H["e"][k] > elongation(np.hypot(A["mx"], A["my"])[i] * p.exp[q] / 60, np.isin(p.survey[q], FIRST_PALOMAR)) - .05); s = p.survey[q]
    return np.array([np.median((H["m"][k] - V)[ok & (s == z)]) if (ok & (s == z)).sum() > 20 else np.nan for z in range(10)])


def middles(p, A, H, U):
    """photograph by photograph (rules.middle): minutes from the assumed middle to the measured one, arcsec by which all objects lie beside the tracks, objects on the tracks, error of the middle (minutes),
    minutes between the first and the last piece, error of that, beginning and end of an interruption (minutes after the middle), 1 if the listed time was needed, 2 if the error is large and the listed time doesn't fit"""
    M = np.full((len(p.id), 9), np.nan); q, i = H["plate"], H["id"]; fits = right_brightness(H["m"], A["V"][i], U[p.survey[q]]); speed = np.hypot(A["mx"], A["my"])[i] / 60
    for z in np.unique(q):
        a, b = np.searchsorted(q, [z, z + 1]); t, c = H["along"][a:b], H["across"][a:b]; near = abs(c) < 1.5
        if p.again[z] or near.sum() < FEW: continue
        off = np.median(c[near]); r = middle(t, c - off, fits[a:b], speed[a:b], i[a:b], p.exp[z], p.survey[z] != 8)                 # the lists have 60 or 90 minutes for all infrared photographs of the second Palomar survey
        if not r: continue
        m, e = r[:2]; d = m + (p.mjd[z] - p.listed[z]) * 1440; use = 0      # few asteroids: the listed time, if it fits, counts with an error of 2 minutes
        if e > 3 and p.all[z]["known"] and p.survey[z] != 8 and int(p.id[z]) not in BLUE: use = 1 if abs(d) < 3 * np.hypot(e, 2) else 2
        if use == 1: m, e = m - d * e * e / (e * e + 4), 2 * e / np.hypot(e, 2)
        if e < GOOD: k = abs(c - off) < HALF; M[z] = m, off, r[4], e, r[2], r[3], *(interrupted(t[k] - m, i[a:b][k], r[2]) or (np.nan, np.nan)), use
    return M


def longer(p, M):
    """exposures that were longer than the list says (at least 40 objects; the pieces of the trails fill about 95 % of the exposure)"""
    return np.where((M[:, 2] >= 40) & (M[:, 4] / .95 > p.exp + np.maximum(5, 3 * M[:, 5])), np.round(M[:, 4] / .95), p.exp)


def load(pick=None):
    p, o = Plates(pick), Orbits(); A = pairs(p, o); H = on_track(p, A, objects(p, A)); U = usual(p, A, H); M = middles(p, A, H, U); L = longer(p, M)
    # second look: right times for photographs that were more than 6 minutes off or 10 minutes longer than listed, or whose time nobody knew (other_times.csv)
    other = {int(r["plate_id"]): float(r["middle_MJD"]) for r in csv.DictReader(open(os.path.join(HERE, "other_times.csv")))}; k = [z for z in p.pick if p.id[z] in other and not p.again[z] or abs(M[z, 0]) > 6 or L[z] > p.exp[z] + 10]
    p.other = np.isin(p.id, list(other))
    for z in k: p.mjd[z] = other.get(int(p.id[z]), p.mjd[z] + np.nan_to_num(M[z, 0]) / 1440)
    p.exp = np.where(np.isin(np.arange(len(L)), k), L, p.exp); p.year = (p.mjd - 51544.5) / 365.25 + 2000; p.pick, first = np.array(k), p.pick; B = pairs(p, o, "pairs2"); G = on_track(p, B, objects(p, B, "objects2")); p.pick = first; drop = lambda X: ~np.isin(X["plate"], k); n = len(A["ast"]); G["id"] = G["id"] + n
    A["V"] = np.where(drop(A), A["V"], np.nan); keep = drop(H); H = {c: np.concatenate([H[c][keep], G[c]]) for c in H}; A = {c: np.concatenate([A[c], B[c]]) for c in A}; s = np.lexsort((H["along"], H["id"], H["plate"])); H = {c: v[s] for c, v in H.items()}; M = middles(p, A, H, U); p.exp = longer(p, M); return p, o, A, H, M, U


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 0; p = Plates(); beta = abs(np.degrees(np.arcsin(np.sin(np.radians(p.de)) * .917482 - np.cos(np.radians(p.de)) * .397777 * np.sin(np.radians(p.ra)))))
    pick = np.sort(np.random.default_rng(1).choice(np.where(beta < 15)[0], n, replace=False)) if n else None; p, o, A, H, M, U = load(pick); print(len(H["id"]), "objects around", len(A["ast"]), "places;", np.isfinite(M[:, 0]).sum(), "photographs with a measured middle")
