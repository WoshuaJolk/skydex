"""How much light of a galaxy behind a lens gets into a round fiber, and how likely the pair is a lens.

The recipe is that of Bolton and others 2004, Appendix B (formula B4). Angles in arcseconds,
line strengths in 1e-17 erg/s/cm2. Needs numpy, scipy and astropy.
"""
from pathlib import Path
import csv
import numpy as np
from scipy.stats import ncx2
from scipy.special import gamma, gammaincinv
from astropy.cosmology import Planck18
import astropy.constants as const
import astropy.units as u

DATA = Path(__file__).resolve().parent.parent / 'data'
STEP = 0.01
OFFSETS = np.arange(0, 3 + STEP / 2, STEP)   # b: distance of the far galaxy from the line of sight to the near one
RINGS = np.arange(STEP / 2, 8, STEP)         # places in the far galaxy's plane
SKY = np.arange(0, 14, 0.005)                # places on the sky


# ---------- the light ----------
def disk(half_light=0.35, n=1.0):
    """Brightness of the far galaxy (n = 1: exponential disk), total light = 1"""
    k = gammaincinv(2 * n, 0.5)
    norm = 2 * np.pi * n * half_light**2 * gamma(2 * n) / k**(2 * n)
    return lambda r: np.exp(-k * (r / half_light)**(1 / n)) / norm


def spread(half_light=0.35, offsets=OFFSETS):
    """Share of the far galaxy's light that lies in each ring around the line of sight, for each offset"""
    bright = disk(half_light)
    q = (np.arange(1200) + 0.5) / 1200
    angle, weight = np.pi * q**2, 4 * np.pi * q / 1200
    out = np.empty((len(offsets), len(RINGS)))
    for i, b in enumerate(offsets):
        r = np.sqrt((RINGS[:, None] - b)**2 + 4 * RINGS[:, None] * b * np.sin(angle / 2)**2)
        out[i] = RINGS * (bright(r) * weight).sum(1) * STEP
    return out


def fiber(blur=1.1, radius=0.75):
    """Share of a point's light that a round fiber catches, if the point sits at SKY. blur: full width at half height"""
    if blur <= 0:
        return (SKY <= radius).astype(float)
    s = blur / 2.354820
    return ncx2.cdf((radius / s)**2, 2, (SKY / s)**2)


def fiber_moffat(width, radius=0.75, beta=3.5):
    """The same for a blur with wide wings, as DESI's own pipeline assumes"""
    a = width / 2 / np.sqrt(2**(1 / beta) - 1)
    r = (np.arange(300) + 0.5) / 300 * radius
    angle = (np.arange(90) + 0.5) / 90 * np.pi
    th = np.arange(0, 14, 0.02)
    out = []
    for x in th:
        q = x * x + r[:, None]**2 - 2 * x * r[:, None] * np.cos(angle)
        out.append(((beta - 1) / np.pi / a**2 * (1 + q / a**2)**-beta * r[:, None]).sum() * radius / 300 * 2 * np.pi / 90)
    return np.interp(SKY, th, out)


def light(ring, catch, spr):
    """Share of the far galaxy's TOTAL light in the fiber, for each offset. ring: Einstein radius of a simple round lens"""
    a = (1 + ring / RINGS) * np.interp(RINGS + ring, SKY, catch)             # outer image
    inside = RINGS < ring
    a[inside] += (ring / RINGS[inside] - 1) * np.interp(ring - RINGS[inside], SKY, catch)   # inner image
    return spr @ a


# ---------- how many far galaxies are how bright ----------
def dl2(z):
    return 4 * np.pi * Planck18.luminosity_distance(z).to(u.cm).value**2 * 1e-17


def drake(z, shift=0.0, slope=0.0):
    """Drake and others 2013, Table 4, [O II], brightness as observed; straight lines between their five distances.
    Returns the line strength where the curve bends, and its slope. Their densities cancel in the chance."""
    zz = [0.35, 0.53, 1.19, 1.46, 1.64]
    bend = np.interp(z, zz, 10**(np.array([33.90, 34.13, 34.61, 34.76, 34.73]) + 7))
    return bend * 10**shift / dl2(z), np.interp(z, zz, [-1.06, -1.68, -0.99, -0.91, -0.91]) + slope


def comparat(z):
    """Comparat and others 2016, Schechter form"""
    return 10**41.1 * (1 + z)**2.33 / dl2(z), np.full(np.shape(z), -1.46)


def hogg(z):
    """Hogg and others 1998, with the numbers Bolton and others 2004 used"""
    return 3.4e42 / dl2(z), np.full(np.shape(z), -1.3)


def schechter(bend, slope):
    """Logarithm of the number of galaxies PER DEX (per factor of ten in brightness)"""
    return lambda s, i: (slope[i] + 1) * np.log(s / bend[i]) - s / bend[i]


def saunders(z):
    """Comparat and others 2016, the form with more very bright galaxies"""
    bend = 10**40.1 * (1 + z)**1.92 / dl2(z)
    return lambda s, i: (-1.12 + 1) * np.log(s / bend[i]) - (np.log10(1 + s / bend[i]) / np.sqrt(2) / 0.54)**2


# ---------- the chance ----------
def ring_size(speed, z_near, z_far, cosmology=Planck18):
    ratio = cosmology.angular_diameter_distance_z1z2(z_near, z_far) / cosmology.angular_diameter_distance(z_far)
    return (4 * np.pi * (speed * u.km / u.s / const.c)**2 * ratio * u.rad).to(u.arcsec).value


def chance(ring, f, strength, curve, i, extra=0, offsets=OFFSETS):
    """Chance that the far galaxy lies inside the Einstein radius.
    f: share of its total light in the fiber. The curve counts per dex, so the weight is b * curve(strength / f).
    extra = 1 divides by f once more, as formula 8 of the paper does."""
    if ring >= offsets[-1]:
        return 1.0
    f = np.maximum(f, 1e-290)
    w = np.log(np.maximum(offsets, 1e-300)) - extra * np.log(f) + curve(strength / f, i)
    w = np.exp(w - w.max())
    w[0] = 0
    total = np.concatenate([[0], np.cumsum((w[1:] + w[:-1]) / 2)])
    return np.interp(ring, offsets, total) / total[-1]


# ---------- the table ----------
def candidates():
    """data/candidates.csv as columns"""
    rows = list(csv.DictReader(open(DATA / 'candidates.csv')))
    num = lambda c: np.array([float(r[c]) if r[c] else np.nan for r in rows])
    out = {c: num(c) for c in ('z_near', 'z_far', 'speed_km_s', 'line_strength', 'ring_arcsec', 'chance_listed')}
    out['repeat'] = np.array([r['repeat'] == 'yes' for r in rows])
    return rows, out
