"""Writes the two tables behind the figure. angles.csv: the angle over 100,000 years (computed here, some seconds). distances.csv: from the run kept by python run.py forward keep/forward.npz"""
import os
import numpy as np
from run import follow, B
os.makedirs('keep', exist_ok=True); n = 10*B['shifts_au'].index(.6); follow('all', 1, .1, keep='keep/a.npz'); follow('shift', 0, .1, keep='keep/b.npz'); a = np.load('keep/a.npz'); b = np.load('keep/b.npz')
with open('angles.csv', 'w') as f:
    f.write('kyr,angle_deg,angle_moved_out_0.6au_deg\n')
    for t, x, y in list(zip(a['t'], a['angle'][:, 0], b['angle'][:, n]))[::10]: f.write(f'{t/1e3:.1f},{x:.0f},{y:.0f}\n')
z = np.load('keep/forward.npz')
with open('distances.csv', 'w') as f:
    f.write('myr,a_au,a_low_au,a_high_au\n')
    for t, r in list(zip(z['t']/1e6, z['a']))[::5]: f.write(f'{t:.3f},{r[0]:.3f},{r.min():.3f},{r.max():.3f}\n')
