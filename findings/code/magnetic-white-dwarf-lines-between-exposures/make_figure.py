"""Draws figure.webp from the tables in this folder. Needs numpy, scipy, matplotlib, pillow."""
import csv, os
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
from scipy.stats import chi2
H = os.path.dirname(os.path.abspath(__file__)) + '/'; read = lambda n: list(csv.DictReader(open(H + n)))
ink, mut, sf, blue, orange = '#0b0b0b', '#52514e', '#fcfcfb', '#2a78d6', '#eb6834'
M = read('magnetic_stars.csv'); O = read('other_stars_1.csv') + read('other_stars_2.csv'); vo = chi2.sf([float(r['chi2']) for r in O], [int(r['dof']) for r in O]) < 1e-3; S = {}
for r in read('stand_ins.csv'): S.setdefault(r['star'], []).append(chi2.sf(float(r['chi2']), int(r['dof'])) < 1e-3)
k, n = sum(r['changes'] == '1' for r in M), len(M)
bars = [('Magnetic\nwhite\ndwarfs', 100 * k / n, f'{k} of {n}', blue), ('All other\nwhite\ndwarfs', 100 * vo.mean(), f'{vo.sum()} of {len(O):,}', mut), ('Steady\nstand-ins (test)', 100 * sum(map(sum, S.values())) / sum(map(len, S.values())), f'{sum(map(sum, S.values()))} of {sum(map(len, S.values()))}', mut)]
fig = plt.figure(figsize=(12.8, 7), facecolor=sf); gs = fig.add_gridspec(2, 3, width_ratios=[.78, 1, 1], left=.05, right=.98, top=.9, bottom=.09, wspace=.2, hspace=.38)
def dress(q):
    q.set_facecolor(sf); q.tick_params(colors=mut, labelsize=9.5)
    for s in ('top', 'right'): q.spines[s].set_visible(False)
    for s in ('left', 'bottom'): q.spines[s].set_color('#c9c8c3')
a = fig.add_subplot(gs[:, 0]); dress(a)
for i, (name, v, txt, c) in enumerate(bars): a.bar(i, v, .56, color=c, lw=0); a.text(i, v + .4, f'{v:.1f}%' if v < 10 else f'{v:.0f}%', ha='center', fontsize=13, color=ink, va='bottom'); a.text(i, v + 1.5, txt, ha='center', fontsize=9.5, color=mut, va='bottom')
a.set_xticks(range(3)); a.set_xticklabels([b[0] for b in bars], fontsize=9.5, color=ink); a.set_ylim(0, 23); a.set_yticks([0, 5, 10, 15, 20]); a.set_ylabel('Stars whose lines change between exposures (%)', color=ink, fontsize=10); a.set_title('How often lines change', loc='left', fontsize=11.5, color=ink, pad=22)
X = read('example_spectra.csv'); names = list(dict.fromkeys(r['star'] for r in X))
for i, s in enumerate(names):
    q = fig.add_subplot(gs[i // 2, 1 + i % 2]); dress(q); ex = list(dict.fromkeys(r['exposure'] for r in X if r['star'] == s)); h = []
    for e, c in zip(ex, (blue, orange)):
        r = [z for z in X if z['star'] == s and z['exposure'] == e]; w = np.array([float(z['wavelength']) for z in r]); y = np.array([float(z['light']) for z in r]); er = np.array([float(z['error']) for z in r]); y[er > .12] = np.nan; h.append(float(r[0]['hours_after_first'])); q.plot(w, y, color=c, lw=1.3)
    late = abs(h[1] - h[0]); q.set_title(f'{s[:7]}{s[12:17]}: two exposures {late * 60:.0f} minutes apart' if late < 2 else f'{s[:7]}{s[12:17]}: two exposures {late:.1f} hours apart', loc='left', fontsize=10.5, color=ink, pad=8); q.set_xlim(4000, 7000); q.set_xticks(range(4000, 7001, 1000)); q.set_ylim(.5, 1.18)
    if i > 1: q.set_xlabel('Wavelength (Å)', color=ink, fontsize=10)
    if i % 2 == 0: q.set_ylabel('Light (1 = no line)', color=ink, fontsize=10)
fig.legend([plt.Line2D([], [], color=c, lw=2) for c in (blue, orange)], ['exposure with the strongest lines', 'exposure with the weakest lines'], loc='upper right', bbox_to_anchor=(.985, .995), ncol=2, frameon=False, fontsize=10, labelcolor=ink)
plt.savefig(H + 'figure.png', dpi=112, facecolor=sf); Image.open(H + 'figure.png').convert('RGB').save(H + 'figure.webp', 'WEBP', quality=70, method=6); print(os.path.getsize(H + 'figure.webp') // 1000, 'kB')
