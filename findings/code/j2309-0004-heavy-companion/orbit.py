"""Orbit of EPIC 246429212 = SDSS J230911.41-000434.0 from the tables in this folder.
1. velocity of each of 7 single SDSS exposures: seven hydrogen lines, one velocity per exposure, line shapes shared
2. orbital clock and phase from light (K2 and ZTF): one wave per orbit (Doppler brightening) and two waves per orbit (tide), phase shared with the velocities
3. K, mass function, smallest companion mass; the same at half the period
4. checks: each half of the data alone, the 2018 SOAR velocities, the published orbits
Prints everything and writes numbers.json. Needs numpy and scipy; takes about half a minute."""
import csv, json
import numpy as np
from scipy.optimize import least_squares
from scipy.special import wofz
from scipy.interpolate import BSpline
C = 299792.458; G = 6.6743e-8; MSUN = 1.98841e33; T0 = 9000.0
LINES = {'Ha': (6564.61, 4000), 'Hb': (4862.69, 4000), 'Hg': (4341.69, 4000), 'Hd': (4102.89, 4000), 'He': (3971.20, 1800), 'H8': (3890.15, 1800), 'H9': (3836.47, 1800)}
num = {}
rows = list(csv.DictReader(open('exposures.csv'))); names = [r['exposure'] for r in rows]; T = np.array([float(r['bjd_tdb_minus_2450000']) for r in rows])
sp = {}
for r in csv.DictReader(open('spectra.csv')): sp.setdefault((r['exposure'], r['arm']), []).append((float(r['wavelength_vacuum_A']), float(r['flux']), float(r['error'])))
sp = {k: np.array(v).T for k, v in sp.items()}

# ---------- 1. velocities ----------
def voigt(x, a, s, g): z = 1j*g/(s*2**.5); return a*wofz(x/(s*2**.5)+z).real/wofz(z).real
def velocities(lines):
    B = []
    for (n, arm), (w, f, e) in sp.items():
        for l in lines:
            if (arm == 'b' and l == 'Ha') or (arm == 'r' and l != 'Ha'): continue
            w0, hw = LINES[l]; x = (w/w0-1)*C; k = abs(x) < hw
            if l == 'He': k &= abs(w-3934.8) > 8
            m = np.median(f[k]); B.append((names.index(n), (n[:4] == '2000', l), x[k], f[k]/m, np.maximum(e[k]/m, .004), hw))
    sh = sorted({b[1] for b in B}, key=str); N = len(names)
    def res(p):
        out = []
        for i, s, x, y, e, hw in B:
            a, ls, lg = p[N+3*sh.index(s):N+3*sh.index(s)+3]; t = 1-voigt(x-p[i], a, np.exp(ls), np.exp(lg)); A = np.c_[t, t*x/hw, t*(x/hw)**2]/e[:, None]
            out.append(A@np.linalg.lstsq(A, y/e, rcond=None)[0]-y/e)
        return np.concatenate(out)
    n3 = 3*len(sh); r = least_squares(res, [0.]*N+[.6, 5.5, 6.2]*len(sh), loss='soft_l1', f_scale=2., x_scale=[50.]*N+[.1, .3, .3]*len(sh), bounds=([-600.]*N+[.05, 4.1, 3.]*len(sh), [600.]*N+[1., 7.3, 8.]*len(sh)), max_nfev=100)
    cov = np.linalg.pinv(r.jac.T@r.jac); red = 2*r.cost/(len(r.fun)-len(r.x)); return r.x[:N], np.sqrt(np.diag(cov)[:N]*max(red, 1)), red

# ---------- 2. light ----------
def waves(t, f): a = 2*np.pi*f*(t-T0); return np.c_[np.cos(a), np.sin(a), np.cos(2*a), np.sin(2*a)]
def load_light():
    L = {}
    k = np.array([[float(x) for x in r.values()] for r in csv.DictReader(open('k2.csv'))]); t, y = k[:, 0], k[:, 1]/np.median(k[:, 1])-1; k = abs(y) < .1; t, y = t[k], y[k]
    kn = np.linspace(t[0]-1e-3, t[-1]+1e-3, 54); S = BSpline.design_matrix(t, np.r_[[kn[0]]*3, kn, [kn[-1]]*3], 3).toarray(); S = S[:, S.any(0)]; g = np.ones(len(t), bool)
    for _ in range(6): M = np.c_[waves(t, 2.0454), S]; c = np.linalg.lstsq(M[g], y[g], rcond=None)[0]; r = y-M@c; s = 1.4826*np.median(abs(r[g])); g = abs(r) < 4*s
    L['K2'] = (t[g], y[g], np.full(g.sum(), s), S[g])
    z = list(csv.DictReader(open('ztf.csv')))
    for b in ('zg', 'zr', 'zi'):
        for fld in sorted({r['field'] for r in z}):
            a = np.array([(float(r['hjd_utc_minus_2450000'])+69.2/86400, float(r['mag'])) for r in z if r['filter'] == b and r['field'] == fld])
            if len(a) < 40: continue
            y = 10**(-.4*(a[:, 1]-np.median(a[:, 1])))-1; s = 1.4826*np.median(abs(y-np.median(y))); k = abs(y-np.median(y)) < 4*s; L[f'ZTF {b} {fld}'] = (a[k, 0], y[k], np.full(k.sum(), s), np.ones((k.sum(), 1)))
    return L
def pieces(L, F):
    """normal equations of the four waves at each frequency, slow trend or mean projected out"""
    P = {}
    for k, (t, y, s, S) in L.items():
        Q, _ = np.linalg.qr(S/s[:, None]); yy = y/s; yy = yy-Q@(Q.T@yy); o = []
        for f in F: W = waves(t, f)/s[:, None]; W = W-Q@(Q.T@W); o.append((W.T@W, W.T@yy))
        P[k] = o
    return P
def light_gain(P, i, ph):
    """improvement of chi2 when wave 1 peaks at phase ph and wave 2 at ph and ph+0.5 (both sizes free, not negative), summed over the light curves"""
    c1, s1, c2, s2 = np.cos(2*np.pi*ph), np.sin(2*np.pi*ph), np.cos(4*np.pi*ph), np.sin(4*np.pi*ph); z = 0*ph; U = np.array([[c1, s1, z, z], [z, z, c2, s2]]); tot = 0*ph
    for k in P:
        A, b = P[k][i]; a11 = np.einsum('ip,ij,jp->p', U[0], A, U[0]); a22 = np.einsum('ip,ij,jp->p', U[1], A, U[1]); a12 = np.einsum('ip,ij,jp->p', U[0], A, U[1]); b1 = U[0].T@b; b2 = U[1].T@b
        d = a11*a22-a12**2; x1 = (a22*b1-a12*b2)/d; x2 = (a11*b2-a12*b1)/d; only1 = np.where(b1 > 0, b1**2/a11, 0); only2 = np.where(b2 > 0, b2**2/a22, 0); tot = tot+np.where((x1 > 0) & (x2 > 0), x1*b1+x2*b2, np.maximum(only1, only2))
    return tot
def rvfit(f, ph, v, e, t):
    M = np.c_[-np.cos(2*np.pi*(f*(t-T0)-ph)), np.ones(len(t))]/e[:, None]; c = np.linalg.lstsq(M, v/e, rcond=None)[0]; return c, np.linalg.inv(M.T@M), ((M@c-v/e)**2).sum()

# ---------- 3. masses ----------
def fmass(P, K): return P*86400*(K*1e5)**3/(2*np.pi*G)/MSUN
def m2min(f, m1):
    m = 1.
    for _ in range(200): m = (f*(m1+m)**2)**(1/3)
    return m

if __name__ == '__main__':
    v, e0, red = velocities(list(LINES)); print('hydrogen lines, reduced chi2 %.2f' % red); jk = np.array([velocities([l for l in LINES if l != q])[0] for q in LINES]); ej = np.sqrt(6/7*((jk-jk.mean(0))**2).sum(0)); e = np.maximum(np.hypot(e0, 5), ej)
    for n, t, a, b, c, d in zip(names, T, v, e0, ej, e): print(f'  {n:12s} BJD {2450000+t:.4f}  v {a:7.1f} km/s, formal error {b:4.1f}, leaving out one line at a time {c:4.1f}, used {d:4.1f}')
    i, j = v.argmax(), v.argmin(); num['velocity_max'], num['velocity_min'] = [round(v[i], 1), round(e[i], 1)], [round(v[j], 1), round(e[j], 1)]; num['velocities'] = {n: [round(a, 1), round(b, 1)] for n, a, b in zip(names, v, e)}
    L = load_light(); print('light:', {k: len(x[0]) for k, x in L.items()})
    F = np.arange(2.0440, 2.0468, .00002); P = pieces({'K2': L['K2']}, F); g = np.array([b@np.linalg.solve(A, b) for A, b in P['K2']]); i = g.argmax(); w = F[g > g[i]-1]; A, b = P['K2'][i]; c = np.linalg.solve(A, b); s = np.sqrt(np.diag(np.linalg.inv(A)))
    p1 = np.arctan2(c[1], c[0])/2/np.pi % 1; p2 = np.arctan2(c[3], c[2])/4/np.pi % .5; d = (p1-p2+.25) % .5-.25; a1, a2 = np.hypot(*c[:2]), np.hypot(*c[2:]); sd = np.hypot(s[0]/a1/2/np.pi, s[2]/a2/4/np.pi)
    print(f'K2 alone: orbital frequency {F[i]:.5f} +- {np.ptp(w)/2:.5f} per day; once per orbit {1e3*a1:.2f} +- {1e3*s[0]:.2f}, twice per orbit {1e3*a2:.2f} +- {1e3*s[2]:.2f} thousandths; the first peaks {d:+.3f} +- {sd:.3f} orbit from a peak of the second'); num['k2'] = dict(f=round(F[i], 5), f_err=round(np.ptp(w)/2, 5), once=[round(1e3*a1, 2), round(1e3*s[0], 2)], twice=[round(1e3*a2, 2), round(1e3*s[2], 2)], phase_gap=[round(d, 3), round(sd, 3)])
    F = np.arange(2.04490, 2.04552, .000001); ph = np.arange(0, 1, .0025); P = pieces(L, F); LG = np.array([light_gain(P, i, ph) for i in range(len(F))]); X = np.zeros_like(LG); K_ = np.zeros_like(LG)
    a = 2*np.pi*F[:, None]*(T-T0); w = 1/e**2; W = w.sum()
    for j, p in enumerate(ph): y = -np.cos(a-2*np.pi*p); ym = (y@w)/W; vm = (v@w)/W; dy = y-ym[:, None]; K = ((dy*w)@(v-vm))/((dy**2)@w); X[:, j] = np.where(K > 0, (((v-vm)-K[:, None]*dy)**2)@w, 1e6); K_[:, j] = K
    i, j = np.unravel_index(LG.argmax(), LG.shape); print(f'light alone: orbital frequency {F[i]:.6f}, fastest approach at phase {ph[j]:.3f}; velocities at exactly that clock: chi2 {X[i, j]:.1f}, K {K_[i, j]:.1f}')
    tot = X-LG; i, j = np.unravel_index(tot.argmin(), tot.shape); far = abs(F-F[i]) > .00006; q = np.unravel_index(np.where(far[:, None], tot, 1e9).argmin(), tot.shape)
    c, cov, x = rvfit(F[i], ph[j], v, e, T); pr = np.exp(-.5*(tot-tot[i, j])); pr /= pr.sum(); km = (pr*K_).sum(); ks = np.sqrt((pr*(K_-km)**2).sum()+cov[0, 0]); Pd = 1/F[i]
    print(f'light and velocities: orbital frequency {F[i]:.6f}, P {Pd:.6f} d = {24*Pd:.4f} h; next best clock worse by {tot[q]-tot[i, j]:.0f} in chi2 (at {F[q[0]]:.6f})'); print(f'  cost of this clock against the best clock of light alone: {LG.max()-LG[i, j]:.1f} in chi2; per light curve', {k: round(float(light_gain({k: P[k]}, i, ph).max()-light_gain({k: P[k]}, i, ph)[j]), 1) for k in P}); print(f'  K {c[0]:.1f} +- {ks:.1f} km/s, mean velocity {c[1]:.1f} +- {cov[1, 1]**.5:.1f}, velocity chi2 {x:.1f} for 7 points')
    f = fmass(Pd, c[0]); num.update(f_orb=round(F[i], 6), P_d=round(Pd, 6), P_h=round(24*Pd, 3), phase=round(ph[j], 4), K=[round(c[0], 1), round(ks, 1)], gamma=[round(c[1], 1), round(cov[1, 1]**.5, 1)], chi2_velocities=round(x, 1), next_clock_dchi2=round(tot[q]-tot[i, j]), mass_function=[round(f, 3), round(3*ks/c[0]*f, 3)])
    print(f'  mass function {f:.3f} +- {3*ks/c[0]*f:.3f} Msun'); num['m2min'] = {}
    for K in (190., 200., 210.): num['m2min'][f'K={K:.0f}'] = {str(m): round(m2min(fmass(Pd, K), m), 2) for m in (0., .15, .2, .25, .3)}; print(f'  K {K:.0f}: mass function {fmass(Pd, K):.3f}; smallest companion for a visible star of 0, .15, .20, .25, .30 Msun:', [float(x) for x in num['m2min'][f'K={K:.0f}'].values()])
    num['f_K190_K200_K210'] = [round(fmass(Pd, K), 3) for K in (190, 200, 210)]
    def best(F_, v=v, e=e, T=T):   # velocities alone: free phase, any frequency in F_
        o = []
        for f_ in F_: a = 2*np.pi*f_*(T-T0); M = np.c_[np.cos(a), np.sin(a), np.ones(len(T))]/e[:, None]; c = np.linalg.lstsq(M, v/e, rcond=None)[0]; o.append((((M@c-v/e)**2).sum(), f_, np.hypot(c[0], c[1])))
        return min(o)
    R = np.arange(-.00015, .000151, .0000005); b1, b2 = best(F[i]+R), best(2*(F[i]+R)); print(f'velocities alone, free phase, frequency free within the K2 range: full period chi2 {b1[0]:.1f}, half the period (5.87 h) chi2 {b2[0]:.1f} (K {b2[2]:.0f}), 3 degrees of freedom'); num['chi2_full_half'] = [round(b1[0], 1), round(b2[0], 1)]
    for nm, k in (('without the 2000 night', slice(4, 7)), ('without the first 2022 visit', [0, 1, 2, 3, 5, 6]), ('without the second 2022 visit', [0, 1, 2, 3, 4, 6]), ('without the 2024 visit', [0, 1, 2, 3, 4, 5])): c_, cv, x_ = rvfit(F[i], ph[j], v[k], e[k], T[k]); print(f'  {nm}: K {c_[0]:.0f} +- {cv[0, 0]**.5:.0f}'); num.setdefault('leave_one_out', {})[nm] = round(c_[0])
    k20 = slice(0, 4); c1_, cv1, _ = rvfit(F[i], ph[j], v[k20], e[k20], T[k20]); c2_, cv2, _ = rvfit(F[i], ph[j], v[4:], e[4:], T[4:]); print(f'2000 night alone: K {c1_[0]:.0f} +- {cv1[0, 0]**.5:.0f}, mean velocity {c1_[1]:.0f}; 2022-2024 alone: K {c2_[0]:.0f} +- {cv2[0, 0]**.5:.0f}, mean velocity {c2_[1]:.0f}'); num['K_2000_alone'], num['K_2022_2024_alone'] = [round(c1_[0]), round(cv1[0, 0]**.5)], [round(c2_[0]), round(cv2[0, 0]**.5)]
    df, de = v.max()-v.min(), np.hypot(e[v.argmax()], e[v.argmin()]); print(f'largest difference between two exposures {df:.0f} +- {de:.0f} km/s, so K is at least {df/2:.0f} +- {de/2:.0f} on any circular orbit'); num['largest_difference'] = [round(df), round(de)]
    so = np.array([[float(x) for x in r.values()] for r in csv.DictReader(open('soar_2018.csv'))])
    for nm, a_ in (('published SOAR velocities, 2018 (read from their figure)', 1), ('our reduction of the raw SOAR frames', 3)):
        c_, cv, x_ = rvfit(F[i], ph[j], so[:, a_], so[:, a_+1], so[:, 0]); f_ = fmass(Pd, c_[0]); print(f'{nm}, same period and phase: K {c_[0]:.0f} +- {cv[0, 0]**.5:.0f}, chi2 {x_:.1f} for 12 points; would need a companion of at least', [round(float(m2min(f_, m)), 2) for m in (.15, .2, .25)]); num['K_soar_'+('published' if a_ == 1 else 'own')] = [round(c_[0]), round(cv[0, 0]**.5)]
    print('published (Moesenlechner et al. 2022): K 138 at 2.8 per day, mass function', round(fmass(1/2.8, 138), 3), '; K 122 at 4.0214 per day,', round(fmass(1/4.0214, 122), 3), '; smallest companion for 0.2 Msun:', round(m2min(.0979, .2), 2), round(m2min(.0473, .2), 2)); num['published_m2min_0.2'] = [round(m2min(.0979, .2), 2), round(m2min(.0473, .2), 2)]
    num = json.loads(json.dumps(num, default=float)); json.dump(num, open('numbers.json', 'w'), indent=1)
