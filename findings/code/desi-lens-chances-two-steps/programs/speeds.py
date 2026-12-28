"""Which near galaxies should show a second galaxy most often? A rough forecast for one pair of distances. Writes data/speeds.txt"""
import numpy as np
from lens import *

near, far = 0.6, 1.2
bend, slope = drake(far)
x = np.geomspace(1e-3, 60, 3000)
many = x**(slope + 1) * np.exp(-x)
above = np.concatenate([np.cumsum(((many[1:] + many[:-1]) / 2 * np.diff(np.log(x)))[::-1])[::-1], [0]])   # galaxies brighter than x
spr, catch = spread(), fiber()
with open(DATA / 'speeds.txt', 'w') as log:
    for faintest in (5, 8):
        rate = []
        speeds = (0, 100, 150, 200, 250, 300, 350, 400)
        for v in speeds:
            f = np.maximum(light(ring_size(v, near, far) if v else 0.0, catch, spr), 1e-12)
            rate.append((OFFSETS * np.interp(np.log(faintest * catch[0] / f / bend), np.log(x), above, right=0)).sum())
        line = 'faintest line %d: finds per galaxy, relative to no lens: ' % faintest + ', '.join('%d km/s %.2f' % (v, r / rate[0]) for v, r in zip(speeds, rate))
        print(line)
        print(line, file=log)
