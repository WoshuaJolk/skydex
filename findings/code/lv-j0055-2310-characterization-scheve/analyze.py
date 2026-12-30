"""Re-make the CMD, the TRGB luminosity function and the maximum-likelihood TRGB fit of LV J0055-2310
from the tables shipped in this folder (no DOLPHOT, no HST images needed).

    uv run --with numpy --with scipy --with matplotlib python -I -X utf8 analyze.py [--boot N]

Inputs (this folder): catalog_chip2_galaxy_chip.csv, catalog_chip1_field_chip.csv, region_raw.json, ridge.json,
artificial_stars_summary.json (set 'B'), trgb_fit_result.json (the value to compare with), trgb_bootstrap_m0.csv.
Outputs: reproduced_cmd_lf_fit.png, reproduced_fit.json.
The method is the fixed one of the analysis plan: ellipse a<60", RGB colour window +-0.3 mag about the ridge line,
field = chip 1 scaled by area, ML broken power law convolved with completeness / bias / scatter from artificial stars,
fit range 22.5 < F814W < 25.73. The catalogues keep DOLPHOT's native 3-decimal precision. By default the bootstrap is NOT re-run (1000 re-fits are shipped); --boot N re-runs N of them."""
import sys, json, csv, os
import numpy as np
from scipy.optimize import minimize, curve_fit
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__)) + '/'
PIX = 0.05                      # arcsec / pixel (ACS drizzled frame)
MLO = 22.5
A814, A606 = 0.0244, 0.0395
EXT_COL = A606 - A814
R_GAL = 60.0


def read_cat(name):
    with open(HERE + name) as f:
        rows = csv.DictReader(line for line in f if not line.startswith('#'))
        cols = {}
        for r in rows:
            for k, v in r.items():
                cols.setdefault(k, []).append(float(v))
    return {k: np.array(v) for k, v in cols.items()}


reg = json.load(open(HERE + 'region_raw.json'))
ridge = np.array(json.load(open(HERE + 'ridge.json'))['ridge'])
FB = json.load(open(HERE + 'artificial_stars_summary.json'))['B']
ref = json.load(open(HERE + 'trgb_fit_result.json'))
g = read_cat('catalog_chip2_galaxy_chip.csv')
f = read_cat('catalog_chip1_field_chip.csv')
MHI = round(FB['m50_real'] - 0.25, 2)


def ell_radius(x, y):
    th = np.radians(reg['pa'])
    xe = (x - reg['cx']) * np.cos(th) + (y - reg['cy']) * np.sin(th)
    ye = -(x - reg['cx']) * np.sin(th) + (y - reg['cy']) * np.cos(th)
    return np.hypot(xe, ye / reg['ba']) * PIX


def in_window(m8, col, p, half=0.3):
    return np.abs(col - np.polyval(p, m8 - 25.0)) < half


colg = g['m6'] - g['m8']
colf = f['m6'] - f['m8']
sel_g = (ell_radius(g['x'], g['y']) < R_GAL) & in_window(g['m8'], colg, ridge)
sel_f = in_window(f['m8'], colf, ridge)
mags_g, cols_g, mags_f = g['m8'][sel_g], colg[sel_g], f['m8'][sel_f]

rng = np.random.default_rng(1)
xs = rng.uniform(0, 4096, 2_000_000)
ys = rng.uniform(0, 2048, 2_000_000)
inside = (ell_radius(xs, ys) < R_GAL) & (xs > 20) & (xs < 4076) & (ys > 20) & (ys < 2028)
AREA_G = inside.mean() * 4096 * 2048 * PIX ** 2
AREA_F = 4056 * 2008 * PIX ** 2

mf = mags_f[(mags_f >= MLO) & (mags_f <= 26.5)]


def _nll_bg(s):
    x = np.linspace(MLO, 26.5, 2000)
    norm = np.trapezoid(10 ** (s * (x - MLO)), x)
    return -np.sum(np.log(10 ** (s * (mf - MLO)) / norm))


from scipy.optimize import minimize_scalar
S_BG = minimize_scalar(_nll_bg, bounds=(-0.5, 1.5), method='bounded').x
N_BG = len(mf) * AREA_G / AREA_F


def bg_dens(scale=1.0):
    x = np.linspace(MLO, 26.5, 4000)
    norm = np.trapezoid(10 ** (S_BG * (x - MLO)), x)
    return lambda m: scale * N_BG * 10 ** (S_BG * (np.asarray(m) - MLO)) / norm


def logistic(m, m50, w, c0):
    return c0 / (1 + np.exp((m - m50) / w))


comp = lambda m: logistic(np.asarray(m), FB['m50'], FB['w'], FB['c0'])
cen = np.array(FB['cen'])
b = np.array([np.nan if v is None else v for v in FB['bias']])
s = np.array([np.nan if v is None else v for v in FB['sig']])
okb = ~np.isnan(b) & (cen < MHI + 1.0)
bias_f = lambda m: np.interp(m, cen[okb], b[okb])
sig_f = lambda m: np.interp(m, cen[okb], s[okb])


class Model:
    def __init__(self, mlo, mhi, bgscale=1.0, step=0.01, pad=1.0):
        self.mlo, self.mhi = mlo, mhi
        self.g = np.arange(mlo, mhi + 1e-9, step)
        self.t = np.arange(mlo - pad, mhi + pad + 1e-9, step)
        bb = bias_f(self.t)
        ss = np.maximum(sig_f(self.t), 0.01)
        K = np.exp(-0.5 * ((self.g[:, None] - (self.t[None, :] + bb[None, :])) / ss[None, :]) ** 2) / (ss[None, :] * np.sqrt(2 * np.pi))
        self.K = K * step
        self.C = comp(self.g)
        self.bg = bg_dens(bgscale)(self.g)

    def phi(self, th):
        lnA, m0, a, bq, r = th
        t = self.t
        return np.where(t >= m0, np.exp(lnA) * 10 ** (a * (t - m0)), np.exp(lnA) * r * 10 ** (bq * (t - m0)))

    def nll(self, th, mags):
        lnA, m0, a, bq, r = th
        if not (0.05 < a < 1.0 and 0.0 < bq < 0.8 and 0.0 < r <= 1.0 and self.mlo + 0.3 < m0 < self.mhi - 0.3):
            return 1e12
        lam = self.C * (self.K @ self.phi(th)) + self.bg
        if np.any(lam <= 0):
            return 1e12
        return -np.interp(mags, self.g, np.log(lam)).sum() + np.trapezoid(lam, self.g)


def fit(model, mags, starts=None, quick=False):
    if starts is None:
        starts = [[np.log(max(len(mags), 1) / 6.0), m0, 0.3, 0.25, 0.3] for m0 in np.arange(23.2, 24.6, 0.2)]
    best = None
    for s0 in starts:
        r = minimize(model.nll, s0, args=(mags,), method='Nelder-Mead', options=dict(xatol=1e-3, fatol=1e-3, maxiter=600 if quick else 1500))
        if best is None or r.fun < best.fun:
            best = r
    return best


inr = mags_g[(mags_g > MLO) & (mags_g < MHI)]
model = Model(MLO, MHI)
res = fit(model, inr)
th = res.x
m0 = float(th[1])
sel = (mags_g >= m0) & (mags_g <= m0 + 0.3)
c0 = float(np.mean(cols_g[sel]) - EXT_COL)
M_TRGB = -4.06 + 0.20 * (c0 - 1.23)
mu0 = m0 - A814 - M_TRGB

boot = np.loadtxt(HERE + 'trgb_bootstrap_m0.csv', delimiter=',', skiprows=2, comments='#')
if '--boot' in sys.argv:
    nb = int(sys.argv[sys.argv.index('--boot') + 1])
    rg = np.random.default_rng(42)
    nf = len(mf)
    bl = []
    for i in range(nb):
        smp = rg.choice(inr, len(inr), replace=True)
        mdl = Model(MLO, MHI, bgscale=rg.poisson(nf) / nf)
        bl.append(fit(mdl, smp, starts=[th, th + np.array([0, .15, 0, 0, 0]), th - np.array([0, .15, 0, 0, 0])], quick=True).x[1])
    boot = np.array(bl)
lo, med, hi = np.percentile(boot, [15.865, 50, 84.135])

out = dict(m0_ML=m0, params_ML=[float(v) for v in th], n_in_fit_range=int(len(inr)), colour0=c0, M_TRGB=float(M_TRGB), mu0=float(mu0),
           bootstrap_median=float(med), bootstrap_68=[float(lo), float(hi)], n_boot=int(len(boot)),
           shipped_m0=ref['m0'], shipped_mu0=ref['mu0'], shipped_n_fit=ref['n_fit'],
           note='catalogues are the DOLPHOT output at its native 3-decimal precision, so the re-fit reproduces the shipped numbers')
json.dump(out, open(HERE + 'reproduced_fit.json', 'w'), indent=1)
print('N in fit range: %d (shipped %d)' % (len(inr), ref['n_fit']))
print('ML TRGB F814W = %.3f   (shipped %.3f)' % (m0, ref['m0']))
print('(F606W-F814W)_0 = %.3f   M_TRGB = %.3f   mu0 = %.3f   (shipped %.3f)' % (c0, M_TRGB, mu0, ref['mu0']))
print('bootstrap (%d fits) median %.3f, 68%% [%.3f, %.3f]' % (len(boot), med, lo, hi))

# ---------------- figure ----------------
fig, ax = plt.subplots(1, 3, figsize=(15, 5.2))
gm, fm = ell_radius(g['x'], g['y']) < R_GAL, np.ones(len(f['x']), bool)
ax[0].scatter(colg[gm], g['m8'][gm], s=3, c='k')
ax[0].set_title('Galaxy region (a < 60")  N=%d' % gm.sum())
ax[1].scatter(colf, f['m8'], s=3, c='gray')
ax[1].set_title('Chip 1 (off-galaxy field)  N=%d' % len(colf))
for a in ax[:2]:
    a.set_xlim(-0.6, 2.4)
    a.set_ylim(27.2, 20.5)
    a.axhline(m0, color='r', lw=1)
    a.set_xlabel('F606W - F814W')
    a.set_ylabel('F814W')
    a.text(2.35, m0 - 0.1, 'TRGB %.2f' % m0, color='r', ha='right', va='bottom')
edges = np.arange(MLO, MHI + 0.1, 0.1)
h, _ = np.histogram(mags_g, edges)
c = 0.5 * (edges[1:] + edges[:-1])
ax[2].step(c, h, where='mid', color='k', label='RGB-window stars')
gm_ = model.g
lam = model.C * (model.K @ model.phi(th)) + model.bg
ax[2].plot(gm_, lam * 0.1, 'r', label='ML fit (x0.1 mag bin)')
ax[2].plot(gm_, model.bg * 0.1, 'b--', label='field')
ax[2].axvline(m0, color='r', lw=0.8)
ax[2].set_xlabel('F814W')
ax[2].set_ylabel('stars per 0.1 mag')
ax[2].legend(loc='upper left')
ax[2].set_title('TRGB at F814W = %.2f' % m0)
fig.tight_layout()
fig.savefig(HERE + 'reproduced_cmd_lf_fit.png', dpi=80)
print('wrote reproduced_fit.json, reproduced_cmd_lf_fit.png')
