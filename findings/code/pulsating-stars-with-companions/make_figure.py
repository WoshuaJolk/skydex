"""Draws the figure from the tables in this folder (needs numpy, scipy, matplotlib, Pillow). Usage: python3 make_figure.py OUT.webp"""
import sys
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from orbit_tools import *

INK, MUT, GRID = '#191919', '#5f5f5b', '#e6e5de'; CURVE = '#8f8e86'; BLUE, ORANGE, GREEN = '#257de0', '#f47230', '#00a283'
plt.rcParams.update({'font.size': 14, 'text.color': INK, 'axes.labelcolor': INK, 'axes.edgecolor': '#b9b8ae', 'xtick.color': MUT, 'ytick.color': MUT, 'axes.spines.top': False, 'axes.spines.right': False, 'figure.facecolor': '#ffffff'})
OTHERS = ['ASAS-SN g', 'ASAS-SN V', 'TESS', 'SuperWASP', 'Catalina']; year = lambda t: 2000 + (t - 2451544.5) / 365.25
fig, ax = plt.subplots(2, 2, figsize=(12.4, 9.6), dpi=120, gridspec_kw=dict(width_ratios=[1, 1.95], left=.075, right=.985, top=.875, bottom=.075, hspace=.52, wspace=.2))


def sky_panel(a, sky, p, lim, step):
    t, x, y, ex, ey = sky.points(p, step); g = np.linspace(T0, T0 + p[0], 600); a.plot(*sky.path(p, g), '-', color=CURVE, lw=2.4, zorder=2)
    a.errorbar(x, y, ey, ex, fmt='o', color=INK, ms=8, mec='white', mew=1, elinewidth=1.3, zorder=3); a.plot(0, 0, '+', color=MUT, ms=13, mew=1.8)
    a.set_aspect('equal'); a.set_xlim(lim, -lim); a.set_ylim(-lim, lim); a.set_xticks([-.5, 0, .5]); a.set_yticks([-.5, 0, .5]); a.grid(color=GRID, lw=.8); a.set_axisbelow(True)
    a.set_xlabel('east (milliarcseconds)'); a.set_ylabel('north (milliarcseconds)', labelpad=1)


def pulse_panel(a, P, p, K, c, style, x0, x1, step):
    g = np.linspace(x0 * 365.25 + 2451544.5 - 730500, x1 * 365.25 + 2451544.5 - 730500, 1500); a.axhline(0, color='#b9b8ae', lw=1); a.plot(year(g), K / 60 * distance_curve(g, *p), '-', color=CURVE, lw=2.4, zorder=2)
    r = P.y - P.base @ c
    for names, col, mk, ms, lab in style:
        k = np.isin(P.b, names); a.errorbar(year(P.t[k]), r[k] / 60, P.err[k] / 60, fmt=mk, color=col, ms=ms, mec='white', mew=.9, elinewidth=1.3, label=lab, zorder=3)
    a.set_xlim(x0, x1); a.set_xticks(range(int(np.ceil(x0 / step) * step), int(x1) + 1, step)); a.grid(axis='y', color=GRID, lw=.8); a.set_axisbelow(True); a.set_ylabel('pulses late (minutes)', labelpad=2)
    if len(style) > 1: a.legend(loc='upper left', bbox_to_anchor=(-.01, 1.15), ncol=5, frameon=False, fontsize=13, handletextpad=.1, columnspacing=1.2, borderaxespad=0)


# SB 796: one orbit for positions and pulses
P = Pulses(OTHERS); S = Sky('sky_positions_sb796.csv', (2010.4, .358, 851.5)); j, _, _ = joint(P, S, (2400, .3, 800, np.radians(157), .61, np.radians(36), np.radians(57))); c = P.linear((j[0], j[1], j[3], j[2]))[0]
sky_panel(ax[0, 0], S, tuple(j[:3]), .95, 150)
pulse_panel(ax[0, 1], P, (j[0], j[1], j[3], j[2]), c[-1], c[:-1], [(['ASAS-SN g', 'ASAS-SN V'], BLUE, 'o', 8, 'ASAS-SN'), (['TESS'], ORANGE, 's', 10, 'TESS'), (['SuperWASP'], GREEN, 'D', 8.5, 'SuperWASP'), (['Catalina'], GREEN, '^', 10, 'Catalina')], 2005, 2027.4, 5); ax[0, 1].set_ylim(-28, 29)
# V1397 Cyg: the orbit comes from the sky alone, its size too; only zero point and slow drift are fitted to the pulses
S = Sky('sky_positions_v1397cyg.csv', (967.5, .448, -108.9)); f = S.fit((967.5, .448, -108.9))[0]; sky_panel(ax[1, 0], S, tuple(f), .95, 110)
P = v1397_pulses(); G = gaia('V1397 Cyg'); p = (G['period_d'], G['eccentricity'], np.radians(G['arg_periastron_deg']) + np.pi, G['t_periastron_d_after_2017_5'])
K = G['semi_major_axis_mas'] * np.sin(np.radians(G['inclination_deg'])) / (G['parallax_mas'] - G['tentative_parallax_bias_mas']) * LIGHT_S_PER_AU
W = 1 / P.e; c = np.linalg.lstsq(P.base * W[:, None], (P.y - K * distance_curve(P.t, *p)) * W, rcond=None)[0]
pulse_panel(ax[1, 1], P, p, K, c, [(['ASAS-SN g', 'ASAS-SN V'], BLUE, 'o', 8, 'ASAS-SN')], 2015, 2027.4, 2); ax[1, 1].set_ylim(-46, 46)
for i, (n, k) in enumerate((('SB 796', ', an RR Lyrae star'), ('V1397 Cygni', ', a Cepheid'))):
    y = ax[i, 0].get_position().y1; fig.text(.012, y + .072, n + k, fontsize=17, weight='bold'); fig.text(.075, y + .038, 'Gaia: its place on the sky', fontsize=14, color=MUT); fig.text(ax[i, 1].get_position().x0, y + (.072 if i == 0 else .038), 'Other telescopes: its pulses' if i == 0 else 'ASAS-SN: its pulses', fontsize=14, color=MUT)
out = sys.argv[1]; fig.savefig(out + '.png'); from PIL import Image; Image.open(out + '.png').convert('RGB').save(out, quality=80, method=6)
