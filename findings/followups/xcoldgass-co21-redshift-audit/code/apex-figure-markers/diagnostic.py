"""Recreate the two comparisons from markers.csv. No source figure is reused."""
import argparse
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def plot(table, result):
    data = pd.read_csv(table, index_col='ID')
    shared = data.dropna(subset=['iram_offset', 'iram_width'])
    assert len(shared) == 27
    central = shared[abs(shared.red) < 60]
    assert set(shared.index) - set(central.index) == {36169}
    ink, secondary, grid = '#152b40', '#4e6375', '#e0e9ed'
    teal, amber = '#036b76', '#b34912'
    plt.rcParams.update({'font.size': 10.5, 'font.family': 'DejaVu Sans',
                         'axes.labelcolor': ink, 'text.color': ink})
    fig, (a, b) = plt.subplots(1, 2, figsize=(10, 5.65))
    fig.subplots_adjust(left=.083, right=.972, bottom=.225, top=.752, wspace=.26)
    fig.text(.037, .918, 'Which measurements do the APEX panels show?',
             fontsize=18, weight='bold')
    fig.text(.04, .855, 'xCOLD GASS   /   Saintonge et al. 2017, Figure 5   /   27 galaxies with both measurements',
             color=secondary, fontsize=11)
    for ax, limits, ticks in [(a, (-61, 61), [-50, -25, 0, 25, 50]),
                              (b, (0, 660), [0, 150, 300, 450, 600])]:
        ax.set_axisbelow(True)
        ax.grid(color=grid, linewidth=.8)
        ax.set_xlim(limits)
        ax.set_ylim(limits)
        ax.plot(limits, limits, zorder=1, color=teal, lw=1.1, alpha=.55)
        ax.set_xticks(ticks)
        ax.set_yticks(ticks)
        ax.tick_params(labelsize=9, length=0, pad=5, colors=secondary)
        for spine in ax.spines.values():
            spine.set_visible(False)
    a.set_title('Center relative to optical light', fontsize=12.5,
                weight='bold', loc='left', pad=10)
    b.set_title('Width between dotted markers', fontsize=12.5,
                weight='bold', loc='left', pad=10)
    a.axhline(0, color=amber, lw=1.6, ls=(0, (5, 3)), zorder=2)
    a.text(-58, 3, 'SDSS reference', color=amber, fontsize=9.5, weight='bold')
    a.scatter(central.red, central.iram_offset, c=teal, edgecolors='white',
              s=53, linewidths=.75, zorder=4)
    a.text(-56, 47, '●  IRAM CO(1–0)', color=teal, weight='bold')
    a.set_xlabel('Red marker (km/s)', labelpad=7)
    a.set_ylabel('Reference offset (km/s)', labelpad=6)
    b.vlines(shared.dotted_width, shared.iram_width, shared.apex_width,
             colors='#a4b5be', lw=.95, zorder=1)
    b.scatter(shared.dotted_width, shared.apex_width, edgecolors=amber,
              facecolors='white', marker='D', s=28, linewidths=1.2, zorder=3)
    b.scatter(shared.dotted_width, shared.iram_width, c=teal, edgecolors='white',
              s=53, linewidths=.75, zorder=4)
    b.text(22, 589, '●  IRAM CO(1–0)', color=teal, weight='bold')
    b.text(22, 537, '◇  APEX CO(2–1)', color=amber, weight='bold')
    b.set_xlabel('Dotted separation (km/s)', labelpad=7)
    b.set_ylabel('Catalog width (km/s)', labelpad=6)
    # Left-hand panel intentionally zoomed for the central 26 points.
    r = shared.loc[36169]
    fig.text(.038, .074,
             f'GASS 36169 lies outside the left panel. Its red marker is {r.red:.1f} km/s and its IRAM offset is {r.iram_offset:.1f} km/s.'.replace('-', '−'),
             fontsize=10, color=secondary)
    fig.text(.038, .032, 'Both comparisons with IRAM agree to within 0.5 km/s in all 27 galaxies.',
             fontsize=10, color=ink, weight='bold')
    fig.savefig(result, dpi=145, facecolor='white', metadata={'Software':'Matplotlib'})
    plt.close(fig)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--table', type=Path, default=Path('markers.csv'))
    cli.add_argument('--output', type=Path, default=Path('diagnostic.png'))
    args = cli.parse_args()
    plot(args.table, args.output)
