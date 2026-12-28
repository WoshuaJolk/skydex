#!/usr/bin/env python3
"""Calcium limit, carbon band and speed of SDSS J122804.74+000227.8 from its public Sloan and LAMOST spectra (numpy only).
Run from any folder: python3 measure.py"""
import csv, os
import numpy as np
C = 299792.458
HERE = os.path.dirname(os.path.abspath(__file__))
vac = lambda a: a * (1 + 8.336624212083e-5 + .02408926869968 / (130.1065924522 - (1e4 / a) ** 2) + .0001599740894897 / (38.92568793293 - (1e4 / a) ** 2))
S = {}
with open(os.path.join(HERE, 'spectra.csv')) as f:
    for r in csv.DictReader(f):
        S.setdefault(r['spectrum'], []).append([float(r[k]) for k in ('wavelength_vacuum_A', 'flux', 'inverse_variance')])
S = {k: np.array(v).T for k, v in S.items()}
with open(os.path.join(HERE, 'models.csv')) as f:
    cols = f.readline().strip().split(',')
M = dict(zip(cols, np.loadtxt(os.path.join(HERE, 'models.csv'), delimiter=',', skiprows=1).T))
G = M['wavelength_vacuum_A']
R = {'sloan': 1800., 'lamost': 1500.}
XCA, XC = np.arange(-5.5, -2.4, .5), np.arange(-3., -.4, .5)
# temperature (K) and Balmer-line speed of the wavelength scale (the Sloan file is already shifted to rest)
STARS = {'J1228_sloan': 5900, 'J1228_lamost': 5900, 'J1029_lamost': 5810, 'J1253_lamost': 6250, 'J0815_lamost': 6090}  # above 6,000 K the 6,000 K models are used

def lsq(w, f, iv, c0, half, shape, order=2):
    m = (abs(w - c0) < half) & (iv > 0); x = (w[m] - c0) / half; s = np.sqrt(iv[m])
    A = np.c_[np.array([x ** k for k in range(order + 1)]).T, -shape(w[m])] * s[:, None]
    p = np.linalg.lstsq(A, f[m] * s, rcond=None)[0]; V = np.linalg.pinv(A.T @ A)
    return p[-1], V[-1, -1] ** .5, ((f[m] * s - A @ p) ** 2).sum(), m.sum(), p[0]

def speed(w, f, iv):
    v = np.arange(-400, 401, 5.); t = np.zeros(len(v))
    for l in (4101.74, 4340.46, 4861.33):
        for j, u in enumerate(v):
            c = vac(l) * (1 + u / C); t[j] += lsq(w, f, iv, c, 35, lambda x: 1 / (1 + ((x - c) / (c * 170 / C)) ** 2))[2]
    j = np.clip(t.argmin(), 3, len(v) - 4); q = np.polyfit(v[j - 3:j + 4], t[j - 3:j + 4], 2)
    return -q[1] / 2 / q[0]

def smooth(y, res, step=.25):
    s = 4100 / res / 2.355 / step; n = int(4 * s) + 1; k = np.exp(-.5 * (np.arange(-n, n + 1) / s) ** 2)
    return np.convolve(np.pad(y, n, 'edge'), k / k.sum(), 'valid')

def template(T, el, x, res, lo, hi):
    """1 - model(element)/model(hydrogen and helium only), interpolated in temperature"""
    t = [5750, 6000]; j = 0; u = np.clip((T - 5750) / 250., 0, 1)
    m = (G > lo) & (G < hi)
    return G[m], smooth(1 - ((1 - u) * M['T%d_%s%.1f' % (t[j], el, x)][m] + u * M['T%d_%s%.1f' % (t[j + 1], el, x)][m]), res)

def curve(w, f, iv, T, el, X, res, c0, half, lo, hi, order):
    out = []
    for x in X:
        g, y = template(T, el, x, res, lo, hi); base = np.interp(w, G, (M['T5750_none'] + M['T6000_none']) / 2)
        m = (abs(w - c0) < half) & (iv > 0); z = (w[m] - c0) / half; s = np.sqrt(iv[m]); mod = 1 - np.interp(w[m], g, y, left=0, right=0)
        if el == 'C': mod = mod * base[m]
        A = (mod * np.array([z ** k for k in range(order + 1)])).T * s[:, None]; r = f[m] * s - A @ np.linalg.lstsq(A, f[m] * s, rcond=None)[0]; out.append((r ** 2).sum())
    return np.array(out), m.sum()

def bound(X, chi, dchi):
    x = np.linspace(X[0], X[-1], 601); y = np.interp(x, X, chi); d = y - y.min(); ok = np.where(d < dchi)[0]
    return x[ok[-1]]

if __name__ == '__main__':
    KL = vac(3933.66); tot = {}
    for n, T in STARS.items():
        w, f, iv = S[n]; res = R[n.split('_')[1]]; v = speed(w, f, iv); wr = w / (1 + v / C)
        sig = np.hypot(KL / res, .6) / 2.355
        line = lambda c: (lambda x: np.exp(-.5 * ((x - c) / sig) ** 2))
        a, e, _, _, c = lsq(wr, f, iv, KL, 28, line(KL)); k = sig * 2.5066 / c
        blank = []
        for c0 in np.r_[np.arange(3902, 3926, 2.), np.arange(3944, 3956, 2.), np.arange(3990, 4082, 3.), np.arange(4125, 4215, 3.)]:
            q = lsq(wr, f, iv, c0, 28, line(c0)); blank.append(q[0] / q[1])
        noise = max(1., np.std(blank))
        ca, _ = curve(wr, f, iv, T, 'Ca', XCA, res, KL, 28, 3905, 3965, 2); ca = ca / noise ** 2
        ch, nn = curve(wr, f, iv, T, 'C', XC, res, 4303., 60, 4165, 4448, 3); ch0, _ = curve(wr, f, iv, T, 'C', [-3.], res, 4303., 60, 4165, 4448, 3)
        x = np.linspace(-3, -.5, 251); y = np.interp(x, XC, ch); cs = max(1., ch.min() / nn)
        # carbon band significance: amplitude of the best band shape
        best = x[y.argmin()]; xb = XC[np.abs(XC - best).argmin()]; g, t = template(T, 'C', xb, res, 4165, 4448); q = lsq(wr, f / np.interp(wr, G, (M['T5750_none'] + M['T6000_none']) / 2), iv * np.interp(wr, G, (M['T5750_none'] + M['T6000_none']) / 2) ** 2, 4303., 60, lambda z: np.interp(z, g, t, left=0, right=0), 3)
        print('%-13s %d K  speed %+4.0f km/s | calcium K %+.2f +- %.2f A (noise x%.1f) -> [Ca/H] < %.1f (95%%), < %.1f (3 sigma) | CH band %.1f sigma, best [C/H] %.1f' % (n, T, v, a * k, e * k * noise, noise, bound(XCA, ca, 2.71), bound(XCA, ca, 7.74), q[0] / q[1] / cs ** .5, best))
        tot[n] = (ca, ch)
    for lab, i, X in (('[Ca/H]', 0, XCA),):
        both = tot['J1228_sloan'][i] + tot['J1228_lamost'][i]; print('J1228, both surveys: %s < %.1f (95%%), < %.1f (3 sigma)' % (lab, bound(X, both, 2.71), bound(X, both, 7.74)))
