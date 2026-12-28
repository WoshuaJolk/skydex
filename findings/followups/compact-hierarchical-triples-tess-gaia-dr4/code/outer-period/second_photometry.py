"""Second, separately written reduction of the ASAS-SN files: python second_photometry.py raw_folder -> second_visits.csv  (numpy, pandas)
Differences from photometry.py: one image offset = weighted median of the comparison stars (not a clipped mean); the pair's wave is a
smoothed median in 40 phase bins (not harmonics); the error of a visit is the scatter of the comparison stars brighter than G 12.75,
measured on exactly the same images."""
import sys, os, numpy as np, pandas as pd
from orbit import delay, P_IN, T_PAIR
RAW = sys.argv[1]; TARGET = 128090153; LEFT_OUT = (2460063.0, 2460727.83, 2460730.32, 2460731.83, 2461392.58, 2461397.67, 2461400.62)   # dates discussed, not used for wave and trend
comps = pd.read_csv('comps.csv'); G = dict(zip(comps.star_id, comps.G))
def load(s):
    d = pd.read_csv(f'{RAW}/asassn_{s}.csv', comment='#'); d = d[(d.detected == 1) & (d.flux > 0) & ((d.quality & 19) == 0)].copy(); d['s'] = s; d['m'] = -2.5*np.log10(d.flux)
    d['key'] = d.camera+'|'+d.field; d['img'] = d.camera+d.image_num.astype(str); return d[['s', 'bjd', 'm', 'quality', 'key', 'camera', 'band', 'img']]
D = pd.concat([load(s) for s in [TARGET]+comps.star_id.tolist() if os.path.exists(f'{RAW}/asassn_{s}.csv')], ignore_index=True).drop_duplicates(['s', 'img', 'key'])
D['x'] = D.m-D.groupby(['s', 'key']).m.transform('median'); n = D.groupby(['s', 'key']).x.transform('size'); D = D[(n > 40) & (D.x.abs() < .5)].sort_values(['s', 'key', 'bjd']).reset_index(drop=True)
C = D[D.s != TARGET].copy(); C['w'] = C.s.map(lambda s: 1/(.008**2+(.012*10**(.3*(G[s]-12)))**2)); C['base'] = 0.
def middle(g): o = np.argsort(g.z.values); w = g.w.values[o].cumsum(); return g.z.values[o][np.searchsorted(w, w[-1]/2)]
def running(t, v, ok, h=30.):
    lo, hi = np.searchsorted(t, t-h), np.searchsorted(t, t+h); out = np.full(len(t), np.nan)
    for i, (a, b) in enumerate(zip(lo, hi)):
        k = ok[a:b]
        if k.sum() >= 8: out[i] = np.median(v[a:b][k])
    return np.where(np.isnan(out), np.median(v[ok]) if ok.any() else 0, out)
for _ in range(3):
    C['z'] = C.x-C.base; off = C.sort_values(['img', 'z']).groupby('img').apply(middle, include_groups=False); C['off'] = C.img.map(off); r = (C.x-C.off).values; b = np.zeros(len(C))
    for ix in C.groupby(['s', 'key']).indices.values(): ix = ix[np.argsort(C.bjd.values[ix])]; b[ix] = running(C.bjd.values[ix], r[ix], np.ones(len(ix), bool))
    C['base'] = b
C['r'] = C.x-C.off-C.base; T = D[D.s == TARGET].copy(); T['off'] = T.img.map(off); T['nc'] = T.img.map(C.groupby('img').size()); T = T[(T.nc >= 6) & T.off.notna()].sort_values('bjd').reset_index(drop=True)
y = (T.x-T.off).values; t = T.bjd.values; ph = ((t-delay(t)-T_PAIR)/P_IN) % 1; use = np.min([np.abs(t-c) for c in LEFT_OUT], 0) > .6; wave = np.zeros(len(T)); base = np.zeros(len(T))
for _ in range(6):
    for ix in T.groupby('key').indices.values(): base[ix] = running(t[ix], (y-wave)[ix], use[ix])
    v = y-base
    for band in T.band.unique():
        q = (T.band == band).values; k = (ph*40).astype(int); m = np.array([np.median(v[q & use & (k == j)]) for j in range(40)]); m -= m.mean(); m = np.convolve(np.r_[m[-2:], m, m[:2]], [.1, .2, .4, .2, .1], 'valid')
        wave[q] = np.interp(ph[q], (np.arange(-1, 41)+.5)/40, np.r_[m[-1], m, m[0]])
T['r'] = y-wave-base; T = T[T.r.abs() < .3].sort_values(['key', 'bjd']); g = T.groupby(((T.bjd.diff().abs() > .02) | (T.key != T.key.shift())).cumsum())
V = pd.DataFrame(dict(bjd_tdb=g.bjd.mean(), camera=g.camera.first(), band=g.band.first(), images=g.size(), flags=g.quality.agg(lambda x: np.bitwise_or.reduce(x.values)), fainter_mag=g.r.median(), img=g.img.agg(list)))
back = {i: k for k, L in V.img.items() for i in L}; b = C[(C.s.map(G) < 12.75) & C.img.isin(back)].copy(); b['v'] = b.img.map(back); m = b.groupby(['v', 's']).r.median().reset_index()
V['comp_scatter'] = m.groupby('v').r.agg(lambda x: 1.4826*np.median(np.abs(x-np.median(x)))); V = V.sort_values('bjd_tdb').drop(columns='img')
V.round(dict(bjd_tdb=4, fainter_mag=4, comp_scatter=4)).to_csv('second_visits.csv', index=False); print('visits', len(V))
