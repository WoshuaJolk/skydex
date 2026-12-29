"""Cuts the small tables of this folder out of the raw survey replies (not attached; every source is named in README.md).
usage: python build_tables.py RAW_DIR SNAD_DIR PLATE_DIR      RAW_DIR: catalogue cones of 12 arcmin (ps1, sdss16, igaps, vphas .tsv from VizieR), gaia_cone.csv, gaia_epochs.csv,
ztf_target.csv (IRSA light curve), alerce_lc.json (ZTF alerts through ALeRCE); SNAD_DIR: ZTF light curves of comparison stars; PLATE_DIR: cones of 3 arcmin of USNO-B1.0 and GSC 2.3"""
import sys, json, gzip, glob, os
import numpy as np, pandas as pd
from scipy.spatial import cKDTree
RAW, SNAD, PLATE = sys.argv[1:4]; OUT = os.path.dirname(os.path.abspath(__file__)) + '/'
STAR = 3113613180915060352; R, D = 102.3585482, 0.5224790

def vizier(f):
    L = [l for l in open(f, errors='replace') if l[0] != '#' and l.strip()]; h = L[0].rstrip('\n').split('\t')
    return pd.DataFrame([[x.strip() for x in l.rstrip('\n').split('\t')] for l in L[3:]], columns=h)
xy = lambda a, d: np.c_[(a.astype(float) - R)*np.cos(np.radians(D))*3600, (d.astype(float) - D)*3600]

g = pd.read_csv(RAW + '/gaia_cone.csv').reset_index(drop=True); P = xy(g.ra, g.dec); tr = cKDTree(P); G = g.phot_g_mean_mag.values
g['alone'] = [not any(j != i and G[j] < G[i] + 2.5 for j in tr.query_ball_point(p, 4)) for i, p in enumerate(P)]
S0 = g.index[g.source_id == STAR][0]

def add(d, ra, de, cols, same=None):
    """nearest entry within 0.7 arcsec; same: column that must agree with the star's to 0.003 day (same exposure)"""
    q = xy(d[ra], d[de]); s, i = cKDTree(q).query(P); ok = s < .7
    for new, (c, t) in cols.items():
        v = pd.to_numeric(d[c], errors='coerce').values[i].astype(float); v[~ok] = np.nan
        if t:
            m = pd.to_numeric(d[t], errors='coerce').values[i].astype(float); m[~ok] = np.nan; v[~(abs(m - m[S0]) < .003)] = np.nan
            print(new, 'MJD %.4f' % m[S0], 'star', v[S0])
        g[new] = v
p = vizier(RAW + '/ps1.tsv'); add(p, 'RAJ2000', 'DEJ2000', {f'ps_{b}': (b + 'mag', None) for b in 'griz'} | {f'ps_{b}_scatter': (b + 'magStd', None) for b in 'gri'} | {f'ps_{b}_n': (f'o_{b}mag', None) for b in 'gri'})
s = vizier(RAW + '/sdss16.tsv'); s = s[s['mode'] == '1'].reset_index(drop=True); add(s, 'RA_ICRS', 'DE_ICRS', {f'sdss1998_{b}': (b + 'pmag', b + 'MJD') for b in 'griz'})
i = vizier(RAW + '/igaps.tsv'); add(i, 'RAJ2000', 'DEJ2000', {'igaps2007_r': ('rImag', 'MJDrI'), 'igaps2007_i': ('imag', 'MJDi'), 'igaps2007_ha': ('Hamag', 'MJDHa'), 'igaps2016_r': ('rUmag', 'MJDrU'), 'igaps2016_r2': ('rUmag2', 'MJDrU2'), 'igaps2016_g': ('gmag', 'MJDg')})
v = vizier(RAW + '/vphas.tsv')
for f, y in (('0034a', 'a'), ('0006b', 'b')):
    w = v[v.Field == f].reset_index(drop=True); add(w, 'RAJ2000', 'DEJ2000', {f'vphas_{y}_{n}': (c + 'mag', 'MJD' + c) for n, c in (('g', 'g'), ('r2', 'r2'), ('r', 'r'), ('i', 'i'), ('ha', 'Ha'))})
t = g.loc[S0]; gr, ri = g.ps_g - g.ps_r, g.ps_r - g.ps_i
k = g.alone & (abs(gr - gr[S0]) < .25) & (abs(ri - ri[S0]) < .15) & (abs(g.ps_r - t.ps_r) < 1.0) & (g.phot_g_mean_mag < 19.3); k[S0] = True
o = g[k].copy(); o.insert(0, 'star', (o.source_id == STAR).astype(int)); cols = ['source_id', 'star', 'ra', 'dec', 'phot_g_mean_mag'] + [c for c in o if c.startswith(('ps_', 'sdss', 'igaps', 'vphas'))]
o[cols].sort_values(['star', 'source_id'], ascending=[False, True]).round(5).to_csv(OUT + 'field_stars.csv', index=False); print(len(o) - 1, 'comparison stars')

e = pd.read_csv(RAW + '/gaia_epochs.csv'); e['year'] = 2000 + (e.jd - 2451545)/365.25; e = e[e.source_id.isin(o.source_id)]
e[e.source_id == STAR][['year', 'jd', 'G', 'BP', 'RP']].sort_values('jd').round({'year': 4, 'jd': 5}).to_csv(OUT + 'gaia_visits.csv', index=False)
e['half'] = np.floor(e.year*2)/2; h = e.groupby(['source_id', 'half']).agg(n=('G', 'size'), year=('year', 'mean'), G=('G', 'median'), BP=('BP', 'median'), RP=('RP', 'median')).reset_index()
h.round(4).to_csv(OUT + 'gaia_halfyears.csv', index=False); print(h.source_id.nunique() - 1, 'comparison stars with Gaia light curves')

z = pd.read_csv(RAW + '/ztf_target.csv'); z = z[z.catflags == 0]; z['band'] = z.filtercode.str[1]
z[['mjd', 'band', 'field', 'mag', 'magerr', 'clrcoeff']].sort_values('mjd').round({'mjd': 5, 'mag': 4, 'magerr': 4, 'clrcoeff': 4}).to_csv(OUT + 'ztf_release.csv', index=False)
a = pd.DataFrame(json.load(open(RAW + '/alerce_lc.json'))['detections']).sort_values('mjd').drop_duplicates(['mjd', 'fid']); a = a[a.magpsf_corr.notna()]
a['band'] = a.fid.map({1: 'g', 2: 'r'}); a['reference'] = -2.5*np.log10(10**(-.4*a.magpsf_corr) + 10**(-.4*a.magpsf)*np.where(a.isdiffpos.astype(int) > 0, -1, 1))
a[['mjd', 'band', 'isdiffpos', 'magpsf', 'sigmapsf', 'magpsf_corr', 'reference', 'ra', 'dec']].round({'mjd': 5, 'magpsf': 4, 'sigmapsf': 4, 'magpsf_corr': 4, 'reference': 4, 'ra': 6, 'dec': 6}).to_csv(OUT + 'ztf_alerts.csv', index=False)
C = []
for f in glob.glob(SNAD + '/*.json.gz'):
    sid = int(os.path.basename(f).split('.')[0]); m = g[g.source_id == sid]
    if not len(m) or not np.isfinite(m.ps_g.iloc[0] - m.ps_r.iloc[0]): continue
    c = m.ps_g.iloc[0] - m.ps_r.iloc[0]; c = dict(g=c, r=c, i=m.ps_r.iloc[0] - m.ps_i.iloc[0])          # ZTF's colour terms: g - r for g and r, r - i for i
    L = [(d['meta']['filter'][1], q['mjd'], q['mag'] + q['clrcoeff']*c[d['meta']['filter'][1]]) for d in json.load(gzip.open(f)).values() for q in d['lc']]
    L = pd.DataFrame(L, columns=['band', 'mjd', 'mag']); L['season'] = ((L.mjd - 58300)//365.25).astype(int) + 2018
    q = L.groupby(['band', 'season']).mag.agg(['size', 'median']).reset_index(); q['source_id'] = sid; q['ps'] = q.band.map({b: m['ps_' + b].iloc[0] for b in 'gri'}); C.append(q)
C = pd.concat(C); C[['source_id', 'band', 'season', 'size', 'median', 'ps']].rename(columns={'size': 'n', 'median': 'mag_ps_scale', 'ps': 'panstarrs'}).round(4).to_csv(OUT + 'ztf_comparison_seasons.csv', index=False); print(C.source_id.nunique(), 'comparison stars with ZTF light curves')

# photographic plates: red Palomar plate of 1955 (USNO-B1.0, R1) and red plate of 1991 (GSC 2.3, F)
g['r1955'] = g['r1991'] = np.nan
b = vizier(PLATE + '/I_284_out_180.tsv'); add(b, 'RAJ2000', 'DEJ2000', {'r1955': ('R1mag', None)}); c = vizier(PLATE + '/I_305_out_180.tsv'); add(c, 'RAJ2000', 'DEJ2000', {'r1991': ('Fmag', None)})
w = g[(g.r1955.notna() | g.r1991.notna()) & g.ps_g.notna() & g.ps_r.notna() & (abs(gr - gr[S0]) < .4) & (abs(g.ps_r - t.ps_r) < 1.0)]; w = w.assign(star=(w.source_id == STAR).astype(int)); w[['source_id', 'star', 'ps_g', 'ps_r', 'r1955', 'r1991']].round(4).to_csv(OUT + 'plates.csv', index=False); print(len(w) - 1, 'stars on the plates')
