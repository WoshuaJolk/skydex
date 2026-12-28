#!/usr/bin/env python3
"""Every number quoted in the follow-up, from the tables in this folder and the visits.csv of the parent entry. Needs numpy; a few seconds.
The companion simulation is separate: python3 companion.py (about 2 minutes)."""
import csv, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__))
read = lambda f: list(csv.DictReader(open(os.path.join(H, f))))
col = lambda T, k: np.array([float(r[k]) for r in T])
robust = lambda a: 1.4826 * np.median(abs(a - np.median(a)))

def mean(v, e):
    w = 1 / e**2; m = (w * v).sum() / w.sum()
    return m, w.sum()**-.5, (w * (v - m)**2).sum()

print('1. NEIGHBOURING STARS fitted with a white dwarf that is not there')
T = read('neighbours.csv'); m, e, x = (col(T, k) for k in ('fake_mass', 'fake_mass_error', 'extra_noise_mas')); z = m / e
q = np.array([[float(v) for v in t['sigma_72_paths'].split()] for t in T])
print(f'{len(T)} stars, typical error {np.median(e):.2f} Suns; scatter of mass/error {z.std():.2f} (robust {robust(z):.2f})')
print(f'real path: {(z >= 4.4).sum()} stars at +4.4 sigma or more, {(z <= -4.4).sum()} at -4.4 or less, highest {z.max():.1f}')
print(f'all {q.size} turned, mirrored and shifted paths: {(q >= 4.4).sum()} at +4.4 or more = {(q >= 4.4).mean():.2%}, from {(q >= 4.4).any(1).sum()} stars')
k = x < .1; print(f'{k.sum()} stars that need no extra noise (like the target): {(q[k] >= 4.4).sum()} of {q[k].size} = {(q[k] >= 4.4).mean():.3%}')
a = np.hypot(col(T, 'accel_east'), col(T, 'accel_north')); s = np.hypot(col(T, 'accel_east') / col(T, 'accel_east_error'), col(T, 'accel_north') / col(T, 'accel_north_error'))
print(f'curved as much as the companion explanation needs (0.098 mas/yr2): {(a >= .098).sum()} stars; of these at 3 sigma or more: {((a >= .098) & (s >= 3)).sum()}')

print('\n2. DISTANT PAIRS that cannot bend light')
T = read('distant_pairs.csv'); n = len(T) - 1
for nm, k in (('pull in published positions (1 = as computed)', 'pull_published'), ('left after the correction (0 = clean)', 'pull_corrected'), ('fake mass, published (Suns)', 'fake_mass_published'), ('fake mass, corrected (Suns)', 'fake_mass_corrected')):
    v, e = col(T, k), col(T, k + '_error'); a = mean(v, e); z = v / e
    print(f'{nm:48s} {a[0]:.3f} +- {a[1]:.3f}, chi2 {a[2]:.0f}/{n}' + (f', scatter of mass/error {z.std():.2f}, beyond 3 sigma {(abs(z) > 3).sum()}' if 'fake' in k else ''))

print('\n3. ALL LENSES: measured mass / expected mass')
T = read('lenses.csv'); M, dM = col(T, 'expected_mass'), col(T, 'expected_mass_error'); wd = np.array([r['kind'] == 'white dwarf' for r in T]); fa = np.array([r['recipe'][0] == 'f' for r in T]); it = np.array([r['name'] == 'PM J08503-5848' for r in T]); new = np.array([r['in_parent_entry'] == 'False' for r in T])
for nm, k in (('all', it | True), ('without PM J08503-5848', ~it), ('  faint lenses, without it', ~it & fa), ('  bright lenses', ~fa), ('  white dwarfs, without it', ~it & wd), ('  normal stars', ~wd), ('  not in the parent entry', new)):
    out = []
    for c in ('mass_published', 'mass_corrected'):
        a = mean((col(T, c) / M)[k], (np.hypot(col(T, c + '_error'), dM) / M)[k]); out.append(f'{a[0]:5.2f} +- {a[1]:.2f} (chi2 {a[2]:.0f}/{k.sum() - 1})')
    print(f'{nm:30s} {k.sum():2d} lenses  published positions {out[0]:28s} corrected {out[1]}')
z = col(T, 'mass_corrected') / col(T, 'mass_corrected_error'); o = np.argsort(-abs(z))[:4]
print('strongest single lenses:', '; '.join(f"{T[i]['name'] or T[i]['lens']} {float(T[i]['mass_corrected']):.2f} +- {float(T[i]['mass_corrected_error']):.2f} (expected {M[i]:.2f}), {z[i]:+.1f} sigma" for i in o))
