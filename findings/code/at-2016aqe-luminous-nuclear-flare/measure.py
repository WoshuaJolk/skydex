"""Rebuilds the numbers quoted for AT 2016aqe from the small tables in this folder. Needs numpy only.
Gaia fluxes are electrons per second in Gaia's small window; 'added light' means visit minus quiet level."""
import csv, json
import numpy as np
fl = lambda x: float(x) if x not in ('', 'nan', 'NaN') else np.nan
R = list(csv.DictReader(open('gaia_epochs.csv')))
D = {k: np.array([fl(r[k]) for r in R]) for k in R[0] if k != 'transit_id'}
t = D['g_obs_time'] + 55197.0                                   # days since 2010-01-01 -> MJD (barycentric)
VEGA, AB = {'g': 25.6273, 'bp': 25.3373, 'rp': 24.7747}, {'g': 25.7189, 'bp': 25.3230, 'rp': 25.1277}   # DR4 zero points
N = {}

# 1. light curve: one line per visit (Gaia passes within 3 days)
visit = np.concatenate([[0], np.cumsum(np.diff(t) > 3)])
quiet = t < 57360                                              # 21 passes, 2014-12-25 to 2015-11-26
Q = {b: np.nanmedian(D[b + '_flux'][quiet]) for b in ('g', 'bp', 'rp')}
N['quiet_G_flux'] = Q['g']; N['quiet_G_mag'] = VEGA['g'] - 2.5 * np.log10(Q['g'])
N['quiet_G_mag_range'] = [float(np.nanpercentile(VEGA['g'] - 2.5 * np.log10(D['g_flux'][quiet]), p)) for p in (5, 95)]
V = []
for v in np.unique(visit[~quiet]):
    k = visit == v; row = {'mjd': t[k].mean(), 'n': int(k.sum())}
    for b in ('g', 'bp', 'rp'):
        f, e = D[b + '_flux'][k], D[b + '_flux_error'][k]; ok = np.isfinite(f)
        if b != 'g' and ok.any(): ok &= np.abs(f - np.nanmedian(f)) < 5 * np.nanmedian(e)          # drops 3 wild BP/RP readings
        row[b] = np.median(f[ok]) if ok.any() else np.nan
        row['e' + b] = np.hypot(np.median(e[ok]) / ok.sum() ** .5, .01 * row[b]) if ok.any() else np.nan
    V.append(row)
T, G = np.array([v['mjd'] for v in V]), np.array([v['g'] for v in V])
i = G.argmax(); N['brightest_visit_mjd'] = T[i]; N['brightest_visit_G'] = VEGA['g'] - 2.5 * np.log10(G[i])
N['added_flux'] = {f'{a:.1f}': round(b - Q['g'], 1) for a, b in zip(T, G)}
N['added_light_G_vega'] = VEGA['g'] - 2.5 * np.log10(G[i] - Q['g'])
def half(q):
    a = G - q; j = np.where((T > T[i]) & (a < a[i] / 2))[0][0]; x = np.log(a[j - 1:j + 1]); return T[j - 1] + (x[0] - np.log(a[i] / 2)) / (x[0] - x[1]) * (T[j] - T[j - 1]) - T[i]
N['days_to_half'] = [half(Q['g']), half(37.), half(70.)]; N['rise_factor_in_window'] = G[i] / Q['g']
N['gap_days_after_brightest'] = T[i + 1] - T[i]

# 2. colour temperature of the added light: black body, dimmed by Galactic dust, through the Gaia passbands
P = np.genfromtxt('gaia_passbands.csv', delimiter=',', names=True); lam = P['nm']
h, c, kB, EBV = 6.62607e-34, 2.99792458e8, 1.380649e-23, 0.049
def ext(l, ebv=EBV):                                           # Cardelli, Clayton & Mathis 1989, R_V = 3.1
    x = 1000 / l; y = x - 1.82
    a = 1 + .17699*y - .50447*y**2 - .02427*y**3 + .72085*y**4 + .01979*y**5 - .77530*y**6 + .32999*y**7
    b = 1.41338*y + 2.28305*y**2 + 1.07233*y**3 - 5.38434*y**4 - .62251*y**5 + 5.30260*y**6 - 2.09002*y**7
    a, b = np.where(x < 1.1, .574*x**1.61, a), np.where(x < 1.1, -.527*x**1.61, b)
    return 3.1 * ebv * (a + b / 3.1)
def planck(T_): nu = c / (lam * 1e-9); return 2*h*nu**3/c**2 / np.expm1(h*nu/kB/T_) * 1e3                # erg/s/cm2/Hz/sr
def fnu(T_, band): w = P[band] / lam; return (planck(T_) * 10**(-.4*ext(lam)) * w).sum() / w.sum()
TT = np.geomspace(5000, 100000, 301); M = {b: np.array([fnu(x, n) for x in TT]) for b, n in (('g', 'G'), ('bp', 'BP'), ('rp', 'RP'))}
sq = {b: 1.4826 * np.nanmedian(np.abs(D[b + '_flux'][quiet] - Q[b])) for b in Q}                         # scatter of the quiet level
N['colour'] = {}
for v in V:
    if not np.isfinite(v['bp']) or not np.isfinite(v['rp']) or v['g'] - Q['g'] < 100: continue
    y = np.array([(v[b] - Q[b]) * 10**(-.4*AB[b]) * 3.631e-20 for b in ('g', 'bp', 'rp')]); e = np.array([np.hypot(v['e'+b], sq[b]/2) * 10**(-.4*AB[b]) * 3.631e-20 for b in ('g', 'bp', 'rp')]); e[0] = np.hypot(e[0], .03*y[0])
    A = np.array([M['g'], M['bp'], M['rp']]); s = (A * (y/e**2)[:, None]).sum(0) / (A**2 / e[:, None]**2).sum(0); chi = (((y[:, None] - s*A) / e[:, None])**2).sum(0); j = chi.argmin(); ok = chi < chi[j] + 1
    br = (VEGA['bp'] - 2.5*np.log10(max(v['bp']-Q['bp'], 1))) - (VEGA['rp'] - 2.5*np.log10(max(v['rp']-Q['rp'], 1)))
    N['colour'][f"{v['mjd']:.0f}"] = dict(BP_RP=round(br, 2), T_obs=round(TT[j]), T_low=round(TT[ok].min()), T_high=round(TT[ok].max()), chi2=round(chi[j], 1))

# 3. brightness and power at the galaxy's photometric redshift (H0 = 70, Omega_m = 0.3)
def dl(z): x = np.linspace(0, z, 2001); y = 1/np.sqrt(.3*(1+x)**3 + .7); return (1+z) * 2.99792458e5/70 * ((y[1:]+y[:-1])/2).sum() * (x[1]-x[0]) * 3.0857e24   # cm
m = AB['g'] - 2.5*np.log10(G[i] - Q['g']); N['added_light_G_AB'] = m
AG = float(ext(np.array([600.]))[0])
N['by_redshift'] = {}
for z in (.340, .367, .395, .420):
    DL = dl(z); r = dict(M_AB=round(m - AG - 5*np.log10(DL/3.0857e19) + 2.5*np.log10(1+z), 2), rest_nm=round(600/(1+z)), pc_per_mas=round(DL/(1+z)**2/3.0857e18/206264806.2, 2))
    for Tr in (22000, 36000):
        om = 10**(-.4*m) * 3.631e-20 / fnu(Tr/(1+z), 'G'); r[f'L_{Tr}'] = float(f"{4*np.pi*DL**2 * om * 5.6704e-5*(Tr/(1+z))**4/np.pi:.2e}")
    N['by_redshift'][z] = r

# the same yardstick for ASASSN-15lh (z = 0.2326, E(B-V) 0.03): quiet = before 2015-05, brightest = Gaia's visit of 2015-06-30
X = np.genfromtxt('asassn15lh_gaia_epochs.csv', delimiter=',', names=True); x = X['g_obs_time'] + 55197; a = np.median(X['g_flux'][(x > 57200) & (x < 57206)]) - np.median(X['g_flux'][x < 57110])
N['ASASSN15lh_M_AB'] = AB['g'] - 2.5*np.log10(a) - float(ext(np.array([600.]), .03)[0]) - 5*np.log10(dl(.2326)/3.0857e19) + 2.5*np.log10(1.2326); N['ASASSN15lh_rest_nm'] = 600/1.2326

# 4. the VST u image of 2016-03-13, between two Gaia visits
u = 17.57; lu = np.arange(320, 391.); su = np.interp(lu, [320, 340, 355, 370, 390], [0, .95, 1, .95, 0])
def fu(T_): nu = c/(lu*1e-9); B = 2*h*nu**3/c**2/np.expm1(h*nu/kB/T_)*1e3; return (B*10**(-.4*ext(lu))*su/lu).sum()/(su/lu).sum()
j = T.searchsorted(57460.25); g0 = np.exp(np.interp(57460.25, T[j-1:j+1], np.log(G[j-1:j+1]-Q['g']))); N['u_G_interp'] = {}
UG = np.array([-2.5*np.log10(fu(x)/fnu(x, 'G')) for x in TT])
for lab, f in (('straight line between visits', g0), ('still rising to 1200', 1200.)):
    x = u - (AB['g'] - 2.5*np.log10(f)); inv = lambda q: float(np.interp(-q, -UG, TT)); N['u_G_interp'][lab] = dict(u_minus_G=round(x, 2), T_obs=round(inv(x)), T_low=round(inv(x+.1)), T_high=round(inv(x-.1)))

# 5. share of the galaxy's light within 0.05 arcsec of its centre: Legacy Surveys fit, Sersic index 6, half-light radius 1.28 arcsec
def share(r, n=6., re=1.28): b = 2*n - 1/3 + 4/(405*n); y = np.linspace(0, b*(r/re)**(1/n), 20001); g = lambda y: y**(2*n-1)*np.exp(-y); from math import gamma; return ((g(y)[1:]+g(y)[:-1])/2).sum()*(y[1]-y[0])/gamma(2*n)
N['light_share_within_0.05_arcsec'] = share(.05)

# 6. before and after: highest night (Pan-STARRS) or 60 days (ZTF) in r, highest WISE visit, against the survey's own median
H = list(csv.DictReader(open('history.csv'))); N['history'] = {}
for sv, bd in (('Pan-STARRS', 'r'), ('ZTF', 'r'), ('WISE', 'W1')):
    f = np.array([float(q['flux_uJy']) for q in H if q['survey'] == sv and q['band'] == bd]); N['history'][sv+' '+bd] = dict(points=len(f), median_uJy=round(np.median(f), 1), highest_above_median_uJy=round(f.max()-np.median(f), 1))
N['flare_G_uJy'] = 3631e6 * 10**(-.4*m)

# 7. rough mass of the black hole: light of the galaxy (Legacy Surveys DR10 g, r, i, z, AB, dust removed) -> stars -> black hole
LS = np.array([20.75, 19.03, 18.47, 18.19]); N['black_hole'] = {}
for z in (.340, .367, .420):
    g_, r_, i_ = (np.interp(np.log(l*(1+z)), np.log([481, 643, 783, 917]), LS) - 5*np.log10(dl(z)/3.0857e19) + 2.5*np.log10(1+z) for l in (472, 620, 750))   # rest frame
    s = 10**np.array([-.4*(r_ - 4.65) - .306 + 1.097*(g_ - r_) - .15, 1.15 + .7*(g_ - i_) - .4*i_]) / 1e11                      # Bell+ 2003; Taylor+ 2011
    bh = np.concatenate([.49e9*s**1.17, 10**8.46*s**1.05, 10**8.95*s**1.40])            # Kormendy & Ho 2013; McConnell & Ma 2013; Reines & Volonteri 2015 (ellipticals)
    N['black_hole'][z] = dict(M_r=round(r_, 1), stars_in_1e11_suns=[round(x, 1) for x in s], black_hole_suns=[float(f'{bh.min():.0e}'), float(f'{bh.max():.0e}')])
json.dump(N, open('numbers.json', 'w'), indent=1, default=float); print(json.dumps(N, indent=1, default=float))
