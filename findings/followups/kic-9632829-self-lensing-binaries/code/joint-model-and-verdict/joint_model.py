#!/usr/bin/env python3
"""Joint pulse, eclipse, velocity and position model of KIC 9632829, after Kawahara et al. (2026, arXiv 2612.16695).

Runs the authors' own functions (github.com/HajimeKawahara/GaiaTessSLB, commit 1224c75, fetched on first use) on Kepler light curves
and Gaia DR4 epoch data. Needs audit.py in the same folder, and numpy, scipy, pandas, astropy, jax, jaxoplanet, numpyro.
Usage: python3 joint_model.py DATA_DIR [RUN ...]     Writes one npz of posterior draws per run to DATA_DIR/draws (summarise.py reads them).

Changes from the paper, each forced by the data:
 1. Kepler 29.4-min cadences (unbinned) and the Kepler response replace TESS 10-min bins and the TESS response.
 2. No Gaia epoch velocity of this star is valid, so each visit enters through its RVS spectrum: ln L(velocity) against five G/K templates.
    The 1 km/s velocity jitter is dropped, since one visit resolves tens of km/s.
 3. An eccentric orbit can move the eclipse up to 1.3 d away from half an orbit. White dwarf fits therefore also use the 2-day windows on
    either side; without them a hot white dwarf could hide by shifting its eclipse out of the data.
 4. With no eclipse detected, the white dwarf posterior has many narrow ridges in e cos(omega), where noise dips could pass for an eclipse, and NUTS
    stalls. It is therefore obtained from the dark-lens draws, weighted by the exact likelihood ratio of the two models (white_dwarf()).
 5. Light curves are computed at phase nodes and interpolated to the cadences (the orbit is strictly periodic). Near the best fit this
    differs from the exact curve by about 0.6 ppm on a 245 ppm pulse, less than 0.01 in ln L.
"""
import os, sys, json, time, glob, tarfile, urllib.request
os.environ.setdefault('XLA_FLAGS', '--xla_force_host_platform_device_count=4 --xla_cpu_multi_thread_eigen=false intra_op_parallelism_threads=1')
D = sys.argv[1] if len(sys.argv) > 1 else 'audit_data'
sys.argv = [sys.argv[0], D] + sys.argv[2:]
import numpy as np, pandas as pd
from astropy.io import fits
from astropy.time import Time
import audit as A

REPO = 'https://raw.githubusercontent.com/HajimeKawahara/GaiaTessSLB/1224c754d7c0bce26ee1662542f37b44755a3329/'
CODE = os.environ.get('SLB_CODE', f'{D}/GaiaTessSLB') + '/'
FILES = ['joint_slb/%s.py' % x for x in ('__init__', 'data', 'fit', 'jax_fit', 'jax_model', 'model', 'wd')] + ['slc6/%s.py' % x for x in ('__init__', 'data', 'likelihood', 'model', 'secondary', 'kepler', 'ns')] \
    + ['slb5_epochs/%s.py' % x for x in ('__init__', 'data', 'model', 'atmosphere')] + ['scripts/__init__.py', 'scripts/common/__init__.py', 'scripts/common/source_layout.py'] \
    + ['data/raw/wd_model/seq_%03d_thick.txt' % m for m in range(40, 121, 5)] + ['data/raw/wd_model/tess_response.xml', 'data/raw/wd_model/gaia_g_response.xml'] + ['data/raw/slc6_wd_extension/seq_%d_thick.txt' % m for m in (125, 130)] \
    + ['results/full_sample/candidate_272090787/epoch_refit_20261208/atmosphere_band_grid.npz', 'data/raw/slb5_refit_20261208/grid_ir.tar']
for f in FILES:
    os.makedirs(os.path.dirname(CODE + f), exist_ok=True); A.fetch(REPO + f, CODE + f)
sys.path.insert(0, CODE)
import jax, jax.numpy as jnp
from jax.scipy.special import logsumexp
from joint_slb import jax_model as core, jax_fit, wd
from slb5_epochs import model as spec, atmosphere
from slc6 import secondary as WD, model as orbit_model, kepler as kepler_orbit, likelihood as LK, ns as DARK

# ---------------------------------------------------------------- Kepler response in place of TESS
KP_W = np.arange(4100, 9201, 100.) * 1e-10                            # m; instrument response as packaged in pyphot 2.1.1 (KEPLER_Kp), every 100 A
KP_T = np.array([.0007, .0128, .1815, .4278, .4648, .5023, .5335, .5584, .5964, .6239, .634, .6556, .672, .676, .6809, .7035, .7101, .7069, .7242, .7135, .7058, .6855, .687, .6679, .6701, .6568, .6531, .642, .6242, .6159, .6025, .5814, .567,
                 .5562, .5412, .5228, .5022, .4841, .4761, .4681, .4395, .4156, .383, .352, .3322, .3155, .2948, .2434, .1125, .0203, .0027, .0006])
_native = wd._bandpass; atmosphere._bandpass = lambda b: (KP_W, KP_T) if b == 'TESS' else _native(b)
core._BANDS['TESS'] = (jnp.asarray(KP_W), jnp.asarray(KP_T * np.gradient(KP_W)))
cache = f'{CODE}da_kepler.npy'
if not os.path.exists(cache):
    np.save(cache, np.log([[atmosphere.integrate(w, m[t], 'TESS') for t in np.asarray(spec.GRID['DA_temp'])] for _, w, m in atmosphere.spectra('DA')]))
spec.GRID['DA_TESS'] = jnp.asarray(np.load(cache))

# ---------------------------------------------------------------- data, selected as in the paper
P0, T0, BKJD = 20.76663, 136.337, 2454833.
TREF = T0 + 34 * P0; kepler_orbit.TREF = orbit_model.TREF = DARK.TREF = TREF           # days since BKJD zero, TDB
EXPO = 0.02043359821692
SID = A.GAIA[A.MAIN]; ROLLING = 131072 | 262144                                        # rolling-band flags mark the chip, not the cadence
def photometry():
    ev = []
    for ts in A.QT: A.mast(A.MAIN, ts, 'lightcurves')
    for q, f in enumerate(sorted(glob.glob(f'{D}/kplr{A.MAIN:09d}-*_llc.fits')), 1):
        d = fits.open(f)[1].data; t, y, e = (np.asarray(d[c], float) for c in ('TIME', 'PDCSAP_FLUX', 'PDCSAP_FLUX_ERR')); g = np.isfinite(t) & np.isfinite(y) & np.isfinite(e) & (e > 0) & ((np.asarray(d['SAP_QUALITY'], int) & ~ROLLING) == 0)
        t, y, e = t[g], y[g] / np.median(y[g]) - 1, e[g] / np.median(y[g])
        for kind, ref in (('primary', T0), ('secondary', T0 + P0 / 2), ('secondary', T0 + P0 / 2 - 2), ('secondary', T0 + P0 / 2 + 2)):
            for n in range(int((t[0] - ref) // P0), int((t[-1] - ref) // P0) + 2):
                c = ref + n * P0; w = abs(t - c) < 1; x = t[w] - c; core_ = x[abs(x) < .14]
                if w.sum() < 30 or len(core_) < .6 * .28 / EXPO or np.diff(core_).max(initial=0) > max(.04, 2.5 * EXPO) or (x < -.25).sum() < 10 or (x > .25).sum() < 10: continue
                ev.append(dict(time=t[w], flux=y[w], error=e[w], exposure=np.full(w.sum(), EXPO), kind=kind, center=c, cycle=n, quarter=q, side=abs(ref - T0 - P0 / 2) > 1 and kind == 'secondary'))
    return sorted(ev, key=lambda r: r['center'])
def positions():
    tab = next(x for x in A.gaia('EPOCH_ASTROMETRY', A.GAIA.values(), 'EPOCH_ASTROMETRY').values() if int(x.source_id.iloc[0]) == SID); o = []
    for _, r in tab.iterrows():
        t, w, s, psi, cf = (A.arr(r[c]) for c in ('obs_time_tcb', 'centroid_pos_al', 'centroid_pos_error_al', 'scan_pos_angle', 'colour_factor_al')); used = [a.strip().lower() == 'true' for a in str(r.used_by_agis_al).strip('()[] ').split(',')]
        for j in range(1, 10):
            if used[j] and np.isfinite([w[j], s[j], psi[j]]).all() and s[j] > 0: o.append((int(r.transit_id), t[j] + r.obs_time_bary_corr, w[j], s[j], psi[j], r.parallax_factor_al, cf[j]))
    a = np.array([x[1:] for x in o]); ids, ix = np.unique([x[0] for x in o], return_inverse=True); tcb = Time(2455197.5, a[:, 0] / 86400e9, format='jd', scale='tcb')
    return dict(time=tcb.tdb.jd - BKJD, al=a[:, 1], error=a[:, 2], theta_deg=a[:, 3], parallax_factor=a[:, 4], colour_factor=a[:, 5], transit_index=ix, transit_ids=ids, years_from_ref=(tcb.jd - 2457936.875) / 365.25, nu_eff_sigma=float(tab.nu_eff_error.iloc[0]))
def spectra():
    f = f'{D}/visit_likelihoods.npz'
    if not os.path.exists(f):
        vis = pd.concat(A.gaia('EPOCH_PARAMETERS_RVS_SINGLE', A.GAIA.values(), 'EPOCH_PARAMETERS_RVS_SINGLE').values()).set_index('transit_id').obs_time_rv
        tm = [(x.wavelength[x.flux.notna()].to_numpy(), x.flux[x.flux.notna()].to_numpy()) for x in A.gaia('RVS', A.TEMPLATES, 'RVS_templates', 'Gaia DR3').values()]
        sp = [x for x in A.gaia('EPOCH_SPECTRUM_RVS', [SID], f'EPOCH_SPECTRUM_RVS_{A.MAIN}').values() if int(x.transit_id.iloc[0]) in vis.index]; t = np.array([vis[int(x.transit_id.iloc[0])] for x in sp]); i = np.argsort(t)
        np.savez(f, L=A.likes([sp[k] for k in i], tm), t=Time(2455197.5, t[i], format='jd', scale='tcb').tdb.jd - BKJD)
    return dict(np.load(f))
def star():
    q = f'{D}/ap_xp_{A.MAIN}.csv'
    A.fetch('https://gea.esac.esa.int/tap-server/tap/sync', q, A.urllib.parse.urlencode(dict(REQUEST='doQuery', LANG='ADQL', FORMAT='csv', QUERY=f'select * from gaiadr4.ap_xp where source_id={SID}')).encode())
    r = pd.read_csv(q).iloc[0]; return dict(mass=float(r.mass_flame), radius=float(r.radius_flame), teff=float(r.teff_gspphot))

# ---------------------------------------------------------------- parameters: (start, scale, low, high), uniform unless given a prior in log_prior
def specs(s, dark=False):
    S = dict(period=(P0, .0002, 20.75, 20.78), conj=(0., .003, -.07, .07), h=(.005, .03, -.1, .1), k=(-.005, .03, -.1, .1), cosi=(.03, .01, 1e-8, .08), node=(1.98, .15, -np.pi, np.pi), m1=(s['mass'], .15, .5, 3.), r1=(s['radius'], .15, .7, 3.5),
             t1=(s['teff'], 200., 4000., 8500.), m2=(1.2, .1, .400001, 1.299999), t2=(6000., 2000., 3000.01, 39999.9), parallax=(.7285, .012, .4, 1.1), gamma=(-28., 5., -80., 40.), q1=(.45, .2, .001, .999), q2=(.35, .2, .001, .999), third_light=(.015, .02, 0., .3),
             log_phot_jitter=(np.log(5e-5), 1., -16., -5.), log_red_amp=(np.log(2e-4), 1., -16., -4.), log_red_tau=(np.log(.2), 1., np.log(.01), np.log(2.)), log_astrom_white=(np.log(.03), 1., -16., 0.), log_astrom_transit=(np.log(.03), 1., -16., 0.))
    if dark: S['m2'] = (1.2, .15, .400001, 3.); S.pop('t2'); S.pop('t1')
    return S
def conjunction_longitude(h, k):                                      # mean longitude when the companion is nearest to us
    b = 1 / (1 + jnp.sqrt(1 - h * h - k * k)); A_, B_ = 1 - b * k * k, b * h * k; F = jnp.arctan2(B_, A_) + jnp.arccos(h / jnp.hypot(A_, B_)); return F - h * jnp.sin(F) + k * jnp.cos(F)
class Transform:                                                      # the authors' scaled-logit coordinates; lambda0 = conj + conjunction_longitude(h, k) has unit Jacobian, so its flat prior is kept
    def __init__(self, S):
        self.keys = list(S); v = np.array([S[k] for k in S], float); self.nominal = dict(zip(self.keys, v[:, 0])); self.low = jnp.array(v[:, 2]); self.width = jnp.array(v[:, 3] - v[:, 2])
        f = (v[:, 0] - v[:, 2]) / (v[:, 3] - v[:, 2]); self.center = jnp.array(np.log(f) - np.log1p(-f)); self.scale = jnp.array(v[:, 1] / ((v[:, 3] - v[:, 2]) * f * (1 - f)))
    def physical(self, z):
        l = self.center + self.scale * z; x = self.low + self.width * jax.nn.sigmoid(l)
        p = {k: x[i] for i, k in enumerate(self.keys)}; p['lambda0'] = p['conj'] + conjunction_longitude(p['h'], p['k'])
        return p, jnp.sum(jnp.log(self.width) + jnp.log(self.scale) + jax.nn.log_sigmoid(l) + jax.nn.log_sigmoid(-l))
    def unconstrained(self, p): f = (jnp.array([p[k] for k in self.keys]) - self.low) / self.width; return (jnp.log(f) - jnp.log1p(-f) - self.center) / self.scale

def cubic(x0, dx, y, x):                                              # Catmull-Rom on a regular grid; y may carry one row per series
    n = y.shape[-1]; u = jnp.clip((x - x0) / dx, 1., n - 2.001); i = jnp.floor(u).astype(int); f = u - i
    g = (lambda j: y[i + j]) if y.ndim == 1 else (lambda j: y[jnp.arange(len(y)), i + j]); a, b, c, d = g(-1), g(0), g(1), g(2)
    return b + .5 * f * (c - a + f * (2 * a - 5 * b + 4 * c - d + f * (3 * (b - c) + d - a)))

class Likelihood(LK.Likelihood):
    def __init__(self, data, transform, dark=False, use=('phot', 'spectra', 'astrometry'), tight=None):
        super().__init__({**data, 'phot': [e for e in data['phot'] if not (dark and e['side'])]}, 15, 40); data = self.data; self.tr, self.dark, self.use, self.tight = transform, dark, use, tight
        self.cycle = jnp.array([e['cycle'] for e in data['phot']]) - 34; self.sec = jnp.array([e['kind'] == 'secondary' for e in data['phot']]); self.L = jnp.array(data['spectra']['L']); self.tv = jnp.array(data['spectra']['t'])
        ix = data['ast']['transit_index']; self.t_index = jnp.array(ix); self.t_transit = jnp.array(np.bincount(ix, data['ast']['time']) / np.bincount(ix))
        self.grid = jnp.arange(-.30 - EXPO, .30 + EXPO, EXPO / 10), 10, jnp.array(np.r_[1, np.tile([4, 2], 5)[:-1], 1] / 30)   # phase nodes, nodes per exposure, Simpson weights
    def curve(self, t, p, exposure=EXPO, nodes=15): return DARK.primary_curve(t, p, exposure, nodes, 40) if self.dark else WD.light_curve(t, p, exposure, nodes, 40)
    def light(self, p):                                               # flux at every cadence: exposure means at phase nodes, then cubic interpolation
        P = p['period']; dt = self.phot['time'] - TREF - self.cycle[:, None] * P
        def event(grid, mid, dt):
            g, n, w = grid; c = jnp.convolve(self.curve(TREF + mid + g, p, 0., 1) - 1, w, mode='valid'); x0 = g[n // 2]; dx = EXPO / n
            return jnp.where((dt > x0 + dx) & (dt < x0 + dx * (len(c) - 3)), cubic(x0, dx, c, dt), 0.)
        return 1 + jnp.where(self.sec[:, None], 0. if self.dark else self.eclipse(p, dt - P / 2), event(self.grid, 0., dt))
    def eclipse(self, p, dt, n=4):                                    # the authors' uniform-disc eclipse; its sharp edges are averaged over each exposure analytically, so the likelihood stays smooth
        g = jnp.arange(-3.04 - EXPO, 3.04 + EXPO, EXPO / n); d = WD.derived(p); r1, r2 = kepler_orbit.positions(TREF + p['period'] / 2 + g, p, d); rel = r1 - r2
        z = jnp.sqrt(rel[:, 0]**2 + rel[:, 1]**2) / (p['r1'] * core.RSUN_AU); k = d['rwd_solar'] / p['r1']; u = jnp.clip((z - 1) / k, -1, 1); G = jnp.where(z < 1 - k, z, 1 - k * (1 - u)**2 / 4)   # G = integral of the covered fraction over z, linear ramp at the edge
        same = abs(jnp.diff(z)) < 1e-9; f = jnp.where(same, (1 - u[1:]) / 2, jnp.diff(G) / jnp.where(same, 1., jnp.diff(z))) * (rel[1:, 2] < 0); depth = d['f_tess'] / ((1 + d['f_tess']) * (1 + p['third_light']))
        c = -depth * jnp.convolve(f, jnp.ones(n) / n, mode='valid'); x0 = g[n // 2]; dx = EXPO / n; return jnp.where((dt > x0 + dx) & (dt < x0 + dx * (len(c) - 3)), cubic(x0, dx, c, dt), 0.)
    def phot_loglikes(self, p):
        a = self.phot; return jax.vmap(jax_fit._event_likelihood, in_axes=(0, 0, 0, 0, 0, 0, None))(a['time'], a['flux'], a['error'], self.centers, self.phot_mask, self.light(p), p)
    def astrometry_loglikes(self, p):                                 # orbit evaluated once per 45-s transit, projected on each CCD's scan angle
        def along(q):
            d = DARK.derived(q) if self.dark else WD.derived(q); r1, r2 = orbit_model.positions(self.t_transit, q, d); c = (r1 if self.dark else (1 - d['beta_g']) * r1 + d['beta_g'] * r2)[self.t_index]
            return c[:, 0] * jnp.cos(self.theta) + c[:, 1] * jnp.sin(self.theta)
        r = self.ast_y[:, None] - p['parallax'] * jnp.stack([self.pf + along({**p, 'cosi': s * p['cosi']}) for s in (1., -1.)], -1); M = jnp.concatenate([r[self.ast_indices], self.ast_design], -1)
        w, ld = LK.transit_whiten(self.ast_error, self.ast_mask, M, jnp.exp(p['log_astrom_white']), jnp.exp(p['log_astrom_transit'])); w = w.reshape((-1, M.shape[-1])); return LK.marginal_gaussian(w[:, :2], w[:, 2:], ld, self.ast_n)
    def components(self, p):
        al = self.astrometry_loglikes(p); ph = self.phot_loglikes(p)
        return dict(phot=jnp.sum(ph), phot_secondary=jnp.sum(jnp.where(self.sec, ph, 0.)), spectra=jnp.sum(cubic(-420., 4., self.L, orbit_model.radial_velocity(self.tv, p))), astrometry=logsumexp(al) - jnp.log(2.), negative_cosi=jax.nn.softmax(al)[1])
    def log_prior(self, p):
        m, s = self.primary_mean, self.primary_sigma
        if self.tight: m, s = jnp.array([self.tight[0], self.tight[2], m[2]]), jnp.array([self.tight[1], self.tight[3], s[2]])
        n = 2 if self.dark else 3; lp = -.5 * jnp.sum(((jnp.array([p[k] for k in ('m1', 'r1', 't1')[:n]]) - m[:n]) / s[:n])**2) - .5 * (p['third_light'] / .03)**2 - (0. if self.dark else jnp.log(p['t2']))
        for k, w in (('log_phot_jitter', .001), ('log_red_amp', .002), ('log_astrom_white', .1), ('log_astrom_transit', .1)): lp += p[k] - .5 * (jnp.exp(p[k]) / w)**2
        return lp
    def potential(self, z):
        p, j = self.tr.physical(z); c = self.components(p); return -(sum(c[k] for k in self.use) + self.log_prior(p) + j)

def load():
    s = star(); gs = dict(pmra=-12.148, pmdec=-.206, tentative_parallax_bias=-A.PLX_BIAS[A.MAIN])
    return dict(phot=photometry(), rv={'time': np.zeros(1), 'velocity': np.zeros(1), 'error': np.ones(1)}, ast=positions(), spectra=spectra(), star=s, catalogue=gs)

# ---------------------------------------------------------------- runs
SAME = dict(dark=True, use=('phot', 'spectra', 'astrometry'), tight=None)
TIGHT = (1.06, .06, 1.78, .07)                                        # star mass and radius from the authors' own MIST tool (star_age.py), with their recommended 5% and 4% widths
RUNS = dict(dark=SAME, dark_tight={**SAME, 'tight': TIGHT}, dark_no_positions={**SAME, 'use': ('phot', 'spectra'), 'tight': TIGHT}, dark_no_spectra={**SAME, 'use': ('phot', 'astrometry'), 'tight': TIGHT})
WHITE = dict(wd='dark', wd_tight='dark_tight')                        # white dwarf versions, by weighting
def make(name, data=None):
    o = {**RUNS[WHITE[name]], 'dark': False} if name in WHITE else RUNS[name]; data = data or load(); tr = Transform(specs(data['star'], o['dark'])); return Likelihood(data, tr, o['dark'], o['use'], o['tight'])
def sample(name, data, warm=1000, draws=2000, chunk=250):             # settings of the paper: NUTS, 4 chains, 1000 + 2000 steps, dense mass matrix, target acceptance 0.9
    from numpyro.infer import MCMC, NUTS
    from scipy.optimize import minimize
    out = f'{D}/draws/{name}.npz'; os.makedirs(f'{D}/draws', exist_ok=True)
    if os.path.exists(out): return print(name, 'already done', flush=True)
    L = make(name, data); vg = jax.jit(jax.value_and_grad(L.potential)); f = lambda x: (lambda r: (float(r[0]), np.asarray(r[1])))(vg(jnp.asarray(x))); t = time.time()
    z0 = minimize(f, np.zeros(len(L.tr.keys)), jac=True, method='L-BFGS-B', options=dict(maxiter=450, maxls=30)).x; H = np.array([(f(z0 + 1e-4 * e)[1] - f(z0 - 1e-4 * e)[1]) / 2e-4 for e in np.eye(len(z0))]); w, V = np.linalg.eigh((H + H.T) / 2)
    metric = jnp.asarray(V @ np.diag(1 / np.maximum(w, .1)) @ V.T); key, k = jax.random.split(jax.random.key(9632829)); print(name, 'start point', f(z0)[0], round(time.time() - t), 's', flush=True)   # start metric from the curvature, as the authors did; warm-up still adapts it
    m = MCMC(NUTS(potential_fn=L.potential, dense_mass=True, inverse_mass_matrix=metric, step_size=.2, target_accept_prob=.9, max_tree_depth=10), num_warmup=warm, num_samples=chunk, num_chains=4, chain_method='parallel', progress_bar=False); Z, E = [], []
    for i in range(draws // chunk):
        m.run(key, extra_fields=('diverging', 'num_steps', 'potential_energy'), **(dict(init_params=jnp.asarray(z0) + .1 * jax.random.normal(k, (4, len(z0)))) if i == 0 else {})); m.post_warmup_state = m.last_state; key = m.last_state.rng_key
        Z.append(np.asarray(m.get_samples(group_by_chain=True))); E.append({a: np.asarray(b) for a, b in m.get_extra_fields(group_by_chain=True).items()}); z = np.concatenate(Z, 1); p = np.asarray(jax.vmap(lambda q: L.tr.physical(q)[0]['m2'])(jnp.asarray(z.reshape(-1, z.shape[-1]))))
        print(name, z.shape[1], round(time.time() - t), 's; steps', E[-1]['num_steps'].mean().round(1), 'divergences', int(sum(e['diverging'].sum() for e in E)), 'M2', np.percentile(p, [16, 50, 84]).round(3), flush=True)
    p = {a: np.asarray(b).reshape(z.shape[:2]) for a, b in jax.vmap(lambda q: L.tr.physical(q)[0])(jnp.asarray(z.reshape(-1, z.shape[-1]))).items()}; g = jax.jit(lambda q: L.components(L.tr.physical(q)[0])); c = [[g(jnp.asarray(x)) for x in y[::10]] for y in z]
    np.savez_compressed(out, z=z, seconds=time.time() - t, **p, **{'nuts_' + a: np.concatenate([e[a] for e in E], 1) for a in E[0]}, **{'lnl_' + a: np.array([[float(r[a]) for r in y] for y in c]) for a in c[0][0]})

def white_dwarf(name, data, copies=12, keep=8000):                    # each dark-lens draw gets white dwarf temperatures drawn from their prior
    src = dict(np.load(f'{D}/draws/{WHITE[name]}.npz')); B, W = make(WHITE[name], data), make(name, data); rng = np.random.default_rng(1); q = {k: np.repeat(src[k].ravel(), copies) for k in B.tr.keys + ['lambda0']}; n = len(q['m2'])
    q['t2'] = np.exp(rng.uniform(np.log(3000.01), np.log(39999.9), n)); q['t1'] = np.clip(rng.normal(data['star']['teff'], 200, n), 4000, 8500); ok = (q['m2'] < 1.299999) & (q['m2'] > .400001); q = {k: v[ok] for k, v in q.items()}; side = jnp.array([e['side'] for e in W.data['phot']])
    def ratio(p):
        a = W.phot; flat = jax.vmap(jax_fit._event_likelihood, in_axes=(0, 0, 0, 0, 0, 0, None))(a['time'], a['flux'], a['error'], W.centers, W.phot_mask, jnp.ones_like(a['time']), p); w, b = W.components(p), B.components(p)   # the added windows count only through the eclipse
        return w['phot'] - jnp.sum(jnp.where(side, flat, 0.)) - b['phot'] + w['astrometry'] - b['astrometry']
    g = jax.pmap(lambda p: jax.lax.map(ratio, p)); m = len(q['m2']) // 4 * 4; r = np.asarray(g({k: jnp.asarray(v[:m].reshape(4, -1)) for k, v in q.items()})).ravel(); w = np.exp(r - r.max()); w /= w.sum(); i = rng.choice(m, keep, p=w)
    by_draw = np.bincount(np.repeat(np.arange(n // copies), copies)[ok][:m], w, minlength=n // copies); print(name, 'weighted draws', m, 'effective number', round(1 / (w**2).sum()), 'effective parents', round(1 / (by_draw**2).sum()), 'largest weight', w.max(), flush=True)
    np.savez_compressed(f'{D}/draws/{name}.npz', **{k: v[:m][i] for k, v in q.items()}, effective=1 / (w**2).sum(), effective_parents=1 / (by_draw**2).sum(), log_evidence_ratio=np.log(np.exp(r - r.max()).sum() / n) + r.max())

if __name__ == '__main__':
    d = load()
    for n in sys.argv[2:] or [*RUNS, *WHITE]: (white_dwarf if n in WHITE else sample)(n, d); jax.clear_caches()
