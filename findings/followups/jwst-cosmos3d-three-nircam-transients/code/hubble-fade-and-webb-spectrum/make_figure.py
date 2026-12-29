"""make_figure.py : draws figure.png from panels_hubble.npz, panels_other.npz and grism_2d.npz (numpy, scipy, matplotlib)."""
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy.ndimage import gaussian_filter
a, b, z = np.load('panels_hubble.npz'), np.load('panels_other.npz'), np.load('grism_2d.npz'); INK, SOFT, MARK = '#1a1a19', '#5f5e5a', '#d4541a'
P = [('6 January 2024', 'Webb 4.4 µm', b['jw01727-o026_t098_nircam_clear-f444w_i2d.fits'[:46]], 40, .5), ('4 December 2025', 'Hubble 0.6 µm', a['F606W_1'], 28, .8), ('13 December 2025', 'Webb 3.6 µm', b['jw05893-o019_t019_nircam_clear-f356w_i2d.fits'[:46]], 160, .3),
     ('17 December 2025', 'Hubble 0.6 µm', a['F606W_2'], 28, .8), ('12 January 2026', 'Hubble 1.0 µm', b['iffugx030_drz.fits'], 14, 1.), ('12 November 2026', 'Roman 1.6 µm', b['r01049_p_v02002001002001_149p03x30y43_f158_coadd.asdf'[:46]], 28, 1.5)]
f = plt.figure(figsize=(12, 5.1), dpi=110, facecolor='white'); plt.rcParams.update({'font.size': 11, 'text.color': INK, 'axes.edgecolor': SOFT, 'xtick.color': SOFT, 'ytick.color': SOFT})
for i, (t, s, p, v, g) in enumerate(P):
    x = f.add_axes([.012 + i * .1642, .47, .156, .367]); x.imshow(gaussian_filter(p, g), origin='lower', cmap='gray_r', vmin=-.18 * v, vmax=v, extent=[2.025, -2.025, -2.025, 2.025], interpolation='nearest'); x.set_xticks([]); x.set_yticks([])
    x.add_patch(plt.Circle((0, 0), .36, fill=False, ec=MARK, lw=1.6)); x.set_title(t + '\n' + s, fontsize=11, color=INK, pad=4)
    if i == 0: x.plot([1.8, .8], [-1.75, -1.75], color=INK, lw=2); x.text(1.3, -1.66, '1″', ha='center', va='bottom', fontsize=10)
f.text(.012, .965, 'The transient (circled) was a fading visible-light source in December 2025', fontsize=13, weight='bold')
S = (z['spectrum'].astype(float) - z['neighbours']) * z['uJy_per_unit']; k = (z['lam'] >= 3.95) & (z['lam'] <= 4.85); x = f.add_axes([.055, .105, .93, .235]); x.imshow(gaussian_filter(S, (.6, 3))[:, k], origin='lower', aspect='auto', cmap='gray_r', vmin=-.35, vmax=1.7, extent=[3.95, 4.85, -5.06, 5.06], interpolation='nearest')
x.set_ylim(-1.55, 1.55); x.set_xlabel('Wavelength (µm)'); x.set_ylabel('Offset (″)'); x.annotate('transient', (3.965, .15), (3.965, .75), color=MARK, fontsize=11, arrowprops=dict(arrowstyle='-', color=MARK, lw=1.2)); x.text(4.845, 1.08, 'left over from a brighter galaxy', ha='right', fontsize=10, color=SOFT)
f.text(.012, .375, 'Its spectrum on 13 to 14 December 2025 (Webb, light of the neighbours removed)', fontsize=13, weight='bold')
f.savefig('figure.png')
