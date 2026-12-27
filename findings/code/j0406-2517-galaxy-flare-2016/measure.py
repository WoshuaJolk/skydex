"""Rebuilds the numbers quoted for the 2016 flare in the galaxy J040608.41-251748.7 from the small tables in this folder. Needs numpy only.
Gaia fluxes are electrons per second in Gaia's small window; 'added light' means a visit minus the quiet level before the flare. Takes about a minute."""
import csv, json
import numpy as np
fl = lambda x: float(x) if x not in ('', 'nan', 'NaN') else np.nan
def table(f): R = list(csv.DictReader(open(f))); return {k: (np.array([fl(r[k]) for r in R]) if k not in TEXT else np.array([r[k] for r in R])) for k in R[0]}
TEXT = ('object', 'date', 'band', 'exposure', 'survey')
VEGA, AB = {'g': 25.6273, 'bp': 25.3373, 'rp': 24.7747}, {'g': 25.7189, 'bp': 25.3230, 'rp': 25.1277}      # Gaia DR4 zero points
day = lambda m: str(np.datetime64('1858-11-17') + np.timedelta64(int(m), 'D')); N = {}

# --- light through a passband, dimmed by the dust of our Galaxy
P = np.genfromtxt('gaia_passbands.csv', delimiter=',', names=True); lam = P['nm']; h, c, kB = 6.62607e-34, 2.99792458e8, 1.380649e-23
def ext(l, ebv):                                                 # Cardelli, Clayton & Mathis 1989, R_V = 3.1
    x = 1000 / l; y = x - 1.82
    a = 1 + .17699*y - .50447*y**2 - .02427*y**3 + .72085*y**4 + .01979*y**5 - .77530*y**6 + .32999*y**7
    b = 1.41338*y + 2.28305*y**2 + 1.07233*y**3 - 5.38434*y**4 - .62251*y**5 + 5.30260*y**6 - 2.09002*y**7
    return 3.1 * ebv * (np.where(x < 1.1, .574*x**1.61, a) + np.where(x < 1.1, -.527*x**1.61, b) / 3.1)
def planck(l, T): nu = c / (l * 1e-9); return 2*h*nu**3/c**2 / np.expm1(h*nu/kB/T) * 1e3                         # erg/s/cm2/Hz/sr
def fnu(spec, band, ebv): w = P[band] / lam; return (spec * 10**(-.4*ext(lam, ebv)) * w).sum() / w.sum()
TT, NAMES = np.geomspace(3000, 150000, 401), (('g', 'G'), ('bp', 'BP'), ('rp', 'RP')); AL = np.linspace(-6, 3, 361)
def grids(ebv): return np.array([[fnu(planck(lam, T), n, ebv) for T in TT] for _, n in NAMES]), np.array([[fnu((lam/600)**-a, n, ebv) for a in AL] for _, n in NAMES])
def scan(y, e, M, x):                                            # best value and the range within chi2 + 1; amplitude free
    s = (M * (y/e**2)[:, None]).sum(0) / (M**2 / e[:, None]**2).sum(0); q = (((y[:, None] - s*M) / e[:, None])**2).sum(0); j = q.argmin(); ok = q < q[j] + 1
    return x[j], x[ok].min(), x[ok].max(), q[j]
def visits(D, gap=3):
    v = np.concatenate([[0], np.cumsum(np.diff(D['mjd']) > gap)]); out = []
    for k in (v == i for i in np.unique(v)):
        r = {'mjd': D['mjd'][k].mean(), 'n': int(k.sum())}
        for b in ('g', 'bp', 'rp'):
            f, e = D[b+'_flux'][k], D[b+'_err'][k]; ok = np.isfinite(f)
            if ok.sum() > 2: ok &= np.abs(f - np.nanmedian(f)) < .3 * np.nanmedian(f) + 3 * np.nanmedian(e)     # drops wild readings
            r[b] = np.median(f[ok]) if ok.any() else np.nan; r['e'+b] = np.nanmedian(e[ok]) / ok.sum()**.5 if ok.any() else np.nan
        out.append(r)
    return out
def colour(v, Q, S, ebv, G=None):                                # black body and power law through the added light in G, BP, RP
    G = G or grids(ebv); w = {b: (v[b]-Q[b], np.hypot(np.hypot(v['e'+b], S[b]), .03*(v[b]-Q[b]))) for b in ('bp', 'rp')}
    br = VEGA['bp'] - VEGA['rp'] - 2.5*np.log10(w['bp'][0]/w['rp'][0]), 1.0857*np.hypot(w['bp'][1]/w['bp'][0], w['rp'][1]/w['rp'][0])         # colour of the added light, BP - RP
    y = np.array([(v[b] - Q[b]) * 10**(-.4*AB[b]) * 3.631e-20 for b, _ in NAMES]); e = np.array([np.hypot(np.hypot(v['e'+b], S[b]), .03*(v[b]-Q[b])) * 10**(-.4*AB[b]) * 3.631e-20 for b, _ in NAMES])
    T, a = scan(y, e, G[0], TT), scan(y, e, G[1], AL); return dict(BP_RP=round(br[0], 2), BP_RP_err=round(br[1], 2), T=int(round(T[0], -2)), T_low=int(round(T[1], -2)), T_high=int(round(T[2], -2)), slope=round(a[0], 2), slope_low=round(a[1], 2), slope_high=round(a[2], 2), chi2=round(T[3], 1))

# 1. light curve
D = table('gaia_epochs.csv'); EBV = .039; t = D['mjd']; quiet = t < 57500
Q = {b: np.nanmedian(D[b+'_flux'][quiet]) for b in ('g', 'bp', 'rp')}; S = {b: 1.4826*np.nanmedian(abs(D[b+'_flux'][quiet] - Q[b])) for b in Q}; S = {b: S[b]*np.hypot(1/np.isfinite(D[b+'_flux'][quiet]).sum()**.5, .5) for b in S}
V = visits(D); T, G = np.array([v['mjd'] for v in V]), np.array([v['g'] for v in V]); mag = lambda f: VEGA['g'] - 2.5*np.log10(f); i = G.argmax(); a = G - Q['g']
N['clean_passes'] = len(t); N['quiet'] = dict(G=round(mag(Q['g']), 2), passes=int(quiet.sum()), dates=int((T < 57500).sum()), first=day(T[0]), last=day(T[T < 57500][-1]), highest_visit_G=round(mag(G[T < 57500].max()), 2))
N['flare'] = dict(first_bright=day(T[T > 57500][0]), first_G=round(mag(G[T > 57500][0]), 2), brightest=day(T[i]), brightest_G=round(mag(G[i]), 2), next_visit=day(T[i+1]), added_light_G=round(mag(a[i]), 2), rise_factor=round(G[i]/Q['g'], 1))
j = np.where((T > T[i]) & (a < a[i]/2))[0][0]; x = np.log(a[j-1:j+1]); N['flare']['days_to_half'] = round(T[j-1] + (x[0]-np.log(a[i]/2))/(x[0]-x[1])*(T[j]-T[j-1]) - T[i])
N['flare']['share_of_peak_left'] = {day(T[k]): round(a[k]/a[i], 3) for k in range(i, len(T))}; late = [k for k in range(i, len(T)) if all(mag(G[k:]) > mag(Q['g']) - .1)]; N['flare']['within_0.1_mag_of_quiet_after_days'] = round(T[late[0]] - T[i])

# 2. colour of the added light on the first six dates: black body (as seen from Earth) and power law f_nu ~ nu^slope
GR = grids(EBV); N['colour'] = {day(v['mjd']): colour(v, Q, S, EBV, GR) for v in V if 57530 < v['mjd'] < 57720}

# 3. the same code on published events (rest-frame temperatures); 'quiet' visits are subtracted where Gaia has them
C = table('comparison_epochs.csv'); N['comparison'] = {}
for n, z, ebv, pk in (('SN 2016eay', .1018, .013, 57532), ('SN 2017egm', .0307, .011, 57926), ('AT 2018fyk', .059, .011, 58370), ('AT 2019azh', .0222, .04, 58566), ('Gaia16aax', .25, .02, 57434)):
    k = C['object'] == n; d = {q: C[q][k] for q in C if q != 'object'}; before = d['mjd'] < pk - (400 if n == 'Gaia16aax' else 60); has = before.sum() > 3; q0 = {b: np.nanmedian(d[b+'_flux'][before]) if has else 0. for b in Q}; s0 = {b: .5*1.4826*np.nanmedian(abs(d[b+'_flux'][before] - q0[b])) if has else 0. for b in Q}; g = grids(ebv); r = {}
    for v in visits(d):
        if -40 < v['mjd'] - pk < 300 and np.isfinite(v['bp'] + v['rp']) and v['g'] > 1.5*q0['g'] and v['bp'] > q0['bp'] and v['rp'] > q0['rp']: w = colour(v, q0, s0, ebv, g)
        else: continue
        r[str(round((v['mjd']-pk)/(1+z)))] = dict(BP_RP=w['BP_RP'], err=w['BP_RP_err'], T_rest=int(round(w['T']*(1+z), -2)), chi2=w['chi2'])
    N['comparison'][n] = r

# 4. Gaia's low-resolution spectra of the added light: black body, then a search for broad lines (10,000 km/s) on a smooth continuum
F = table('flare_spectra.csv'); N['spectra'] = {}; dates = sorted(set(F['date']))
for d in dates: k = F['date'] == d; l, y, e = F['nm'][k], F['flux'][k], F['err'][k]; M = np.array([planck(l, x)/planck(np.array([500.]), x)*(500/l)**2 for x in TT]).T; r = scan(y, e, M, TT); N['spectra'][d] = dict(T=int(round(r[0], -2)), chi2_per_dof=round(r[3]/(len(l)-2), 2))
width = lambda x: np.interp(x, [350, 650], [5, 24]) if x < 650 else np.interp(x, [640, 1000], [7, 15])             # resolution of BP and RP in nm
def line(l0, lo, hi, plant=0.):                                  # weighted mean equivalent width of the six dates, observed, in nm
    W = []
    for d in dates:
        k = (F['date'] == d) & (F['nm'] > lo) & (F['nm'] < hi); w, y, e = F['nm'][k], F['flux'][k], F['err'][k]; sg = np.hypot(width(l0), l0*1e4/2.998e5)/2.355; g = np.exp(-(w-l0)**2/2/sg**2)/sg/2.5066; u = (w - w.mean())/100
        b0 = np.polyval(np.polyfit(u, y, 2, w=1/e), u); y = y + plant*g*b0; A = np.c_[np.ones(len(w)), u, u**2, g*b0] / e[:, None]; K = np.linalg.inv(A.T@A); W.append(((K @ (A.T @ (y/e)))[3], K[3, 3]**.5))
    W = np.array(W); q = W[:, 1]**-2; return (W[:, 0]*q).sum()/q.sum(), q.sum()**-.5
N['lines_rest_width_A'] = {}
for z in (.09, .10, .11, .12, .13, .14): N['lines_rest_width_A'][z] = {n: [round(10*x/(1+z), 1) for x in line(l0*(1+z), lo, hi)] for n, l0, lo, hi in (('H-alpha', 656.3, 660, 930), ('H-beta', 486.1, 400, 635), ('He II', 468.6, 400, 635))}
N['planted_50A_H-alpha_comes_back_as'] = round(10*(line(656.3*1.11, 660, 930, 5.55)[0])/1.11 - N['lines_rest_width_A'][.11]['H-alpha'][0], 1)
s = [(l0, *line(l0, 660, 930)) for l0 in np.arange(690, 900, 5.)]; s = max(s, key=lambda x: x[1]/x[2]); N['strongest_bump_690_to_900nm'] = dict(nm=s[0], width_A=round(10*s[1], 1), sigma=round(s[1]/s[2], 1))

# 5. place: along-scan position of a pass = galaxy centre + (flare's share of the light) x offset
A_ = table('gaia_positions.csv'); near = np.array([abs(T - x).min() < 1 for x in A_['mjd']]); A_ = {k: v[near] for k, v in A_.items()}; ta, y, e, an, cf = A_['mjd'], A_['along_scan_mas'], np.hypot(A_['err_mas'], .3), np.radians(A_['scan_angle_deg']), A_['colour_factor']
share = np.clip(1 - Q['g']/np.array([G[abs(T - x).argmin()] for x in ta]), 0, 1); B0 = np.c_[np.sin(an), np.cos(an), share*np.sin(an), share*np.cos(an)]
def fit(B, y, e, f):
    ex = np.zeros(len(y)); hu = np.ones(len(y))
    for _ in range(25):
        w = 1/((e**2 + ex)*hu**2); K = np.linalg.inv((B*w[:, None]).T @ B); p = K @ ((B*w[:, None]).T @ y); r = y - B@p
        for g in (f <= .5, f > .5):
            if g.sum() > 3: ex[g] = max(0, (1.4826*np.median(abs(r[g])))**2 - np.median(e[g]**2))              # extra scatter, bright and faint passes apart
        hu = np.maximum(1, abs(r)/np.sqrt(e**2 + ex)/2.5)
    return p, np.diag(K)**.5
N['place'] = dict(passes=len(ta), flare_over_half=int((share > .5).sum()), before_or_after=int((share < .1).sum())); grp = np.concatenate([[0], np.cumsum(np.diff(ta) > 10)]); rng = np.random.default_rng(1)
for n, B in (('plain', B0), ('with colour term', np.c_[B0, np.ones(len(ta)), share*cf])):
    p, s = fit(B, y, e, share); q = []
    for _ in range(500):                                         # whole dates drawn again, so that errors shared by a date count
        k = np.concatenate([np.flatnonzero(grp == g) for g in rng.choice(np.unique(grp), grp.max()+1)])
        if (share[k] > .5).sum() > 7:
            try: q.append(np.hypot(*fit(B[k], y[k], e[k], share[k])[0][2:4]))
            except np.linalg.LinAlgError: pass
    N['place'][n] = dict(east_mas=[round(p[2], 2), round(s[2], 2)], north_mas=[round(p[3], 2), round(s[3], 2)], total_mas=round(np.hypot(p[2], p[3]), 2), below_95pc_mas=round(np.percentile(q, 95), 1))
k = share < .1; p, _ = fit(B0, y + share*(5*np.sin(an) - 5*np.cos(an)), e, share); p0, _ = fit(B0, y, e, share); N['place']['planted_5_-5_mas_comes_back_as'] = [round(x, 2) for x in (p - p0)[2:4]]

# 6. DECam: change against the quiet level of 2013 to 2016, with neighbouring objects as reference; colour temperature in November 2017
E = table('decam.csv'); N['decam'] = [[day(E['mjd'][k]), str(E['band'][k]), round(E['change_mag'][k], 3), round(max(E['field_galaxy_scatter'][k], .015), 3)] for k in range(len(E['mjd'])) if E['mjd'][k] > 57500]
WL = {'g': 481., 'r': 644., 'i': 784., 'z': 926., 'Y': 1008.}; k = (E['mjd'] > 58074) & (E['mjd'] < 58075); l = np.array([WL[b] for b in E['band'][k]]); f0 = 3631e6*10**(-.4*E['quiet_mag'][k]); y6 = f0*(10**(-.4*E['change_mag'][k]) - 1)*10**(.4*ext(l, EBV)); e6 = f0*.921*np.maximum(E['field_galaxy_scatter'][k], .015); r = scan(y6, e6, np.array([planck(l, x) for x in TT]).T, TT); N['decam_2017-11-17_T'] = [int(round(x, -2)) for x in r[:3]]

# 7. brightness and power for the photometric redshifts (H0 = 70, Omega_m = 0.3)
def dl(z): x = np.linspace(0, z, 2001); y = 1/np.sqrt(.3*(1+x)**3 + .7); return (1+z)*2.99792458e5/70*((y[1:]+y[:-1])/2).sum()*(x[1]-x[0])*3.0857e24
m = AB['g'] - 2.5*np.log10(a[i]); AG = float(ext(np.array([600.]), EBV)[0]); N['power'] = {}
for z in (.09, .115, .14):
    q = dl(z); r = dict(M_AB=round(m - AG - 5*np.log10(q/3.0857e19) + 2.5*np.log10(1+z), 2), pc_per_mas=round(q/(1+z)**2/3.0857e18/206264806.2, 2))
    for To in (18000, 23000, 30000): r[f'L_erg_s_if_{To}K_from_Earth'] = float(f"{4*np.pi*q**2*10**(-.4*m)*3.631e-20/fnu(planck(lam, To), 'G', EBV)*5.6704e-5*To**4/np.pi:.2e}")
    N['power'][z] = r

# 8. other surveys, other years
H = table('history.csv'); N['history'] = {}; N['flare_G_uJy_at_brightest_visit'] = round(3631e6*10**(-.4*m))
for s, b in (('Pan-STARRS', 'g'), ('Pan-STARRS', 'r'), ('ZTF', 'g'), ('ZTF', 'r'), ('WISE', 'W1'), ('WISE', 'W2')): k = (H['survey'] == s) & (H['band'] == b); f = H['flux_uJy'][k]; N['history'][f'{s} {b}'] = dict(points=int(k.sum()), first=day(H['mjd'][k].min()), last=day(H['mjd'][k].max()), median_uJy=round(np.median(f), 1), highest_above_median=round(f.max()-np.median(f), 1))
k = (H['survey'] == 'WISE') & (H['band'] == 'W1'); f = H['flux_uJy'][k]; w = H['mjd'][k] < 57540; N['W1_after_minus_before_percent'] = [round(100*(f[~w].mean()/f[w].mean()-1), 1), round(100*np.hypot(f[w].std(ddof=1)/w.sum()**.5, f[~w].std(ddof=1)/(~w).sum()**.5)/f[w].mean(), 1)]
W = lambda b, m: np.median(H['flux_uJy'][(H['survey'] == 'WISE') & (H['band'] == b)]) / m; N['W1_minus_W2_Vega'] = round(-2.5*np.log10(W('W1', 309.54)/W('W2', 171.787)), 2)
N['skymapper_2016-10-22'] = {}
for b in 'riz': k = (H['survey'] == 'SkyMapper') & (H['band'] == b); n = k & (abs(H['mjd'] - 57683.63) < .1); o = k & ~n; q = H['flux_uJy'][o]; N['skymapper_2016-10-22'][b] = dict(flux=float(H['flux_uJy'][n][0]), err=float(H['err_uJy'][n][0]), other_dates=round(float(np.average(q, weights=H['err_uJy'][o]**-2.)), 1), scatter=round(float(np.std(q, ddof=1)), 1))
json.dump(N, open('numbers.json', 'w'), indent=1, default=float); print(json.dumps(N, indent=1, default=float))
