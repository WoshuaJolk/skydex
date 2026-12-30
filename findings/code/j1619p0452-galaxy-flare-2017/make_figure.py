"""make_figure.py : draws the figure of the page from series.csv, numbers.json and colour_controls.csv (numpy, matplotlib, pillow)"""
import csv, json, os, sys
import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
out = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else 'figure.webp'
os.chdir(os.path.dirname(os.path.abspath(__file__)))
S = {}; [S.setdefault(r['series'], []).append([float(r[k]) for k in ('mjd', 'value', 'error')]) for r in csv.DictReader(open('series.csv'))]; S = {k: np.array(v) for k, v in S.items()}
N = json.load(open('numbers.json')); K = [r for r in csv.DictReader(open('colour_controls.csv')) if r['g_minus_r']]
INK, SOFT, GRID = '#191919', '#666666', '#e4e4e4'; BLUE, GREEN, ORANGE = '#257de0', '#00a383', '#f47230'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 12.5, 'axes.edgecolor': '#9a9a9a', 'axes.labelcolor': INK, 'xtick.color': SOFT, 'ytick.color': SOFT, 'text.color': INK, 'axes.spines.top': False, 'axes.spines.right': False})
yr = lambda t: 2000 + (np.asarray(t) - 51544.5)/365.25
F, (a, b, c) = plt.subplots(3, 1, figsize=(9.6, 11.4), gridspec_kw=dict(height_ratios=[1.35, .85, .75], hspace=.42))
for x in (a, b): x.grid(axis='y', color=GRID, lw=.8); x.set_axisbelow(True); x.set_xlim(2014.4, 2021.8); x.set_xticks(range(2015, 2022)); x.axvline(yr(57868.3), color=SOFT, lw=1, ls=(0, (4, 3)), zorder=1)
G = S['Gaia G']; a.axhline(1, color='#9a9a9a', lw=1)
a.errorbar(yr(G[:, 0]), G[:, 1], G[:, 2], ls='', marker='o', ms=7, color=BLUE, mec='white', mew=.6, elinewidth=1)
a.set_ylim(0, 10); a.set_ylabel('Light of the centre in Gaia\n(times the quiet level)'); a.set_title('Steady for two and a half years, then nine times brighter', loc='left', fontsize=14, fontweight='bold')
a.text(yr(57868.3) - .06, 9.7, '25 April 2017:\nat most 0.05 mag brighter in DECam', ha='right', va='top', fontsize=11.5, color=INK); a.annotate('2 August 2017', (yr(G[G[:, 1].argmax(), 0]), G[:, 1].max()), (10, -4), textcoords='offset points', fontsize=11.5)
b.axhline(0, color='#9a9a9a', lw=1)
for k, col, mk, dx in (('DECam g', GREEN, 's', .0), ('DECam r', ORANGE, '^', .06)):
    x = S[k]; x = np.vstack([[57488.33, 0, 0], x]); b.errorbar(yr(x[:, 0]) + dx, -x[:, 1], x[:, 2], ls='', marker=mk, ms=7, color=col, mec='white', mew=.6, elinewidth=1, label={'DECam g': 'DECam g (blue-green)', 'DECam r': 'DECam r (red)'}[k])
b.set_ylim(-.08, .65); b.set_ylabel('Galaxy, magnitudes\nbrighter than in April 2016'); b.set_title('A second telescope saw it, and some of the light was left in 2021', loc='left', fontsize=14, fontweight='bold'); b.legend(frameon=False, loc='upper left', fontsize=11.5)
rng = np.random.default_rng(3); rows = [('Supernovae\nof type IIn', [r for r in K if 'IIn' in r['type']], ORANGE, 0), ('Published star\ndisruptions', [r for r in K if 'disruption' in r['type']], BLUE, 1)]
for lab, R, col, y in rows:
    for i, r in enumerate(sorted(R, key=lambda r: float(r['g_minus_r']))):
        good = float(r['e']) < .15; yy = y + (.22 if i % 2 else -.22)*(.9 if good else .5); c.errorbar(float(r['g_minus_r']), yy, xerr=float(r['e']), ls='', marker='o', ms=7 if good else 5, color=col, alpha=1 if good else .3, mec='white', mew=.6, elinewidth=1)
g, e, _ = N['ztf']['g_minus_r_150_to_400_days']; c.errorbar(g, 2, xerr=e, ls='', marker='D', ms=9, color=INK, mec='white', mew=.6, elinewidth=1.4)
c.set_yticks([0, 1, 2]); c.set_yticklabels([rows[0][0], rows[1][0], 'This flare'], color=INK); c.set_ylim(-.55, 2.5); c.set_xlim(-1, 1.7); c.grid(axis='x', color=GRID, lw=.8); c.set_axisbelow(True); c.tick_params(axis='y', length=0)
c.set_xlabel('g - r of the added light, 150 to 400 days later (mag)   bluer to the left, redder to the right'); c.set_title('It was still blue half a year to a year later', loc='left', fontsize=14, fontweight='bold'); c.text(1.7, 2.35, 'pale: error over 0.15 mag', ha='right', va='top', fontsize=11, color=SOFT)
F.subplots_adjust(left=.16, right=.975, top=.965, bottom=.06); F.savefig('figure_tmp.png', dpi=130); Image.open('figure_tmp.png').convert('RGB').save(out, 'WEBP', quality=86, method=6); os.remove('figure_tmp.png'); print(os.path.basename(out), os.path.getsize(out)//1024, 'KB')
