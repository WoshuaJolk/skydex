"""make_figure.py [out.webp] : draws the figure of the page from the tables in this folder (numpy, pandas, matplotlib, pillow)"""
import sys, os, json, numpy as np, pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; import matplotlib.dates as mdates; from PIL import Image
INK, SOFT, GRID, OLD = '#191919', '#666666', '#e4e4e4', '#8a8a8a'; IR, R, G = '#257de0', '#f47230', '#00b894'; COL = dict(r=R, g=G); MK = dict(r='o', g='s')
plt.rcParams.update({'font.size': 9.5, 'font.family': 'DejaVu Sans', 'text.color': INK, 'axes.edgecolor': '#b5b5b5', 'axes.labelcolor': INK, 'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.linewidth': .8})
z, cat, sx, old = pd.read_csv('ztf_images.csv'), pd.read_csv('ztf_catalogue_nights.csv'), pd.read_csv('spherex.csv'), pd.read_csv('before_fade.csv'); z = z[~z.utc.isin(['2024-11-18 06:51', '2024-12-29 04:24', '2025-01-04 04:30'])]; ov = pd.read_csv('other_values.csv').set_index('item'); e3 = ov.value[ov.index.str.startswith('spherex_err_fit3')].values; cut = json.load(open('cutouts.json')); T0 = pd.Timestamp('1858-11-17'); day = lambda m: T0 + pd.to_timedelta(np.asarray(m, float), unit='D')
wm = lambda x: (x.flux_uJy/x.err_uJy**2).sum()/(1/x.err_uJy**2).sum(); norm = {b: wm(z[(z.band == b) & (z.mjd > 58600) & (z.mjd < 59170)]) for b in 'gr'}; cref = {b: cat[(cat.band == b) & (cat.mjd > 58600) & (cat.mjd < 59170)].mag.median() for b in 'gr'}
def tidy(a): a.grid(color=GRID, lw=.7); a.set_axisbelow(True); [a.spines[s].set_visible(False) for s in ('top', 'right')]
fig = plt.figure(figsize=(11, 7.6)); L, M, W = .062, .50, .455
# cut-outs
fig.text(L, .965, 'Almost gone on 11 Dec 2023, partly back two days later', fontsize=11, weight='bold')
for i, b in enumerate('rg'):
    for j, d in enumerate(('2023-12-09', '2023-12-11', '2023-12-13')):
        a = fig.add_axes([L + .012 + j*.132, .735 - i*.205, .126, .19]); c = cut[f'{d} {b}']; p = np.array(c['pixels'])[::-1]; s = 1.4826*np.median(np.abs(p)); a.imshow(p, origin='lower', cmap='gray_r', vmin=-2*s, vmax=14*s); a.set_xticks([]); a.set_yticks([]); x, y = c['x'], 28 - c['y']
        a.plot([x + 3.2, x + 6.5], [y, y], color='#d0342c', lw=1.6); a.plot([x, x], [y + 3.2, y + 6.5], color='#d0342c', lw=1.6); a.set_xlim(-.5, 28.5); a.set_ylim(-.5, 28.5)
        if i == 0: a.set_title(pd.Timestamp(d).strftime('%-d Dec'), fontsize=9.5, pad=3)
        if j == 0: a.set_ylabel(dict(r='red light (r)', g='green light (g)')[b], fontsize=9.5)
        if i == 1 and j == 0: a.plot([2, 12], [2, 2], color=INK, lw=2); a.text(2, 3, '10"', fontsize=8.5, bbox=dict(fc='white', ec='none', pad=.6, alpha=.75))
# zoom
a = fig.add_axes([M + .045, .575, W, .355]); fig.text(M + .045, .965, 'Share of its normal light, winter 2023-24', fontsize=11, weight='bold')
for b in 'gr':
    q = cat[(cat.band == b) & (cat.mjd > 60228) & (cat.mjd < 60264)]; a.plot(day(q.mjd), 100*10**(-.4*(q.mag - cref[b])), MK[b], ms=5, mfc='white', mec=COL[b], mew=1.2)
    q = z[(z.band == b) & (z.mjd > 60267) & (z.mjd < 60370) & (z.err_uJy < .1*norm[b])]; a.errorbar(day(q.mjd), 100*q.flux_uJy/norm[b], yerr=100*q.err_uJy/norm[b], fmt=MK[b], ms=6, color=COL[b], mec='white', mew=.6, elinewidth=1.3, label={'r': 'r', 'g': 'g'}[b])
for d, t in (('2023-12-11 05:00', '11 Dec'), ('2024-02-11 04:00', '11 Feb')): a.annotate(t, (pd.Timestamp(d), 13), (pd.Timestamp(d), 88), ha='center', fontsize=9.5, arrowprops=dict(arrowstyle='-', color='#9a9a9a', lw=.8))
a.annotate('2 Nov', (pd.Timestamp('2023-11-02'), 40), (pd.Timestamp('2023-11-02'), 88), ha='center', fontsize=9.5, arrowprops=dict(arrowstyle='-', color='#9a9a9a', lw=.8))
a.set_ylim(-6, 104); a.set_ylabel('percent of the 2019 light'); tidy(a); a.axhline(0, color='#9a9a9a', lw=.8, zorder=1); a.xaxis.set_major_locator(mdates.MonthLocator()); a.xaxis.set_major_formatter(mdates.DateFormatter('%b %Y')); a.legend(loc='upper right', frameon=True, facecolor='white', edgecolor='none', framealpha=.9, ncol=2, handletextpad=.2, columnspacing=1, borderpad=.2)
# long light curve
a = fig.add_axes([L, .075, .40, .365]); fig.text(L, .462, 'Visible light since 2018', fontsize=11, weight='bold')
for b in 'gr':
    q = cat[(cat.band == b) & (cat.mjd < 60370)]; a.plot(day(q.mjd), q.mag, '.', ms=3.6, color=COL[b], mec='none', alpha=.75)
    q = z[(z.band == b) & (z.mjd > (60480 if b == 'g' else 60440))].copy(); q['k'] = pd.cut(q.mjd, [60440, 60480, 60560, 60640, 60760, 60860, 60940, 61030, 61150, 61400], labels=False)
    for _, w in q.groupby('k'): f = wm(w); e = max((1/w.err_uJy**2).sum()**-.5, 0); a.errorbar(day([w.mjd.mean()]), [23.9 - 2.5*np.log10(f)], yerr=1.0857*e/f, fmt=MK[b], ms=6, color=COL[b], mec='white', mew=.6, elinewidth=1.3)
a.set_ylim(23.1, 17.2); a.set_ylabel('magnitude (fainter downwards)'); tidy(a); a.set_xlim(pd.Timestamp('2018-04-01'), pd.Timestamp('2026-12-20')); a.text(pd.Timestamp('2019-01-01'), 18.05, 'r', fontsize=11); a.text(pd.Timestamp('2019-01-01'), 19.15, 'g', fontsize=11)
for i, d in enumerate(('2025-08-15', '2026-01-20', '2026-08-15')): a.plot([pd.Timestamp(d)], [19.6], 'v', ms=7, color=IR)
a.text(pd.Timestamp('2026-02-01'), 19.35, 'SPHEREx', ha='center', fontsize=9.5)
# spectrum
a = fig.add_axes([M + .045, .075, W, .365]); fig.text(M + .045, .462, 'Light at each wavelength, before and after', fontsize=11, weight='bold')
lo = np.r_[old.wavelength_um, 4.6]; fo = np.r_[old.flux_uJy, ov.value['wise_w2_before_figure']]; a.errorbar(lo, fo, yerr=np.r_[old.err_uJy, float(ov.error['wise_w2_before_figure'])], fmt='D-', ms=5, color=OLD, mec='white', mew=.5, lw=1.4, elinewidth=1.1, label='before the fade'); a.plot(lo, .05*fo, ':', color=OLD, lw=1.6, label='the same, faded to 5% like r')
for b, l in (('g', .481), ('r', .617)): q = z[(z.band == b) & (z.mjd > 60480)]; a.plot([l], [wm(q)], '*', ms=11, color=IR, mec='white', mew=.6, label='ZTF, 2024-26' if b == 'g' else None, zorder=5)
GR = [(.7, 1.13), (1.09, 1.67), (1.59, 2.43), (2.4, 3.84), (3.7, 5.1)]
for k, mk in ((1, 'o'), (2, 's'), (3, '^')):
    for n, (l0, l1) in enumerate(GR):
        x = sx[(sx.fit == k) & (sx.from_um > l0) & (sx.to_um < l1)]; nb = x.from_um.nunique(); t = x[x.kind == 'target']; g = x[x.kind == 'empty'].groupby('place').flux_uJy.agg(['mean', 'size']); g = g[g['size'] == nb]['mean']; c = x[(x.kind == 'star') & x.place.between(17, 31) & (x.expected_uJy < 1300)].assign(d=lambda y: y.flux_uJy - y.expected_uJy).groupby('place').d.agg(['mean', 'size']); c = c[c['size'] == nb]['mean']
        e = max(np.sqrt((g**2).mean()), c.std() if len(c) > 2 else 0) if k < 3 else e3[n]; sure = n in (0, 4); a.errorbar([t.mean_um.mean()*(1 + .03*(k - 2))], [t.flux_uJy.mean()], yerr=e, fmt=mk, ms=7, color=IR, mfc=IR if sure else 'white', mec='white' if sure else IR, mew=.7 if sure else 1.3, elinewidth=1.4, alpha=1 if sure else .55, label=f'SPHEREx 2025-26, fit {k}' if n == 4 else None, zorder=4)
a.axhline(0, color='#9a9a9a', lw=.8, zorder=1); a.set_xscale('log'); a.set_xticks([.5, .7, 1, 1.5, 2, 3, 4, 5]); a.set_xticklabels(['0.5', '0.7', '1', '1.5', '2', '3', '4', '5']); a.minorticks_off(); a.set_xlim(.44, 5.5); a.set_ylim(-60, 1010); a.text(2.1, 100, 'hollow: not relied on', ha='center', fontsize=9, color=SOFT); a.set_xlabel('wavelength (micron)'); a.set_ylabel('flux (microjansky)'); tidy(a)
h, l = a.get_legend_handles_labels(); a.legend(h, l, loc='upper right', fontsize=8.6, frameon=True, facecolor='white', edgecolor='none', framealpha=.9, handletextpad=.4, borderpad=.2, ncol=2, columnspacing=1.6)
out = sys.argv[1] if len(sys.argv) > 1 else 'figure.webp'; fig.savefig('fig_tmp.png', dpi=130, facecolor='white'); Image.open('fig_tmp.png').convert('RGB').save(out, quality=84, method=6); os.remove('fig_tmp.png'); print(out, os.path.getsize(out)//1024, 'KB')
