"""AT 2024qor: rebuild every quoted number and the figure from the CSV files next to this script. No network.
usage: python3 analyze.py [figure.png]     needs numpy, pandas, scipy, matplotlib"""
import sys, os
import numpy as np, pandas as pd
from scipy.optimize import curve_fit
from scipy.stats import poisson
H = os.path.dirname(os.path.abspath(__file__))
rd = lambda f: pd.read_csv(os.path.join(H, f))
mjd = lambda d: (pd.to_datetime(d) - pd.Timestamp('1858-11-17')).dt.total_seconds().values / 86400
yr = lambda m: 2000 + (np.asarray(m, float) - 51544.5) / 365.25

# Gaia alert light curve
g = rd('gaia_alert.csv'); g['mjd'] = g.jd_tcb - 2400000.5; q = g[g.mjd < 60300]; base = q.g_mag.median()
print(f"Gaia: quiet level G {base:.2f}, scatter {q.g_mag.std():.2f}, {len(q)} points to {q.date_tcb.iloc[-1][:10]}; last night {g.g_mag.tail(2).mean():.2f}")

# VST: change of the nucleus against the 2023 image (g, r); negative = brighter; 0.03 mag adopted error per night
v = rd('vst.csv'); v['mjd'] = mjd(v.night); v['add'] = 10**(-.4*v.dmag) - 1; fade = {}
for b in 'gr':
    s = v[v.band == b]; p = s.loc[s.dmag.idxmin()]; w = s[s.mjd > 60540]; e = .0276*(1 + w['add'])
    f = lambda t, a, k: a*np.exp(-(t - 60560)/k); P, C = curve_fit(f, w.mjd, w['add'], [1, 200], e)
    h = lambda t, a, t0: a*((t - t0)/100)**(-5/3); R, _ = curve_fit(h, w.mjd, w['add'], [1, 60400], e, bounds=([0, 59000], [99, 60535]))
    chi = lambda m: (((w['add'] - m)/e)**2).sum()
    j24 = s[s.mjd.between(60470, 60480)]['add'].median(); fade[b] = f(60835, *P)/j24
    print(f"VST {b}: brightest {p.dmag:+.2f} on {p.night}; e-fold {P[1]:.0f} +- {C[1,1]**.5:.0f} d (chi2 {chi(f(w.mjd,*P)):.0f}/{len(w)-2}); t^-5/3 chi2 {chi(h(w.mjd,*R)):.0f}; last {s.dmag.iloc[-1]:+.2f}; June 2025 (interpolated) / June 2024 added light {fade[b]:.2f}")

# NEOWISE, visit means in flux
n = rd('neowise.csv').sort_values('mjd'); N = {}
for b in ('w1', 'w2'):
    k = n[pd.to_numeric(n[b+'sigmpro'], errors='coerce').notna()].copy(); k['v'] = (k.mjd.diff() > 60).cumsum(); k['f'] = 10**(-.4*(k[b+'mpro'] - 15))
    a = k.groupby('v').agg(mjd=('mjd', 'mean'), f=('f', 'mean'), s=('f', 'std'), n=('f', 'size')); a['e'] = a.s/a.n**.5
    m = np.average(a.f[:-1], weights=a.e[:-1]**-2); N[b] = a.assign(f=a.f/m, e=a.e/m)
    print(f"NEOWISE {b}: {len(a)-1} quiet visits, June 2024 = {N[b].f.iloc[-1]:.2f} +- {N[b].e.iloc[-1]:.2f} x quiet")

# SPHEREx: weighted means per visit (5-MAD clip)
x = rd('spherex.csv'); x['visit'] = pd.cut(x.mjd, [60700, 60900, 61100, 61500], labels=['2025-06', '2025-12', '2026-06'])
def mean(s):
    f = s.flux_uJy; d = 1.4826*(f - f.median()).abs().median()
    if len(s) > 4: s = s[(f - f.median()).abs() < 5*d + 1e-9]
    w = s.err_uJy**-2; return (s.flux_uJy*w).sum()/w.sum(), max(w.sum()**-.5, s.flux_uJy.std()/len(s)**.5 if len(s) > 2 else 0), (s.wavelength_um*w).sum()/w.sum()
S = {}
for o in ('target', 'control_W1_15.77', 'control_W1_14.55'):
    z = x[(x.source == o) & x.wavelength_um.between(3., 3.8)]; S[o] = {k: mean(d) for k, d in z.groupby('visit', observed=True)}
    a, c = S[o]['2025-06'], S[o]['2026-06']; print(f"SPHEREx 3.0-3.8 um {o}: " + ', '.join(f"{k} {m[0]:.0f}+-{m[1]:.0f} uJy" for k, m in S[o].items()) + f"; June 2026/June 2025 = {c[0]/a[0]:.2f} +- {c[0]/a[0]*np.hypot(c[1]/c[0], a[1]/a[0]):.2f}")
D = []
for lo, hi in ((.74, 1.1), (1.1, 1.42), (1.42, 1.65), (1.65, 1.95), (1.95, 2.42), (2.42, 3.), (3., 3.4), (3.4, 3.82), (3.82, 4.4), (4.4, 5.1)):
    z = x[(x.source == 'target') & x.wavelength_um.between(lo, hi)]; a, c = mean(z[z.visit == '2025-06']), mean(z[z.visit == '2026-06']); D.append(((a[2]+c[2])/2, a[0]-c[0], np.hypot(a[1], c[1])))
D = np.array(D); l = D[:, 0]/1.25
def scan(M): 
    A = (M*D[:, 1]/D[:, 2]**2).sum(1)/(M*M/D[:, 2]**2).sum(1); return (((D[:, 1] - np.maximum(A, 0)[:, None]*M)/D[:, 2])**2).sum(1)
T = np.arange(500, 4000, 10); c = scan(1/(l**3*(np.exp(14387.77/(l*T[:, None])) - 1))); ok = T[c < c.min()+1]; al = np.arange(-1, 5, .02)
print(f"light lost June 2025 to June 2026: blackbody {T[c.argmin()]} K ({ok.min()}-{ok.max()}) at z=0.25, chi2 {c.min():.1f}/{len(D)-2}; power law chi2 {scan(D[:, 0]**al[:, None]).min():.1f}")

# tentative 0.82 um bump, same fit at the target and at the control positions
h = rd('spherex_0p75_1p1um_positions.csv'); cs = np.arange(.785, 1.05, .0025)
def bump(s, c0):
    y = s.wavelength_um.values - c0; A = np.c_[np.ones(len(s)), y, y**2, np.exp(-.5*(y/.0095)**2)]/s.err_uJy.values[:, None]; C = np.linalg.inv(A.T@A); r = (s.flux_uJy/s.err_uJy).values; b = C@A.T@r
    return b[3]/(C[3, 3]*max((((A@b) - r)**2).sum()/(len(s)-4), 1))**.5
best = {p: max((bump(s, c0), c0) for c0 in cs) for p, s in h.groupby('position') if len(s) >= 40}
print(f"0.82 um bump: target {best[0][0]:.1f} at {best[0][1]:.3f} um; highest of {len(best)-1} controls {max(b[0] for p, b in best.items() if p):.1f}")

# Einstein Probe FXT, 0.5-2 keV, 30 arcsec circle, 19-21 arcmin off axis, both modules
e = rd('einstein_probe.csv'); r = (e.counts - e.background).sum()/e.exposure_s_both_modules.sum(); mu = r*e.exposure_s_both_modules + e.background
cash = lambda k: 2*(mu.values - k + np.where(k > 0, k*np.log(np.maximum(k, 1)/mu.values), 0)).sum(-1)
sim = cash(np.random.default_rng(3).poisson(mu.values, (50000, 7))); K, lo, hi = 5.15e10, 2.9e10, 7.8e10   # rate per flux, median and 16-84% of 51 eRASS:3 sources
F = r/K; print(f"Einstein Probe: {e.counts.sum()} counts, {e.background.sum():.1f} background; constant rate p = {(sim >= cash(e.counts.values)).mean():.2f}; flux {F:.1e} ({r/hi:.1e}-{r/lo:.1e}) erg/s/cm2, 0.2-2.3 keV; expected in eRASS:3 {F/9.31e-13*355:.0f} counts")
print("weakest visit: chance of a background fluctuation %.0e" % max(poisson.sf(e.counts-1, np.maximum(e.background, .2))))

if len(sys.argv) > 1:
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    ink, mut, bl, org = '#1f1f1e', '#6b6a66', '#2a78d6', '#eb6834'; plt.rcParams.update({'font.size': 11.5, 'text.color': ink, 'axes.labelcolor': mut, 'xtick.color': mut, 'ytick.color': mut})
    fig, a = plt.subplots(3, 1, figsize=(9, 9), sharex=True, facecolor='white'); k = dict(ls='none', mec='white', mew=.5, ms=5.5)
    a[0].plot(yr(g.mjd), base - g.g_mag, 'o', color='#9a9992', label='Gaia G (public alert)', **k)
    for b, c, m, t in (('g', bl, 'o', 'VST g'), ('r', org, 's', 'VST r')): s = v[v.band == b]; a[0].errorbar(yr(s.mjd), -s.dmag, .03, color=c, marker=m, label=t, elinewidth=1, **k)
    a[0].set_title('Visible light: brightening of the galaxy centre (magnitudes)', loc='left', fontsize=12); a[0].legend(frameon=False, loc='upper left')
    w = N['w1']; a[1].errorbar(yr(w.mjd), w.f, w.e, color=bl, marker='o', elinewidth=1, label='NEOWISE 3.4 µm', **k)
    t = [np.average(x[(x.source == 'target') & (x.visit == z)].mjd) for z in S['target']]; r0 = 251.6*1.05/1.0; y = [m[0]/r0 for m in S['target'].values()]
    a[1].errorbar(yr(t), y, [.15*z for z in y], color=org, marker='s', elinewidth=1, label='SPHEREx 3.0–3.8 µm (15% scale error)', **k); a[1].set_title('Infrared (1 = level before the flare)', loc='left', fontsize=12); a[1].legend(frameon=False, loc='upper left'); a[1].set_ylim(.6, 2.7)
    ex = e.exposure_s_both_modules/1e3; a[2].errorbar(yr(mjd(e.date)), (e.counts-e.background)/ex, np.sqrt(e.counts)/ex, color=bl, marker='o', elinewidth=1, **k); a[2].set_ylim(0, 16)
    a[2].set_title('X-rays, Einstein Probe 0.5–2 keV (counts per 1,000 s per module)', loc='left', fontsize=12); a[2].text(2020.6, 5, 'eROSITA, 2019–21:\nnot in the catalogue', ha='center', color=mut)
    for z in a: z.grid(axis='y', color='#e6e5e0', lw=.7); z.set_axisbelow(True); [z.spines[s].set_visible(False) for s in ('top', 'right', 'left')]; z.tick_params(length=0)
    a[2].set_xlim(2013.8, 2026.9); fig.tight_layout(); fig.savefig(sys.argv[1], dpi=130)
