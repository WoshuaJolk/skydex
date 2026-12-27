"""ASAS-SN light curves -> asassn_visits.csv and asassn_images.csv.
python photometry.py raw_folder   (raw_folder holds asassn_<star_id>.csv from fetch.sh; comps.csv is in this folder)

1. Every image gets a brightness offset: the weighted mean deviation of up to 55 comparison stars from their own usual
   brightness (separately per camera and field; each star's slow drift is removed).
2. The target is corrected with it; then the 0.3676-day wave of the pair (4 harmonics, with the light-travel delay of the
   outer orbit) and a running median over +/-30 days are removed. Points within 0.6 d of three possible eclipse dates
   are left out when the wave and the running median are made.
3. Images of one visit (same camera and field, gaps under 0.02 d) become one point: the median. Its error is the scatter of
   comparison stars brighter than G 12.75 on the same images, combined with 0.006 mag and rescaled to the target's own scatter.
4. Quality bits (https://asassn-v3.ifa.hawaii.edu/docs/flags.html). Images with a bad, saturated or negative pixel (1, 2, 16)
   are dropped. 'flagged' = 1 if an image of the visit was not marked good (4) or is among the shallowest tenth (4096).
   'images_default' and 'fainter_default' use only images that pass ASAS-SN's own default mask (0x617), which also hides
   the worst tenth in position fit (512) and in zero-point fit (1024).
"""
import sys, os, numpy as np, pandas as pd
from orbit import delay, P_IN, T_PAIR
RAW = sys.argv[1]; TARGET = 128090153; HARD = 1 | 2 | 16; SOFT = 4 | 4096; DEFAULT = 0x617
DATES = (2460063.0, 2460727.79, 2461392.58)
rsd = lambda x: 1.4826*np.median(np.abs(x-np.median(x)))

def load(star):
    d = pd.read_csv(f'{RAW}/asassn_{star}.csv', comment='#', usecols=['bjd', 'flux', 'flux_err', 'quality', 'detected', 'camera', 'image_num', 'field', 'band'])
    d = d[(d.detected == 1) & (d.flux > 0) & ((d.quality & HARD) == 0)].copy()
    d['m'] = -2.5*np.log10(d.flux); d['e'] = 1.0857*d.flux_err/d.flux
    d['key'] = d.camera+'|'+d.field; d['img'] = d.camera+d.image_num.astype(str)
    return d

comps = pd.read_csv('comps.csv'); parts = []
for c in comps.itertuples():
    if not os.path.exists(f'{RAW}/asassn_{c.star_id}.csv'): continue
    d = load(c.star_id); d['x'] = d.m-d.groupby('key').m.transform('median'); n = d.groupby('key').m.transform('size')
    d = d[(n > 40) & (d.x.abs() < .6)].sort_values(['key', 'bjd']); d['c'] = c.star_id; d['G'] = c.G
    parts.append(d[['img', 'bjd', 'key', 'c', 'G', 'x', 'e']])
O = pd.concat(parts, ignore_index=True); O['i'], names = pd.factorize(O.img); N = len(names)
O['ck'] = O.c.astype(str)+O.key; O = O.sort_values(['ck', 'bjd']).reset_index(drop=True); O['drift'] = 0.; O['s'] = .02; w = 1/(O.e**2+O.s**2)
for _ in range(4):
    y = (O.x-O.drift).values; off = np.bincount(O.i, w*y, N)/np.maximum(np.bincount(O.i, w, N), 1e-9)
    for _ in range(3):
        u = w*(np.abs(y-off[O.i]) < 3*np.hypot(O.e, O.s)); off = np.bincount(O.i, u*y, N)/np.maximum(np.bincount(O.i, u, N), 1e-9)
    O['r0'] = O.x.values-off[O.i]
    O['drift'] = O.groupby('ck').r0.transform(lambda s: s.rolling(61, center=True, min_periods=5).median()).values
    O['s'] = np.sqrt(np.maximum((O.r0-O.drift).groupby(O.ck).transform(rsd)**2, 1e-5)); w = 1/np.maximum(O.s**2, O.e**2)
O['r'] = O.x.values-O.drift.values-off[O.i]
chi = np.sqrt(np.bincount(O.i, u*O.r**2, N)/np.maximum(np.bincount(O.i, (u > 0)*1., N)-1, 1))
offe = np.sqrt(1/np.maximum(np.bincount(O.i, u, N), 1e-9))*np.maximum(chi, 1)
F = pd.DataFrame(dict(offset=off, offe=offe, ncomp=np.bincount(O.i, minlength=N)), index=names)
print('comparison stars', O.c.nunique(), 'images', N, 'median stars per image', F.ncomp.median())

d = load(TARGET).join(F, on='img'); d = d[(d.ncomp >= 6) & (d.offe < .03)]
d['y'] = d.m-d.offset; d['y'] -= d.groupby('key').y.transform('median'); d = d[d.y.abs() < .3].sort_values('bjd').reset_index(drop=True)
t = d.bjd.values; ph = 2*np.pi*(t-delay(t)-T_PAIR)/P_IN; wave = np.zeros(len(d)); trend = np.zeros(len(d)); ok = np.min([np.abs(t-c) for c in DATES], 0) >= .6
for _ in range(4):
    r = d.y.values-wave
    for k, i in d.groupby('key').groups.items():
        i = np.asarray(i); tt, rr, g = t[i], r[i], ok[i]; lo, hi = np.searchsorted(tt, tt-30.), np.searchsorted(tt, tt+30.)
        trend[i] = [np.median(rr[a:b][g[a:b]]) if g[a:b].sum() >= 9 else np.median(rr[g]) for a, b in zip(lo, hi)]
    for b in d.band.unique():
        i = np.where(d.band.values == b)[0]; z = (d.y.values-trend)[i]
        A = np.column_stack([f(n*ph[i]) for n in range(1, 5) for f in (np.cos, np.sin)]+[np.ones(len(i))]); c = np.zeros(A.shape[1])
        for _ in range(5): q = z-A@c; u = (np.abs(q) < 3.5*rsd(q)) & ok[i]; c = np.linalg.lstsq(A[u], z[u], rcond=None)[0]
        wave[i] = A[:, :-1]@c[:-1]
d['trend'], d['wave'] = trend, wave; d['r'] = d.y-trend-wave
d = d.sort_values(['key', 'bjd']); d['v'] = ((d.bjd.diff().abs() > .02) | (d.key != d.key.shift())).cumsum()

q = O[(O.G < 12.75) & (O.s < .03)].copy(); im = d.set_index('img').v; im = im[~im.index.duplicated()]
q = q[q.img.isin(im.index)]; q['v'] = q.img.map(im); cv = q.groupby(['v', 'c']).r.median(); fe = cv.groupby('v').agg(rsd); nn = cv.groupby('v').size()
g = d.groupby('v'); V = pd.DataFrame(dict(bjd_tdb=g.bjd.mean(), camera=g.camera.first(), field=g.field.first(), band=g.band.first(), images=g.size(),
    flagged=g.quality.agg(lambda x: int(np.any(x.values & SOFT))), fainter_mag=g.r.median(), fe=fe, nn=nn,
    images_default=g.quality.agg(lambda x: int(((x.values & DEFAULT) == 0).sum())), fainter_default=d[(d.quality & DEFAULT) == 0].groupby('v').r.median())); V = V[V.fe.notna() & (V.nn >= 8)]
z0 = np.hypot(V.fe, .006); far = np.min([np.abs(V.bjd_tdb-c) for c in DATES], 0) > .6; V['err_mag'] = z0*max(rsd((V.fainter_mag/z0)[far]), 1)
V = V.sort_values('bjd_tdb')
V[['bjd_tdb', 'camera', 'field', 'band', 'images', 'flagged', 'fainter_mag', 'err_mag', 'images_default', 'fainter_default']].round(dict(bjd_tdb=4, fainter_mag=4, err_mag=4, fainter_default=4)).to_csv('asassn_visits.csv', index=False)
near = np.min([np.abs(d.bjd-c) for c in DATES+(2461395.5, 2461398.5, 2460730.35)], 0) < 3.6
d[near].sort_values('bjd')[['bjd', 'camera', 'field', 'image_num', 'band', 'flux', 'flux_err', 'quality', 'offset', 'trend', 'wave', 'r']].rename(
    columns=dict(bjd='bjd_tdb', flux='flux_mJy', flux_err='flux_err_mJy', r='fainter_mag')).round(dict(offset=4, trend=4, wave=4, fainter_mag=4)).to_csv('asassn_images.csv', index=False)
print('visits', len(V), 'images listed', int(near.sum()))
