"""Draws the figure from the tables. usage: python make_figure.py figure.webp"""
import sys, numpy as np, pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
BL, OR, INK, SEC, GRID = '#257de0', '#f47230', '#191919', '#666666', '#d9d9d9'
plt.rcParams.update({'font.size': 12, 'font.family': 'DejaVu Sans', 'text.color': INK, 'axes.labelcolor': SEC, 'xtick.color': SEC, 'ytick.color': SEC, 'axes.edgecolor': '#9c9c9c', 'axes.spines.top': False, 'axes.spines.right': False, 'axes.titlesize': 13, 'axes.titlelocation': 'left'})
f = plt.figure(figsize=(12, 10.2), dpi=110); gs = f.add_gridspec(2, 2, hspace=.36, wspace=.2, height_ratios=[1, 1.15])
S = pd.read_csv('spectrum_2001_03_31.csv'); a = f.add_subplot(gs[0, :])
a.semilogy(S.wavelength_A, S.storm_2001_03_31, color=OR, lw=1.4, label='31 March 2001, a great storm'); a.semilogy(S.wavelength_A, S.calm_median, color=BL, lw=1.4, label='calm nights, median')
for w, t in ((3914, 'N$_2^+$\n3914'), (4278, 'N$_2^+$\n4278'), (5200, 'N\n5200'), (5578, 'O\n5577'), (6275, 'O\n6300'), (6400, 'O\n6364')):
    y = S.storm_2001_03_31[abs(S.wavelength_A - w) < 45].max(); a.text(w, y * 1.25, t, ha='center', va='bottom', fontsize=11, linespacing=1.05)
a.set_ylim(3, 3e4); a.set_xlim(3800, 6800); a.legend(frameon=False, loc='upper center', bbox_to_anchor=(.33, 1.0)); a.set_xlabel('wavelength in vacuum (angstrom)'); a.set_ylabel('sky brightness (SDSS units)'); a.set_title('Blank sky over Apache Point during a storm and on calm nights')
G = pd.read_csv('storm_minus_calm.csv'); N = pd.read_csv('nights.csv'); sub = gs[1, 0].subgridspec(2, 1, hspace=.12); ax = [f.add_subplot(sub[0]), f.add_subplot(sub[1])]
for a, s, c, name in zip(ax, ('APO', 'LCO'), (BL, OR), ('Apache Point', 'Las Campanas')):
    g = G[(G.site == s) & (G.wavelength_A < 4000)]; m = g.N2plus_model_area_1; k = (g.storm_minus_calm_R_per_A * m).sum() / (m * m).sum(); n = ((N.dst <= -100) & N.period.str.startswith(s)).sum()
    a.axhline(0, color=GRID, lw=1, zorder=0); a.plot(g.wavelength_A, k * m, color='#9c9c9c', lw=1.5); a.plot(g.wavelength_A, g.storm_minus_calm_R_per_A, color=c, lw=2); a.set_ylim(-.7, 5.4); a.set_yticks([0, 2, 4]); a.text(3851, 4.85, f'{name}, {n} storm nights', va='center')
ax[0].tick_params(labelbottom=False); ax[1].set_xlabel('wavelength in vacuum (angstrom)'); ax[1].set_ylabel('extra light on storm nights\n(rayleigh per angstrom)', y=1.06); ax[0].set_title('Storm nights minus calm nights\n(grey: calculated N$_2^+$ band)')
ax[0].text(3920, 2.2, 'N$_2^+$ 3914', color=SEC); ax[1].text(3889, 2.2, '3889,\nnot analysed', color=SEC, ha='center', va='bottom', fontsize=10, linespacing=1.05)
a = f.add_subplot(gs[1, 1]); a.set_yscale('symlog', linthresh=5, linscale=.9); a.axhline(0, color=GRID, lw=1, zorder=0); a.axvline(100, color=SEC, lw=1.2, ls=(0, (6, 4)), zorder=0)
for s, c, mk, name in (('APO', BL, 'o', 'Apache Point, 2000-2025'), ('LCO', OR, 's', 'Las Campanas, 2023-2025')):
    n = N[N.period.str.startswith(s)]; q = n.dst <= -100; a.plot(-n.dst[~q], n.R3914[~q], mk, ms=3, color=c, alpha=.3, mew=0); a.plot(-n.dst[q], n.R3914[q], mk, ms=8, color=c, mec='white', mew=1, label=name)
a.set_yticks([-10, -5, 0, 5, 10, 20, 50, 100], ['-10', '-5', '0', '5', '10', '20', '50', '100']); a.minorticks_off(); a.set_ylim(-14, 220); a.set_xlim(-60, 370); a.legend(frameon=False, loc='lower right', handletextpad=.2); a.text(106, 150, 'storm nights', color=SEC); a.set_xlabel('storm strength, minus Dst (nanotesla)'); a.set_ylabel('N$_2^+$ 3914 above the average night (rayleigh)'); a.set_title('One point per night')
f.savefig(sys.argv[1], bbox_inches='tight', facecolor='white', pil_kwargs=dict(quality=82, method=6) if sys.argv[1].endswith('webp') else None)
