"""measure.py : recomputes the numbers quoted on the page from the tables beside it (numpy only) and writes numbers.json and series.csv. Runs in a few seconds."""
import csv, json, os
import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__))); N = {}; SER = []
T = lambda f: list(csv.DictReader(open(f)))
col = lambda R, k: np.array([float(r[k]) if r[k] != '' else np.nan for r in R])
mad = lambda x: 1.4826*np.median(abs(x - np.median(x)))
date = lambda m: str(np.datetime64('1858-11-17') + np.timedelta64(int(m), 'D'))
Z, EBV, FIRST = .118347, .0567, 57967.43   # DESI redshift; dust of our Galaxy (Schlafly & Finkbeiner 2011); first bright Gaia visit
AB = dict(G=(25.6273, 25.7189), BP=(25.3373, 25.3230), RP=(24.7747, 25.1277))   # Gaia DR4 zero points: Vega, AB
ujy = lambda m, b: 10**(-.4*(m - AB[b][0] + AB[b][1] - 23.9))


def alam(nm):   # Cardelli, Clayton & Mathis 1989 for 303 to 1100 nm, R = 3.1, in magnitudes
    x = 1000/np.asarray(nm, float); y = x - 1.82
    a = 1 + .17699*y - .50447*y**2 - .02427*y**3 + .72085*y**4 + .01979*y**5 - .77530*y**6 + .32999*y**7
    b = 1.41338*y + 2.28305*y**2 + 1.07233*y**3 - 5.38434*y**4 - .62251*y**5 + 5.30260*y**6 - 2.09002*y**7
    lo = x < 1.1
    return 3.1*EBV*np.where(lo, .574*x**1.61 - .527*x**1.61/3.1, a + b/3.1)


# 1. Gaia: light of the centre per visit (passes less than 0.6 days apart), against the median of all passes before June 2017
G = [r for r in T('gaia_epochs.csv') if r['clean_G'] == '1']; t = col(G, 'mjd_tcb'); fG = ujy(col(G, 'G'), 'G'); eG = fG*col(G, 'e_G')/1.0857; q = t < 57900
f0 = np.median(fG[q]); vis = np.cumsum(np.r_[0, np.diff(t) > .6]); V = []
for k in np.unique(vis):
    x = vis == k; V.append((t[x].mean(), x.sum(), np.median(fG[x]), np.median(eG[x])/x.sum()**.5))
V = np.array(V); qv = V[:, 0] < 57900; sv = V[qv, 2].std(ddof=1)
mag = lambda f: 23.9 - 2.5*np.log10(f) - AB['G'][1] + AB['G'][0]
N['gaia'] = dict(passes=len(G), visits=len(V), quiet_visits=int(qv.sum()), quiet_from=date(V[0, 0]), quiet_to=date(V[qv, 0].max()), quiet_G=round(float(mag(f0)), 2),
                 scatter_of_quiet_visits_percent=round(100*sv/f0, 1), brightest_quiet_visit_times_quiet=round(V[qv, 2].max()/f0, 2),
                 later_visits={date(m): dict(G=round(float(mag(f)), 2), times_quiet=round(f/f0, 2), added_AB=round(float(23.9 - 2.5*np.log10(f - f0)), 2)) for m, n, f, e in V[~qv]})
N['gaia']['magnitudes_brighter_on_first_bright_visit'] = round(N['gaia']['quiet_G'] - N['gaia']['later_visits'][date(FIRST)]['G'], 2)
SER += [('Gaia G', round(m, 3), int(n), round(f/f0, 4), round(float(np.hypot(sv, e))/f0, 4)) for m, n, f, e in V]

# 2. Colour temperature of the added light: black bodies through the Gaia passbands, dust of our Galaxy only
P = T('gaia_passbands.csv'); nm = col(P, 'nm'); PB = {b: col(P, b) for b in AB}; TT = np.geomspace(3000, 60000, 500)
h, c, k_ = 6.626e-34, 2.998e8, 1.381e-23


def model(b, temp):   # mean flux per unit frequency in a band, photon-counting
    nu = c/(nm*1e-9); w = PB[b]/nm; return (nu**3/np.expm1(h*nu*(1 + Z)/k_/temp)*10**(-.4*alam(nm))*w).sum()/w.sum()


M = {b: np.array([model(b, x) for x in TT]) for b in AB}; Q = {}; S1 = {}
for b in AB:
    m = col(G, b); ok = q & np.isfinite(m) & ((b == 'G') | np.array([r['clean_' + b] == '1' for r in G])); f = ujy(m[ok], b)
    md, s = np.median(f), mad(f); f = f[abs(f - md) < 4*s]; Q[b] = f.mean(); S1[b] = mad(f)
N['temperature'] = {}
for name, lo, hi in (('2017-08-02', 57960, 57970), ('2017-09-25', 58015, 58030), ('2018-01-26', 58140, 58150), ('2018-08 to 2018-10', 58340, 58400), ('2019-02 to 2020-01', 58515, 58870)):
    x = (t > lo) & (t < hi); y, e, u = [], [], []
    for b in AB:
        m = col(G, b); ok = x & np.isfinite(m) & ((b == 'G') | np.array([r['clean_' + b] == '1' for r in G])); f = ujy(m[ok], b)
        if len(f) > 2: f = f[abs(f - np.median(f)) < 4*max(S1[b], mad(f))]   # light of neighbours falls into single passes
        y.append(f.mean() - Q[b]); e.append(np.hypot(S1[b]/len(f)**.5, .02*y[-1])); u.append(b)
    y, e = np.array(y), np.array(e); A = np.array([M[b] for b in u]); a = np.maximum((A*(y/e**2)[:, None]).sum(0)/(A**2/e[:, None]**2).sum(0), 0)
    X = (((y[:, None] - a*A)/e[:, None])**2).sum(0); j = X.argmin(); ok = TT[X < X[j] + 1]; ok2 = TT[X < X[j] + 4]
    N['temperature'][name] = dict(added_uJy=dict(zip(u, y.round(1).tolist())), error_uJy=dict(zip(u, e.round(1).tolist())), K=int(round(TT[j], -2)), one_sigma=[int(round(v, -2)) for v in (ok[0], ok[-1])], two_sigma=[int(round(v, -2)) for v in (ok2[0], ok2[-1])])

# 3. DECam against stars in the same images (all images smoothed to the same sharpness, aperture 2.1 arcsec)
D = T('decam.csv'); N['decam'] = {}
ep = lambda m: '2016-04-10' if m < 57500 else '2017-04-25' if m < 57900 else '2018-08' if m < 58400 else '2021-06'
for b in 'gr':
    O = {}; mj = {}; kind = {}
    for r in D:
        if r['band'] == b: O.setdefault(r['object'], {})[r['frame']] = float(r['mag']); mj[r['frame']] = float(r['mjd']); kind[r['object']] = r['kind']
    fr = sorted(mj, key=mj.get); pairs = {}
    for i, f1 in enumerate(fr):
        for f2 in fr[i + 1:]:
            if ep(mj[f1]) == ep(mj[f2]): continue
            d = np.array([O[o][f2] - O[o][f1] for o in O if kind[o] == 'star' and f1 in O[o] and f2 in O[o] and abs(O[o][f1] - O['ours'][f1]) < 1])
            if len(d) < 5: continue
            z = np.median(d)
            g = [O[o][f2] - O[o][f1] - z for o in O if kind[o] == 'field galaxy' and f1 in O[o] and f2 in O[o]]
            pairs.setdefault((ep(mj[f1]), ep(mj[f2])), []).append((O['ours'][f2] - O['ours'][f1] - z, mad(d), len(d), g))
            if ep(mj[f1]) == '2016-04-10': SER.append(('DECam ' + b, round(mj[f2], 3), len(d), round(O['ours'][f2] - O['ours'][f1] - z, 4), round(mad(d), 4)))
    N['decam'][b] = {f'{y2} minus {y1}': dict(magnitude=round(float(np.median([p[0] for p in v])), 3), range=[round(min(p[0] for p in v), 3), round(max(p[0] for p in v), 3)], image_pairs=len(v), star_scatter=round(float(np.median([p[1] for p in v])), 3),
                                               stars=int(np.median([p[2] for p in v])), field_galaxies_median_and_scatter=[round(float(np.median(sum([p[3] for p in v], []))), 3), round(float(mad(np.array(sum([p[3] for p in v], [])))), 3)]) for (y1, y2), v in pairs.items()}
    N['decam'][b]['images'] = {y: sum(ep(m) == y for m in mj.values()) for y in sorted(set(map(ep, mj.values())))}; N['decam'][b]['nights_2021'] = len({int(m) for m in mj.values() if m > 59000})

# 4. ZTF (main field 482): added light over the level since August 2021, and its colour corrected for dust of our Galaxy
R = [r for r in T('ztf.csv') if r['field'] == '482']; A = dict(g=1.187, r=.853); B = {}
for b in 'gr':
    x = [r for r in R if r['band'] == b]; m = col(x, 'hmjd'); f = 10**(-.4*(col(x, 'mag') - 23.9)); l = m > 59440; B[b] = (m, f, np.median(f[l]), mad(f[l]), int(l.sum()))
N['ztf'] = dict(first=date(min(B['g'][0].min(), B['r'][0].min())), measurements={b: len(B[b][0]) for b in B}, late_level_uJy={b: round(float(B[b][2]), 1) for b in B}, periods=[])
for lo, hi in ((58190, 58230), (58230, 58300), (58300, 58420), (58560, 58640), (58640, 58780), (58780, 59000), (59000, 59440)):
    o = {}
    for b in 'gr':
        m, f, m0, s, n = B[b]; k = (m >= lo) & (m < hi); o[b] = (np.median(f[k]) - m0, 1.25*np.hypot(s/k.sum()**.5, s/n**.5), int(k.sum())); SER.append(('ZTF ' + b, round(float(m[k].mean()), 2), int(k.sum()), round(float(o[b][0]), 2), round(float(o[b][1]), 2)))
    (g, eg, ng), (r, er, nr) = o['g'], o['r']; d = {'from': date(lo), 'to': date(hi), 'g_uJy': [round(float(g), 1), round(float(eg), 1), ng], 'r_uJy': [round(float(r), 1), round(float(er), 1), nr]}
    if g > 3*eg and r > 3*er: d['g_minus_r'] = [round(float(-2.5*np.log10(g/r) - 3.1*EBV*(A['g'] - A['r'])), 2), round(float(1.0857*np.hypot(eg/g, er/r)), 2)]
    N['ztf']['periods'].append(d)
P_ = []   # g and r nights at most three days apart, 150 to 400 days (in the galaxy's frame) after the first bright visit
nights = {b: [(n, B[b][1][np.floor(B[b][0]) == n].mean() - B[b][2], B[b][3]/(np.floor(B[b][0]) == n).sum()**.5) for n in np.unique(np.floor(B[b][0])) if 150 < (n - FIRST)/(1 + Z) < 400] for b in 'gr'}
for n, y, e in nights['g']:
    j = min(nights['r'], key=lambda v: abs(v[0] - n))
    if abs(j[0] - n) <= 3: P_.append((y, e, j[1], j[2]))
P_ = np.array(P_); g, r = P_[:, 0].mean(), P_[:, 2].mean(); eg, er = [np.hypot((P_[:, i]**2).sum()**.5/len(P_), 1.25*B[b][3]/B[b][4]**.5) for i, b in ((1, 'g'), (3, 'r'))]
N['ztf']['g_minus_r_150_to_400_days'] = [round(float(-2.5*np.log10(g/r) - 3.1*EBV*(A['g'] - A['r'])), 2), round(float(1.0857*np.hypot(eg/g, er/r)), 2), len(P_)]
bb = lambda x: 2.5*np.log10(np.expm1(h*c*(1 + Z)/(478.3e-9*k_*x))/np.expm1(h*c*(1 + Z)/(641.7e-9*k_*x))) - 7.5*np.log10(641.7/478.3)   # g - r of a black body at the pivot wavelengths of ZTF's g and r filters
cg, ec, _ = N['ztf']['g_minus_r_150_to_400_days']; N['ztf']['black_body_K_150_to_400_days'] = [int(round(float(np.interp(v, bb(TT)[::-1], TT[::-1])), -2)) for v in (cg, cg + ec, cg - ec)]
L = T('ztf_alerts.csv'); N['ztf']['alerts'] = dict(detections=len(L), fainter=sum(r['sign'] == '-1' for r in L), first=date(float(L[0]['mjd'])), last=date(float(L[-1]['mjd'])))
K = [r for r in T('colour_controls.csv') if r['g_minus_r']]; N['colour_controls'] = {}
for n, w in (('type IIn', 'IIn'), ('disruptions', 'disruption')):
    x = [(float(r['g_minus_r']), float(r['e'])) for r in K if w in r['type']]; y = [a for a, e in x if e < .15]
    N['colour_controls'][n] = dict(measured=len(x), median=round(float(np.median([a for a, e in x])), 2), error_under_0_15=len(y), their_range=[min(y), max(y)])


# 5. Place: along-scan position = sin(a)(x + f dx) + cos(a)(y + f dy), f = share of the added light in the pass
def fit(tp, y, e, a, F):
    M_ = np.c_[np.sin(a), np.cos(a), F*np.sin(a), F*np.cos(a)]; x = 0.
    w = np.hypot(e, x)
    for _ in range(30):
        C = np.linalg.inv((M_/w[:, None]**2).T@M_); p = C@((M_/w[:, None]**2).T@y); r = y - M_@p; x = max(0, mad(r)**2 - np.median(e**2))**.5; w0 = np.hypot(e, x); w = w0*np.maximum(1, abs(r)/w0/2.5)**.5
    return p, np.diag(C)**.5


g_ = T('gaia_positions.csv'); tp, y, e, a = [col(g_, k) for k in ('mjd_tcb', 'along_scan_mas', 'error_mas', 'scan_angle_deg')]; a = np.radians(a); F = np.zeros(len(tp)); FL = [(m, 1 - f0/f) for m, n, f, e in V[~qv]]
for i in range(len(tp)):
    if tp[i] > 57900: F[i] = V[abs(V[:, 0] - tp[i]).argmin(), 2]; F[i] = 1 - f0/F[i]
p, dp = fit(tp, y, e, a, F); off = []; X = T('comparison_positions.csv')
for s in sorted({r['source_id'] for r in X}):   # comparison sources: the visits nearest in date to ours are given our shares of added light
    r = [v for v in X if v['source_id'] == s]; t2, y2, e2, a2 = [col(r, k) for k in ('mjd_tcb', 'along_scan_mas', 'error_mas', 'scan_angle_deg')]; o = np.argsort(t2); t2, y2, e2, a2 = t2[o], y2[o], e2[o], np.radians(a2[o]); v2 = np.cumsum(np.r_[0, np.diff(t2) > 1]); vt = np.array([t2[v2 == i].mean() for i in np.unique(v2)]); F2 = np.zeros(len(t2)); used = set()
    for m, sh in FL:
        for i in np.argsort(abs(vt - m)):
            if i not in used: used.add(i); F2[v2 == i] = sh; break
    try: off.append(float(np.hypot(*fit(t2, y2, e2, a2, F2)[0][2:])))
    except np.linalg.LinAlgError: pass
x = np.linspace(0, Z, 2001); DC = 299792.458/70*np.trapezoid(1/np.sqrt(.3*(1 + x)**3 + .7), x); DL = DC*(1 + Z); pc = DC/(1 + Z)*1e6*np.pi/180/3600/1000
N['place'] = dict(passes=len(tp), flare_passes=int((F != 0).sum()), east_mas=[round(p[2], 1), round(dp[2], 1)], north_mas=[round(p[3], 1), round(dp[3], 1)], offset_mas=round(float(np.hypot(*p[2:])), 1), offset_pc=round(float(np.hypot(*p[2:])*pc)), parsec_per_mas=round(pc, 2),
                  comparison_sources=len(off), false_offset_median_mas=round(float(np.median(off)), 1), false_offset_95_percent_mas=round(float(np.percentile(off, 95)), 1), false_offsets_larger_than_ours=int(sum(v > np.hypot(*p[2:]) for v in off)))

# 6. Power (flat universe, H0 70, matter 0.3), on the first bright visit
add = N['temperature']['2017-08-02']['added_uJy']['G']; Tp = N['temperature']['2017-08-02']['K']; w = PB['G']/nm
AG = float(-2.5*np.log10(M['G'][abs(TT - Tp).argmin()]/((c/(nm*1e-9))**3/np.expm1(h*c/(nm*1e-9)*(1 + Z)/k_/Tp)*w).sum()*w.sum()))
N['power'] = dict(distance_Mpc=round(DL), dust_in_G_mag=round(AG, 2), absolute_G_AB=round(23.9 - 2.5*np.log10(add) - AG - 5*np.log10(DL*1e5) + 2.5*np.log10(1 + Z), 1))
sig = 5.6704e-5


def lum(f_G, temp):   # f_G in microjansky; whole black body
    To = temp/(1 + Z); nu = c/(nm*1e-9); Bn = 2*6.626e-27*nu**3/(2.998e10)**2/np.expm1(h*nu/k_/To); band = (Bn*10**(-.4*alam(nm))*w).sum()/w.sum(); om = f_G*1e-29/band; return 4*np.pi*(DL*3.0857e24)**2*om*sig*To**4/np.pi


N['power']['black_body_erg_s'] = {str(x): float('%.2g' % lum(add, x)) for x in (9000, 10000, 11000, 12000)}
tt = V[~qv, 0]; ff = V[~qv, 2] - f0; N['power']['energy_to_January_2020_erg_at_10000_K'] = float('%.2g' % (np.trapezoid([lum(v, 1e4) for v in ff], tt)*86400/(1 + Z)))

# 7. Gas lines in the DESI spectrum of April 2022: one Gaussian width and speed for all lines of a window, straight-line continuum, stellar absorption not removed
S = T('desi_spectrum.csv'); W, fl, iv = [col(S, k) for k in ('vacuum_wavelength_A', 'flux', 'inverse_variance')]; Lr = W/(1 + Z)


def lines(lo, hi, L):   # L: list of lists of (wavelength, weight) tied together
    k = (Lr > lo) & (Lr < hi) & (iv > 0); x, y, s = Lr[k], fl[k], iv[k]**-.5; best = None
    for v in np.arange(-150, 151, 10):
        for sg in np.arange(80, 401, 10):
            M_ = np.c_[np.ones(k.sum()), x - x.mean(), np.array([sum(wt*np.exp(-.5*((x - l*(1 + v/299792.458))/(l*sg/299792.458))**2)/(l*sg/299792.458)/2.5066 for l, wt in g) for g in L]).T]/s[:, None]
            p, *_ = np.linalg.lstsq(M_, y/s, rcond=None); X2 = ((y/s - M_@p)**2).sum()
            if best is None or X2 < best[0]: best = (X2, p, np.diag(np.linalg.inv(M_.T@M_))**.5, v, sg)
    return best


b1 = lines(6480, 6640, [[(6564.61, 1)], [(6585.27, 1), (6549.86, 1/3)]]); ha, n2 = b1[1][2:]; b2 = lines(6680, 6780, [[(6718.29, 1)], [(6732.67, 1)]]); b3 = lines(6270, 6340, [[(6302.05, 1)]])
N['galaxy_2022'] = {'H_alpha_width_A': round(ha/b1[1][0], 1), 'NII_to_H_alpha': round(n2/ha, 2), 'SII_to_H_alpha': round(b2[1][2:].sum()/ha, 2), 'OI_to_H_alpha': round(b3[1][2]/ha, 2)}
k = lambda lo, hi: (Lr > lo + 1.16) & (Lr < hi + 1.16) & (iv > 0); B_, R_, I_ = k(4041.6, 4081.5), k(4128.5, 4161.), k(4083.5, 4122.25); ct = fl[B_].mean() + (fl[R_].mean() - fl[B_].mean())*(Lr[I_] - Lr[B_].mean())/(Lr[R_].mean() - Lr[B_].mean()); dl = np.gradient(Lr)[I_]
N['galaxy_2022']['H_delta_absorption_A'] = [round(float(((1 - fl[I_]/ct)*dl).sum()), 1), round(float(((iv[I_]**-.5/ct*dl)**2).sum()**.5), 1)]
json.dump(N, open('numbers.json', 'w'), indent=1, default=float); csv.writer(open('series.csv', 'w'), lineterminator='\n').writerows([('series', 'mjd', 'number', 'value', 'error')] + SER); print(json.dumps(N, indent=1, default=float))
