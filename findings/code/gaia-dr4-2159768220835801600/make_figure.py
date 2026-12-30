"""Draws the figure from the tables in this folder.
usage: uv run --with numpy,pandas,matplotlib,pillow python make_figure.py figure.webp"""
import os, sys
import numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from measure import nights, QUIET, H, res, AV, ccm
BL, OR, AQ, INK, GR = '#257de0', '#f47230', '#00b894', '#191919', '#555555'
plt.rcParams.update({'font.size': 10.5, 'axes.edgecolor': '#bbbbbb', 'axes.labelcolor': GR, 'xtick.color': GR, 'ytick.color': GR, 'text.color': INK, 'axes.spines.top': False, 'axes.spines.right': False, 'font.family': 'DejaVu Sans'})
MK = dict(g=(AQ, '^', 'ZTF green (g)'), r=(OR, 'o', 'ZTF red (r)'), i=(BL, 's', 'ZTF infrared (i)'))
fig = plt.figure(figsize=(9.6, 9.2), dpi=125); G = fig.add_gridspec(3, 1, hspace=.5, left=.085, right=.985, top=.905, bottom=.065, height_ratios=[1, 1.45, 1])
def tidy(a): a.grid(axis='y', color='#eeeeee', lw=.8); a.set_axisbelow(True)
def head(a, s): a.set_title(s, loc='left', fontsize=10.5, color=INK, weight='bold', pad=7)
year = lambda m: 2018 + (np.asarray(m, float) - 58119) / 365.25
g = pd.read_csv(H + 'gaia.csv'); g['mjd'] = g.day + 55197; m0 = g.g_flux[QUIET(g.mjd)].median(); g['f'] = 100 * g.g_flux / m0; g['e'] = 100 * g.g_flux_error / m0; g = g[g.e < 5]

a = fig.add_subplot(G[0]); tidy(a); head(a, 'All years: ZTF nights (each night in its most precise colour) and Gaia visits')
z = pd.read_csv(H + 'ztf_catalogue.csv'); z = z[z.catflags == 0]; z = z.join(z[QUIET(z.mjd)].groupby(['band', 'field']).mag.median().rename('lev'), on=['band', 'field']); z['d'] = z.mag - z.lev; z['s'] = np.hypot(z.magerr, .012)
n = nights(z, 'd', 's'); n = n.loc[n.groupby('n').e.idxmin()]; n = n[n.e < .05]; n['f'] = 100 * 10 ** (-.4 * n.f)
a.plot(year(n.t), n.f, 'o', color='#a3a3a3', ms=3.2, mew=0, label=f'ZTF, the {len(n)} nights with errors under 5%'); a.plot(year(g.mjd), g.f, 'D', color=INK, ms=4.6, mec='white', mew=.5, label=f'Gaia, {len(g)} visits')
a.axvspan(year(58492), year(58618), color='#ffe9dc', lw=0, zorder=0); a.set_ylim(50, 112); a.set_yticks([60, 80, 100]); a.set_xlim(2014.6, 2026.15); a.set_ylabel('% of normal light'); a.set_xlabel('year')
a.legend(frameon=False, loc='lower left', fontsize=9.5, handletextpad=.2, borderaxespad=.2)

a = fig.add_subplot(G[1]); tidy(a); head(a, 'The season of 2019, night by night (ZTF measured on the images)')
im = nights(pd.read_csv(H + 'ztf_images.csv'), 'flux', 'err'); im = im[(im.e < .12) & (im.t < 58650)]; x0 = 58484                      # 1 January 2019
a.axhspan(98, 102, color='#ececec', lw=0, zorder=0)
for b in 'gri': q = im[im.band == b]; c, mk, lab = MK[b]; a.errorbar(q.t - x0, 100 * q.f, 100 * q.e, fmt=mk, color=c, ms=6.5, mec='white', mew=.6, elinewidth=1.1, label=lab, zorder=3)
q = g[(g.mjd > 58470) & (g.mjd < 58650)]; a.errorbar(q.mjd - x0, q.f, q.e, fmt='D', color=INK, ms=7, mec='white', mew=.7, elinewidth=1.1, label='Gaia', zorder=4)
tk = [pd.Timestamp(d) for d in ('2018-12-15', '2019-01-01', '2019-02-01', '2019-03-01', '2019-04-01', '2019-05-01', '2019-06-01')]; a.set_xticks([(d - pd.Timestamp('2019-01-01')).days for d in tk], ['15 Dec', '1 Jan', '1 Feb', '1 Mar', '1 Apr', '1 May', '1 Jun'])
a.set_xlim(-18, 157); a.set_ylim(50, 113); a.set_yticks([60, 80, 100]); a.set_ylabel('% of normal light'); a.set_xlabel('2019')
a.text(13.5, 70, '23 January:\n41% lost', fontsize=9.5, ha='center', va='center')
a.annotate('normal on\n24 December', (-7.05, 100), xytext=(-7, 87), fontsize=9.5, ha='center', va='center', arrowprops=dict(arrowstyle='-', color='#888888', lw=.9, shrinkB=6))
a.annotate('normal from\n15 May', (134.4, 100.5), xytext=(146, 86), fontsize=9.5, ha='center', va='center', arrowprops=dict(arrowstyle='-', color='#888888', lw=.9, shrinkB=6))
a.legend(frameon=False, loc='lower center', bbox_to_anchor=(.53, .0), ncol=2, fontsize=9.5, handletextpad=.2, columnspacing=1.2, borderaxespad=.2)

a = fig.add_subplot(G[2]); tidy(a); head(a, 'Colour of the deepest visit, 23 January: Gaia prism spectra')
wl = np.arange(420, 1040, 5.); best = lambda law: AV[np.argmin([sum(((1 - (w * 10 ** (-.4 * k * law(l))).sum() / w.sum() - v) / e) ** 2 for l, w, v, e, _ in res) for k in AV])]
gray, ism = (lambda l: np.ones_like(l)), (lambda l: ccm(l, 3.1))
for law, c, st, lab in ((gray, '#8a8a8a', '-', 'same loss at every wavelength (fits)'), (ism, OR, '--', 'fine dust as between the stars (fits badly)')): a.plot(wl, 100 * (1 - 10 ** (-.4 * best(law) * law(wl))), st, color=c, lw=2, label=lab)
for l, w, v, e, _ in res: c = (w * l).sum() / w.sum(); a.errorbar([c], [100 * v], [100 * e], xerr=[[c - l.min()], [l.max() - c]], fmt='D', color=INK, ms=7, mec='white', mew=.7, elinewidth=1.2)
a.set_ylim(0, 78); a.set_yticks([0, 20, 40, 60]); a.set_xlim(420, 1035); a.set_ylabel('% of light lost'); a.set_xlabel('wavelength (nanometres)'); a.legend(frameon=False, loc='lower left', fontsize=9.5, borderaxespad=.2)
fig.text(.085, .97, 'A red dwarf that dimmed again and again from January to May 2019', fontsize=13.5, weight='bold', va='center')
fig.savefig(sys.argv[1], pil_kwargs=dict(quality=84, method=6) if sys.argv[1].endswith('webp') else {})
