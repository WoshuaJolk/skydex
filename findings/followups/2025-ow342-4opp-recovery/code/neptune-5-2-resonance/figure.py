"""Draws the figure from angles.csv, distances.csv and results.csv."""
import csv
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
col = lambda n: (lambda R: {k: np.array([float(r[k]) for r in R]) for k in R[0]})(list(csv.DictReader(open(n)))); A = col('angles.csv'); D = col('distances.csv')
held = [r for r in csv.DictReader(open('results.csv')) if r['run'] == 'shifted' and r['copy'] in ('+0.50', '+0.60', '+0.70') and float(r['turns']) < 1]; lo, hi = min(float(r['a_min_au']) for r in held), max(float(r['a_max_au']) for r in held)
plt.rcParams.update({'font.size': 11, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': '#8a8984', 'text.color': '#0b0b0b', 'axes.labelcolor': '#0b0b0b', 'xtick.color': '#52514e', 'ytick.color': '#52514e', 'savefig.facecolor': '#fcfcfb', 'axes.facecolor': '#fcfcfb'})
f, (a, b) = plt.subplots(2, 1, figsize=(8, 6.6), layout='constrained')
a.plot(A['kyr'], A['angle_moved_out_0.6au_deg'], '.', ms=2.4, color='#b5b4a8', label='control: the same orbit moved out by 0.6 au, locked'); a.plot(A['kyr'], A['angle_deg'], '.', ms=2.4, color='#2a78d6', label='2025 OW342')
a.set(xlim=(0, 100), ylim=(0, 360), yticks=range(0, 361, 90), ylabel='5:2 resonant angle (degrees)', xlabel='thousand years from now'); a.legend(loc='lower left', bbox_to_anchor=(0, 1), ncols=2, frameon=False, markerscale=5, borderaxespad=0, handletextpad=.2)
b.axhspan(lo, hi, color='#d9d8cf', lw=0); b.text(5, (lo+hi)/2, 'where the 5:2 resonance holds this orbit', ha='center', va='center', color='#52514e'); b.fill_between(D['myr'], D['a_low_au'], D['a_high_au'], color='#2a78d6', alpha=.45, lw=0)
b.text(5, D['a_low_au'].min()-.04, '100 possible orbits of 2025 OW342', ha='center', va='top', color='#1f5aa3'); b.set(xlim=(0, 10), ylim=(54.4, 55.8), ylabel='semi-major axis (au)', xlabel='million years from now')
a.grid(axis='y', color='#e4e3dc', lw=.7); a.set_axisbelow(True)
f.savefig('figure.png', dpi=120); Image.open('figure.png').convert('RGB').save('figure.webp', quality=74, method=6)
