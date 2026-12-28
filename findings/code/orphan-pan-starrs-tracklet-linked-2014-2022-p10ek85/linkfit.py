"""Does one orbit fit a pilot asteroid's TESS sightings together with other observations years away? Sun + planets, RK4 with 1-day steps, own Levenberg-Marquardt.
Library; as a program it tests the short-arc catalogue look-alikes found by reported_a.py against their published MPC observations (read-only lookups by designation)."""
import sys, json, urllib.request, numpy as np, warnings; sys.path[:0] = ['.']; warnings.filterwarnings('ignore')
import truststore; truststore.inject_into_ssl()
from jpl import horizons; from orbit import observer; from astropy.time import Time; from astropy.coordinates import get_body_barycentric; from scipy.interpolate import CubicSpline
GM = 2.9591220828559115e-4; CL = 173.1446327; AS = 206264.806
_g = np.arange(2449000., 2461800., 4.); _a = Time(_g, format='jd', scale='tdb'); _s = get_body_barycentric('sun', _a, ephemeris='builtin').xyz.to_value('au').T
MU = dict(jupiter=1 / 1047.3486, saturn=1 / 3497.898, uranus=1 / 22902.98, neptune=1 / 19412.24, earth=1 / 328900.56, venus=1 / 408523.71, mars=1 / 3098708.); MUv = np.array(list(MU.values()))[:, None, None]
PP = CubicSpline(_g, np.stack([get_body_barycentric(n, _a, ephemeris='builtin').xyz.to_value('au').T - _s for n in MU], 1))
def acc(x, t): p = PP(t); d = p[:, None, :] - x[None]; return -GM * x / (x ** 2).sum(-1, keepdims=True) ** 1.5 + GM * (MUv * (d / (d ** 2).sum(-1, keepdims=True) ** 1.5 - (p / (p ** 2).sum(-1, keepdims=True) ** 1.5)[:, None, :])).sum(0)
def step(x, v, t, h): k1, l1 = v, acc(x, t); k2, l2 = v + h / 2 * l1, acc(x + h / 2 * k1, t + h / 2); k3, l3 = v + h / 2 * l2, acc(x + h / 2 * k2, t + h / 2); k4, l4 = v + h * l3, acc(x + h * k3, t + h); return x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4), v + h / 6 * (l1 + 2 * l2 + 2 * l3 + l4)
def integ(X, t0, tt):
    """states (n,6) at t0 -> states at times tt: (len(tt), n, 6)"""
    X = np.atleast_2d(X).astype(float); tt = np.asarray(tt, float); out = np.zeros((len(tt), len(X), 6)); o = np.argsort(tt)
    for sgn in (1., -1.):
        x, v, t = X[:, :3].copy(), X[:, 3:].copy(), t0
        for i in (o if sgn > 0 else o[::-1]):
            if (sgn > 0 and tt[i] < t0) or (sgn < 0 and tt[i] >= t0): continue
            while abs(tt[i] - t) > 1: x, v = step(x, v, t, sgn); t += sgn
            if tt[i] != t: x, v = step(x, v, t, tt[i] - t); t = tt[i]
            out[i, :, :3], out[i, :, 3:] = x, v
    return out
def obsdict(t, ra, dec, P, sig): a, b = np.radians(ra), np.radians(dec); U = np.c_[np.cos(b) * np.cos(a), np.cos(b) * np.sin(a), np.sin(b)]; E = np.c_[-np.sin(a), np.cos(a), 0 * a]; return dict(t=np.asarray(t, float), U=U, E=E, N=np.cross(U, E), P=np.asarray(P), sig=np.broadcast_to(np.asarray(sig, float) / AS, (len(a),)).copy())
def ground(mjd_utc, ra, dec, code, sig=1.): T, P, V = observer(np.asarray(mjd_utc, float), np.asarray(code)); return obsdict(T + 2400000.5, ra, dec, P, sig)
def join(*O): return {k: np.concatenate([o[k] for o in O]) for k in O[0]}
def resid(X, t0, O):
    """(n, 2*nobs) residuals in sigmas; first all East, then all North"""
    S = integ(X, t0, O['t']); d = S[..., :3] - O['P'][:, None]; rho = np.linalg.norm(d, axis=-1, keepdims=True); d = S[..., :3] - S[..., 3:] * rho / CL - O['P'][:, None]; u = d / np.linalg.norm(d, axis=-1, keepdims=True) - O['U'][:, None]
    return np.concatenate([(u * O['E'][:, None]).sum(-1) / O['sig'][:, None], (u * O['N'][:, None]).sum(-1) / O['sig'][:, None]]).T
H = np.array([1e-7] * 3 + [1e-9] * 3)
def fit(X0, t0, O, it=25):
    X = np.array(X0, float); mu = 1e-3; B = np.vstack([X] + [X + s * d for d in np.diag(H) for s in (1, -1)]); R = resid(B, t0, O); r = R[0]; c = r @ r
    for _ in range(it):
        J = ((R[1::2] - R[2::2]) / (2 * H[:, None])).T; A = J.T @ J; gk = J.T @ r; ok = False
        for _ in range(8):
            dx = -np.linalg.solve(A + mu * np.diag(np.diag(A)), gk); Bn = np.vstack([X + dx] + [X + dx + s * d for d in np.diag(H) for s in (1, -1)]); Rn = resid(Bn, t0, O); cn = Rn[0] @ Rn[0]
            if cn < c: ok = True; break
            mu *= 10
        if not ok: break
        done = c - cn < 1e-6 * max(c, 1); X, R, r, c, mu = X + dx, Rn, Rn[0], cn, mu / 5
        if done: break
    J = ((R[1::2] - R[2::2]) / (2 * H[:, None])).T; return X, r, np.linalg.inv(J.T @ J)
def tess_obs(S, sig_px=.5):
    L = horizons(COMMAND="'-95'", EPHEM_TYPE="'VECTORS'", CENTER="'500@10'", START_TIME="'JD2458352.5'", STOP_TIME="'JD2458383.5'", STEP_SIZE="'1h'", REF_PLANE="'FRAME'", OUT_UNITS="'AU-D'", VEC_TABLE="'2'"); TS = CubicSpline([float(c[0]) for c in L], [[float(q) for q in c[2:5]] for c in L])
    t = np.array([s['t'] for s in S]) + 2457000.; return obsdict(t, [s['ra'] for s in S], [s['dec'] for s in S], TS(t), sig_px * 21)
def lov(cov): w, V = np.linalg.eigh(cov); return V[:, -1] * np.sqrt(w[-1])
def linktest(X0, cov, t0, OT, OX, span=6., n=241):
    """best joint orbit of the TESS sightings OT and the other observations OX, started from the best point on the line of variations"""
    e1 = lov(cov); lam = np.linspace(-span, span, n); C = X0 + lam[:, None] * e1; O = join(OT, OX); R = resid(C, t0, O); k = np.argmin((R ** 2).sum(1)); X, r, cv = fit(C[k], t0, O); nt = len(OT['t']); nx = len(OX['t']); rt = np.r_[r[:nt], r[nt + nx:2 * nt + nx]]; rx = np.r_[r[nt:nt + nx], r[2 * nt + nx:]]
    return dict(X=X, lam=float(lam[k]), chi_t=float(rt @ rt), chi_x=float(rx @ rx), rms_x=float(np.sqrt((rx ** 2).mean()) * np.median(OX['sig']) * AS), worst_x=float(np.abs(rx).max() * np.median(OX['sig']) * AS), start=float(np.sqrt((R[k, :] ** 2)[np.r_[nt:nt + nx, 2 * nt + nx:2 * (nt + nx)]].mean()) * np.median(OX['sig']) * AS))
def mpc_obs(desig):
    q = urllib.request.Request('https://data.minorplanetcenter.net/api/get-obs', data=json.dumps({'desigs': [desig], 'output_format': ['OBS80']}).encode(), headers={'Content-Type': 'application/json'}, method='GET'); j = json.load(urllib.request.urlopen(q, timeout=120)); t, ra, de, cd = [], [], [], []
    for l in j[0]['OBS80'].splitlines():
        if len(l) < 80 or l[14] in 'SsVvRrXx': continue
        try: y, m, d = int(l[15:19]), int(l[20:22]), float(l[23:32]); t.append(Time('%d-%02d-%02d' % (y, m, int(d)), scale='utc').mjd + d % 1); ra.append(15 * (int(l[32:34]) + int(l[35:37]) / 60 + float(l[38:44]) / 3600)); de.append((int(l[45:47]) + int(l[48:50]) / 60 + float(l[51:56]) / 3600) * (-1 if l[44] == '-' else 1)); cd.append(int.from_bytes(l[77:80].encode(), 'big'))
        except ValueError: pass
    return np.array(t), np.array(ra), np.array(de), np.array(cd)
if __name__ == '__main__':
    R = json.load(open('results/tess_pilot_orbits.json')); OB = json.load(open('results/tess_pilot_objects.json')); out = {}
    for name, cands in (('1', []), ('2', ['2022 SU267', '2014 RB95', '2021 UE123', '2019 ND87']), ('5', [])):
        r = R[name]; X0 = np.array(r['X']); cov = np.array(r['cov']); t0 = r['t0']; OT = tess_obs(OB[name]); X, rr, _ = fit(X0, t0, OT); print('object %s: TESS alone chi2 %.1f for %d sightings (this integrator)' % (name, rr @ rr, len(OT['t'])))
        for d in cands:
            t, ra, de, cd = mpc_obs(d); OX = ground(t, ra, de, cd); L = linktest(X, cov, t0, OT, OX); out[d] = L | dict(n=len(t), X=L['X'].tolist())
            print('   %-12s %3d published obs, MJD %.0f-%.0f, codes %s: before fitting %.0f" off; joint orbit leaves them %.1f" rms (worst %.1f"), TESS chi2 %.1f' % (d, len(t), t.min(), t.max(), sorted({int(c).to_bytes(3, 'big').decode() for c in cd}), L['start'], L['rms_x'], L['worst_x'], L['chi_t']), flush=True)
    json.dump(out, open('results/tess_pilot_linktest.json', 'w'))
