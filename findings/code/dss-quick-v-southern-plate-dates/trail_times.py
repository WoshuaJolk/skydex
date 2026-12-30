"""When was the shutter open? Beginning, end and breaks of the exposure from the asteroid trails on the image.

For every UK Schmidt photograph that holds asteroids brighter than V = 19.2, the image is straightened along each asteroid's predicted track,
so that the place along the track is a time. The tracks are put together by their median: stars on single tracks drop out.
Eight asteroids are enough where they show the exposure as logged; everywhere else up to 40 are used, and the 16 best tracks of them.
Breaks are looked for by a fit of two pieces to all tracks. The middle is measured in three ways, to find errors of a few minutes.
The images come from STScI, or, where it has none of a photograph, from the scans made in Edinburgh (SuperCOSMOS Sky Survey).
Writes trail_times.csv and trail_control.txt. About 20,000 small images are fetched the first time (two hours or so)."""
import csv, gzip, math, os, re, threading, time, urllib.parse, urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from scipy.ndimage import gaussian_filter1d, map_coordinates
from scipy.optimize import minimize
from scipy.special import erf
from orbits import NUM, places
from plates import *

CUT = os.path.join(DATA, "trails"); os.makedirs(CUT, exist_ok=True); LOG = ukst_log()
SERVER = {"SERC-ER": "poss2ukstu_red", "AAO-SES": "poss2ukstu_red", "AAO-GR": "poss2ukstu_red", "SERC-SR": "poss2ukstu_red", "SERC-I": "poss2ukstu_ir", "POSSII-N": "poss2ukstu_ir", "SERC-J": "phase2_gsc1", "SERC-EJ": "phase2_gsc1"}
EDINBURGH = {"SERC-ER": "R", "AAO-SES": "R", "AAO-GR": "R", "SERC-SR": "R", "SERC-I": "I", "POSSII-N": "N", "SERC-J": "J", "SERC-EJ": "J"}; ONE = threading.Lock()
SCAN = {"00CT": 8842}                                                 # the scan listed as J7858 is another photograph (compare_lists.py): use that one's place in the log
BY_EYE = ("OR13027", "OR16164", "I14187", "I16159", "J3387")       # unclear: two or three tracks each, and it is stars that make them look moved or broken
STARS = ("I6300", "I9460", "OR15010")                                 # the fit finds a break, but it is stars
SPOILED = {"I18716": ("90216", "133062", "158963")}                    # seen by eye, too: stars on two of these tracks, no trail to be seen on the third; the only clear trail fits the log
READ = {"I19342": ["interrupted", [0, 2], [13, 70.5], [83.5, 114]], "OR14340": ["interrupted", [1, 49], [57.5, 68.5]], "OR15295": ["interrupted", [6.5, 21.5], [25, 75]],
        "J792": ["minutes off", [5.5, 45.5]]}                          # by eye, in minutes after the log's beginning: bright asteroids burnt in (I19342), a star at the end of a trail (OR14340), a short break (OR15295), stars at the beginning (J792)
BEFORE, AFTER, STEP, BEST = 95, 110, 0.5, 16                          # minutes searched before the log's beginning and after its end; minutes per sample; asteroids put together at most


def asteroids(r, more=False, shortest=8.0):
    """asteroids with a trail of at least 8 arcsec, bright ones near the centre first: up to 8 down to V = 19.2 (18.3 on the infrared plates) within 2.5 degrees
    of the centre in both directions; with more, all others down to V = 20.0 (18.6) within 2.9 degrees, 40 together at most"""
    u = LOG.get(SCAN.get(r["plateID"], r["number"])); infrared = EDINBURGH.get(r["Survey"]) in ("I", "N")
    if r["Survey"] not in SERVER or not u or u["lst"] is None or not u["exp"] or u["exp"] < 20: return []
    j = log_middle(u); ra, de, v = places(j, SIDING_SPRING); x, y = ((ra - r["ra"] + 180) % 360 - 180) * math.cos(math.radians(r["dec"])), de - r["dec"]; far = np.maximum(abs(x), abs(y))
    i = np.where((far < 2.9) & (v > 10) & (v < (18.6 if infrared else 20.0)))[0]
    if not len(i): return []
    a, d, _ = places(j + 1 / 24, SIDING_SPRING, i); mx, my = ((a - ra[i] + 180) % 360 - 180) * 3600 * np.cos(np.radians(de[i])), (d - de[i]) * 3600; sp = np.hypot(mx, my)
    o = [n for n in np.argsort(v[i] + 0.6 * far[i]) if sp[n] * u["exp"] / 60 >= shortest]; first = [n for n in o if far[i[n]] < 2.5 and v[i[n]] < (18.3 if infrared else 19.2)][:8]
    return [dict(r=r, j=j, exp=u["exp"], k=int(i[n]), ra=float(ra[i[n]]), de=float(de[i[n]]), v=float(v[i[n]]), mx=float(mx[n]), my=float(my[n]), rate=float(sp[n])) for n in ((first + [n for n in o if n not in first])[:40] if more else first)]


def ask(url, data=None):
    with urllib.request.urlopen(url, data, timeout=120) as h: return h.read()


def from_stsci(e, size):
    q = urllib.parse.urlencode(dict(v=SERVER[e["r"]["Survey"]], r=f"{e['ra']:.6f}", d=f"{e['de']:.6f}", e="J2000", h=size, w=size, f="fits")); b = b""
    for k in range(4):
        try:
            b = ask("https://archive.stsci.edu/cgi-bin/dss_search?" + q)
            if b.startswith(b"SIMPLE") or b"Calibration and image data no" in b: break
        except OSError: pass
        time.sleep(2 * (k + 1))
    if not b: raise SystemExit("no answer from the image server")      # an error page after four tries means a damaged place in the archive's own data
    time.sleep(0.2); return b if b.startswith(b"SIMPLE") else b""


def from_edinburgh(e, size):
    """one request at a time; the first answer names the photograph that the image would be cut from"""
    h, d = e["ra"] / 15, abs(e["de"]); place = f"{int(h):02d} {int(h * 60 % 60):02d} {h * 3600 % 60:05.2f} {'-' if e['de'] < 0 else '+'}{int(d):02d} {int(d * 60 % 60):02d} {d * 3600 % 60:04.1f}"
    q = urllib.parse.urlencode(dict(coords=place, equinox=2, size=size, waveband=EDINBURGH[e["r"]["Survey"]], gif=0)).encode()
    for k in range(4):
        try:
            with ONE:
                t = ask("http://www-wfau.roe.ac.uk/sss/cgi-bin/pixel.cgi", q).decode("latin-1"); plate, link = re.search(r"plate\s+[A-Z]+\s*(\d+)", t), re.search(r"href=(http\S+?\.fits\.gz)", t)
                if plate and int(plate[1]) != e["r"]["number"]: return b""        # the atlas uses another photograph there
                if plate and link: return gzip.decompress(ask(link[1]))
        except (OSError, EOFError): pass
        time.sleep(5 * (k + 1))                                       # busy, or an answer without plate or link
    raise SystemExit("no answer from the image server in Edinburgh")


def image(e, edinburgh=False):
    """header and pixels around the asteroid's predicted place, or None if the archive has no image of this very photograph there"""
    f = os.path.join(CUT, f"{e['r']['plateID']}_{NUM[e['k']]}{'_e' * edinburgh}.fits")
    if not os.path.exists(f): b = (from_edinburgh if edinburgh else from_stsci)(e, min(12, max(4, math.ceil(e["rate"] * (100 + e["exp"] / 2) / 1800 + 1)))); open(f, "wb").write(b)
    b = open(f, "rb").read(); h = {}; i = 0
    if not b: return None
    while b[i:i + 4] != b"END ":
        c = b[i:i + 80].decode("ascii", "replace"); i += 80
        if c[8:10] == "= ": h[c[:8].strip()] = c[10:].split(" /")[0].strip().strip("'").strip()
    if (int(h["PLATENUM"]) != e["r"]["number"]) if edinburgh else h.get("PLATEID") != e["r"]["plateID"]: return None
    o = (i + 2879) // 2880 * 2880; nx, ny = int(h["NAXIS1"]), int(h["NAXIS2"])
    return h, np.frombuffer(b[o:o + nx * ny * 2], ">i2").reshape(ny, nx).astype("f4")


def track(e, h, A, aside=0.0):
    """brightness along the predicted track, in units of the sky's grain; time runs in minutes from the log's middle. aside: a parallel track (control)"""
    F = lambda k: float(h[k]); a0, d0, a, d = map(math.radians, (F("CRVAL1"), F("CRVAL2"), e["ra"], e["de"])); c = math.sin(d0) * math.sin(d) + math.cos(d0) * math.cos(d) * math.cos(a - a0)
    X, Y = math.degrees(math.cos(d) * math.sin(a - a0) / c) * 3600, math.degrees((math.cos(d0) * math.sin(d) - math.sin(d0) * math.cos(d) * math.cos(a - a0)) / c) * 3600      # arcsec east and north of the image's centre
    ux, uy, rate = e["mx"] / e["rate"], e["my"] / e["rate"], e["rate"] / 60; t = np.arange(-e["exp"] / 2 - BEFORE, e["exp"] / 2 + AFTER + .01, STEP); ac = np.arange(-9, 9.1, 0.6)
    E, N = X + t[None, :] * rate * ux + (ac[:, None] + aside) * uy, Y + t[None, :] * rate * uy - (ac[:, None] + aside) * ux
    M = np.linalg.inv(np.array([[F("CD1_1"), F("CD1_2")], [F("CD2_1"), F("CD2_2")]]) * 3600)
    S = map_coordinates(A, [M[1, 0] * E + M[1, 1] * N + F("CRPIX2") - 1, M[0, 0] * E + M[0, 1] * N + F("CRPIX1") - 1], order=1, mode="constant", cval=np.nan)
    sky = np.median(A); s = 1.4826 * np.median(abs(A - sky)) or 1.0; side = np.nanmedian(np.where(abs(ac)[:, None] > 4, S, np.nan), 0) if np.isfinite(S).any() else np.full(len(t), np.nan)
    if not aside:                                                     # how far beside the predicted track does the trail lie? That tells how good the image's positions are
        p = np.nan_to_num(np.nanmedian((S - side)[:, abs(t) < e["exp"] / 2 - 3], 1)); p = np.clip(p - np.median(p[abs(ac) > 5]), 0, None); w = p * (abs(ac - ac[np.where(abs(ac) < 3.7, p, 0).argmax()]) < 1.9); e["across"] = float((ac * w).sum() / w.sum()) if w.sum() else 0.0
    return t, (np.nanmean(S[abs(ac) < 1.8], 0) - side) / s


def shutter(T, exp):
    """put the tracks together and find when the shutter was open: list of (from, to) in minutes from the log's middle"""
    X = []; n = int(exp / STEP)
    for e, t, p in T:
        q = np.nan_to_num(np.minimum(p, 15), nan=0.0); W = np.lib.stride_tricks.sliding_window_view(q, n); level = np.median(W, 1).max()          # its own level: the best median over the length of the exposure
        off = q[q < level / 2]; grain = 1.4826 * np.median(abs(off - np.median(off))) if len(off) > 20 else 9.0
        if level > max(1.0, 2.0 * grain): X.append((np.clip(q / level, -0.5, 1.5), 60 / e["rate"], level, e, e["rate"] * min(level / grain, 8)))
    if not X: return None
    X = sorted(X, key=lambda x: -x[4])[:BEST]                           # fast asteroids with a clear trail tell the time best
    P = np.median([x[0] for x in X], 0) if len(X) > 2 else np.sqrt(np.clip(X[0][0], 0, None) * np.clip(X[-1][0], 0, None)); P = np.convolve(P, np.ones(5) / 5, "same"); lit = P > 0.5; t = T[0][1]
    edges = np.flatnonzero(np.diff(np.r_[0, lit.astype(int), 0])); parts = [[t[a], t[b - 1]] for a, b in zip(edges[::2], edges[1::2])]
    joined = []
    for p in parts:                                                   # breaks under 5 minutes are noise, and so are single pieces under 4 minutes
        if joined and p[0] - joined[-1][1] < 5: joined[-1][1] = p[1]
        else: joined.append(p)
    return dict(parts=[p for p in joined if p[1] - p[0] >= 4], n=len(X), first=-exp / 2, last=exp / 2, blur=float(np.median([x[1] for x in X])), P=P, t=t, used=[NUM[x[3]["k"]] for x in X], across=float(np.median([x[3].get("across", 0.0) for x in X])), tracks=np.array([x[0] for x in X]), rates=[x[3]["rate"] for x in X], levels=[x[2] for x in X])


def photograph(r, more=False, aside=0.0):
    for edinburgh in (False, True):                                    # Edinburgh's scans only where STScI has no image of the photograph
        T = []
        for n, e in enumerate(asteroids(r, more)):
            if n >= 8 and not T: break
            if NUM[e["k"]] in SPOILED.get(r["plateLabel"], ()): continue
            im = image(e, edinburgh)
            if im is not None: T.append((e, *track(e, *im, aside=aside)))
        if T: return T, shutter(T, T[0][0]["exp"]), "Edinburgh" if edinburgh else "STScI"
    return [], None, ""


def place(s, exp, middle):
    """for one or two tracks: the best place of an exposure of the logged length within 12 minutes of the middle found, fast asteroids count more"""
    n, side, out = int(exp / STEP), int(10 / STEP), []
    for q in s["tracks"]:
        c = np.r_[0, np.cumsum(q)]; i = np.arange(side, len(q) - n - side); m = s["t"][i] + (n - 1) * STEP / 2; i, m = i[abs(m - middle) <= 12], m[abs(m - middle) <= 12]
        out.append(m[np.argmax((c[i + n] - c[i]) / n - (c[i] - c[i - side] + c[i + n + side] - c[i + n]) / (2 * side))])
    return float(np.average(out, weights=np.square(s["rates"])))


def pieces(s):
    """the parts with the blur of the star images taken off, half an arcsec at each end"""
    ext = 0.5 * s["blur"]; return [[a + min(ext, (z - a) / 4), z - min(ext, (z - a) / 4)] for a, z in s["parts"]]


def mean(parts):
    return sum((a + z) / 2 * (z - a) for a, z in parts) / sum(z - a for a, z in parts)


def each(s, length):
    """the middle from single tracks: the best place of a trail of this length, blurred like a star, on each track alone. Returns middle, error (both in minutes), the number of asteroids that agree and the minutes that one arcsec would make"""
    near = abs(s["t"]) < length / 2 + 35; x = s["t"][near]; M = np.arange(-20, 20.1, 0.25)[:, None]; r = np.array(s["rates"]) / 60; m = []
    for q, rate in zip(s["tracks"], r):
        wide = 1.7 / rate; Z = erf((x - M + length / 2) / wide) - erf((x - M - length / 2) / wide); Z -= Z.mean(1, keepdims=True); d = q[near] - q[near].mean(); m.append(M[(Z @ d / np.sqrt((Z * Z).sum(1))).argmax(), 0])      # least squares with free level and sky
    m = np.array(m); i = np.argsort(m); c = np.cumsum(r[i] ** 2); middle = m[i][np.searchsorted(c, c[-1] / 2)]
    for _ in range(3):                                                # one arcsec counts the same for every asteroid; those far off sit on a star
        gap = abs(m - middle) * r; spread = max(0.5, 1.4826 * float(np.median(gap))); ok = gap <= 2.5 * spread; middle = float((m[ok] * r[ok] ** 2).sum() / (r[ok] ** 2).sum())
    return middle, spread / math.sqrt((r[ok] ** 2).sum()), int(ok.sum()), float(r[ok].sum() / (r[ok] ** 2).sum())


GROW = (0.5, 1, 1.5, 2, 3)                                            # arcsec by which a bright trail looks longer at each end, because it is cut off at 15 times the sky's grain; on others the ends stay where they are


def misfit(s, *edge):
    """how badly an exposure with these edges (two for each piece) fits each track, -2 ln(likelihood) up to a constant; the edges may be arrays, for many trials at once.
    Model: boxes blurred like a star (1.2 arcsec), level and sky free"""
    out = []
    for q, rate, level in zip(s["tracks"], s["rates"], s["levels"]):
        arc = 60 / rate; w = 1.2 * arc * math.sqrt(2); use = (s["t"] > s["first"] - 40) & (s["t"] < s["last"] + 95); x, y = s["t"][use], q[use] - q[use].mean(); n = len(x); total = (y * y).sum()
        F = np.r_[0, np.cumsum(gaussian_filter1d(y, 1.2 * arc / STEP, mode="nearest"))]; upto = lambda u: np.interp((u - x[0]) / STEP + 0.5, np.arange(n + 1), F)
        R = lambda u: 0.5 * u * (1 + erf(u / w / math.sqrt(2))) + w * np.exp(-(u / w) ** 2 / 2) / math.sqrt(2 * math.pi); both = lambda a, b, c, d: R(b - c) + R(a - d) - R(a - c) - R(b - d)      # product of two blurred boxes
        fits = []
        for g in GROW if level > 14.5 else (0,):
            P = []
            for a, b in zip(edge[::2], edge[1::2]): P.append((np.maximum(a - g * arc, P[-1][1]) if P else a - g * arc, b + g * arc))
            zy = sum(upto(b) - upto(a) for a, b in P); zz = sum(both(*p, *q) for p in P for q in P) / STEP - (sum(b - a for a, b in P) / STEP) ** 2 / n
            fits.append(np.log(np.maximum(total - np.where(zy > 0, zy, 0) ** 2 / np.maximum(zz, 1e-6), 1e-3 * total) / total))
        out.append(n * STEP * rate / 60 / 2.5 * np.min(fits, 0))        # independent samples: one every 2.5 arcsec
    return np.array(out)


def edges(s, parts):
    """the pieces of an exposure once more, all edges free, by the smallest misfit"""
    e = np.array(parts, float).ravel(); cost = lambda e: float(misfit(s, *e).sum()) if (np.diff(e) > 0.5).all() else 1e9
    fits = [minimize(cost, e, method="Nelder-Mead", options=dict(initial_simplex=np.vstack([e] + [e + step * (-1) ** i * np.eye(len(e))[i] for i in range(len(e))]), xatol=.05, fatol=.02, maxiter=3000)) for step in (1.5, 4.0)]
    return [list(map(float, p)) for p in min(fits, key=lambda f: f.fun).x.reshape(-1, 2)]


def best(s, *ranges, build=lambda *x: x):
    """the best of all combinations: edges, misfit on each track"""
    e = build(*[g.ravel() for g in np.meshgrid(*ranges, indexing="ij")]); m = misfit(s, *e); i = m.sum(0).argmin(); return [float(x[i]) for x in e], m[:, i]


def two_pieces(s, exp):
    """best single exposure of any length against the best two pieces that together are as long as the log says: pieces, gain on each track"""
    H, near = exp / 2, lambda c, r, d: np.arange(c - r, c + r + .01, d)
    (a, z), _ = best(s, np.arange(-H - 14, H - 11, 1.0), np.arange(-H + 11, H + 40, 1.0), build=lambda a, z: (np.minimum(a, z - 10), z)); _, one = best(s, near(a, 1, .25), near(z, 1, .25))
    build = lambda b, f, d: (b, b + f, b + f + d, np.minimum(b + exp + d, H + 80)); e, _ = best(s, np.arange(-H - 6, -H + 8.1, 2.0), np.arange(4, exp - 3.9, 2.0), np.arange(3, 76, 2.0), build=build)
    e, two = best(s, near(e[0], 1.5, .5), np.clip(near(e[1] - e[0], 1.5, .5), 3, exp - 3), near(e[2] - e[1], 1.5, .5), build=build); return [e[:2], e[2:]], one - two


def broken(s, exp):
    """was the exposure interrupted? Begun when the log says, two pieces, a break of 5 to 45 minutes, and the same break whichever asteroid is left out. Returns the pieces and how far the middle moves without one asteroid"""
    if s["n"] < 3: return None
    p, gain = two_pieces(s, exp); gap = p[1][0] - p[0][1]
    if abs(p[0][0] + exp / 2) > 4 or not 5 <= gap <= 45 or gain.sum() < 25: return None
    without = []
    for i in range(s["n"]):
        keep = [k for k in range(s["n"]) if k != i]; q, g = two_pieces(dict(s, tracks=s["tracks"][keep], rates=[s["rates"][k] for k in keep], levels=[s["levels"][k] for k in keep]), exp); without.append(mean(q))
        if g.sum() < 10 or abs(q[0][1] - p[0][1]) > 6 or abs(q[1][0] - p[1][0]) > 6: return None
    return p, max(abs(m - mean(p)) for m in without)


def judge(s, exp):
    """compare with the log: verdict, parts of the exposure in minutes from the log's middle, middle"""
    t, P, H, n = s["t"], np.clip(s["P"], 0, 1), exp / 2, s["n"]; parts = pieces(s); size = lambda p: p[1] - p[0]
    whole = lambda x: 0.85 * exp - 3 <= x <= 1.15 * exp + 5; share = float((P[(t > -H + 3) & (t < H - 3)] > 0.4).mean())
    seen = lambda p: sum(np.median(q[(t >= p[0]) & (t <= p[1])]) > 0.4 for q in s["tracks"])      # on how many tracks a piece can be seen
    main = max(parts, key=size, default=None)
    if main and whole(size(main)) and (min(main[0] + H, main[1] - H) > 10 or max(main[0] + H, main[1] - H) < -10):
        first = [p for p in parts if p[0] > -H - 10 and p[1] < main[0]] if n >= 3 and main[0] > -H + 10 else []      # short tries before it
        if n >= 3 and not first and main[0] > -H + 15:                 # a very short one at the log's time is fainter than the trail
            q = np.where(abs(t + H) < 8, P, 0); k = int(q.argmax()); quiet = P[(t > -H + 12) & (t < main[0] - 8)].max(initial=0.05)
            if q[k] > max(0.2, 2 * quiet): first = [[t[k], t[k]]]
        return "moved", first + [main], mean(first + [main])
    run = [p for p in parts if p[0] > -H - 10 and p[1] < H + 80 and size(p) >= 3]
    if n >= 2 and len(run) > 1:                                        # one asteroid isn't enough here: a star on the track looks like a piece of trail
        gaps = [q[0] - p[1] for p, q in zip(run, run[1:])]; late = run[-1][1] - H; far = np.ones(len(t), bool)
        for a, z in run: far &= ~((t > a - 1.5 * s["blur"] - 4) & (t < z + 1.5 * s["blur"] + 4))
        if whole(sum(map(size, run))) and sum(map(size, run[:-1])) < 0.9 * exp and max(gaps) >= 8 and late >= 8 and abs(late - sum(gaps)) <= 12 and abs(run[0][0] + H) <= 10 and all(size(p) >= 5 and seen(p) >= min(n, 3) for p in run[1:]) and (P[far] > 0.4).mean() < 0.1:
            return "interrupted", run, mean(run)
    core = [p for p in parts if p[1] > -H + 3 and p[0] < H - 3]            # the parts that touch the logged exposure
    if core and share >= (0.85 if n >= 3 else 0.6):
        a, z = core[0][0], core[-1][1]
        if abs(a + H) <= 10 and abs(z - H) <= 10: return "as logged", [[a, z]], (a + z) / 2
        if n >= 3 and abs(a + H) <= 25 and abs(z - H) <= 25: return "other length", [[a, z]], (a + z) / 2
    return "unclear", parts, None


def together(s, exp, spread=False):
    """the middle once more: the best place of an exposure of the logged length on all tracks together; with spread, how much it changes if the asteroids are left out in turn (jackknife error)"""
    n, place = s["n"], lambda s: best(s, np.arange(-20, 20.1, 0.25), build=lambda m: (m - exp / 2, m + exp / 2))[0][0] + exp / 2
    if not spread: return place(s)
    m = [place(dict(s, tracks=s["tracks"][k], rates=[s["rates"][i] for i in k], levels=[s["levels"][i] for i in k])) for k in ([i for i in range(n) if i != j] for j in range(n))]; return max(0.3, math.sqrt((n - 1) / n * float(np.square(np.array(m) - np.mean(m)).sum())))      # the steps are 0.25 minutes


def verdict(r, T, s):
    """all measures together. v: verdict; parts: pieces in minutes from the log's middle; middle; three: the middle by three measures; error: of the best of them; out: largest change of the middle if one asteroid is left out"""
    exp, label, n = T[0][0]["exp"], r["plateLabel"], s["n"]; v, parts, middle = judge(s, exp); out = error = None; three = []
    if v != "moved" and len(parts) < 3 and label not in STARS:
        gap = broken(s, exp)
        if gap: v, (parts, out) = "interrupted", gap; middle = mean(parts)
    if v == "moved" and n < 3: middle = place(s, exp, middle); parts = [[middle - exp / 2, middle + exp / 2]]
    if v != "unclear" and len(parts) > 1 and out is None: parts = edges(s, [[a, max(z, a + 1)] for a, z in parts]); middle = mean(parts)      # begun again, or several breaks
    if v in ("as logged", "other length") or v == "moved" and n >= 3 and len(parts) == 1:
        here = middle if v == "moved" else 0.0; z = dict(s, t=s["t"] - here); m, error, _, per = each(z, parts[0][1] - parts[0][0] if v == "other length" else exp); three = [middle, here + m]
        if n >= 3:
            three.append(here + together(z, exp)); middle = sorted(three)[1]
            if v == "moved" or abs(middle) > 3: error = min(error, together(z, exp, True))
            if v != "moved" and max(three) - min(three) <= 3 and error < 2 and abs(middle) > max(4, 1.5 * per): v = "minutes off"      # by all three measures, and more than 1.5 arcsec, too much for an error in the image's positions
    if label in BY_EYE: v = "unclear"
    if label in READ: v, parts = READ[label][0], [[a - exp / 2, z - exp / 2] for a, z in READ[label][1:]]; middle = mean(parts); three, error, out = [], None, None
    return dict(v=v, parts=parts, middle=middle, three=three, error=error, out=out)


def study(r):
    """first the 8 best asteroids; all others, too, if fewer than 3 of them show a trail, if they don't show the exposure as logged or if its middle is more than 3 minutes off"""
    T, s, where = photograph(r); f = verdict(r, T, s) if s else None; more = not T or not s or s["n"] < 3 or f["v"] != "as logged" or max(map(abs, f["three"])) > 3 or r["plateLabel"] in READ
    if more: T, s, where = photograph(r, True); f = verdict(r, T, s) if s else None
    beside = photograph(r, more, aside=40.0)[1]; back = s and dict(s, t=-s["t"][::-1], tracks=s["tracks"][:, ::-1])      # the control for the breaks: the same tracks backwards in time
    return T, s, where, f, beside, back and broken(back, T[0][0]["exp"])


if __name__ == "__main__":
    rows = [r for r in southern(stsci()) if r["Survey"] in SERVER]; table, control = [], Counter(); many = lambda n: "3 or more" if n >= 3 else "1 or 2"; tell = lambda x, sign="+": "" if x is None else format(x, sign + ".1f")
    with ThreadPoolExecutor(3) as pool: results = list(pool.map(study, rows))
    searched = sum(bool(x[0]) for x in results); sure = [(T[0][0]["j"], f["middle"]) for T, s, where, f, _, _ in results if f and f["v"] == "moved" and s["n"] >= 2]
    for r, (T, s, where, f, beside, _) in zip(rows, results):
        if beside: control[(many(beside["n"]), judge(beside, T[0][0]["exp"])[0])] += 1
        if not T: continue
        j, exp = T[0][0]["j"], T[0][0]["exp"]; row = dict(survey=r["Survey"], plate_id=r["plateID"], plate_label=r["plateLabel"], listed_UT=r["listed"][:16], log_middle_UT=cal(j), exposure_min=exp, images=where)
        if not s: table.append(row | dict(asteroids=0, verdict="unclear")); continue      # no trail to be seen
        v, parts = f["v"], f["parts"]
        if v == "moved" and s["n"] == 1 and not any(abs(j - a) < 1.6 and abs(f["middle"] - b) < 6 for a, b in sure): v = "unclear"      # a single asteroid counts only with a neighbour that has the same shift
        clock = lambda m: cal(j + m / 1440)[11:]; known = v != "unclear"; three = (f["three"] if known else []) + [None] * 3
        table.append(row | dict(asteroids=s["n"], verdict=v, beginning_minus_log_min=tell(parts[0][0] + exp / 2) if known else "", end_minus_log_min=tell(parts[-1][1] - exp / 2) if known else "", middle_minus_log_min=tell(f["middle"]) if known else "",
                                by_the_ends=tell(three[0]), by_single_tracks=tell(three[1]), by_all_tracks=tell(three[2]), error_min=tell(f["error"] if known else None, ""), change_without_one_min=tell(f["out"] if v == "interrupted" else None, ""), minutes_per_arcsec=f"{s['blur']:.1f}", across_arcsec=f"{s['across']:+.1f}" if three[2] is not None and s["n"] >= 4 else "",
                                open_UT="; ".join(f"{clock(a)}-{clock(z)}" if z - a > 1 else "about " + clock(a) for a, z in parts) if v in ("moved", "interrupted") else "", asteroid_numbers=" ".join(s["used"])))
    with open(os.path.join(HERE, "trail_times.csv"), "w", newline="") as f: w = csv.DictWriter(f, max(table, key=len).keys(), restval=""); w.writeheader(); w.writerows(table)
    wrong = lambda g: sum(c for (k, v), c in control.items() if k == g and v != "unclear" and (g == "3 or more" or v != "moved")); backwards = [r["plateLabel"] for r, x in zip(rows, results) if x[5]]
    open(os.path.join(HERE, "trail_control.txt"), "w").write(f"{searched} photographs searched again with every track moved 40 arcsec sideways: an exposure found on {wrong('3 or more')} with 3 or more tracks, on {wrong('1 or 2')} with 1 or 2; {control[('1 or 2', 'moved')]} more with 1 or 2 look moved, which alone doesn't count\n"
        f"The search for breaks was repeated with the tracks backwards in time: it found one on {len(backwards)} photographs\n")
    print(len(table), "photographs", dict(Counter((many(t["asteroids"]), t["verdict"]) for t in table))); print("control", searched, dict(control), "backwards", backwards)
