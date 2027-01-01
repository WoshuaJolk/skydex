"""Fits position, proper motion, parallax, acceleration and jerk to the along-scan positions and to model positions,
and compares with the DR4 acceleration solution (gaiadr4.nss_acceleration_astro, type JerkColour)."""
import json, numpy as np
import free_period as F
from orbit import *

G = load('transits.csv'); t, s, c, f, sig, z = G[:, 0], G[:, 1], G[:, 2], G[:, 3], G[:, 4], G[:, 6]
u = (t - 2457936.875)/365.25
D = np.stack([s, c, u*s, u*c, f, u*u/2*s, u*u/2*c, u**3/6*s, u**3/6*c], 1)/sig[:, None]
DR4 = np.array([-0.6189, -1.3443, 0.3286, 0.4420]); ERR = np.array([0.0141, 0.0112, 0.0332, 0.0233])   # accel RA, Dec; jerk RA, Dec

def poly(y):
    x = np.linalg.lstsq(D, y/sig, rcond=None)[0]
    return x[4], x[5:]

def model_positions(o, O, i):
    r, x = Fit(G, o).solve(O, i, z)
    return z - r*sig

def all_models():
    out = {'real positions': poly(z)}
    p = F.fit(F.START).x
    out['free-period orbit'] = poly(model_positions(p[:5], p[7], p[8]))
    for k, v in json.load(open(H/'orbits.json')).items():
        q = Fit(G, v['x']).best(z)[1]
        out[k + ' orbit of the test'] = poly(model_positions(v['x'], *q))
    return out

if __name__ == '__main__':
    print('DR4 solution: parallax 17.667, accel %.3f %.3f, jerk %.3f %.3f' % tuple(DR4))
    for k, (plx, a) in all_models().items():
        print('%-26s parallax %.3f accel %.3f %.3f jerk %.3f %.3f | difference from DR4 in DR4 errors: %s' % (k, plx, *a, ' '.join('%.1f' % v for v in np.abs(a-DR4)/ERR)))
