"""Hydrogen atom in a uniform magnetic field: wavelengths and strengths of the lines that start from n = 2 (H-alpha, H-beta, H-gamma, H-delta).
Laguerre functions times spherical harmonics, matrix diagonalised for each symmetry. Writes hydrogen_lines.csv (fields of 5 to 150 million gauss; some minutes).
Wavelengths are for vacuum. Lines keep their labels from field to field, so they can be interpolated.
The proton has its finite mass (corrected 2026-12-27). With m = electron/proton mass and b = field in atomic units: energy = E0(b(1+m)^2)/(1+m) + (1-m) b M/2,
where E0 is the energy for an infinitely heavy proton without the part that is linear in the field, and M the magnetic quantum number.
Until 2026-12-27 the wavelengths for an infinitely heavy proton were only multiplied by 1.000545. That left out the change of b; at 61 million gauss the lines of this star came out 0.1 to 1.7 angstrom too red.
Columns: low = lower state, q = change of m (0 pi, +1 and -1 the two sigma groups), up = number of the upper state in its symmetry, field in MG, wavelength in angstrom, f = strength."""
import os, numpy as np
from scipy.special import gammaln, roots_laguerre
from scipy.linalg import eigh
B0 = 2350.517567; LH = 455.6335253; MP = 1/1836.15267343      # MG per atomic unit; angstrom times hartree; electron mass over proton mass
NR, NL, LAM, NQ = 36, 14, .45, 130; X, WQ = roots_laguerre(NQ); r = X/LAM

def radial(l):                                               # orthonormal functions and derivatives at the nodes, weight included
    a = 2*l + 2; L = np.zeros((NR, NQ)); L[0] = 1; L[1] = 1 + a - X; M = np.zeros((NR, NQ)); M[1] = 1; M[2] = 2 + a - X
    for n in range(1, NR-1): L[n+1] = ((2*n + 1 + a - X)*L[n] - (n + a)*L[n-1])/(n + 1)
    for n in range(1, NR-2): M[n+2] = ((2*n + 2 + a - X)*M[n+1] - (n + a + 1)*M[n])/(n + 1)
    n = np.arange(NR); p = np.exp(.5*(gammaln(n+1) - gammaln(n+a+1))[:, None] + (l+1)*np.log(X)[None] + .5*np.log(WQ)[None]); return p*L, p*(L*((l+1)/X - .5) - M)
RAD = {}
def rad(l): return RAD.setdefault(l, radial(l)) if l not in RAD else RAD[l]
def c1(l, m): return np.sqrt(((l+1)**2 - m*m)/((2*l+1)*(2*l+3)))
def block(m, par):                                           # field-free part and r^2 sin^2/8 part for one |m| and parity
    ls = [l for l in range(m, m + 2*NL + 2) if l % 2 == par][:NL]; n = len(ls)*NR; H = np.zeros((n, n)); Q = np.zeros((n, n))
    for i, l in enumerate(ls):
        P, D = rad(l); s = slice(i*NR, (i+1)*NR); H[s, s] = .5*LAM**2*(D@D.T) + (P*(l*(l+1)/2/r**2 - 1/r))@P.T
        Q[s, s] = (P*(r**2/8*(1 - c1(l, m)**2 - (c1(l-1, m)**2 if l > m else 0))))@P.T
        if i+1 < len(ls): t = slice((i+1)*NR, (i+2)*NR); v = (P*(-r**2/8*c1(l, m)*c1(l+1, m)))@rad(l+2)[0].T; Q[s, t] = v; Q[t, s] = v.T
    return ls, H, Q
def ang(lf, li, m, q):
    l = li
    if lf == l+1: return np.sqrt(((l+1)**2 - m*m)/((2*l+1)*(2*l+3))) if q == 0 else np.sqrt((l + q*m + 1)*(l + q*m + 2)/(2*(2*l+1)*(2*l+3)))
    if lf == l-1: return np.sqrt((l*l - m*m)/((2*l-1)*(2*l+1))) if q == 0 else -np.sqrt((l - q*m)*(l - q*m - 1)/(2*(2*l-1)*(2*l+1)))
    return 0.
KEYS = [(0, 0), (0, 1), (1, 1), (1, 0), (2, 0)]; BL = {k: block(*k) for k in KEYS}; DM = {}
def dip(kf, k, m, q):
    if (kf, k, m, q) not in DM:
        a, b = BL[kf][0], BL[k][0]; M = np.zeros((len(a)*NR, len(b)*NR))
        for i, l1 in enumerate(a):
            for j, l0 in enumerate(b):
                if abs(l1 - l0) == 1: M[i*NR:(i+1)*NR, j*NR:(j+1)*NR] = ang(l1, l0, m, q)*((rad(l1)[0]*r)@rad(l0)[0].T)
        DM[kf, k, m, q] = M
    return DM[kf, k, m, q]
def lines(B, nup=12):
    b = B/B0; z = b*(1 + MP)**2; E = {k: eigh(BL[k][1] + z*z*BL[k][2], subset_by_index=(0, nup-1)) for k in KEYS}; out = []
    for low, k, i, m in (('2s0', (0, 0), 1, 0), ('2p0', (0, 1), 0, 0), ('2p-1', (1, 1), 0, -1), ('2p+1', (1, 1), 0, 1)):
        ei = E[k][0][i]/(1 + MP) + (1 - MP)*b*m/2
        for q in (-1, 0, 1):
            kf = (abs(m+q), 1 - k[1])
            if kf not in E: continue
            D = (1 + MP)*(E[kf][1].T@(dip(kf, k, m, q)@E[k][1][:, i]))
            for j in range(nup):
                de = E[kf][0][j]/(1 + MP) + (1 - MP)*b*(m+q)/2 - ei
                if de > 0: out.append((low, q, j, LH/de, 2*de*D[j]**2))
    return out
if __name__ == '__main__':
    rows = []
    for B in np.exp(np.linspace(np.log(5), np.log(150), 69)): rows += [(l, q, j, B, w, f) for l, q, j, w, f in lines(B)]; print('%.1f MG' % B, flush=True)
    keep = {}                                                # a line is kept if it is ever both strong enough and in the window
    for l, q, j, B, w, f in rows:
        if f > .008 and 3650 < w < 9000: keep[l, q, j] = 1
    with open(os.path.dirname(os.path.abspath(__file__)) + '/hydrogen_lines.csv', 'w') as o:
        o.write('low,q,up,field_MG,wave_vac,f\n')
        for l, q, j, B, w, f in sorted(rows):
            if (l, q, j) in keep: o.write(f'{l},{q},{j},{B:.4f},{w:.3f},{f:.4f}\n')
