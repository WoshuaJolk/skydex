"""Orbits through @huangzesen's published detections, and the places they allow in Roman's images. Input folder: see README.md.
usage: orbits.py <input folder> <work folder>     writes orbits.csv, cloud.json and tp362.csv in the work folder
Sun + 4 giant planets, light time; observer at Rubin or, 23-28 December 2026, at Roman. CTIO (the two controls) is treated as Rubin, 10 km away."""
import csv, json, math, sys, numpy as np, astropy.units as u
from pathlib import Path
from astropy.time import Time
from astropy.coordinates import EarthLocation, get_body_barycentric
from astropy.utils import iers
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares
iers.conf.auto_download = False; iers.conf.iers_degraded_accuracy = "warn"
C = 173.1446; K2 = 0.01720209895 ** 2; EPS = math.radians(23.4392911); TDB = 69.184 / 86400; T = 61398.25  # reference time, MJD UTC
IDS = ["C018", "C059", "R-m2_10-13", "R-m2_10-15", "R-m2_10-20", "R-m2_10-21"]; H = np.r_[[1.] * 3, [1e-2] * 3]
tt = np.arange(60500, 61500, 2.); eph = {n: CubicSpline(tt, get_body_barycentric(n, Time(tt, format="mjd", scale="tdb"), ephemeris="builtin").xyz.to(u.au).value.T) for n in ("sun", "earth", "jupiter", "saturn", "uranus", "neptune")}
GM = {"sun": K2 * (1 + 1 / 6023600 + 1 / 408523.7 + 1 / 328900.6), "jupiter": K2 / 1047.35, "saturn": K2 / 3497.9, "uranus": K2 / 22903., "neptune": K2 / 19412.2}
RUBIN = EarthLocation.from_geodetic(-70.7494 * u.deg, -30.2446 * u.deg, 2663 * u.m); ROMAN = None
read = lambda p: list(csv.DictReader(open(p, encoding="utf-8-sig")))
def setup(inp):
    global ROMAN
    z = np.loadtxt(Path(inp) / "roman_xyz.csv", delimiter=",", skiprows=1); ROMAN = CubicSpline(z[:, 0] - 2400000.5, z[:, 1:])
def state(r):
    """published heliocentric elements to a barycentric state; only the start of the fit"""
    a, e, i, O, w, nu = [float(r[c]) for c in ("a_au", "e", "i_deg", "node_deg", "peri_deg", "true_anomaly_deg")]; i, O, w, nu = map(math.radians, (i, O, w, nu)); p = a * (1 - e * e); q = p / (1 + e * math.cos(nu))
    Rz = lambda t: np.array([[math.cos(t), -math.sin(t), 0], [math.sin(t), math.cos(t), 0], [0, 0, 1]]); Rx = lambda t: np.array([[1, 0, 0], [0, math.cos(t), -math.sin(t)], [0, math.sin(t), math.cos(t)]]); M = Rx(EPS) @ Rz(O) @ Rx(i) @ Rz(w); t = float(r["epoch_mjd_tdb"])
    return t, np.r_[M @ [q * math.cos(nu), q * math.sin(nu), 0] + eph["sun"](t), math.sqrt(K2 / p) * M @ [-math.sin(nu), e + math.cos(nu), 0] + eph["sun"](t, 1)]
def rhs(t, y):
    Y = y.reshape(-1, 6); a = np.zeros((len(Y), 3))
    for b, m in GM.items(): d = eph[b](t) - Y[:, :3]; a += m * d / (np.sum(d * d, 1) ** 1.5)[:, None]
    return np.c_[Y[:, 3:], a].ravel()
def observer(t):
    E = eph["earth"](t + TDB); g = RUBIN.get_gcrs_posvel(Time(t, format="mjd", scale="utc"))[0].xyz.to_value(u.au).T; roman = (t >= 61396.5) & (t <= 61401.6)
    return np.where(roman[:, None], ROMAN(np.clip(t + TDB, 61396.5, 61401.5)) + eph["sun"](t + TDB), E + g)
def sky(t0, S, t):
    """RA, Dec (degrees) and distance (au) of states S (n,6; TDB t0) at UTC times t (m), each (n,m)"""
    S = np.atleast_2d(S); t = np.asarray(t, float); o = np.argsort(t); th = t[o] + TDB; out = np.zeros((len(S), len(t), 6))
    for s in (-1, 1):
        k = [j for j in range(len(th)) if (th[j] < t0) == (s < 0)][::s]
        if k:
            z = solve_ivp(rhs, (t0, th[k[-1]] + s * 1e-6), S.ravel(), t_eval=[th[j] for j in k], rtol=1e-9, atol=1e-11)
            for m, j in enumerate(k): out[:, o[j]] = z.y[:, m].reshape(-1, 6)
    g = out[..., :3] - observer(t); d = np.linalg.norm(g, axis=2); g = g - out[..., 3:] * (d / C)[..., None]
    return np.degrees(np.arctan2(g[..., 1], g[..., 0])) % 360, np.degrees(np.arcsin(g[..., 2] / np.linalg.norm(g, axis=2))), d
def fit(t0, s0, t, a, d, s):
    c = np.cos(np.radians(d)); res = lambda S: (lambda A, D, _: np.concatenate([(A - a) * c * 3600 / s, (D - d) * 3600 / s], 1))(*sky(t0, S, t))
    f = least_squares(lambda p: res(s0 + p * H)[0], np.zeros(6), x_scale=[1e-2] * 6, diff_step=1e-6, xtol=1e-14, ftol=1e-12); return s0 + f.x * H, 2 * f.cost, res
def energy(t0, S): R = S[..., :3] - eph["sun"](t0); return np.sum((S[..., 3:] - eph["sun"](t0, 1)) ** 2, -1) / 2 - K2 / np.linalg.norm(R, axis=-1), np.linalg.norm(R, axis=-1)
def detections(inp, i):
    if i[0] == "R": D = [(r["mjd_utc"], r["ra_deg"], r["dec_deg"], r["sigma_arcsec"], r["band"], r["mag_ab"]) for r in read(inp / "rubin_detections.csv") if r["rubin_id"] == i]
    else: D = [(r["mjd_utc"], r["ra"], r["dec"], r["sigma_arcsec"], r["band"], r["mag"]) for r in read(inp / f"{i}.csv") if r["site"] == "W84" and r["sigma_arcsec"]]
    return *np.array([[float(x) for x in r[:4]] for r in D]).T, [r[4:] for r in D]
if __name__ == "__main__":
    inp, wk = map(Path, sys.argv[1:3]); setup(inp); cat = {r["id"]: r for f in ("huang_decam_catalog.csv", "huang_dp2_catalog.csv") for r in read(inp / f)}; pred = {r["id"]: r for r in read(inp / "rubin_ephemerides.csv") if r["utc"].startswith("2026-12-24 00")}
    rng = np.random.default_rng(5); rows = []; cloud = {}
    for i in IDS:
        t, a, d, s, bm = detections(inp, i); s = np.maximum(s, .1); t0, s0 = state(cat[i]); best, chi, res = fit(t0, s0, t, a, d, s); dof = 2 * len(t) - 6; k = max(1, chi / dof)
        J = np.array([(res(best + H * e)[0] - res(best - H * e)[0]) / 2e-5 for e in np.eye(6) * 1e-5]).T; _, ss, Vt = np.linalg.svd(J)
        z = rng.standard_t(4, size=(6000, 6)); S = best + (z / ss * math.sqrt(k)) @ Vt * H; en, r = energy(t0, S); ok = np.where((en < 0) & (r > 5))[0]  # bound orbits only, weighted by their true chi-square
        cc = np.concatenate([np.sum(res(S[q]) ** 2, 1) for q in np.array_split(ok, 20)]); w = np.exp(-(cc - chi) / 2 / k + np.log(1 + z[ok] ** 2 / 4).sum(1) * 2.5); w /= w.sum(); S = np.r_[best[None], S[rng.choice(ok, 400, p=w)]]
        A, D, dist = [x[:, 0] for x in sky(t0, S, [T])]; cd = math.cos(math.radians(D[0])); off = np.hypot((A - A[0]) * cd, D - D[0]) * 60; g = ""
        if i in pred: # their place is for the Earth: compare ours seen from the Earth's centre
            t1 = 61398.; z1 = solve_ivp(rhs, (t0, t1 + TDB), best, rtol=1e-9, atol=1e-11).y[:, -1]; v = z1[:3] - eph["earth"](t1 + TDB); v = v - z1[3:] * np.linalg.norm(v) / C; x = math.degrees(math.atan2(v[1], v[0])) % 360, math.degrees(math.asin(v[2] / np.linalg.norm(v))); g = round(math.hypot((float(pred[i]["ra_deg"]) - x[0]) * cd, float(pred[i]["dec_deg"]) - x[1]) * 3600, 1)
        uv = [float(m) for b, m in bm if b == "u"]; ot = [float(m) for b, m in bm if b != "u" and m]
        rows.append(dict(id=i, detections=len(t), nights=len({math.floor(x + .17) for x in t}), chi2=round(chi, 1), dof=dof, ra_deg=round(A[0], 4), dec_deg=round(D[0], 4), distance_from_roman_au=round(dist[0], 1), radius95_arcmin=round(float(np.percentile(off, 95)), 2), radius99_9_arcmin=round(float(np.percentile(off, 99.9)), 2), huang_minus_ours_arcsec=g, v_mag=pred[i]["V"] if i in pred else round(float(cat[i]["H"]) + 5 * math.log10(dist[0] * energy(t0, best)[1]), 2), brightest_u=min(uv) if uv else "", brightest_other=round(min(ot), 2)))
        cloud[i] = dict(t0=t0, states=S.tolist(), v=float(rows[-1]["v_mag"])); print(rows[-1])
    csv.DictWriter(f := open(wk / "orbits.csv", "w", newline="", encoding="utf-8"), rows[0], lineterminator="\n").writeheader(); csv.DictWriter(f, rows[0], lineterminator="\n").writerows(rows); f.close(); json.dump(cloud, open(wk / "cloud.json", "w"))
    # 2015 TP362 crosses the area searched for R-m2_10-13: where was it on the Rubin dates? (JPL Horizons, saved in the input folder)
    t, a, d, *_ = detections(inp, "R-m2_10-13"); h = read(inp / "tp362_horizons.csv"); out = [dict(mjd_utc=round(x, 5), tp362_ra_deg=r["ra_deg"], tp362_dec_deg=r["dec_deg"], detection_minus_tp362_arcmin=round(math.hypot((p - float(r["ra_deg"])) * math.cos(math.radians(q)), q - float(r["dec_deg"])) * 60, 1)) for x, p, q, r in zip(t, a, d, h)]
    f = open(wk / "tp362.csv", "w", newline="", encoding="utf-8"); w = csv.DictWriter(f, out[0], lineterminator="\n"); w.writeheader(); w.writerows(out); f.close(); print(out)
