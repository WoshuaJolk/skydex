"""Finds the bump in the 47 late spectra without being told where it is: a cubic curve plus one bell curve whose centre is free between 655 and 799 nm.
Data: late_stacks.csv (red Gaia spectra, average of the visits 100 to 450 days after the alert, divided by the instrument response).
Run: uv run --with numpy python line_fit.py"""
import csv, os
import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
S = {}
for r in csv.DictReader(open('late_stacks.csv')): S.setdefault(r['gaia_alert'], []).append([float(r[k]) for k in ('wavelength_nm', 'relative_flux', 'error')])
z0 = {r['gaia_alert']: float(r['redshift_halpha']) for r in csv.DictReader(open('candidates.csv'))}; d = []; low = []
print('alert      centre_nm  z_free_fit  z_in_table  sigma')
for n, z in z0.items():
    l, y, e = np.array(S[n]).T; e = np.hypot(e, .03); X0 = np.vander((l - 780) / 140, 4); best = None
    for w in (8.5, 10., 12., 15., 20.):            # width of the bell (sigma, nm); the instrument alone gives about 8.5
        for c in np.arange(655, 800, 1.):
            X = np.c_[X0, np.exp(-.5 * ((l - c) / w) ** 2)] / e[:, None]; q = np.linalg.lstsq(X, y / e, rcond=None)[0]; chi = ((y / e - X @ q) ** 2).sum()
            if q[-1] > 0 and (best is None or chi < best[0]): best = (chi, c, q[-1] / np.sqrt(np.linalg.inv(X.T @ X)[-1, -1]))
    zf = best[1] / 656.3 - 1; d.append(abs(zf - z)); print('%-10s %6.0f %10.3f %11.3f %8.1f' % (n, best[1], zf, z, best[2]))
    if best[2] < 5: low.append('%s %.1f' % (n, best[2]))
print('within 0.01 of the redshift in the table: %d of %d; largest difference %.4f; below 5 sigma: %s' % (sum(np.array(d) < .01), len(d), max(d), low))
