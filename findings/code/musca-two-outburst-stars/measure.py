"""Prints every measured number on the page from the tables in this folder, and writes numbers.json.
Star A = Gaia DR4 5861822978284643328, star B = Gaia DR4 5861099430867828608."""
import json, warnings
from datetime import datetime, timedelta
import numpy as np, pandas as pd
warnings.filterwarnings('ignore')
OUT = {}
def put(k, v): OUT[k] = v; print(f'{k}: {v}')
date = lambda m: (datetime(1858, 11, 17) + timedelta(days=float(m))).strftime('%Y-%m-%d')
mjd = lambda s: (datetime.strptime(s, '%Y-%m-%d') - datetime(1858, 11, 17)).days
flux = lambda m: 10**(-.4*np.asarray(m, float)); mag = lambda f: float(-2.5*np.log10(f))
def nights(d, c, gap):
    d = d.sort_values('mjd'); return d.groupby((d.mjd.diff() > gap).cumsum()).agg(mjd=('mjd', 'mean'), m=(c, 'median'))

# ---------- Gaia G ----------
g = pd.read_csv('gaia.csv'); G = {k: nights(g[g.star == k], 'G', 1.) for k in 'AB'}
def at(k, day): n = G[k]; r = n.iloc[(n.mjd - mjd(day)).abs().argmin()]; return f'{r.m:.2f} on {date(r.mjd)}'
sel = lambda k, a, b: g[(g.star == k) & g.mjd.between(mjd(a), mjd(b))]
A0 = sel('A', '2017-03-20', '2020-02-01').G; B0 = sel('B', '2014-01-01', '2017-02-01').G; B1 = sel('B', '2018-02-01', '2020-02-01').G
put('A at rest, G median (scatter), March 2017 to January 2020', f'{A0.median():.2f} ({A0.std():.2f})')
for d in ('2014-08-27', '2015-02-28', '2015-07-19', '2015-08-19', '2015-09-27', '2016-03-11', '2016-08-02', '2016-10-09'): put(f'A Gaia near {d}', at('A', d))
put('A brightest night above rest, mag and factor', f'{A0.median()-G["A"].m.min():.2f}, {10**(.4*(A0.median()-G["A"].m.min())):.0f} times')
put('A below rest on 2015-09-27 and 2016-10-09, mag', [round(float(G['A'].iloc[(G['A'].mjd-mjd(d)).abs().argmin()].m-A0.median()), 2) for d in ('2015-09-27', '2016-10-09')])
put('B before, G median (scatter)', f'{B0.median():.2f} ({B0.std():.2f})')
for d in ('2017-01-26', '2017-03-23', '2017-05-11', '2017-09-10', '2017-10-22', '2017-11-02', '2017-12-15'): put(f'B Gaia near {d}', at('B', d))
put('B brightest night above the level before, mag and factor', f'{B0.median()-G["B"].m.min():.2f}, {10**(.4*(B0.median()-G["B"].m.min())):.0f} times')
put('B after, February 2018 to January 2020, G median (scatter) and gain', f'{B1.median():.2f} ({B1.std():.2f}), {B0.median()-B1.median():.2f} mag brighter than before (from the means {B0.mean()-B1.mean():.2f})')
c = pd.read_csv('gaia_comparison.csv')
for k, a, b in (('A', '2014-08-01', '2015-08-01'), ('B', '2017-03-01', '2017-10-01')):
    x = c[c.star == k]; q = x.mjd.between(mjd(a), mjd(b)); s = x[q].groupby('source_id').G.median() - x[~q].groupby('source_id').G.median()
    put(f'Gaia comparison stars of {k}: number, largest change in the outburst', f'{len(s)}, {s.abs().max():.3f} mag')

x = pd.read_csv('gaia_close_neighbour_starA.csv'); put('star 1.4 arcsec from A: visits, G median (scatter)', f'{len(x)}, {x.G.median():.2f} ({x.G.std():.2f})')
for d in ('2015-09-27', '2016-10-09'): put(f'star 1.4 arcsec from A, G on {d}', ', '.join(f'{v:.2f}' for v in x[(x.mjd - mjd(d)).between(0, 1)].G))

# ---------- VISTA Ks ----------
v = VIS = pd.read_csv('vista_ks.csv').rename(columns=dict(mjdobs='mjd'))
for k, rest, day in (('A', ('2010-01-01', '2013-12-31'), '2015-04-03'), ('B', ('2010-01-01', '2016-12-31'), '2017-06-24')):
    n = nights(v[(v.star == k) & (v.what == 'star')], 'mag', .7); r = n[n.mjd.between(mjd(rest[0]), mjd(rest[1]))].m; b = n.iloc[(n.mjd - mjd(day)).abs().argmin()]
    put(f'{k} Ks before: median, range', f'{r.median():.2f}, {r.min():.2f} to {r.max():.2f}'); put(f'{k} Ks in the outburst', f'{b.m:.2f} on {date(b.mjd)}, {r.median()-b.m:.1f} mag brighter')
    a = n[n.mjd > mjd('2018-01-01')].m; put(f'{k} Ks 2018 and 2019: median, range', f'{a.median():.2f}, {a.min():.2f} to {a.max():.2f}')
    x = v[(v.star == k) & (v.what == 'neighbour')]; x = x.assign(d=x.mag - x.groupby('sourceid').mag.transform('median')); s = x[(x.mjd - b.mjd).abs() < .5].groupby('sourceid').d.median()
    put(f'{k} VISTA neighbours that night: number, median and largest change', f'{len(s)}, {s.median():.2f}, {s.abs().max():.2f}')

# ---------- NEOWISE ----------
w = pd.read_csv('neowise.csv'); w['s'] = np.hypot(w.dx, w.dy); a = w[(w.star == 'A') & (w.s < 3)].sort_values('mjd'); a['e'] = (a.mjd.diff() > 20).cumsum(); a = a.groupby('e').agg(mjd=('mjd', 'mean'), W1=('w1mpro', 'median'), W2=('w2mpro', 'median')); NEO_A = a
for r in a[a.mjd < mjd('2017-03-01')].itertuples(): put(f'A NEOWISE {date(r.mjd)}', f'W1 {r.W1:.2f}, W2 {r.W2:.2f}, W1-W2 {r.W1-r.W2:.2f}')
r = a[a.mjd.between(mjd('2017-01-01'), mjd('2022-12-31'))]; put('A NEOWISE 2017 to 2022 (blended with a neighbour): W1, W2 median, W2 range', f'{r.W1.median():.2f}, {r.W2.median():.2f}, {r.W2.min():.2f} to {r.W2.max():.2f}')
b = w[w.star == 'B'].sort_values('mjd'); b['e'] = (b.mjd.diff() > 20).cumsum(); b = b.groupby('e').agg(mjd=('mjd', 'mean'), W1=('w1mpro', 'median'), W2=('w2mpro', 'median'), dx=('dx', 'median'), dy=('dy', 'median'))
q = b[b.mjd < mjd('2017-03-01')]; o = b.iloc[(b.mjd - mjd('2017-07-19')).abs().argmin()]; e = [mag(flux(o[z]) - flux(q[z].median())) for z in ('W1', 'W2')]
put('B NEOWISE July 2017: pair brighter by (W1, W2), light centre moved towards B by', f'{q.W1.median()-o.W1:.2f}, {q.W2.median()-o.W2:.2f} mag, {np.hypot(q.dx.median(), q.dy.median())-np.hypot(o.dx, o.dy):.1f} arcsec'); NEO_B = (o.mjd, e[1]); put('B extra light in July 2017', f'W1 {e[0]:.1f}, W2 {e[1]:.1f}, W1-W2 {e[0]-e[1]:.2f}')
n = pd.read_csv('neowise_detections_starA.csv'); early = n.mjd.between(mjd('2017-01-01'), mjd('2022-08-01')); late = n.mjd > mjd('2022-08-01')
for z in ('star_A', 'neighbour_1', 'neighbour_2'): put(f'NEOWISE exposures that detected {z}, 2017 to July 2022 and later', f'{n[early][z].sum()} of {n[early].exposures.sum()} ({100*n[early][z].sum()/n[early].exposures.sum():.0f}%), {n[late][z].sum()} of {n[late].exposures.sum()} ({100*n[late][z].sum()/n[late].exposures.sum():.0f}%)')
bb = lambda T: 2.5*np.log10(309.5/171.8) - 2.5*np.log10((4.603/3.353)**3*np.expm1(14388/4.603/T)/np.expm1(14388/3.353/T)); put('W1-W2 of a black body of 900 and 1000 K', f'{bb(900):.2f}, {bb(1000):.2f}')

# ---------- DECam and SkyMapper ----------
DEC = pd.read_csv('decam.csv'); m = lambda k, f, a, b: DEC[(DEC.star == k) & (DEC['filter'] == f) & DEC.mjd.between(mjd(a), mjd(b)+1)].mag_auto
put('A DECam r, 2013-03 to 2014-05-12: range', f"{m('A','r','2013-01-01','2014-05-31').min():.2f} to {m('A','r','2013-01-01','2014-05-31').max():.2f}"); put('A DECam r, March 2016: median', f"{m('A','r','2016-03-01','2016-03-31').median():.2f}")
put('B DECam r, 2013 to 2017-01-21: range', f"{m('B','r','2013-01-01','2017-01-31').min():.2f} to {m('B','r','2013-01-01','2017-01-31').max():.2f}"); put('B DECam g, March 2016: range', f"{m('B','g','2016-03-01','2016-03-31').min():.2f} to {m('B','g','2016-03-01','2016-03-31').max():.2f}")
put('B DECam g, 2017-04-21 and 2017-04-28', f"{m('B','g','2017-04-20','2017-04-21').mean():.2f}, {m('B','g','2017-04-27','2017-04-28').mean():.2f}")
s = pd.read_csv('skymapper.csv').query('mjd<57092'); put('A SkyMapper 2015-03-09', ', '.join(f'{x["filter"]} {x.mag_psf:.2f}' for _, x in s.iterrows()))

# ---------- lines in Gaia's red low-resolution spectra ----------
wl = pd.read_csv('wavelengths.csv'); U = wl['sample'].values; nm = wl.wavelength_nm.values; S = [f's{u:.1f}' for u in U]; use = (U >= 10) & (U <= 47); o_ = np.argsort(nm); up = lambda x: np.interp(x, nm[o_], U[o_]); X = (U - 28.5)/18.5
bump = lambda x: np.exp(-.5*((U - up(x))/1.35)**2)
def lines(spec, ref, deg=3):
    """equivalent widths in angstroms (positive = emission) of H-alpha and of the three calcium lines together: spectrum = ordinary-star spectrum x polynomial + bumps"""
    M = np.stack([ref*X**p for p in range(deg+1)] + [bump(656.46), bump(850.04)+bump(854.44)+bump(866.45)], 1); q = use & np.isfinite(spec) & np.isfinite(ref); k = np.linalg.lstsq(M[q], spec[q], rcond=None)[0]; cont = M[:, :deg+1] @ k[:deg+1]
    return np.array([a*n*1.35*np.sqrt(2*np.pi)/np.interp(up(x), U, cont)*abs(np.interp(up(x)+.5, U, nm)-np.interp(up(x)-.5, U, nm))*10 for x, a, n in ((656.46, k[-2], 1), (857., k[-1], 3))])
def stack(F):
    a = np.nanmedian(F, 0)
    if len(F) < 5: return a
    t = np.nansum(abs(F-a)[:, use], 1); return np.nanmedian(F[t <= 3*np.median(t)], 0)
V = pd.read_csv('spectra_visits.csv'); C = pd.read_csv('spectra_controls.csv'); REF = {}
for st in ('bright', 'faint'):
    x = C[C.set == st][S].values.astype(float); REF[st] = np.nanmedian(x, 0); e = np.array([lines(x[i], np.nanmedian(np.delete(x, i, 0), 0)) for i in range(len(x))]); put(f'lines of {len(x)} ordinary stars ({st}): largest H-alpha, largest calcium', f'{e[:,0].max():.0f}, {e[:,1].max():.0f} A')
rng = np.random.default_rng(1); rng2 = np.random.default_rng(2); BURST = []
def centre(spec, ref):
    """wavelength (630 to 700 nm) at which one bump of free place fits best; the calcium bumps are fitted along"""
    best = (np.inf, np.nan)
    for x in np.arange(630, 700, 1.):
        M = np.stack([ref*X**p for p in range(4)] + [bump(x), bump(850.04)+bump(854.44)+bump(866.45)], 1); k = np.linalg.lstsq(M[use], spec[use], rcond=None)[0]; r = ((spec - M @ k)[use]**2).sum()
        if k[4] > 0 and r < best[0]: best = (r, x)
    return best[1]
def straight(spec, ref, lo, hi):
    """H-alpha equivalent width above a straight line through the ratio to the ordinary star on both sides (lo, hi = ranges in nm)"""
    r = spec/ref; c = ((nm > lo[0]) & (nm < lo[1])) | ((nm > hi[0]) & (nm < hi[1])); k = np.polyfit(nm[c], r[c], 1); w = (nm > lo[1]) & (nm < hi[0]); j = np.argsort(nm[w]); x = nm[w][j]; y = (r[w]/np.polyval(k, nm[w]) - 1)[j]; return ((y[1:]+y[:-1])/2*np.diff(x)).sum()*10
for k, l, a, b, st in (('A', 'August 2014 to February 2015', '2014-08-01', '2015-03-15', 'bright'), ('A', 'April to July 2015', '2015-03-15', '2015-08-01', 'bright'), ('A', 'March to May 2016', '2016-03-01', '2016-06-01', 'bright'), ('A', 'at rest', '2017-03-20', '2020-02-01', 'faint'),
                       ('B', 'before', '2014-01-01', '2017-02-01', 'faint'), ('B', 'March to June 2017', '2017-03-01', '2017-06-30', 'bright'), ('B', 'July to September 2017', '2017-07-01', '2017-09-30', 'bright'), ('B', 'after', '2018-01-10', '2020-02-01', 'faint')):
    F = V[(V.star == k) & V.mjd.between(mjd(a), mjd(b))][S].values.astype(float); h = lines(stack(F), REF[st]); e = np.nanstd([lines(stack(F[rng.integers(0, len(F), len(F))]), REF[st]) for _ in range(300)], 0)
    put(f'{k} lines, {l} ({len(F)} visits)', f'H-alpha {h[0]:.0f} +- {e[0]:.0f}, calcium {h[1]:.0f} +- {e[1]:.0f} A'); BURST.append((k, l, *h))
    if st == 'bright':
        f = stack(F); c = [centre(stack(F[rng2.integers(0, len(F), len(F))]), REF[st]) for _ in range(100)]; v = [lines(f, REF[st], d)[0] for d in (1, 2, 3, 4, 5)] + [straight(f, REF[st], *w) for w in (((620, 640), (680, 705)), ((625, 642), (672, 690)), ((610, 640), (675, 720)))]
        put(f'{k} H-alpha, {l}: centre of a free bump (the line is at 656 nm); strength with eight ways to draw the continuum', f'{centre(f, REF[st]):.0f} +- {np.nanstd(c):.0f} nm; {min(v):.0f} to {max(v):.0f} A')
K = pd.read_csv('spectra_known.csv')
for _, r in K[K.kind == 'young'].iterrows(): h = lines(r[S].values.astype(float), REF['bright']); put(f'known young star {r["name"]}, entry {str(r.gaia_dr4)[-4:]}, {int(r.year)}', f'red flux {r.red_flux:.0f}, H-alpha {h[0]:.0f}, calcium {h[1]:.0f} A')
h = np.array([lines(r[S].values.astype(float), REF['bright']) for _, r in K[K.kind == 'cataclysmic'].iterrows()]); put(f'{len(h)} known cataclysmic variables: largest calcium, calcium/H-alpha median and largest', f'{h[:,1].max():.0f} A, {np.median(h[:,1]/h[:,0]):.2f}, {(h[:,1]/h[:,0]).max():.2f}')
put('calcium/H-alpha in the outbursts', ', '.join(f'{k} {l}: {c/a:.1f}' for k, l, a, c in BURST if l not in ('at rest', 'before', 'after')))

# ---------- H-alpha image of star B, April 2014 (VPHAS+) ----------
p = pd.read_csv('vphas_starB_field.csv'); x = p.r - p.i; y = p.r - p.ha; q = ~p.is_star_B; k = np.polyfit(x[q], y[q], 1)
for _ in range(5): r = y - np.polyval(k, x); z = q & (abs(r) < 4*1.4826*np.median(abs(r[q]))); k = np.polyfit(x[z], y[z], 1)
r = y - np.polyval(k, x); put('B H-alpha excess in April 2014 against field stars', f'{r[~q].iloc[0]:.2f} mag; largest of {q.sum()} others {r[q].max():.2f}')

# ---------- distance and brightness ----------
ra, de = np.radians([192.126326, 189.172262]), np.radians([-64.831956, -64.842793]); put('A and B: separation on the sky, degrees', f'{np.degrees(np.arccos(np.sin(de).prod() + np.cos(de).prod()*np.cos(ra[0]-ra[1]))):.2f}')
KS = dict(A=14.76, B=15.07)
for k, plx, err in (('A, DR4', .5307, .0903), ('B, DR4', .5002, .1117)):
    dd = [1/(plx+.046+s*err) for s in (1, 0, -1)]; put(f'{k}: distance (kpc) with the catalogue bias of -0.046 mas removed', ' / '.join(f'{z:.2f}' for z in dd)); put(f'{k}: absolute Ks at rest', ' / '.join(f'{KS[k[0]]-5*np.log10(z*100):.1f}' for z in dd))
dd = [1/(.7524+.030+s*.0901) for s in (1, 0, -1)]; put('A, older DR3 parallax 0.752 +- 0.090: distance (kpc) with the bias of -0.030 mas (Lindegren et al. 2021) removed', ' / '.join(f'{z:.2f}' for z in dd))
put('absolute G at the brightest, no dust, at 1.1 and 2.3 kpc', f"A {G['A'].m.min()-5*np.log10(110):.1f} to {G['A'].m.min()-5*np.log10(206):.1f}, B {G['B'].m.min()-5*np.log10(152):.1f} to {G['B'].m.min()-5*np.log10(230):.1f}")
put('common red giant (clump, absolute Ks -1.61, Hawkins et al. 2017) against the brighter case here (absolute Ks 3.2, less 0.4 mag of dust): times brighter', f'{10**(.4*(3.2-.4+1.61)):.0f}')
put('faint nova (absolute magnitude -5) against the brightest case here (absolute G 4.1, less 3 mag of dust): times brighter', f'{10**(.4*(4.1-3+5)):.0f}')
json.dump(OUT, open('numbers.json', 'w'), indent=1)
