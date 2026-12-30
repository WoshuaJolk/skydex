"""Draws the figure from the tables in this folder. Needs numpy, pandas, matplotlib, pillow. Usage: python make_figure.py OUT.webp"""
import sys, io, contextlib, json, numpy as np, pandas as pd, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
with contextlib.redirect_stdout(io.StringIO()): import measure as M
BLUE, ORANGE, AQUA, INK, SEC, GRID = '#257de0', '#f47230', '#00b894', '#191919', '#666666', '#e7e7e7'
plt.rcParams.update({'font.size': 10.5, 'font.family': 'DejaVu Sans', 'axes.edgecolor': '#bbbbbb', 'axes.labelcolor': SEC, 'xtick.color': SEC, 'ytick.color': SEC, 'text.color': INK, 'axes.spines.top': False, 'axes.spines.right': False})
yr = lambda t: 2000 + (np.asarray(t, float) - 51544.5)/365.25
fig = plt.figure(figsize=(8.2, 9.6)); gs = fig.add_gridspec(3, 2, height_ratios=[1.15, 1.15, .95], hspace=.42, wspace=.16, left=.085, right=.985, top=.93, bottom=.06)
rest = dict(A=M.A0.median(), B=M.B0.median())
for i, k in enumerate('AB'):
    a = fig.add_subplot(gs[i, :]); a.grid(axis='y', color=GRID, lw=.7); a.set_axisbelow(True)
    a.axhline(rest[k], color=SEC, lw=.9, ls=(0, (4, 3)), zorder=1)
    n = M.G[k]; a.plot(yr(n.mjd), n.m, '-', color=BLUE, lw=1.2, alpha=.45, zorder=2); a.plot(yr(n.mjd), n.m, 'o', color=BLUE, ms=6, mec='w', mew=.6, label='visible light (Gaia G)', zorder=4)
    d = M.DEC[(M.DEC.star == k) & (M.DEC['filter'] == 'r')]; r = M.nights(d, 'mag_auto', 1.); r = r[r.mjd < M.mjd('2017-02-01')] if k == 'B' else r[r.mjd < M.mjd('2016-06-01')]; a.plot(yr(r.mjd), r.m, 'o', mfc='w', mec=BLUE, mew=1.4, ms=6, label='red light (DECam r)', zorder=3)
    v = M.nights(M.VIS[(M.VIS.star == k) & (M.VIS.what == 'star')], 'mag', .7); a.plot(yr(v.mjd), v.m, 's', color=ORANGE, ms=5.6, mec='w', mew=.6, label='infrared, 2.1 µm (VISTA)', zorder=3)
    if k == 'A': a.plot(yr(M.NEO_A.mjd), M.NEO_A.W2, 'D', color=AQUA, ms=5.8, mec='w', mew=.6, label='infrared, 4.6 µm (NEOWISE)', zorder=3); a.legend(frameon=False, loc='lower left', bbox_to_anchor=(-.02, 1.1), ncol=2, fontsize=9.6, labelcolor=SEC, handletextpad=.3, columnspacing=1.6, borderaxespad=0)
    else: a.plot(yr([M.NEO_B[0]]), [M.NEO_B[1]], 'D', color=AQUA, ms=5.8, mec='w', mew=.6, zorder=3); a.text(2017.75, M.NEO_B[1], 'extra light only: the star\nblends with a neighbour here', fontsize=9, color=SEC, va='center')
    a.set_xlim(2010, 2022.8); a.set_ylim(21.2, 9.6); a.set_ylabel('magnitude (brighter upwards)'); a.set_title(f'Star {k}', loc='left', fontsize=12, color=INK, pad=5)
    a.text(2022.75, rest[k]+.2, 'level at rest' if k == 'A' else 'level before 2017', ha='right', va='top', fontsize=9, color=SEC)
    b = fig.add_subplot(gs[2, i]); b.grid(axis='y', color=GRID, lw=.7); b.set_axisbelow(True); z = (M.nm > 625) & (M.nm < 905) & M.use
    win = ('2014-08-01', '2015-08-01') if k == 'A' else ('2017-03-01', '2017-09-30'); F = M.V[(M.V.star == k) & M.V.mjd.between(M.mjd(win[0]), M.mjd(win[1]))][M.S].values.astype(float)
    def ratio(spec, ref, fit_lines):
        c = [ref*M.X**p for p in range(4)] + ([M.bump(656.46), M.bump(850.04)+M.bump(854.44)+M.bump(866.45)] if fit_lines else []); A = np.stack(c, 1); q = M.use & np.isfinite(spec) & np.isfinite(ref); h = np.linalg.lstsq(A[q], spec[q], rcond=None)[0]; return spec/(A[:, :4] @ h[:4])
    for s in M.C[M.C.set == 'bright'][M.S].values.astype(float): b.plot(M.nm[z], ratio(s, M.REF['bright'], False)[z], color='#b9b9b9', lw=.6, zorder=1)
    b.plot(M.nm[z], ratio(M.stack(F), M.REF['bright'], True)[z], color=BLUE, lw=2.2, zorder=3); b.set_ylim(.88, 1.46); b.set_xlim(625, 905)
    b.set_title(f'Star {k} in outburst: red spectrum (Gaia)', loc='left', fontsize=10.5); b.set_xlabel('wavelength (nm)')
    b.text(666, (1.19, 1.37)[i], 'hydrogen', fontsize=9.6); b.text(857, (1.285, 1.265)[i], 'calcium', ha='center', fontsize=9.6)
    if i == 0: b.set_ylabel('light / ordinary star'); b.text(632, .9, 'grey: 30 ordinary stars nearby', fontsize=9, color=SEC)
buf = io.BytesIO(); fig.savefig(buf, dpi=150, facecolor='w'); im = Image.open(buf).convert('RGB'); im.save(sys.argv[1], quality=88, method=6); print(im.size)
