"""Where would the lost comets be today? 400 likely copies of each of 14 old orbits (errors doubled, a random push from gas) are carried
from the return used to the end of 2026, with the Sun, all planets, Pluto and the Moon (DE440) and the Sun's relativity.
Counted: passages of the point nearest the Sun from 2000 to 2025, and how many copies the comparison's own choice of asteroids would
have let in today, first alone, then together with the boxes of addition.csv. Needs numpy, scipy, jplephem and the public file de440.bsp:   python3 forward.py de440.bsp   -> today.csv"""
import csv, json, math, sys
from pathlib import Path
import numpy as np
from jplephem.spk import SPK
from scipy.integrate._ivp import dop853_coefficients as D

HERE = Path(__file__).resolve().parent
AU, DAY = 149597870.7, 86400.0
UNIT = DAY ** 2 / AU ** 3
SUN = 132712440041.279419 * UNIT
LIGHT = 299792.458 * DAY / AU
PLANETS = [(0, 1), (0, 2), (3, 399), (3, 301), (0, 4), (0, 5), (0, 6), (0, 7), (0, 8), (0, 9)]
PULL = np.array([22031.868551, 324858.592, 398600.435507, 4902.800118, 42828.375816, 126712764.1, 37940584.8418, 5794556.4, 6836527.10058, 975.5]) * UNIT
SIZE = np.array([2440, 6052, 6378, 1737, 3396, 71492, 60268, 25559, 24764, 1188]) / AU
EPS = math.radians(84381.448 / 3600)
TURN = np.array([[1, 0, 0], [0, math.cos(EPS), -math.sin(EPS)], [0, math.sin(EPS), math.cos(EPS)]])  # ecliptic -> equator
A, B, C, E3, E5 = D.A[:12, :12], D.B, D.C[:12], D.E3, D.E5


def sky(t):
    t = np.atleast_1d(np.asarray(t, float))
    earth = SPICE[0, 3].compute(t).T
    p = np.stack([(SPICE[s].compute(t).T + (earth if s[0] == 3 else 0)) / AU for s in PLANETS], 1)
    x, v = SPICE[0, 10].compute_and_differentiate(t)
    return p, x.T / AU, v.T / AU


def pull(Y, p, s, u, push):
    d = p[None] - Y[:, None, :3]
    r2 = np.maximum((d * d).sum(2), (0.5 * SIZE) ** 2)
    a = (PULL[None, :, None] * d / (r2 * np.sqrt(r2))[:, :, None]).sum(1)
    r, v = Y[:, :3] - s, Y[:, 3:] - u
    rr, rv, vv = (r * r).sum(1), (r * v).sum(1), (v * v).sum(1)
    R = np.sqrt(rr)
    a -= SUN * r / (rr * R)[:, None]
    a += (SUN / (LIGHT ** 2 * rr * R))[:, None] * ((4 * SUN / R - vv)[:, None] * r + 4 * rv[:, None] * v)
    z = R / 2.808                                                    # Marsden's formula for the push from gas, along the path
    g = 0.1112620426 * z ** -2.15 * (1 + z ** 5.093) ** -4.6142
    h = v - (rv / rr)[:, None] * r
    a += (g * push / np.linalg.norm(h, axis=1))[:, None] * h
    return np.hstack([Y[:, 3:], a])


def carry(t, Y, days, push):
    """states at the given later days; one step for all copies, chosen for the worst one (Dormand and Prince, order 8)"""
    tol, h, out = np.array([1e-8] * 3 + [1e-10] * 3), 5.0, []
    for goal in days:
        while goal - t > 1e-9:
            H = min(h, goal - t)
            p, s, u = sky(np.append(t + C * H, t + H))
            k = [pull(Y, p[0], s[0], u[0], push)]
            for i in range(1, 12):
                k.append(pull(Y + H * np.tensordot(A[i, :i], np.array(k), 1), p[i], s[i], u[i], push))
            N = Y + H * np.tensordot(B, np.array(k), 1)
            K = np.array(k + [pull(N, p[12], s[12], u[12], push)])
            e5, e3 = ((np.tensordot(E5, K, 1) / tol) ** 2).sum(1), ((np.tensordot(E3, K, 1) / tol) ** 2).sum(1)
            err = float(np.max(H * e5 / np.sqrt(np.maximum(e5 + 0.01 * e3, 1e-300) * 6)))
            if err <= 1 or H < 1e-5:
                t, Y = t + H, N
            if err > 1 or H == h:
                h = max(1e-5, H * min(4.0, max(0.2, 0.9 * max(err, 1e-12) ** -0.125)))
        t = goal
        out.append(Y.copy())
    return out


def state(q, e, i, node, w, T, t):
    a = q / (1 - e)
    n = np.sqrt(SUN / a ** 3)
    M = (n * (t - T) + np.pi) % (2 * np.pi) - np.pi
    E = M + 0.85 * e * np.sign(M)
    for _ in range(200):
        E = E - np.clip((E - e * np.sin(E) - M) / (1 - e * np.cos(E)), -1, 1)
    b, f = np.sqrt(1 - e * e), n * a / (1 - e * np.cos(E))
    i, node, w = np.radians(i), np.radians(node), np.radians(w)
    P = np.stack([np.cos(w) * np.cos(node) - np.sin(w) * np.sin(node) * np.cos(i), np.cos(w) * np.sin(node) + np.sin(w) * np.cos(node) * np.cos(i), np.sin(w) * np.sin(i)], 1)
    Q = np.stack([-np.sin(w) * np.cos(node) - np.cos(w) * np.sin(node) * np.cos(i), -np.sin(w) * np.sin(node) + np.cos(w) * np.cos(node) * np.cos(i), np.cos(w) * np.sin(i)], 1)
    x = (a * (np.cos(E) - e))[:, None] * P + (a * b * np.sin(E))[:, None] * Q
    v = (-f * np.sin(E))[:, None] * P + (f * b * np.cos(E))[:, None] * Q
    _, s, u = sky(t)
    return np.hstack([x @ TURN.T + s, v @ TURN.T + u])


def shape(Y, t):
    """perihelion distance, size of the orbit, inclination (radians)"""
    _, s, u = sky(t)
    x, v = (Y[:, :3] - s) @ TURN, (Y[:, 3:] - u) @ TURN
    h = np.cross(x, v)
    a = 1 / (2 / np.linalg.norm(x, axis=1) - (v * v).sum(1) / SUN)
    e = np.linalg.norm(np.cross(v, h) / SUN - x / np.linalg.norm(x, axis=1)[:, None], axis=1)
    return a * (1 - e), a, np.arccos(h[:, 2] / np.linalg.norm(h, axis=1))


if __name__ == "__main__":
    SPICE = SPK.open(sys.argv[1])
    old = json.load(open(HERE / "old-orbits.json"))
    box = {r["comet"]: r for r in csv.DictReader(open(HERE / "addition.csv", encoding="utf-8"))}
    rng, N, rows = np.random.default_rng(2026), 400, []
    known, start, end, now = np.array(old["pushes"]), 2451544.5, 2461041.5, 2461400.5     # 1 January 2000, 1 January 2026, 26 December 2026
    for name, o in old["comets"].items():
        w, V = np.linalg.eigh(np.array(o["cov"]) * 4)
        X = np.array(o["el"]) + (rng.standard_normal((N, 6)) * np.sqrt(np.maximum(w, 0))) @ V.T
        push = np.where(rng.random(N) < 0.5, rng.uniform(0, 1e-10, N), rng.choice(known, N)) * rng.choice([-1, 1], N)
        days = [start, *np.arange(start + 25, end, 25), end, now]
        Y = carry(o["tc"], state(*X.T, o["tc"]), days, push)
        inward = np.array([((y[:, :3] - sky(t)[1]) * (y[:, 3:] - sky(t)[2])).sum(1) < 0 for t, y in zip(days[:-1], Y)])
        back = (inward[:-1] & ~inward[1:]).sum(0)
        q, a, i = shape(Y[-1], now)
        e = 1 - q / a
        tj = 5.2044 / a + 2 * np.cos(i) * np.sqrt(np.maximum(a / 5.2044 * (1 - e * e), 0))
        let_in = (a > 1.9) & (((tj < 3.0) & (q < 3.0)) | ((tj < 3.1) & (q < 2.3)))
        both = let_in.copy()
        if name in box:                                              # the asteroids asked later, for this comet's paths of today
            b = lambda what, v: (v >= float(box[name][f"box_{what}_from"])) & (v <= float(box[name][f"box_{what}_to"]))
            both |= b("jupiter_number", tj) & b("perihelion_au", q) & b("tilt_degrees", np.degrees(i)) & b("half_axis_au", a)
        rows.append([name, int(np.median(back)), round(float((back >= 2).mean()), 3), round(float(let_in.mean()), 3), round(float(both.mean()), 3), *np.round(np.quantile(q, [.05, .5, .95]), 2).tolist(), *np.round(np.quantile(tj, [.05, .5, .95]), 3).tolist()])
        print(*rows[-1], flush=True)
    with open(HERE / "today.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow("comet,passages_2000_to_2025_middle,share_with_two_or_more,share_the_first_choice_of_asteroids_lets_in,share_let_in_with_the_addition,perihelion_today_au_low,perihelion_today_au_middle,perihelion_today_au_high,jupiter_number_low,jupiter_number_middle,jupiter_number_high".split(","))
        w.writerows(rows)
