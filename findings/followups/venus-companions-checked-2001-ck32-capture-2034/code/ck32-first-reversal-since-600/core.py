"""DE421 states, adapted from the parent finding under the repository MIT license."""

import numpy as np
import rebound
import orbits as ap


def planet(n, jd):
    p, v = ap.spkf[0, n].compute_and_differentiate(jd)
    return ap.RE @ p / ap.AU, ap.RE @ v / ap.AU


def system(jd, venus=1.0):
    s = rebound.Simulation()
    s.G = ap.GMS
    for n in (10, 1, 2, 3, 4, 5, 6, 7, 8):
        x, v = planet(n, jd)
        m = 1 if n == 10 else (venus if n == 2 else 1) / ap.INV[n]
        s.add(m=m, x=x[0], y=x[1], z=x[2], vx=v[0], vy=v[1], vz=v[2])
    s.N_active = 9
    s.integrator = "ias15"
    return s


def add(s, X, V, x0, v0):
    for x, v in zip(X + x0, V + v0):
        s.add(x=x[0], y=x[1], z=x[2], vx=v[0], vy=v[1], vz=v[2])


def get(s):
    X, V = np.zeros((s.N, 3)), np.zeros((s.N, 3))
    s.serialize_particle_data(xyz=X, vxvyvz=V)
    return X, V
