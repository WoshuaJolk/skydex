"""EPIC 224884865: are the 1.17-day eclipses its own, and does the eclipsing pair orbit the giant?
Downloads public K2 pixels and TESS cutouts (kept in memory) and writes every table next to this file.
Needs numpy, scipy, astropy, requests, batman-package. Usage: python3 analyze.py   (about a minute)"""
import csv, gzip, io, json, pathlib
from concurrent.futures import ProcessPoolExecutor

import batman
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.optimize import brentq, least_squares

from tools import BAD, K2, flatten, get, tess_flux

HERE = pathlib.Path(__file__).parent
P, T0, SECOND = 1.172756, 2457704.8755, .498          # reference clock (days, BJD_TDB) and phase of the second eclipse
SHAPE = (.0202, .0131, .0262, 2.3)                     # depths, width and shape of the two eclipses (template)
STARS = np.genfromtxt(HERE / "gaia_stars.csv", delimiter=",", skip_header=1)
DWARF = np.array([[float(x) for x in r[1:]] for r in csv.reader(open(HERE / "dwarf_table.csv")) if len(r) == 4 and r[0][0] in "FGK"])[::-1]
GAIA = dict(a_mas=1.067554, a_err=.016242, plx=.566386, plx_err=.014191, P=1136.27058, e=.157478, w=179.954689, i=116.045869, tp=2457936.875 + 179.271178)  # DR4 nss_two_body_orbit; epoch J2017.5
wrap = lambda x: (x + .5) % 1 - .5


def pixels(part):
    raw = get(K2.format(part, "2248", "84", "224884865", part))
    with fits.open(io.BytesIO(gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw)) as h:
        d = h[1].data; t = d["TIME"].astype(float) + 2454833; F = d["FLUX"].astype(float); q = d["QUALITY"]
        pc = np.c_[d["POS_CORR1"], d["POS_CORR2"]].astype(float); x, y = WCS(h[2].header).all_world2pix(STARS[:, 4], STARS[:, 5], 0)
    ok = np.isfinite(t) & ((q & BAD) == 0) & np.isfinite(pc).all(1) & np.isfinite(F).all((1, 2)); t, F, pc = t[ok], F[ok], pc[ok]
    c = np.abs(pc - np.median(pc, 0)); ok = np.all(c < 5 * 1.48 * np.median(c, 0), 1); return t[ok], F[ok], pc[ok], x, y


def clean(t, Y, pc, centers, knot=.8, order=3):
    """Remove pointing drift and slow changes from every pixel, using only times outside eclipse."""
    ecl = np.any([np.abs(wrap((t - T0) / P - c)) < .055 for c in centers], 0); a, b = ((pc - np.median(pc, 0)) / pc.std(0)).T; day = (t - t.mean()) / 20
    k = np.arange(t[0], t[-1] + knot, knot); H = np.maximum(0, 1 - np.abs(t[:, None] - k) / knot); H = H[:, H[~ecl].sum(0) > .5]
    X = [a, b, a * a, b * b, a * b, a * day, b * day] + ([a ** 3, b ** 3] if order > 2 else []) + ([a ** 4, b ** 4, a * a * b, a * b * b] if order > 3 else [])
    X = np.c_[H, np.array(X).T]; use = ~ecl
    for _ in range(3):
        Z = Y - X @ np.linalg.lstsq(X[use], Y[use], rcond=1e-8)[0]; s = Z.sum(1); use = ~ecl & (np.abs(s) < 3.5 * 1.48 * np.median(np.abs(s[use])))
    return Z, use


# ---------- 1. which star loses the light ----------
def locate(part):
    t, F, pc, x, y = pixels(part); M = np.median(F, 0).ravel(); yy, xx = (g.ravel() for g in np.indices(F.shape[1:])); g5 = np.linspace(-.4, .4, 5)

    def psf(p, x0, y0):
        s1, s2, th, f, s3 = p; c, s = np.cos(th), np.sin(th); r = 0
        for a in g5:
            for b in g5:
                dx, dy = xx + a - x0, yy + b - y0; u, v = c * dx + s * dy, c * dy - s * dx
                r = r + (1 - f) * np.exp(-u * u / 2 / s1 ** 2 - v * v / 2 / s2 ** 2) / (s1 * s2) + f * np.exp(-(u * u + v * v) / 2 / s3 ** 2) / s3 ** 2
        return r / 157.08
    fl = 10 ** (-.4 * (STARS[:, 3] - 13.4)); own = (STARS[:, 3] < 17.2) & (STARS[:, 0] < 27)

    def scene(p, full=False):
        B = np.array([psf(p[2:], a + p[0], b + p[1]) for a, b in zip(x, y)]); A = np.array([*B[own], (B[~own] * fl[~own][:, None]).sum(0), np.ones(len(xx))]).T
        c = np.linalg.lstsq(A, M, rcond=None)[0]; return (B, c) if full else (A @ c - M) / np.sqrt(np.clip(M, 50, None) + (.02 * M) ** 2)
    q = least_squares(scene, [0, 0, .6, .7, .3, .2, 1.5], bounds=([-1.5, -1.5, .25, .25, -2, 0, .7], [1.5, 1.5, 1.6, 1.6, 2, .7, 4])).x; B, c = scene(q, True); target = c[0]
    Z, use = clean(t, F.reshape(len(t), -1), pc, (0, SECOND)); out = []; near = int(np.argmin(np.abs(STARS[:, 3] - 16.4776))); rng = np.random.default_rng(2)
    for name, c0 in (("main", 0), ("second", SECOND)):
        ph = (t - T0) / P - c0; i = np.abs(wrap(ph)) < .02; n = np.round(ph[i]); D = np.array([-Z[i][n == u].mean(0) for u in np.unique(n)]); s = D.sum(1)
        D = D[np.abs(s - np.median(s)) < 4 * 1.48 * np.median(np.abs(s - np.median(s)))]; m = D.mean(0); sg = np.sqrt(Z[use].std(0) ** 2 / i.sum() + 4)
        chi = [np.sum(((m - b * ((m * b / sg ** 2).sum() / (b * b / sg ** 2).sum())) / sg) ** 2) for b in B]
        fit = lambda mm, p0: least_squares(lambda p: (p[2] * psf(q[2:], p[0], p[1]) - mm) / sg, p0).x
        p = fit(m, [x[0] + q[0], y[0] + q[1], 1000]); S = np.array([fit(D[rng.integers(0, len(D), len(D))].mean(0), p) for _ in range(60)])
        off = 3.98 * (p[:2] - [x[0] + q[0], y[0] + q[1]]); out.append(dict(k2_part="c" + part, eclipse=name, eclipses_used=len(D), offset_arcsec=f"{np.hypot(*off):.2f}", scatter_arcsec=f"{3.98 * np.hypot(*S[:, :2].std(0)):.2f}",
            chi2_target=f"{chi[0]:.0f}", chi2_neighbor_g16p5=f"{chi[near]:.0f}", chi2_best_other_star=f"{min(chi[1:]):.0f}", pixels=len(m)))
    return out, target


# ---------- 2. the clock ----------
def curve(ph, amps, w, e): return -sum(a * d * np.exp(-np.abs(wrap(ph - c) / w) ** e) for a, d, c in zip(amps, SHAPE, (0, SECOND)))


def timing(t, z, drift=False, which=(0, 1), shift=0., s=6e-4):
    """Delay (minutes) and, if asked, its change per day, against the reference clock."""
    ph = (t - T0) / P - shift; k = np.any([np.abs(wrap(ph - (0, SECOND)[i])) < .1 for i in which], 0); tt, zz, ph = t[k], z[k], ph[k]; x0 = t.mean()

    def f(q):
        d = (q[0] + q[1] * (tt - x0) * drift) / 1440 / P; am = [q[2 + i] if i in which else 0 for i in (0, 1)]; near2 = np.abs(wrap(ph - SECOND)) < .1
        return (curve(ph - d - q[6] / 1440 / P * near2 * (len(which) == 2), am, q[4], q[5]) - zz) / s
    r = least_squares(f, [0, 0, 1, 1, SHAPE[2], SHAPE[3], 0], loss="soft_l1", x_scale=[1, .02, .05, .05, .001, .1, 1]); C = np.linalg.pinv(r.jac.T @ r.jac) * max(1, (1.48 * np.median(np.abs(f(r.x)))) ** 2)
    return r.x[0], abs(C[0, 0]) ** .5, r.x[1], abs(C[1, 1]) ** .5


def control(a):
    data, label, knot, order, which, fake = a; T, Z = [], []
    for t, y, pc in data:
        cen = [0, SECOND]
        if fake is not None: y = y + curve((t - T0) / P - fake, (1, 1), *SHAPE[2:]); cen += [fake, fake + SECOND]
        T.append(t); Z.append(clean(t, y[:, None], pc, cen, knot, order)[0][:, 0])
    r = timing(np.concatenate(T), np.concatenate(Z), True, which, fake or 0.); return dict(test=label, drift_min_per_day=f"{r[2]:+.4f}", error=f"{r[3]:.4f}")


def light_delay(T):
    """Minutes of extra light travel per AU of the pair's own orbit, from the Gaia orbit. Its overall sign is not fixed by Gaia."""
    g = GAIA; M = 2 * np.pi * (T - g["tp"]) / g["P"]; E = M
    for _ in range(60): E = M + g["e"] * np.sin(E)
    nu = 2 * np.arctan2(np.sqrt(1 + g["e"]) * np.sin(E / 2), np.sqrt(1 - g["e"]) * np.cos(E / 2)); return (1 - g["e"] * np.cos(E)) * np.sin(nu + np.radians(g["w"])) * np.sin(np.radians(g["i"])) * 499.005 / 60


# ---------- 3. weights ----------
def pair_from_light(ph, z, err, giant):
    """Two dwarfs from the published sequence, seen beside a giant of absolute magnitude `giant`."""
    m = batman.TransitParams(); m.t0, m.per, m.ecc, m.w, m.limb_dark, m.u = 0, 1, 0, 90, "quadratic", [.4, .2]; look = lambda q, c: np.interp(q, DWARF[:, 0], DWARF[:, c])

    def ecl(x, front, back, a, inc): m.rp, m.a, m.inc = front / back, a / back, inc; return batman.TransitModel(m, x, supersample_factor=5, exp_time=.0204 / P).light_curve(m) - 1

    def f(q):
        a = 4.2083 * (q[0] + q[1]) ** (1 / 3) * P ** (2 / 3); la, lb = (10 ** (-.4 * look(v, 1)) for v in q[:2]); S = la + lb + 10 ** (-.4 * giant); ra, rb = look(q[0], 2), look(q[1], 2)
        return (la / S * ecl(ph, rb, ra, a, q[2]) + lb / S * ecl(wrap(ph - SECOND), ra, rb, a, q[2]) - z) / err
    r = min((least_squares(f, s, bounds=([.7, .7, 50], [1.6, 1.6, 90]), x_scale=[.1, .1, 3], diff_step=1e-3) for s in ((1.1, 1., 80), (1.3, 1.1, 75), (1., .9, 85), (1.45, 1.2, 72))), key=lambda r: r.cost)
    la, lb = (10 ** (-.4 * look(v, 1)) for v in r.x[:2]); return r.x, (la + lb) / (la + lb + 10 ** (-.4 * giant)), 2 * r.cost


def pair_from_orbit(giant_mass, light, a=GAIA["a_mas"] / GAIA["plx"]):
    size = lambda m: (giant_mass + m) ** (1 / 3) * (GAIA["P"] / 365.25) ** (2 / 3); m = brentq(lambda m: size(m) * (m / (giant_mass + m) - light) - a, .1, 60); return m, size(m) * giant_mass / (giant_mass + m)


def table(name, rows):
    with open(HERE / name, "w", newline="") as f: w = csv.DictWriter(f, rows[0].keys(), lineterminator="\n"); w.writeheader(); w.writerows(rows)


if __name__ == "__main__":
    out = {}
    with ProcessPoolExecutor(4) as pool:
        loc = list(pool.map(locate, ("111", "112"))); table("location.csv", [r for a, _ in loc for r in a])
        data = []
        for part, (_, f0) in zip(("111", "112"), loc): t, F, pc, _, _ = pixels(part); data.append((t, F.sum((1, 2)) / f0, pc))
        jobs = [(data, "real eclipses", .8, 3, (0, 1), None), (data, "real, main only", .8, 3, (0,), None), (data, "real, second only", .8, 3, (1,), None), (data, "real, 0.5-day knots", .5, 3, (0, 1), None), (data, "real, 1.2-day knots", 1.2, 3, (0, 1), None),
                (data, "real, order 2", .8, 2, (0, 1), None), (data, "real, order 4", .8, 4, (0, 1), None)] + [(data, f"fake steady clock, phase {q}", .8, 3, (0, 1), q) for q in (.12, .16, .2, .24, .28, .32, .36, .4)]
        ctl = list(pool.map(control, jobs)); table("clock_tests.csv", ctl)
    lc = [(t, clean(t, y[:, None], pc, (0, SECOND))[0][:, 0]) for t, y, pc in data]; rows = []; pts = []
    for (t, z), n in zip(lc, (3, 6)):
        for a, b in zip(*(lambda e: (e[:-1], e[1:]))(np.linspace(t[0], t[-1] + .01, n + 1))):
            k = (t >= a) & (t < b); r = timing(t[k], z[k]); pts.append((t[k].mean(), r[0], r[1])); rows.append(dict(data="K2", mid_bjd=f"{t[k].mean():.2f}", delay_min=f"{r[0]:+.2f}", error_min=f"{r[1]:.2f}"))
    for s in ("91", "92"):
        t, f = tess_flux(STARS[0, 4], STARS[0, 5], s); t, z, n = flatten(t, f, .1); r = timing(t, z, s=n); pts.append((t.mean(), r[0], r[1])); rows.append(dict(data=f"TESS {s}", mid_bjd=f"{t.mean():.2f}", delay_min=f"{r[0]:+.2f}", error_min=f"{r[1]:.2f}"))
    T, y, e = np.array(pts).T; N = np.round((T - T0) / P); fits_ = {}
    for name, cols in (("steady_clock", [np.ones(len(T)), N]), ("with_orbit", [np.ones(len(T)), N, light_delay(T)])):
        X = np.array(cols).T / e[:, None]; c = np.linalg.lstsq(X, y / e, rcond=None)[0]; fits_[name] = dict(chi2=round(float(np.sum((X @ c - y / e) ** 2)), 1), points=len(T), parameters=len(cols), period_d=round(P + c[1] / 1440, 6))
        if len(c) == 3: fits_[name].update(pair_orbit_au=round(abs(float(c[2])), 2), error_au=round(float(np.linalg.inv(X.T @ X)[2, 2] ** .5), 2)); best = c
    for r, m in zip(rows, best[0] + best[1] * N + best[2] * light_delay(T)): r["orbit_model_min"] = f"{m:+.2f}"
    table("clock.csv", rows); out["clock"] = fits_
    t, z = map(np.concatenate, zip(*lc)); ph = ((t - T0) / P + .25) % 1 - .25; ed = np.arange(-.25, .7501, .005); i = np.digitize(ph, ed) - 1; x = ed[:-1] + .0025; zz = np.array([np.median(z[i == k]) for k in range(200)]); se = np.array([1.25 * z[i == k].std() / (i == k).sum() ** .5 for k in range(200)])
    table("folded.csv", [dict(phase=f"{a:.4f}", change_pct=f"{100 * b:.4f}", error_pct=f"{100 * c:.4f}") for a, b, c in zip(x, zz, se)]); se = np.hypot(se, 6e-4)   # 0.06% floor for slow residuals
    zz = zz - np.median(zz[(np.abs(x) > .07) & (np.abs(x - SECOND) > .07)]); W = []
    for g in (0., .2, .5, .8):
        q, L, c = pair_from_light(x, zz, se, g); lo, hi = pair_from_orbit(1., L), pair_from_orbit(1.5, L)
        W.append(dict(giant_abs_mag_g=g, star_a_msun=f"{q[0]:.2f}", star_b_msun=f"{q[1]:.2f}", pair_msun_from_eclipses=f"{q[0] + q[1]:.2f}", pair_light_fraction=f"{L:.3f}", chi2=f"{c:.0f}", pair_msun_from_gaia_giant_1p0=f"{lo[0]:.2f}", pair_msun_from_gaia_giant_1p5=f"{hi[0]:.2f}", pair_orbit_au_giant_1p0=f"{lo[1]:.2f}", pair_orbit_au_giant_1p5=f"{hi[1]:.2f}"))
    table("weights.csv", W); (HERE / "summary.json").write_text(json.dumps(out, indent=1) + "\n")
    for r in [r for a, _ in loc for r in a] + ctl + rows + W: print(*r.values(), sep=" | ")
    print(json.dumps(out))
