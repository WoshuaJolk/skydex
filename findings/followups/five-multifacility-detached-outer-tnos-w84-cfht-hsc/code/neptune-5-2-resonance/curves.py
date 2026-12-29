"""Writes curves.csv for the figure from the two runs of 100 million years kept by run.py: python run.py long keep/long.npz ; python run.py neptune_massless keep/neptune_massless.npz"""
import numpy as np
z = np.load('keep/long.npz'); m = np.load('keep/neptune_massless.npz'); k = slice(None, None, 2); q = (z['a']*(1-z['e']))[k]
with open('curves.csv', 'w') as f:
    f.write('myr,angle_deg,angle_massless_deg,q_au,q_low_au,q_high_au\n')
    for t, a, b, r in zip(z['t'][k]/1e6, z['angle'][k, 0], m['angle'][k, 0], q): f.write(f'{t:.2f},{a:.0f},{b:.0f},{r[0]:.2f},{r.min():.2f},{r.max():.2f}\n')
