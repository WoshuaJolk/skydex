#!/usr/bin/env python3
# Copyright (c) 2026 Mars Projects LLC.
"""Pictures of the nineteen groups: one overview and four sheets.   usage: python3 pictures.py FOLDER [FOLDER ...]      Needs matplotlib and Pillow besides the needs of groups.py."""
import io, os, sys
import numpy as np, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image
from groups import HERE, START, Fit, alike, back, cone, file_index, plane, well

NAMES = {'S4-01': 'Magvas 4', 'S4-02': 'Magvas 5', 'S4-03': 'Magvas 6', 'S4-04': 'Magvas 7', 'S4-05': 'Magvas 8', 'S4-06': 'Magvas 9', 'S4-07': 'Magvas 10', 'S4-08': 'Magvas 11', 'S4-10': 'Magvas 12', 'S4-11': 'Magvas 13', 'S4-12': 'Magvas 14', 'S4-13': 'Magvas 15', 'S4-14': 'Eric Michael Magvas 1', 'S4-15': 'Magvas 16', 'S4-16': 'Magvas 17', 'S4-17': 'Magvas 18', 'S4-18': 'Magvas 19', 'S4-19': 'Magvas 20', 'S4-20': 'Magvas 21'}
BLUE, GREY, INK, SOFT, LINE = '#257de0', '#b4b9c1', '#191919', '#666666', '#e4e4e4'
plt.rcParams.update({'font.family': ['Segoe UI', 'Arial', 'DejaVu Sans'], 'font.size': 10, 'axes.edgecolor': LINE, 'axes.labelcolor': SOFT, 'xtick.color': SOFT, 'ytick.color': SOFT, 'axes.linewidth': 1, 'axes.spines.top': False, 'axes.spines.right': False, 'text.color': INK, 'axes.titlelocation': 'left', 'axes.titlesize': 11, 'xtick.major.size': 0, 'ytick.major.size': 0, 'axes.unicode_minus': False})


def save(fig, name, dpi, limit=148000):
    b = io.BytesIO(); fig.savefig(b, dpi=dpi, facecolor='white'); plt.close(fig); im = Image.open(b).convert('RGB')
    for q in (90, 84, 78, 72, 64, 56, 48, 40):       # the best quality that fits
        im.save(os.path.join(HERE, name), 'WEBP', quality=q, method=6)
        if os.path.getsize(os.path.join(HERE, name)) <= limit: break
    print(name, im.size, 'quality', q, os.path.getsize(os.path.join(HERE, name)), 'bytes')


def dots(ax, x, y, s, member): ax.scatter(x, y, s=s, c=BLUE if member else GREY, edgecolors='white' if member else 'none', linewidths=.6, zorder=3 if member else 1)


def sky(a, z, L, s, small, only):
    x, y, M = z['x'], z['y'], z['P'] > .5; w = (abs(x) < L) & (abs(y) < L) & ~M & (z['m'] if only else z['d']['phot_g_mean_mag'] < 20.6); dots(a, x[w], y[w], small, 0); w = M & (abs(x) < L) & (abs(y) < L); dots(a, x[w], y[w], s, 1)
    a.add_patch(plt.Circle((0, 0), z['R'], fill=False, ec=SOFT, lw=1, zorder=2)); a.set_xlim(L, -L); a.set_ylim(-L, L); a.set_aspect('equal')


def motion(a, z, s, small):
    d, M, r = z['d'], z['P'] > .5, np.hypot(z['x'], z['y']); w = (r < z['R']) & (z['e'] < .25); u, v = z['p'][4:6]; dots(a, d['pmra'][w & ~M], d['pmdec'][w & ~M], small, 0); dots(a, d['pmra'][w & M], d['pmdec'][w & M], s, 1)
    a.set_xlim(u + 2.2, u - 2.2); a.set_ylim(v - 2.2, v + 2.2); a.set_aspect('equal'); a.set_xticks(np.round([u + 1.5, u, u - 1.5], 1)); a.set_yticks(np.round([v - 1.5, v, v + 1.5], 1))


def color(a, z, s, small):
    """BP-RP, or G-RP where dust makes the stars too faint in blue light"""
    d, M, r = z['d'], z['P'] > .5, np.hypot(z['x'], z['y']); g, c, e = d['phot_g_mean_mag'], d['bp_rp'], 1.0857 * np.hypot(1 / d['phot_bp_mean_flux_over_error'], 1 / d['phot_rp_mean_flux_over_error']); red = (np.isfinite(c) & (e < .25))[M].mean() < .5
    if red: c, e = g - d['phot_rp_mean_mag'], np.hypot(1.0857 / d['phot_rp_mean_flux_over_error'], .01)
    q = np.isfinite(c) & (e < .3); w = q & ~M & (r < 3) & (g < 20.8); dots(a, c[w], g[w], small, 0); w = q & M; dots(a, c[w], g[w], s, 1); lo, hi = np.nanpercentile(c[w], [2, 98]); pad = .3 if red else .7; a.set_xlim(lo - pad, hi + pad); a.set_ylim(21, 14); a.set_yticks([14, 16, 18, 20]); return 'color G-RP, mag' if red else 'color BP-RP, mag'


def legend(fig, y, text, w=.022):
    l = fig.add_axes([.045, y, .9, .03]); l.axis('off'); l.set_xlim(0, 1); l.set_ylim(0, 1); l.scatter([.012], [.5], s=42, c=BLUE); l.text(w, .5, 'likely member', va='center', color=SOFT, fontsize=11); l.scatter([.13], [.5], s=16, c=GREY); l.text(.14, .5, text, va='center', color=SOFT, fontsize=11)


def main(folders):
    idx = file_index(folders); Z = []
    for n, (ra, dec, m1, m2) in START.items():
        d, _ = cone(ra, dec, .4, idx); x, y = plane(d['ra'], d['dec'], ra, dec); good, e = well(d); p = Fit(d, x, y, good, e, m1, m2).best()[1]; a, b = (float(v[0]) for v in back(p[1], p[2], ra, dec)); x, y = plane(d['ra'], d['dec'], a, b); F = Fit(d, x, y, good, e, p[4], p[5]); p = F.best()[1]
        a, b = (float(v[0]) for v in back(p[1], p[2], a, b)); P = np.zeros(len(x)); P[F.I] = F.prob(p); x, y = plane(d['ra'], d['dec'], a, b); m = alike(d, p, good); R = float(np.array([.7, 1., 1.5])[np.argmin(abs(np.array([.7, 1., 1.5]) - 1.4 * p[3]))]); Z.append(dict(name=n, d=d, x=x, y=y, P=P, p=p, m=m, e=e, R=R)); print(n, len(x))
    fig, ax = plt.subplots(4, 5, figsize=(14.4, 12.6)); fig.subplots_adjust(left=.045, right=.99, bottom=.045, top=.885, wspace=.16, hspace=.24); q = ax.ravel()
    for a, z in zip(q, Z): sky(a, z, 9, 17, 7, True); a.set_title('%s (%s)' % (NAMES[z['name']], z['name']), fontsize=11.5, fontweight='semibold', pad=6); a.set_xticks([-6, 0, 6]); a.set_yticks([-6, 0, 6])
    q[19].axis('off'); [a.set_xlabel('arcmin (east is left)') for a in q[14:19]]; [ax[i, 0].set_ylabel('arcmin north') for i in range(4)]
    fig.text(.045, .967, 'Nineteen candidate star groups in Gaia DR4', fontsize=18, fontweight='semibold'); legend(fig, .925, 'other star of the same motion and parallax.   Each map shows only stars that share the motion of one group. Circle: where the stars were counted.')
    save(fig, 'picture.webp', 112)
    for k in range(4):
        S = Z[5 * k:5 * k + 5]; fig, ax = plt.subplots(3, 5, figsize=(14.4, 9.9)); fig.subplots_adjust(left=.052, right=.99, bottom=.055, top=.86, wspace=.24, hspace=.3)
        for j in range(5):
            if j >= len(S): [ax[i, j].axis('off') for i in range(3)]; continue
            sky(ax[0, j], S[j], 3, 20, 4, False); ax[0, j].set_xticks([-2, 0, 2]); ax[0, j].set_yticks([-2, 0, 2]); motion(ax[1, j], S[j], 20, 6); t = color(ax[2, j], S[j], 20, 4); ax[0, j].set_title('%s (%s)' % (NAMES[S[j]['name']], S[j]['name']), fontsize=11.5, fontweight='semibold', pad=8); ax[0, j].set_xlabel('arcmin (east is left)'); ax[1, j].set_xlabel('motion in RA, mas/yr'); ax[2, j].set_xlabel(t)
        for i, t in enumerate(('arcmin north', 'motion in Dec, mas/yr', 'brightness G, mag')): ax[i, 0].set_ylabel(t)
        fig.text(.052, .962, 'Candidate star groups %s to %s' % (NAMES[S[0]['name']], NAMES[S[-1]['name']]), fontsize=18, fontweight='semibold'); legend(fig, .915, 'other star.   Top: place on the sky.   Middle: motion, inside the circle.   Bottom: brightness and color, which were not used to pick members.'); save(fig, 'picture_%d.webp' % (k + 1), 112)


if __name__ == '__main__':
    if len(sys.argv) < 2: sys.exit(__doc__)
    main(sys.argv[1:])
