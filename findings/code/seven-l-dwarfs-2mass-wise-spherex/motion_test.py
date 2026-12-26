"""Agreement test between the 2MASS-to-WISE displacement and the CatWISE2020 motion, with its reversed control.
Input: CSV with r_2mass, pa_2mass (AllWISE), pmE, pmN, sE, sN (CatWISE2020, arcsec/yr).
usage: motion_test.py table.csv"""
import sys
import numpy as np, pandas as pd

BASE = 11.3                                      # years between the 2MASS and WISE epochs, one value for all sources
m = pd.read_csv(sys.argv[1])
p = np.radians(m.pa_2mass)                       # position angle of the 2MASS source seen from the WISE source
mE, mN = -m.r_2mass * np.sin(p) / BASE, -m.r_2mass * np.cos(p) / BASE
pm = np.hypot(m.pmE, m.pmN)
snr = np.hypot(m.pmE / m.sE, m.pmN / m.sN)

def passes(e, n):
    diff = np.hypot(e - m.pmE, n - m.pmN)
    cosang = (e * m.pmE + n * m.pmN) / np.hypot(e, n) / pm
    return (snr > 5) & (pm > 0.04) & (pm < 1) & (diff < 0.075) & (cosang > 0.75)

print("agree:", int(passes(mE, mN).sum()), " reversed control:", int(passes(-mE, -mN).sum()))
