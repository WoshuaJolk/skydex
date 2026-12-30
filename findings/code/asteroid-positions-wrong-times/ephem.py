"""Where an asteroid stood, 1800 to 1993, as seen from an observatory; and the old positions compared with that.

Orbits: JPL Small-Body Database (epoch 2026-06-09), carried back by integrate.c: Sun, planets and Moon from JPL DE440, 16 asteroids, relativity.
Checked against JPL Horizons: main-belt asteroids agree within 0.6 arcsec from 1800 on. Asteroids that come nearer to the Sun than 1 au are left out."""
import collections, json, os, re, shutil, subprocess, sys, tempfile, time, warnings
import numpy as np
warnings.filterwarnings("ignore")
from jplephem.spk import SPK
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.environ.get("DATA", os.path.join(HERE, "data")); path = lambda n: os.path.join(DATA, n)
AU, LIGHT, GM, EPOCH, STEP, KEEP = 149597870.700, 173.1446326742403, 0.2959122082855911e-3, 2461200.5, -2.0, 4      # km, au/day, au3/day2, JD, days, steps per node
K = SPK.open(path("de440.bsp")); BIG = "1 2 3 4 7 10 15 16 31 52 65 87 88 107 511 704".split()
_J = [r for r in json.load(open(path("orbits.json")))["data"] if float(r[2]) == EPOCH]; ORBIT = {int(r[0]): [float(x) for x in r[3:9]] for r in _J}; NAME = {int(r[0]): r[1] or "" for r in _J}; HG = {int(r[0]): (float(r[9] or 99), float(r[10] or .15)) for r in _J}
_Y = [1800, 1810, 1820, 1830, 1840, 1850, 1860, 1870, 1880, 1885, 1890, 1895, 1900, 1905, 1910, 1915, 1920, 1925, 1930, 1935, 1940, 1945, 1950, 1955, 1960, 1965, 1970, 1975, 1980, 1985, 1990, 1995]
_T = [13.7, 12.5, 12.0, 7.5, 5.7, 7.1, 7.9, 1.6, -5.4, -5.6, -5.9, -6.2, -2.7, 3.9, 10.5, 17.2, 21.2, 23.6, 24.0, 23.9, 24.3, 26.8, 29.1, 31.1, 33.2, 35.7, 40.2, 45.5, 50.5, 54.3, 56.9, 60.8]
tt = lambda ut: ut + np.interp(2000 + (np.asarray(ut) - 2451545) / 365.25, _Y, _T) / 86400                           # Universal Time to Terrestrial Time
body = lambda a, b, t: K[a, b].compute(t).T / AU
wrap = lambda z: (z + 180) % 360 - 180


def jd(y, m, d):
    a = (14 - m) // 12; y, m = y + 4800 - a, m + 12 * a - 3; i = np.floor(d); return i + (153 * m + 2) // 5 + 365 * y + y // 4 - y // 100 + y // 400 - 32045 - .5 + (d - i)


def sidereal(ut): d = ut - 2451545; return (280.46061837 + 360.98564736629 * d + .000387933 * (d / 36525) ** 2) % 360


def _start(nums):
    e, a, i, om, w, M = np.array([ORBIT[n] for n in nums]).T; i, om, w, M = map(np.radians, (i, om, w, M)); Q = M + e * np.sin(M)
    for _ in range(80): Q -= (Q - e * np.sin(Q) - M) / (1 - e * np.cos(Q))
    n = np.sqrt(GM / a ** 3); f = 1 - e * np.cos(Q); b = np.sqrt(1 - e * e); ob = np.radians(84381.448 / 3600)
    P = np.cos(om) * np.cos(w) - np.sin(om) * np.sin(w) * np.cos(i), np.sin(om) * np.cos(w) + np.cos(om) * np.sin(w) * np.cos(i), np.sin(w) * np.sin(i)
    R = -np.cos(om) * np.sin(w) - np.sin(om) * np.cos(w) * np.cos(i), -np.sin(om) * np.sin(w) + np.cos(om) * np.cos(w) * np.cos(i), np.cos(w) * np.sin(i)
    def turn(x, y): X, Y, Z = (p * x + q * y for p, q in zip(P, R)); return np.stack([X, Y * np.cos(ob) - Z * np.sin(ob), Y * np.sin(ob) + Z * np.cos(ob)], 1)
    s, v = K[0, 10].compute_and_differentiate(EPOCH); return np.concatenate([turn(a * (np.cos(Q) - e), a * b * np.sin(Q)) + s / AU, turn(-a * n / f * np.sin(Q), a * n * b / f * np.cos(Q)) + v / AU], 1)


def _planets(steps, d):
    from scipy.integrate._ivp import dop853_coefficients as rk
    t = (EPOCH + STEP * (np.arange(steps)[:, None] + rk.C[:12][None, :])).ravel(); emb = body(0, 3, t)
    np.stack([body(0, 10, t), body(0, 1, t), body(0, 2, t), emb + body(3, 399, t), emb + body(3, 301, t)] + [body(0, i, t) for i in range(4, 10)], 1).tofile(d + "/planets.bin")
    np.concatenate([rk.A[:12, :12].ravel(), rk.B]).astype("f8").tofile(d + "/rk.bin")


node = lambda ut: np.rint((EPOCH - tt(ut)) / (-STEP * KEEP)).astype(int)


def states(nums, which, nodes, d):
    """positions and velocities of nums[which[j]] at node nodes[j], barycentric"""
    exe = path("integrate")
    if not os.path.exists(exe): subprocess.run(["cc", "-O3", "-march=native", "-ffast-math", "-fopenmp", os.path.join(HERE, "integrate.c"), "-o", exe, "-lm"], check=True)
    allnums = [int(b) for b in BIG] + list(nums); _start(allnums).tofile(d + "/start.bin"); u, back = np.unique(np.asarray(nodes).astype(np.int64) * 10 ** 7 + np.asarray(which) + len(BIG), return_inverse=True)
    np.stack([u // 10 ** 7, u % 10 ** 7], 1).astype(np.int32).tofile(d + "/want.bin"); steps = int(u[-1] // 10 ** 7) * KEEP
    if not os.path.exists(d + "/planets.bin") or os.path.getsize(d + "/planets.bin") < steps * 12 * 11 * 24: _planets(steps, d)
    subprocess.run([exe, d, str(steps), str(len(allnums)), str(KEEP), str(STEP), str(len(BIG)), str(len(u))], check=True, env=dict(os.environ, OMP_WAIT_POLICY="passive")); return np.fromfile(d + "/out.bin").reshape(-1, 6)[back]


def place(S, nodes, ut, site):
    """right ascension and declination (J2000, degrees), distance from the observatory and from the Sun (au), phase angle (radians)"""
    t = tt(ut); tn = EPOCH + nodes * STEP * KEEP; un, iv = np.unique(tn, return_inverse=True); s, v = K[0, 10].compute_and_differentiate(un); r, v = S[:, :3] - s.T[iv] / AU, S[:, 3:] - v.T[iv] / AU
    th = np.radians(sidereal(ut) + site[:, 0]); g = 6378.137 / AU; sun = body(0, 10, t); eye = body(0, 3, t) + body(3, 399, t) + np.stack([g * site[:, 1] * np.cos(th), g * site[:, 1] * np.sin(th), g * site[:, 2]], 1)
    r2 = (r * r).sum(1); u = GM / r2 ** 1.5; p = (r * v).sum(1) / r2; q = (v * v).sum(1) / r2 - u; lt = 0.
    for _ in range(3):
        d = t - lt - tn; f = 1 - u * d ** 2 / 2 + u * p * d ** 3 / 2 + u * (3 * q - 15 * p * p + u) * d ** 4 / 24 + u * p * (7 * p * p - 3 * q - u) * d ** 5 / 8
        y = r * f[:, None] + v * (d - u * d ** 3 / 6 + u * p * d ** 4 / 4 + u * (9 * q - 45 * p * p + u) * d ** 5 / 120)[:, None] + sun - eye; D = np.sqrt((y * y).sum(1)); lt = D / LIGHT
    h = y + eye - sun; hel = np.sqrt((h * h).sum(1)); return np.degrees(np.arctan2(y[:, 1], y[:, 0])) % 360, np.degrees(np.arcsin(y[:, 2] / D)), D, hel, np.arccos(np.clip((h * y).sum(1) / hel / D, -1, 1))


def number(s): c = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"; return 620000 + sum(c.index(x) * 62 ** k for k, x in enumerate(s[4:0:-1])) if s[0] == "~" else c.index(s[0]) * 10000 + int(s[1:5])


def angle(s):
    """value in units of the first number, and the size of the last printed digit in the same units"""
    g, p = (-1 if s[0] == "-" else 1), s.replace("+", " ").replace("-", " ").split(); x = sum(float(v) / 60 ** k for k, v in enumerate(p)); return g * x, 60. ** -(len(p) - 1) * 10. ** -(len(p[-1].split(".")[1]) if "." in p[-1] else 0)


class Positions:
    """The old positions (line = the 80 columns of the Minor Planet Center) and how far each is from the computed place (X, Y: arcsec, observed minus computed)."""

    def __init__(s):
        f = path("positions.npz")
        if not os.path.exists(f): s._compute(f)
        z = np.load(f); s.line, s.num, s.ut, s.ra, s.de, s.dra, s.dde, s.code, s.ref, s.site, s.X, s.Y, s.mag = (z[k] for k in "line num ut ra de dra dde code ref site X Y mag".split())
        s.year = np.array([int(l[15:19]) for l in s.line]); s.r = np.hypot(s.X, s.Y); s.ok = np.isfinite(s.r) & (abs(s.de) < 89); s.night = np.floor(s.ut + s.site[:, 0] / 360).astype(int); s.rough = s.dra > 15.01; s.step = np.array([10. ** -len(str(l[26:32]).strip()) for l in s.line])      # step: one unit of the last printed digit of the day
        # usual scatter of one observatory in one year, from finely printed places nearer than 30 arcsec; at least 1", at most 12". The rounding of the printed place is added.
        G = collections.defaultdict(list); rd = .29 * np.stack([s.dra * np.cos(np.radians(s.de)), s.dde]); sig = np.full(len(s.ut), 3.)
        for i in np.where(s.ok)[0]: G[s.code[i], s.year[i]].append(i)
        for k in G.values(): k = np.array(k); f = k[rd[:, k].max(0) < 3]; a = np.r_[s.X[f], s.Y[f]]; a = a[abs(a) < 30]; sig[k] = np.clip(1.4826 * np.median(abs(a)), 1, 12) if len(a) >= 16 else 3.
        s.sx, s.sy = np.hypot(sig, rd[0]), np.hypot(sig, rd[1]); s.sigma = np.hypot(s.sx, s.sy) / np.sqrt(2); s.off = s.ok & (s.r > 5 * s.sigma) & (s.r > 6)

    def _compute(s, f):
        codes = {}
        for l in re.sub(r"<[^>]*>", "", open(path("ObsCodes.html"), encoding="utf8", errors="replace").read()).split("\n"):
            try: codes[l[:3]] = tuple(float(l[a:b]) for a, b in ((4, 13), (13, 21), (21, 30)))
            except ValueError: codes[l[:3]] = (0., 0., 0.)
        L = [l.rstrip("\n") for l in open(path("old_positions.txt"), encoding="latin1") if l[14] not in "sSrRvVxX"]; n = np.array([number(l) for l in L]); ut = np.array([jd(int(l[15:19]), int(l[20:22]), float(l[23:32])) for l in L])
        a, b = np.array([angle(l[32:44]) for l in L]).T, np.array([angle(l[44:56]) for l in L]).T; code = np.array([l[77:80] for l in L]); site = np.array([codes.get(c, (0, 0, 0)) for c in code], float); ra, de = a[0] * 15, b[0]
        u, w = np.unique(n, return_inverse=True); good = np.array([i in ORBIT and ORBIT[i][1] * (1 - ORBIT[i][0]) >= 1 for i in u]); first = np.full(len(u), 1e9); np.minimum.at(first, w, ut); order = np.argsort(first); order = order[good[order]]; X = np.full((2, len(L)), np.nan); mag = np.full(len(L), np.nan); t0 = time.time()
        with tempfile.TemporaryDirectory(dir=DATA) as d:
            for q in range(0, len(order), 6000):
                part = order[q:q + 6000]; pos = np.full(len(u), -1); pos[part] = np.arange(len(part)); k = np.where(pos[w] >= 0)[0]; nd = node(ut[k]); x, y, D, h, ph = place(states(u[part], pos[w[k]], nd, d), nd, ut[k], site[k])
                X[0, k] = wrap(ra[k] - x) * np.cos(np.radians(de[k])) * 3600; X[1, k] = (de[k] - y) * 3600; H, g = np.array([HG[i] for i in n[k]]).T; ph = np.tan(ph / 2); mag[k] = H + 5 * np.log10(h * D) - 2.5 * np.log10((1 - g) * np.exp(-3.33 * ph ** .63) + g * np.exp(-1.87 * ph ** 1.22)); print(q + len(part), "of", len(order), "asteroids", round(time.time() - t0), "s", flush=True)
        np.savez(f, line=np.array(L), num=n, ut=ut, ra=ra, de=de, dra=a[1] * 15 * 3600, dde=b[1] * 3600, code=code, ref=np.array([l[72:77] for l in L]), site=site, X=X[0], Y=X[1], mag=mag)


class Tracks:
    """for some rows of the positions: observed minus computed (arcsec) when the printed time is changed by s days, |s| < 12"""

    def __init__(s, p, rows, turn=0):
        s.p, s.rows = p, np.asarray(rows); s.base = node(p.ut[s.rows]); s.nodes = s.base[:, None] + np.arange(-2, 3); u, w = np.unique(p.num[s.rows], return_inverse=True)
        with tempfile.TemporaryDirectory(dir=DATA) as d: s.S = states(u, np.repeat(w, 5), s.nodes.ravel(), d).reshape(len(s.rows), 5, 6)
        x, y = s._raw(np.arange(len(s.rows)), 0.); a = np.radians(0 if turn == "mirror" else turn)                          # a control turns the offset of every place, or mirrors it in declination
        s.qx, s.qy = (0 * x, -2 * y) if turn == "mirror" else (x * np.cos(a) - y * np.sin(a) - x, x * np.sin(a) + y * np.cos(a) - y)

    def _raw(s, j, t):
        i = s.rows[j]; ut = s.p.ut[i] + t; k = np.clip(node(ut) - s.base[j] + 2, 0, 4); a, d = place(s.S[j, k], s.nodes[j, k], ut, s.p.site[i])[:2]; return wrap(s.p.ra[i] - a) * np.cos(np.radians(s.p.de[i])) * 3600, (s.p.de[i] - d) * 3600

    def __call__(s, j, t): x, y = s._raw(j, t); return x + s.qx[j], y + s.qy[j]
