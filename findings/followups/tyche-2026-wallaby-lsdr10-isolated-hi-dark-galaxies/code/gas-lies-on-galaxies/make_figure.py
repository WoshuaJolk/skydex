"""Draws figure.webp. usage: python make_figure.py PICTURES OUT.webp
PICTURES: Legacy Surveys DR10 colour cut-outs centred on each cloud, 720 pixels of 0.5 arcsec, named <cloud>.jpg."""
import sys, csv, math, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11, 'text.color': '#191919'})
G = list(csv.DictReader(open('galaxies.csv'))); M = list(csv.DictReader(open('gas_maps.csv')))
T = [('J123905-022950', 'J123905-022950: two gas patches, two galaxies'), ('J130810+044441', 'J130810+044441: the gas peaks on the galaxy')]
fig, ax = plt.subplots(1, 2, figsize=(10, 5.35), facecolor='white'); fig.subplots_adjust(left=.01, right=.99, top=.93, bottom=.01, wspace=.03); H = 125
for a, (c, t) in zip(ax, T):
    a.imshow(Image.open(f'{sys.argv[1]}/{c}.jpg'), extent=(180, -180, -180, 180), interpolation='bilinear')
    m = np.array([(float(q['east_arcsec']), float(q['north_arcsec']), float(q['gas_percent_of_peak'])) for q in M if q['cloud'] == c]); e0, n0 = m[:, 0].min(), m[:, 1].min()
    ix, iy = np.rint((m[:, 0]-e0)/6).astype(int), np.rint((m[:, 1]-n0)/6).astype(int); g = np.zeros((iy.max()+3, ix.max()+3)); g[iy+1, ix+1] = m[:, 2]
    a.contour(e0+6*(np.arange(g.shape[1])-1), n0+6*(np.arange(g.shape[0])-1), g, levels=[20, 40, 60, 80], colors='#6fe3ff', linewidths=1.3)
    for q in G:
        if q['cloud'] == c:
            ra, de = float(q['listed_ra']), float(q['listed_dec']); e, n = (float(q['galaxy_ra'])-ra)*math.cos(math.radians(de))*3600, (float(q['galaxy_dec'])-de)*3600
            a.add_patch(plt.Circle((e, n), 14, fill=False, ec='#f2a600', lw=2))
    a.plot(0, 0, '+', color='white', ms=16, mew=2.4)
    a.set_xlim(H, -H); a.set_ylim(-H, H); a.set_xticks([]); a.set_yticks([]); a.set_title(t, fontsize=11.5, pad=6)
    a.plot([H*.93, H*.93-60], [-H*.9]*2, color='white', lw=2.2); a.text(H*.93-30, -H*.875, '1 arcmin', color='white', ha='center', va='bottom', fontsize=10)
ax[0].text(-20, -39, 'CGCG 014-089', color='#ffc33d', fontsize=10, va='center'); ax[0].text(-46, 50, 'WISEA J123905.07', color='#ffc33d', fontsize=10, va='center')
ax[1].text(52, 40, 'WISEA J130811.80', color='#ffc33d', fontsize=10, va='center', ha='right')
ax[1].text(66, -76, 'weaker patch,\nno obvious galaxy', color='#6fe3ff', fontsize=10, va='center')
for a in ax: a.text(-6, 7, 'listed', color='white', fontsize=10)
fig.savefig(sys.argv[2], dpi=110, pil_kwargs={'quality': 74, 'method': 6})
