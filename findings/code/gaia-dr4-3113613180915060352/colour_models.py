"""How much more would g dim than r, and r than i (Pan-STARRS filters), for each cause? Writes colour_models.csv.
usage: python colour_models.py MODEL_DIR FILTER_DIR     needs PHOENIX model spectra (Husser et al. 2013, solar composition) and filter curves from the SVO Filter Profile Service; neither is attached.
The star is taken as 6,000 or 6,500 K behind foreground dust of A_V 2.0 (Fitzpatrick 1999, R_V 3.1), which fits its spectrum from u to H before the fade."""
import sys, os
import numpy as np, pandas as pd, astropy.units as u
from astropy.io import fits
from dust_extinction.parameter_averages import F99, CCM89, O94, G23
MOD, FIL = sys.argv[1:3]; w = fits.getdata(MOD + '/wave.fits'); k = (w > 3000) & (w < 40000); w = w[k]; g = np.arange(3100, 18500, 10.)
grid = {4000: '4.50', 4400: '4.50', 4800: '4.50', 5000: '4.00', 5500: '4.00', 5900: '4.00', 6500: '4.00', 7000: '4.00'}
L = np.array([np.log(np.interp(g, w, np.convolve(fits.getdata(f'{MOD}/{t:05d}-{q}.fits')[k].astype(float), np.ones(401)/401, 'same'))) for t, q in grid.items()]); TT = np.array(list(grid))
def star(T): i = min(np.searchsorted(TT, T, side='right') - 1, len(TT) - 2); x = (T - TT[i])/(TT[i + 1] - TT[i]); return np.exp((1 - x)*L[i] + x*L[i + 1])
F = {b: np.interp(g, *np.loadtxt(f'{FIL}/PS1.{b}.dat').T[:2], 0, 0) for b in 'gri'}; mag = lambda s: np.array([-2.5*np.log10((s*F[b]*g).sum()/(F[b]/g).sum()) for b in 'gri'])
ext = lambda law, Rv: law(Rv=Rv)(np.clip(1e4/g, .301, 9.9)/u.micron); fg = 10**(-.4*2.0*ext(F99, 3.1)); O = []
for T0 in (6000, 6500):
    b = star(T0)*fg; m0 = mag(b)
    for law in (F99, O94, CCM89, G23):
        for Rv in (2.3, 2.5, 3.1, 4.0, 5.5):
            for Av in (.8, 1.9): d = mag(b*10**(-.4*Av*ext(law, Rv))) - m0; O.append(('dust', f'{law.__name__} R_V {Rv}', T0, *d))
    for T in (5500, 5000, 4800, 4600, 4400, 4200): d = mag(star(T)*fg) - m0; O.append(('star cools, size fixed', f'{T} K', T0, *d))
O.append(('grey screen', '', 0, 1., 1., 1.)); O = pd.DataFrame(O, columns=['cause', 'case', 'star_K', 'dg', 'dr', 'di']); O['g_over_r'] = O.dg/O.dr; O['r_over_i'] = O.dr/O.di
O.round(3).to_csv(os.path.dirname(os.path.abspath(__file__)) + '/colour_models.csv', index=False)
print(O.groupby(['cause', O.case.str.extract(r'(R_V [\d.]+)')[0].fillna('all')])[['g_over_r', 'r_over_i']].agg(['min', 'max']).round(2).to_string())

# the spectrum before the fade: a star, or the power law of an active galaxy? AB magnitudes: SDSS u (1998), Pan-STARRS g r i z y, UKIDSS J H (2009 to 2012)
AB = {'SDSS.u': 20.396 - .04, 'PS1.g': 18.464, 'PS1.r': 17.6043, 'PS1.i': 17.1384, 'PS1.z': 16.8515, 'PS1.y': 16.6631, 'UKIDSS.J': 15.519 + .938, 'UKIDSS.H': 15.051 + 1.379}; y = np.array(list(AB.values())); e = np.array([.08, .03, .03, .03, .03, .03, .04, .04])
FF = [np.interp(g, *np.loadtxt(f'{FIL}/{b}.dat').T[:2], 0, 0) for b in AB]; m8 = lambda s: np.array([-2.5*np.log10((s*f*g).sum()/(f/g).sum()) for f in FF])
def chi2(s, law): return min((lambda q: (((q - (q/e**2).sum()/(1/e**2).sum())/e)**2).sum())(y - m8(s*10**(-.4*A*ext(law, 3.1)))) for A in np.arange(0, 6, .1))
for law in (F99, G23):
    print(law.__name__, 'chi2 of 8 magnitudes, any foreground dust. Star:', {T: round(float(chi2(star(T), law)), 1) for T in (5000, 5500, 5900, 6500, 7000)}, 'power law F_nu ~ nu^a:', {a: round(float(chi2(g**(-a - 2.), law)), 1) for a in (-1, -.5, 0, .33, 1, 1.5, 2)})
