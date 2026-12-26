"""Plot by running audit.py --plot."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import geometry as geo

INK = '#132d46'
PURPLE = '#702d83'
TEAL = '#007d77'
SLATE = '#496477'
GRID = '#d3dfe7'


def plot(pairs, limits):
    plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10.5,
                         'text.color': INK, 'xtick.color': SLATE,
                         'ytick.color': SLATE, 'axes.labelcolor': INK})
    fig = plt.figure(figsize=(11.4, 5.55), facecolor='white')
    fig.text(.045, .928, 'Can one companion keep the dust inside its Roche lobe?',
             fontsize=18, weight='bold')
    fig.text(.045, .867,
             'VHS J132435.56−425103.4    /    Circular orbit, 1,940–1,980 days    /    Primary ≥ 0.2 M☉, radius ≤ 1 R☉',
             fontsize=10.7, color=SLATE)
    fig.text(.045, .774, 'A   How far the shadow can reach', fontsize=12.2, weight='bold')
    fig.text(.516, .774, 'B   Orbital motion required by the dimming', fontsize=12.2, weight='bold')
    ax = fig.add_axes([.036, .19, .425, .53])
    ax.axis('off')
    ax.set_aspect('equal')
    ax.set_xlim(-.18, 1.76)
    ax.set_ylim(-.69, .69)
    d = {label: end-start for label, start, end in pairs}
    q_v, axis_v = geo.bounds(d['VST'])
    for q, col, face, label in [(q_v, PURPLE, '#f4e7f5', 'q = 5.28'),
                                (1., TEAL, '#dcf2ee', 'Equal masses')]:
        x, y = geo.lobe_angle(q, outline=True).T
        ax.fill(np.r_[x, x[::-1]], np.r_[y, -y[::-1]], fc=face, ec=col, lw=1.65)
        ang = geo.lobe_angle(q)
        for sign in [1, -1]:
            ax.plot([0, 1.01], [0, sign*1.01*np.tan(ang)], color=col, lw=1.35)
        ax.text(1.045 if q > 1 else 1, .447 if q > 1 else .17, label, ha='center', color=col, fontsize=9.5,
                weight='bold')
    ax.scatter([0, 1], [0, 0], s=[82, 24], color=[INK, INK], zorder=10)
    ax.text(0, -.14, 'Star', ha='center', weight='bold')
    ax.text(1, -.13, 'Companion', ha='center')
    fig.text(.045, .142, 'The two lobes are alternatives at unit separation.', color=SLATE, fontsize=9.7)
    fig.text(.045, .098, 'An equal-mass lobe spans only 239 days for a point', color=SLATE, fontsize=9.7)
    fig.text(.045, .055, 'source at the published period, even seen edge-on.', color=SLATE, fontsize=9.7)

    ax = fig.add_axes([.57, .245, .392, .46])
    ax.set_xlim(241, 440)
    ax.set_ylim(.6, 4.35)
    ax.set_yticks([1, 2, 3, 4])
    ax.set_xticks([250, 300, 350, 400])
    ax.spines[['top', 'right']].set_visible(False)
    for side in ['left', 'bottom']:
        ax.spines[side].set_color(GRID)
    ax.tick_params(color=GRID)
    ax.grid(color=GRID, lw=.7, alpha=.8)
    ax.set_axisbelow(True)
    ax.set_ylabel('Photocentre semimajor axis (au)')
    ax.set_xlabel('Time between dim measurements (days)')
    for (limit, label, style, colour) in [
            (limits[0], 'Gaia 95% limit    1.18 au', '--', TEAL),
            (limits[1], '1 mas stress    2.28 au', ':', SLATE)]:
        ax.axhline(limit, ls=style, lw=1.8, color=colour)
        ax.text(436 if style == '--' else 245, limit+.11, label,
                ha='right' if style == '--' else 'left', fontsize=9.3,
                color=colour, weight='bold')
    mass = np.geomspace(.70, 17., 100)
    x = [geo.lobe_angle(q)*geo.P_HIGH/np.pi + geo.PAD for q in mass]
    y = (mass/(1+mass)-geo.BETA)*geo.a_min(mass)
    ax.plot(x, y, color=PURPLE, lw=2.4)
    for key, caption, dx, dy in [('SM', 'VST → SkyMapper', -50, 12),
                                 ('VST', 'VST → VST', -18, 15),
                                 ('G58005', 'VST → Gaia', -13, 15)]:
        _, a = geo.bounds(d[key])
        ax.scatter(d[key], a, color=PURPLE, s=50, zorder=10, edgecolors='white')
        ax.annotate(caption, (d[key], a), (dx, dy), textcoords='offset points',
                    fontsize=9.1, color=PURPLE, weight='bold', ha='center')
    fig.text(.516, .098, 'Purple gives the minimum for ≤5% companion light in Gaia G.', fontsize=9.5, color=SLATE)
    fig.text(.516, .055, 'Free scan-angle harmonics weaken the limit to 4.96 au.', fontsize=9.5, color=SLATE)
    dest = geo.HERE.parents[1] / 'assets' / geo.HERE.name / 'cena-roche.png'
    fig.savefig(dest, dpi=120)
    print('Wrote', dest.name, dest.stat().st_size, 'bytes')
