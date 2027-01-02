"""Flare of AT 2016aqe in ASAS-SN, energy radiated, and black-hole mass against the swallowing limit. Writes numbers.json.

Needs numpy and the Gaia passbands of the parent entry (findings/code/at-2016aqe-luminous-nuclear-flare/gaia_passbands.csv).
"""
import csv, json, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PASS = os.path.join(HERE, '../../../../code/at-2016aqe-luminous-nuclear-flare/gaia_passbands.csv')
H, C, K, SB = 6.62607e-27, 2.99792458e10, 1.380649e-16, 5.6704e-5
BINS = [(57391, 57420), (57420, 57437), (57437, 57455), (57455, 57470), (57470, 57485), (57485, 57500), (57500, 57520),
        (57520, 57545), (57545, 57575), (57575, 57600), (57600, 57650)]
out = {}

# 1. ASAS-SN V difference fluxes --------------------------------------------------------------------------------------
rows = list(csv.DictReader(open(os.path.join(HERE, 'asassn_v.csv'))))


def field(name):
    """Take each camera's own quiet level off, and scale its errors so that quiet epochs have unit scatter."""
    r = [x for x in rows if x['field'] == name]
    t, d, e = (np.array([float(x[k]) for x in r]) for k in ('mjd', 'flux_uJy', 'err_uJy'))
    cam = np.array([x['camera'] for x in r])
    quiet, keep = (t < 57360) | (t > 57900), np.zeros(len(t), bool)
    for c in np.unique(cam):
        k = cam == c
        q = k & quiet
        if q.sum() < 8:
            continue
        m = np.median(d[q])
        s = 1.4826 * np.median(abs((d[q] - m) / e[q]))
        w = abs(d[q] - m) < 4 * s * e[q]
        d[k] -= np.average(d[q][w], weights=e[q][w] ** -2)
        e[k] *= max(s, 1)
        keep |= k
    keep &= e < 3 * np.median(e[keep])
    return t[keep], d[keep], e[keep]


def mean(x, a, b):
    t, d, e = x
    m = (t >= a) & (t < b)
    if m.sum() < 4:
        return None
    k = abs(d[m] - np.median(d[m])) < 4 * e[m]
    w = e[m][k] ** -2
    return np.average(d[m][k], weights=w), w.sum() ** -.5, int(k.sum()), np.average(t[m][k], weights=w)


target, blanks = field('target'), [field(f'c{i}') for i in range(1, 9)]
z = np.array([v[0] / v[1] for x in blanks for v in [mean(x, *b) for b in BINS] if v])
quiet = [(a, a + 20) for a in list(range(57000, 57340, 20)) + list(range(57910, 58290, 20))]
zq = np.array([v[0] / v[1] for v in [mean(target, *b) for b in quiet] if v])
scale = max(1, z.std(), np.sqrt((zq ** 2).mean()))
out['asassn'] = dict(blank_fields=dict(bins=len(z), mean=z.mean(), sd=z.std(), lowest=z.min(), highest=z.max()),
                     target_quiet_bins=dict(bins=len(zq), rms=np.sqrt((zq ** 2).mean()), highest=zq.max()), errors_scaled_by=scale, flux_uJy=[])
for b in BINS + [(57437.6, 57482), (57482, 57528), (57437.6, 57528)]:
    v = mean(target, *b)
    out['asassn']['flux_uJy'].append(dict(mjd_from=b[0], mjd_to=b[1], mjd=v[3], n=v[2], flux=v[0], error=v[1] * scale))

# 2. Energy -----------------------------------------------------------------------------------------------------------
P = np.genfromtxt(PASS, delimiter=',', names=True)


def planck(T, nm):
    nu = C / (nm * 1e-7)
    return 2 * H * nu ** 3 / C ** 2 / np.expm1(H * nu / K / T)


def dust(nm, ebv=.049):
    """Cardelli, Clayton & Mathis (1989), R_V = 3.1."""
    x = 1000 / np.asarray(nm, float)
    y = x - 1.82
    a = 1 + .17699 * y - .50447 * y ** 2 - .02427 * y ** 3 + .72085 * y ** 4 + .01979 * y ** 5 - .7753 * y ** 6 + .32999 * y ** 7
    b = 1.41338 * y + 2.28305 * y ** 2 + 1.07233 * y ** 3 - 5.38434 * y ** 4 - .62251 * y ** 5 + 5.3026 * y ** 6 - 2.09002 * y ** 7
    a, b = np.where(x < 1.1, .574 * x ** 1.61, a), np.where(x < 1.1, -.527 * x ** 1.61, b)
    return 10 ** (-.4 * 3.1 * ebv * (a + b / 3.1))


def in_G(T):
    w = P['G'] / P['nm']
    return (planck(T, P['nm']) * dust(P['nm']) * w).sum() / w.sum()


def distance(z):
    x = np.linspace(0, z, 2001)
    return (1 + z) * C / 1e5 / 70 * np.trapezoid(1 / np.sqrt(.3 * (1 + x) ** 3 + .7), x) * 3.0857e24


lc = [r for r in csv.DictReader(open(os.path.join(HERE, 'lightcurve.csv'))) if r['survey'] == 'Gaia DR4' and r['band'] == 'G' and float(r['mjd']) > 57340]
t, f = np.array([float(r['mjd']) for r in lc]), np.array([max(float(r['flux_uJy']), 0) for r in lc])
before = t < 57440
# level in the gap: ASAS-SN means, over the ASAS-SN-scale flux expected at the last visit (208 uJy in V for 195.5 in G)
t2 = np.r_[t[before], 57462.4, 57504.6, t[~before]]
f2 = np.r_[f[before], f[before].max() * 251 / 208, f[before].max() * 180 / 208, f[~before]]
nm = np.linspace(330, 1000, 400)
out['energy_erg'] = {}
for z in (.34, .367, .42):
    r = {}
    for name, T in dict(low=(18000, 18000, 13000), middle=(28000, 28000, 19000), high=(36000, 36000, 25000)).items():
        Te = np.interp(t2, [57430, 57535, 57620], T) / (1 + z)
        L = np.array([4 * np.pi * distance(z) ** 2 * y * 1e-29 / in_G(x) * SB * x ** 4 / np.pi for y, x in zip(f2, Te)])
        r[name] = dict(temperature_K=T, peak_luminosity=L.max(), energy=np.trapezoid(L, t2 * 86400) / (1 + z))
    # only the light between 330 and 1000 nm as observed, with a straight line across the gap
    r['seen_330_1000nm_only'] = min(4 * np.pi * distance(z) ** 2 / (1 + z) * np.trapezoid(f * 1e-29, t * 86400) *
                                    -np.trapezoid(planck(T, nm) / in_G(T), C / (nm * 1e-7)) for T in (13000, 21000, 27000))
    out['energy_erg'][str(z)] = r

# 3. Black hole from the galaxy's light, against the largest that breaks up a Sun-like star outside its horizon --------
rng, n = np.random.default_rng(1), 400000
stars = 10 ** rng.uniform(np.log10(.8e11), np.log10(2.4e11), n)      # parent entry
REL = {'Kormendy & Ho 2013, bulges': (np.log10(.49e9) + 1.17 * np.log10(stars / 1e11), .3),
       'Greene et al. 2020, early types': (7.89 + 1.33 * np.log10(stars / 3e10), .65),
       'Greene et al. 2020, all types': (7.43 + 1.61 * np.log10(stars / 3e10), .81),
       'Reines & Volonteri 2015, active nuclei': (7.45 + 1.05 * np.log10(stars / 1e11), .55)}
LIMIT = {'spin 0': 9e7, 'spin 0.68': 10 ** 8.28, 'spin 1': 10 ** 8.86}   # Leloudas et al. 2016
out['black_hole'] = dict(limits_sun_like_star=LIMIT)
for name, (mu, s) in REL.items():
    M = 10 ** (mu + rng.normal(0, s, n))
    r = dict(zip(('p16', 'median', 'p84'), np.percentile(M, [16, 50, 84])), chance_below_limit={k: (M < v).mean() for k, v in LIMIT.items()})
    # a flare is only seen from a hole under the limit; weight M^-0.3 for the rate of disruptions (Stone & Metzger 2016 find -0.22 to -0.40)
    r['if_a_flare_is_seen'] = {}
    for k, v in LIMIT.items():
        m = np.sort(M[M < v])
        c = np.cumsum(m ** -.3)
        r['if_a_flare_is_seen'][k] = dict(zip(('p16', 'median', 'p84'), np.interp([.16, .5, .84], c / c[-1], m)))
    out['black_hole'][name] = r
# relation of the disruption hosts themselves, masses from MOSFiT: log M = 3.82 + 0.28 log(bulge), Ramsden et al. 2022
out['black_hole']['Ramsden et al. 2022, disruption hosts'] = [10 ** (3.82 + .28 * np.log10(x)) for x in (.8e11, 2.4e11)]


def tidy(x):
    if isinstance(x, dict):
        return {k: tidy(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [tidy(v) for v in x]
    return x if isinstance(x, (str, int)) else float(f'{float(x):.7g}' if 5e4 < float(x) < 6e4 else f'{float(x):.4g}')


json.dump(tidy(out), open(os.path.join(HERE, 'numbers.json'), 'w'), indent=1)
print(json.dumps(tidy(out), indent=1))
