"""Draws the figure from the tables in this folder. usage: uv run --with numpy,matplotlib,pillow python make_figure.py out.webp"""
import csv, os, sys, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
out = os.path.abspath(sys.argv[1]); os.chdir(os.path.dirname(os.path.abspath(__file__)))
def table(f): r = list(csv.DictReader(open(f))); return {k: np.array([x[k] for x in r]) for k in r[0]}
num = lambda a: np.array([float(x) if x else np.nan for x in a])
BLUE, ORANGE, AQUA, GREY, INK, SOFT = '#257de0', '#f47230', '#00b894', '#9a9a9a', '#191919', '#666666'
plt.rcParams.update({'font.size': 12, 'font.family': 'DejaVu Sans', 'text.color': INK, 'axes.labelcolor': SOFT, 'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.edgecolor': '#c8c8c8', 'axes.spines.top': False, 'axes.spines.right': False, 'axes.titlesize': 13, 'axes.titleweight': 'bold', 'axes.titlelocation': 'left'})
F, ax = plt.subplots(2, 3, figsize=(15, 9.4)); P, T1, T2 = 390.04, 58492.93, 59208.6
b = table('brightness.csv'); src, t, y = b['source'], num(b['mjd']), num(b['rel_flux']); m = table('model.csv'); mt, mG, mg = num(m['mjd']), num(m['G']), num(m['g'])
for a, T0, ttl in ((ax[0, 0], T1, 'Smaller star B hidden behind A'), (ax[0, 1], T2, 'B passes in front of A')):
    ph = lambda x: (x - T0 + P / 2) % P - P / 2; k = abs(ph(mt)) < 7; o = np.argsort(ph(mt[k])); a.plot(ph(mt[k])[o], 100 * mG[k][o], c=BLUE, lw=1.5, zorder=1); a.plot(ph(mt[k])[o], 100 * mg[k][o], c=SOFT, lw=1.2, ls='--', zorder=1)
    k = np.char.startswith(src, 'ASAS') & (abs(ph(t)) < 7); a.plot(ph(t[k]), 100 * (1 - (1 - y[k]) / .937), 'o', mfc='white', mec=SOFT, ms=5.5, zorder=3, label='ASAS-SN, green light')      # 6.3 % of its light is from a neighbour
    k = np.char.startswith(src, 'TESS') & (abs(ph(t)) < 7); a.plot(ph(t[k]), 100 * y[k], '.', c=GREY, ms=4, zorder=2, label='TESS, red light')
    k = (src == 'Gaia G') & (abs(ph(t)) < 7); a.plot(ph(t[k]), 100 * y[k], 'o', c=BLUE, mec='white', mew=1.2, ms=11, zorder=4, label='Gaia, white light')
    a.set(xlim=(-7, 7), ylim=(68, 103), xlabel='days from the middle of the eclipse', title=ttl); a.grid(axis='y', c='#ececec', lw=.8); a.set_axisbelow(True)
ax[0, 0].set_ylabel('brightness, % of normal'); ax[0, 1].legend(frameon=False, loc='lower left', fontsize=11); ax[0, 0].text(.03, .05, 'lines: model\nsolid: Gaia\ndashed: green', transform=ax[0, 0].transAxes, color=SOFT, fontsize=10.5)
i = table('indices.csv'); ty, x, z, sn = i['type'], num(i['C2_4737']), num(i['Ba4934']), num(i['snr_g']); a = ax[0, 2]; ok = (sn > 20) & (x < 1.25)
for n, c, l in ((['giant'], GREY, 'normal giants'), (['C-H', 'Ba'], AQUA, 'types C-H and Ba (barium-rich)'), (['C-R'], ORANGE, 'type C-R (usually no extra barium)')): k = np.isin(ty, n) & ok; a.plot(x[k], z[k], 'o', c=c, mec='white', mew=.6, ms=6.5, label=l)
k = np.isin(ty, ['C-J(H)', 'C-J(N)']) & ok; a.plot(x[k], z[k], 'o', mfc='white', mec=INK, mew=1.2, ms=6, label='type C-J (rich in carbon-13)'); print('stars in the carbon panel:', (ok & (ty != 'this star')).sum(), 'of which C-J', k.sum())
k = ty == 'this star'; a.plot(x[k], z[k], 'D', c=BLUE, mec='white', mew=1.2, ms=11, zorder=5); a.annotate('this star,\n2012 and 2019', (.335, .78), (.50, .47), fontsize=11.5, va='center', arrowprops=dict(arrowstyle='-', color=SOFT, lw=1, shrinkB=5))
a.set(xlabel='strength of the C$_2$ carbon band (mag)', ylabel='strength of barium line 4,934 (Å)', title='Barium against carbon', ylim=(-.15, 2.5), xlim=(0, 1.2)); a.legend(frameon=False, fontsize=10.5, loc='upper left', handletextpad=.2); a.grid(c='#ececec', lw=.8); a.set_axisbelow(True)
s = table('line_stacks.csv'); L, cu, w, f, lo, hi = num(s['line']), s['curve'], num(s['wavelength']), num(s['flux']), num(s['low']), num(s['high'])
for a, l, yl in zip(ax[1], (4555.31, 4935.45, 6143.41), ((.45, 1.12), (.62, 1.06), (.83, 1.04))):
    k = (L == l) & (cu == 'normal giants'); a.fill_between(w[k], lo[k], hi[k], color=GREY, alpha=.28, lw=0); a.plot(w[k], f[k], c=GREY, lw=2, label='80 normal giants (band: 90 % of them)')
    k = (L == l) & (cu == 'strong-C2 C-R'); a.plot(w[k], f[k], c=ORANGE, lw=2, label='3 type C-R stars with stronger C$_2$')
    for yr, ls in (('2012', '-'), ('2019', (0, (4, 1.5)))): k = (L == l) & (cu == 'this star ' + yr); a.plot(w[k], f[k], c=BLUE, lw=2.2, ls=ls, label='this star, ' + yr)
    a.axvline(l, c='#c8c8c8', lw=1, zorder=0); a.set(xlim=(l - 14, l + 14), ylim=yl, xlabel='wavelength (Å, vacuum)', title='Barium line at %s Å' % {4555.31: '4,554', 4935.45: '4,934', 6143.41: '6,142'}[l]); a.ticklabel_format(useOffset=False); a.xaxis.set_major_locator(matplotlib.ticker.MultipleLocator(10))
ax[1, 0].set_ylabel('light, relative'); h, l_ = ax[1, 0].get_legend_handles_labels(); F.legend(h, l_, loc='lower center', ncol=4, frameon=False, fontsize=11.5)
plt.tight_layout(rect=(0, .045, 1, 1), h_pad=2.2, w_pad=2.6); F.savefig(out + '.png', dpi=110, facecolor='white'); Image.open(out + '.png').convert('RGB').save(out, quality=84, method=6); os.remove(out + '.png'); print(os.path.getsize(out) // 1024, 'KB')
