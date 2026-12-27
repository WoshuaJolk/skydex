"""Draws the figure of the entry from the tables beside this file.
Run: uv run --with numpy,pandas,matplotlib,pillow python make_figure.py OUTPUT.webp PICTURE.jpg
PICTURE.jpg: Pan-STARRS1 colour picture, 420 x 420 pixels, 0.06 degrees wide, centred on RA 95.215, Dec -8.4975, from CDS hips2fits
(https://alasky.cds.unistra.fr/hips-image-services/hips2fits, hips=CDS/P/PanSTARRS/DR1/color-i-r-g, projection=TAN)."""
import os, sys
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image

out, pic = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
os.chdir(os.path.dirname(os.path.abspath(__file__)))
INK, INK2, BLUE, ORANGE, GREY = '#191919', '#666666', '#257de0', '#f47230', '#9c9c9c'
plt.rcParams.update({'font.size': 11, 'font.family': 'DejaVu Sans', 'axes.edgecolor': GREY, 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2, 'text.color': INK})
p, h, s, cs, px = (pd.read_csv(f) for f in ('gaia_photometry.csv', 'sn2018hna_photometry.csv', 'spectra_for_figure.csv', 'comparison_spectra.csv', 'rp_pixels.csv'))
SHIFT, DG, DRP, AV = 17, 3.58, 2.97, 4.75   # SN 2018hna: from measure.py
fig = plt.figure(figsize=(12, 10.4))

def head(x, y, a, b):
    fig.text(x, y, a, fontsize=13, weight='bold'); fig.text(x, y - .022, b, fontsize=10, color=INK2)

# pictures: the galaxy before the event, and the place on three SkyMapper images (z band)
head(.03, .967, 'Where, and a second telescope', 'Pan-STARRS (3.6 arcmin); SkyMapper below (20 arcsec)')
ax = fig.add_axes([.03, .688, .325, .237]); im = Image.open(pic).convert('RGB'); n = im.size[0]; k = n / .06; H = .237 * 10.4 / (.325 * 12) * n
x0, y0 = n / 2 - (95.20962 - 95.215) * np.cos(np.radians(8.4975)) * k, n / 2 - (-8.49844 + 8.4975) * k
ax.imshow(im); ax.set(xlim=(0, n), ylim=(210 + H / 2, 210 - H / 2), xticks=[], yticks=[])
ax.add_patch(plt.Circle((x0, y0), 11, fill=False, color='white', lw=1.8)); ax.text(x0 + 16, y0 - 10, 'Gaia16azv', color='white', fontsize=11, weight='bold'); ax.text(120, 126, 'UGCA 127', color='white', fontsize=11)
cut = pd.read_csv('skymapper_cutouts.csv')
for i, (name, lab) in enumerate((('20150307094137-05', 'March 2015'), ('20161031172547-06', '31 October 2016'), ('20191226144324-09', 'December 2019'))):
    q = cut[cut.image == name].sort_values('row').iloc[:, 2:].to_numpy(); kern = np.exp(-.5 * (np.arange(-3, 4) / 1.2) ** 2); kern /= kern.sum()
    q = np.apply_along_axis(np.convolve, 0, np.apply_along_axis(np.convolve, 1, q, kern, 'same'), kern, 'same')     # light smoothing, 1.2 pixels
    ax = fig.add_axes([.03 + i * .1115, .565, .102, .102 * 12 / 10.4 * .93]); ax.imshow(q, cmap='gray_r', vmin=-.6, vmax=2.2, extent=(-10.2, 10.2, -10.2, 10.2), aspect='auto'); ax.set(xticks=[], yticks=[])
    ax.add_patch(plt.Circle((0, 0), 3.4, fill=False, color=ORANGE, lw=1.8)); ax.text(.5, -.05, lab, transform=ax.transAxes, fontsize=9.5, color=INK2, ha='center', va='top')

# light curve
head(.43, .967, 'It rose for weeks and dropped, like SN 2018hna', 'Gaia visits; day 0 is 2 August 2016. After day 102, G fades like cobalt-56, RP more slowly')
ax = fig.add_axes([.43, .565, .55, .36])
for c, d in (('g', DG), ('rp', DRP)):
    q = h[h[c].notna() & (h.day - SHIFT < 266)]; ax.plot(q.day - SHIFT, q[c] + d, '-o', color=GREY, lw=1.6, ms=5, mfc='white', mec=GREY, zorder=1)
ax.text(133, 17.72, 'SN 2018hna, seen by Gaia,\ndimmed and shifted to match', color=INK2, fontsize=10, va='bottom')
for c, e, col, lab, xy in (('g', 'e_g', BLUE, 'G (visible light)', (4, 19.55)), ('rp', 'e_rp', ORANGE, 'RP (red light)', (4, 16.55))):
    ax.errorbar(p.day, p[c], p[e], fmt='o', ms=8, color=col, mec='white', mew=1, ecolor=col, zorder=3); ax.text(*xy, lab, fontsize=10.5); ax.plot(xy[0] - 6, xy[1] - .06, 'o', color=col, ms=6)
ax.set(ylim=(20.9, 16.2), xlim=(-24, 268), xlabel='days after the alert', ylabel='magnitude'); ax.grid(axis='y', color='#ececec', lw=.8); ax.set_axisbelow(True)

# spectra
def spec(ax, lab, off, col, name, up=.17):
    r = s[s.label == lab].sort_values('wavelength_nm'); r = r[(r.wavelength_nm > 715) & (r.wavelength_nm < 965)]
    ax.fill_between(r.wavelength_nm, r.relative_flux - r.error + off, r.relative_flux + r.error + off, color=col, alpha=.22, lw=0); ax.plot(r.wavelength_nm, r.relative_flux + off, color=col, lw=2)
    ax.text(718, float(np.interp(735, r.wavelength_nm, r.relative_flux)) + off + up, name, fontsize=10.5)
def frame(ax, y1):
    ax.axvspan(849.8 * 1.00244, 866.2 * 1.00244, color='#e4e4e4', lw=0, zorder=0); ax.set(xlim=(712, 968), ylim=(.2, y1), yticks=[], xlabel='wavelength (nanometres)')
    for v in ('left', 'right', 'top'): ax.spines[v].set_visible(False)
head(.03, .467, 'Calcium gas coming toward us', 'blue: Gaia16azv; dashed: SN 2018hna behind dust; bar: calcium at rest')
ax = fig.add_axes([.03, .065, .45, .365]); frame(ax, 4.35)
spec(ax, 'days 0-7', 2.45, BLUE, 'days 0 to 7 (5 visits)'); spec(ax, 'days 49-81', 1.2, BLUE, 'days 49 and 81', .3); spec(ax, 'days 102-255', 0, BLUE, 'days 102 to 255 (5 visits)')
for d, off in ((31, 2.45), (83, 1.2), (126, 0)):
    q = cs[(cs.alert == 'Gaia18dff') & ((cs.day - d).abs() < 1)]; l = np.interp(q.pixel, px.pixel, px.rp_wavelength_nm); f = q.flux / np.interp(q.pixel, px.pixel, px.rp_response) * 10 ** (-.4 * AV * .62 * (800. / l) ** 1.6)
    o = np.argsort(l); l, f = l[o], f.to_numpy()[o]; f = f / np.median(f[(l > 765) & (l < 945)]); k = (l > 720) & (l < 960); ax.plot(l[k], f[k] + off, color=INK, lw=1.2, ls=(0, (4, 3)), zorder=4)
ax.annotate('absorbed by gas\ncoming toward us', (827, 3.32), (790, 3.98), fontsize=10, ha='center', color=INK2, arrowprops=dict(arrowstyle='-', color=INK2, lw=1)); ax.text(893, 4.17, 'calcium\nglows', fontsize=10, color=INK2, va='center')
head(.53, .467, 'Other alerts, same instrument', 'both kinds of supernova show it; the red nova (merging stars) does not')
ax = fig.add_axes([.53, .065, .45, .365]); frame(ax, 4.35)
spec(ax, 'type Ic SN2017ein', 2.45, ORANGE, 'supernova SN 2017ein (type Ic, no hydrogen)'); spec(ax, 'type II SN 2017eaw', 1.2, ORANGE, 'supernova SN 2017eaw (type II, hydrogen)'); spec(ax, 'red nova AT 2018bwo', 0, GREY, 'red nova AT 2018bwo', .36)
fig.savefig(out.replace('.webp', '.png'), dpi=110); im = Image.open(out.replace('.webp', '.png')).convert('RGB'); os.remove(out.replace('.webp', '.png'))
for qual in range(88, 40, -4):
    im.save(out, quality=qual, method=6)
    if os.path.getsize(out) < 145 * 1024: break
print(im.size, os.path.getsize(out) // 1024, 'KB, quality', qual)
