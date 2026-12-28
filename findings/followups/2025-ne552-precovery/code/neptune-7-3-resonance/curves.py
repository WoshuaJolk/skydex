"""Writes curves.csv for the figure from the runs kept by run.py (python run.py forward keep/forward.npz and so on): one row per 2,000 years."""
import os
import numpy as np
z = np.load('keep/forward.npz'); m = np.load('keep/neptune_massless.npz'); k = slice(None, None, 2); q = z['a']*(1-z['e'])
with open('curves.csv', 'w') as f:
    f.write('myr,angle_deg,angle_massless_deg,q_au,q_low_au,q_high_au\n')
    for t, a, b, c, l, h in zip(z['t'][k]/1e6, z['angle'][k, 0], m['angle'][k, 0], q[k, 0], q[k].min(1), q[k].max(1)): f.write(f'{t:.3f},{a:.0f},{b:.0f},{c:.2f},{l:.2f},{h:.2f}\n')
if os.path.exists('keep/long.npz'):
    z = np.load('keep/long.npz'); k = slice(None, None, 50); a = z['a'][k]; q = (z['a']*(1-z['e']))[k]
    with open('curves_long.csv', 'w') as f:
        f.write('myr,'+','.join(f'{x}_{j}_au' for x in 'aq' for j in range(a.shape[1]))+'\n')
        for t, r, s in zip(z['t'][k]/1e6, a, q): f.write(f'{t:.1f},'+','.join(f'{v:.2f}' for v in (*r, *s))+'\n')
