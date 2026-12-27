"""Draws figure.webp. usage: python make_figure.py PICTURE OUT.webp
PICTURE: Legacy Surveys DR10 colour cut-out, 840 pixels of 0.5 arcsec centred on RA 199.7465, Dec -18.5895."""
import sys, csv, math, numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm
from PIL import Image
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 11, 'text.color': '#191919', 'axes.edgecolor': '#bbbbbb', 'xtick.color': '#666666', 'ytick.color': '#666666'})
g = list(csv.DictReader(open('galaxies.csv')))[0]; ra, de = float(g['listed_ra']), float(g['listed_dec']); k = math.cos(math.radians(de))*3600
e, n = (float(g['galaxy_ra'])-ra)*k, (float(g['galaxy_dec'])-de)*3600
m = np.array([(float(q['east_arcsec']), float(q['north_arcsec']), float(q['gas_percent_of_peak']), float(q['cz_km_s'] or 'nan')) for q in csv.DictReader(open('gas_map.csv'))])
e0, n0 = m[:, 0].min(), m[:, 1].min(); ix, iy = np.rint((m[:, 0]-e0)/6).astype(int), np.rint((m[:, 1]-n0)/6).astype(int)
Z = np.zeros((iy.max()+3, ix.max()+3)); V = np.full(Z.shape, np.nan); Z[iy+1, ix+1] = m[:, 2]; V[iy+1, ix+1] = np.where(m[:, 2] >= 10, m[:, 3], np.nan)
X, Y = e0+6*(np.arange(Z.shape[1])-1), n0+6*(np.arange(Z.shape[0])-1)
fig = plt.figure(figsize=(10, 5.35), facecolor='white'); ax = [fig.add_axes([.01, .02, .45, .9]), fig.add_axes([.475, .02, .45, .9])]; H = 140
ax[0].imshow(Image.open(sys.argv[1]), extent=((199.7465-ra)*k+210, (199.7465-ra)*k-210, (-18.5895-de)*3600-210, (-18.5895-de)*3600+210), interpolation='bilinear')
ax[0].contour(X, Y, Z, levels=[20, 40, 60, 80], colors='#6fe3ff', linewidths=1.2)
cm = LinearSegmentedColormap.from_list('v', ['#1259ab', '#7fb2ec', '#d9d9d9', '#f6a57c', '#c4470b'])
p = ax[1].pcolormesh(X, Y, V, cmap=cm, norm=TwoSlopeNorm(2528, 2420, 2636), shading='nearest')
cb = fig.colorbar(p, cax=fig.add_axes([.935, .12, .014, .7])); cb.outline.set_visible(False); cb.set_ticks([2440, 2484, 2528, 2572, 2616]); cb.ax.tick_params(length=0, labelsize=9); cb.ax.set_title('km/s', fontsize=9, color='#666666')
for a, ink in zip(ax, ('white', '#191919')):
    a.add_patch(plt.Circle((e, n), 18, fill=False, ec='#f2a600', lw=2.2)); a.plot(0, 0, '+', color=ink, ms=16, mew=2.4)
    a.set_xlim(80+H, 80-H); a.set_ylim(12-H, 12+H); a.set_xticks([]); a.set_yticks([]); a.set_aspect('equal')
    x = 80+H*.93; a.plot([x, x-60], [12-H*.9]*2, color=ink, lw=2.2); a.text(x-30, 12-H*.875, '1 arcmin', color=ink, ha='center', va='bottom', fontsize=10)
    a.text(-22, -32, 'listed position', color=ink, fontsize=10, ha='center', va='top')
    a.text(e, n+78 if ink == 'white' else n+72, 'ESO 576-G030', color='#ffc33d' if ink == 'white' else ink, fontsize=10, ha='center')
ax[0].set_title('Gas (blue lines) over the picture', fontsize=11.5, pad=6); ax[1].set_title('Velocity of the gas', fontsize=11.5, pad=6)
fig.savefig(sys.argv[2], dpi=110, pil_kwargs={'quality': 86, 'method': 6})
