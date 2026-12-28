"""Draws the figure from the tables in this folder (run measure.py first). Needs numpy, matplotlib, pillow. Usage: python make_figure.py [output.webp]"""
import csv, json, os, sys
import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
INK, SOFT, GRID, BLUE, ORANGE, AQUA = '#191919', '#666666', '#e4e4e4', '#257de0', '#f47230', '#00b894'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11, 'axes.edgecolor': '#b5b5b5', 'axes.labelcolor': INK, 'xtick.color': SOFT, 'ytick.color': SOFT, 'text.color': INK})
year = lambda mjd: 2000 + (np.asarray(mjd, float) - 51544.5) / 365.25
N = json.load(open('numbers.json')); R = list(csv.DictReader(open('gaia_epochs.csv'))); t = np.array([float(r['mjd']) for r in R]); f = np.array([float(r['g_flux']) for r in R])
v = np.concatenate([[0], np.cumsum(np.diff(t) > 3)]); T = np.array([t[v == k].mean() for k in np.unique(v)]); F = np.array([np.median(f[v == k]) for k in np.unique(v)])
fig, (a, b) = plt.subplots(2, 1, figsize=(8.6, 8.6), gridspec_kw=dict(height_ratios=[1.15, 1], hspace=.36), facecolor='white')
for x in (a, b): x.grid(color=GRID, lw=.8); x.set_axisbelow(True); [x.spines[s].set_visible(False) for s in ('top', 'right')]; x.invert_yaxis()

a.axhline(N['quiet']['G'], color='#b5b5b5', lw=1.2, ls=(0, (4, 3))); a.text(2016.42, N['quiet']['G'] + .1, 'level before the flare', color=SOFT, va='top', fontsize=9.8)
a.plot(year(T), 25.6273 - 2.5*np.log10(F), color=BLUE, lw=1, alpha=.45, zorder=2); a.scatter(year(t), 25.6273 - 2.5*np.log10(f), s=30, color=BLUE, edgecolor='white', lw=.6, zorder=3)
a.set_ylim(21, 16.2); a.set_xlim(2014.6, 2020.2); a.set_ylabel('Gaia G magnitude'); a.set_title('The centre of the galaxy, every Gaia pass', loc='left', fontsize=12.5, fontweight='bold')
a.text(2016.55, 16.62, '9 June 2016', fontsize=9.8, va='center'); a.text(2015.6, 19.6, '18 quiet dates,\n2014 to April 2016', fontsize=9.8, color=SOFT, ha='center', va='center')
for d, s, x, y in ((57684.4, 'DECam: 0.26 mag brighter\nin z, 23 Oct 2016', 2017.0, 17.75), (58074.3, 'DECam: 0.32 mag brighter\nin g, 17 Nov 2017', 2018.05, 18.75)):          # dates on which DECam saw the galaxy brighter
    g = 25.6273 - 2.5*np.log10(np.interp(d, T, F)); a.annotate(s, (year(d), g - .08), (x, y), fontsize=9.8, color=INK, arrowprops=dict(arrowstyle='-', color='#8a8a8a', lw=1, shrinkB=2))

z, pk = .115, 57548.35
def draw(x, y, e, c, m, big=False): b.errorbar(x, y, e, fmt=m+'-', color=c, ms=8 if big else 7, lw=2 if big else 1.4, elinewidth=1, mec='white', mew=.8, zorder=4 if big else 3)
C = N['colour']; mjd = lambda s: (np.datetime64(s) - np.datetime64('1858-11-17')).astype(int); draw([(mjd(d) - pk)/(1+z) for d in C], [q['BP_RP'] for q in C.values()], [q['BP_RP_err'] for q in C.values()], BLUE, 'o', True); b.text(146, -.16, 'this flare', fontsize=10, va='center')
for n, c, m in (('AT 2019azh', AQUA, 'D'), ('SN 2016eay', ORANGE, 'v'), ('SN 2017egm', ORANGE, '^')):
    q = {int(k): w for k, w in N['comparison'][n].items() if int(k) < 200 and w['err'] < .3}; draw(list(q), [w['BP_RP'] for w in q.values()], [w['err'] for w in q.values()], c, m)
b.annotate('AT 2019azh, a star torn apart by a black hole', (56, .17), (66, .03), fontsize=10, va='center', arrowprops=dict(arrowstyle='-', color='#8a8a8a', lw=1, shrinkB=2)); b.text(122, .5, 'SN 2016eay', fontsize=10, va='center'); b.text(84, .8, 'SN 2017egm', fontsize=10, va='center', ha='right')
b.set_xlim(-38, 205); b.set_ylim(1.28, -.62); b.set_ylabel('Colour of the flare light, BP $-$ RP'); b.set_xlabel("Days after the brightest visit or the published peak (about), in the galaxy's own time"); b.set_title('It stayed blue; superluminous supernovae turned red', loc='left', fontsize=12.5, fontweight='bold'); b.text(-34, -.53, 'bluer, hotter', color=SOFT, fontsize=9.8, va='center'); b.text(-34, 1.19, 'redder, cooler', color=SOFT, fontsize=9.8, va='center')
a.xaxis.set_major_formatter(matplotlib.ticker.FormatStrFormatter('%d'))
o = sys.argv[1] if len(sys.argv) > 1 else 'figure.webp'; fig.savefig(o + '.png', dpi=125, bbox_inches='tight'); Image.open(o + '.png').convert('RGB').save(o, quality=88); os.remove(o + '.png'); print(o, os.path.getsize(o))
