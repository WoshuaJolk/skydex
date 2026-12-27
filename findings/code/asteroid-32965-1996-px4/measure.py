"""Asteroid (32965) 1996 PX4: is it equally bright each time it is seen from the same direction?
Run: uv run --with numpy,pandas python measure.py       (a few seconds; writes same_view.csv, seasons.csv, star_test.csv and numbers.json)

brightness.csv holds one line per survey, band and night (Gaia: per passage; our own ZTF photometry: per exposure).
H = magnitude moved to 1 au from Sun and Earth, minus a phase curve (H,G system, G = 0.07, the value step 3 finds for this asteroid).
Every survey is compared with itself only, so zero points between surveys do not matter."""
import json
import numpy as np
import pandas as pd

def curve(phase, G=0.07):
    t = np.tan(np.radians(np.abs(phase)) / 2)
    return -2.5 * np.log10((1 - G) * np.exp(-3.33 * t**.63) + G * np.exp(-1.87 * t**1.22))

b = pd.read_csv('brightness.csv')
b['one_au'] = b.mag - 5 * np.log10(b.sun_au * b.earth_au)
b['H'] = b.one_au - curve(b.phase_deg)
N = {}

# 1. the same view, one or more orbits (4.0 years each) apart, in three directions
S = {'2015': (2014.95, 2015.7), '2019': (2018.95, 2019.7), '2023': (2022.95, 2023.7),                                      # A: spring, ecliptic longitude about 212
     '2012': (2012.4, 2012.95), '2016': (2016.4, 2016.95), '2020': (2020.4, 2020.95), '2024': (2024.4, 2024.95),           # B: about 331
     '2013-14': (2013.7, 2014.25), '2017-18': (2017.6, 2018.25), '2021-22': (2021.6, 2022.25), '2025-26': (2025.6, 2026.25)}  # C: about 80
PAIRS = {'A': (('2015', '2019'), ('2023', '2019'), ('2015', '2023')), 'B': (('2020', '2024'), ('2016', '2020'), ('2012', '2020'), ('2016', '2024')),
         'C': (('2017-18', '2021-22'), ('2021-22', '2025-26'), ('2017-18', '2025-26'))}
def same_view(q, y1, y2, tol=4., view=3.):
    """mean of (y2 minus y1): every y2 point against the y1 points seen from the same direction (within 3 degrees) and within 4 degrees of phase.
    Statistical error only: the larger of the one from the single errors and the one from the scatter, divided by the root of the number of nights."""
    A, B = [q[(q.year > S[y][0]) & (q.year < S[y][1])] for y in (y1, y2)]
    d, e, ang, late, early = [], [], [], set(), set()
    for r in B.itertuples():
        off = np.hypot((A.view_lon - r.view_lon) * np.cos(np.radians(r.view_lat)), A.view_lat - r.view_lat)
        k = A[(np.abs(A.phase_deg - r.phase_deg) < tol) & (off < view)]
        if len(k):
            w = 1 / k.mag_err**2
            d.append(r.H - (k.H * w).sum() / w.sum()); e.append(np.hypot(r.mag_err, w.sum()**-.5))
            ang += list(np.hypot((k.view_lon - r.view_lon) * np.cos(np.radians(r.view_lat)), k.view_lat - r.view_lat)); late.add(round(r.jd_utc)); early |= set(k.jd_utc.round())
    if len(d) < 2: return None
    d, w = np.array(d), 1 / np.array(e)**2
    m = (d * w).sum() / w.sum(); sc = np.sqrt(((d - m)**2).sum() / (len(d) - 1))
    return m, max(w.sum()**-.5, sc / np.sqrt(len(late))), len(d), len(late), len(early), sc, np.median(ang), np.max(ang)
R = []
for v, pairs in PAIRS.items():
    for y1, y2 in pairs:
        for s, q in b.groupby('survey'):
            r = same_view(q, y1, y2)
            if r: R.append((v, s, f'{y2} minus {y1}') + tuple(int(x) if i in (2, 3, 4) else round(float(x), 3) for i, x in enumerate(r)))
R = pd.DataFrame(R, columns='direction survey compared mag error points nights nights_in_the_earlier_season scatter median_view_difference_deg largest_view_difference_deg'.split())
R.to_csv('same_view.csv', index=False); print(R.to_string(index=False))
for c in ('2019 minus 2015', '2019 minus 2023', '2023 minus 2015', '2024 minus 2020'):
    v = R[(R.compared == c)]; N[c + ', smallest and largest value'] = [float(v.mag.max()), float(v.mag.min())]

# 2. DECam, same camera and nearly the same phase, 15 April 2015 and 15 April 2023
d = pd.read_csv('decam.csv'); d['H'] = d.mag_at_1au - curve(d.phase_deg); d['y'] = np.where(d.jd_utc < 2458000, 2015, 2023)
for f, q in d.groupby('filter'):
    q = q.set_index('y'); N[f'DECam {f}, 2023 minus 2015'] = round(float(q.H[2023] - q.H[2015]), 3)
    N[f'DECam {f}, error of that'] = round(float(np.sqrt((q.mag_err**2 + q.comparison_scatter**2 / q.comparison_stars + .01**2).sum())), 3)   # noise, zero point, and 0.01 mag a night assumed for flat field and colour

# 3. how flat is it inside a season? ZTF alerts alone, one phase curve for all seasons, one level per season and filter
z = b[b.survey.isin(['ZTF r (alerts)', 'ZTF g (alerts)'])].copy(); T = []
seasons = {'2020': (2020.4, 2020.95), '2021-22': (2021.6, 2022.25), '2023': (2023.1, 2023.55), '2024': (2024.4, 2024.85), '2025-26': (2025.65, 2026.25)}
z['season'] = ''
for k, (p, q) in seasons.items(): z.loc[z.year.between(p, q), 'season'] = k
z = z[(z.season != '') & (z.phase_deg.abs() > 2.5)]
def levels(G):
    h = z.one_au - curve(z.phase_deg, G); w = 1 / z.mag_err**2; r = h.copy()
    for _, i in z.groupby(['season', 'survey']).groups.items(): r[i] = h[i] - (h[i] * w[i]).sum() / w[i].sum()
    return r
grid = np.arange(-.05, .4, .01); chi = [((levels(G) / z.mag_err)**2).clip(upper=9).sum() for G in grid]; G = float(grid[int(np.argmin(chi))]); N['phase curve, G fitted to ZTF'] = round(G, 2)
z['rest'] = levels(G); z['bin'] = (z.jd_utc // 20).astype(int)
for k, q in z.groupby('season'):
    w = 1 / q.mag_err**2; g = q.assign(w=w, wr=w * q.rest).groupby('bin').agg(w=('w', 'sum'), wr=('wr', 'sum'), n=('w', 'size'), jd=('jd_utc', 'mean')); g = g[g.n >= 3]; m = g.wr / g.w
    T.append((k, len(q), len(g), round(g.jd.max() - g.jd.min()), round(float(np.sqrt((m**2).mean())), 3), round(float(np.sqrt((1 / g.w).mean())), 3), round(float(m.max() - m.min()), 3), round(float(q.rest.std()), 3)))
T = pd.DataFrame(T, columns='season points twenty_day_means days_between_first_and_last_mean scatter_of_means expected_from_errors range_of_means scatter_of_points'.split()); T.to_csv('seasons.csv', index=False); print(T.to_string(index=False))

# 4. the published turn of 129.2897 hours: size of any brightness wave at that period or half of it, inside the ZTF seasons
t = z.jd_utc.values - z.earth_au.values * .0057755; w = 1 / z.mag_err.values
def wave(P):
    x = 2 * np.pi * t * 24 / P; c = np.linalg.lstsq(np.c_[np.cos(x), np.sin(x)] * w[:, None], z.rest.values * w, rcond=None)[0]; return 2 * np.hypot(*c)
rng = np.random.default_rng(1)
for P, k in ((129.2897, 'full turn'), (129.2897 / 2, 'half turn')):
    N[f'ZTF wave at 129.29 h, {k}, bottom to top (mag)'] = round(float(wave(P)), 3)
other = [wave(P) for P in rng.uniform(20, 300, 400)]; N['same at 400 random periods, median and 95%'] = [round(float(v), 3) for v in np.percentile(other, [50, 95])]

# what the published solution predicts: ellipsoid with axes 1, 0.165, 0.146 turning about its shortest axis, pole at ecliptic longitude 69.2, latitude -45.2 (gaiadr4.sso_source); swing of its visible area, bottom to top, in magnitudes (straight-on light)
v = lambda lo, la: np.array([np.cos(np.radians(la)) * np.cos(np.radians(lo)), np.cos(np.radians(la)) * np.sin(np.radians(lo)), np.sin(np.radians(la))])
for k, q in z.groupby('season'):
    c = float(v(q.view_lon.median(), q.view_lat.median()) @ v(69.23, -45.19))**2; N[f'swing the published shape would give in {k} (mag)'] = round(1.25 * np.log10(((1 - c) / .1652**2 + c / .1456**2) / ((1 - c) + c / .1456**2)), 2)

# 5. width of the trail in the sharp image of 23 May 2019 (profile across the motion, asteroid and stars trailed the same way)
p = pd.read_csv('trail_profile.csv'); x = p.across_arcsec.values
def width(y):
    y = y / y.max(); i = int(np.argmax(y)); l = np.interp(.5, y[i - 12:i + 1], x[i - 12:i + 1]); r = np.interp(-.5, -y[i:i + 13], x[i:i + 13]); return r - l
W = width(p.asteroid.values), width(p.trailed_stars.values); N['trail width, asteroid and stars (arcsec)'] = [round(float(v), 3) for v in W]
N['share of the light beyond 0.75 arcsec from the trail, asteroid and stars'] = [round(float(y[np.abs(x) > .75].sum() / y.sum()), 3) for y in (p.asteroid.values, p.trailed_stars.values)]
step = x[1] - x[0]; extra = 1 - 10**(-.4 * .47); N['share of the light that is extra in 2019, for 0.47 mag'] = round(extra, 2)
for h in np.arange(.02, 1.5, .01):   # round Gaussian halo with the extra light, added to a point
    g = np.exp(-.5 * (np.arange(-60, 61) * step / h)**2); g /= g.sum(); y = (1 - extra) * p.trailed_stars.values + extra * np.convolve(p.trailed_stars.values, g, 'same')
    if width(y) > W[0] + .02: break
N['halo with the extra light would show if its sigma were above (arcsec)'] = round(float(h), 2); N['the same in km (1.53 au)'] = int(round(h * 1.532 * 725.27, -1))

# 6. did the stations drift? the comparison of step 1 on other asteroids (station_controls.csv), and Gaia at the two dates of this asteroid (gaia_controls.csv)
k = pd.read_csv('station_controls.csv'); k = k[k.asteroid != 32965]; k = k.groupby(['compared', 'station_band']).change_mag.agg(['size', 'median', 'min', 'max']).round(3); print(k.to_string())
g = pd.read_csv('gaia_controls.csv').later_minus_earlier_mag; N['Gaia controls: pairs, median change, robust scatter (mag)'] = [len(g), round(float(g.median()), 3), round(float(1.4826 * (g - g.median()).abs().median()), 3)]
# 7. was a star in the way? every exposure of the seasons above against the Pan-STARRS star catalogue (stars_nearby.csv), then step 1 once more without the exposures where stars add over 5% of light
x = pd.read_csv('stars_nearby.csv'); x['year'] = 2000 + (x.jd_utc - 2451544.5) / 365.25; x['H'] = x.mag - 5 * np.log10(x.sun_au * x.earth_au) - curve(x.phase_deg)
x['night'] = x.station.astype(str) + '_' + np.where(x.survey == 'Gaia G', x.jd_utc.round(3), np.floor(x.jd_utc + x.station.astype(str).map({'703': -.29, 'G96': -.29, 'I41': -.33, 'T05': -.42, 'T08': -.42, 'F51': -.42, 'F52': -.42, 'M22': .04, 'W68': -.21, 'W84': -.21, 'D29': .33}).fillna(0))).astype(str)
def nights_apart(q, y1, y2):
    """plain mean of (y2 minus y1) over nights, same matching as step 1"""
    A, B = [q[(q.year > S[y][0]) & (q.year < S[y][1])].groupby('night')[['H', 'view_lon', 'view_lat', 'phase_deg']].median() for y in (y1, y2)]; d = []
    for r in B.itertuples():
        k = A[(np.hypot((A.view_lon - r.view_lon) * np.cos(np.radians(r.view_lat)), A.view_lat - r.view_lat) < 3) & (np.abs(A.phase_deg - r.phase_deg) < 4)]
        if len(k): d.append(r.H - k.H.mean())
    return (len(d), round(float(np.mean(d)), 3)) if len(d) > 1 else None
C = []
for y1, y2 in PAIRS['A'] + PAIRS['B'][:1]:
    for s, q in x.groupby('survey'):
        a, c = nights_apart(q, y1, y2), nights_apart(q[q.star_light_share < .05], y1, y2)
        if a: u = q[((q.year > S[y1][0]) & (q.year < S[y1][1])) | ((q.year > S[y2][0]) & (q.year < S[y2][1]))]; C.append((f'{y2} minus {y1}', s, len(u), int((u.star_light_share >= .05).sum()), *a, *(c or (0, np.nan))))
C = pd.DataFrame(C, columns='compared survey exposures with_star_light_over_5_percent nights change_all nights_left change_without_them'.split()); C.to_csv('star_test.csv', index=False); print(C.to_string(index=False))

# 8. how much can a slightly different direction do? spinning ellipsoid, straight-on light, average over one turn, 20,000 random axes
ax = np.random.default_rng(3).normal(size=(20000, 3)); ax /= np.linalg.norm(ax, axis=1)[:, None]; f = np.linspace(0, np.pi, 60, endpoint=False)[:, None]
def average(view, b_a, c_a): z = ax @ view; s = np.sqrt(1 - z**2); return -2.5 * np.log10(np.sqrt((s * np.cos(f))**2 + (s * np.sin(f) / b_a)**2 + (z / c_a)**2).mean(0))
t = np.radians(3); N['largest change of the average brightness for 3 degrees of direction, axes 1:0.8:0.6, 1:0.5:0.25 (mag)'] = [round(float(np.abs(average(np.array([np.cos(t), np.sin(t), 0]), *k) - average(np.array([1., 0, 0]), *k)).max()), 3) for k in ((.8, .6), (.5, .25))]

json.dump(N, open('numbers.json', 'w'), indent=1); print(json.dumps(N, indent=1))
