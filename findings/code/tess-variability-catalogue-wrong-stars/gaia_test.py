"""The Gaia test, shown on three listed stars and their neighbours (examples.csv, Gaia DR4 G light curves).
For each light curve: best sine near the listed frequency, its strength L, the light curve's own strongest rhythm between 0.02 and 25 per day, and the time of maximum against the catalogue."""
import numpy as np, pandas as pd

def clean(t, G, err):
    y = 10**(-.4*(G - np.median(G))) - 1; s = 1.4826*np.median(np.abs(y - np.median(y))) + 1e-6; k = np.abs(y - np.median(y)) < 6*s
    if .97 < k.mean() < 1: t, y, err = t[k], y[k], err[k]
    w = 1/(err**2 + max(y.var() - np.median(err)**2, 0)); return t, y, w/w.sum()

def sine(t, y, w, f):
    """share of the scatter explained, amplitude and phase of the best sine at each frequency (weighted, free mean)"""
    p, A, ph = [], [], []; u = y - (w*y).sum(); yy = (w*u*u).sum()
    for g in np.array_split(f, max(1, len(f)//2000)):
        a = 2*np.pi*np.outer(g, t); C, S = np.cos(a), np.sin(a); c, s = C@w, S@w; CC, SS, CS = (C*C)@w - c*c, (S*S)@w - s*s, (C*S)@w - c*s; YC, YS = C@(w*u), S@(w*u)
        D = CC*SS - CS**2; D = np.where(D < 1e-9, np.inf, D); B1, B2 = (YC*SS - YS*CS)/D, (YS*CC - YC*CS)/D; p.append((B1*YC + B2*YS)/yy); A.append(np.hypot(B1, B2)); ph.append(np.arctan2(B2, B1)/2/np.pi)
    return np.concatenate(p), np.concatenate(A), np.concatenate(ph)

def strength(p, n): return -(n - 3)/2*np.log10(1 - p)          # L; the list uses L > 10

def ratio(f, own):
    """is the frequency found a small-number ratio (up to 6:6) of the light curve's own strongest one?"""
    return any(abs(f*b - own*a) < 2.5e-4*max(a, b) for a in range(1, 7) for b in range(1, 7))

if __name__ == '__main__':
    e = pd.read_csv('examples.csv', dtype={'GaiaDR4': str}); w0 = pd.read_csv('wrong_star_signals.csv').set_index('TIC')
    for (tic, star), q in e.groupby(['TIC', 'star'], sort=False):
        r = w0.loc[tic]; f0 = 1/r.P_listed; t, y, w = clean(q.btjd.values, q.G.values, q.err.values); W = max(.15*r.eP/r.P_listed**2, .0007)
        p, A, ph = sine(t, y, w, np.arange(f0 - W, f0 + W, 2e-5)); j = p.argmax(); f = f0 - W + j*2e-5; pp, _, _ = sine(t, y, w, np.arange(.02, 25, 1e-4)); own = .02 + pp.argmax()*1e-4
        print(f"TIC {tic} {star:12s} P listed {r.P_listed:.6f} d | best {1/f:.6f} d, amplitude {A[j]:.4f}, L {strength(p[j], len(t)):.1f}, own strongest rhythm {1/own:.6f} d, related: {ratio(f, own)}, maximum {(ph[j] - f*r.T0 + .5)%1 - .5:+.2f} cycle from the catalogue's")
