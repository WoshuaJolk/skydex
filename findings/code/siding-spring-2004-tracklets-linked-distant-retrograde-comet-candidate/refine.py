"""Orbit from the 4 Siding Spring nights plus LONEOS 28 Mar (and, separately, the probable 15 May)."""
import io, contextlib
from nbody import *
from scipy.ndimage import gaussian_filter
z = np.load('results/orbit2004.npz'); X, cov, t0 = z['X'], z['cov'], float(z['t0']); L = json.load(open('data/loneos/list.json')); q = np.load('results/lstack2.npz'); _, _, (t, P, U, E, N, s) = ours(); add = {}
use = {53092: [162, 182, 202, 222], 53140: [23, 48, 73]}
for night, ex in use.items():
    al = [o['mjd_start'] for o in L if int(o['mjd_start']) == night]; me = np.mean([o['mjd_start'] for o in L if int(o['mjd_start']) == night and int(o['product_id'].split('_')[3]) in ex]) + 22.5 / 86400
    st = q[f'{night}_st']; g = np.where(np.isfinite(st), st, 0); oy, ox = np.mgrid[-121:122, -121:122] * 2.; j = (np.hypot(ox, oy) < 6); F = gaussian_filter(g, 1.5); F = F - np.median(F); k = np.unravel_index(np.where(j, F, -9e9).argmax(), F.shape); b = F[k[0] - 1:k[0] + 2, k[1] - 1:k[1] + 2]
    dx = .5 * (b[1, 0] - b[1, 2]) / (b[1, 0] - 2 * b[1, 1] + b[1, 2]); dy = .5 * (b[0, 1] - b[2, 1]) / (b[0, 1] - 2 * b[1, 1] + b[2, 1]); xo, yo = -(ox[k] + 2 * dx), oy[k] + 2 * dy      # image x runs west: ra = ra0 - ox
    ra, de, S, r, rho = where(X, cov, t0, me, b'699'); sn = float(np.nanmax(np.where(j, q[f'{night}_SN'], -99))); err = 7. / 2.355 / sn; err = np.hypot(err, .4)
    add[night] = (me, ra + xo / 3600 / np.cos(np.radians(de)), de + yo / 3600, err); print(night, 'measured minus predicted: E %+.1f" N %+.1f" +- %.1f" | MJD %.5f RA %.5f Dec %.5f' % (xo, yo, err, *add[night][:3]))
def fitwith(nn):
    m = np.array([add[n][0] for n in nn]); a, b, e = [np.array([add[n][i] for n in nn]) for i in (1, 2, 3)]; T, Pp, _ = observer(m, np.full(len(m), int.from_bytes(b'699', 'big'))); a, b = np.radians(a), np.radians(b)
    u = np.c_[np.cos(b) * np.cos(a), np.cos(b) * np.sin(a), np.sin(b)]; ee = np.c_[-np.sin(a), np.cos(a), 0 * a]; Y, c, chi = refit(X, t0, np.r_[t, T], np.r_[P, Pp], np.r_[U, u], np.r_[E, ee], np.r_[N, np.cross(u, ee)], np.r_[s, e / AS]); return Y, c, chi / (2 * len(t) + 2 * len(m) - 6)
for nm, nn in (('SSS + 28 Mar', [53092]), ('SSS + 28 Mar + 15 May', [53092, 53140])):
    Y, c, chi = fitwith(nn); el = elements(Y); G = np.random.default_rng(0).multivariate_normal(Y, c, 2000); ee = np.array([[*(lambda d: (d['q'], d['e'], d['i']))(elements(y))] for y in G]).std(0); print('\n%s: chi2/dof %.2f q %.3f+-%.3f e %.4f+-%.4f i %.3f+-%.3f' % (nm, chi, el['q'], ee[0], el['e'], ee[1], el['i'], ee[2]))
    np.savez('results/orbit_%s.npz' % ('b' if len(nn) > 1 else 'a'), X=Y, cov=c, t0=t0)
    for m, code in ((53140.19, b'699'), (53741.4812, b'705'), (53799.235, b'691'), (53803.227, b'691')): r = where(Y, c, t0, m, code); w, v = np.linalg.eigh(r[2]); print('   MJD %.3f RA %.5f Dec %.5f 1-sigma %.1f x %.1f" at %.0f deg | rate %.2f %.2f "/h | %.2f au' % (m, r[0], r[1], w[1] ** .5, w[0] ** .5, np.degrees(np.arctan2(v[0, 1], v[1, 1])) % 180, *r[3], r[4]))
