"""Light curve and temperature of J1740-1747 (Gaia DR4 4123319138591415808): every measured number on the page.
Reads the CSV files beside it, writes numbers.json. Needs numpy only; about a minute."""
import csv, json, os, numpy as np
H = os.path.dirname(os.path.abspath(__file__)) + '/'; TAU = 2*np.pi; rng = np.random.default_rng(1740); OUT = {}
KS = (1, 2, 3, 4)                                    # harmonics of the 4.45 h cycle


def design(t, cam, P, T0, ks=KS):
    x = TAU*(t-T0)/P; u = np.unique(cam)
    return np.column_stack([(cam == c)*1. for c in u]+[g(k*x) for k in ks for g in (np.cos, np.sin)]), len(u)


def fit(t, y, e, cam, P, T0, ks=KS):
    """cos/sin amplitudes of the harmonics (one zero point per camera), residuals"""
    A, n = design(t, cam, P, T0, ks); w = 1/e; x = np.linalg.lstsq(A*w[:, None], y*w, rcond=None)[0]; return x[n:], y-A@x


# ---------------------------------------------------------------- light curves
D = {}
for r in csv.DictReader(open(H+'light_curves.csv')): D.setdefault(r['survey'], []).append((float(r['bjd_tdb']), float(r['mag']), float(r['err']), r['camera']))
D = {k: (np.array([v[0] for v in q]), np.array([v[1] for v in q]), np.array([v[2] for v in q]), np.array([v[3] for v in q])) for k, q in D.items()}
z = np.loadtxt(H+'tess_s92.csv', delimiter=',', skiprows=1); D['TESS'] = (z[:, 0], z[:, 1], np.full(len(z), .047), np.full(len(z), '-'))
P, T0 = .1854003, 2457855.3133                       # start values, refined below


def clean(P, T0):
    out = {}
    for n, (t, y, e, c) in D.items():
        e = np.hypot(e, .002 if n == 'Gaia_G' else .005 if 'Gaia' in n else 0)
        k = np.isin(c, [u for u in np.unique(c) if (c == u).sum() >= 40]); t, y, e, c = t[k], y[k], e[k], c[k]
        for _ in range(4): x, r = fit(t, y, e, c, P, T0); s = 1.4826*np.median(abs(r-np.median(r))); k = abs(r) < 4*s; t, y, e, c = t[k], y[k], e[k], c[k]
        x, r = fit(t, y, e, c, P, T0); out[n] = (t, y, e*r.std()/np.sqrt(np.mean(e**2)), c)    # errors scaled to the real scatter
    return out


C = clean(P, T0); MAIN = ['Gaia_G', 'ASASSN_V', 'ASASSN_g', 'ZTF_g', 'ZTF_r', 'TESS']
print('points used:', {n: len(v[0]) for n, v in C.items()})


def nights(n, t): return np.floor(t-.5).astype(int) if n != 'TESS' else np.floor(t/P).astype(int)


# ---- clock: time of the main (half-cycle) wave in every survey and season, then a straight line
def seasons():
    rows = []
    for n in MAIN:
        t, y, e, c = C[n]; yr = 2000+(t-2451544.5)/365.25; bins = [(2014, 2017.5), (2017.5, 2021)] if n == 'Gaia_G' else [(a, a+1) for a in range(2012, 2027)]
        for a, b in bins:
            k = (yr >= a) & (yr < b)
            if k.sum() < 25: continue
            nt = nights(n, t[k]); un, ix = np.unique(nt, return_inverse=True); f = lambda j: (lambda x: np.arctan2(x[1], x[0])/TAU*P/2)(fit(t[k][j], y[k][j], e[k][j], c[k][j], P, T0, (2,))[0])
            if k.sum() < 40 and n != 'Gaia_G': continue
            groups = [np.flatnonzero(ix == i) for i in range(len(un))]; v = f(np.arange(k.sum()))
            bs = np.array([f(np.concatenate([groups[i] for i in rng.integers(0, len(un), len(un))])) for _ in range(100)]); bs = (bs-v+P/4) % (P/2)-P/4
            rows.append((np.average(t[k], weights=e[k]**-2), v, max(bs.std(), 20/86400), n, k.sum()))
    return rows


for it in range(2):
    R = seasons(); E = np.array([(r[0]-T0)/P for r in R]); v = np.array([r[1] for r in R]); s = np.array([r[2] for r in R]); A = np.column_stack([np.ones(len(E)), E])
    Cv = np.linalg.inv((A/s[:, None]).T@(A/s[:, None])); q = Cv@(A.T@(v/s**2)); chi = (((v-A@q)/s)**2).sum(); sc = max(1, np.sqrt(chi/(len(E)-2))); T0 += q[0]; P += q[1]; C = clean(P, T0)
eP, eT = np.sqrt(Cv[1, 1])*sc, np.sqrt(Cv[0, 0])*sc
A2 = np.column_stack([A, E**2]); c2 = np.linalg.inv((A2/s[:, None]).T@(A2/s[:, None])); q2 = c2@(A2.T@(v/s**2)); pdot, epdot = 2*q2[2]/P, 2*np.sqrt(c2[2, 2])*sc/P
print(f'seasons {len(E)}, chi2 {chi:.1f} | cycle {P:.9f} +- {eP:.9f} d = {P*24:.5f} h | dP/dt {pdot:.1e} +- {epdot:.1e}')
OUT['cycle_d'], OUT['cycle_err_d'], OUT['cycle_h'], OUT['first_year'], OUT['last_year'] = P, eP, P*24, float(min(2000+(D[n][0].min()-2451544.5)/365.25 for n in MAIN)), float(max(2000+(D[n][0].max()-2451544.5)/365.25 for n in MAIN))

# ---- unequal dips. With the zero of phase on the deeper dip, dip(0) - dip(half) = 2 (c1 + c3) in magnitudes
X = {}
for n in C:
    t, y, e, c = C[n]; x = fit(t, y, e, c, P, T0)[0]; nt = nights(n, t); un, ix = np.unique(nt, return_inverse=True); g = [np.flatnonzero(ix == i) for i in range(len(un))]; B = []
    for _ in range(200): j = np.concatenate([g[i] for i in rng.integers(0, len(un), len(un))]); B.append(fit(t[j], y[j], e[j], c[j], P, T0)[0])
    X[n] = (x*1000, np.array(B)*1000)
if X['Gaia_G'][0][0]+X['Gaia_G'][0][4] < 0: raise SystemExit('phase zero is on the shallower dip')
a0 = np.hypot(*X['Gaia_G'][0][2:4]); dif = {}
for n in C:
    x, B = X[n]; t, y, e, c = C[n]; k = a0/np.hypot(*x[2:4]); d = 2*(x[0]+x[4]); ed = (2*(B[:, 0]+B[:, 4])).std(); nt = nights(n, t); un, ix = np.unique(nt, return_inverse=True)
    sh = []                                          # control: nights moved at random by half a cycle; a true half-length period would not notice
    for _ in range(400): xx = fit(t+P/2*rng.integers(0, 2, len(un))[ix], y, e, c, P, T0)[0]*1000; sh.append(2*(xx[0]+xx[4]))
    f2, r2 = fit(t, y, e, c, P, T0, (2, 4)); f4, r4 = fit(t, y, e, c, P, T0); gain = .5*((r2/e)**2).sum()-.5*((r4/e)**2).sum()
    dif[n] = (d, ed, k, np.std(sh), np.mean(np.abs(sh) >= abs(d))); print(f'{n:9s} n {len(t):5d} main wave {np.hypot(*x[2:4]):5.1f} mmag | deeper minus shallower dip {d:+6.1f} +- {ed:4.1f} mmag | shuffled nights scatter {np.std(sh):4.1f}, as large in {dif[n][4]*100:.1f}% | gain of the doubled period in log-likelihood {gain:.1f}')
    OUT['dip_difference_mmag_'+n], OUT['dip_difference_err_'+n], OUT['loglike_gain_'+n] = d, ed, gain
def mean(names, col=lambda x: 2*(x[..., 0]+x[..., 4])):
    v = np.array([col(X[n][0])*dif[n][2] for n in names]); s = np.array([col(X[n][1]).std()*dif[n][2] for n in names]); w = s**-2; m = (w*v).sum()/w.sum(); return m, w.sum()**-.5, (w*(v-m)**2).sum(), len(names)-1
for nm, L in (('six light curves', MAIN), ('without Gaia', MAIN[1:])):
    m = mean(L); print(f'{nm}: dips differ by {m[0]:.1f} +- {m[1]:.1f} mmag (scaled to Gaia G), chi2 {m[2]:.1f} for {m[3]}'); OUT['dip_difference_'+nm.replace(' ', '_')] = m[:2]
harm = {}
for nm, i in (('cos1', 0), ('sin1', 1), ('cos2', 2), ('sin2', 3), ('cos3', 4), ('sin3', 5), ('cos4', 6), ('sin4', 7)): harm[nm] = mean(MAIN, lambda x: x[..., i]); print(f'   {nm} {harm[nm][0]:+.2f} +- {harm[nm][1]:.2f} mmag (chi2 {harm[nm][2]:.1f}/5)')
OUT['harmonics_mmag'] = {k: v[:2] for k, v in harm.items()}
xg = np.linspace(0, 1, 4000); G = sum(X['Gaia_G'][0][2*i]*np.cos(TAU*k*xg)+X['Gaia_G'][0][2*i+1]*np.sin(TAU*k*xg) for i, k in enumerate(KS)); OUT['full_range_G_mmag'] = float(np.ptp(G)); print(f'full range in Gaia G {np.ptp(G):.0f} mmag')
print('time slices (all six light curves):'); OUT['slices'] = []
for lo, hi in ((2014, 2017.4), (2017.4, 2019.6), (2019.6, 2021.8), (2021.8, 2024), (2024, 2027)):
    V, W = [], []
    for n in MAIN:
        t, y, e, c = C[n]; yr = 2000+(t-2451544.5)/365.25; k = (yr >= lo) & (yr < hi); k &= np.isin(c, [u for u in np.unique(c) if (c[k] == u).sum() >= 15])
        if k.sum() < 25: continue
        x = fit(t[k], y[k], e[k], c[k], P, T0)[0]*1000; r = 2*(x[0]+x[4])*dif[n][2]; s = dif[n][1]*dif[n][2]*np.sqrt(len(t)/k.sum()); V.append(r); W.append(s**-2)
    V, W = np.array(V), np.array(W); m = (V*W).sum()/W.sum(); print(f'   {lo}-{hi}: {m:+.1f} +- {W.sum()**-.5:.1f} mmag from {len(V)} light curves'); OUT['slices'].append((lo, hi, m, W.sum()**-.5))

# ---- colour of the wave, against ordinary short-period pulsators (ASAS-SN class HADS, 0.07-0.12 d) in the same Gaia data
amp = lambda x: np.hypot(x[..., 2], x[..., 3])
for a, b in (('Gaia_BP', 'Gaia_RP'), ('ZTF_g', 'ZTF_r')):
    r = amp(X[a][0])/amp(X[b][0]); er = r*np.hypot(amp(X[a][1]).std()/amp(X[a][0]), amp(X[b][1]).std()/amp(X[b][0])); print(f'amplitude ratio {a}/{b} = {r:.2f} +- {er:.2f}'); OUT[f'ratio_{a}_{b}'] = (r, er)
per = {int(r['star']): float(r['asassn_period_d']) for r in csv.DictReader(open(H+'pulsators.csv'))}; Q = np.genfromtxt(H+'pulsators_gaia.csv', delimiter=',', skip_header=1); ratio, odd = [], []
def h2(t, m, e, f):
    e = np.hypot(e, .002)
    for _ in range(3): x, r = fit(t, m, e, np.zeros(len(t)), 1/f, 0, (1, 2, 3)); s = 1.4826*np.median(abs(r-np.median(r))); k = abs(r) < 5*max(s, 1e-3); t, m, e = t[k], m[k], e[k]
    x, r = fit(t, m, e, np.zeros(len(t)), 1/f, 0, (1, 2, 3)); return np.hypot(x[0], x[1]), t, r, e
per[-1] = P/2; own = {}                             # the star itself goes through the same lines as number -1
for i, b in enumerate(('G', 'BP', 'RP')):
    for t, m, e, _ in zip(*D['Gaia_'+b]): own.setdefault(round(t, 5), [-1, t-2450000]+[np.nan]*6)[2+2*i:4+2*i] = m, e
Q = np.vstack([Q, list(own.values())])
for i, p in per.items():
    q = Q[Q[:, 0] == i]; t = q[:, 1]; T = np.ptp(t); g = np.isfinite(q[:, 2]); cost = lambda f: (lambda r: np.log(((r[1]/np.hypot(q[g, 3], .002))**2).sum()))(fit(t[g], q[g, 2], np.hypot(q[g, 3], .002), np.zeros(g.sum()), 1/f, 0, (1, 2, 3)))
    fs = 1/p*(1+np.arange(-3e-4, 3e-4, .12*p/T)); f = fs[np.argmin([cost(a) for a in fs])]; fs = f+np.arange(-.15, .15, .01)/T; f = fs[np.argmin([cost(a) for a in fs])]; A_ = []
    for j in (4, 6): k = np.isfinite(q[:, j]); A_.append(h2(t[k], q[k, j], q[k, j+1], f)[0])
    a, tt, r, e = h2(t[g], q[g, 2], q[g, 3], f); one = lambda u: np.hypot(*fit(tt, r, np.hypot(e, r.std()), np.zeros(len(tt)), 1/u, 0, (1,))[0])
    sham = np.array([one(f*u) for u in rng.uniform(.3, 1.7, 80) if min(abs(u-.5), abs(u-1), abs(u-1.5)) > .02]); ratio.append(A_[0]/A_[1]); odd.append(one(f/2)/np.sqrt((sham**2).mean()/2))
mine = ratio.pop(), odd.pop(); per.pop(-1); ratio, odd = np.array(ratio), np.array(odd); print(f'J1740-1747 through the pulsator code: BP/RP {mine[0]:.2f}, term at twice the period {mine[1]:.1f} sigma'); OUT['same_code_ratio'], OUT['same_code_odd'] = mine; print(f'{len(ratio)} pulsators: BP/RP median {np.median(ratio):.2f}, 5-95% {np.percentile(ratio, 5):.2f}-{np.percentile(ratio, 95):.2f}, range {ratio.min():.2f}-{ratio.max():.2f}; largest term at twice the period {odd.max():.1f} sigma')
OUT.update(pulsators_n=len(ratio), pulsators_ratio_median=float(np.median(ratio)), pulsators_ratio_5_95=[float(v) for v in np.percentile(ratio, [5, 95])], pulsators_ratio_range=[float(ratio.min()), float(ratio.max())], pulsators_odd_max=float(odd.max()))

# ---------------------------------------------------------------- temperature from Gaia's low-resolution spectrum
S = list(csv.reader(open(H+'spectra.csv'))); w = np.array([float(x[1:]) for x in S[0][4:]]); S = S[1:]; F = np.array([[float(v) for v in r[4:]] for r in S]); kind = np.array([r[1] for r in S]); Te = np.array([float(r[2] or 'nan') for r in S])
def hbeta(f): m = abs(w-486) <= 14; k = (abs(w-486) >= 22) & (abs(w-486) <= 36); p = np.polyfit(w[k], f[k], 1); return np.trapezoid(1-f[m]/np.polyval(p, w[m]), w[m])
def jump(f):
    """Balmer jump in mag: 350-365 nm against the line through 418-540 nm (free of lines); dust hardly changes it"""
    k = (w >= 418) & (w <= 426) | (w >= 448) & (w <= 472) | (w >= 505) & (w <= 540); p = np.polyfit(np.log(w[k]), -2.5*np.log10(f[k]), 1); q = (w >= 350) & (w <= 365); return (-2.5*np.log10(f[q])-np.polyval(p, np.log(w[q]))).mean()
hb, bj = np.array([hbeta(f) for f in F]), np.array([jump(f) for f in F]); me = kind == 'J1740-1747'; pu = kind == 'delta Scuti'; bs = kind == 'B star'; sd = kind == 'hot subdwarf'
print(f'J1740: Balmer jump {bj[me][0]:.2f} mag, H-beta {hb[me][0]:.2f} nm | {pu.sum()} pulsators: jump {bj[pu].min():.2f}-{bj[pu].max():.2f} | {bs.sum()} B stars {Te[bs].min():.0f}-{Te[bs].max():.0f} K, {sd.sum()} hot subdwarfs {Te[sd].min():.0f}-{Te[sd].max():.0f} K')
near = (bs | sd) & (abs(bj-bj[me][0]) < .06); print(f'hot stars with the same jump (+-0.06): {near.sum()}, published {Te[near].min():.0f}-{Te[near].max():.0f} K')
for nm, k in (('B stars', bs), ('B stars and hot subdwarfs', (bs | sd) & (hb > 1))):
    p = np.polyfit(bj[k], np.log(Te[k]), 1 if nm == 'B stars' else 2); T = np.exp(np.polyval(p, bj[me][0])); r = np.log(Te[k])-np.polyval(p, bj[k]); print(f'temperature from {nm}: {T:.0f} K, scatter {100*r.std():.0f}%'); OUT['teff_'+nm.replace(' ', '_')] = (float(T), float(r.std()*T))
OUT.update(jump=float(bj[me][0]), hbeta=float(hb[me][0]), jump_pulsators=[float(bj[pu].min()), float(bj[pu].max())], same_jump_teff=[float(Te[near].min()), float(Te[near].max())], n_b=int(bs.sum()), n_sd=int(sd.sum()), n_pulsator_spectra=int(pu.sum()))
lo = pu & (abs(bj-bj[me][0]) < .1); print(f'pulsators within 0.1 mag of that jump: {lo.sum()}, their H-beta {hb[lo].round(2)}')
OUT['T0'] = T0; by = {r[0]: i for i, r in enumerate(S)}; ids = {int(r['star']): r['gaia_dr4'] for r in csv.DictReader(open(H+'pulsators.csv'))}
with open(H+'control_stars.csv', 'w') as f:
    f.write('gaia,kind,published_teff,balmer_jump_mag,hbeta_nm,bp_rp_amplitude_ratio,term_at_twice_period_sigma\n')
    for i, (g, r, o) in enumerate(zip([ids[j] for j in per], ratio, odd)): f.write(f"{g},delta Scuti,,{f'{bj[by[g]]:.3f},{hb[by[g]]:.2f}' if g in by else ','},{r:.3f},{o:.2f}\n")
    for i in np.flatnonzero(bs | sd): f.write(f'{S[i][0]},{kind[i]},{Te[i]:.0f},{bj[i]:.3f},{hb[i]:.2f},,\n')
json.dump(OUT, open(H+'numbers.json', 'w'), indent=1, default=lambda v: [float(u) for u in v] if hasattr(v, '__len__') else float(v)); print('wrote numbers.json')
