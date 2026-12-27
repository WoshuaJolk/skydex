"""Mean plane of the 46 distant Kuiper belt objects of Siraj, Chyba & Tremaine (2025), with their method,
once with every object at its place on 2025 May 5 and once at the place where it was discovered.
Run:  uv run --with numpy,scipy python measure.py          (about a minute; writes numbers.json)

Method (their section 2): given the place r of an object, its orbit pole J has probability exp(gamma J.m) / I0(gamma sin(angle r,m)).
Maximise over the plane m and the concentration gamma. With k = gamma m the log likelihood is concave, so Newton's method finds the one maximum.
"strength" below is their quantity sqrt(2 x gain in log likelihood over the invariable plane). It has two free parameters: 2.74 means p = 0.02."""
import csv, itertools, json, sys
import numpy as np
from scipy.special import i0e, i1e
from scipy.optimize import minimize_scalar

rows = list(csv.DictReader(open('objects.csv')))
get = lambda t: (np.array([[float(o[c + t]) for c in ('x_', 'y_', 'z_')] for o in rows]), np.array([[float(o[c + t]) for c in ('vx_', 'vy_', 'vz_')] for o in rows]))
X25, V25 = get('2025'); Xd, Vd = get('disc')                       # barycentric, ecliptic J2000, au and au/day
a = np.array([float(o['a_au']) for o in rows]); jd = np.array([float(o['discovery_jd_tt']) for o in rows]); T25 = 2460800.5
MU = 0.01720209895**2 * (1 + 1/6023600 + 1/408523.71 + 1/328900.56 + 1/3098708 + 1/1047.3486 + 1/3497.898 + 1/22902.98 + 1/19412.24)
hat = lambda u: u / np.linalg.norm(u, axis=-1, keepdims=True)
def normal(i, node): i, node = np.radians([i, node]); return np.array([np.sin(i)*np.sin(node), -np.sin(i)*np.cos(node), np.cos(i)])
def angles(m): m = hat(m); return np.degrees(np.arccos(m[..., 2])), np.degrees(np.arctan2(m[..., 0], -m[..., 1])) % 360
INV = normal(1.6, 107.)                                            # invariable plane, as in the paper
poles = lambda X, V: (hat(np.cross(X, V)), hat(X))

def loglike(k, S, r):                                              # k (trial,3), S (trial,3), r (trial,object,3)
    c = np.einsum('bij,bj->bi', r, k); x = np.sqrt(np.maximum((k*k).sum(1)[:, None] - c*c, 0))
    return (k*S).sum(1) - (np.log(i0e(x)) + x).sum(1)
def fit(J, r):
    """returns 2 dlogL with gamma refitted at the invariable plane, 2 dlogL with gamma held at its best value, and k"""
    S = J.sum(1); out = []
    for fixed in (False, True):
        k = np.tile(13*INV, (len(J), 1))
        for _ in range(80):
            c = np.einsum('bij,bj->bi', r, k); p = k[:, None] - c[..., None]*r; x = np.sqrt(np.maximum((p*p).sum(2), 1e-20)); u = p/x[..., None]
            A = i1e(x)/i0e(x); q = A/x; dA = 1 - q - A*A; g = S - (A[..., None]*u).sum(1)
            H = q.sum(1)[:, None, None]*np.eye(3) - np.einsum('bi,bia,bic->bac', q, r, r) + np.einsum('bi,bia,bic->bac', dA - q, u, u)
            d = ((g @ INV)/np.einsum('a,bac,c->b', INV, H, INV))[:, None]*INV if fixed else np.linalg.solve(H, g[..., None])[..., 0]
            n = np.linalg.norm(d, axis=1); d *= np.minimum(1, 5/np.maximum(n, 1e-12))[:, None]; k = k + d
            if n.max() < 1e-8: break
        out.append(k)
    best = loglike(out[0], S, r); held = np.linalg.norm(out[0], axis=1)[:, None]*INV
    return 2*(best - loglike(out[1], S, r)), 2*(best - loglike(held, S, r)), out[0]
def one(X, V, sel=slice(None)):
    J, r = poles(X[sel], V[sel]); t, h, k = fit(J[None], r[None]); i, node = angles(k[0])
    return dict(N=len(J), strength_refitted=t[0]**.5, strength_held=h[0]**.5, p_refitted=np.exp(-t[0]/2), p_held=np.exp(-h[0]/2), incl=i, node=node, gamma=np.linalg.norm(k[0]), tilt=np.degrees(np.arccos(hat(k[0]) @ INV)))
def move(X, V, dt):
    """two-body motion about the barycentre (same places as the N-body run to within a few arcsec)"""
    r0 = np.linalg.norm(X, axis=-1); A = 1/(2/r0 - (V*V).sum(-1)/MU); n = np.sqrt(MU/A**3); ec = 1 - r0/A; es = (X*V).sum(-1)/np.sqrt(MU*A); M = n*dt; d = M + 0.
    for _ in range(60): d = d - (d - ec*np.sin(d) + es*(1 - np.cos(d)) - M)/(1 - ec*np.cos(d) + es*np.sin(d))
    F = 1 - A/r0*(1 - np.cos(d)); G = dt - (d - np.sin(d))/n; Y = F[..., None]*X + G[..., None]*V; r = np.linalg.norm(Y, axis=-1)
    return Y, (-np.sqrt(MU*A)/(r*r0)*np.sin(d))[..., None]*X + (1 - A/r*(1 - np.cos(d)))[..., None]*V

if __name__ == '__main__':
    out = {}; R = lambda d: {k: round(float(v), 4) for k, v in d.items()}
    moved = np.degrees(np.arccos(np.clip((hat(X25)*hat(Xd)).sum(1), -1, 1)))
    out['moved_deg_median_max'] = [round(float(np.median(moved)), 1), round(float(moved.max()), 1)]; out['delay_yr_median'] = round(float(np.median(T25 - jd)/365.25), 1); print('moved', out['moved_deg_median_max'], 'years', out['delay_yr_median'])
    for nm, sel in (('80-400', a > 0), ('80-200', a < 200), ('200-400', a > 200)):
        out[nm] = {'2025 May 5': R(one(X25, V25, sel)), 'discovery': R(one(Xd, Vd, sel))}
        for w, d in out[nm].items(): print(f"{nm} au, places of {w:10s} N={d['N']:.0f}: strength {d['strength_refitted']:.2f} (gamma refitted, p={d['p_refitted']:.2f}), {d['strength_held']:.2f} (held); plane i={d['incl']:.1f} node={d['node']:.0f}, tilt {d['tilt']:.1f}")
    # Four objects carry a second discovery mark in the MPC records. That of 1999 CF119 is from March 2026 and cannot be its discovery; the other three are tried in all combinations.
    names = [o['name'] for o in rows]; two = [names.index(n) for n in ('2013 VU71', '2015 SO20', '2015 TV361')]; f = []
    for c in itertools.product((0, 1), repeat=3):
        X, V = Xd.copy(), Vd.copy()
        for j, q in zip(two, c):
            if q: y = move(X25[j:j+1], V25[j:j+1], np.array([float(rows[j]['second_mark_jd_tt']) - T25])); X[j], V[j] = y[0][0], y[1][0]
        f.append(one(X, V))
    out['other_discovery_dates_min_max'] = {k: [round(float(min(z[k] for z in f)), 3), round(float(max(z[k] for z in f)), 3)] for k in ('strength_refitted', 'p_refitted', 'tilt')}; print('other marked dates', out['other_discovery_dates_min_max'])
    out['leave_one_out'] = {}
    for w, X, V in (('discovery', Xd, Vd), ('2025 May 5', X25, V25)):
        q = [one(np.delete(X, i, 0), np.delete(V, i, 0))['strength_refitted'] for i in range(46)]; out['leave_one_out'][w] = [round(float(min(q)), 2), round(float(max(q)), 2)]
    J, r = poles(Xd, Vd); best = fit(J[None], r[None])[2]; S = J.sum(0)[None]; PRINTED = normal(15, 120)
    q = minimize_scalar(lambda g: -loglike(g*PRINTED[None], S, r[None])[0], bounds=(.1, 100), method='bounded'); z = 2*(loglike(best, S, r[None])[0] + q.fun); out['printed plane (15, 120) at discovery places: 2dlogL, p'] = [round(float(z), 2), round(float(np.exp(-z/2)), 3)]
    out['strength_by_years_after_discovery'] = {k: round(float(one(*move(Xd, Vd, np.full(46, 365.25*k)))['strength_refitted']), 2) for k in (0, 1, 3, 5, 10, 15)}
    for k in ('leave_one_out', 'printed plane (15, 120) at discovery places: 2dlogL, p', 'strength_by_years_after_discovery'): print(k, out[k])

    # What a belt of known plane gives when it is found at the 46 real discovery places and then moved along its orbits to 2025 May 5
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 4000; rng = np.random.default_rng(20261224)
    radial = (Vd*r).sum(1)[:, None]*r; speed = np.linalg.norm(Vd - radial, axis=1); psi = np.linspace(0, 2*np.pi, 2881)[:-1]
    e1 = hat(np.cross(r, [0, 0, 1.])); e2 = np.cross(r, e1); ring = np.cos(psi)[None, :, None]*e1[:, None] + np.sin(psi)[None, :, None]*e2[:, None]   # every pole that passes through the place
    t = hat(np.cross(INV, r)); twin = J - 2*(J*t).sum(1)[:, None]*t                                            # mirror image: same place and inclination, but sinking instead of rising
    obs25, obsd = one(X25, V25)['strength_refitted'], one(Xd, Vd)['strength_refitted']; out['simulation'] = {}
    for nm, m, law, g in (('no tilt, orbits mirrored at random', INV, 2, 0), ('no tilt, exp(12 cos i)', INV, 0, 12), ('no tilt, sin i Rayleigh 18 deg', INV, 1, 0),
                         ('tilted as printed in the paper (15, 120), gamma 12', PRINTED, 0, 12), ('tilted as printed in the paper (15, 120), gamma 14.85', PRINTED, 0, 14.85)):
        mu = ring @ m; w = np.exp(g*(mu - 1)) if law == 0 else np.where(mu > 0, np.exp(-(1 - mu**2)/2/np.sin(np.radians(18))**2)*mu, 0)
        cdf = np.cumsum(w, 1); td, kd, t5, k5 = [], [], [], []
        for b in range(0, N, 250):
            n = min(250, N - b)
            if law == 2: P = np.where((rng.random((n, 46)) < .5)[..., None], J, twin)
            else: idx = np.stack([np.searchsorted(cdf[i], rng.random(n)*cdf[i, -1]) for i in range(46)], 1); P = ring[np.arange(46), np.minimum(idx, 2879)]
            U = radial + speed[:, None]*np.cross(P, r); XX = np.broadcast_to(Xd, U.shape); Y, W = move(XX, U, np.broadcast_to(T25 - jd, (n, 46)))
            x, _, k = fit(*poles(XX, U)); td.append(x); kd.append(k); x, _, k = fit(*poles(Y, W)); t5.append(x); k5.append(k)
        td, kd, t5, k5 = map(np.concatenate, (td, kd, t5, k5)); off = hat(k5).mean(0) - m
        d = dict(trials=N, share_2025_at_least_as_strong=(t5**.5 >= obs25).mean(), share_discovery_at_most_as_strong=(td**.5 <= obsd).mean())
        if law or m is INV: d |= dict(share_discovery_at_least_2p62=(td**.5 >= obs25).mean(), false_tilt_deg_2025=np.degrees(np.linalg.norm(off[:2])), false_tilt_node_2025=np.degrees(np.arctan2(off[0], -off[1])) % 360, false_tilt_deg_discovery=np.degrees(np.linalg.norm((hat(kd).mean(0) - m)[:2])))
        out['simulation'][nm] = R(d); print(nm, out['simulation'][nm], flush=True)
    json.dump(out, open('numbers.json', 'w'), indent=1)
