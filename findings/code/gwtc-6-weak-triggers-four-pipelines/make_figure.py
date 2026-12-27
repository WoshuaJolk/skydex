"""Figure of the entry from o4c_triggers.csv. usage: make_figure.py <figure.webp>"""
import os, sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np, pandas as pd
d = pd.read_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'o4c_triggers.csv')); INK, GREY, GRID = '#191919', '#666666', '#e7e7e7'
BLUE, ORANGE, AQUA = '#257de0', '#f47230', '#00b894'; N = 29; k = np.arange(1, 133); top = lambda c, m=132: np.sort(d[c].values)[:m]
plt.rcParams.update({'font.size': 12, 'text.color': INK, 'axes.edgecolor': '#c9c9c9', 'xtick.color': GREY, 'ytick.color': GREY, 'axes.labelcolor': GREY, 'svg.fonttype': 'none'})
fig, ax = plt.subplots(1, 2, figsize=(12.4, 5.6), dpi=130); fig.subplots_adjust(left=.065, right=.985, bottom=.115, top=.84, wspace=.2)
combined = np.array([top(c) for c in ('share_forest', 'share_boosted', 'share_logistic', 'share_second_o4c', 'share_second_o4ab')])
for a in ax: a.grid(color=GRID, lw=.8); a.set_axisbelow(True); [a.spines[s].set_visible(False) for s in ('top', 'right')]; a.tick_params(length=0)
a = ax[0]; a.fill_between(k, 100 * combined.min(0), 100 * combined.max(0), color=BLUE, alpha=.22, lw=0, label='Trained combinations (range of five)')
a.plot(k, 100 * top('share_sum_log_far'), color=AQUA, lw=2, label='Simple sum of log(1/FAR)'); a.plot(k, 100 * top('share_highest_p_astro'), color=ORANGE, lw=2, label='Highest p_astro of any pipeline')
a.axvline(13, color=GREY, lw=1.5, dashes=(6, 4)); a.text(15, 69.5, 'best 13 (top 1%)', color=GREY, va='top'); a.set(xlim=(0, 132), ylim=(0, 70), xlabel='Number of best-ranked triggers, of 1,322'); a.set_yticks(range(0, 71, 10)); a.set_yticklabels([f'{y}%' for y in range(0, 71, 10)])
a.set_title("Share of LVK's simulated weak signals\nranked at least that high", loc='left', fontsize=13, color=INK, pad=10); a.legend(frameon=False, loc='lower right', labelcolor=INK, fontsize=11, borderaxespad=.2)
a = ax[1]; m = 30; a.plot([0, m], [0, m], color=GREY, lw=1.5, dashes=(6, 4)); a.plot([0, m], [0, m / 2], color=GREY, lw=1.5, dashes=(2, 3))
a.text(15.2, 13.9, 'if every one\nwere real', color=GREY, va='center'); a.text(24.9, 10.9, 'if half\nwere real', color=GREY, va='center')
a.fill_between(k[:m], N * combined.min(0)[:m], N * combined.max(0)[:m], color=BLUE, alpha=.22, lw=0); a.plot(k[:m], N * top('share_sum_log_far')[:m], color=AQUA, lw=2); a.plot(k[:m], N * top('share_highest_p_astro')[:m], color=ORANGE, lw=2)
lo, hi = N * combined.min(0)[12], N * combined.max(0)[12]; a.plot([13, 13], [lo, hi], color=BLUE, lw=3, solid_capstyle='round'); a.text(17.2, 5.55, 'trained combinations', fontsize=11, color=INK, va='center'); a.text(22.6, 3.45, 'simple sum', fontsize=11, color=INK, va='center'); a.text(20.2, 1.2, 'highest p_astro', fontsize=11, color=INK, va='center')
a.annotate(f'best 13:\n{lo:.1f} to {hi:.1f}\nin the band', (13, hi + .15), (11.6, 9.6), color=INK, va='center', arrowprops=dict(arrowstyle='-', color=GREY, lw=1))
a.set(xlim=(0, m), ylim=(0, 15), xlabel='Number of best-ranked triggers, of 1,322'); a.set_yticks(range(0, 16, 5)); a.set_title("Real mergers expected among them,\nif 29 of the 1,322 are real (LVK's estimate)", loc='left', fontsize=13, color=INK, pad=10)
fig.savefig(sys.argv[1], pil_kwargs=dict(quality=88))
