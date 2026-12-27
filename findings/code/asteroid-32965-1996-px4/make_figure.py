"""Draws the figure from brightness.csv, same_view.csv, decam.csv, trail_profile.csv and stamps.csv (run measure.py first).
Run: uv run --with numpy,pandas,matplotlib,pillow python make_figure.py"""
import numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
INK, SOFT, GRID = '#191919', '#666666', '#e6e6e6'; BLUE, ORANGE, AQUA = '#257de0', '#f47230', '#00b894'
plt.rcParams.update({'font.size': 13, 'text.color': INK, 'axes.labelcolor': INK, 'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.edgecolor': '#bbbbbb', 'font.family': 'DejaVu Sans'})
def curve(ph, G=.07): t = np.tan(np.radians(np.abs(ph)) / 2); return -2.5 * np.log10((1 - G) * np.exp(-3.33 * t**.63) + G * np.exp(-1.87 * t**1.22))
b = pd.read_csv('brightness.csv'); b['H'] = b.mag - 5 * np.log10(b.sun_au * b.earth_au) - curve(b.phase_deg)
# constant shifts to the red band of ZTF, for this picture only
shift = {'ZTF r (alerts)': 0, 'ZTF r (our photometry)': 0, 'ZTF g (alerts)': .52, 'ZTF g (our photometry)': .46, 'Gaia G': .12, 'Pan-STARRS w': .08, 'Pan-STARRS i': -.12, 'Pan-STARRS r': 0}
q = b[b.survey.isin(shift) & (b.phase_deg.abs() > 2.5) & (b.mag_err < .2)].copy(); q['r'] = q.H - q.survey.map(shift)
fig = plt.figure(figsize=(13, 12.6)); gs = GridSpec(2, 3, height_ratios=[1, 1.22], width_ratios=[1.35, .95, 1.0], hspace=.27, wspace=.36, left=.105, right=.985, top=.935, bottom=.065)
a = fig.add_subplot(gs[0, :]); views = (('A', 205, 222, BLUE, 'o'), ('B', 325, 342, ORANGE, 's'), ('C', 66, 92, AQUA, '^'))
rest = q[~((q.view_lon.between(205, 222)) | (q.view_lon.between(325, 342)) | (q.view_lon.between(66, 92)))]
a.plot(rest.year, rest.r, 'o', ms=4, c='#c4c4c4', mec='none', label='other directions', zorder=2)
for n, l, u, c, m in views:
    k = q[q.view_lon.between(l, u)]; a.plot(k.year, k.r, m, ms=6.5, c=c, mec='white', mew=.6, label=f'direction {n}', zorder=3)
    k = k.sort_values('year'); g = (k.year.diff() > .8).cumsum()
    for _, s in k.groupby(g):
        if len(s) >= 3: a.plot([s.year.min() - .1, s.year.max() + .1], [s.r.median()] * 2, '-', c=INK, lw=2, zorder=4, solid_capstyle='round')
a.set_ylim(15.35, 13.92); a.set_xlim(2012.2, 2026.6); a.grid(axis='y', c=GRID, lw=.8); a.set_axisbelow(True)
a.set_ylabel('brightness at 1 au, magnitudes\n(red light, brighter upwards)'); a.set_title('Same colour = seen from the same direction; most asteroids would be equally bright each time', loc='left', fontsize=14, color=INK)
a.legend(ncol=4, loc='upper left', frameon=False, fontsize=11.5, handletextpad=.2, columnspacing=2.2, borderaxespad=.1)
for x, t in ((2015.3, '2015'), (2019.3, '2019'), (2023.35, '2023')): a.annotate(t, (x, 15.31), ha='center', color=SOFT, fontsize=12)
for s in ('top', 'right'): a.spines[s].set_visible(False)

c = fig.add_subplot(gs[1, 0]); R = pd.read_csv('same_view.csv'); R = R[R.error < .1]; d = pd.read_csv('decam.csv'); d['H'] = d.mag_at_1au - curve(d.phase_deg); d['y'] = np.where(d.jd_utc < 2458000, 2015, 2023); rows = []
short = lambda s: s.replace(' (our photometry)', '').replace(' (Purple Mountain)', '').replace(' (Mt. Lemmon)', '').replace(' (Catalina)', '').replace(' (alerts)', '')
for t, o in (('2019 minus 2015', 0), ('2019 minus 2023', 1), ('2023 minus 2015', 2), ('2024 minus 2020', 3)):
    k = R[R.compared == t].sort_values('mag'); rows += [(short(s.survey), s.mag, s.error, o) for s in k.itertuples()]
    if o == 2:   # DECam: noise, zero point, and 0.01 mag a night assumed for flat field and colour
        for f in 'gr': h = d[d['filter'] == f].set_index('y'); rows.append((f'DECam {f}', h.H[2023] - h.H[2015], np.sqrt((h.mag_err**2 + h.comparison_scatter**2 / h.comparison_stars + .01**2).sum()), 2))
y = 0; yt, yl = [], []; last = None; names = ('2019 against 2015', '2019 against 2023', '2023 against 2015', '2024 against 2020 (B)')
for s, m, e, o in rows:
    if o != last: c.text(-.71, y, names[o], fontsize=11.5, color=INK, va='center', fontweight='bold'); y += 1; last = o
    c.errorbar(m, y, xerr=e, fmt='o', ms=7.5, c=(BLUE, BLUE, SOFT, ORANGE)[o], elinewidth=2, mec='white', mew=.8); yt.append(y); yl.append(s); y += 1
c.axvline(0, c=INK, lw=1); c.set_yticks(yt, yl, fontsize=10.5); c.set_ylim(y - .3, -.8); c.set_xlim(-.72, .36); c.set_xlabel('change in magnitudes (negative = brighter)'); c.set_title('Each survey against itself', loc='left', fontsize=14); c.grid(axis='x', c=GRID, lw=.8); c.set_axisbelow(True); c.tick_params(axis='y', length=0)
for s in ('top', 'right', 'left'): c.spines[s].set_visible(False)

p = pd.read_csv('trail_profile.csv'); e = fig.add_subplot(gs[1, 1]); x = p.across_arcsec
e.fill_between(x, p.stars_low, p.stars_high, color='#c4c4c4', lw=5, ec='#c4c4c4', label='stars, trailed alike', zorder=2); e.plot(x, p.asteroid, c=BLUE, lw=1.8, label='asteroid', zorder=4); e.set_xlim(-2.2, 2.2); e.set_ylim(-.03, 1.32); e.set_yticks([0, .5, 1]); e.set_xlabel('across the motion, arcsec'); e.set_ylabel('light, peak = 1', labelpad=2)
e.legend(frameon=False, loc='upper left', fontsize=11, handlelength=1.3); e.set_title('23 May 2019: as narrow as a star', loc='left', fontsize=14, x=-.12)
for s in ('top', 'right'): e.spines[s].set_visible(False)

sub = gs[1, 2].subgridspec(2, 1, hspace=.16); s = pd.read_csv('stamps.csv'); nx, ny = s.x_px.nunique(), s.y_px.nunique()
for i, (k, t) in enumerate((('feb2017', '11 Feb 2017, asteroid not there'), ('may2019', '23 May 2019, asteroid moving'))):
    f = fig.add_subplot(sub[i]); im = s[k].values.reshape(ny, nx); f.imshow(np.arcsinh(im / 3), origin='lower', cmap='gray_r', vmin=-.6, vmax=4.2, extent=[-nx * .1, nx * .1, -ny * .1, ny * .1]); f.set_xticks([]); f.set_yticks([]); f.set_title(t, loc='left', fontsize=12)
    if i: f.plot([-10, -5], [-5.4, -5.4], c=INK, lw=2.5); f.text(-7.5, -5.1, '5 arcsec', ha='center', va='bottom', fontsize=11)
fig.text(.105, .967, 'Asteroid (32965) 1996 PX4', fontsize=17, fontweight='bold')
fig.savefig('figure.png', dpi=110, facecolor='white')
from PIL import Image; Image.open('figure.png').convert('RGB').save('figure.webp', quality=82, method=6)
