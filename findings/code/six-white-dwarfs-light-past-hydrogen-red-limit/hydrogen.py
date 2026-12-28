"""Wavelengths (vacuum) and strengths of hydrogen lines that start from level 2, in a uniform magnetic field, with the finite mass of the proton.
Atom at rest as a whole, atomic units, b = field / 2350.5176 MG, m = electron/proton mass ratio, mu = 1/(1+m):
    H = p^2/(2 mu) - 1/r + (b/2)(1 - m) Lz + b^2 rho^2/(8 mu)
Multiplying infinite-mass wavelengths by 1.000545 is not enough: the reach of a line that turns round in the field moves by one proton cyclotron quantum (3.3 angstrom here).
Method: radial Lagrange-Laguerre mesh times spherical harmonics (Baye 2015, Physics Reports 565, 1). Writes hydrogen_lines.csv and prints the red limits and checks (about a minute)."""
import os; os.environ.setdefault('OMP_NUM_THREADS', '2'); os.environ.setdefault('OPENBLAS_NUM_THREADS', '2')         # small matrices: more threads only slow it down
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import minimize_scalar
B0, HC, M = 2350.517567, 455.6335253, 1/1836.15267343                                       # MG; angstrom times hartree; mass ratio

class Atom:
    def __init__(s, mass=M, N=36, NL=12, h=1.7):
        s.N, s.NL, s.mu, s.lin, s.P = N, NL, 1/(1 + mass), 1 - mass, {}
        x = np.polynomial.laguerre.laggauss(N)[0]; s.r = h*x; i = np.arange(N); d = x[:, None] - x; np.fill_diagonal(d, 1)
        t = (-1.)**(i[:, None] - i)*(x[:, None] + x)/np.sqrt(np.outer(x, x))/d**2; t[i, i] = -(x**2 - 2*(2*N + 1)*x - 4)/(12*x**2); s.T = t/(2*s.mu*h*h)
    c = staticmethod(lambda l, m: np.sqrt(((l + 1)**2 - m*m)/((2*l + 1)*(2*l + 3))))
    def parts(s, m, par):                                                                     # field-free part and rho^2 part for |m| and parity of l - |m|
        N, r, c = s.N, s.r, s.c; ls = range(m + par, m + par + 2*s.NL, 2); A = np.zeros((N*s.NL,)*2); Q = A.copy()
        for i, l in enumerate(ls):
            a = slice(i*N, i*N + N); A[a, a] = s.T + np.diag(l*(l + 1)/(2*s.mu*r**2) - 1/r); Q[a, a] = np.diag(r**2/(8*s.mu)*(1 - c(l, m)**2 - (c(l - 1, m)**2 if l > m else 0)))
            if i + 1 < s.NL: b = slice(i*N + N, i*N + 2*N); Q[a, b] = Q[b, a] = np.diag(-r**2/(8*s.mu)*c(l, m)*c(l + 1, m))
        return list(ls), A, Q
    def solve(s, m, par, b, k):
        if (abs(m), par) not in s.P: s.P[abs(m), par] = s.parts(abs(m), par)
        ls, A, Q = s.P[abs(m), par]; e, v = eigh(A + b*b*Q, subset_by_index=(0, k - 1)); return e, v.T.reshape(k, s.NL, s.N), ls
    def ang(s, l1, l, m, q):                                                                  # angular part of the dipole, l,m -> l1,m+q
        if l1 == l + 1: return s.c(l, m) if q == 0 else np.sqrt((l + q*m + 1)*(l + q*m + 2)/(2*(2*l + 1)*(2*l + 3)))
        return s.c(l - 1, m) if q == 0 else -np.sqrt((l - q*m)*(l - q*m - 1)/(2*(2*l - 1)*(2*l + 1)))
    def lines(s, B, lower=('2s0', '2p0', '2p-1', '2p+1'), k=6):
        """list of (lower level, change of m, number of the upper level in its symmetry, wavelength, strength)"""
        b = B/B0; out = []; S = {}
        def st(m, p):
            if (abs(m), p) not in S: S[abs(m), p] = s.solve(m, p, b, k)
            return S[abs(m), p]
        for low in lower:
            m, p, i = {'2s0': (0, 0, 1), '2p0': (0, 1, 0), '2p-1': (-1, 0, 0), '2p+1': (1, 0, 0)}[low]; e0, v0, l0 = st(m, p)
            for q in (-1, 0, 1):
                e1, v1, l1 = st(m + q, (abs(m) + p + 1 - abs(m + q)) % 2); d = np.zeros(k); de = e1 - e0[i] + b/2*s.lin*q
                for a, la in enumerate(l1):
                    for z, lz in enumerate(l0):
                        if abs(la - lz) == 1: d += s.ang(la, lz, m, q)*(v1[:, a]*s.r*v0[i, z]).sum(1)
                out += [(low, q, j, HC/de[j], 2*de[j]*d[j]**2) for j in range(k) if de[j] > 0]
        return out

def limit(atom, key, lo, hi):
    w = lambda B: next(x[3] for x in atom.lines(B, key[:1]) if x[:3] == key); o = minimize_scalar(lambda B: -w(B), bounds=(lo, hi), method='bounded', options=dict(xatol=.02)); return -o.fun, o.x
if __name__ == '__main__':
    a = Atom(); inf = Atom(mass=0); big = Atom(N=44, NL=16, h=1.5); key = ('2p-1', -1, 0)
    x = Atom(mass=0, N=50, NL=16, h=.6); print('check, binding energies at 1 atomic unit of field, infinite proton mass: 2p-1 %.6f (literature 0.456597), 3d-2 %.6f (literature 0.353048)' % tuple(.5 - x.solve(-m, 0, 1., 2)[0][0] + m/2 for m in (1, 2)))
    for n, x in (('finite proton mass', a), ('the same, larger basis', big), ('infinite proton mass', inf)): print('strongest H-alpha component (2p-1 to 3d-2), %s: longest %.2f A at %.1f MG' % (n, *limit(x, key, 90, 150)))
    for k, lo, hi in ((('2s0', -1, 1), 50, 70), (('2s0', -1, 2), 50, 75)): print('other standing line', k, 'longest %.2f A at %.1f MG' % limit(a, k, lo, hi))
    rows = [(B, *x) for B in np.r_[np.arange(20, 62, 2), np.arange(62, 160, 4), np.arange(160, 401, 10)] for x in a.lines(float(B))]
    keep = {(r[1], r[2], r[3]) for r in rows if r[5] > .01 and 6300 < r[4] < 8600}
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'hydrogen_lines.csv'), 'w') as o:
        o.write('low,q,up,field_MG,wave_vac,strength\n'); [o.write('%s,%d,%d,%g,%.2f,%.4f\n' % (*r[1:4], r[0], *r[4:])) for r in sorted(rows, key=lambda r: (r[1], r[2], r[3], r[0])) if (r[1], r[2], r[3]) in keep]
