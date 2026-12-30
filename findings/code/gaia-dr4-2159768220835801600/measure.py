"""Prints every number on the page from the tables in this folder.  uv run --with numpy,pandas python measure.py"""
import json, os
import numpy as np, pandas as pd
H = os.path.dirname(os.path.abspath(__file__)) + '/'; out = {}
A, B = 58492, 58617                      # MJD of the first and last faint ZTF night: 9 January and 14 May 2019
QUIET = lambda t: (t < 58477) | (t >= 58618)
date = lambda n: str(pd.Timestamp('1858-11-17') + pd.Timedelta(days=int(n)))[:10]
mad = lambda v: 1.4826 * np.median(np.abs(v - np.median(v)))


def plain(v): return [plain(x) for x in v] if isinstance(v, (list, tuple)) else v.item() if hasattr(v, 'item') else v
def say(k, v): out[k] = plain(v); print(f'{k}: {out[k]}')


def nights(d, val, err):
    d = d.assign(n=np.floor(d.mjd).astype(int), w=1 / d[err] ** 2); d['wv'] = d.w * d[val]
    g = d.groupby(['n', 'band']).agg(w=('w', 'sum'), wv=('wv', 'sum'), k=('w', 'size'), t=('mjd', 'mean')).reset_index(); g['f'] = g.wv / g.w; g['e'] = g.w ** -.5; return g


# 1. Images: a faint night is 0.10 mag (8.8 percent) or more below normal, at 4 sigma, in at least one colour
im = nights(pd.read_csv(H + 'ztf_images.csv'), 'flux', 'err'); LIM = 10 ** -.04
im['low'] = (im.f < LIM) & (1 - im.f > 4 * im.e); s = im[(im.n >= A) & (im.n <= B)]; low = sorted(im[im.low].n.unique())
say('images: faint nights', [date(n) for n in low]); say('images: nights measured after 14 May', int(im[im.n > B].n.nunique()))
print(im[im.n.isin(low)].assign(date=lambda x: x.n.map(date), percent_lost=lambda x: (100 * (1 - x.f)).round(1), err=lambda x: (100 * x.e).round(1))[['date', 'band', 'k', 'percent_lost', 'err']].to_string(index=False))
c = pd.read_csv(H + 'ztf_images_controls.csv'); ce = pd.read_csv(H + 'ztf_images_controls_err.csv'); ids = c.columns[4:]
F = c[ids].to_numpy(float) / 1000; E = ce[ids].to_numpy(float) / 1000; k = np.isfinite(F) & (c.mjd.to_numpy() < B + 1)[:, None] & (E < .08)
say('images: comparison stars', len(ids)); say('images: their single values in the season, and how many look like a dip', [int(k.sum()), int((k & (F < LIM) & (1 - F > 4 * E)).sum())])
raw = pd.read_csv(H + 'ztf_images.csv'); r = raw[np.floor(raw.mjd).isin(low) & (raw.seeing < 4)]; say('images: median of the comparison stars on faint nights, range', [round(r.comp_median.min(), 3), round(r.comp_median.max(), 3)])

for d in (13, 14, 15):
    a = im[im.n == B - 14 + d].set_index('band').loc['r']; say(f'images: {d} May 2019, r, percent of normal light, error, images', [round(100 * a.f, 1), round(100 * a.e, 1), int(a.k)])
two = im[im.n.isin(low)].pivot(index='n', columns='band', values=['f', 'e']); two = two[two.f.g.notna() & two.f.r.notna()]; x = 100 * (two.f.r - two.f.g); e = 100 * np.hypot(two.e.r, two.e.g); w = 1 / e ** 2; m = (x * w).sum() / w.sum()
say('images: faint nights with g and r, how many of them lost more in g, and how many by over twice the error', [len(two), int((x > 0).sum()), int((x > 2 * e).sum())]); say('images: extra percent lost in g, night by night', [[date(k), round(x[k], 1), round(e[k], 1)] for k in two.index])
say('images: extra percent lost in g, weighted mean, error, chi2, degrees of freedom', [round(m, 1), round(w.sum() ** -.5, 1), round(((x - m) ** 2 * w).sum()), len(two) - 1])
t = {(k, b): raw.mjd[(np.floor(raw.mjd) == k) & (raw.band == b)].to_numpy() for k in two.index for b in 'gr'}; say('images: hours between g and r, median of all pairs, night by night', [round(24 * float(np.median(abs(t[k, 'g'][:, None] - t[k, 'r']))), 1) for k in two.index])
a = raw[(raw.mjd > 58506) & (raw.mjd < 58507)].iloc[0]; say('images: poor image of 23 January 12:47 UT, percent of normal light, error, seeing', [round(100 * a.flux), round(100 * a.err), a.seeing])

# 2. Between the faint nights
bt = s[~s.n.isin(low) & (s.e < .05)]
for b in 'gri':
    g = bt[bt.band == b]; w = 1 / g.e ** 2; say(f'images: percent lost between the faint nights, {b}', [round(100 * (1 - (g.f * w).sum() / w.sum()), 1), round(100 * w.sum() ** -.5, 1), len(g)])
m = bt.assign(w=1 / bt.e ** 2, wf=bt.f / bt.e ** 2).groupby('n')[['w', 'wf']].sum(); f, e = m.wf / m.w, m.w ** -.5
say('images: nights between, how many below normal, how many by 2 sigma', [len(f), int((f < 1).sum()), int((1 - f > 2 * e).sum())])

# 3. ZTF catalogue, all years
z = pd.read_csv(H + 'ztf_catalogue.csv'); z = z[z.catflags == 0]; lev = z[QUIET(z.mjd)].groupby(['band', 'field']).mag.median().rename('lev'); z = z.join(lev, on=['band', 'field']); z['d'] = z.mag - z.lev; z['s'] = np.hypot(z.magerr, .012)
n = nights(z, 'd', 's'); n['low'] = (n.f > .10) & (n.f > 4 * n.e)
say('catalogue: faint nights in the season', [date(x) for x in sorted(n[n.low & (n.n >= A) & (n.n <= B)].n.unique())])
q = n[QUIET(n.n)]; best = q.groupby('n').e.min(); say('catalogue: other nights, first, last', [int(q.n.nunique()), date(q.n.min()), date(q.n.max())])
say('catalogue: other nights with a dip', [(date(x.n), x.band, round(x.f, 3), round(x.e, 3)) for x in q[q.low].itertuples()])
say('catalogue: other nights where a dip of 0.10 / 0.15 / 0.20 mag would have passed', [int((4 * best < d).sum()) for d in (.10, .15, .20)])
c = pd.read_csv(H + 'controls_nights.csv'); ce = pd.read_csv(H + 'controls_nights_err.csv'); ids = c.columns[2:]; D = c[ids].to_numpy(float) / 1000; E = ce[ids].to_numpy(float) / 1000
w = ((c.mjd_night >= A) & (c.mjd_night <= B)).to_numpy(); hit = (D > .10) & (D > 4 * E); per = pd.DataFrame(hit[w], index=c.mjd_night[w]).groupby(level=0).any(); has = pd.DataFrame(np.isfinite(D[w]), index=c.mjd_night[w]).groupby(level=0).any()
say('catalogue: comparison red dwarfs, their nights in the season, faint nights', [len(ids), int(has.to_numpy().sum()), int(per.to_numpy().sum())])
for b in 'gri':
    x = n[(n.band == b) & (n.n >= A) & (n.n <= B) & ~n.n.isin(low)]; y = (c.band == b).to_numpy() & w & c.mjd_night.isin(x.n).to_numpy(); P = D[y]; P = P[:, np.isfinite(P).sum(0) >= .6 * len(x)]; cm = np.nanmedian(P, 0)
    say(f'catalogue: median mag below normal between the faint nights, {b}: star, comparison median, scatter, number, as faint', [round(x.f.median(), 3), round(float(np.median(cm)), 3), round(float(mad(cm)), 3), len(cm), int((cm >= x.f.median()).sum())])

# 4. Gaia
say('distance from the Gaia DR4 parallax, 1.766 mas: parsecs, light-years', [round(1000 / 1.766), round(3261.6 / 1.766)])
g = pd.read_csv(H + 'gaia.csv'); g['mjd'] = g.day + 55197; q = QUIET(g.mjd)
for b in ('g', 'bp', 'rp'):
    ok = g[b + '_flux'].notna() & ((b == 'g') | (g.get(b + '_flag', 0) & 0x2028 == 0)); L = g[b + '_flux'][q & ok].median(); g['m' + b] = np.where(ok, -2.5 * np.log10(g[b + '_flux'] / L), np.nan); g['e' + b] = 1.0857 * g[b + '_flux_error'] / g[b + '_flux']
    say(f'gaia {b}: scatter of the normal visits (mag), number', [round(mad(g['m' + b][q & ok]), 3), int((q & ok).sum())])
say('gaia: largest departure from normal in G outside the season', [round(float(g.mg[q].min()), 3), round(float(g.mg[q].max()), 3)])
print(g[(g.mjd > 58470) & (g.mjd < 58640)].assign(date=lambda x: x.mjd.map(date), percent_lost_g=lambda x: (100 * (1 - 10 ** (-.4 * x.mg))).round(1))[['date', 'mjd', 'mg', 'eg', 'mbp', 'ebp', 'mrp', 'erp', 'percent_lost_g', 'ccds_marked_0x80']].round(3).to_string(index=False))

st = pd.read_csv(H + 'stars.csv'); me = st[st.source_id == 2159768220835801600].iloc[0]; sep = np.hypot((st.ra - me.ra) * np.cos(np.radians(me.dec)), st.dec - me.dec) * 3600
say('nearest Gaia star brighter than G 20.7: arcsec, G', [round(sep[sep > 1].min(), 1), float(st.G[sep[sep > 1].idxmin()])])

# 5. Colour of the deepest visit, 23 January 2019, from Gaia's prism spectra
x = pd.read_csv(H + 'gaia_spectra.csv'); BL = [('bp', 13, 31), ('rp', 11, 20), ('rp', 21, 30), ('rp', 31, 39), ('rp', 40, 49)]; res = []


def ccm(nm, rv):                         # Cardelli, Clayton & Mathis 1989, optical and near infrared
    u = 1000 / np.asarray(nm); y = u - 1.82
    a = 1 + .17699 * y - .50447 * y ** 2 - .02427 * y ** 3 + .72085 * y ** 4 + .01979 * y ** 5 - .77530 * y ** 6 + .32999 * y ** 7
    b = 1.41338 * y + 2.28305 * y ** 2 + 1.07233 * y ** 3 - 5.38434 * y ** 4 - .62251 * y ** 5 + 5.30260 * y ** 6 - 2.09002 * y ** 7
    return np.where(u > 1.1, a + b / rv, .574 * u ** 1.61 - .527 * u ** 1.61 / rv)


for p, lo, hi in BL:
    y = x[x.prism == p]; wl = y[y.day == 'wavelength_nm'].iloc[0, 2:].to_numpy(float)[lo:hi + 1]; y = y[y.day != 'wavelength_nm']; t = y.day.astype(float).to_numpy() + 55197; Y = y.iloc[:, 2:].to_numpy(float)[:, lo:hi + 1]
    q = QUIET(t); m = np.clip(np.nanmedian(Y[q], 0), 0, None); v = 1 - np.nansum(Y * m, 1) / (np.isfinite(Y) * m ** 2).sum(1); i = np.argmin(abs(t - 58506.61)); res.append((wl, m ** 2, v[i], mad(v[q]), v[q]))
    say(f'spectrum, {min(wl[0], wl[-1]):.0f} to {max(wl[0], wl[-1]):.0f} nm: weighted centre (nm), percent lost, error', [round((wl * m ** 2).sum() / (m ** 2).sum()), round(100 * v[i], 1), round(100 * mad(v[q]), 1)])
AV = np.arange(0, 3, .002)
for name, law in (('same loss at all wavelengths', lambda l: np.ones_like(l)), ('1/wavelength', lambda l: 550 / l), ('interstellar dust, Rv 5', lambda l: ccm(l, 5.)), ('interstellar dust, Rv 3.1', lambda l: ccm(l, 3.1))):
    c2 = np.array([sum(((1 - (w * 10 ** (-.4 * a * law(l))).sum() / w.sum() - v) / e) ** 2 for l, w, v, e, _ in res) for a in AV]); say(f'spectrum chi2 (5 bands, 1 free depth): {name}', round(float(c2.min()), 1))
json.dump(out, open(H + 'numbers.json', 'w'), indent=1)
