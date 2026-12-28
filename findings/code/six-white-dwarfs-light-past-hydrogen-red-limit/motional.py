"""How far the strongest H-alpha component moves to the red when atoms cross the magnetic field at the speed of heat (motional Stark effect).
An atom that moves across the field feels an electric field E = v x B. Second order: shift = -(1/2)(polarisability across the field) E^2 for each level, averaged over the thermal speeds. A minute at most."""
from hydrogen import Atom, B0, HC
import numpy as np
from scipy.linalg import eigh
KT, MH = 3.166811563e-6, 1837.15267343                                                      # hartree per kelvin; mass of the atom in electron masses
def across(at, m, par, i, b):
    e0, v0, l0 = at.solve(m, par, b, i + 1); s = 0.
    for q in (-1, 1):
        p1 = (abs(m) + par + 1 - abs(m + q)) % 2; ls, A, Q = at.parts(abs(m + q), p1); e, v = eigh(A + b*b*Q); v = v.T.reshape(len(e), at.NL, at.N); d = np.zeros(len(e))
        for a, la in enumerate(ls):
            for z, lz in enumerate(l0):
                if abs(la - lz) == 1: d += at.ang(la, lz, m, q)*(v[:, a]*at.r*v0[i, z]).sum(1)
        s += (d**2/(e + b/2*at.lin*q - e0[i])).sum()
    return s
if __name__ == '__main__':
    print('check, 1s without field: %.3f (4.5 times 1.0016 for the reduced mass)' % across(Atom(NL=4, h=.6), 0, 0, 0, 1e-6)); at = Atom()
    for B in (100, 117, 147):
        b = B/B0; w = next(x[3] for x in at.lines(B, ('2p-1',)) if x[:3] == ('2p-1', -1, 0)); d = across(at, -2, 0, 0, b) - across(at, -1, 0, 0, b); print('%d million gauss: mean shift at 8,000 K %.1f angstrom to the red' % (B, d*b*b*KT*8000/MH*w*w/HC))
