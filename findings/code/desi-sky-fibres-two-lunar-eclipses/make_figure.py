"""Draws the figure from the attached tables. usage: uv run --with numpy,matplotlib,pillow python make_figure.py out.webp"""
import csv, io, os, sys, numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
H = os.path.dirname(os.path.abspath(__file__))+'/'; rd = lambda f: list(csv.DictReader(open(H+f)))
INK, SUB, GRID, GREY = '#191919', '#666666', '#e6e6e6', '#b9b9b9'
COL = {'5_nearest_moonless': '#257de0', 'same_night_totality': '#f47230', '120_moonless': '#00b894'}
NAME = {'5_nearest_moonless': 'five moonless skies nearest in date ', 'same_night_totality': 'same night, Moon in full shadow', '120_moonless': 'median of 120 moonless skies'}
MK = {'5_nearest_moonless': 'o', 'same_night_totality': 's', '120_moonless': 'D'}
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 12, 'text.color': INK, 'axes.labelcolor': SUB, 'xtick.color': SUB, 'ytick.color': SUB, 'axes.edgecolor': GRID, 'axes.titlesize': 13.5, 'axes.titleweight': 'bold', 'axes.titlelocation': 'left'})
ex, xp, ed, pr, oz = [rd(f) for f in ('exposures.csv', 'expected.csv', 'eclipse_dips.csv', 'ordinary_pairs.csv', 'ordinary_ozone_curve.csv')]
XP = {r['expid']: r for r in xp}; EX = {r['expid']: r for r in ex}
f = plt.figure(figsize=(12, 11.2), dpi=110); g = f.add_gridspec(2, 2, height_ratios=[1, 1.15], hspace=.36, wspace=.24, left=.075, right=.975, top=.945, bottom=.12)
def style(a): a.grid(color=GRID, lw=.8); a.set_axisbelow(True); [a.spines[s].set_visible(False) for s in ('top', 'right')]

a = f.add_subplot(g[0, 0]); style(a); t = []; m = []; w = []; y = []
for e in ('134913', '134915', '134917', '134918', '134919', '134921', '134922', '134923'):
    d = float(EX[e]['exptime_s'])/3600; h = (float(EX[e]['mjd_start']) % 1)*24+d/2
    v = [float(r['moonlight_left_600nm']) for r in ed if r['expid'] == e and r['dark_sky'] == 'same_night_totality']
    t.append(h); w.append(d/2); y.append(100*np.median(v)); m.append(100*float(XP[e]['light_left_600nm']))
a.plot(t, m, '-', color=GREY, lw=2, zorder=1); a.errorbar(t, y, xerr=w, fmt='s', color=COL['same_night_totality'], ms=8, lw=2, mec='white', mew=1.2, zorder=3)
a.set_yscale('log'); a.set_ylim(.6, 220); a.set_yticks([1, 3, 10, 30, 100], ['1', '3', '10', '30', '100']); a.minorticks_off(); a.set_xticks([5, 5.5, 6, 6.5, 7], ['5:00', '5:30', '6:00', '6:30', '7:00'])
a.set_title('The eclipse is plain in the blank-sky fibres'); a.set_xlabel('2022-05-16, UT'); a.set_ylabel('moonlight at 600 nm (07:02 UT = 100 %)')
a.annotate('measured', (t[1], y[1]), xytext=(t[1]-.1, y[1]*1.75), ha='right'); a.annotate('expected', (t[0]+.25, 4.), xytext=(t[0]+.45, 3.), color=SUB)

a = f.add_subplot(g[0, 1]); style(a)
q = [r for r in oz if r['petal'] == '0' and r['dark_sky'] == '5_nearest_moonless']; l, s, er, o3 = [np.array([float(r[k]) for r in q]) for k in ('wavelength_nm', 'ln_light_per_moon_airmass', 'night_to_night_error', 'ozone_cross_section_cm2')]
k = ~np.isin(l, (560, 580, 590, 630)); B = np.vstack([((l-560)/120)**j for j in range(3)]+[-o3*2.687e18]).T; c = np.linalg.lstsq(B[k], s[k], rcond=None)[0]; sm = B[:, :3]@c[:3]
a.axhline(0, color=GRID, lw=1.5); a.plot(l, 100*B[:, 3]*c[3], '-', color=GREY, lw=2, zorder=1); a.plot(l[k], 100*(s-sm)[k], 'o', color='#257de0', ms=8, mec='white', mew=1.2, zorder=3); a.plot(l[~k], 100*(s-sm)[~k], 'o', mfc='white', mec='#257de0', ms=7, zorder=2)
a.set_ylim(-7.2, .9); a.set_xlabel('wavelength, nm'); a.set_ylabel('change per unit of extra Moon air mass, %')
a.set_title('Ordinary nights: ozone above Kitt Peak shows'); a.text(437, -3.75, 'points: measured,\nsmooth colour\nchange removed', va='top', fontsize=11.5); a.text(437, -5.75, 'line: shape of ozone\nabsorption, scaled to fit', color=SUB, va='top', fontsize=11.5)

a = f.add_subplot(g[1, :]); style(a)
q = [r for r in pr if r['petal'] == '0' and r['dark_sky'] == '5_nearest_moonless']; x, y = [np.array([float(r[k]) for r in q]) for k in ('moon_airmass_change', 'dip')]; n = x < 1.05
a.plot(x[n], 100*y[n], 'o', color=GREY, ms=6, mec='white', mew=.6, zorder=2); b = np.linalg.lstsq(np.vstack([np.ones(len(x)), x]).T, y, rcond=None)[0]; u = np.array([0, 1.05]); a.plot(u, 100*(b[0]+b[1]*u), '-', color=SUB, lw=1.5, zorder=3)
X = .252; e0 = 100*(b[0]+b[1]*X); d = 100*float(XP['134915']['dip'])
for k in ('120_moonless', 'same_night_totality', '5_nearest_moonless'):
    v = 100*[float(r['dip']) for r in ed if r['expid'] == '134915' and r['petal'] == '0' and r['dark_sky'] == k][0]
    a.plot(X, v, MK[k], color=COL[k], ms=13, mec='white', mew=1.6, zorder=5, ls='none', label=NAME[k]); a.text(X+.017, v, '%.1f %%' % v, va='center', fontweight='bold', fontsize=12.5, bbox=dict(fc='white', ec='none', pad=1.2, alpha=.9), zorder=6)
a.plot([], [], 'o', color=GREY, ms=7, mec='white', label='ordinary full-Moon nights, five nearest moonless skies'); a.legend(loc='upper center', bbox_to_anchor=(.68, 1.03), ncol=1, frameon=True, facecolor='white', edgecolor='none', framealpha=1, title='05:28 UT exposure, dark sky subtracted:', alignment='left', fontsize=12, title_fontsize=12).set_zorder(7)
a.plot([0, 0], [9.4, 9.4+d], color=INK, lw=7, solid_capstyle='butt', zorder=6)
a.text(.014, 9.4+d/2, 'length of this bar: 0.7 %, what the ozone\nof the Earth\'s rim should add', fontsize=12, va='center', ha='left', bbox=dict(fc='white', ec='none', pad=1.5), zorder=6)
a.set_xlim(-.05, 1.06); a.set_ylim(-2.2, 12.4); a.set_yticks([-2, 0, 2, 4, 6, 8]); a.set_xlabel('extra Moon air mass compared with the reference exposure'); a.set_ylabel('dip at 600 nm, %')
a.set_title('Eclipse, 05:28 UT: the dip depends on which dark sky is subtracted')
f.text(.075, .022, 'Data: DESI DR1. Top right and bottom: one tenth of the focal plane (petal 0). Open circles: airglow and sodium lines and the join of two\ncameras, not fitted. Top left: horizontal bars are exposure times; the fields differ, and the extra light at 06:37 UT is not explained.', color=SUB, fontsize=11)
io_ = io.BytesIO(); f.savefig(io_, format='png'); im = Image.open(io_).convert('RGB'); out = sys.argv[1] if len(sys.argv) > 1 else 'figure.webp'; im.save(out, 'WEBP', quality=84, method=6); print(im.size, os.path.getsize(out))
