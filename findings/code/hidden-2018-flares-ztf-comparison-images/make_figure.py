"""Draws the figure of the page from the tables in this folder -> figure.webp"""
import glob, io, sys
import numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
INK, SOFT, BLUE, ORANGE, SHADE = '#191919', '#666666', '#257de0', '#f47230', '#e6e6e6'
plt.rcParams.update({'font.size': 12, 'axes.edgecolor': '#bbbbbb', 'axes.labelcolor': SOFT, 'xtick.color': SOFT, 'ytick.color': SOFT, 'text.color': INK, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.titlelocation': 'left', 'axes.titlesize': 13})
c = pd.read_csv('catalog.csv').set_index('ztf_name'); m = pd.read_csv('light_match.csv'); lc = pd.concat([pd.read_csv(f) for f in sorted(glob.glob('light_curves_*.csv'))])
year = lambda d: 2018 + (np.asarray(d) - 58119) / 365.25
fig = plt.figure(figsize=(14, 12.6)); g = fig.add_gridspec(3, 12, height_ratios=[1.15, 1, .95], hspace=.36, wspace=1.3, left=.06, right=.985, top=.955, bottom=.05)

# 1 the example over the years, green light
a = fig.add_subplot(g[0, :]); e = pd.read_csv('example_light_curve.csv'); e = e[(e.band == 'g')]; w = m[(m.ztf_name == 'ZTF18abomlyk') & (m.year == 2018) & (m.band == 'g')].iloc[0]; h = pd.read_csv('example_alerts.csv')
a.axvspan(year(w.comparison_first_mjd), year(w.comparison_last_mjd), color=SHADE, lw=0); a.axhline(0, color='#bbbbbb', lw=1)
a.plot(year(e.mjd), e.added_ujy, 'o', ms=4, color=BLUE, mec='white', mew=.3)
q = np.array([58119 + 182.625 * k for k in range(1, 19)])
for mid, f in zip(h.mid_mjd, h.missing_ujy): a.plot(year([mid - 88, mid + 88]), [-f, -f], color=ORANGE, lw=5, solid_capstyle='butt')
a.set_xlim(2018.15, 2026.9); a.set_ylim(-75, 160); a.set_ylabel('light (microjansky)'); a.set_xticks(range(2019, 2027))
a.set_title('ZTF18abomlyk: one flare in 2018, "fainter" alerts ever since')
a.text(2018.80, 118, 'single images: light above\nthe later steady level', va='center'); a.plot(2018.74, 118, 'o', ms=8, color=BLUE)
a.text(2020.5, -62, 'alerts: light missing against the comparison image (half-year averages)', va='center'); a.plot([2020.3, 2020.43], [-62, -62], color=ORANGE, lw=5, solid_capstyle='butt')
a.annotate('comparison images\ntaken in these weeks', (year(w.comparison_last_mjd), 78), (2018.80, 74), color=SOFT, va='center', arrowprops=dict(arrowstyle='-', color='#999999'))

# 2 images of the same place
im = pd.read_csv('example_images.csv'); A = im.pivot(index='north', columns='east', values='summer_2018').to_numpy(); B = im.pivot(index='north', columns='east', values='later').to_numpy(); D = A - B; D -= np.median(D); v = np.percentile(A, 99)
s = g[1, :8].subgridspec(1, 3, wspace=.06)
for k, (I, t, vm) in enumerate(((A, 'July, August 2018', v), (B, '2019 and 2020', v), (D, 'difference', v / 2))):
    x = fig.add_subplot(s[k]); x.imshow(I, origin='lower', cmap='gray', vmin=-vm / 5, vmax=vm, extent=[30.5, -30.5, -30.5, 30.5]); x.set_title(t); x.set_xticks([]); x.set_yticks([]); x.plot([4, 9], [0, 0], color=ORANGE, lw=2.5); x.plot([0, 0], [4, 9], color=ORANGE, lw=2.5)
    for z in x.spines.values(): z.set_visible(False)
    if k == 0: x.plot([26, 6], [-26, -26], color='white', lw=3); x.text(16, -24.5, '20 arcsec', color='white', ha='center', va='bottom', fontsize=11)

# 3 light added against light missing
x = fig.add_subplot(g[1, 8:]); m['ratio'] = (m.added_ujy / m.missing_ujy).clip(-1, 3); b = np.arange(-1, 3.01, .1); o = m[m.year > 2018].ratio; t = m[m.year == 2018].ratio
x.hist(o, b, weights=np.full(len(o), 100 / len(o)), color='#b5b5b5', rwidth=.9); x.hist(t, b, weights=np.full(len(t), 100 / len(t)), color=BLUE, rwidth=.9)
x.set_xlabel('light added / light missing'); x.set_ylabel('per cent of measurements'); x.set_title('The two amounts agree only in 2018'); x.text(.27, 33, 'same weeks of\n2020 to 2023', color=INK); x.text(1.25, 13, '2018', color=INK); x.set_xlim(-1, 3)

# 4 more flares
L = ['ZTF18aasbivy', 'ZTF18abtgngl', 'ZTF18accnpns', 'ZTF18abtgjdj', 'ZTF18abvfpbt', 'ZTF18acwwfrg']; s = g[2, :].subgridspec(1, 6, wspace=.32)
for k, n in enumerate(L):
    x = fig.add_subplot(s[k]); r = c.loc[n]; d = lambda u: pd.Timestamp(u).to_julian_date() - 2400000.5
    x.axvspan(year(d(r.comparison_first)), year(d(r.comparison_last)), color=SHADE, lw=0); x.axhline(0, color='#bbbbbb', lw=1); y = lc[(lc.ztf_name == n) & (lc.band == 'g') & (lc.level_known == 1)]
    if n == 'ZTF18aasbivy': y = y[y.series == y.series.value_counts().index[0]]
    x.plot(year(y.mjd), y.added_ujy, 'o', ms=3, color=BLUE, mec='white', mew=.2); top = np.percentile(y.added_ujy, 98) * 1.25; x.set_ylim(-.3 * top, top); x.set_xlim(2018.1, 2019.3); x.set_xticks([2018.5, 2019], ['mid-2018', '2019']); x.set_title(n, fontsize=11)
    if k == 0: x.set_ylabel('added light (microjansky)')
out = sys.argv[1] if len(sys.argv) > 1 else 'figure.webp'
buf = io.BytesIO(); fig.savefig(buf, dpi=110); i = Image.open(buf).convert('RGB')
for q in (88, 80, 72, 64, 56, 48):
    i.save(out, quality=q, method=6)
    import os
    if os.path.getsize(out) < 145000: break
print(i.size, q, os.path.getsize(out))
