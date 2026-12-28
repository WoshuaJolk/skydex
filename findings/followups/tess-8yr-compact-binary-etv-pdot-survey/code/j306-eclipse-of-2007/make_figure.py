"""draws the figure from points.csv and figure_data.json (run clock.py first)
usage: uv run --with numpy,pandas,matplotlib,pillow python make_figure.py figure.webp"""
import sys, json, numpy as np, pandas as pd, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
BL, OR, INK, GR = '#257de0', '#f47230', '#191919', '#666666'; P, T0, DAY = .2925064716, 59965.147546, 86400.
plt.rcParams.update({'font.size': 10.5, 'axes.edgecolor': '#bbbbbb', 'axes.labelcolor': GR, 'xtick.color': GR, 'ytick.color': GR, 'text.color': INK, 'axes.spines.top': False, 'axes.spines.right': False, 'font.family': 'DejaVu Sans'})
q = pd.read_csv('points.csv'); J = json.load(open('figure_data.json')); q['src'] = q.season.str.split().str[0]; q['e'] = np.maximum(q.err_fit, q.err_boot)
fig = plt.figure(figsize=(9.6, 7.8), dpi=130); G = fig.add_gridspec(2, 1, height_ratios=[1.25, 1], hspace=.36, left=.085, right=.985, top=.9, bottom=.075)
ax = fig.add_subplot(G[0]); y = np.linspace(2003, 2026, 300)
ax.plot(y, np.polyval(J['parabola'], y - 2019) / 60, color=INK, lw=1.6, ls=(0, (5, 3)), zorder=1); ax.plot(y[y > 2003.4], np.polyval(J['quartic'], y[y > 2003.4] - 2019) / 60, color='#bbbbbb', lw=2, zorder=1)
for s, col, mk, ms in (('INT', OR, 'o', 9), ('Pan-STARRS', BL, 's', 7), ('Gaia', BL, 'D', 7), ('ZTF', BL, 'o', 7), ('TESS', BL, '^', 7.5)):
    d = q[q.src == s]; ax.errorbar(d.year, d.delay / 60, d.e / 60, fmt=mk, color=col, ms=ms, mec='white', mew=1, elinewidth=1.4, zorder=3, label={'INT': 'Isaac Newton Telescope', 'Pan-STARRS': 'Pan-STARRS'}.get(s, s))
ax.set_xlim(2002.8, 2026.4); ax.set_ylim(-172, 12); ax.set_ylabel('eclipse late (+) or early (-), minutes'); ax.grid(axis='y', color='#eeeeee', lw=.8); ax.set_axisbelow(True); ax.legend(frameon=False, loc='lower right', fontsize=9.5, handletextpad=.3)
o = q[q.season == 'INT 2007'].iloc[0]; ax.annotate('eclipse of\n17 September 2007', (o.year, o.delay / 60), xytext=(-14, 16), textcoords='offset points', ha='right', fontsize=9.5)
ax.annotate('steady period change\nfitted to 2010 to 2025', (2005.75, np.polyval(J['parabola'], 2005.75 - 2019) / 60), xytext=(16, -12), textcoords='offset points', fontsize=9.5, color=INK, va='top')
ax.annotate('curve whose rate\nmay change', (2014.3, np.polyval(J['quartic'], 2014.3 - 2019) / 60), xytext=(10, -8), textcoords='offset points', fontsize=9.5, color=GR, va='top')
ax = fig.add_subplot(G[1]); ph = np.array(J['phase']); m = np.array(J['model']); w = P * DAY / 60; zp, zm = np.array(J['ztf_phase']), np.array(J['ztf_mag'])
ax.plot(zp * w, zm, 'o', color='#c9c9c9', ms=3.2, mew=0, zorder=1, label='ZTF, 2018 to 2025'); ax.plot(ph * w, m, color=BL, lw=2, zorder=2, label='mean light curve'); wr = lambda x: (x + .5) % 1 - .5
for dl, face, lab, off, ha in ((-5300., OR, 'as measured,\n88 minutes early', (-52, 4), 'right'), (float(np.polyval(J['parabola'], 2007.71 - 2019)), 'white', 'where a steady\nchange puts it', (13, -2), 'left')):
    a, b = [wr((t - T0 - dl / DAY) / P) for t in (J['t17'], J['t18'])]; lev = np.interp(b, ph, m); x, v = a * w, lev + J['fainter_17']; ax.errorbar([x], [v], [.04], fmt='o', ms=10, mfc=face, mec='white' if face == OR else OR, mew=1 if face == OR else 2, color=OR, elinewidth=1.4, zorder=4); ax.annotate(lab, (x, v), xytext=off, textcoords='offset points', ha=ha, va='center', fontsize=9.5); print(dl, x, v, 'model there', np.interp(a, ph, m), 'other night at', b * w)
ax.set_xlim(-60, 60); ax.set_ylim(.56, -.16); ax.set_xlabel('minutes from mid-eclipse'); ax.set_ylabel('red light, fainter by (mag)'); ax.grid(axis='y', color='#eeeeee', lw=.8); ax.set_axisbelow(True); ax.legend(frameon=False, loc='lower left', fontsize=9.5, handletextpad=.4)
fig.text(.085, .968, 'An eclipse of 2007 does not fit a period that changes at a steady rate', fontsize=13.5, weight='bold', va='center'); fig.text(.085, .938, "Top: eclipses against the clock of Jordan's survey. Bottom: the red picture of 17 September 2007 on the light curve.", fontsize=9.6, color=GR, va='center')
fig.savefig(sys.argv[1], pil_kwargs=dict(quality=86, method=6) if sys.argv[1].endswith('webp') else {})
