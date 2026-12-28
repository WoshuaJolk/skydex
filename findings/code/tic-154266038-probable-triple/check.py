"""TIC 154266038: eclipse times and velocities against the Gaia DR4 orbit, controls and forecast.
Needs numpy only. Run from anywhere: python3 check.py
Eclipse shifts are measured from T = T0 + P n (A) and T0 + P (n + F2) (B), in BTJD = BJD_TDB - 2457000."""
import csv, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__))
P, T0, F2, REF = 15.962842, 2833.709348, .528952, 936.875      # REF = J2017.5
def table(f):
    with open(os.path.join(H, f)) as h: return list(csv.DictReader(h))
E = table('eclipse_times.csv'); V = table('gaia_velocities.csv'); G = table('gaia_orbit.csv')
te = np.array([float(r['predicted_btjd']) for r in E]); isA = np.array([r['eclipse'] == 'A' for r in E])
oc = np.array([float(r['shift_min']) for r in E]); se = np.hypot([float(r['err_min']) for r in E], 3.)   # 3 min added noise
tv = np.array([float(r['btjd']) for r in V]); rv = np.array([float(r['rv_kms']) for r in V])
s0 = np.hypot([float(r['err_kms']) for r in V], .3); sv = s0 * 1.57                                      # scaled to real scatter
g = {r['parameter']: float(r['value']) for r in G}; names = [r['parameter'] for r in G]
def anom(t, Pe, tp, e):
    M = 2*np.pi*(t - REF - tp)/Pe; x = M + e*np.sin(M)
    for _ in range(40): x = M + e*np.sin(x)
    return 2*np.arctan2(np.sqrt(1+e)*np.sin(x/2), np.sqrt(1-e)*np.cos(x/2))
delay = lambda t, Pe, tp, e, w: (1-e*e)*np.sin(anom(t, Pe, tp, e)+w)/(1+e*np.cos(anom(t, Pe, tp, e)))
speed = lambda t, Pe, tp, e, w: np.cos(anom(t, Pe, tp, e)+w) + e*np.cos(w)
def lsq(X, y, s):
    A = X/s[:, None]; C = np.linalg.inv(A.T@A); p = C@A.T@(y/s); return p, C, ((y/s-A@p)**2).sum()
tm = te.mean()
def Xe(t, a, f=None): return np.column_stack([t-tm, a*1., ~a*1.] + ([f] if f is not None else []))
def Xv(f): return np.column_stack([np.ones_like(tv), f])
orb = (g['period'], g['t_periastron'], g['eccentricity'], np.radians(g['arg_periastron']))
def joint(o):
    p, C, c = lsq(Xe(te, isA, delay(te, *o)), oc, se); q, D, d = lsq(Xv(speed(tv, *o)), rv, sv)
    return p[3], C[3, 3]**.5, c, q[1], D[1, 1]**.5, d
if __name__ == '__main__':
    rng = np.random.default_rng(1)
    lin = lsq(Xe(te, isA), oc, se); par = lsq(Xe(te, isA, ((te-tm)/1000)**2), oc, se); j = joint(orb)
    vc = lsq(np.ones((len(tv), 1)), rv, sv)[2]
    print(f'{len(te)} eclipses, {len(tv)} velocities')
    print(f'eclipse times: chi2 constant period {lin[2]:.1f}, parabola {par[2]:.1f}, Gaia orbit {j[2]:.1f}; amplitude {j[0]:+.1f} +- {j[1]:.1f} min')
    a0 = g['semi_major_axis']/2.384019
    print(f'bright star: amplitude {j[3]:+.1f} +- {j[4]:.1f} km/s; expected from the sky orbit {29.785*a0*np.sin(np.radians(g["inclination"]))/(g["period"]/365.25):.1f}; chi2 {vc:.1f} -> {j[5]:.1f}')
    best = j[2]+j[5]; print(f'joint gain in chi2 {lin[2]+vc-best:.1f}')
    ok = lambda o: (lambda k: k[0]*k[3] < 0 and k[2]+k[5] <= best)(joint(o))
    print('random circular orbits (1500-6000 d) as good:', np.mean([ok((np.exp(rng.uniform(np.log(1500), np.log(6000))), rng.uniform(0, 6000), 0., 0.)) for _ in range(6000)]))
    print("Gaia period, any phase, as good:", np.mean([ok((g['period'], x, 0., 0.)) for x in np.linspace(0, g['period'], 2000)]))
    f = speed(tv, *orb); print('shuffled velocities as large, same sign:', np.mean([lsq(Xv(f), rng.permutation(rv), sv)[0][1] <= j[3] for _ in range(5000)]))
    # size of the sky orbit: companion mass for a 1.0-Sun bright star
    yr = g['period']/365.25; mm = np.linspace(.05, 3, 5901); one = 1.0
    dark = mm[np.argmin(abs((one+mm)**(1/3)*yr**(2/3)*mm/(one+mm)-a0))]; m2, l = 1.2, .11
    print(f'sky orbit of the light centre {a0:.2f} au; dark companion of {dark:.2f} Suns, or two 0.6-Sun stars with 11% of the light give {(one+m2)**(1/3)*yr**(2/3)*(m2/(one+m2)-l):.2f} au; the bright star itself would then move {29.785*a0*np.sin(np.radians(g["inclination"]))/yr*(m2/(one+m2))/(m2/(one+m2)-l):.1f} km/s')
    # does the bright star move with the 15.96-d eclipses? grid in e, w; slow trend removed
    x = (tv-tv.mean())/900; Q = np.linalg.qr(np.column_stack([np.ones_like(x), x, x*x])/s0[:, None])[0]; pr = lambda z: z-(z@Q)@Q.T
    z = pr(rv/s0); sc2 = max(1, (z@z)/(len(rv)-3)); K = np.linspace(-150, 150, 6001); L = np.full(len(K), 1e9)
    for e in (0, .05, .1, .2, .3, .4, .5):
        for w in np.radians(np.arange(0, 360, 10)):
            n0 = np.pi/2-w; x0 = 2*np.arctan2(np.sqrt(1-e)*np.sin(n0/2), np.sqrt(1+e)*np.cos(n0/2)); tp = T0-(x0-e*np.sin(x0))*P/2/np.pi
            u = pr(speed(tv, P, tp-REF, e, w)/s0); L = np.minimum(L, (z@z)-2*K*(u@z)+K*K*(u@u))
    print(f'speed swing of the bright star at 15.96 d: below {abs(K[L-L.min() < 3.84*sc2]).max():.2f} km/s (nominal 95%, over the grid tested)')
    # forecast, minutes after T0 + P n, with the full Gaia covariance
    S = np.array([[float(r['corr_'+n]) for n in names] for r in G]); err = np.array([float(r['error']) for r in G]); D = rng.multivariate_normal([g[n] for n in names], S*np.outer(err, err), 4000)
    ix = [names.index(n) for n in ('period', 't_periastron', 'eccentricity', 'arg_periastron')]; D = D[(D[:, ix[2]] >= 0) & (D[:, ix[2]] < .9) & (D[:, ix[0]] > 1500)]
    n = np.arange(111, 121); t = T0+P*n; A = np.ones(len(t), bool); F = []
    for d in D:
        o = (d[ix[0]], d[ix[1]], d[ix[2]], np.radians(d[ix[3]])); p, C, c = lsq(Xe(te, isA, delay(te, *o)), oc, se)
        F.append(Xe(t, A, delay(t, *o))@rng.multivariate_normal(p, C))
    q = np.percentile(F, [2.5, 16, 50, 84, 97.5], axis=0)
    def lineby(r, f=None): X = Xe(t, A, f); return X@r[0], np.sqrt(np.einsum('ij,jk,ik->i', X, r[1], X))
    l, sl = lineby(lin); b, sb = lineby(par, ((t-tm)/1000)**2)
    with open(os.path.join(H, 'forecast.csv'), 'w') as h:
        h.write('cycle,reference_btjd,gaia_min,gaia_lo68,gaia_hi68,gaia_lo95,gaia_hi95,constant_min,constant_err,parabola_min,parabola_err\n')
        for i in range(len(t)): h.write(','.join([str(n[i]), f'{t[i]:.5f}']+[f'{v:.1f}' for v in (q[2, i], q[1, i], q[3, i], q[0, i], q[4, i], l[i], sl[i], b[i], sb[i])])+'\n')
    print(open(os.path.join(H, 'forecast.csv')).read())
