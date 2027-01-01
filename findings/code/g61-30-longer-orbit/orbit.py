"""Kepler orbit, velocity model and along-scan position model shared by test.py, free_period.py and check.py."""
import csv
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares

H = Path(__file__).resolve().parent
AU_KM = 1.495978707e8

def load(name):
    return np.array([[float(x) for x in r] for r in list(csv.reader(open(H/name)))[1:]])

def kepler(M, e):
    M = np.mod(M, 2*np.pi)
    E = np.where(e > 0.8, np.pi, M)*np.ones_like(M)
    for _ in range(60):
        d = (E - e*np.sin(E) - M)/(1 - e*np.cos(E))
        E = E - d
        if np.max(np.abs(d)) < 1e-10: break
    return E

def rvmodel(t, P, T, e, w, K, g):
    E = kepler(2*np.pi*(t - T)/P, e)
    nu = 2*np.arctan2(np.sqrt(1+e)*np.sin(E/2), np.sqrt(1-e)*np.cos(E/2))
    return g + K*(np.cos(nu+w) + e*np.cos(w))

class Fit:
    """Position model for one set of velocity elements (P d, T BJD, e, omega rad, K km/s).
    Free: position offset (2), proper motion (2), parallax, node, inclination. The companion gives no light."""
    def __init__(self, G, o):
        P, T, e, w, K = o
        t, s, c, f, sig = G[:, 0], G[:, 1], G[:, 2], G[:, 3], G[:, 4]
        tau = (t - 2457936.875)/365.25
        E = kepler(2*np.pi*(t - T)/P, e)
        self.X, self.Y = np.cos(E) - e, np.sqrt(1-e*e)*np.sin(E)
        self.cw, self.sw = np.cos(w), np.sin(w)
        self.a = K*P*86400*np.sqrt(1-e*e)/(2*np.pi)/AU_KM        # a1 sin i in AU
        self.s, self.c, self.f, self.sig = s, c, f, sig
        self.base = np.stack([s, c, tau*s, tau*c])
    def orbit_al(self, O, i):
        cO, sO, ci, a = np.cos(O)[..., None], np.sin(O)[..., None], np.cos(i)[..., None], (self.a/np.sin(i))[..., None]
        cw, sw = self.cw, self.sw
        A = cw*cO - sw*sO*ci; B = cw*sO + sw*cO*ci; F = -sw*cO - cw*sO*ci; Gg = -sw*sO + cw*cO*ci
        return a*((B*self.X + Gg*self.Y)*self.s + (A*self.X + F*self.Y)*self.c)
    def design(self, O, i):
        R = self.orbit_al(O, i)
        D = np.broadcast_to(self.base.T, R.shape + (4,))
        return np.concatenate([D, (self.f + R)[..., None]], axis=-1)/self.sig[:, None]
    def solve(self, O, i, z):
        D = self.design(np.array(O), np.array(i)); y = z/self.sig
        x = np.linalg.lstsq(D, y, rcond=None)[0]
        return y - D@x, x
    def best(self, z):
        """Grid over node and inclination, then refine the four best starts."""
        O, i = np.meshgrid(np.radians(np.arange(0, 360, 4.0)), np.radians(np.arange(1.5, 180, 3.0)), indexing='ij')
        O, i = O.ravel(), i.ravel()
        Q = np.linalg.qr(self.design(O, i))[0]; y = z/self.sig
        chi = y@y - np.sum(np.einsum('gnk,n->gk', Q, y)**2, axis=1)
        starts = []
        for k in np.argsort(chi):
            if all(abs(np.angle(np.exp(1j*(O[k]-O[j])))) > 0.3 or abs(i[k]-i[j]) > 0.3 for j in starts): starts.append(k)
            if len(starts) == 4: break
        res = min((least_squares(lambda p: self.solve(p[0], p[1], z)[0], [O[k], i[k]], bounds=([-7, 0.005], [13, np.pi-0.005])) for k in starts), key=lambda s: s.cost)
        return float(2*res.cost), res.x, self.solve(*res.x, z)[1]
