"""Far-ultraviolet limit on the unseen companion of Gaia DR4 3719202126535830912. Needs numpy. AB magnitudes (GALEX)."""
import csv, os
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); ME = '3719202126535830912'
R = list(csv.DictReader(open(H + '/stars.csv'))); W = list(csv.DictReader(open(H + '/white_dwarf_models.csv')))
L = lambda t: np.array([float(q) for q in t.split()])
me = next(r for r in R if r['source_id'] == ME); dm = -5*np.log10(float(me['parallax'])/100)
f, e, n = L(me['fuv_mags']), L(me['fuv_errs']), L(me['nuv_mags'])
print('FUV', f, '+/-', e, ' NUV', n, f' distance modulus {dm:.3f}')
flux = 10**(-.4*f); print(f'  the two FUV visits differ by {abs(np.diff(flux))[0]/np.hypot(*(.921*e*flux)):.1f} sigma')
cap = max(f - 2*e) - dm          # a steady white dwarf cannot outshine the fainter visit (2 sigma allowance)
print(f'Brightest allowed white dwarf: M_FUV = {cap:.2f}; with 0.1 mag for calibration and dust: {cap - .1:.2f}')
def at(m, a, c, M):
    q = [(float(r['M_FUV']), float(r[c])) for r in W if r['mass'] == m and r['atmosphere'] == a]; q.sort(); return np.interp(M, *zip(*q))
for m in ('0.85', '0.90', '0.95'):
    for a in ('hydrogen', 'helium'):
        print(f"  {m} Msun, {a:8s}: below {at(m, a, 'teff_K', cap):.0f} K ({at(m, a, 'teff_K', cap - .1):.0f}), cooling for at least {at(m, a, 'cooling_age_yr', cap)/1e9:.2f} billion years ({at(m, a, 'cooling_age_yr', cap - .1)/1e9:.2f}); at the limit it gives {100*10**(-.4*(at(m, a, 'M_NUV', cap) - n.max() + dm)):.0f} % of the NUV and {100*10**(-.4*(at(m, a, 'M_G', cap) - float(me['g']) + dm)):.2f} % of the G light")
x, y, k = [], [], []
for r in R:                      # X-ray luminosity from the ROSAT rate (Schmitt et al. 1995 conversion), 0.1-2.4 keV
    if not (r['fuv_mags'] and r['rosat_rate']): continue
    p = float(r['parallax']); h = min(max(float(r['rosat_hr1'] or 0), -1), 1)
    x.append(np.log10(float(r['rosat_rate'])*(8.31 + 5.30*h)*1e-12*4*np.pi*(3.0857e21/p)**2)); y.append(L(r['fuv_mags']).mean() + 5*np.log10(p/100)); k.append(r['source_id'])
x, y = np.array(x) - 29.5, np.array(y); i = k.index(ME); u = (np.arange(len(x)) != i) & (y > 13); w = u.copy()
for _ in range(7): b = np.polyfit(x[w], y[w], 1); d = y - np.polyval(b, x); s = 1.4826*np.median(abs(d[u])); w = u & (abs(d) < 3*s)
print(f'{len(R)} K dwarfs with FUV exposure, {len(x)} with FUV and X-ray detection')
print(f'Star: log L_X = {x[i] + 29.5:.2f}, M_FUV = {y[i]:.2f}, {-d[i]:.2f} mag brighter than the relation (scatter {s:.2f}); {(d[u] <= d[i]).sum()} of {u.sum()} other stars deviate at least as much')
z = u & (x > .1); print(f'  stars with log L_X above 29.6: {z.sum()}, of these {(d[z] <= d[i]).sum()} deviate at least as much')
a = (1.66*(.661605/365.25)**2)**(1/3)*215.03; print(f'Separation {a:.2f} solar radii; the K dwarf (0.75) can hide the companion if the tilt exceeds {np.degrees(np.arccos(.75/a)):.1f} degrees')
rp = float(me['g']) - .65 - dm     # G-RP of a normal K dwarf of this colour (assumed)
print(f"A 0.90 Msun hydrogen white dwarf at the limit gives {1e6*10**(-.4*(at('0.90', 'hydrogen', 'M_RP', cap) - rp)):.0f} parts per million of the red light")
if os.environ.get('PLOT'): print('PLOT', [[round(p + 29.5, 2), round(q, 2)] for p, q in zip(x[u], y[u])], '|', [[round(x[i] + 29.5, 2), round(y[i], 2)]], '|', [[t, round(float(np.polyval(b, t - 29.5)), 2)] for t in (27.5, 30.4)])
