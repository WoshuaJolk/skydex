"""check2_eclipses.py TESS_DIR: the eclipse-time test of HR 8077 done a second time with separate code, from the two TESS 2-minute light-curve files (sectors 55 and 82). Differences to eclipse_timing.py: the shape is a trapezoid-like smooth curve fitted per kind (not an average template), three ways of removing the slow wave,
both kinds of TESS light (SAP and PDCSAP), and orbit values drawn from their errors."""
import sys, glob, numpy as np
from astropy.io import fits
from scipy.optimize import least_squares
rng = np.random.default_rng(7); C = 299792.458
def nu_of(M, e):
    M = np.mod(M, 2*np.pi); E = M.copy()
    for _ in range(80): E -= (E - e*np.sin(E) - M)/(1 - e*np.cos(E))
    return 2*np.arctan(np.sqrt((1+e)/(1-e))*np.tan(E/2)), E
def z_star(jd, P, e, w, T, K):      # km along the line of sight, positive = farther, of the bright star
    nu, E = nu_of(2*np.pi*(jd-T)/P, e); a = K*P*86400*np.sqrt(1-e*e)/(2*np.pi); r = a*(1-e*np.cos(E)); return r*np.sin(nu+np.radians(w))
def load(f, col):
    h = fits.open(f); d = h[1].data; ok = (d['QUALITY'] == 0) & np.isfinite(d[col]) & np.isfinite(d['TIME']); return h[0].header['SECTOR'], np.array(d['TIME'][ok], float), np.array(d[col][ok], float)
def shape(x, D, s1, p): return D*np.exp(-(np.abs(x)/s1)**p)          # one flexible symmetric dip
P0, T0 = 2.0922, None
F = sorted(glob.glob(sys.argv[1] + '/*_lc.fits'))
def times(col, H, deg):
    out = []; S = [load(f, col) for f in F]
    # rough zero point by folding
    t = np.concatenate([s[1] for s in S]); y = np.concatenate([s[2]/np.median(s[2]) for s in S])
    global T0
    if T0 is None:
        ph = np.arange(0, P0/2, .004); t1, y1 = S[0][1], S[0][2]/np.median(S[0][2]); g = [np.mean(y1[np.abs((t1-t1[0]-p+P0/4) % (P0/2) - P0/4) < .015]) for p in ph]; T0 = t1[0] + ph[int(np.argmin(g))]
    ev = []
    for sec, t, y in S:
        for n2 in range(int((t[0]-T0)/(P0/2))-1, int((t[-1]-T0)/(P0/2))+2):
            c = T0 + n2*P0/2; m = np.abs(t-c)*24 < H
            if m.sum() < .9*2*H*30: continue
            x = (t[m]-c)*24; v = y[m]/np.median(y[m]); o = np.abs(x) > 1.4
            if min((x[o] < 0).sum(), (x[o] > 0).sum()) < 12: continue
            ev.append((sec, n2 % 2, n2/2, c, x, v))
    # common shape per kind, then time per dip, iterated
    sh = np.zeros(len(ev)); par = {0: np.array([.006, .65, 2.2]), 1: np.array([.0075, .65, 2.2])}
    for it in range(5):
        for k in (0, 1):
            idx = [i for i, e in enumerate(ev) if e[1] == k]
            def res(q):
                r = []
                for i in idx:
                    x, v = ev[i][4]-sh[i], ev[i][5]; A = np.vander(x, deg+1); m = shape(x, *q); b = np.linalg.lstsq(A, v+m, rcond=None)[0]; r.append(v+m-A@b)
                return np.concatenate(r)/3e-4
            par[k] = least_squares(res, par[k], x_scale=[1e-3, .1, .5]).x
        er = np.zeros(len(ev))
        for i, e in enumerate(ev):
            def r1(q): x = e[4]; m = shape(x-q[0], *par[e[1]]); A = np.vander(x, deg+1); b = np.linalg.lstsq(A, e[5]+q[1]*m, rcond=None)[0]; return e[5]+q[1]*m-A@b
            s = least_squares(r1, [sh[i], 1.], x_scale=[.01, .05]); sh[i] = s.x[0]; er[i] = np.sqrt(np.linalg.inv(s.jac.T@s.jac)[0, 0]*2*s.cost/(len(e[4])-deg-3))
    return np.array([[e[0], e[1], e[2], e[3]+d/24, s/24] for e, d, s in zip(ev, sh, er)]), par
ORB = {'Griffin 2011': (1976.6, .389, 14.2, 2452976.8, 10.54)}
def fit(q, orb, free=True, s0=0., use=None):
    if use is not None: q = q[use]
    kind, n, tt = q[:, 1], q[:, 2], q[:, 3]; L = -z_star(tt+2457000, *orb[:5])*orb[5]/C/86400
    A = np.c_[np.ones(len(n)), n-n.mean(), kind-kind.mean()]; y = tt-tt.mean()
    if free: A = np.c_[A, L-L.mean()]
    else: y = y-s0*(L-L.mean())
    c, *_ = np.linalg.lstsq(A, y, rcond=None); r = y-A@c; dof = len(n)-A.shape[1]; sig2 = (r**2).sum()/dof; cov = np.linalg.inv(A.T@A)*sig2
    return c, np.sqrt(np.diag(cov)), r, dof
if __name__ == '__main__':
    base = None
    for col in ('PDCSAP_FLUX', 'SAP_FLUX'):
        for H in (2.2, 3.0):
            for deg in (1, 2, 3):
                q, par = times(col, H, deg); c, e, r, dof = fit(q, ORB['Griffin 2011']+(1.16,)); rms = r.std()*86400
                s = [(fit(q, ORB['Griffin 2011']+(1.16,), False, v)[2]**2).sum() for v in (0, 1, -.862)]; s2 = (r**2).sum()/dof
                print(f'{col[:6]} half-window {H} h, baseline order {deg}: {len(q)} dips {np.bincount((q[:,0]==82).astype(int))}, s = {c[3]:.2f} +- {e[3]:.2f}, inner period {c[1]:.6f} d, scatter {rms:.0f} s (measuring error {np.median(q[:,4])*86400:.0f} s); extra chi2 over best for s=0: {s[0]/s2-dof:.1f}, s=1: {s[1]/s2-dof:.1f}, s=-0.86: {s[2]/s2-dof:.1f}; depths {100*par[0][0]:.3f} {100*par[1][0]:.3f} %, FWHM {2*par[0][1]*np.log(2)**(1/par[0][2]):.2f} {2*par[1][1]*np.log(2)**(1/par[1][2]):.2f} h')
                if base is None: base = q
    q = base; np.savetxt('eclipse_times_2.csv', q, delimiter=',', fmt=['%d', '%d', '%.1f', '%.6f', '%.6f'], header='sector,kind(0=A 1=B),cycle,mid_time_BTJD,measuring_error_d', comments='')
    for sec in (55, 82):
        for k in (0, 1, None):
            m = (q[:, 0] == sec) & ((q[:, 1] == k) if k is not None else True); A = np.c_[np.ones(m.sum()), q[m, 2]] if k is not None else np.c_[np.ones(m.sum()), q[m, 2], q[m, 1]]; c, res, *_ = np.linalg.lstsq(A, q[m, 3]-q[m, 3].mean(), rcond=None); r = q[m, 3]-q[m, 3].mean()-A@c; e = np.sqrt(np.linalg.inv(A.T@A)[1, 1]*(r**2).sum()/(m.sum()-A.shape[1])); print(f'  sector {sec} kind {k}: {m.sum()} dips, period inside the sector {c[1]:.5f} +- {e:.5f} d')
    for k in (0, 1):
        m = q[:, 1] == k; qq = q[m].copy(); A = None
        kind, n, tt = qq[:, 1], qq[:, 2], qq[:, 3]; L = -z_star(tt+2457000, *ORB['Griffin 2011'])*1.16/C/86400; A = np.c_[np.ones(len(n)), n-n.mean(), L-L.mean()]; y = tt-tt.mean(); c, *_ = np.linalg.lstsq(A, y, rcond=None); r = y-A@c; e = np.sqrt(np.linalg.inv(A.T@A)[2, 2]*(r**2).sum()/(len(n)-3)); print(f'  only dip kind {k}: s = {c[2]:.2f} +- {e:.2f}')
    # orbit errors and mass ratio
    S = []
    for _ in range(3000):
        o = (rng.normal(1976.6, .8), rng.normal(.389, .003), rng.normal(14.2, .6), rng.normal(2452976.8, 2.7), rng.normal(10.54, .05), rng.uniform(1.05, 1.25)); i = rng.integers(0, len(q), len(q)); S.append(fit(q, o, use=i)[0][3])
    print('  bootstrap over dips and orbit errors: s 2.5/16/50/84/97.5%', np.percentile(S, [2.5, 16, 50, 84, 97.5]).round(2), 'share of draws below 0:', np.mean(np.array(S) < 0))
    # wrong orbit phase: is s unique to the true date of the orbit?
    v = []
    for d in np.arange(0, 1976.6, 40): c, e, r, dof = fit(q, (1976.6, .389, 14.2, 2452976.8+d, 10.54, 1.16), False, 1.); v.append((d, (r**2).sum()))
    v = np.array(v); s2 = fit(q, ORB['Griffin 2011']+(1.16,))[2].var()*len(q)/(len(q)-4); print('  orbit shifted in time (days), chi2 above the best with s = 1:'); print('  ', ' '.join(f'{a:.0f}:{(b-v[:,1].min())/s2:.0f}' for a, b in v))
    L = -z_star(q[:, 3]+2457000, *ORB['Griffin 2011'])*1.16; print('  expected line-of-sight speed of the companion in the two sectors (km/s relative to the centre of mass, + = receding, light time grows):', [round(np.polyfit(q[q[:, 0] == s, 3]*86400, L[q[:, 0] == s]*(1), 1)[0], 2) for s in (55, 82)], 'light-time difference between sectors (s): %.0f' % ((L[q[:, 0] == 82].mean()-L[q[:, 0] == 55].mean())/C))
