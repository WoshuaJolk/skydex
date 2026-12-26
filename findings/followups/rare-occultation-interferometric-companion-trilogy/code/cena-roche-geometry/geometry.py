"""A conservative geometric and radial-velocity test of the eclipsing screen.

Units are solar masses, au, days and km/s. Binary is Newtonian and circular,
q = companion mass / mass of observed dwarf, separation a. Assume one eclipse
per orbit. All constraints are conditional on the selected endpoints both
being dimmed by material inside the same critical lobe. The material need
not fill the lobe and the eclipse need not be continuous between endpoints.
"""
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import brentq, minimize_scalar

HERE = Path(__file__).resolve().parent
PARENT = HERE.parents[3] / 'code' / HERE.parents[1].name
PERIOD = float(pd.read_csv(PARENT / 'cena_fits.csv').P_d.iloc[0])
P_LOW, P_HIGH = 1940., 1980.
M = .2        # minimum mass of the visible star, assumed
R = .004651   # maximum radius of the visible star, ~1 solar radius
BETA = .05    # maximum constant secondary G light fraction in Gaia fit
AU_YR = 4.74047  # km/s
PAD = 5.      # finite-star allowance, verified below
MJD0 = date(1858, 11, 17)
PI = np.pi


def lobe_angle(q, outline=False):
    """Half angle at the primary of the critical lobe around the secondary.

    Solve the planar limiting equipotential with x1=0, x2=1. A vertical
    projection preserves the centrifugal term and increases 1/r1 and q/r2,
    so the edge-on projected silhouette gives an upper bound at all i.
    Compare Chanan, Middleditch & Nelson (1976), ApJ 208, 512, Table 1.
    """
    b = q / (1+q)

    def potential(x, y):
        return 1/np.hypot(x, y) + q/np.hypot(1-x, y) + .5*(1+q)*((x-b)**2+y*y)

    x1 = brentq(lambda x: -1/x**2 + q/(1-x)**2 + (1+q)*(x-b),
                1e-10, 1-1e-10)
    level = potential(x1, 0.)
    limit = 1-x1
    # The secondary lobe fits in the sphere of radius 1-x1. On this sphere
    # potential is largest in the plane. There it is convex in cos(t), and
    # the value towards the primary exceeds that away by 2r^3/(1-r^2).
    def boundary(t):
        c, s = np.cos(t), np.sin(t)
        def f(r):
            return potential(1+r*c, r*s)-level
        rho = brentq(f, 1e-12, limit)
        return 1+rho*c, rho*s

    if outline:
        return np.array([boundary(t) for t in np.linspace(0, PI, 240, endpoint=False)]
                        + [(x1, 0.)])

    def direction(t):
        x, y = boundary(t)
        return np.arctan2(y, x)

    result = minimize_scalar(lambda t: -direction(t), bounds=(0, PI),
                             method='bounded', options={'xatol': 1e-10})
    assert result.success
    return -result.fun


def invert(duration, period):
    # The angular extent increases with q. In the orbital plane, apart from
    # a constant, U = F(r1)+q*F(r2), F(r) = 1/r+r^2/2. L1 is stationary,
    # so d(U-U_L1)/dq = F(r2)-F(1-x1) >= 0 throughout the old lobe, where
    # r2 <= 1-x1 < 1. The enclosing sphere grows as q rises (x1 falls).
    # Thus every old point stays on or inside the new secondary lobe.
    return brentq(lambda q: lobe_angle(q)*period/PI - duration, .0001, 100.)


def a_min(q):
    return (M*(1+q)*(P_LOW/365.25)**2)**(1/3)


# Let x be the fractional distance from the primary to L1. Stationarity
# implies x^3(1+q) = x^3 + (1-x^3)(1-x)^2/(3-3x+x^2).
# At x>=1/2 the first term alone is >=1/8. For x<1/2 the second term is
# >=(7/8)(1/4)/3. Every lobe point has projected distance from the primary
# in the orbital plane >= x*a, so even the azimuth of a ray from the stellar
# limb differs by at most arcsin(R/(x*a)). This pads both ends in total by
# <= P_high/pi * arcsin(R/(x*a)) days.
MIN_TO_L1 = a_min(0.)*(7/96)**(1/3)


def rv_bound(q, t1, t2):
    """Minimum primary blueshift between any January 2027 and June 2028 pair.

    Orbital phase f is zero at inferior conjunction of the secondary.
    Let s = sin(i), h = q/(1+q), n = orbital angular frequency and x denote
    fractional L1 distance. If the lobe intersects a stellar ray, the line
    of sight to its centre must obey s*cos(f) >= sqrt(u*(2-u)), where
    u=x-R/a. This follows from the enclosing sphere of radius (1-x)*a
    expanded by R. For q>=1, x<=1/2 and 2-u>=1.5. At *both* dim epochs,
    n*h*a*s*cos(f) >= k below (the dimensions are velocity).
    """
    assert q >= 1
    k = (AU_YR*2*PI*365.25/P_HIGH * q/(1+q) *
         np.sqrt(1.5*a_min(q)*(MIN_TO_L1-R)))
    # f0 is the phase halfway between t1,t2. Write d=pi*(t2-t1)/P.
    # Throughout [-d,d], cos(f0+z)/cos(z) = cos(f0)-sin(f0)*tan(z)
    # is monotone. Its minimum is at an endpoint, where the lower bound
    # is k/cos(d) after multiplying by n*h*a*s. Hence at the midpoint of
    # any future observing pair displaced by z from f0 (modulo 2pi), the
    # velocity factor is >= k*cos(z)/cos(d), provided |z|<=d.
    j0, j1, j2, j3 = [(day-MJD0).days for day in
                      (date(2027, 1, 1), date(2027, 2, 1),
                       date(2028, 6, 1), date(2028, 7, 1))]
    centre = .5*(t1+t2)
    cycles = round((.25*(j0+j1+j2+j3)-centre)/PERIOD)
    offset = max(abs(.5*(j0+j2)-centre-cycles*P_HIGH),
                 abs(.5*(j1+j3)-centre-cycles*P_LOW))
    z_max = 2*PI*offset/P_LOW
    d_min = PI*(t2-t1)/P_HIGH
    assert z_max < d_min and (j3-j0) < P_LOW/2
    # Subtract the two primary radial velocities. Positive = receding.
    # RV(January) - RV(June) = 2*n*h*a*s*cos(f0+z)*sin(pi*delta_t/P).
    return 2*k*np.cos(z_max)/np.cos(d_min)*np.sin(PI*(j2-j1)/P_HIGH)


def bounds(duration):
    q = invert(duration-PAD, P_HIGH)
    return q, (q/(1+q)-BETA)*a_min(q)


def endpoints():
    """Parent eclipse photometry and original Gaia G photometry."""
    data = pd.read_csv(PARENT / 'cena_photometry.csv').query('flag == "ok"')
    vst = data.query('band == "i" and src == "VST"')
    base = vst[(vst.mjd.between(58200, 59300)) | (vst.mjd > 60500)]
    print('VST i baseline after event 4 or 5', len(base),
          'median', base.F.median(), 'sd', base.F.std())
    for label, src, day in [('first', 'VST', 57590), ('SM', 'SkyMapper', 57898),
                            ('VST', 'VST', 57952)]:
        points = data[(data.src == src) & (data.band == 'i') &
                      (np.floor(data.mjd) == day)]
        assert len(points) == 1
        point = points.iloc[0]
        print(label, 'i', point.mjd, 'F', point.F, '+/-', point.e)
        if label == 'first':
            t1 = point.mjd
        else:
            yield label, t1, point.mjd
    repeat = vst[np.floor(vst.mjd).isin([59650, 59978])].sort_values('mjd')
    assert len(repeat) == 2
    print('VST repeat i', repeat[['mjd', 'F', 'e']].to_numpy())
    yield 'VST5', *repeat.mjd
    g = pd.read_csv(HERE / 'gaia-phot.csv')
    g['mjd'] = g.g_obs_time + 55197.  # JD 2455197.5 TCB
    base = g[~g.mjd.between(57500, 58250)].g_flux
    print('Gaia G reference N', len(base), 'median flux', base.median(),
          'sd/median', base.std()/base.median())
    for row in g[g.mjd.between(57980, 58010)].itertuples():
        print('Gaia G', row.mjd, 'F', row.g_flux/base.median(),
              '+/-', row.g_flux_error/base.median())
        yield f'G{int(row.mjd)}', t1, row.mjd


def report():
    # Compare three entries of Table 1 at i=90 degrees.
    for angle, published in [(20, .6980), (30, 3.644), (35, 7.737)]:
        assert abs(invert(angle, 180.)/published-1) < 1.1e-4
    pad = P_HIGH/PI*np.arcsin(R/MIN_TO_L1)
    assert pad < PAD
    print('Minimum L1 distance (au)', MIN_TO_L1, 'finite-source pad (d)', pad)
    for q in (.1, 1.):
        print('q', q, 'maximum point-source duration (d)', PERIOD*lobe_angle(q)/PI)
    pairs = list(endpoints())
    for label, t1, t2 in pairs:
        q, amin = bounds(t2-t1)
        print(f'{label:7} span {t2-t1:.3f} d, q >= {q:.4f}, '
              f'photocentre >= {amin:.4f} au, '
              f'RV(Jan 2027) - RV(Jun 2028) >= {rv_bound(q,t1,t2):.3f} km/s')
    return pairs
