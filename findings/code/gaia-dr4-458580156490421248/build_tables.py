"""build_tables.py RAW OUT: cuts the small tables of this folder out of the raw public downloads (not needed to rebuild the numbers; measure.py needs only the tables).

RAW holds what we fetched: neo_*.csv (IRSA TAP, neowiser_p1bs_psd, all exposures within 0.1667 deg), allwise.csv (IRSA, allwise_p3as_psd), gaia_target.csv (Gaia DR4 epoch photometry),
ztf_target.csv (ZTF DR24 through SNAD), ztf_field.parquet (the same for 299 neighbours), alerce.json (ZTF alerts, ALeRCE), iphas2.tsv (VizieR II/321, 12 arcmin around the star), spx_phot.csv and spx_scene.csv (our scene-fit photometry on SPHEREx images)."""
import sys, glob, json, numpy as np, pandas as pd, polars as pl
from scipy.spatial import cKDTree
RAW, OUT = sys.argv[1:3]; RA, DE = 33.920606, 57.362563; CD = np.cos(np.radians(DE)); STAR = 458580156490421248
off = lambda d, r='ra', e='dec': ((d[r]-RA)*CD*3600, (d[e]-DE)*3600)

# 1. NEOWISE: every exposure of the star; visit means of the star and of the field stars
N = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(f'{RAW}/neo_y1.csv')+glob.glob(f'{RAW}/neo_f*.csv'))]).drop_duplicates(['mjd', 'ra', 'dec']); print('NEOWISE rows', len(N))
N['mm'] = N.moon_masked.astype(str).str.zfill(2); N = N[(N.qual_frame > 0) & (N.qi_fact > 0) & (N.saa_sep > 0) & (N.w1rchi2 < 5)].copy(); N['dx'], N['dy'] = off(N)
S = N[np.hypot(N.dx, N.dy) < 2.5].sort_values('mjd'); S[['mjd', 'dx', 'dy', 'w1mpro', 'w1sigmpro', 'w1flux', 'w1sigflux', 'w2mpro', 'w2sigmpro', 'w2flux', 'w2sigflux', 'mm', 'cc_flags']].round(4).to_csv(f'{OUT}/neowise_star.csv', index=False); print('exposures of the star', len(S))
edge = S.mjd.values[1:][np.diff(S.mjd) > 30]-15; N['visit'] = np.digitize(N.mjd, edge); nv = len(edge)+1
A = pd.read_csv(f'{RAW}/allwise.csv'); A['dx'], A['dy'] = off(A); A['sep'] = np.hypot(A.dx, A.dy); A = A[A.w1sigmpro.notna()].reset_index(drop=True)
d, j = cKDTree(A[['dx', 'dy']]).query(N[['dx', 'dy']]); N = N[d < 2.5].assign(s=j[d < 2.5]); ti = int(A.sep.idxmin())
for b, k in (('w1', 0), ('w2', 1)):
    M = N[N.mm.str[k] == '0'].groupby(['s', 'visit'])[b+'flux'].agg(['mean', 'size']); F = M['mean'].where(M['size'] >= 5).unstack('visit').reindex(columns=range(nv)); keep = [s for s in F.index if A.sep[s] < 600 and 13 < A.w1mpro[s] < 15.6 and F.loc[s].notna().sum() >= nv-1]
    F = F.loc[keep]; F.insert(0, 'w1mpro', A.w1mpro[keep]); F.insert(0, 'sep_arcsec', A.sep[keep].round(1)); F.insert(0, 'name', ['target' if s == ti else A.designation[s] for s in keep]); F.round(1).to_csv(f'{OUT}/neowise_field_{b}.csv', index=False); print(b, 'field stars', len(F)-1)

# 2. Gaia and ZTF
g = pd.read_csv(f'{RAW}/gaia_target.csv'); g = g[g.clean]; g['mjd'] = g.jd+55196.5; g[['mjd', 'gm', 'sg', 'bpm', 'sbp', 'rpm', 'srp']].round(4).rename(columns=dict(gm='G', sg='e_G', bpm='BP', sbp='e_BP', rpm='RP', srp='e_RP')).to_csv(f'{OUT}/gaia_star.csv', index=False)
z = pd.read_csv(f'{RAW}/ztf_target.csv'); z['field'] = z.oid.astype(str).str[:3]; z[['band', 'oid', 'mjd', 'mag', 'magerr']].sort_values(['band', 'mjd']).round(4).to_csv(f'{OUT}/ztf_star.csv', index=False)
q = pl.read_parquet(f'{RAW}/ztf_field.parquet').filter(pl.col('filterid') == 2).explode('hmjd', 'mag', 'magerr', 'clrcoeff', 'catflags').filter(pl.col('catflags') == 0).select('star', 'fieldid', 'hmjd', 'mag').to_pandas()
q = q[q.fieldid.isin([775, 776])]
# one curve per star: the two ZTF fields are tied by the median difference over common nights
q['night'] = np.floor(q.hmjd); p = q.groupby(['star', 'fieldid', 'night']).mag.median().unstack('fieldid'); d = (p[776]-p[775]).groupby('star').median(); q['m'] = q.mag-np.where(q.fieldid == 776, q.star.map(d).fillna(0), 0)
P = q.groupby(['star', 'night']).m.median().unstack('star').sort_index(); n = P.index.values; w = {'before_17_May_2019': n < 58620, 'Aug_to_Oct_2019': (n >= 58696) & (n < 58788), 'Sep_to_Oct_2024': (n >= 60554) & (n < 60615), 'Aug_to_Oct_2025': (n >= 60888) & (n < 60980)}
H = pd.DataFrame({'nights_before': P[w['before_17_May_2019']].notna().sum()} | {'r_'+k: P[v].median() for k, v in w.items()}); H['share_of_later_nights_over_0.3_mag_fainter'] = ((P[n > 58640]-H['r_before_17_May_2019']) > .3).sum()/P[n > 58640].notna().sum(); H['scatter_before'] = P[w['before_17_May_2019']].std()
H = H[H.nights_before >= 60]; H.index = ['target' if s == STAR else f'Gaia DR4 {s}' for s in H.index]; H.round(3).rename_axis('name').to_csv(f'{OUT}/ztf_field_r.csv'); print('ZTF field stars', len(H)-1)
a = pd.DataFrame(json.load(open(f'{RAW}/alerce.json'))['detections']).drop_duplicates(['mjd', 'fid']).sort_values('mjd'); a['band'] = a.fid.map({1: 'g', 2: 'r', 3: 'i'}); a[['band', 'mjd', 'magpsf', 'isdiffpos', 'magpsf_corr', 'sigmapsf_corr']].round(4).to_csv(f'{OUT}/ztf_alerts.csv', index=False); print('alerts', len(a))

# 3. IPHAS DR2: single stars with good r, i and H-alpha in either pointing
L = [l.rstrip('\n') for l in open(f'{RAW}/iphas2.tsv') if not l.startswith('#') and l.strip()]; c = L[0].split('\t'); D = pd.DataFrame([l.split('\t') for l in L[3:]], columns=c)
C = ['RAJ2000', 'DEJ2000', 'mergedClass', 'r', 'rErr', 'i', 'iErr', 'ha', 'haErr', 'r2', 'rErr2', 'i2', 'iErr2', 'ha2', 'haErr2']; D = D[C].apply(lambda s: pd.to_numeric(s.str.strip(), errors='coerce')); D['sep'] = np.hypot(*off(D, 'RAJ2000', 'DEJ2000')).round(2)
t = D.loc[D.sep.idxmin()]; k = ((D.r-D.i-(t.r-t.i)).abs() < .15) | ((D.r2-D.i2-(t.r2-t.i2)).abs() < .15); D[(D.mergedClass == -1) & k].sort_values('sep').to_csv(f'{OUT}/iphas_stars.csv', index=False); print('IPHAS stars', int(((D.mergedClass == -1) & k).sum()))

# 4. SPHEREx: the star and comparison stars within 1 mag in W1, 3.0-3.8 and 4.1-5.0 micron
O, E = pd.read_csv(f'{RAW}/spx_phot.csv'), pd.read_csv(f'{RAW}/spx_scene.csv', index_col=0); ti = int(E.sep.idxmin()); O['w1'], O['w2'] = E.w1mpro.reindex(O.i).values, E.w2mpro.reindex(O.i).values
O = O[O.lam.between(3.0, 3.8) | O.lam.between(4.1, 5.0)]; O = O[((O.w1-O.w1[O.i == ti].iloc[0]).abs() < 1)]; O['star'] = np.where(O.i == ti, 'target', O.i.astype(str)); O['epoch'] = np.select([O.mjd < 60950, O.mjd < 61150], ['2025 Aug', '2026 Jan-Feb'], '2026 Aug-Sep')
O[['star', 'mjd', 'lam', 'f', 'e', 'w1']].round(dict(mjd=1, lam=3, w1=2)).astype(dict(f=int, e=int)).to_csv(f'{OUT}/spherex.csv', index=False); print('SPHEREx', O.star.nunique()-1, 'comparison stars', len(O), O[O.star == 'target'].groupby('epoch').mjd.agg(['min', 'max', 'size']))
