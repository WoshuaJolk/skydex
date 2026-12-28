"""Light-travel delay of the close pair in the outer orbit (days). Elements: Doos 2026, Zenodo 10.5281/zenodo.25114994
(CC BY 4.0), medians of his canonical fit. The delay is at most 0.008 d and changes slowly, so using his 667.354-day
period here does not decide anything about the dips."""
import numpy as np
P_IN = 0.36757651; T_PAIR = 2460054.2744           # period of the pair, one of its deeper minima (BJD TDB)
P_OUT, ECC, W1, T_PERI, AMP = 667.35355, 0.632288, np.radians(283.59525), 2458065.34769, 538.7188/86400

def delay(t):
    m = 2*np.pi*(np.asarray(t, float)-T_PERI)/P_OUT; e = m.copy()
    for _ in range(60): e = e-(e-ECC*np.sin(e)-m)/(1-ECC*np.cos(e))
    f = 2*np.arctan2(np.sqrt(1+ECC)*np.sin(e/2), np.sqrt(1-ECC)*np.cos(e/2)); w = W1+np.pi
    return AMP*((1-ECC**2)*np.sin(f+w)/(1+ECC*np.cos(f))+ECC*np.sin(w))/np.sqrt(1-(ECC*np.cos(w))**2)
