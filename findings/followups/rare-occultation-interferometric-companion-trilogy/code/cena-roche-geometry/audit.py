#!/usr/bin/env python3
"""Can a single circular, Roche-confined occulter explain the Cen A eclipses?

Run in a Skydex checkout with Python 3.10+, numpy, pandas and scipy.
Pass --plot to regenerate the diagram with matplotlib. No network access.

Public Gaia DR4 input (ESA / Gaia / DPAC):
  https://gea.esac.esa.int/data-server/data
  ID=6088716819028539008, RELEASE=Gaia DR4, FORMAT=csv,
  DATA_STRUCTURE=DATAMODEL_STANDARD, RETRIEVAL_TYPE=EPOCH_ASTROMETRY
  or EPOCH_PHOTOMETRY. Unpack the two CSVs as gaia-al.csv, gaia-phot.csv.
  For source.csv use ESA Gaia TAP, CSV format, query
    SELECT * FROM gaiadr4.gaia_source WHERE source_id = 6088716819028539008
See geometry.py for the other assumptions, data selection and RV derivation.
"""
import sys

import numpy as np
import pandas as pd
from scipy.optimize import brentq
from scipy.stats import norm
import geometry as geo

HERE = geo.HERE
P = geo.PERIOD
Z95 = norm.ppf(.95)


def vector(s):
    return np.fromstring(s[1:-1], sep=',', dtype=float)


def epochs():
    """Keep each AGIS-used along-scan CCD with its delivered uncertainty."""
    raw = pd.read_csv(HERE / 'gaia-al.csv')
    assert raw.source_id.eq(6088716819028539008).all()
    assert raw.agis_source_excess_noise.eq(0).all()
    rows = []
    for row in raw.itertuples():
        good = [f.strip() == 'true' for f in row.used_by_agis_al[1:-1].split(',')]
        angle = np.deg2rad(vector(row.scan_pos_angle))
        dt = ((vector(row.obs_time_tcb)+row.obs_time_bary_corr)
              / (86400.e9*365.25)-7.5)  # years from J2017.5 TCB
        y = vector(row.centroid_pos_al)
        sigma = vector(row.centroid_pos_error_al)
        colour = vector(row.colour_factor_al)
        for j in np.flatnonzero(good):
            rows.append((row.transit_id, angle[j], dt[j], y[j],
                         sigma[j], colour[j], row.parallax_factor_al))
    d = pd.DataFrame(rows, columns='visit angle t y sigma colour plx'.split())
    d['mjd'] = 57936.375 + 365.25*d.t
    assert np.isfinite(d.to_numpy()).all() and d.sigma.min() > 0
    print('Transits, raw / with AGIS CCDs', len(raw), d.visit.nunique(),
          'CCDs used', len(d))
    return d


def design(d, period=P, jitter=0., harmonics=False):
    """Whitened design columns and data with optional per-transit jitter."""
    t = d.t.to_numpy()
    psi = d.angle.to_numpy()
    s, c = np.sin(psi), np.cos(psi)
    phase = 2*np.pi*t*365.25/period
    u, v = np.sin(phase), np.cos(phase)
    # Local offsets, proper motions, colour, parallax, circular sky ellipse.
    A = np.c_[s, c, s*t, c*t, d.colour, d.plx, s*u, c*u, s*v, c*v]
    if harmonics:
        A = np.c_[np.sin(2*psi), np.cos(2*psi), np.sin(3*psi), np.cos(3*psi), A]
    X = np.c_[A, d.y] / d.sigma.to_numpy()[:, None]
    if jitter:
        # Add an independent scalar AL offset with rms jitter mas shared by
        # all CCDs of each transit. Whiten each covariance block separately.
        for idx in d.groupby('visit').indices.values():
            a = jitter / d.sigma.to_numpy()[idx]
            L = np.linalg.cholesky(np.eye(len(idx))+np.outer(a, a))
            X[idx] = np.linalg.solve(L, X[idx])
    return X[:, :-1], X[:, -1]


def solve(A, y):
    par = np.linalg.lstsq(A, y, rcond=None)[0]
    cov = np.linalg.inv(A.T@A)
    return np.sum((y-A@par)**2), par, cov


def margin(par, cov, axis, adverse=0.):
    """Lower bound to every directional z score for an orbit >= axis au.

    Let w be the flattened outer product of two unit vectors, one in orbital
    phase space, the other on the sky. Its norm is 1. For the true major axis
    direction w*, the true w* . M equals true parallax times the semimajor
    axis in au. The angular coefficient matrix M is in mas. The measured
    projection w* . M_hat is bounded above by the top singular value of M_hat.

    If a true circular orbit has a >= axis, then axis*parallax - w* . M has
    expectation <= 0 (allow adverse mas of positive parallax bias). Thus a
    positive observed contrast exceeding 1.645 standard errors rejects that
    hypothesis at one-sided 5% under the specified Gaussian noise model.
    Bound the variance from above uniformly in w by the largest eigenvalue
    and Cauchy-Schwarz. This avoids fitting a privileged orientation or
    conditioning on catalog parallax. Only positive margins are used.
    """
    matrix = par[..., -4:].reshape(par.shape[:-1]+(2, 2))
    major = np.linalg.svd(matrix, compute_uv=False)[..., 0]
    vmax = np.linalg.eigvalsh(cov[-4:, -4:])[-1]
    var = (axis**2*cov[-5, -5] + vmax
           + 2*axis*np.linalg.norm(cov[-5, -4:]))
    return (axis*(par[..., -5]-adverse)-major)/np.sqrt(var)


def upper(d, period=P, adverse=0., **opts):
    A, y = design(d, period, **opts)
    _, par, cov = solve(A, y)
    if (par[-5]-adverse) <= Z95*np.sqrt(cov[-5, -5]):
        return np.inf
    return brentq(lambda g: margin(par, cov, g, adverse)-Z95, 0., 1e5)


def injected(d, axis):
    """Positive control with the real cadence, errors and fitted nuisance."""
    A, y = design(d)
    _, base, _ = solve(A[:, :-4], y)
    # An edge-on orbit with arbitrary sky angle and phase.
    w = np.outer([.6, .8], [np.cos(.71), np.sin(.71)]).ravel()
    injected_par = np.r_[base, base[-1]*axis*w]
    test = A@injected_par
    _, p, cov = solve(A, test)
    assert np.max(np.abs(p-injected_par)) < 1e-10
    z = np.random.default_rng(2096).normal(size=(4096, len(d)))
    sims = injected_par + z@np.linalg.pinv(A).T
    rejects = np.count_nonzero(margin(sims, cov, axis) > Z95)
    print(f'Injected {axis:.3f} au orbit. Noise-free exact, '
          f'{rejects}/{len(sims)} false rejections with nominal Gaussian errors.')


def audit(d, pairs):
    source = pd.read_csv(HERE / 'source.csv').iloc[0]
    A, y = design(d)
    chi0, p0, C0 = solve(A[:, :-4], y)
    chi, p, C = solve(A, y)
    print('Archive vs reconstructed six-parameter model')
    print('Proper motion + parallax', [source.pmra, source.pmdec, source.parallax],
          p0[[2, 3, 5]])
    print('chi²', source.astrometric_chi2_al, chi0)
    assert len(d) == source.astrometric_n_good_obs_al
    assert abs(source.astrometric_chi2_al-chi0) < .01
    assert abs(source.parallax-p0[5]) < .001
    print('Circular fit chi²', chi, 'improvement', chi0-chi,
          'on four added coefficients')
    print('Fitted parallax and four circular coefficients (mas)', p[-5:])
    print('Formal errors (mas)', np.sqrt(np.diag(C))[-5:])
    print('Fitted major axis (mas)', np.linalg.svd(p[-4:].reshape(2, 2),
                                                    compute_uv=False)[0])
    bright = d[~d.mjd.between(57500, 58250)]
    print('Outside eclipse window', len(bright), 'CCDs', bright.visit.nunique(),
          'transits')
    for label, sample, opts in [
        ('nominal', d, {}),
        ('scan harmonics', d, dict(harmonics=True)),
        ('1 mas transit jitter', d, dict(jitter=1.)),
        ('outside window', bright, {}),
        ('outside + harmonics', bright, dict(harmonics=True)),
        ('combined stress', bright, dict(jitter=1., adverse=.1)),
        ('stronger stress', bright, dict(jitter=1.5, adverse=.1))]:
        limit = upper(sample, **opts)
        print(f'{label:20} conditional upper {limit:.4f} au at P={P:.3f} d')
    H, y = design(d, harmonics=True)
    score, ph, ch = solve(H, y)
    print('Free scan harmonics (2 and 3) plus orbit. Extra improvement',
          chi-score, 'parallax', ph[-5], '+/-', np.sqrt(ch[-5, -5]))
    loo = [upper(d[d.visit != ix]) for ix in d.visit.unique()]
    print('Drop each transit', min(loo), max(loo))
    periods = np.arange(geo.P_LOW, geo.P_HIGH+1.)
    nominal = [upper(d, p) for p in periods]
    stress = [upper(bright, p, jitter=1., adverse=.1) for p in periods]
    print('P grid 1940 to 1980 days, 1-day steps')
    print('Nominal range', min(nominal), max(nominal))
    print('Combined stress range', min(stress), max(stress))
    for label, t1, t2 in pairs:
        if label == 'VST':
            injected(d, geo.bounds(t2-t1)[1])
    return max(nominal), max(stress)


if __name__ == '__main__':
    pairs = geo.report()
    limits = audit(epochs(), pairs)
    if '--plot' in sys.argv:
        from figure import plot
        plot(pairs, limits)
