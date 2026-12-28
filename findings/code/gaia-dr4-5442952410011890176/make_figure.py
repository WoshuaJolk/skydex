"""Draws the figure from the tables in this folder.   uv run --with numpy,pandas,matplotlib,pillow python make_figure.py [output.webp]"""
import io, os, sys, numpy as np, pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
out = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else None; os.chdir(os.path.dirname(os.path.abspath(__file__))); year = lambda m: 2000 + (np.asarray(m, float) - 51544.5) / 365.25; mag = lambda f: 23.9 - 2.5 * np.log10(f)
S = pd.read_csv('gaia_star.csv'); F = pd.read_csv('gaia_field.csv'); K = pd.read_csv('skymapper.csv'); D = pd.read_csv('decam.csv'); A = pd.read_csv('atlas.csv'); M = pd.read_csv('decam_sums.csv').set_index('images')
BLUE, ORANGE, GREEN, GREY, INK = '#1f5fa8', '#d9730d', '#0b8a6a', '#8a8f98', '#22262b'
plt.rcParams.update({'font.size': 11.5, 'font.family': 'DejaVu Sans', 'axes.edgecolor': '#9aa0a6', 'axes.labelcolor': INK, 'xtick.color': INK, 'ytick.color': INK, 'axes.spines.top': False, 'axes.spines.right': False})
fig = plt.figure(figsize=(10.4, 8.6)); g = fig.add_gridspec(2, 2, height_ratios=[1.25, 1], hspace=.46, wspace=.24); a = fig.add_subplot(g[0, :]); b = fig.add_subplot(g[1, 0]); c = fig.add_subplot(g[1, 1])
no = F[(F.passes_of_the_star == 0) & (F.recorded > .9 * F.similar_stars)]
a.plot(year(A.mjd), mag(A.flux_uJy.clip(lower=0) + 3 * A.error_uJy), 'v', ms=3.6, color=GREY, alpha=.75, mew=0, label='ATLAS: not seen (limit)')
k = K[K.flux_uJy.notna() & (K.mjd > 57250) & K['filter'].isin(list('gr')) & (K.limit_3sigma_mag > 19.8)]; a.plot(year(k.mjd), mag(k.flux_uJy.clip(lower=0) + 3 * k.error_uJy), 'v', ms=5, color=ORANGE, mfc='none', label='SkyMapper: not seen (limit)')
q = D[D.flux_uJy.notna() & (D.mjd < 56400) & D['filter'].isin(list('gri'))]; a.plot(year(q.mjd), mag(q.flux_uJy.clip(lower=0) + 3 * q.error_uJy), 'v', ms=5, color=GREEN, mfc='none', label='DECam: not seen (limit)')
a.plot(year(no.first_mjd), np.full(len(no), 18.15), '|', ms=9, color=BLUE, mew=1.2, label='Gaia: not recorded')
a.plot(year(S.mjd), S.G, 'o', ms=5, color=BLUE, label='Gaia G: seen'); k = K[(K.mjd > 56960) & (K.mjd < 57250) & (K['filter'] == 'g') & (K.flux_uJy > 5 * K.error_uJy)]; a.plot(year(k.mjd), mag(k.flux_uJy), 's', ms=5, color=ORANGE, label='SkyMapper g: seen')
for n, t, dx in (('g_2014', 'g', -.32), ('i_2018', 'i', .2), ('r_2019', 'r', .2), ('g_2021', 'g', .2)):
    v = M.loc[n]; x = year(D[(D['filter'] == n[0]) & (year(D.mjd).astype(int) == int(n[2:]))].mjd.mean()); a.errorbar(x, mag(v.flux_uJy), yerr=1.0857 * v.error_uJy / v.flux_uJy, fmt='D', ms=5.5, color=GREEN, capsize=0, label='DECam: seen' if n == 'g_2014' else None); a.text(x + dx, mag(v.flux_uJy), t, color=GREEN, va='center')
q = D[(D.mjd > 56960) & (D.mjd < 57250) & (D['filter'] == 'i')]; a.plot(year(q.mjd), mag(q.flux_uJy), 'D', ms=5.5, color=GREEN)
a.set(ylim=(26.2, 17.8), xlim=(2012.8, 2027.1), ylabel='Magnitude (brighter upwards)'); a.set_xticks(range(2013, 2028, 2)); a.legend(loc='upper center', bbox_to_anchor=(.48, -.075), fontsize=9.6, frameon=False, ncol=4, columnspacing=1.3, handletextpad=.3); a.set_title('Seen bright once, in 2014-15', loc='left', fontsize=13, color=INK, fontweight='bold')
b.axvspan(year(S.mjd.min()), year(S.mjd.max()), color=BLUE, alpha=.08, lw=0); b.errorbar(year(S.mjd), S.G, yerr=S.G_error, fmt='o', ms=5, color=BLUE, lw=1); b.set(ylim=(19.32, 18.6), xlim=(2014.4, 2016.06), ylabel='Gaia G magnitude'); b.set_title('The bright state', loc='left', fontsize=13, color=INK, fontweight='bold')
for x in year(no.first_mjd): b.plot([x, x], [19.32, 19.26], color=INK, lw=1.6) if x < 2016 else None
b.set_xticks([2014 + i / 12 for i in (7, 10, 13, 16, 19, 22)]); b.set_xticklabels(['Aug', 'Nov', 'Feb', 'May', 'Aug', 'Nov']); b.set_xlabel('2014                                 2015', labelpad=2); b.text(year(56876), 19.235, 'not there', ha='center', fontsize=10, color=INK); b.text(year(57352), 19.235, 'not there', ha='center', fontsize=10, color=INK)
c.axhspan(79, 90, color=BLUE, alpha=.18, lw=0); c.text(2026.9, 93, 'its brightness in early 2015', color=BLUE, ha='right', fontsize=10); c.axhline(0, color='#c8ccd1', lw=1); c.errorbar(year(A.mjd), A.flux_uJy, yerr=A.error_uJy, fmt='o', ms=3, color=INK, ecolor='#b5bac1', elinewidth=1); c.set(ylim=(-65, 108), xlim=(2015.6, 2027.1), ylabel='Light at the place (microjansky)'); c.set_title('ATLAS since then: nothing', loc='left', fontsize=13, color=INK, fontweight='bold'); c.set_xticks(range(2016, 2028, 2))
for x in (a, b, c): x.grid(axis='y', color='#eceef1', lw=.8); x.set_axisbelow(True)
z = io.BytesIO(); fig.savefig(z, dpi=150, bbox_inches='tight', facecolor='white'); im = Image.open(z).convert('RGB'); print(im.size)
if out: im.save(out, 'WEBP', quality=84, method=6); print(os.path.getsize(out) // 1024, 'KB')
