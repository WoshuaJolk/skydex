"""Draws the picture of the page from lines.csv. Needs matplotlib and pillow: python3 chart.py OUT.webp"""
import contextlib, io, math, os, sys, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from PIL import Image
with contextlib.redirect_stdout(io.StringIO()): import check
INK, SOFT, GRID, BLUE, RED = '#191919', '#666666', '#e6e5e0', '#257de0', '#ec4647'
plt.rcParams.update({'font.family': ['Helvetica', 'Arial', 'DejaVu Sans'], 'font.size': 13}); f, a = plt.subplots(figsize=(11, 7.4), facecolor='white')
NAME = {'V1668 Cyg': 'V1668 Cygni', 'V400 Per': 'V400 Persei', 'GQ Mus': 'GQ Muscae', 'V1500 Cyg': 'V1500 Cygni', 'V368 Sct': 'V368 Scuti', 'LW Ser': 'LW Serpentis'}
K = [r for r in check.R if not r['star'].startswith('the light')]; L = check.L; rows = []
for s, ok in (('V1668 Cyg', 'yes'), ('V400 Per', 'yes'), ('GQ Mus', 'yes'), ('V1500 Cyg', 'yes'), ('GQ Mus', 'no'), ('V368 Sct', 'no'), ('LW Ser', 'no')):
    Q = [r for r in K if r['star'] == s and r['counts'] == ok]; d = [r['day'] for r in Q]; rows.append((f"{NAME[s]}, {'day' if len(d) == 1 else 'days'} {' and '.join([', '.join(d[:-1])] * (len(d) > 1) + d[-1:])}{' (practice)' if s == 'LW Ser' else ''}", ok, Q))
ys = [0, 1, 2, 3, 5.5, 6.5, 7.5]; yl = [10.1, 11.1, 12.1, 13.1]; a.axvspan(.99, 1.40, color=BLUE, alpha=.10, lw=0); a.axvline(0, color='#8b8a84', lw=1.3, zorder=1)
for y, (n, ok, Q) in zip(ys, rows):
    a.text(-1.02, y, n, ha='right', va='center', color=INK if ok == 'yes' else SOFT)
    for r in Q:
        x = float(r['extra_as_printed']); e = math.hypot(float(r['red_scatter'] or 0), float(r['blue_scatter'] or 0) if r['use'] == 'same camera' else .15)
        if ok == 'yes': a.plot([x - e, x + e], [y, y], color=BLUE, lw=2, alpha=.45, solid_capstyle='round', zorder=2)
        a.plot(x, y, 'o', ms=11, mfc=BLUE if ok == 'yes' else 'white', mec='white' if ok == 'yes' else BLUE, mew=1.4 if ok == 'yes' else 1.8, zorder=3)
for y, (d, n) in zip(yl, ((0., 'no dust in front'), (.38, 'half of the dust in front'), (.76, 'all the dust of the map in front'), (1.5, 'twice as much, as for a star cluster beside it'))):
    x = check.extra(L, d); a.text(-1.02, y, n, ha='right', va='center', color=INK); a.plot([x - .3, x + .3], [y, y], color=RED, lw=2, alpha=.45, solid_capstyle='round', zorder=2); a.plot(x, y, 'D', ms=10, color=RED, mec='white', mew=1.4, zorder=3); a.text(x, y - .3, f'{x:.1f}', ha='center', va='bottom', color=INK, fontsize=12, bbox=dict(facecolor='white', edgecolor='none', pad=.6, alpha=.8), zorder=4)
for y, t in ((-.95, 'Known novae, days after the outburst'), (4.55, 'Known novae that missed a mark, or practice'), (9.1, 'The star-like light of 4 August 1983, at most 30 days old')): a.text(-3.05, y, t, color=INK, fontsize=14, fontweight='bold', va='center')
a.text(.02, 3.62, 'an ordinary star', color=SOFT, fontsize=11.5, va='center'); a.set_xlim(-.95, 3.0); a.set_ylim(13.7, -1.5); a.set_yticks([]); a.set_xticks([0, 1, 2, 3]); a.grid(axis='x', color=GRID, lw=1); a.set_axisbelow(True); a.tick_params(length=0, colors=SOFT); [s.set_visible(False) for s in a.spines.values()]
a.set_xlabel('Magnitudes brighter in red than an ordinary star with the same blue light. Lines: errors', color=SOFT); f.subplots_adjust(left=.37, right=.985, top=.985, bottom=.085)
u = io.BytesIO(); f.savefig(u, dpi=130, facecolor='white'); Image.open(u).convert('RGB').save(sys.argv[1], quality=88, method=6); print(sys.argv[1], os.path.getsize(sys.argv[1]) // 1024, 'KB')
