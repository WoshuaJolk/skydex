"""Observed VLT pixels and the comparison-star test. Run audit.py --plot."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
TARGET = 6088716819028539008
NORTH = 6088716823330757632
INK = '#142a45'
SLATE = '#46607b'
TEAL = '#127970'
ORANGE = '#bb4318'


def draw(folder, raw, ratios, expected, controls, bright):
    fields = pd.read_csv(folder / 'field.csv').set_index('frame')
    def field(i):
        return np.fromstring(fields.at[i, 'pixels'].replace('.', 'nan'),
                             sep=' ').reshape(67, 67)

    # Use native pixels in both frames. Reverse both axes after transposing
    # CCD-60A. Both panels are now north up, east left to within 0.3 degree.
    before = field(1).T[::-1, ::-1]/bright/.206**2
    stack = np.mean([field(i) for i in range(2, 6)], axis=0)
    during = stack/np.mean([v.at[TARGET] for v in expected.values()])/.252**2
    plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10.5,
                         'text.color': INK, 'xtick.color': SLATE, 'ytick.color': SLATE,
                         'axes.labelcolor': SLATE})
    fig = plt.figure(figsize=(11.6, 5.35), facecolor='white')
    fig.text(.04, .906, 'The third eclipse, seen in visible light', fontsize=20, weight='bold')
    fig.text(.04, .835, 'VHS J132435.56−425103.4    /    VLT observations    /    North up, east left',
             fontsize=11, color=SLATE)
    for i, (left, title, subtitle, data, scale) in enumerate([
            (.04, 'Before eclipse', 'VIMOS V   ·   2 Apr 2005', before, .206),
            (.352, 'During eclipse', 'FORS2 v_HIGH   ·   5 Aug 2011', during, .252)]):
        ax = fig.add_axes([left, .161, .292, .60])
        ax.axis('off')
        cmap = plt.get_cmap('bone').copy()
        cmap.set_bad('#eb9568')
        extent = np.array([-33.5, 33.5, -33.5, 33.5])*scale
        ax.imshow(np.arcsinh(data/.012), origin='lower', extent=extent,
                  cmap=cmap, vmin=-.9, vmax=4.9, interpolation='nearest')
        ax.set(xlim=(-5., 5.), ylim=(-3.65, 6.35))
        row = raw[1 if i == 0 else 2].loc[TARGET]
        dx, dy = row.x-round(row.x), row.y-round(row.y)
        centre = (-dy*scale, -dx*scale) if i == 0 else (dx*scale, dy*scale)
        ax.add_patch(plt.Circle(centre, .96, fill=False, ec='#64f0da', lw=1.45))
        ax.plot([-4.4, -2.4], [-2.9, -2.9], color='white', lw=2.4)
        ax.text(-3.4, -2.57, '2″', ha='center', color='white', weight='bold')
        ax.text(-4.4, 5.48, title, color='white', fontsize=10.7, weight='bold')
        fig.text(left+.146, .102, subtitle, fontsize=10, ha='center', color=SLATE)

    ax = fig.add_axes([.713, .241, .255, .475])
    ax.set_axisbelow(True)
    ax.grid(axis='y', color='#d7e2e7', lw=.75)
    ax.set_ylim(-3, 128)
    ax.set_xlim(.51, 2.86)
    ax.set_yticks([0, 25, 50, 75, 100, 125])
    ax.set_xlabel('Gaia BP − RP (mag)', labelpad=6)
    ax.spines[['top', 'right']].set_visible(False)
    for side in ['bottom', 'left']:
        ax.spines[side].set_color('#d7e2e7')
    ax.set_title('2011 flux (% of baseline)', size=11.5, weight='bold', color=INK, pad=10)
    flux = ratios.median(axis=1)*100
    c = raw[0].colour
    ax.scatter(c.loc[controls], flux.loc[controls], color=TEAL, alpha=.8, s=30, edgecolors='white', lw=.6)
    ax.scatter(c.at[NORTH], flux.at[NORTH], color=SLATE, marker='D', s=47, edgecolors='white', lw=.7, zorder=4)
    ax.scatter(c.at[TARGET], flux.at[TARGET], color=ORANGE, s=72)
    ax.scatter([.76], [68], color=TEAL, s=27)
    ax.text(.88, 68, '35 comparison stars', weight='bold', color=TEAL, va='center', size=10)
    ax.scatter([.76], [54], color=SLATE, marker='D', s=32)
    ax.text(.88, 54, 'Northern neighbour', color=SLATE, va='center', size=10)
    ax.text(2.59, 16, 'Target    4.6%', ha='right', color=ORANGE, weight='bold', size=11)
    fig.text(.04, .032, 'Circles mark the predicted position. Orange pixels failed the flat-field cut. Both images use the same brightness scale.',
             fontsize=9.5, color=SLATE)
    dest = HERE.parents[1] / 'assets' / HERE.name / 'cena-fors2.png'
    fig.savefig(dest, dpi=133)
    print('Figure size in bytes', dest.stat().st_size)
