"""Cuts the attached tables out of the raw public downloads (listed in README.md). Not needed to check the page: measure.py works from the tables.

    python build_tables.py RAW_FOLDER OUT_FOLDER

Stars: the target and every Gaia DR4 star within 20 arcmin whose G is within 0.7 mag and whose BP-RP is within 0.25 mag of the target's,
with no other Gaia star's light within 6 arcsec above 10% of its own. Reference brightness of each star = median of its Gaia visits in 2015 and 2016
(mean magnitude where a star has no visit data in our copy; column ref)."""
import sys, json, os, warnings
import numpy as np, pandas as pd
from scipy.spatial import cKDTree
RAW, OUT = sys.argv[1:3]; warnings.filterwarnings('ignore', 'Mean of empty|invalid value')
T = 4074003632489440384; RA, DE = 283.685004, -25.440899; C = np.cos(np.radians(DE))
xy = lambda ra, de: np.c_[(np.asarray(ra, float) - RA) * C * 3600, (np.asarray(de, float) - DE) * 3600]
num = lambda s: pd.to_numeric(s, errors='coerce').values


def tsv(f):                                   # VizieR tab-separated reply
    L = [l.rstrip('\n') for l in open(f'{RAW}/{f}') if not l.startswith('#') and l.strip()]; h = L[0].split('\t')
    d = pd.DataFrame([x for x in (l.split('\t') for l in L[1:]) if len(x) == len(h)], columns=h).map(str.strip)
    a, b = [c for c in h if c.startswith(('_RAJ', 'RAJ', 'RA_'))][0], [c for c in h if c.startswith(('_DEJ', 'DEJ', 'DE_'))][0]
    d['ra'], d['de'] = num(d[a]), num(d[b]); return d.dropna(subset=['ra', 'de']).reset_index(drop=True)


# --- Gaia: reference level, and the target's visits
g = pd.read_csv(f'{RAW}/gaia_cone.csv').set_index('source_id'); P = xy(g.ra, g.dec); g['x'], g['y'] = P.T
f = 10 ** (-.4 * g.phot_g_mean_mag.values); k = cKDTree(P); g['crowd'] = [(f[q].sum() - f[i]) / f[i] for i, q in enumerate(k.query_ball_point(P, 6.))]
e = pd.read_parquet(f'{RAW}/gaia_epochs.parquet'); e = e[(e.nobs >= 3) & ((e.tpf & 0xF800) == 0) & (e.nbad == 0) & (e.g > -2 ** 31)].copy()
e['yr'] = 2010 + (2700 + e.t / 864000) / 365.25
for c in ('g', 'bp', 'rp'): e[c] = np.where(e[c] == -2 ** 31, np.nan, e[c] / 1e4)
ref = e[(e.yr >= 2015) & (e.yr < 2017)].groupby('source_id')[['g', 'bp', 'rp']].median()
g['G'], g['BP'], g['RP'], g['ref'] = g.phot_g_mean_mag, g.phot_bp_mean_mag, g.phot_rp_mean_mag, 'mean'
i = ref.dropna().index.intersection(g.index); g.loc[i, ['G', 'BP', 'RP']] = ref.loc[i, ['g', 'bp', 'rp']].values; g.loc[i, 'ref'] = 'visits'
t = g.loc[T]; col = g.BP - g.RP; r = np.hypot(g.x, g.y)
s = g[(abs(g.G - t.G) < .7) & (abs(col - (t.BP - t.RP)) < .25) & (g.crowd < .1) & (r < 1200)]; s = pd.concat([s.loc[[T]], s.drop(T)]); print(len(s), 'stars')
o = s[['x', 'y', 'G', 'BP', 'RP', 'ref', 'crowd']].copy(); o[['x', 'y']] = o[['x', 'y']].round(1); o[['G', 'BP', 'RP', 'crowd']] = o[['G', 'BP', 'RP', 'crowd']].round(4)
v = e[e.source_id.isin(s.index)].copy(); v['visit'] = np.floor(v.yr * 365.25 / 2)          # visits of one or two days
q = v.groupby(['source_id', 'visit'])[['yr', 'g', 'bp', 'rp']].median().reset_index()
q['k'] = np.floor(q.yr * 4); q['dev'] = q.g - q.source_id.map(ref.g); nb = q[q.source_id != T].groupby('k').dev.agg(['median', 'size'])
w = q[q.source_id == T]; pd.DataFrame(dict(year=w.yr.round(4), G=w.g.round(4), BP=w.bp.round(4), RP=w.rp.round(4), neighbours_G=nb['median'].reindex(w.k).round(4).values, n_neighbours=nb['size'].reindex(w.k).values)).to_csv(f'{OUT}/gaia_visits.csv', index=False)
y = v.assign(Y=np.floor(v.yr).astype(int)).groupby(['source_id', 'Y']).g.median().unstack().round(4); y.columns = [f'G_{c}' for c in y.columns]; o = o.join(y)

# --- old plates and catalogues, matched to the stars within 1.8 arcsec after taking out the plate's own offset
X = s[['x', 'y']].values; pm = np.c_[s.pmra.fillna(0), s.pmdec.fillna(0)] / 1e3


def put(name, year, ra, de, mag):
    mag = np.asarray(mag, float); ok = np.isfinite(mag) & (abs(mag) < 50) & (mag != 0); Q = xy(ra, de)[ok]; m = mag[ok]; k = cKDTree(Q); Z = X + pm * (year - 2017.5); sh = np.zeros(2)
    for tol in (3., 1.8, 1.8):
        d, i = k.query(Z + sh, distance_upper_bound=tol); h = np.isfinite(d)
        sh = np.median(Q[i[h]] - Z[h], 0)
    d, i = k.query(Z + sh, distance_upper_bound=1.8); h = np.isfinite(d); c = np.full(len(s), np.nan); c[h] = m[i[h]]; o[name] = np.round(c, 3)
    print(f'{name:16s} {h.sum():4d} matched; target {o.loc[T, name]} at {d[0]:.2f} arcsec')


def sss(b):
    L = open(f'{RAW}/sss_{b}_all.tab').read().split('\n'); i = [k for k, l in enumerate(L) if l.startswith('--\t')][0]
    return pd.DataFrame([l.split('\t') for l in L[i + 1:] if l.count('\t') > 30], columns=[x.strip() for x in L[i - 1].split('\t')]).apply(pd.to_numeric, errors='coerce')


u = tsv('usnob.tsv')
for n, S, F, M, sv, fd in (('O_1950.53', 'B1S', 'B1f', 'B1mag', '0', '869'), ('E_1950.53', 'R1S', 'R1f', 'R1mag', '1', '869')): z = u[(u[S] == sv) & (u[F] == fd)]; put(n, 1950.53, z.ra, z.de, num(z[M]))
for b, fd, n, yr in (('J', 523, 'J_1974.55', 1974.55), ('J', 524, 'J_1976.40', 1976.4), ('I', 523, 'I_1980.52', 1980.52), ('E', 523, 'R_1984.66', 1984.66), ('I', 524, 'I_1987.74', 1987.74), ('R', 524, 'R_1991.61', 1991.61), ('R', 523, 'R_1992.42', 1992.42)):
    z = sss(b); z = z[(z.FLDNO == fd) & (z.BLEND >= 0)]; put(n, yr, z.ra, z.dec, z.PRFMAG / 1000.)
z = tsv('gsc23.tsv'); z = z[z.Epoch == '1997.326']; put('F_1997.33', 1997.33, z.ra, z.de, num(z.Fmag))
z = tsv('twomass.tsv'); z = z[z.Date == '1998-07-12']; put('2MASS_J_1998.53', 1998.53, z.ra, z.de, num(z.Jmag))
z = tsv('denis.tsv'); JD = num(z.ObsJD); JD = np.where(JD < 1e6, JD + 2400000, JD); z = z[abs(JD - 2451403.6285) < .5]; put('DENIS_I_1999.61', 1999.61, z.ra, z.de, num(z.Imag)); put('DENIS_J_1999.61', 1999.61, z.ra, z.de, num(z.Jmag))
z = tsv('ucac4.tsv'); put('UCAC_1999.48', 1999.48, z.ra, z.de, np.where(num(z['a.mag']) < 19, num(z['a.mag']), np.nan))
z = tsv('cmc15.tsv'); put('CMC15_mean', 2005., z.ra, z.de, num(z["r'mag"]))
q = tsv('spm4.tsv'); z = q[q.iv == '3']; put('SPM4_V', 2007., z.ra, z.de, num(z.Vmag)); z = q[q.ib == '2']; put('SPM4_B', 1969.4, z.ra, z.de, num(z.Bmag))     # B: first-epoch plates of several years, not used in any fit
z = tsv('vhs.tsv'); J = num(z.JMJD); jt = J[np.argmin(np.hypot(*xy(z.ra, z.de).T))]; print('VHS date of the target, MJD', jt); z = z[abs(J - jt) < .05]; put('VHS_J_2015.54', 2015.54, z.ra, z.de, num(z.Jap3))   # same exposure group as the target
o.index.name = 'source_id'; o.to_csv(f'{OUT}/stars_old.csv')

# --- Pan-STARRS: one column per band and season. ZTF: one per band and 60 days
d = pd.read_parquet(f'{RAW}/ps1det.parquet', columns=['filterID', 'obsTime', 'ra', 'dec', 'psfFlux', 'psfFluxErr', 'psfQfPerfect'], filters=[('psfFlux', '>', 5e-4), ('psfQfPerfect', '>', .85)])
k = cKDTree(X[np.hypot(*X.T) < 720]); ids = s.index.values[np.hypot(*X.T) < 720]; dd, ii = k.query(xy(d.ra, d.dec), distance_upper_bound=1.); h = np.isfinite(dd); d = d[h].assign(source_id=ids[ii[h]])
d['m'] = -2.5 * np.log10(d.psfFlux) + 8.9; d['yr'] = 2000 + (d.obsTime - 51544.5) / 365.25; d['b'] = d.filterID.map(dict(zip(range(1, 6), 'grizy'))); d['Y'] = np.floor(d.yr).astype(int)
w = d[d.source_id == T].groupby(['b', 'Y']).yr.agg(['median', 'size'])
a = d.groupby(['source_id', 'b', 'Y']).m.agg(['median', 'size']); a = a['median'].unstack(['b', 'Y']); a = a[[c for c in w.index]]; a.columns = [f'{b}_{w.loc[(b, Y), "median"]:.2f}' for b, Y in a.columns]
a = a.reindex([T] + [i for i in a.index if i != T]).round(4); a.to_csv(f'{OUT}/stars_panstarrs.csv'); print('Pan-STARRS', a.shape, w['size'].to_dict())
R = []
for fn in os.listdir(f'{RAW}/ztf'):
    for c in json.load(open(f'{RAW}/ztf/{fn}')).values(): m = c['meta']; R += [(int(fn[:-5]), m['filter'][1], m['fieldid'], m['rcid'], p['mjd'], p['mag'], p['magerr']) for p in c['lc']]
z = pd.DataFrame(R, columns=['source_id', 'b', 'field', 'rc', 'mjd', 'm', 'e']); z = z[(z.e < .06) & (z.b != 'i') & z.source_id.isin(s.index)]; z['yr'] = 2000 + (z.mjd - 51544.5) / 365.25; ch = z[z.source_id == T].groupby(['b', 'field', 'rc']).size(); print('ZTF channels of the target', ch.to_dict())
best = {b: ch[b].idxmax() for b in 'gr'}; z = z[[(f_, c) == best[b] for b, f_, c in zip(z.b, z.field, z.rc)]]; z['k'] = np.floor(z.yr * 6).astype(int)
w = z[z.source_id == T].groupby(['b', 'k']).yr.agg(['median', 'size']); w = w[w['size'] >= 3]; a = z.groupby(['source_id', 'b', 'k']).m.agg(['median', 'size']); a = a[a['size'] >= 3]['median'].unstack(['b', 'k'])[list(w.index)]
a.columns = [f'{b}_{w.loc[(b, k), "median"]:.3f}' for b, k in a.columns]; a = a.reindex([T] + [i for i in a.index if i != T]).round(4); a.to_csv(f'{OUT}/stars_ztf.csv'); print('ZTF', a.shape, best)
