"""measure.py: recomputes the numbers quoted on the page from the small tables beside it (needs numpy). Writes numbers.json and series.csv."""
import csv, json, warnings, numpy as np
warnings.filterwarnings("ignore", "Mean of empty slice")   # field objects outside the reference images
HA, HB = 656.46, 486.27          # vacuum wavelengths, nm
Z = 0.061                        # redshift of the red line
ZP_G = 25.6273                   # Gaia DR4 zero point, Vega
LAST_QUIET, BRIGHT = 57935, 58030   # MJD 1 July 2017 and 4 October 2017
N, S = {}, []
rows = lambda f: list(csv.DictReader(open(f)))
num = lambda x: float(x) if x not in ('', 'nan') else np.nan
col = lambda R, k: np.array([num(r[k]) for r in R])
mad = lambda x: 1.4826*np.median(np.abs(x-np.median(x)))
year = lambda m: 2000+(m-51544.5)/365.25

# distance for H0 = 70, matter 0.3, flat
x = np.linspace(0, Z, 2001); e = 1/np.sqrt(.3*(1+x)**3+.7); integ = lambda y: ((y[1:]+y[:-1])/2*np.diff(x)).sum()
DL = (1+Z)*299792.458/70*integ(e); light_years = 977.8/70*integ(e/(1+x)); area = 4*np.pi*(DL*3.0857e24)**2
N['distance_Mpc'], N['light_travel_million_years'] = round(DL, 1), round(light_years*1000)

# 1. brightness of the core in Gaia
P = rows('gaia_passes.csv'); t, f = col(P, 'mjd'), col(P, 'G_flux'); q = t < LAST_QUIET; q0 = np.median(f[q]); mag = lambda v: ZP_G-2.5*np.log10(v)
alt = dict(median=q0, mean=f[q].mean(), first_year=np.median(f[t < 57250]), february_to_june_2017=np.median(f[q & (t > 57780)]))
on = lambda a, b: f[(t > a) & (t < b)].mean()/q0
i = f.argmax(); add = f-q0
N['gaia'] = dict(passes=len(t), passes_before=int(q.sum()), quiet_G=round(mag(q0), 2), quiet_scatter_percent=round(100*mad(f[q])/q0, 1), quiet_range_G=[round(mag(f[q].max()), 2), round(mag(f[q].min()), 2)],
  times_quiet={'4 Jul 2017': round(on(57937, 57940), 2), '5 Aug 2017': round(on(57968, 57973), 2), '12 Oct 2017': round(on(58030, 58045), 2), '17 Dec 2017': round(f[i]/q0, 2)},
  brightest_G=round(mag(f[i]), 2), brightest_mjd=round(t[i], 1), brightest_over_quiet_for_other_quiet_levels={k: round(f[i]/v, 2) for k, v in alt.items()},
  share_of_added_light={str(int(a)): round(b/add[i], 2) for a, b in zip(t, add) if 58280 < a < 58460}, share_left_Nov_Dec_2019=round(add[t > 58800].mean()/add[i], 3), G_Nov_Dec_2019=round(mag(f[t > 58800].mean()), 2),
  added_light_G=round(mag(add[i]), 2), added_light_absolute_G=round(mag(add[i])-5*np.log10(DL*1e5), 1), added_light_G_late_December_2018=round(mag(add[(t > 58480) & (t < 58485)].mean()), 2))
S += [('gaia_G', round(year(a), 4), round(mag(b), 3), '', '') for a, b in zip(t, f)]
C = [r for r in rows('controls_brightness.csv')]; u = [r for r in C if r['gaia_dr4'] == '4720093161938364416'][0]; g = col([r for r in C if r is not u], 'window_over_before')
N['ordinary_galaxies_brightness'] = dict(galaxies=len(g), median=round(np.median(g), 2), range_68_percent=[round(v, 2) for v in np.percentile(g, [16, 84])], largest=round(g.max(), 2), same_statistic_for_our_galaxy=round(num(u['window_over_before']), 1))

# 2. lines in Gaia's small spectra
W = rows('gaia_wavelengths.csv'); U = col(W, 'place'); LAM = dict(BP=col(W, 'BP_nm'), RP=col(W, 'RP_nm')); RESP = col(W, 'RP_response')
A = {'BP': {}, 'RP': {}}
good = {b: {round(num(r['mjd']), 2) for r in P if r[b+'_flux']} for b in A}      # passes whose BP or RP flux the archive itself rejected are left out
sp = rows('gaia_spectra.csv')
for r in sp: A[r['band']].setdefault(num(r['mjd']), []).append((num(r['place']), num(r['flux']), num(r['e_flux'])))
for b in A: A[b] = {m: np.array(v) for m, v in A[b].items() if min(abs(m-g_) for g_ in good[b]) < .02}
def fit(band, a, b, u0, s, half=8):
    """height of a Gaussian (place u0, width s, in samples) on a curved background, over all raw samples of the passes from a to b; samples off by more than 4.5 sigma (cosmic rays) are clipped"""
    X = [v for m, v in A[band].items() if a < m < b]; n = len(X); X = np.concatenate(X); X = X[np.abs(X[:, 0]-u0) < half]; d = X[:, 0]-u0; w = 1/np.maximum(X[:, 2], .7*np.median(X[:, 2]))
    M = np.c_[np.ones(len(d)), d, d**2, np.exp(-d**2/2/s**2)]; k = np.ones(len(d), bool)
    for _ in range(10):
        B = M[k]*w[k][:, None]; Q = np.linalg.inv(B.T@B); p = Q@(B.T@(X[k, 1]*w[k])); r = (X[:, 1]-M@p)*w; new = np.abs(r) < 4.5*max(mad(r[k]), .5)
        if (new == k).all(): break
        k = new
    chi = (r[k]**2).sum()/(k.sum()-4); a_ = s*np.sqrt(2*np.pi); return p[3]*a_, a_*np.sqrt(Q[3, 3]*max(chi, 1)), p[0], n
best = max(((lambda v: (v[0]/v[1], u0, s))(fit('RP', BRIGHT, 6e4, u0, s)) for u0 in np.arange(17, 26, .02) for s in (1., 1.1, 1.2, 1.3)))
U0, WID = best[1], best[2]; lam = np.interp(U0, U, LAM['RP']); nm = abs(np.interp(U0+.5, U, LAM['RP'])-np.interp(U0-.5, U, LAM['RP']))
unit = 6.62607e-34*2.99792e8/(lam*1e-9)/(.7278*np.interp(U0, U, RESP))*1e3*1e14       # electrons per second -> 1e-14 erg/s/cm2 (mirror 0.7278 m2)
EP = [('quiet, 2014 to June 2017', 5e4, LAST_QUIET), ('4 Jul 2017', 57936, 57940), ('5 Aug 2017', 57968, 57973), ('12 Oct 2017', 58030, 58045), ('17 Dec 2017 to 10 Jan 2018', 58100, 58135), ('Mar to Jul 2018', 58180, 58320), ('Aug to Dec 2018', 58320, 58490), ('Jan to Jun 2019', 58490, 58670), ('Jul to Dec 2019', 58670, 58900)]
L = {n: fit('RP', a, b, U0, WID) for n, a, b in EP}; q = L[EP[0][0]]
N['red_line'] = dict(place_nm=round(lam, 1), redshift_if_H_alpha=round(lam/HA-1, 4), signal_to_noise=round(best[0], 0), sample_nm=round(nm, 1), electron_per_second_in_1e14_erg=round(unit, 4),
  flux_1e14_erg_s_cm2={n: [round(v[0]*unit, 2), round(v[1]*unit, 2)] for n, v in L.items()}, passes={n: v[3] for n, v in L.items()},
  growth=round(L[EP[4][0]][0]/q[0], 1), left_at_end_over_peak=round(L[EP[8][0]][0]/L[EP[4][0]][0], 2), peak_luminosity_1e41=round(L[EP[4][0]][0]*unit*1e-14*area/1e41, 1), end_2019_luminosity_1e41=round(L[EP[8][0]][0]*unit*1e-14*area/1e41, 1),
  strength_against_added_light_angstrom={n: round((v[0]-q[0])/(v[2]-q[2])*nm*10/(1+Z)) for n, v in L.items() if n in [e_[0] for e_ in EP[3:]]})
for n, a, b in EP: m = [v for v in A['RP'] if a < v < b]; S.append(('H_alpha_1e14', round(year(np.mean(m)), 3), round(L[n][0]*unit, 2), round(L[n][1]*unit, 2), f'{year(min(m)):.3f} to {year(max(m)):.3f}'))
def blue(u0, s): a, b = fit('BP', BRIGHT, 6e4, u0, s, 7), fit('BP', 5e4, LAST_QUIET, u0, s, 7); return (a[0]-b[0])/np.hypot(a[1], b[1]), u0, s
o = np.argsort(LAM['BP']); ub = lambda l: np.interp(l, LAM['BP'][o], U[o]); B = max(blue(u0, s) for u0 in np.arange(ub(545), ub(485), .1) for s in (1., 1.2, 1.4))
N['blue_line'] = dict(place_nm=round(np.interp(B[1], U, LAM['BP']), 1), expected_H_beta_nm=round(HB*(1+Z), 1), signal_to_noise=round(B[0], 1))
K = rows('controls_lines.csv'); a, b, s = (col(K, k) for k in ('line_before', 'line_after', 'e_before')); nuc = np.array([r['kind'] == 'nucleus' for r in K]); k = nuc & (a > 5*s); G = ~nuc
zt, zf, sn = col(K, 'redshift'), np.interp([num(r['line_place_found']) for r in K], U, LAM['RP'])/HA-1, col(K, 'line_signal_to_noise'); h = nuc & (sn > 8); dz = (zf[h]-zt[h])/(1+zt[h])
N['line_controls'] = dict(nuclei_with_clear_line=int(k.sum()), after_over_before=[round((b/a)[k].min(), 2), round(np.median((b/a)[k]), 2), round((b/a)[k].max(), 2)], galaxies=int(G.sum()), galaxies_change_rms=round(np.sqrt(((b-a)[G]**2).mean())*unit, 2), galaxies_largest_change=round(np.abs(b-a)[G].max()*unit, 2),
  false_quiet_line_scatter=round(np.std(a[np.array([r['kind'] == 'galaxy' for r in K]) & (col(K, 'cont_before') < 35)])*unit, 2), redshift_test_nuclei=int(h.sum()), redshift_test_within_0p004=int((np.abs(dz) < .004).sum()), redshift_test_scatter=round(mad(dz), 4), redshift_test_median=round(np.median(dz), 4), redshift_test_worst=round(np.abs(dz).max(), 4))
grid = np.arange(14, 41); dl = np.abs(np.gradient(np.interp(grid, U, LAM['RP']), grid)); lg = np.interp(grid, U, LAM['RP']); cal = 6.62607e-34*2.99792e8/(lg*1e-9)/(.7278*np.interp(grid, U, RESP))*1e3/(dl*10)*1e16
for n, a, b in (('before', 5e4, LAST_QUIET), ('peak', 58030, 58260), ('end', 58670, 58900)):
    m = np.median([np.interp(grid, v[:, 0], v[:, 1]) for d, v in A['RP'].items() if a < d < b], 0)*cal; S += [('spectrum_'+n, round(l, 1), round(y, 3), '', '') for l, y in zip(lg, m) if 645 < l < 860]

# 3. place of the added light
fl = {r['transit_id']: num(r['G_flux']) for r in P}; V = [r for r in rows('gaia_positions.csv') if r['transit_id'] in fl]; y, e_, a = col(V, 'along_scan_mas'), col(V, 'e_mas'), np.radians(col(V, 'scan_angle_deg')); share = np.clip(1-q0/np.array([fl[r['transit_id']] for r in V]), 0, 1)
M = np.c_[np.sin(a), np.cos(a), share*np.sin(a), share*np.cos(a)]; w = 1/e_
for _ in range(20): Q = np.linalg.inv((M*w[:, None]).T@(M*w[:, None])); p = Q@((M*w[:, None]).T@(y*w)); w = 1/(e_*np.maximum(1, np.abs(y-M@p)/e_/2.5))
N['place'] = dict(visits=len(y), offset_mas=round(np.hypot(p[2], p[3]), 1), formal_error_mas=round(np.sqrt(Q[2, 2]), 1), parsec_per_10_mas=round(DL/(1+Z)**2*1e6*np.radians(.01/3600), 1))

# 4. infrared: WISE single exposures, median per season
R = [r for r in rows('wise.csv') if num(r['quality']) > 0]; m = col(R, 'mjd'); o = np.argsort(m); R = [R[j] for j in o]; m = m[o]; k = np.cumsum(np.r_[0, np.diff(m) > 40]); I = []
for s in np.unique(k):
    g = [r for r, j in zip(R, k) if j == s]; v = [np.array([num(r[c]) for r in g if r['artefact_flags'][j] == '0' and r['e_'+c]]) for j, c in enumerate(('W1', 'W2'))]
    I.append((year(np.median([num(r['mjd']) for r in g])), *(np.median(x_) for x_ in v), *(1.2533*mad(x_)/np.sqrt(len(x_)) for x_ in v)))
I = np.array(I); S += [(c, round(r[0], 3), round(r[1+j], 3), round(r[3+j], 3), '') for j, c in enumerate(('W1', 'W2')) for r in I]; pre, post = I[:, 0] < 2017.5, I[:, 0] > 2021.8; F = rows('wise_field.csv'); us = [r for r in F if r['object'] == 'galaxy'][0]; F = [r for r in F if r is not us]
N['infrared'] = {c: dict(before_2017p5=[round(I[pre, 1+j].min(), 2), round(I[pre, 1+j].max(), 2)], range_before=round(np.ptp(I[pre, 1+j]), 2), last_before=round(I[pre, 1+j][-1], 2), brightest=round(I[:, 1+j].min(), 2), brightest_year=round(I[I[:, 1+j].argmin(), 0], 1), rise=round(I[pre, 1+j][-1]-I[:, 1+j].min(), 2), at_2021p9=round(I[post, 1+j][0], 2), at_2023p9=round(I[np.abs(I[:, 0]-2023.87) < .1, 1+j][0], 2),
  field_sources=len(F), field_largest_range_before=round(col(F, c+'_range_before').max(), 2), field_largest_range_after=round(col(F, c+'_range_after').max(), 2), field_median_range_before=round(np.median(col(F, c+'_range_before')), 2), our_range_after=num(us[c+'_range_after'])) for j, c in enumerate(('W1', 'W2'))}
N['infrared']['W1_minus_W2'] = dict(before=[round(v, 2) for v in ((I[pre, 1]-I[pre, 2]).min(), (I[pre, 1]-I[pre, 2]).max())], since_2018p4=[round(v, 2) for v in ((I[I[:, 0] > 2018.2, 1]-I[I[:, 0] > 2018.2, 2]).min(), (I[I[:, 0] > 2018.2, 1]-I[I[:, 0] > 2018.2, 2]).max())])

# 5. DECam r images: each image tied to the field stars, reference = the three images of 2014 and 2016
D = rows('decam.csv'); IM = sorted({r['image'] for r in D}); OB = sorted({r['object'] for r in D}); cs = {r['object']: num(r['class_star']) for r in D}; ref = [i_ for i_ in IM if i_ < '17']; N['decam'] = {}
for ap in ('f1.5', 'f3', 'f5'):
    T = np.full((len(OB), len(IM)), np.nan)
    for r in D:
        if num(r['peak']) < 3e4 and num(r[ap]) > 0: T[OB.index(r['object']), IM.index(r['image'])] = num(r[ap])
    st = np.array([cs[o_] > .9 for o_ in OB]); gal = np.array([cs[o_] < .3 for o_ in OB]); base = T[:, IM.index(ref[0])].copy()
    for _ in range(3): sc = np.nanmedian((T/base[:, None])[st], 0); base = np.nanmean((T/sc)[:, [IM.index(i_) for i_ in ref]], 1)
    v = 2.5*np.log10(T/sc/base[:, None]); j = OB.index('TARGET')
    N['decam']['radius_%s_arcsec' % ap[1:]] = {i_: dict(brighter_mag=round(v[j, c], 3), stars=int(np.isfinite(v[st, c]).sum()), star_scatter=round(mad(v[st, c][np.isfinite(v[st, c])]), 3), galaxies=int(np.isfinite(v[gal, c]).sum()), galaxies_median=round(np.nanmedian(v[gal, c]), 3)) for c, i_ in enumerate(IM) if np.isfinite(v[j, c])}

# 6. X-rays: sources near the galaxy are listed down to about 3.3e-14 erg/s/cm2 in eRASS1 (0.2 to 2.3 keV)
N['xray_limit_1e41_erg_s'] = round(3.3e-14*area/1e41, 1)
clean = lambda o: {k: clean(v) for k, v in o.items()} if isinstance(o, dict) else [clean(v) for v in o] if isinstance(o, (list, tuple)) else o.item() if isinstance(o, np.generic) else o
json.dump(clean(N), open('numbers.json', 'w'), indent=1); print(json.dumps(clean(N), indent=1))
with open('series.csv', 'w') as fh: fh.write('series,x,y,error,span\n'); fh.writelines(','.join(map(str, r))+'\n' for r in S)
