"""Draws the picture of the entry from limits.csv. Needs matplotlib with WebP support. Usage: python3 chart.py OUT.webp"""
import csv, os, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path = [p for p in sys.path if os.path.abspath(p or '.') != D]  # numbers.py beside this file would hide Python's own module of that name
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
N = {x['study']: x['fewer_than_1_in_95pct'] for x in csv.DictReader(open(os.path.join(D, 'limits.csv'), encoding='utf-8'))}
ROWS = [('S-0416', 'Stars: exact beat of\n10 to 30 seconds, 1% of the light'), ('S-0238', 'Stars: some kinds of solar cells\ntaking 10% of the blue light'),
        ('S-0465', "Stars: steady near-infrared laser line,\n30% of the star's light"), ('S-0216', 'Sun-like stars: hull around\nthe whole star, 250 to 400 K'),
        ('S-0348', "Stars: flash in one red color,\n10% of the star's red light"), ('S-0303', 'Asteroids: as light\nas a satellite'),
        ('S-0299', 'Asteroids:\none push of 3 mm/s'), ('S-0147', 'Old galaxies: half of the\nstarlight turned into heat'),
        ('S-0342', 'Unseen partners of double stars:\nclosed shell of 200 to 700 K'), ('S-0688', 'Neighborhoods in 17 spirals:\nhalf of the starlight caught'),
        ('S-0467', 'Near stars: green lamp of 2 kW\naimed at us, not close to the star'), ('S-0336', 'Giant planets:\nshaped like a half disk')]
NOTE = {'S-0688': 'by galaxy: fewer than about 1 spiral in 5', 'S-0465': 'one weak line open'}
plt.rcParams.update({'font.family': 'sans-serif', 'font.sans-serif': ['Helvetica', 'Arial', 'DejaVu Sans'], 'text.color': '#1f2937'})
fig, ax = plt.subplots(figsize=(8.667, 8.4), dpi=150)
for i, (k, name) in enumerate(ROWS):
    v = int(N[k]); y = -i
    ax.plot([1, v], [y, y], color='#c9d6e6', lw=2, solid_capstyle='butt', zorder=2); ax.plot(v, y, 'o', ms=10, color='#2a78d6', zorder=3)
    ax.text(v * 1.36, y, ('about ' if k == 'S-0348' else '') + '1 in ' + format(v, ','), va='center', fontsize=11, weight='bold', zorder=4, bbox=dict(fc='white', ec='none', pad=0.8))
    if k in NOTE: ax.text(v * 1.36, y - 0.36, NOTE[k], va='center', fontsize=9.5, zorder=4, bbox=dict(fc='white', ec='none', pad=0.4))
    ax.text(0.89, y, name, ha='right', va='center', fontsize=11, linespacing=1.1)
ax.set_xscale('log'); ax.set_xlim(1, 2.2e7); ax.set_ylim(-len(ROWS) + 0.4, 0.6)
ax.set_xticks([10 ** p for p in range(7)]); ax.set_xticklabels(['1', '1 in 10', '1 in 100', '1 in 1,000', '1 in 10,000', '1 in 100,000', '1 in a million'], fontsize=9, color='#4b5563'); ax.minorticks_off()
ax.set_yticks([]); ax.grid(axis='x', color='#eceff3', lw=1, zorder=0); ax.set_axisbelow(True)
for side in ('left', 'right', 'top'): ax.spines[side].set_visible(False)
ax.spines['bottom'].set_color('#9ca3af')
ax.set_title('Nothing clear found. So it is rarer than ... (95% sure)', loc='left', fontsize=14, pad=10, color='#1f2937')
fig.subplots_adjust(left=0.315, right=0.985, top=0.95, bottom=0.045)
fig.savefig(sys.argv[1], pil_kwargs={'quality': 88, 'method': 6})
