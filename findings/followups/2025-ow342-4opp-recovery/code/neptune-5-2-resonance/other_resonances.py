"""Looks for any other resonance p:q (p up to 60, order up to 25, within 0.35 au) in the run kept by python run.py forward keep/forward.npz. A 1-million-year window counts as held if the angle leaves a range of at least 60 degrees empty (or the number given: python other_resonances.py 10)."""
import sys
import numpy as np
from math import gcd
G = float(sys.argv[1]) if len(sys.argv) > 1 else 60; z = np.load('keep/forward.npz'); a = z['a']; print(f"semi-major axis {a.min():.2f} to {a.max():.2f} au, largest change of one orbit {np.ptp(a, 0).max():.2f} au")
def gap(x): s = np.sort(x % 360, 0); return np.vstack([np.diff(s, axis=0), s[:1]+360-s[-1:]]).max(0)
for q in range(1, 40):
    for p in range(q+1, min(q+25, 60)+1):
        if gcd(p, q) > 1 or abs(30.065*(p/q)**(2/3)-a.mean()) > .35: continue
        w = np.array([gap(x) for x in np.array_split(np.degrees(p*z['lam']-q*z['lam_neptune'][:, None]-(p-q)*z['peri_long']), 10)]) >= G
        if w.any(): print(f'{p}:{q} holds {w.any(0).sum()} of {a.shape[1]} orbits in at least one of ten windows, {(w.sum(0) >= 5).sum()} in half of them; {100*w.mean():.0f} percent of all windows')
