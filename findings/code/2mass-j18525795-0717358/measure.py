"""Works out the numbers quoted on the page from the attached tables, and writes numbers.json. Needs numpy, pandas, scipy."""
import json, numpy as np, pandas as pd
from scipy.optimize import least_squares, brentq
h, c, k, sig = 6.62607e-34, 2.99792e8, 1.380649e-23, 5.670374e-8; KPC, LSUN = 3.0857e19, 3.828e26; N = {}
bb = lambda um, T: 2*h*c/(um*1e-6)**3/np.expm1(h*c/(um*1e-6*k*T))                                    # W/m2/Hz/sr
P = pd.read_csv('photometry.csv'); g = lambda s, b: P[(P.survey == s) & (P.band == b)].iloc[0]

print('1. SAME PLACE')
q = P[P.ra.notna() & (P.survey != 'AKARI/IRC')].drop_duplicates('survey'); d = np.hypot((q.ra-283.241496)*np.cos(np.radians(7.2933)), q.dec-7.293282)*3600
for s, x in zip(q.survey, d): print(f'   {s}: {x:.2f} arcsec from the 2MASS place')
N['largest_offset_arcsec_1999_to_2010'] = round(float(d.max()), 2)

print('2. PLATES'); pl = pd.read_csv('plates.csv'); G = {}; mad = lambda x: 1.4826*np.median(abs(x-np.median(x)))
for p, a in pl.groupby('plate', sort=False):
    t = a[a.what == 'target'].peak_sigma.iloc[0]; s = a[(a.what != 'target') & (a.peak_sigma > .1)]; b = np.floor(s.igaps_mag*2)/2; r = s.groupby(b).peak_sigma.agg(n='size', median='median', seen=lambda x: (x > 5).mean())
    deep = r[(r.n >= 5) & (r.seen >= .8)].index.max(); print(f'   {p} {a.date.iloc[0]} ({s.band.iloc[0]}): target {t} sigma; at least 80% of lone stars above 5 sigma down to the half-magnitude bin {deep}-{deep+.5}')
    N[f'plate_{p}'] = dict(date=a.date.iloc[0], target_sigma=float(t), complete_bin=[float(deep), float(deep+.5)])
    if t > 5:                                                                                       # brightness from the lone stars that stand out about as much, first plainly, then for a star as red as this one (r-i = 2.2 in 2004)
        m = s[(abs(np.log(s.peak_sigma/t)) < .35)].igaps_mag; q = s[(abs(np.log(s.peak_sigma/t)) < .7) & s.igaps_r_minus_i.notna()]; A = np.c_[np.ones(len(q)), np.log(q.peak_sigma/t), q.igaps_r_minus_i-2.2]; g0 = np.ones(len(q), bool)
        for _ in range(5): x = np.linalg.lstsq(A[g0], q.igaps_mag.values[g0], rcond=None)[0]; e = q.igaps_mag.values-A@x; g0 = abs(e) < 3*mad(e[g0])
        N[f'plate_{p}'].update(i_look_alikes=round(float(m.median()), 1), i_look_alikes_scatter=round(float(mad(m)), 1), i_if_as_red_as_2004=round(float(x[0]), 1), fit_scatter=round(float(mad(e[g0])), 1)); print(f'      stars that look alike have i = {m.median():.1f} +- {mad(m):.1f}; for a star with r-i = 2.2: i = {x[0]:.1f} +- {mad(e[g0]):.1f} ({g0.sum()} stars, colour term {x[2]:.2f})')
        G[p] = s.assign(d=np.interp(np.log(s.peak_sigma), *(lambda o: (np.log(o.peak_sigma).values, o.igaps_mag.rolling(15, center=True, min_periods=5).median().values))(s.sort_values('peak_sigma')))).set_index(['ra', 'dec'])[['d', 'igaps_mag']]
J = G['XI735'].join(G['XI807'].d.rename('d94')).join(G['XI808'].d.rename('d96')).dropna(); J = J[(J.igaps_mag > 15) & (J.igaps_mag < 18.7)]; n = [N[f'plate_{p}']['i_look_alikes'] for p in ('XI735', 'XI807', 'XI808')]; up = J.d-J.d96
N['climb_1993_to_1996'] = dict(target=round(n[0]-n[2], 1), comparison_stars=len(J), their_median=round(float(up.median()), 2), their_scatter=round(float(mad(up)), 2), largest=round(float(up.max()), 2)); print(f'   climb from 1993 to 1996: target {n[0]-n[2]:.1f} mag; {len(J)} lone stars of i 15 to 18.7: median {up.median():.2f}, scatter {mad(up):.2f}, largest {up.max():.2f}')

print('2b. SINGLE FRAMES OF THE ISAAC NEWTON TELESCOPE'); V = pd.read_csv('int_frames.csv'); print(V.to_string(index=False)); N['int_frames'] = {}
for (d, b), a in V.assign(y=V.date.str[:4]).groupby(['y', 'band']): N['int_frames'][f'{d} {b}'] = dict(mag=round(float(a.mag.mean()), 2)) if a.mag.notna().all() else dict(fainter_than=float(a.limit_5sigma_mag.max()), highest_sigma=float(a.target_sigma.max()))
print('  ', N['int_frames'])

C = pd.read_csv('cfht_frames.csv'); print('2c. CANADA-FRANCE-HAWAII TELESCOPE, 2024'); print(C.to_string(index=False)); N['cfht_2024_r_fainter_than'] = float(C.limit_5sigma_mag.min())

print('3. FADE FROM 1999 TO JUNE 2010')
for b in 'JHK': N[f'fade_{b}'] = round(float(g('UKIDSS GPS DR11', b).mag-g('2MASS', b).mag), 2); print(f'   {b}: {N["fade_"+b]:.2f} mag' + (' or more' if b == 'J' else ''))

print('4. ONE GLOWING BODY, 2010 (1.6 to 22 micron)')
F = pd.read_csv('filters.csv'); FI = {b: (x.wavelength_um.values, x.transmission.values) for b, x in F.groupby('band')}
Z = dict(H=1019., K=631., W1=309.54, W2=171.787, W3=31.674, W4=8.363); L0 = dict(H=1.631, K=2.201, W1=3.3526, W2=4.6028, W3=11.5608, W4=22.0883)
def syn(b, f):                                                                                      # flux density in the band, as its magnitude system defines it
    l, t = FI[b]; r = (l/L0[b])**(2 if b[0] == 'W' else -2); return np.trapezoid(f(l)*t/l, l)/np.trapezoid(r*t/l, l)
AK = lambda l: np.where(l < 2.2, (l/2.16)**-1.8, np.interp(l, [2.2, 3.55, 4.5, 5.8, 7.8, 9.7, 12, 16, 20, 24, 30], [1, .56, .45, .43, .43, .95, .6, .45, .45, .45, .3]))   # foreground dust, relative to K (approximate)
B = list(Z); Y = np.array([Z[b]*10**(-.4*g('UKIDSS GPS DR11' if b in 'HK' else 'AllWISE', b).mag) for b in B]); print('   mJy:', dict(zip(B, (1e3*Y).round(2).tolist()))); fits = {}
for ak in (0, .6, .8):
    for beta in (0, .5, 1):
        mod = lambda p: np.array([syn(b, lambda l: 1e26*10**p[1]*bb(l, p[0])*(l/5)**-beta*10**(-.4*ak*AK(l))) for b in B])
        s = least_squares(lambda p: (np.log(mod(p))-np.log(Y))/.05, [550, -16], bounds=([100, -25], [3000, -5]), x_scale=[50, 1]); res = 2.5*np.log10(Y/mod(s.x)); l = np.geomspace(.5, 500, 4000)
        L = 4*np.pi*KPC**2*np.trapezoid(np.pi*(10**s.x[1]*bb(l, s.x[0])*(l/5)**-beta/np.pi)*c/(l*1e-6)**2*1e-6, l)/LSUN
        fits[f'AK={ak} beta={beta}'] = dict(T=round(float(s.x[0])), largest_miss_mag=round(float(abs(res).max()), 2), light_Lsun_at_1kpc=round(float(L), 1)); print(f'   foreground A_K {ak}, emissivity slope {beta}: T {s.x[0]:.0f} K, largest miss {abs(res).max():.2f} mag, light {L:.1f} Lsun x (d/kpc)^2')
        r2 = least_squares(lambda p: ((np.log(mod(p))-np.log(Y))/.05)[1:], s.x, bounds=([100, -25], [3000, -5]), x_scale=[50, 1]); left = 1-mod(r2.x)[0]/Y[0]; fits[f'AK={ak} beta={beta}'].update(measured_minus_fit_mag=dict(zip(B, (-res).round(2).tolist())), share_of_H_light_not_dust=round(float(left), 2)); print(f'      measured minus fit, mag: {dict(zip(B, (-res).round(2).tolist()))}; fitted without H, the dust leaves {100*left:.0f}% of the H light for a star')
        if ak == 0 and beta == 0: s9 = 1e26*10**s.x[1]*bb(9., s.x[0])
N['fit_2010'] = fits; N['fit_2010_at_9um_Jy'] = round(float(s9), 2); print(f'   the plain fit gives {s9:.2f} Jy at 9 micron; AKARI measured 0.161 +- 0.023 Jy in 2006-07')

print('5. COLOUR TEMPERATURE FROM 3.4 AND 4.6 MICRON'); W = pd.read_csv('wise_visits.csv')
col = lambda T, ak=0: -2.5*np.log10(syn('W1', lambda l: bb(l, T)*10**(-.4*ak*AK(l)))/Z['W1'])+2.5*np.log10(syn('W2', lambda l: bb(l, T)*10**(-.4*ak*AK(l)))/Z['W2'])
U = pd.read_csv('ukidss_near.csv'); near = U[(U.sep_arcsec > 1) & (U.sep_arcsec < 6)]; kk = near.K.fillna(near.H-.6); nb = (309.54*10**(-.4*(kk-.2))).sum(); N['neighbours_within_6_arcsec_W1_mag'] = round(float(-2.5*np.log10(nb/309.54)), 1)
W['T'] = [brentq(lambda T: col(T)-x, 100, 3000) for x in W.w1-W.w2]; W['T_dereddened'] = [brentq(lambda T: col(T, .8)-x, 100, 3000) for x in W.w1-W.w2]; W['T'] = W['T'].round(); W['T_dereddened'] = W['T_dereddened'].round()
col1 = lambda T: -2.5*np.log10(syn('W1', lambda l: bb(l, T)/l)/Z['W1'])+2.5*np.log10(syn('W2', lambda l: bb(l, T)/l)/Z['W2']); W['T_emissivity_slope_1'] = [round(brentq(lambda T: col1(T)-x, 60, 3000)) for x in W.w1-W.w2]   # for small grains that shine less well at long wavelengths
s1, s2 = 10**(-.4*W.w1)-nb/309.54, 10**(-.4*W.w2)-10**(-.4*(N['neighbours_within_6_arcsec_W1_mag']-.0))   # the other stars taken away in full (they are near colour 0 in W1-W2)
W['neighbour_share_w1'] = (nb/309.54/10**(-.4*W.w1)).round(3); W['T_neighbours_removed'] = [round(brentq(lambda T: col(T)-x, 60, 3000)) if a > 0 and np.isfinite(x) and x < col(60) else np.nan for a, x in zip(s1, -2.5*np.log10(np.maximum(s1, 1e-12)/s2))]
print(W.to_string(index=False)); print('   light of the other stars within 6 arcsec: about W1', N['neighbours_within_6_arcsec_W1_mag'], '(largest possible correction; WISE star fitting removes part of the blend by itself)'); N['wise_T_neighbours_removed'] = {str(y): (float(t) if t == t else None) for y, t in zip(W.year, W.T_neighbours_removed)}; W.to_csv('wise_temperatures.csv', index=False)
i = W.w2.idxmin(); N['w2_brightest'] = [float(W.year[i]), float(W.w2[i])]; N['w2_last'] = [float(W.year.iloc[-1]), float(W.w2.iloc[-1])]; a, b = W[W.year == 2021.26].iloc[0], W[W.year == 2023.26].iloc[0]; N['rebound_2021_to_2023_mag'] = [round(float(a.w1-b.w1), 2), round(float(a.w2-b.w2), 2)]; N['w1_minus_w2_2010_and_2024'] = [round(float(g('AllWISE', 'W1').mag-g('AllWISE', 'W2').mag), 2), round(float(W.w1.iloc[-1]-W.w2.iloc[-1]), 2)]; print('   rebound early 2021 to early 2023, mag at 3.4 and 4.6 micron:', N['rebound_2021_to_2023_mag'], '; 3.4 minus 4.6 micron colour in 2010 and April 2024:', N['w1_minus_w2_2010_and_2024']); N['wise_T'] = {str(y): float(t) for y, t in zip(W.year, W['T'])}
x = np.linspace(.05, 30, 200000); pk = (x**4/np.expm1(x)).max()/np.trapezoid(x**3/np.expm1(x), x); Fw = 171.787*10**(-.4*W.w2.min())*1e-26*c/4.6028e-6/pk; N['least_light_oct2014_Lsun_at_1kpc'] = round(float(4*np.pi*KPC**2*Fw/LSUN), 1); print('   least light of any single body in October 2014:', N['least_light_oct2014_Lsun_at_1kpc'], 'Lsun x (d/kpc)^2')

M = pd.read_csv('wise_mergers.csv'); N['known_mergers_T'] = {}
for n, a in M.groupby('star', sort=False): t = [round(brentq(lambda T: col(T)-x, 100, 3000)) for x in a.w1-a.w2]; N['known_mergers_T'][n] = {str(y): x for y, x in zip(a.year, t)}; print(f'   {n}: ' + ', '.join(f'{y:.1f} {x} K' for y, x in list(zip(a.year, t))[::3]+[(a.year.iloc[-1], t[-1])]))

hk = g('2MASS', 'H').mag-g('2MASS', 'K').mag; SI = 1.7*max(.77-hk, 0)+2*max(.91-(9.440-7.494), 0)+abs(2.93-(7.494-5.250)); N['edelson_malkan_score'] = round(float(SI), 3); print(f'5b. SCORE OF EDELSON & MALKAN 2012 from H-K of 1999 (2MASS) and the 2010 colours in the WISE All-Sky catalogue (W1 9.440, W2 7.494, W3 5.250): {SI:.3f}; their table 5 lists 1.194')

print('6. SPHEREx'); S = pd.read_csv('spherex.csv'); S['year'] = 2000+(S.mjd-51544.5)/365.25; S['visit'] = (S.mjd.diff() > 60).cumsum(); N['spherex'] = {}
for v, a in S.groupby('visit'):
    o = {}
    for lo, hi in ((2.4, 5.02), (3.8, 5.02), (4.35, 5.02)):
        for off in (0, 1):                                                                              # without and with a constant sky error as a third free number
            if off and lo > 4: continue                                                                 # too short a stretch to separate the two
            q = a[(a.wavelength_um > lo) & (a.wavelength_um < hi)]; e = np.sqrt(q.err_mjy**2+(.05*q.flux_mjy)**2+.1**2); s = least_squares(lambda p: (q.flux_mjy-10**p[1]*bb(q.wavelength_um, p[0])/bb(4.9, p[0])-off*p[2])/e, [230, 1.2, -.3*off], bounds=([90, -1, -5], [1500, 3, 5]), x_scale=[50, .1, .5], loss='soft_l1')
            J = s.jac[:, :2+off]; o[f'{lo}-5.0'+(' with offset' if off else '')] = [round(float(s.x[0])), round(float(np.linalg.inv(J.T@J)[0, 0]**.5))]
    sh = a[(a.wavelength_um > 1.1) & (a.wavelength_um < 2.4)]; top = a[(a.wavelength_um > 4.88)].flux_mjy.mean(); print(f'   {a.year.min():.2f}-{a.year.max():.2f}, {len(a)} images: T and its error {o} K; at 4.9 to 5.0 micron {top:.1f} mJy; 1.1 to 2.4 micron: mean {sh.flux_mjy.mean():.2f}, highest single image {sh.flux_mjy.max():.2f} mJy'); N['spherex'][f'{a.year.mean():.2f}'] = dict(T=o, flux_4p9um_mJy=round(float(top), 1), highest_1p1_to_2p4um_mJy=round(float(sh.flux_mjy.max()), 2))
N['flux_1999_mJy'] = {b: round(float(z*1e3*10**(-.4*g('2MASS', b).mag)), 1) for b, z in (('J', 1594.), ('H', 1024.), ('K', 666.7))}; print('   1999 light in J, H, K:', N['flux_1999_mJy'], 'mJy')
R = []                                                                                              # all the light of the glow, each visit against 2010, for the same grains at both dates and no foreground dust
for v, a in S.groupby('visit'):
    q = a[(a.wavelength_um > 2.4) & (a.wavelength_um < 5.02)]; e = np.sqrt(q.err_mjy**2+(.05*q.flux_mjy)**2+.1**2); l = np.geomspace(.5, 500, 4000)
    for beta in (0, .5, 1):
        for off in (0, 1):
            f = lambda x, p: 10**p[1]*bb(x, p[0])/bb(4.9, p[0])*(x/4.9)**-beta; s = least_squares(lambda p: (q.flux_mjy-f(q.wavelength_um, p)-off*p[2])/e, [230, 1.2, -.3*off], bounds=([90, -1, -5], [1500, 3, 5]), x_scale=[50, .1, .5], loss='soft_l1')
            R.append(4*np.pi*KPC**2*np.trapezoid(1e-29*f(l, s.x)*c/(l*1e-6)**2*1e-6, l)/LSUN/fits[f'AK=0 beta={beta}']['light_Lsun_at_1kpc'])
N['total_light_2025_26_over_2010'] = [round(float(min(R)), 1), round(float(max(R)), 1)]; print('   total light if one glowing body, against 2010:', N['total_light_2025_26_over_2010'], 'times')
json.dump(N, open('numbers.json', 'w'), indent=1)
