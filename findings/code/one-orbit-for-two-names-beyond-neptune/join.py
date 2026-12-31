"""Do two short arcs belong to one body? Finds the common orbit of each pair from the nights alone (needs only numpy, about ten seconds).
python3 join.py                            all pairs of pairs.csv
python3 join.py "2016 FY59" "2026 EK124"   any two names of nights.csv
It tries distances for both arcs, finds the orbit that runs through both places, and improves it until the squared misses are smallest: six numbers for the orbit, two measured numbers for each night. Sun and eight planets pull (their places from JPL's DE440, planets.csv, every 10 days; Earth and Moon count as one body at their common center of mass, up to 4,700 km from the Earth's own center. Where the observer stood is in nights.csv)."""
import csv, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); C = 173.1446327; SEC = np.radians(1 / 3600); GM = 0.01720209895**2; STEP = 20.
MASS = dict(Sun=1., Mercury=1 / 6023600., Venus=1 / 408523.72, Earth=1 / 328900.56, Mars=1 / 3098703.6, Jupiter=1 / 1047.3486, Saturn=1 / 3497.898, Uranus=1 / 22902.98, Neptune=1 / 19412.24)

def planets():
    R = list(csv.reader(open(HERE + "/planets.csv")))[1:]; days = np.array([float(r[0]) for r in R]); n = [h for h in MASS]
    return days, np.array([[float(x) for x in r[1:]] for r in R]).reshape(len(R), len(n), 3), np.array([MASS[k] for k in n])
DAYS, PLACE, M = planets()

def pull(x, i):
    d = PLACE[i][None] - x[:, None]; return GM * np.einsum("j,kji->ki", M, d / np.sum(d * d, -1, keepdims=True)**1.5)

def track(S, i, n):
    """S [k, 6], from day DAYS[i], n steps of 20 days (n may be negative): all states on the way"""
    s, h = (1, STEP) if n > 0 else (-1, -STEP); x, v = S[:, :3], S[:, 3:]; out = [S]
    for _ in range(abs(n)):
        a = pull(x, i); b = pull(x + h / 2 * v, i + s); c = pull(x + h / 2 * v + h * h / 4 * a, i + s); d = pull(x + h * v + h * h / 2 * b, i + 2 * s)
        x, v, i = x + h * v + h * h / 6 * (a + b + c), v + h / 6 * (a + 2 * b + 2 * c + d), i + 2 * s; out.append(np.concatenate([x, v], -1))
    return np.array(out)

def seen(S, i, D):
    """misses east and north in arcseconds, [k, 2 N], of the orbits S (state on day DAYS[i]) at the nights D"""
    up, down = max(1, int(np.ceil((D[:, 0].max() - DAYS[i]) / STEP)) + 1), max(1, int(np.ceil((DAYS[i] - D[:, 0].min()) / STEP)) + 1)
    W = np.concatenate([track(S, i, -down)[::-1], track(S, i, up)[1:]]); t0 = DAYS[i] - down * STEP; out = []
    for r in D:
        far = np.linalg.norm(W[down, :, :3], axis=-1)
        for _ in range(4):
            q = (r[0] - far / C - t0) / STEP; j = q.astype(int); u = (q - j)[:, None]; k = np.arange(len(S)); a, b = W[j, k], W[j + 1, k]
            x = (1 + 2 * u) * (1 - u)**2 * a[:, :3] + u * (1 - u)**2 * STEP * a[:, 3:] + u * u * (3 - 2 * u) * b[:, :3] + u * u * (u - 1) * STEP * b[:, 3:]; y = x - r[4:7]; far = np.linalg.norm(y, axis=-1)
        y = y / far[:, None]; ra, de = np.radians(r[1:3]); e = np.array([-np.sin(ra), np.cos(ra), 0]); n = np.array([-np.sin(de) * np.cos(ra), -np.sin(de) * np.sin(ra), np.cos(de)]); c = y @ np.array([np.cos(de) * np.cos(ra), np.cos(de) * np.sin(ra), np.sin(de)]); out.append(np.stack([y @ e, y @ n], -1) / c[:, None] / SEC)
    return np.concatenate(out, -1)

NUDGE = np.array([1e-4] * 3 + [1e-7] * 3)
def improve(S, i, D, rounds):
    """least squares for several starts at once"""
    w = np.repeat(1 / D[:, 3], 2)
    for _ in range(rounds):
        k = len(S); A = np.concatenate([S] + [S + NUDGE * (np.arange(6) == j) for j in range(6)]); R = seen(A, i, D) * w; q = R[:k]; new = S.copy()
        for m in range(k):
            J = np.stack([(R[(j + 1) * k + m] - q[m]) / NUDGE[j] for j in range(6)], -1) * NUDGE; new[m] = S[m] - NUDGE * np.linalg.lstsq(J, q[m], rcond=1e-12)[0]
        good = np.linalg.norm(new[:, 3:], axis=-1) < .02; S = np.where(good[:, None], new, S)
    return S, np.sum((seen(S, i, D) * w)**2, -1)

def line(r): ra, de = np.radians(r[1:3]); return np.array([np.cos(de) * np.cos(ra), np.cos(de) * np.sin(ra), np.sin(de)])
def join(A, B):
    """A, B: nights (day, right ascension, declination, error, observer x, y, z). Returns the smallest sum, the orbit and the misses"""
    D = np.concatenate([A, B]); a, b = A[len(A) // 2], B[len(B) // 2]; i = int(round((a[0] - DAYS[0]) / 10)); starts = []
    for p in (28, 34, 40, 46, 54, 66, 80):
        for q in (.85, 1., 1.15): starts.append((p, p * q))
    x = np.array([a[4:7] + p * line(a) for p, _ in starts]); z = np.array([b[4:7] + q * line(b) for _, q in starts]); v = (z - x) / (b[0] - a[0]); n = int(round((b[0] - a[0]) / STEP)); n = n or 1; t = n * STEP
    for _ in range(4): v = v + (z - track(np.concatenate([x, v], -1), i, n)[-1][:, :3]) / t      # the orbit that runs through both places
    S = np.concatenate([x, v], -1); r = np.linalg.norm(S[:, :3], axis=-1); S = S[np.sum(S[:, 3:]**2, -1) < 2 * GM * 1.3 / r]; S, c = improve(S, i, D, 5); S = S[np.argsort(c)[:3]]; S, c = improve(S, i, D, 6); m = int(np.argmin(c)); return c[m], S[m], (seen(S[m:m + 1], i, D)[0] / np.repeat(D[:, 3], 2)).reshape(-1, 2)

def shape(s):
    g = GM * M.sum(); x, v = s[:3], s[3:]; r = np.linalg.norm(x); a = 1 / (2 / r - v @ v / g); h = np.cross(x, v); e = np.linalg.norm(np.cross(v, h) / g - x / r); k = np.radians(23.4392911); h = np.array([h[0], np.cos(k) * h[1] + np.sin(k) * h[2], -np.sin(k) * h[1] + np.cos(k) * h[2]]); return a, e, np.degrees(np.arccos(h[2] / np.linalg.norm(h)))

def nights():
    N = {}
    for r in csv.DictReader(open(HERE + "/nights.csv")): N.setdefault(r["name"], []).append([float(r[k]) for k in ("day", "ra", "dec", "error", "x", "y", "z")] + [r["left_out"]])
    return N
def one(N, a, b, out=False):
    A, B = (np.array([r[:7] for r in N[n] if not (out and r[7])]) for n in (a, b)); s, S, q = join(A, B); return s, 2 * (len(A) + len(B)) - 6, shape(S), np.hypot(*q.T).max()

if __name__ == "__main__":
    N = nights(); P = [(sys.argv[1], sys.argv[2], "")] if len(sys.argv) > 2 else [(r["first"], r["second"], r["left_out"]) for r in csv.DictReader(open(HERE + "/pairs.csv"))]
    for a, b, o in P:
        s, free, (axis, e, i), worst = one(N, a, b, bool(o)); print("%-11s %-11s squared misses %6.1f, free numbers %2d, half axis %7.3f au, eccentricity %.4f, tilt %6.2f, worst night %.1f errors%s" % (a, b, s, free, axis, e, i, worst, " (without %s)" % o if o else ""), flush=True)
