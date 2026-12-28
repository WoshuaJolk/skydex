"""J1621+2711: is the center unsteady, does the flare stay blue, does the infrared rise? Needs numpy. Optional: --plot out.webp"""
import csv, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__))
rd = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
yr = lambda m: 1858.88 + np.asarray(m) / 365.25
# 1. Gaia: brightness against viewing angle (repeats every 180 degrees), away from the flare
G = np.array([[float(r[k]) for k in ('mjd', 'scan_angle_deg', 'g_flux', 'g_flux_error')] for r in rd('gaia.csv')])
t, a, g, e = G.T; a = np.radians(a)
X = np.c_[np.ones(len(t)), np.cos(2*a), np.sin(2*a), np.cos(4*a), np.sin(4*a)]
q = t < 57960; s = np.hypot(e, .03*g)
visit = np.r_[0, np.cumsum(np.diff(t) > 1.5)]
fit = lambda k: np.linalg.lstsq(X[k]/s[k, None], g[k]/s[k], rcond=None)[0]
pred = np.empty(len(t)); pred[~q] = X[~q] @ fit(q)
for v in set(visit[q]): pred[visit == v] = X[visit == v] @ fit(q & (visit != v))
m = g[q].mean(); r = g - pred
print('Gaia before Aug 2017: %d readings, %d visits; scatter %.0f%% raw, %.0f%% after the angle (each visit predicted from the others)' % (q.sum(), len(set(visit[q])), 100*g[q].std()/m, 100*np.sqrt((r[q]**2).mean())/m))
k = np.argmax(g); print('Gaia brightest visit MJD %.1f (%.2f)' % (t[k], yr(t[k])))
print('X-ray peak 59085.4: %.0f days later, %.0f at the galaxy (z=0.0965)' % (59085.4-t[k], (59085.4-t[k])/1.0965))
# 2. ZTF: steady afterwards? blue?
Z = {b: np.array([[float(x['mjd']), float(x['flux_uJy'])] for x in rd('ztf_nights.csv') if x['band'] == b]) for b in 'gr'}
base = {b: np.median(z[z[:, 0] > 58900, 1]) for b, z in Z.items()}
for b, z in Z.items(): print('ZTF', b, 'usual light %.1f uJy; yearly medians 2020-2025, %%:' % base[b], [round(float(100*(np.median(z[(z[:, 0] > y) & (z[:, 0] <= y+365), 1])/base[b]-1)), 1) for y in range(58900, 61000, 365)])
rng = np.random.default_rng(0)
for lo, hi in ((57, 87), (87, 117), (117, 152), (152, 192), (192, 242)):
    B = {}
    for b, z in Z.items():
        x = z[(z[:, 0]-58138 > lo) & (z[:, 0]-58138 <= hi), 1]-base[b]
        B[b] = np.median(x), np.median(rng.choice(x, (4000, len(x))), axis=1)+rng.normal(0, .005*base[b], 4000)
    c = -2.5*np.log10(np.clip(B['g'][1], .1, None)/np.clip(B['r'][1], .1, None))
    print('days %d-%d after the brightest Gaia visit: g-r of the added light %.2f (68%%: %.2f to %.2f)' % (lo, hi, -2.5*np.log10(B['g'][0]/B['r'][0]), *np.percentile(c, [16, 84])))
# 3. Infrared
W = {b: np.array([[float(x[k]) for k in ('mjd', 'flux_mJy', 'error_mJy')] for x in rd('wise.csv') if x['band'] == b]) for b in ('W1', 'W2')}
for b, w in W.items():
    A, C = w[w[:, 0] < 58000, 1], w[(w[:, 0] > 58100) & (w[:, 0] < 59700), 1]
    print(b, 'after / before the flare: +%.0f%% +- %.0f%%' % (100*(C.mean()/A.mean()-1), 100*np.hypot(A.std(ddof=1)/len(A)**.5, C.std(ddof=1)/len(C)**.5)/A.mean()))
if '--plot' in sys.argv:
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.edgecolor': '#999', 'text.color': '#222', 'axes.labelcolor': '#444', 'xtick.color': '#555', 'ytick.color': '#555'})
    fg, ax = plt.subplots(3, 1, figsize=(8, 8.4), sharex=True); B1, O1 = '#257de0', '#e0662a'
    ax[0].scatter(yr(t), g/m, s=26, facecolors='none', edgecolors='#999', label='as measured')
    ax[0].scatter(yr(t), 1+r/m, s=26, color=B1, label='viewing angle taken out')
    ax[0].set_title('Gaia: one flare, and a steady center before it', loc='left', fontsize=11, weight='bold')
    for b, c in (('g', B1), ('r', O1)):
        z = Z[b]; u = np.floor(z[:, 0]/20); p = np.array([[z[u == i, 0].mean(), np.median(z[u == i, 1])/base[b]] for i in np.unique(u) if (u == i).sum() > 2])
        ax[1].scatter(yr(p[:, 0]), p[:, 1], s=22, color=c, marker='o' if b == 'g' else 's', label={'g': 'green light', 'r': 'red light'}[b])
    ax[1].set_title('ZTF (20-day medians): the fade, then seven steady years', loc='left', fontsize=11, weight='bold')
    w = W['W2']; n = w[w[:, 0] < 58000, 1].mean(); ax[2].errorbar(yr(w[:, 0]), w[:, 1]/n, w[:, 2]/n, fmt='o', ms=5, color=B1, lw=1)
    ax[2].set_title('WISE, 4.6 micron: the infrared rises with the flare and stays up', loc='left', fontsize=11, weight='bold')
    for i, x in enumerate(ax):
        x.axhline(1, color='#ccc', lw=1, zorder=0); x.axvline(yr(59085.4), color='#666', lw=1, ls='--'); x.set_ylabel('usual light = 1'); x.set_xlim(2014, 2026)
        if i < 2: x.legend(frameon=False, loc='upper right')
    ax[0].text(yr(59085.4)+.1, 2.6, 'X-ray peak,\nAug 2020', fontsize=9)
    fg.tight_layout(); o = sys.argv[sys.argv.index('--plot')+1]; fg.savefig(o+'.png', dpi=130)
    from PIL import Image; Image.open(o+'.png').convert('RGB').save(o, quality=82); os.remove(o+'.png')
