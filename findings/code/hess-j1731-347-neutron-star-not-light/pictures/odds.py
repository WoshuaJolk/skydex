"""Normal star or light star: how the odds change with the distance.

usage: python odds.py DATA_DIR OUT_DIR      (reads DATA_DIR/../../tables/odds_vs_distance.csv)
"""
import sys
import numpy as np
from style import mpl, fig_to_image, save_webp, BG, INK, DIM, RULE, BLUE, ORANGE, AQUA, GREY

data, out = sys.argv[1], sys.argv[2]; T = np.genfromtxt(f'{data}/../../tables/odds_vs_distance.csv', delimiter=',', names=True); plt = mpl(); D = T['distance_kpc']; ln10 = np.log(10)
x = np.linspace(1.6, 3.6, 201); g = lambda k: np.interp(x, D, T[k])
fig = plt.figure(figsize=(9, 7.2), dpi=100); a = fig.add_axes([0.115, 0.345, 0.845, 0.50]); b = fig.add_axes([0.115, 0.095, 0.845, 0.165])
fig.text(0.04, 0.950, 'Normal or light? The distance decides', fontsize=19, fontweight=600, color=INK, va='center')
fig.text(0.04, 0.907, 'Odds from the same X-ray data, for a surface of carbon, with or without a hot or hydrogen patch', fontsize=12.5, color=DIM, va='center')
a.axhspan(-1, 1, color=INK, alpha=0.07, lw=0); a.axhline(0, color=DIM, lw=1.2, ls=(0, (6, 4)))
for k, c in (('nuclear_small', ORANGE), ('nuclear_nuclear', AQUA), ('free_free', BLUE)): a.plot(x, g(f'ln_odds_one_patch_all_surfaces_{k}') / ln10, color=c, lw=2.6)
a.text(2.19, -2.25, 'light star is small,\nlike a quark star', color=ORANGE, fontsize=12.5, fontweight=600, linespacing=1.25, va='center'); a.text(1.80, -1.42, 'light star has a\nnormal radius', linespacing=1.25, va='center', color=AQUA, fontsize=12.5, fontweight=600); a.text(1.93, 0.80, 'any radius for both', color=BLUE, fontsize=12.5, fontweight=600)
a.text(3.58, -0.78, 'the data cannot tell (within 10 to 1)', fontsize=11.5, color=DIM, ha='right'); a.text(1.615, 1.72, '▲ a normal star, 1.2 to 2 Suns', fontsize=12, color=INK, family='DejaVu Sans'); a.text(3.58, -2.75, '▼ a light star, 0.6 to 1 Sun', fontsize=12, color=INK, ha='right', family='DejaVu Sans')
a.set(xlim=(1.6, 3.6), ylim=(-3, 2.05)); a.set_yticks([-2, -1, 0, 1, 2], ['1 to 100', '1 to 10', 'even', '10 to 1', '100 to 1']); a.set_xticks([]); a.tick_params(length=0); a.spines['bottom'].set_visible(False)
p = np.exp(g('ln_distance_likelihood')); b.fill_between(x, 0, p, color=GREY, alpha=0.35, lw=0); b.plot(x, p, color=GREY, lw=2); b.set(xlim=(1.6, 3.6), ylim=(0, 1.12), xlabel='distance (kiloparsecs)'); b.set_yticks([]); b.spines['left'].set_visible(False); b.tick_params(length=0); b.set_xticks([1.6, 2, 2.4, 2.8, 3.2, 3.6])
b.set_title('How well each distance fits the dust cloud and the massive neighbour star', loc='left', fontsize=12.5, color=DIM, pad=6)
save_webp(fig_to_image(fig), f'{out}/odds.webp')
