#!/usr/bin/env python3
"""EP J0043.9+4140: X-ray transient toward M31. Recomputes every number in the entry from the files beside this script; no network.
usage: python3 analyze.py [figure.png]     needs numpy, pandas, scipy (matplotlib for the figure)

Units: photon energy keV, absorption column 1e22 cm^-2. Spectral bins hold total counts in a 60 arcsec circle and in a
150-300 arcsec background ring. response.csv: expected counts per bin for a flux of 1 photon/cm2/s/keV at that energy (one pair of
energy channels), from the public FXT response files, scaled to the source's off-axis angle and to the light inside the circle."""
import os, sys
import numpy as np, pandas as pd
from datetime import datetime
from scipy.optimize import brentq, minimize_scalar
from scipy.stats import poisson
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda f, **k: pd.read_csv(os.path.join(H, f), **k)
D = 785 * 3.0857e21; A4 = 4 * np.pi * D * D; KEV = 1.602e-9          # M31 distance, cm

# ---- visits
v = rd('visits.csv'); v['t'] = [datetime.fromisoformat(s) for s in v.start_utc]; v['rate'] = (v.counts - v.background) / v.effective_exposure_s * 1e3
old, new = v[v.start_utc < '2025'], v[v.start_utc > '2025']
ul = lambda n, b: brentq(lambda s: poisson.cdf(n, s + b) / poisson.cdf(n, b) - .05, 0, 200)       # 95% limit with s >= 0
n, b, x = old.counts.sum(), old.background.sum(), old.effective_exposure_s.sum(); U = ul(n, b) / x * 1e3
lim = np.array([ul(c, g) / e * 1e3 for c, g, e in zip(old.counts, old.background, old.effective_exposure_s)])
print(f"2024: {len(old)} visits, {n} counts, {b:.1f} expected from background, {x/1e3:.1f} ks (two telescopes added); rate < {U:.2f} per ks (95%)")
for r in new.itertuples(): print(f"{r.start_utc}: {r.counts} counts, {r.background:.1f} background, {r.rate:.0f} per ks, {r.rate/U:.0f} x the 2024 limit")
print(f"single 2024 visits: limits {lim.min():.1f}-{lim.max():.1f} per ks; first 2025 visit is {new.rate.iloc[0]/lim.max():.0f}-{new.rate.iloc[0]/lim.min():.0f} x brighter")

# ---- spectrum
C = [(.03, .1, 17.3, 608.1, -2150), (.1, .284, 34.6, 267.9, -476.1), (.284, .4, 78.1, 18.8, 4.3), (.4, .532, 71.4, 66.8, -51.4), (.532, .707, 95.5, 145.8, -61.1), (.707, .867, 308.9, -380.6, 294.), (.867, 1.303, 120.6, 169.3, -47.7), (1.303, 1.84, 141.3, 146.8, -31.5), (1.84, 2.471, 202.7, 104.7, -17.), (2.471, 3.21, 342.7, 18.7, 0), (3.21, 4.038, 352.2, 18.7, 0), (4.038, 7.111, 433.9, -2.4, .75), (7.111, 8.331, 629., 30.9, 0), (8.331, 20, 701.2, 25.2, 0)]
def absorb(E, nh):       # Morrison & McCammon 1983
    s = np.zeros_like(E)
    for a, z, c0, c1, c2 in C: m = (E >= a) & (E < z); s[m] = (c0 + c1*E[m] + c2*E[m]**2) / E[m]**3 * 1e-24
    return np.exp(-nh * 1e22 * s)
def disc(E, T):          # multicolour disc, T ~ r^-3/4, photon spectrum, arbitrary scale
    r = np.logspace(0, 4, 160); y = E[:, None] / (T * r**-.75); return np.trapezoid(E[:, None]**2 / np.expm1(np.minimum(y, 300)) * r, r, axis=1)
M = {'disc': disc, 'power law': lambda E, g: E**-g, 'blackbody': lambda E, T: E**2 / np.expm1(np.minimum(E / T, 300)), 'bremsstrahlung': lambda E, T: np.exp(-E/T) / E * (E/T)**-.4}
sp = rd('spectrum.csv'); R = rd('response.csv', header=None, names=range(60)); S = []
for (o, m), g in sp.groupby(['obs_id', 'module']):
    q = R[(R[0].astype(int) == o) & (R[1] == m)]; S.append(dict(o=o, m=m, S=g.counts.values.astype(float), B=g.background_region_counts.values.astype(float), r=g.area_ratio.iloc[0], E=q[2].values.astype(float), G=q.iloc[:, 3:3+len(g)].values.astype(float), g=g))
def W(S_, B, r, mu):     # Poisson likelihood with the background level profiled out
    t = 1 / r; a = t + 1; q = S_ + B - a * mu; f = np.maximum((q + np.sqrt(q*q + 4*a*B*mu)) / (2*a), 1e-12); m1, m2 = mu + f, f * t
    return 2 * (m1 - S_ + m2 - B + np.where(S_ > 0, S_*np.log(np.maximum(S_, 1e-9)/m1), 0) + np.where(B > 0, B*np.log(np.maximum(B, 1e-9)/m2), 0)).sum()
def stat(k, p, nh, obs):  # one shape for the listed visits, free brightness in each
    tot, nm = 0, {}
    for o in obs:
        d = [s for s in S if s['o'] == o]; mu = [(M[k](s['E'], p) * absorb(s['E'], nh)) @ s['G'] for s in d]; c = np.log(sum((s['S'] - s['B']*s['r']).sum() for s in d) / sum(z.sum() for z in mu))
        q = minimize_scalar(lambda a: sum(W(s['S'], s['B'], s['r'], z*np.exp(a)) for s, z in zip(d, mu)), bounds=(c-.4, c+.4), method='bounded'); tot += q.fun; nm[o] = np.exp(q.x)
    return tot, nm
OB = sorted({s['o'] for s in S}); nb = sum(len(s['S']) for s in S); grid = {'disc': np.arange(.5, .86, .02), 'power law': np.arange(2., 3.6, .1), 'blackbody': np.arange(.3, .52, .02), 'bremsstrahlung': np.arange(1., 2.6, .1)}
NH = np.arange(0, .41, .02); print(f"\nspectra: {sum(s['S'].sum() for s in S):.0f} counts, {nb} bins, all visits together, one shape, absorption free")
for k in M:
    Z = np.array([[stat(k, p, h, OB)[0] for p in grid[k]] for h in NH]); i, j = np.unravel_index(Z.argmin(), Z.shape); ok = Z < Z.min() + 4.6
    print(f"  {k}: fit statistic {Z.min():.0f} for {nb-5} degrees of freedom; parameter {grid[k][j]:.2f} ({grid[k][ok.any(0)].min():.2f}-{grid[k][ok.any(0)].max():.2f}), column {NH[i]:.2f} ({NH[ok.any(1)].min():.2f}-{NH[ok.any(1)].max():.2f}) (90%, two parameters)")
NHG = .07; print(f"\ndisc fits per visit, column held at {NHG} (Milky Way foreground); radius for a face-on disc, 785 kpc")
E = np.logspace(-3, 1.5, 3000); best = {}
for o in OB:
    T = np.arange(.44, .90, .01); z = [stat('disc', t, NHG, [o]) for t in T]; s = np.array([q[0] for q in z]); i = s.argmin(); ok = np.where(s < s[i] + 2.71)[0]
    def props(i):
        f = disc(E, T[i]) * z[i][1][o]; w = (E > .5) & (E < 10); F = np.trapezoid(f*E, E) * KEV; X = np.trapezoid((f*E)[w], E[w]) * KEV; Xa = np.trapezoid((f*E*absorb(E, NHG))[w], E[w]) * KEV
        return F, X, Xa, D * np.sqrt(F / (2 * 5.6704e-5 * (T[i]*1.1605e7)**4)) / 1e5
    F, X, Xa, r = props(i); lo, hi = props(ok[-1])[3], props(ok[0])[3]; best[o] = (T[i], z[i][1][o], Xa)
    print(f"  {o}: kT {T[i]:.2f} ({T[ok[0]]:.2f}-{T[ok[-1]]:.2f}) keV; statistic {s[i]:.0f}/{sum(len(q['S']) for q in S if q['o'] == o)-2}; flux 0.5-10 keV {Xa:.1e} observed, {X:.1e} unabsorbed; L(0.5-10) {X*A4:.1e}, L(disc) {F*A4:.1e} erg/s; radius {r:.0f} ({lo:.0f}-{hi:.0f}) km, corrected x1.19 = {1.19*r:.0f} ({1.19*lo:.0f}-{1.19*hi:.0f}) km = innermost stable orbit of a non-spinning {1.19*r/8.86:.0f} ({1.19*lo/8.86:.0f}-{1.19*hi/8.86:.0f}) solar-mass black hole")
K = best[OB[0]][2] / new.rate.iloc[0]; print(f"\n2024 limit as flux, 0.5-10 keV: {U*K:.1e} erg/s/cm2, L < {U*K*A4:.1e} erg/s, if the spectrum were the same")
print(f"Eddington limit: {1.26e38*1.4:.1e} (1.4 solar masses, hydrogen), {1.26e39:.1e} (10 solar masses)")
p = rd('phat_within_5arcsec.csv'); b_ = p[(p.F475W - p.F814W) < .3]; print(f"Hubble PHAT, within 5 arcsec: {len(p)} stars with F475W < 25, brightest {p.F475W.min():.1f}; blue ones (F475W-F814W < 0.3): {len(b_)}")

if len(sys.argv) > 1:
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.dates as md; from scipy.ndimage import gaussian_filter
    ink, mut, bl, org = '#1f1f1e', '#6b6a66', '#2a78d6', '#eb6834'; plt.rcParams.update({'font.size': 11.5, 'text.color': ink, 'axes.labelcolor': mut, 'xtick.color': mut, 'ytick.color': mut})
    fig = plt.figure(figsize=(10, 9.4), facecolor='white'); gs = fig.add_gridspec(2, 2, hspace=.3, wspace=.22, left=.08, right=.97, top=.95, bottom=.08); ev = rd('events.csv'); e = np.arange(-240, 241, 8); tx = {}
    for j, (d, s, t) in enumerate(((old, 1, f'July to December 2024: {len(old)} visits added together'), (new, 1, '7 to 16 August 2025: 3 visits added together'))):
        a = fig.add_subplot(gs[0, j]); q = ev[ev.obs.isin(d.obs_id)]; im = gaussian_filter(np.histogram2d(q.north, q.east, bins=e)[0], 1.0) / d.effective_exposure_s.sum() * 1e3
        a.imshow(im, origin='lower', extent=[-240, 240, -240, 240], cmap='gray_r', vmin=0, vmax=1.2); a.set_xlim(225, -225); a.set_ylim(-225, 225); a.plot(0, 0, 'o', mfc='none', mec=org, ms=44, mew=2); a.set_xticks([]); a.set_yticks([]); a.set_title(t, fontsize=11.5, loc='left')
        [z.set_color('#c9c8c2') for z in a.spines.values()]
        if j == 0: a.plot([200, 80], [-200, -200], color=ink, lw=2); a.text(140, -192, '2 arcmin', ha='center', va='bottom', fontsize=10.5)
    a = fig.add_subplot(gs[1, 0]); a.errorbar(old.t, lim, yerr=lim*.35, uplims=True, fmt='_', color=mut, ms=7, lw=1.2, capsize=2.5); a.errorbar(new.t, new.rate, np.sqrt(new.counts)/new.effective_exposure_s*1e3, fmt='o', color=org, mec='white', ms=8); a.set_yscale('log'); a.set_ylim(.4, 600); a.set_xlim(datetime(2024, 6, 25), datetime(2025, 10, 20))
    a.text(datetime(2024, 7, 5), 16, '2024: nothing seen\n(arrows are upper limits)', color=mut, fontsize=10.5); a.text(datetime(2025, 7, 22), 190, 'August\n2025', ha='right', va='center', color=ink, fontsize=10.5); a.xaxis.set_major_locator(md.MonthLocator((1, 7))); a.xaxis.set_major_formatter(md.DateFormatter('%b %Y')); a.set_yticks([1, 10, 100]); a.set_yticklabels(['1', '10', '100']); a.set_title('X-ray photons per 1,000 seconds', fontsize=11.5, loc='left')
    c = fig.add_subplot(gs[1, 1]); ed = np.array([.4, .55, .7, .85, 1, 1.2, 1.4, 1.65, 1.95, 2.35, 2.9, 3.7, 5.2]); y = np.zeros(len(ed)-1); mo = np.zeros(len(ed)-1)
    for s in S:
        mu = (disc(s['E'], best[s['o']][0]) * best[s['o']][1] * absorb(s['E'], NHG)) @ s['G']; lo, hi = s['g'].e_low_kev.values, s['g'].e_high_kev.values
        f = np.clip((np.minimum(hi[:, None], ed[None, 1:]) - np.maximum(lo[:, None], ed[None, :-1])) / (hi - lo)[:, None], 0, 1); y += (s['S'] - s['B']*s['r']) @ f; mo += mu @ f
    w = np.diff(ed); m = (ed[1:] + ed[:-1]) / 2; c.stairs(mo/w, ed, color=bl, lw=2, label='Model: hot disc, about 0.65 keV'); c.errorbar(m, y/w, np.sqrt(np.maximum(y, 1))/w, w/2, fmt='o', color=org, mec='white', ms=7, lw=1.3, label='Data, August 2025'); c.set_xscale('log'); c.set_yscale('log'); c.set_xticks([.5, 1, 2, 4]); c.set_xticklabels(['0.5', '1', '2', '4']); c.xaxis.set_minor_formatter(plt.NullFormatter()); c.set_xlabel('X-ray energy (keV)'); c.set_yticks([10, 100, 1000]); c.set_yticklabels(['10', '100', '1,000']); c.set_title('X-ray spectrum: photons per keV', fontsize=11.5, loc='left'); c.legend(frameon=False, loc='lower left', fontsize=10.5)
    for z in (a, c): z.grid(axis='y', color='#e6e5e0', lw=.7); z.set_axisbelow(True); z.tick_params(length=0, which='both'); [z.spines[k].set_visible(False) for k in ('top', 'right', 'left')]
    fig.savefig(sys.argv[1], dpi=125)
