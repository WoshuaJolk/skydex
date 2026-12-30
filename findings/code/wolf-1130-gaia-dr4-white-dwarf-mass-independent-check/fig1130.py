"""Figure for the Wolf 1130 check. Reruns the fit of w1130fit.py (without the bootstrap).
Usage: python fig1130.py <epoch_astrometry.csv> <outdir with w1130fit.json> <figdir>"""
import sys, os, json
import numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
EP, D, FD = sys.argv[1:4]
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'w1130fit.py')).read()
sys.argv = ['x', EP, D]
exec(src.split('rng = np.random')[0])
R = json.load(open(os.path.join(D, 'w1130fit.json')))
os.makedirs(FD, exist_ok=True)
# along-scan orbit signal: data minus fitted star motion, against the two orbit models
lin = q[:6]
obs = w - base @ lin
mod = phys_model(q, allx) - base @ lin
q124, _ = phys(allx, jit, a_fix=a124, ci_fix=ci124, start=q)
mod124 = phys_model(q124, allx) - base @ q124[:6]
sg = np.hypot(e, jit)
fig, ax = plt.subplots(1, 2, figsize=(7.4, 3.3), gridspec_kw=dict(width_ratios=[1.05, 1], wspace=.32))
lim = 0.75
ax[0].plot([-lim, lim], [-lim, lim], color='#555', lw=1.2, label='orbit fitted here (0.487 mas)')
ax[0].errorbar(mod, obs, sg, fmt='o', ms=3.5, color='#1f4e9c', lw=.8, capsize=0, label='Gaia DR4, one point per passage')
ax[0].plot(mod124, obs, 'x', color='#b5422a', ms=4, mew=.9, label='same data against a 1.24 Msun orbit')
ax[0].set_xlabel('orbit model, along scan (mas)'); ax[0].set_ylabel('Gaia position minus star motion (mas)')
ax[0].set_xlim(-lim, lim); ax[0].set_ylim(-lim, lim); ax[0].legend(fontsize=6.6, frameon=False, loc='upper left')
m1 = np.linspace(0.22, 0.38, 33)
for name, col, fn in (('from orbit size', '#1f4e9c', lambda m: [m2(m, EDGE / a) for a in R['phys']['a_95']]),
                      ('from orbit shape', '#1a7f4b', lambda m: [m2(m, np.sqrt(1 - c * c)) for c in R['phys']['cos_i_95']])):
    v = np.array([fn(x) for x in m1])
    ax[1].fill_between(m1, v[:, 0], v[:, 2], color=col, alpha=.18, lw=0)
    ax[1].plot(m1, v[:, 1], color=col, lw=1.6, label=name)
ax[1].axhline(1.24, color='#b5422a', ls='--', lw=1.2); ax[1].text(0.225, 1.26, '1.24 Msun (2018)', fontsize=7, color='#b5422a')
ax[1].axhspan(1.09, 1.43, color='#b5422a', alpha=.07, lw=0)
ax[1].set_xlabel('mass of the red dwarf (Msun)'); ax[1].set_ylabel('white dwarf mass (Msun)')
ax[1].set_ylim(0.3, 1.5); ax[1].legend(fontsize=7, frameon=False, loc='center right')
for a in ax:
    a.spines[['top', 'right']].set_visible(False); a.grid(alpha=.25, lw=.5)
ax[0].set_title('a', loc='left', fontsize=9, fontweight='bold'); ax[1].set_title('b', loc='left', fontsize=9, fontweight='bold')
fig.savefig(os.path.join(FD, 'fig1.png'), dpi=200, bbox_inches='tight')
rms = lambda r: float(np.sqrt(np.mean(r ** 2)))
print('rms vs fitted orbit', rms(obs - mod), 'vs 1.24 orbit', rms((w - phys_model(q124, allx))))
