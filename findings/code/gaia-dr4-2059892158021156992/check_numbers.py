"""Rebuilds the quoted numbers from the tables in this folder:  uv run --with numpy,pandas python check_numbers.py"""
import numpy as np, pandas as pd, os
H = os.path.dirname(os.path.abspath(__file__)) + '/'; R = lambda n: pd.read_csv(H + n)
mad = lambda v: 1.4826*np.nanmedian(np.abs(np.asarray(v, float) - np.nanmedian(v))); med = np.nanmedian

print('== Gaia: change against the visits before 13 January 2017 (day 2570 since 2010.0)')
g = R('gaia_visits.csv'); f = R('gaia_field_changes.csv'); d = g.days_since_2010; quiet = {}
for b in ('G', 'BP', 'RP'):
    p = quiet[b] = med(g[b][d < 2570]); print(f'{b}: {p:.3f} before')
    for n, lo, hi, c in (('2017, May to October', 2680, 2860, '_change_2017'), ('mid-March to end of June 2018', 3000, 3110, '_change_mid2018'), ('from 29 January 2019', 3300, 9999, '_change_2019')):
        v = med(g[b][(d > lo) & (d < hi)]) - p; k = f[b + c].dropna(); print(f'   {n}: {v:+.3f} mag ({100*(10**(-.4*v) - 1):+.1f}% light); {len(k)} comparison stars: median {med(k):+.4f}, scatter {mad(k):.4f}, as far off as the star: {int((abs(k - med(k)) >= abs(v - med(k))).sum())}')
g['visit'] = (d.diff() > 1.5).cumsum(); v = g.groupby('visit').agg(date=('date', 'first'), G=('G', 'median')); v['dG'] = (v.G - quiet['G']).round(3); print(f'{len(v)} visits; one by one from November 2016:', *(f'{a} {b:+.3f}' for a, b in zip(v.date, v.dG) if '2016-11' < a < '2019-03'))
print('scatter of the 21 visits before the dip: %.3f' % v.G[v.date < '2017-01-10'].std())
print('light of the two nearest Gaia stars (G 20.64 at 4.5 arcsec, 21.02 at 6.7) against the star: %.1f%% and %.1f%%' % tuple(100*10**(-.4*(np.array([20.643, 21.022]) - quiet['G']))))

print('\n== Pan-STARRS before 2015'); p = R('panstarrs_nights.csv'); q = p[p.band != 'y']; print(f'g, r, i, z: {q.mjd.nunique()} nights {q.date.min()} to {q.date.max()}, largest offset {q.dmag.abs().max():.3f} mag')

print('\n== Infrared. Normal brightness: Spitzer 3.6 micron 14.447, 4.5 micron 14.500 (GLIMPSE360, 2010-12); WISE 2014-16 gives about 14.82 and 14.77')
S = {'W1': 10**(.4*(22.5 - 14.447)), 'W2': 10**(.4*(22.5 - 14.500))}; u = R('untimely_passes.csv'); u['may'] = (u.year % 1) < .6
N = {b: u[(u.band == b) & u.may & u.year.between(2013, 2016.9)].star_flux.mean() for b in S}; print('normal, in units:', {b: round(S[b]) for b in S}, 'by WISE (May passes 2014-16):', {b: round(N[b]) for b in N})
rise = lambda a, b: f'{2.5*np.log10(1 + a/S[b]):.2f} mag ({100*a/S[b]:.0f}%)'; low = lambda a, b: f'{2.5*np.log10(1 + a/N[b]):.2f}'
s = R('infrared_stamps.csv'); y = R('infrared_yearly.csv')
def fit(q, sig, x0=-.458, y0=.188):                             # the same fit as infrared_yearly.py, from the attached stamps
    r = (q.dx_pix - x0)**2 + (q.dy_pix - y0)**2; k = r < 3.3**2; a = np.c_[np.exp(-r[k]/2/sig**2)/(2*np.pi*sig**2), np.ones(k.sum())]; return np.linalg.lstsq(a, q.difference[k], rcond=None)[0][0]
print('yearly images minus 2014-16 (table; and refitted from the stamps before the small correction for empty places)')
for _, r in y.iterrows():
    b = r.band.upper(); z = fit(s[(s.band == r.band) & (s.years == r.years)], {'w1': 6.1, 'w2': 6.4}[r.band]/2.355/2.75)
    print(f'   {b} {r.years:8s} {r.added_flux:+5d} +- {r.scatter_empty_places:3d} ({z:+.0f}), offset from the star {r.offset_from_star_arcsec} arcsec, rise {rise(max(r.added_flux, 0), b)}; with the lower WISE level {low(max(r.added_flux, 0), b)}; {r.comparison_stars} comparison stars scatter {r.comparison_scatter_mag}')
print('unTimely catalogue, each pass minus the 2014-16 passes of the same season')
for b in S:
    for m in (True, False): q = u[(u.band == b) & (u.may == m)]; z = q[q.year.between(2013, 2016.9)].star_flux.mean(); print('  ', b, 'May' if m else 'Oct', *(f'{t:.2f}:{x - z:+.0f}' for t, x in zip(q.year, q.star_flux)))
w = R('infrared_visits.csv'); print('single exposures, half-year visits; a, b and c/d are three separate reductions')
for b in S:
    q = w[(w.band == b) & (w.year > 2014)]; pk = q[q.year.between(2018.2, 2019.5)]; 
    for c in 'abcd':
        k = pk[pk[c + '_err'] < 300]; P = k[c + '_added'].mean(); h = lambda lo, hi: q[q.year.between(lo, hi) & (q[c + '_err'] < 300)][c + '_added'].mean()/P; last = q[q.year > 2024].iloc[0]
        print(f"   {b} {c}: scatter of the 6 quiet visits {q[q.year < 2017][c + '_added'].std():.0f}; peak 2018.3-2019.4 {P:.0f} = {rise(P, b)}, lower level {low(P, b)}; part of the peak: May 2017 {h(2017.2, 2017.5):.2f}, October 2017 {h(2017.6, 2018):.2f}, 2021 {h(2021, 2022):.2f}, 2023 {h(2023, 2024):.2f}, May 2024 {h(2024, 2025):.2f} ({last[c + '_added']/last[c + '_err']:.1f} sigma)")
