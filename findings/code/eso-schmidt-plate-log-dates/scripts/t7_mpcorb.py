"""T7a, second try, asteroid lists from the Minor Planet Center's orbit file instead of JPL's sb_ident (idea: Ella Puerto).
1. every orbit with H < 17 and a tilt above 20 deg (the three fields lie 52 deg or more from the ecliptic). For the check on plate 006494, near the ecliptic: two-body places within 30 deg; 2. those again with the pull of the Sun and eight planets (rebound, DE440s);
3. JPL Horizons for the few inside the plate with V < 18.5. Writes cache/mpcorb_<plate>.json. MPCORB = path of MPCORB.DAT.gz, DE440S = path of de440s.bsp"""
import gzip, sys, time, datetime as dt, urllib.parse, urllib.request
from common import *
DT = 32 * 3.9318 / 60; P = plates("ESO100"); C = os.path.join(HERE, "..", "cache"); K = 0.01720209895; EPS = np.radians(23.4392911)
def unpack(e): f = lambda c: int(c) if c.isdigit() else ord(c) - 55; return (dt.date((f(e[0]) * 100) + int(e[1:3]), f(e[3]), f(e[4])) - dt.date(1858, 11, 17)).days
def orbits():
    f = os.path.join(C, "mpcorb_h17.npz")
    if not os.path.exists(f):
        n, v = [], []; go = False
        for l in gzip.open(os.environ["MPCORB"], "rt", encoding="latin1"):
            if not go: go = l.startswith("-----"); continue
            if len(l) < 160 or not l[8:13].strip() or float(l[8:13]) > 17: continue
            n.append(l[166:194].strip()); v.append([float(l[8:13]), float(l[14:19] or .15) if l[14:19].strip() else .15, unpack(l[20:25])] + [float(x) for x in (l[26:35], l[37:46], l[48:57], l[59:68], l[70:79], l[92:103])])
        np.savez(f, n=np.array(n), v=np.array(v))
    z = np.load(f); return z["n"], z["v"]
def state(v, t=None):
    """heliocentric ecliptic position and velocity (au, au/day) from H G epoch M w Om i e a"""
    M, w, O, i = np.radians(v[:, 3:7].T); e, a = v[:, 7], v[:, 8]; n = K / a ** 1.5; M = M + (n * (t - v[:, 2]) if t is not None else 0); M = (M + np.pi) % (2 * np.pi) - np.pi; E = M + e * np.sin(M)
    for _ in range(30): E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    x, y = a * (np.cos(E) - e), a * np.sqrt(1 - e * e) * np.sin(E); r = a * (1 - e * np.cos(E)); u, w_ = -a * a * n * np.sin(E) / r, a * a * n * np.sqrt(1 - e * e) * np.cos(E) / r
    A = np.array([np.cos(O) * np.cos(w) - np.sin(O) * np.sin(w) * np.cos(i), np.sin(O) * np.cos(w) + np.cos(O) * np.sin(w) * np.cos(i), np.sin(w) * np.sin(i)]); B = np.array([-np.cos(O) * np.sin(w) - np.sin(O) * np.cos(w) * np.cos(i), -np.sin(O) * np.sin(w) + np.cos(O) * np.cos(w) * np.cos(i), np.cos(w) * np.sin(i)])
    return (A * x + B * y).T, (A * u + B * w_).T
from astropy.coordinates import solar_system_ephemeris, get_body_barycentric_posvel; from astropy.time import Time; solar_system_ephemeris.set(os.environ["DE440S"]); BOD = ["sun", "mercury", "venus", "earth-moon-barycenter", "mars", "jupiter", "saturn", "uranus", "neptune"]; GM = [1, 1 / 6023600, 1 / 408523.71, 1 / 328900.56, 1 / 3098708, 1 / 1047.3486, 1 / 3497.898, 1 / 22902.98, 1 / 19412.24]
ecl = lambda x: np.array([x[0], np.cos(EPS) * x[1] + np.sin(EPS) * x[2], -np.sin(EPS) * x[1] + np.cos(EPS) * x[2]])
def body(b, t): p, v = get_body_barycentric_posvel(b, Time(t, format="mjd", scale="tdb")); return ecl(p.xyz.to_value("au")), ecl(v.xyz.to_value("au/day"))
def sky(x, t, hv):
    """RA, Dec, V from heliocentric ecliptic positions; light time left out at step 1, put in by the caller"""
    E = body("earth", t)[0] - body("sun", t)[0]; d = x - E; D = np.linalg.norm(d, axis=1); r = np.linalg.norm(x, axis=1); q = np.array([d[:, 0], np.cos(EPS) * d[:, 1] - np.sin(EPS) * d[:, 2], np.sin(EPS) * d[:, 1] + np.cos(EPS) * d[:, 2]]); al = np.arccos(np.clip((d * x).sum(1) / D / r, -1, 1)); p1, p2 = np.exp(-3.33 * np.tan(al / 2) ** .63), np.exp(-1.87 * np.tan(al / 2) ** 1.22)
    return np.degrees(np.arctan2(q[1], q[0])) % 360, np.degrees(np.arcsin(q[2] / D)), hv[:, 0] + 5 * np.log10(r * D) - 2.5 * np.log10((1 - hv[:, 1]) * p1 + hv[:, 1] * p2), D
sep = lambda ra, de, a, b: np.degrees(np.arccos(np.clip(np.sin(np.radians(de)) * np.sin(np.radians(b)) + np.cos(np.radians(de)) * np.cos(np.radians(b)) * np.cos(np.radians(ra - a)), -1, 1)))
def full(v, t):
    import rebound
    x0 = np.empty((len(v), 3)); x1 = np.empty((len(v), 3))
    for ep in np.unique(v[:, 2]):
        k = np.where(v[:, 2] == ep)[0]; s = rebound.Simulation(); s.G = K * K; s.t = 0.; s.integrator = "whfast"; s.dt = -2.; sun = body("sun", ep)
        for b, m in zip(BOD, GM): p, w = body(b, ep); s.add(m=m, x=p[0], y=p[1], z=p[2], vx=w[0], vy=w[1], vz=w[2])
        s.N_active = len(BOD); X, V = state(v[k])
        for p, w in zip(X + sun[0], V + sun[1]): s.add(x=p[0], y=p[1], z=p[2], vx=w[0], vy=w[1], vz=w[2])
        s.integrate(t - ep, exact_finish_time=1); Q = np.array([[q.x, q.y, q.z] for q in s.particles]); W = np.array([[q.vx, q.vy, q.vz] for q in s.particles]); x0[k] = Q[len(BOD):] - Q[0]; x1[k] = W[len(BOD):]
    return x0, x1
def job(q): return full(*q)
def par(v, t):
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(6) as ex: R = list(ex.map(job, [(c, t) for c in np.array_split(v, max(1, len(v) // 800))]))
    return np.vstack([r[0] for r in R]), np.vstack([r[1] for r in R])
if __name__ == "__main__":
    n, v = orbits(); print(len(n), "orbits with H < 17", flush=True)
    for pl in sys.argv[1:] or ("003142", "005938"):
        i = list(P["id"]).index(pl); t = P["mjd"][i] + P["day"][i] / 2 + 1 - (DT / 24 if pl != "006494" else 0) + 60 / 86400; a, b = float(P["ra"][i]), float(P["de"][i])
        ra, de, V, _ = sky(state(v, t)[0], t, v); k = np.where((sep(ra, de, a, b) < 30) & (V < 20) if pl == "006494" else v[:, 6] > 20)[0]; x, w = par(v[k], t); D = sky(x, t, v[k])[3]; ra2, de2, V2, _ = sky(x - w * (D * .0057755)[:, None], t, v[k]); mv = sep(ra[k], de[k], ra2, de2)
        inn = (np.abs(de2 - b) < 2.5) & (np.abs((ra2 - a + 180) % 360 - 180) * np.cos(np.radians(de2)) < 2.5) & (V2 < 18.7); o = [dict(name=str(n[k[j]]), ra=float(ra2[j]), de=float(de2[j]), V=round(float(V2[j]), 1)) for j in np.where(inn)[0]]
        print(pl, "MJD %.4f" % t, len(k), "orbits integrated; the planets move them by", np.round(np.quantile(mv, [.5, .95, 1]), 2), "deg;", len(o), "inside the plate:", [(r["name"], r["V"]) for r in o], flush=True); json.dump(dict(mjd=float(t), rows=o), open(os.path.join(C, f"mpcorb_{pl}.json"), "w"))
