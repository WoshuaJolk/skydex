#!/usr/bin/env python3
# Copyright (c) 2026 Mars Projects LLC.
"""Pictures of the five groups (one each, and one overview).   usage: python3 pictures.py FOLDER [FOLDER ...]      Needs matplotlib and Pillow besides the needs of groups.py."""
import io, os, sys
import numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
from scipy.spatial import cKDTree
from groups import HERE, START, alike, back, cone, covered, file_index, fit, plane

BLUE, GREY, INK, SOFT, LINE = '#257de0', '#b4b9c1', '#191919', '#666666', '#e4e4e4'
plt.rcParams.update({'font.family': ['Segoe UI', 'Arial', 'DejaVu Sans'], 'font.size': 10, 'axes.edgecolor': LINE, 'axes.labelcolor': SOFT, 'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.linewidth': 1, 'axes.spines.top': False, 'axes.spines.right': False, 'text.color': INK, 'axes.titlelocation': 'left', 'axes.titlesize': 11, 'xtick.major.size': 0, 'ytick.major.size': 0, 'axes.unicode_minus': False})


def save(fig, name, dpi, limit=148000):
    b = io.BytesIO(); fig.savefig(b, dpi=dpi, facecolor='white'); plt.close(fig); im = Image.open(b).convert('RGB')
    # keep the best quality that fits
    for q in (90, 84, 78, 72, 64, 56, 48):
        im.save(os.path.join(HERE, name), 'WEBP', quality=q, method=6)
        if os.path.getsize(os.path.join(HERE, name)) <= limit: break
    print(name, im.size, 'quality', q, os.path.getsize(os.path.join(HERE, name)), 'bytes')


def dots(ax, x, y, s, member): ax.scatter(x, y, s=s, c=BLUE if member else GREY, edgecolors='white' if member else 'none', linewidths=.6, zorder=3 if member else 1)


def panels(z, axes, s=26, small=5, labels=True):
    d, f, P, x, y, R, name = (z[k] for k in ('d', 'f', 'P', 'x', 'y', 'R', 'name')); r = np.hypot(x, y); M = P > .5; g, c = d['phot_g_mean_mag'], d['bp_rp']; e = np.hypot(d['pmra_error'], d['pmdec_error']) / 2 ** .5; o = ~M & (g < 20.6)
    a = axes[0]; L = 3; w = (abs(x) < L) & (abs(y) < L); dots(a, x[w & o], y[w & o], small, 0); dots(a, x[w & M], y[w & M], s, 1); a.add_patch(plt.Circle((0, 0), R, fill=False, ec=SOFT, lw=1, zorder=2)); a.set_xlim(L, -L); a.set_ylim(-L, L); a.set_aspect('equal'); a.set_xticks([-2, 0, 2]); a.set_yticks([-2, 0, 2])
    a = axes[1]; w = (r < R) & (e < .25); u, v = f['pm']; dots(a, d['pmra'][w & ~M], d['pmdec'][w & ~M], small * 1.6, 0); dots(a, d['pmra'][w & M], d['pmdec'][w & M], s, 1); a.set_xlim(u + 2.2, u - 2.2); a.set_ylim(v - 2.2, v + 2.2); a.set_aspect('equal'); a.set_xticks(np.round([u + 1.5, u, u - 1.5], 1)); a.set_yticks(np.round([v - 1.5, v, v + 1.5], 1))
    a = axes[2]; w = (r < 3) & np.isfinite(c); dots(a, c[w & o], g[w & o], small, 0); dots(a, c[w & M], g[w & M], s, 1); hi = np.nanmax(c[M]); lo = np.nanmin(c[M]); a.set_xlim(min(lo - .4, .5), hi + .5); a.set_ylim(21, 15); a.set_yticks([16, 18, 20])
    if labels:
        axes[0].set_xlabel('arcmin (east is left)'); axes[0].set_ylabel('arcmin north'); axes[1].set_xlabel('motion in RA, mas/yr'); axes[1].set_ylabel('motion in Dec, mas/yr'); axes[2].set_xlabel('color BP-RP, mag (red is right)'); axes[2].set_ylabel('brightness G, mag')


def main(folders):
    idx = file_index(folders); rng = np.random.default_rng(20261228); Z = []
    for n, (ra, dec, m1, m2, pl, R) in START.items():
        d, _ = cone(ra, dec, .9, idx); x, y = plane(d['ra'], d['dec'], ra, dec); f, P = fit(d, x, y, (0, 0, m1, m2, pl)); a, b = (float(v[0]) for v in back(f['x'], f['y'], ra, dec)); x, y = plane(d['ra'], d['dec'], a, b); m, _, _ = alike(d, f)
        t, q = rng.uniform(0, 2 * np.pi, 9000), np.sqrt(rng.uniform(25, 48 ** 2, 9000)); cx, cy = q * np.cos(t), q * np.sin(t); ok = np.ones(9000, bool)
        for i, j in ((0, 0), (R, 0), (-R, 0), (0, R), (0, -R)): ok &= covered(cx + i, cy + j, a, b, idx)
        for o in START.values(): ox, oy = plane(np.array([o[0]]), np.array([o[1]]), a, b); ok &= ~(np.hypot(cx - ox[0], cy - oy[0]) < 3)
        N = np.array([len(v) for v in cKDTree(np.c_[x[m], y[m]]).query_ball_point(np.c_[cx[ok][:3000], cy[ok][:3000]], R)]); Z.append(dict(d=d, f=f, P=P, x=x, y=y, R=R, name=n, N=N, k=int((m & (np.hypot(x, y) < R)).sum())))
    for z in Z:
        fig, ax = plt.subplots(2, 2, figsize=(9.6, 8.6)); fig.subplots_adjust(left=.08, right=.97, bottom=.075, top=.845, wspace=.26, hspace=.36); q = ax.ravel(); panels(z, q, 34, 7); n, R, N, k = z['name'], z['R'], z['N'], z['k']
        for a, t in zip(q, ('Where the stars are', 'How they move, inside the circle', 'Their brightness and color', 'This place against %s others' % format(len(N), ','))): a.set_title(t, pad=9, color=INK, fontweight='semibold')
        a = q[3]; h = np.bincount(N, minlength=k + 3); a.bar(np.arange(len(h)), h, width=.86, color=GREY, zorder=2); a.plot([k, k], [0, h.max() * .42], color=BLUE, lw=2, zorder=3); a.scatter([k], [h.max() * .42], s=42, c=BLUE, zorder=4)
        a.text(k - .5, h.max() * .47, '%s: %d stars' % (n, k), ha='right' if k > 30 or k > N.max() + 6 else 'center', va='bottom', color=INK); a.set_xlabel('stars of this motion inside %.1f arcmin' % R); a.set_ylabel('number of places'); a.set_xlim(-1, k + 3)
        fig.text(.08, .955, 'Candidate star group %s' % n, fontsize=16, fontweight='semibold'); fig.text(.08, .925, 'Gaia DR4 stars. Color was not used to pick members. No line-of-sight speeds exist yet.', color=SOFT, fontsize=10.5)
        l = fig.add_axes([.07, .875, .9, .035]); l.axis('off'); l.set_xlim(0, 1); l.set_ylim(0, 1); l.scatter([.02], [.5], s=42, c=BLUE); l.text(.035, .5, 'likely member (probability above 0.5)', va='center', color=SOFT); l.scatter([.37], [.5], s=16, c=GREY); l.text(.385, .5, 'other star', va='center', color=SOFT)
        save(fig, 'picture_%s.webp' % n, 125)
    fig, ax = plt.subplots(3, 5, figsize=(14.4, 9.9)); fig.subplots_adjust(left=.052, right=.99, bottom=.055, top=.86, wspace=.24, hspace=.3)
    for j, z in enumerate(Z):
        panels(z, ax[:, j], 20, 4, False); ax[0, j].set_title(z['name'], fontsize=14, fontweight='semibold', pad=8)
    for i, (a, b) in enumerate((('arcmin (east is left)', 'arcmin north'), ('motion in RA, mas/yr', 'motion in Dec, mas/yr'), ('color BP-RP, mag', 'brightness G, mag'))):
        for j in range(5): ax[i, j].set_xlabel(a)
        ax[i, 0].set_ylabel(b)
    fig.text(.052, .962, 'Five candidate star groups in Gaia DR4', fontsize=18, fontweight='semibold'); l = fig.add_axes([.045, .915, .9, .03]); l.axis('off'); l.set_xlim(0, 1); l.set_ylim(0, 1); l.scatter([.012], [.5], s=42, c=BLUE); l.text(.022, .5, 'likely member', va='center', color=SOFT, fontsize=11); l.scatter([.13], [.5], s=16, c=GREY); l.text(.14, .5, 'other star.   Top: place on the sky.   Middle: motion, inside the circle.   Bottom: brightness and color, which were not used to pick members.', va='center', color=SOFT, fontsize=11)
    save(fig, 'picture.webp', 112)


if __name__ == '__main__':
    if len(sys.argv) < 2: sys.exit(__doc__)
    main(sys.argv[1:])
