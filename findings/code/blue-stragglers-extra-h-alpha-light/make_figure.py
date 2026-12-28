"""Draws figure.webp from the attached tables. Run: uv run --with numpy,pandas,matplotlib,pillow python make_figure.py [output file]"""
import sys, pandas as pd, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

BLUE, ORANGE, INK, SOFT = '#257de0', '#f47230', '#191919', '#666666'
plt.rcParams.update({'font.size': 11, 'text.color': INK, 'axes.edgecolor': '#bbbbbb', 'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.labelcolor': SOFT})
stars, quiet, prof = pd.read_csv('stars.csv'), pd.read_csv('quiet_stars.csv'), pd.read_csv('profiles.csv')
top = stars[(stars.no_companion1 == 1) & (stars.nocomp2 == 1) & stars.vsx_type.isna() & stars.earlier_halpha.isna()].sort_values('score1', ascending=False).head(6)
peak = prof[prof.gaia_dr3.isin(top.gaia_dr3) & (prof.velocity_km_s.abs() < 1800)].observed.max()
fig = plt.figure(figsize=(11, 10.4), facecolor='white')
g = fig.add_gridspec(3, 3, height_ratios=[1, 1, 1.45], hspace=.42, wspace=.12, left=.075, right=.975, top=.925, bottom=.07)
fig.text(.075, .965, 'Hydrogen line (H-alpha) of six stars: observed, and expected from the other lines of the same star', fontsize=12.5)
for k, r in enumerate(top.itertuples()):
    a = fig.add_subplot(g[k // 3, k % 3])
    q = prof[(prof.gaia_dr3 == r.gaia_dr3) & (prof.velocity_km_s.abs() < 1800)]
    a.fill_between(q.velocity_km_s, q.expected, q.observed, where=q.observed > q.expected, color=BLUE, alpha=.14, lw=0)
    a.plot(q.velocity_km_s, q.expected, color=SOFT, lw=1.6, ls=(0, (4, 2)), label='expected')
    a.plot(q.velocity_km_s, q.observed, color=BLUE, lw=2, label='observed')
    a.set_title(f'Gaia DR3 {r.gaia_dr3}', fontsize=10, loc='left', color=INK)
    a.set_ylim(.4, peak + .06); a.set_xlim(-1800, 1800); a.set_xticks([-1000, 0, 1000]); a.set_yticks([.5, 1, 1.5])
    a.grid(axis='y', color='#eeeeee'); a.set_axisbelow(True)
    for s in ('top', 'right'): a.spines[s].set_visible(False)
    if k % 3: a.set_yticklabels([])
    else: a.set_ylabel('brightness (surroundings = 1)', fontsize=9.5)
    if k > 2: a.set_xlabel('velocity (km/s)')
    if k == 0: a.legend(frameon=False, fontsize=9.5, loc='lower right', handlelength=1.8, borderaxespad=0)
a = fig.add_subplot(g[2, :])
for d, c, m, n in ((quiet[quiet.periodic == 1], ORANGE, 's', 'no extra light'), (stars[stars.wave_period_d.notna()], BLUE, 'o', 'extra light in H-alpha')):
    d = d[(d.amp_g > 0) & (d.amp_r > 0)]
    a.scatter(d.wave_period_d, d.amp_r / d.amp_g, s=58, color=c, marker=m, edgecolor='white', lw=1.2, label=f'{n} ({len(d)} stars)', zorder=3)
a.axhline(1, color='#999999', lw=1); a.set_xscale('log'); a.set_yscale('log')
a.set_xticks([.2, .5, 1, 2, 5]); a.set_xticklabels(['0.2', '0.5', '1', '2', '5']); a.set_yticks([.6, .8, 1, 1.5, 2, 3]); a.set_yticklabels(['0.6', '0.8', '1', '1.5', '2', '3']); a.minorticks_off()
a.set_xlabel('period of the brightness wave (days)'); a.set_ylabel('swing in red divided by swing in green')
a.set_title('Stars with a repeating light curve in ZTF', fontsize=12.5, loc='left', color=INK, pad=10)
a.text(.995, 1.03, 'changes more in red', transform=a.get_yaxis_transform(), ha='right', va='bottom', color=SOFT, fontsize=10)
a.text(.995, .97, 'changes more in green', transform=a.get_yaxis_transform(), ha='right', va='top', color=SOFT, fontsize=10)
for s in ('top', 'right'): a.spines[s].set_visible(False)
a.legend(frameon=False, loc='lower right', bbox_to_anchor=(1, 1.0), ncols=2, fontsize=10.5, borderaxespad=.2, handletextpad=.2)
out = sys.argv[1] if len(sys.argv) > 1 else 'figure.webp'
fig.savefig('tmp_figure.png', dpi=115)
from PIL import Image; import os
Image.open('tmp_figure.png').convert('RGB').save(out, quality=86, method=6); os.remove('tmp_figure.png'); print(out, os.path.getsize(out) // 1024, 'KB', list(top.gaia_dr3))
