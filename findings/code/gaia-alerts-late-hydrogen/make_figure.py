"""Draws the figure of the entry from late_spectra.csv and brightness.csv beside this file.
Run: uv run --with numpy,pandas,matplotlib,pillow python make_figure.py OUTPUT.webp"""
import os, sys
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image

out = os.path.abspath(sys.argv[1]); os.chdir(os.path.dirname(os.path.abspath(__file__)))
INK, INK2, BLUE, ORANGE, GREY = '#191919', '#666666', '#257de0', '#f47230', '#9c9c9c'
plt.rcParams.update({'font.size': 11, 'font.family': 'DejaVu Sans', 'axes.edgecolor': GREY, 'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2, 'text.color': INK})
s, b = pd.read_csv('late_spectra.csv'), pd.read_csv('brightness.csv')
b = b[b.alert != 'Gaia18apd']   # SN 2018gn, perhaps not a supernova: see the entry
fig = plt.figure(figsize=(12, 6.2))
def head(x, a, c): fig.text(x, .945, a, fontsize=13, weight='bold'); fig.text(x, .905, c, fontsize=10, color=INK2)

head(.03, 'A glow where hydrogen shines', 'median Gaia spectrum, 100 to 450 days after the alert; band: middle half')
ax = fig.add_axes([.03, .115, .44, .75]); ax.axvline(656.3, color='#dddddd', lw=6, zorder=0); ax.text(676, 7.2, 'H-alpha (hydrogen)', color=INK2, fontsize=10)
for g, off, col, lab in (('candidate A', 4.1, BLUE, '34 stronger candidates'), ('candidate B', 2.7, BLUE, '13 weaker candidates'), ('interacting', .9, ORANGE, '%d typed interacting supernovae'), ('type II', -1.1, GREY, '%d typed ordinary type II')):
    q = s[s.group == g].pivot_table(index='rest_wavelength_nm', columns='alert', values='relative_flux'); q = q[q.notna().sum(axis=1) >= max(5, .5 * q.shape[1])]; m, lo, hi = q.median(axis=1), q.quantile(.25, axis=1), q.quantile(.75, axis=1)
    ax.fill_between(q.index, lo + off, hi + off, color=col, alpha=.2, lw=0); ax.plot(q.index, m + off, color=col, lw=2.2); ax.text(702, float(np.interp(740, q.index, hi)) + off + .22, lab % q.shape[1] if '%' in lab else lab, fontsize=10.5)
ax.set(xlim=(612, 800), yticks=[], xlabel='wavelength at the redshift of the object (nanometres)')
for v in ('left', 'right', 'top'): ax.spines[v].set_visible(False)

head(.55, 'Still bright when ordinary supernovae have faded', 'absolute G magnitude, corrected for dust in our Galaxy')
ax = fig.add_axes([.59, .115, .39, .75])
for g, col, z, al in (('type II', GREY, 1, .9), ('candidate', BLUE, 2, .6)):
    for _, r in b[b.group == g].groupby('alert'): ax.plot(r.days, r.M_G, '-o', color=col, lw=1.3, ms=3.5, alpha=al, zorder=z)
ax.axhline(-16.5, color=INK, lw=1, ls=(0, (4, 3))); ax.text(692, -16.42, 'our limit', ha='right', va='top', fontsize=10, color=INK2)
ax.text(405, -19.3, '47 candidates', fontsize=10.5); ax.text(415, -13.3, 'typed ordinary type II', fontsize=10.5)
ax.set(xlim=(85, 700), ylim=(-11.2, -20.2), xlabel='days after the alert (at the object)', ylabel='absolute magnitude'); ax.grid(axis='y', color='#ececec', lw=.8); ax.set_axisbelow(True)
png = out.replace('.webp', '.png'); fig.savefig(png, dpi=110); im = Image.open(png).convert('RGB'); os.remove(png)
for qual in range(88, 40, -4):
    im.save(out, quality=qual, method=6)
    if os.path.getsize(out) < 145 * 1024: break
print(im.size, os.path.getsize(out) // 1024, 'KB, quality', qual)
