"""Period scan behind scan.csv (exploratory). usage: scan.py lo hi step
Velocities are fitted at each fixed period from nine starts near the observed periastron; where their chi2 is below 250 the positions are added."""
import sys, numpy as np
from scipy.optimize import least_squares
import free_period as F
from orbit import *

for P in np.arange(*map(float, sys.argv[1:4])):
    rv = lambda p: (F.y - rvmodel(F.t, P, p[0], p[1], p[2], p[3], p[4]) - p[5]*F.isnew)/F.err
    best = min((least_squares(rv, [2450904.6, e, w, 8, -20.2, -0.3], bounds=([-np.inf, 0, -np.inf, 0, -np.inf, -np.inf], [np.inf, 0.985, np.inf, 40, np.inf, np.inf]),
                x_scale=[20, 0.02, 0.1, 1, 1, 1], max_nfev=100) for e in (0.6, 0.85, 0.93) for w in (0.3, 0.9, 1.5)), key=lambda s: s.cost)
    if 2*best.cost > 250:
        print('%.0f velocities %.1f' % (P, 2*best.cost)); continue
    chi, O, i = 1e30, 0, 0
    o, i0 = Fit(F.G, [P, *best.x[:4]]).best(F.G[:, 6])[1]
    for node, inc in ((o, i0), (o, np.pi-i0), (o, np.pi/2+0.1)):
        s = F.fit(np.r_[P, best.x, node, np.clip(inc, 0.02, np.pi-0.02)], P=P)
        chi = min(chi, 2*s.cost)
    print('%.0f velocities %.1f all %.1f' % (P, 2*best.cost, chi))
