"""One star, one set of photons: published or measured dust, with or without the soft light that only one camera sees.

usage: python steps.py DATA_DIR OUT_DIR
numbers.json holds median and 68% range of each case, mass_curves.json the posterior densities behind the curves.
"""
import json, sys
import numpy as np
from style import mpl, fig_to_image, save_webp, BG, INK, DIM, RULE, BLUE, ORANGE, AQUA, GREY

data, out = sys.argv[1], sys.argv[2]
N = json.load(open(f'{data}/numbers.json')); D = json.load(open(f'{data}/mass_curves.json')); plt = mpl(); M, ref = N['masses'], N['reference']; x = np.array(D['grid'])
rows = [('published', 'Published in 2022', None, None), ('as_published_refit', '2022 recipe, refitted', False, False), ('dust_fixed', 'Dust that fits the glow', True, False),
        ('camera_fixed', 'Disputed soft light left out', False, True), ('both_fixed', 'Both', True, True),
        ('same_distance', 'Dust, camera and star free,\n2.5 kiloparsecs away', None, None), ('no_pn_no_cut', 'The same with only MOS and\nChandra, 0.5 to 8 keV', None, None),
        ('all_free', 'XMM-Newton again,\ndistance free as well', None, None)]
fig = plt.figure(figsize=(9, 8.9), dpi=100); a = fig.add_axes([0.43, 0.102, 0.54, 0.720])
fig.text(0.04, 0.951, 'Two things made this neutron star look light', fontsize=19, fontweight=600, color=INK, va='center')
fig.text(0.04, 0.909, 'XMM-Newton data, 2.5 kiloparsecs away unless said. Curves: probability; bars: 68% range', fontsize=12.5, color=DIM, va='center')
lo, hi = ref['usual range']; a.axvspan(lo, hi, color=INK, alpha=0.06, lw=0); a.axvline(ref['lightest precise mass'], color=DIM, lw=1.4, ls=(0, (6, 4)), zorder=1)
a.text(lo + 0.035, len(rows) - 0.34, f'neutron stars weighed\nprecisely: {lo:.2f} and up', fontsize=11.5, color=DIM, va='bottom', linespacing=1.25)
top = max(max(v) for v in D['density'].values())
for i, (key, lab, dust, cam) in enumerate(rows):
    y = len(rows) - 1 - i; m, l, h = M[key]; col = ORANGE if key == 'both_fixed' else AQUA if key in ('same_distance', 'no_pn_no_cut', 'all_free') else BLUE if key != 'published' else GREY
    if key in D['density']: d = np.array(D['density'][key]) / top * 0.80; a.fill_between(x, y, y + d, color=col, alpha=0.30, lw=0, zorder=2); a.plot(x, y + d, color=col, lw=1.8, zorder=3)
    a.plot([l, h], [y, y], color=col, lw=3, solid_capstyle='round', zorder=4); a.scatter([m], [y], s=90, color=col, edgecolor=BG, lw=2, zorder=5)
    row = lambda f: a.get_position().y0 + (y + f + 0.30) / 8.70 * a.get_position().height
    fig.text(0.40, row(0.22), f'{m:.2f}', fontsize=21 if key == 'both_fixed' else 17, fontweight=600 if key == 'both_fixed' else 400, color=INK, ha='right', va='center')
    fig.text(0.04, row(0.36 if dust is not None else 0.22), lab, fontsize=13.5, color=INK, va='center', linespacing=1.3, fontweight=600 if key == 'both_fixed' else 400)
    if dust is not None:
        for j, (w, on) in enumerate((('dust', dust), ('soft light', cam))): fig.text(0.04 + 0.105 * j, row(0.07), f"{'●' if on else '○'} {w}", fontsize=11.5, color=INK if on else DIM, va='center', family='DejaVu Sans')
    a.axhline(y, color=RULE, lw=1, zorder=0)
a.set(xlim=(0.3, 2.0), ylim=(-0.30, 8.40), xlabel='mass (Suns)'); a.set_yticks([]); a.spines['left'].set_visible(False); a.set_xticks([0.4, 0.8, 1.2, 1.6, 2.0]); a.tick_params(length=0)
fig.text(0.04, 0.040, '● corrected   ○ as in 2022', fontsize=11.5, color=DIM, family='DejaVu Sans')
save_webp(fig_to_image(fig), f'{out}/steps.webp')
