"""Draws the figure and writes spectrum.csv, the two stretches shown in it. Needs data/ (load.sh), star.json, numpy, scipy, astropy, matplotlib, pillow. usage: figure.py OUTPUT.webp"""
import sys, io, csv, json, os, numpy as np, measure as M, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as p
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); o = json.load(open(os.path.join(HERE, 'star.json'))); T = M.read('hd15', 'vis'); S = {}
for k in (1, 2): S[k] = M.read('star%d' % k, 'vis'); S[k]['R'] = 8750
def piece(k, lo, hi, line=None):
    """star, calm star as recorded, calm star smeared by 86 km/s and laid on the star; wavelengths at the star's rest"""
    x = M.grid(lo * .98, hi * 1.02); w = np.exp(x); m = (w > lo) & (w < hi); F, _ = M.fill(M.on(S[k], x, o['series %d' % k]['speed']['hd15'][0])); t, _ = M.fill(M.on(T, x)); B = M.broad(t, 86, T['R'], 8750)[m]; F, t = F[m], t[m]
    w0 = w[m] / (1 + (51.4 - T['b']) / M.C); bad = np.zeros(len(F), bool) if line is None else np.abs(w0 - line) < 33; return w0, F / np.median(F), t / np.median(t), M.fitpiece(F, B, bad)[2] / np.median(F)
ink, mut, blue, orange = '#1f1f1e', '#6b6a66', '#2a78d6', '#eb6834'
p.rcParams.update({'font.size': 11, 'font.family': ['Helvetica', 'Arial', 'DejaVu Sans'], 'axes.edgecolor': '#c9c8c2', 'text.color': ink, 'axes.labelcolor': ink, 'xtick.color': mut, 'ytick.color': mut})
f, a = p.subplots(2, 1, figsize=(9, 7.2), dpi=150, facecolor='white'); out = csv.writer(open(os.path.join(HERE, 'spectrum.csv'), 'w'), lineterminator='\n'); out.writerow('stretch,wavelength_at_rest_angstrom,star_series_1,star_series_2,calm_star_hd150281,calm_star_smeared_86kms'.split(','))
w, F, t, B = piece(1, 6090, 6200); F2 = piece(2, 6090, 6200)[1]
for r in zip(w, F, F2, t, B): out.writerow(['metals', '%.3f' % r[0]] + ['%.4f' % q for q in r[1:]])
a[0].plot(w, t + .42, color=mut, lw=.9); a[0].plot(w, F, color=blue, lw=1.6); a[0].plot(w, B, color=orange, lw=1.4, ls=(0, (4, 2)))
a[0].text(6089, 1.49, 'calm star HD 150281, seen sharply (moved up)', fontsize=10); a[0].text(6089, .755, 'ASAS J091029 (blue) and the calm star smeared by 86 km/s (dashed orange)', fontsize=10)
a[0].set_xlim(6088, 6197); a[0].set_ylim(.74, 1.54); a[0].set_title('The lines are as wide as those of a star turning once per orbit', loc='left', fontsize=12.5, color=ink)
w, F, t, B = piece(1, 6500, 6630, 6562.8); F2 = piece(2, 6500, 6630, 6562.8)[1]
for r in zip(w, F, F2, t, B): out.writerow(['hydrogen', '%.3f' % r[0]] + ['%.4f' % q for q in r[1:]])
a[1].plot(w, F, color=blue, lw=1.6); a[1].plot(w, B, color=orange, lw=1.4, ls=(0, (4, 2))); q = (-88 - o['series 1']['V']) / M.C * 6562.8 + 6562.8
a[1].axvline(q, color=mut, lw=.8, ls=':'); a[1].text(q - .8, .70, 'place of the partner', ha='right', color=mut, fontsize=10); a[1].text(6566, .70, 'hydrogen of the star', color=mut, fontsize=10)
a[1].set_xlim(6515, 6610); a[1].set_ylim(.66, 1.1); a[1].set_title('Hydrogen: a dark line a little too shallow, no strong glow of falling gas', loc='left', fontsize=12.5, color=ink); a[1].set_xlabel("wavelength at the star's rest (angstroms)")
for x in a: x.set_ylabel('light (even light = 1)'); x.spines[['top', 'right']].set_visible(False); x.grid(axis='y', color='#ecebe6', lw=.6); x.set_axisbelow(True)
f.tight_layout(h_pad=1.6); b = io.BytesIO(); f.savefig(b, format='png'); Image.open(b).convert('RGB').save(sys.argv[1], quality=86, method=6)
