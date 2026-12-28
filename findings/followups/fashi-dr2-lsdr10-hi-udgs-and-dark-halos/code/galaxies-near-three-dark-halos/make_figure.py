"""Draws figure.webp. usage: python make_figure.py PICTURES OUT.webp
PICTURES: Legacy Surveys DR10 colour cut-outs centred on each cloud, 720 pixels of 0.5 arcsec, named <cloud>.jpg."""
import sys, csv, math, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'text.color': '#191919'})
G = list(csv.DictReader(open('galaxies.csv')))
T = [('J021718.17+093239.2', 'J021718: galaxy 26 arcsec away'), ('J095135.74-051842.3', 'J095135: two galaxies'), ('J163400.61+085138.2', 'J163400: between two galaxies'),
     ('J020836.23-103006.0', 'J020836: blue galaxy, no redshift'), ('J103555.24-091617.6', 'J103555: blue galaxy, no redshift')]
fig, ax = plt.subplots(2, 3, figsize=(10, 7), facecolor='white'); fig.subplots_adjust(left=.01, right=.99, top=.955, bottom=.01, hspace=.11, wspace=.03); H = 130; ax = ax.ravel()
for a, (c, t) in zip(ax, T):
    a.imshow(Image.open(f'{sys.argv[1]}/{c}.jpg'), extent=(180, -180, -180, 180), interpolation='bilinear'); a.add_patch(plt.Circle((0, 0), 87, fill=False, ec='white', ls=(0, (4, 3)), lw=1.2))
    for q in G:
        if q['cloud'] == c:
            ra, de = float(q['listed_ra']), float(q['listed_dec']); z = q['galaxy_cz_km_s'] != ''
            a.add_patch(plt.Circle(((float(q['galaxy_ra'])-ra)*math.cos(math.radians(de))*3600, (float(q['galaxy_dec'])-de)*3600), 14, fill=False, ec='#f2a600', lw=2, ls='-' if z else (0, (1.2, 1.2))))
    a.plot(0, 0, '+', color='white', ms=15, mew=2.2); a.set_xlim(H, -H); a.set_ylim(-H, H); a.set_xticks([]); a.set_yticks([]); a.set_title(t, fontsize=10.5, pad=5)
    a.plot([H*.93, H*.93-60], [-H*.9]*2, color='white', lw=2); a.text(H*.93-30, -H*.875, '1 arcmin', color='white', ha='center', va='bottom', fontsize=9)
k = ax[5]; k.set_axis_off(); k.set_xlim(0, 10); k.set_ylim(0, 10)
for y, kw, s in ((8, dict(marker='+', ms=15, mew=2.2, color='#191919', ls=''), 'listed position'), (6.3, dict(marker='o', ms=17, mew=2, mfc='none', mec='#f2a600', ls=''), 'galaxy at the velocity\nof the cloud')):
    k.plot(1.4, y, **kw); k.text(2.9, y, s, va='center')
k.add_patch(plt.matplotlib.patches.Ellipse((1.4, 4.6), .95, .95, fill=False, ec='#f2a600', lw=2, ls=(0, (1.2, 1.2)))); k.text(2.9, 4.6, 'blue galaxy without\na redshift', va='center')
k.plot([.7, 2.1], [2.9, 2.9], color='#191919', ls=(0, (4, 3)), lw=1.2); k.text(2.9, 2.9, 'half of the FAST beam\n(87 arcsec)', va='center')
fig.savefig(sys.argv[2], dpi=110, pil_kwargs={'quality': 78, 'method': 6})
