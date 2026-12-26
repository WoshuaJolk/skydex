"""Fits both orbits and asks when the two asteroids could have been at the same place. Rebuilds separations.csv, distance.csv, dates.csv and fit_numbers.json.

usage: uv run --with numpy,scipy,astropy,rebound==4.6.0,assist==1.2.3,naif-de440,jpl-small-bodies-de441-n16,mpc-obscodes python fit_and_dates.py
(the planet and asteroid tables come with those packages, about 800 MB; run time 20 minutes to an hour)
Forces: Sun, planets, Moon, 16 large asteroids and relativity (ASSIST). Left out: the push of sunlight (a few hundredths of an arcsecond in 30 years for a body of about 1 km), and the gravity of the
two asteroids on each other (so the speeds in dates.csv are those left after the two had escaped from each other).
"""
import csv, json
import numpy as np, rebound, assist, naif_de440, jpl_small_bodies_de441_n16 as sb, mpc_obscodes
from astropy.time import Time
from astropy.coordinates import EarthLocation
from astropy.utils import iers
import astropy.units as u
iers.conf.auto_download = False; iers.conf.iers_degraded_accuracy = 'warn'
EPH = assist.Ephem(naif_de440.de440, sb.de441_n16); JR = EPH.jd_ref; SITES = json.load(open(mpc_obscodes.mpc_obscodes))
C, AU, MS = 173.1446326846693, 149597870.7, 149597870.7e3/86400          # speed of light in au/day, km per au, m/s per au/day
SCALE = np.array([1e-6]*3 + [1e-8]*3); EPS = np.radians(84381.448/3600)

def body(name, t): p = EPH.get_particle(name, t); return np.array([p.x, p.y, p.z, p.vx, p.vy, p.vz])
def turn(v, s): return np.array([v[0], v[1]*np.cos(EPS) - s*v[2]*np.sin(EPS), s*v[1]*np.sin(EPS) + v[2]*np.cos(EPS)])   # s=1 ecliptic to equator, -1 back
def run(s0, t0, ts):
    ts = np.atleast_1d(np.asarray(ts, float)); out = np.zeros((len(ts), 6))
    for sgn in (1, -1):
        idx = np.where(ts >= t0)[0] if sgn == 1 else np.where(ts < t0)[0]
        if not len(idx): continue
        sim = rebound.Simulation(); sim.t = t0; sim.add(**dict(zip(('x', 'y', 'z', 'vx', 'vy', 'vz'), map(float, s0)))); ex = assist.Extras(sim, EPH); ex.gr_eih_sources = 1
        for i in idx[np.argsort(sgn*ts[idx])]: ex.integrate_or_interpolate(ts[i]); p = sim.particles[0]; out[i] = [p.x, p.y, p.z, p.vx, p.vy, p.vz]
        ex.detach(sim)
    return out
def observer(code, jd):
    t = Time(jd, format='jd', scale='utc'); tdb = t.tdb.jd - JR; o = SITES[code]; l = np.radians(o['Longitude']); a = 6378.137
    g = EarthLocation.from_geocentric(o['cos']*a*np.cos(l)*u.km, o['cos']*a*np.sin(l)*u.km, o['sin']*a*u.km).get_gcrs_posvel(t)[0].xyz.to(u.au).value.T
    return np.array([body('Earth', x)[:3] for x in tdb]) + g, tdb
def table(jd, ra, dec, code, sx, sy=None):
    o = dict(jd=np.array(jd, float), ra=np.array(ra, float), dec=np.array(dec, float), code=np.array(code), sx=np.array(sx, float), sy=np.array(sx if sy is None else sy, float)); n = len(o['jd']); o['ro'] = np.zeros((n, 3)); o['t'] = np.zeros(n)
    for c in set(code): i = o['code'] == c; o['ro'][i], o['t'][i] = observer(c, o['jd'][i])
    return o
def read80(f):
    L = [l for l in open(f).read().split('\n') if len(l) >= 80 and l[14] not in 'Ss' and SITES.get(l[77:80], {}).get('cos') is not None]
    jd = [Time(f'{l[15:19]}-{l[20:22]}-01', scale='utc').jd + float(l[23:32]) - 1 if l[31] != ' ' else Time(f'{l[15:19]}-{l[20:22]}-01', scale='utc').jd + float(l[23:31]) - 1 for l in L]
    ra = [15*(float(l[32:34]) + float(l[35:37])/60 + float(l[38:44])/3600) for l in L]; dec = [(-1 if l[44] == '-' else 1)*(float(l[45:47]) + float(l[48:50])/60 + float(l[51:56])/3600) for l in L]
    return jd, ra, dec, [l[77:80] for l in L]
def sky(s0, t0, ro, t):
    st = run(s0, t0, t); r, v = st[:, :3], st[:, 3:]; lt = np.linalg.norm(r - ro, axis=1)/C
    for _ in range(3): lt = np.linalg.norm(r - v*lt[:, None] - ro, axis=1)/C
    d = r - v*lt[:, None] - .5*2.96e-4*(r/np.linalg.norm(r, axis=1)[:, None]**3)*lt[:, None]**2 - ro; D = np.linalg.norm(d, axis=1)
    return np.degrees(np.arctan2(d[:, 1], d[:, 0])) % 360, np.degrees(np.arcsin(d[:, 2]/D)), D
def miss(s0, t0, o):                                         # measured minus computed, in units of the error
    ra, de, _ = sky(s0, t0, o['ro'], o['t']); return np.r_[((o['ra'] - ra + 180) % 360 - 180)*np.cos(np.radians(o['dec']))*3600/o['sx'], (o['dec'] - de)*3600/o['sy']]
def fit(s0, t0, o, n=25):
    p = np.zeros(6); f = lambda p: miss(s0 + p*SCALE, t0, o)
    for _ in range(n):
        r = f(p); J = np.array([(f(p + e) - f(p - e))/2 for e in np.eye(6)]).T; p = p + np.linalg.lstsq(J, -r, rcond=1e-14)[0]
        if np.abs(f(p) - r).max() < 1e-4: break
    return s0 + p*SCALE, np.linalg.inv(J.T@J)*np.outer(SCALE, SCALE), f(p)
def orbit(s, t):
    h = s - body('Sun', t); r, v = turn(h[:3], -1), turn(h[3:], -1); mu = .01720209895**2; R = np.linalg.norm(r); a = 1/(2/R - v@v/mu); H = np.cross(r, v); q = np.cross(v, H)/mu - r/R; e = np.linalg.norm(q); N = np.array([-H[1], H[0], 0.]); h_ = H/np.linalg.norm(H)
    i = np.degrees(np.arccos(h_[2])); Om = np.degrees(np.arctan2(N[1], N[0])) % 360; w = np.degrees(np.arctan2(np.cross(N, q)@h_, N@q)) % 360; nu = np.arctan2(np.cross(q, r)@h_, q@r); E = 2*np.arctan2(np.sqrt(1 - e)*np.sin(nu/2), np.sqrt(1 + e)*np.cos(nu/2))
    return np.array([a, e, i, Om, w, np.degrees(E - e*np.sin(E)) % 360])
def difference(sA, sB, t):                                   # orbit-shape difference in m/s (weights as usual for asteroid pairs), and the gap along the orbit in degrees
    A, B = orbit(sA, t), orbit(sB, t); k = np.radians; X = lambda q: np.array([np.sqrt(1.25)*np.log(q[0]), *(np.sqrt(2)*np.array([q[1]*np.cos(k(q[3] + q[4])), q[1]*np.sin(k(q[3] + q[4])), np.sin(k(q[2]))*np.cos(k(q[3])), np.sin(k(q[2]))*np.sin(k(q[3]))]))])
    return np.linalg.norm(X(B) - X(A))*29780/np.sqrt(A[0]), (B[3:].sum() - A[3:].sum() + 180) % 360 - 180

# the bright asteroid
S = json.load(open('start_orbits.json')); start = lambda n: (lambda h, t: (np.r_[turn(np.array(h[:3]), 1), turn(np.array(h[3:]), 1)] + body('Sun', t), t))(S[n]['heliocentric_ecliptic_state_au_au_per_day'], 2400000.5 + S[n]['epoch_mjd_tdb'] - JR)
good = {'W84': .3, 'X05': .1, 'F51': .15, 'F52': .15, 'T05': .8, 'T08': .8, 'W68': .8, 'M22': .8, '703': .8, 'G96': .4, 'I41': .3, 'V00': .3, 'W94': .3}; m = read80('mpc_236777.txt'); A = table(*m, [good.get(c, .6) for c in m[3]]); n = len(m[0]); s0, tA = start('236777')
for _ in range(4): sA, cA, r = fit(s0, tA, A, 6); bad = np.hypot(r[:n], r[n:]) > 4; A['sx'][bad] = A['sy'][bad] = 99
print('(236777): %d positions 1998 to 2026, %d left out, chi2 %.0f for %d numbers' % (n, (A['sx'] > 50).sum(), (r**2).sum(), 2*(A['sx'] < 50).sum()))
# separations in the same exposure, July 2025
a80, b80 = np.array(m[:3]).T[[c == 'X05' for c in m[3]]], np.array(read80('mpc_2025_nn272.txt')[:3]).T; ro, t = observer('X05', b80[:, 0]); D = sky(sA, tA, ro, t)[2]; w = csv.writer(open('separations.csv', 'w'), lineterminator='\n'); w.writerow(['jd_utc', 'telescope', 'east_arcsec', 'north_arcsec', 'separation_arcsec', 'distance_from_earth_au', 'projected_km']); sep = []
for q, d in zip(b80, D):
    p = a80[np.argmin(np.abs(a80[:, 0] - q[0]))]
    if abs(p[0] - q[0]) < 3e-6: x, y = (q[1] - p[1])*np.cos(np.radians(p[2]))*3600, (q[2] - p[2])*3600; sep.append((np.hypot(x, y), np.hypot(x, y)/206264.8*d*AU)); w.writerow(['%.6f' % q[0], 'Rubin X05', '%.2f' % x, '%.2f' % y, '%.2f' % sep[-1][0], '%.3f' % d, '%.0f' % sep[-1][1]])
O = list(csv.DictReader(open('offsets_2015.csv'))); ro, t = observer('W84', [float(o['mid_jd_utc']) for o in O]); D15 = sky(sA, tA, ro, t)[2]; s15 = []
for o, d in zip(O, D15): x, y = float(o['east_arcsec']), float(o['north_arcsec']); s15.append((np.hypot(x, y), np.hypot(x, y)/206264.8*d*AU)); w.writerow([o['mid_jd_utc'], 'DECam W84', '%.2f' % x, '%.2f' % y, '%.2f' % s15[-1][0], '%.3f' % d, '%.0f' % s15[-1][1]])
print('same exposure, July 2025:', [tuple(np.round(q, 1)) for q in sep]); print('April 2015:', [tuple(np.round(q, 2)) for q in s15])
# the faint one: nine Rubin positions of 2025 and the three nights of 2015
N = read80('mpc_2025_nn272.txt'); s1, t1 = start('2025NN272'); t0 = float(np.mean(observer('X05', N[0])[1])); s1 = run(s1, t1, [t0])[0]; aT = run(sA, tA, [t0])[0]
def data(err=.10, keep=range(9), floor=.03, nights=True):
    jd, ra, de, co = ([q[i] for i in keep] for q in N); sx = [err]*len(jd); sy = [err]*len(jd)
    for o in (O if nights else []):
        x, y, r0, d0 = np.radians(float(o['east_arcsec'])/3600), np.radians(float(o['north_arcsec'])/3600), np.radians(float(o['asteroid_ra_deg'])), np.radians(float(o['asteroid_dec_deg'])); q = np.cos(d0) - y*np.sin(d0)
        jd.append(float(o['mid_jd_utc'])); ra.append(np.degrees(r0 + np.arctan2(x, q))); de.append(np.degrees(np.arctan2(np.sin(d0) + y*np.cos(d0), np.hypot(x, q)))); co.append('W84'); sx.append(np.hypot(float(o['err_east']), floor)); sy.append(np.hypot(float(o['err_north']), floor))
    return table(jd, ra, de, co, sx, sy)
o9 = data(nights=False); s9, c9, r9 = fit(s1, t0, o9); print('2025 positions alone: chi2 %.1f for %d' % ((r9**2).sum(), 12)); o12 = data(); sN, cN, r12 = fit(s1, t0, o12); print('with 2015: chi2 %.1f for %d; largest 2015 miss %.3f arcsec' % ((r12**2).sum(), 18, np.abs(np.r_[r12[9:12]*o12['sx'][9:], r12[21:]*o12['sy'][9:]]).max()))
g = np.random.default_rng(1); dif = np.array([difference(aT, s, t0) for s in np.r_[[sN], g.multivariate_normal(sN, cN, 4000)]]); V = np.percentile(dif[1:, 0], [5, 50, 95]); G = np.percentile(dif[1:, 1], [5, 50, 95]); print('orbit difference %.2f m/s (5-95%% %.2f to %.2f), gap along the orbit %.4f deg (%.4f to %.4f)' % (dif[0, 0], V[0], V[2], dif[0, 1], G[0], G[2]))
# true distance in the best-fitting orbit (with the 5 to 95% range from the error matrix): it swings during every orbit
ts = (np.arange(2012, 2026.01, .25) - 2000)*365.25; fine = np.arange(14.5, 16., .01)*365.25; gap = lambda s, t: np.linalg.norm(run(s, t0, t)[:, :3] - run(aT, t0, t)[:, :3], axis=1)*AU; best = gap(sN, ts); near = gap(sN, fine); k = near.argmin()
lo, hi = np.percentile([gap(s, ts) for s in np.random.default_rng(2).multivariate_normal(sN, cN, 200)], [5, 95], axis=0); q = csv.writer(open('distance.csv', 'w'), lineterminator='\n'); q.writerow(['year', 'distance_km', 'p5_km', 'p95_km'])
for t, *v in zip(ts, best, lo, hi): q.writerow(['%.2f' % (2000 + t/365.25), *('%.0f' % x for x in v)])
smallest = [round(2000 + fine[k]/365.25, 2), round(near[k])]; print('smallest distance around 2015: year %.2f, %.0f km' % tuple(smallest))
# dates: put the faint body at the exact place of the bright one at time T with a free velocity, and fit T and the velocity, one passage at a time
def start_date(year):                                        # best guess from the fitted orbit and its error matrix: the day on which a shared position costs least
    ts = np.arange((year - 2000.35)*365.25, (year - 1999.65)*365.25, 1.); L = np.linalg.cholesky(cN); A_ = run(aT, t0, ts); d0 = run(sN, t0, ts) - A_
    G = np.array([(run(sN + L[:, i], t0, ts) - run(sN - L[:, i], t0, ts))/2 for i in range(6)]).transpose(1, 2, 0); q = np.linalg.solve(np.einsum('tik,tjk->tij', G[:, :3], G[:, :3]), d0[:, :3, None])[:, :, 0]
    k = np.argmin((d0[:, :3]*q).sum(1)); return np.r_[ts[k], (d0[k, 3:] - G[k, 3:]@(G[k, :3].T@q[k]))*MS]
START = {}
def date(o, year):
    if year not in START: START[year] = start_date(year)
    p = START[year].copy()
    def f(p): a = run(aT, t0, [p[0]])[0]; return miss(np.r_[a[:3], a[3:] + p[1:]/MS], p[0], o)
    h = np.array([.05, .001, .001, .001]); lam = 1e-3; r = f(p); c = (r**2).sum()
    for _ in range(40):
        J = np.array([(f(p + h*e) - f(p - h*e))/(2*h@e) for e in np.eye(4)]).T; M = J.T@J; old = c
        while True:
            q = p + np.linalg.solve(M + lam*np.diag(np.diag(M)), -J.T@r); r2 = f(q); c2 = (r2**2).sum()
            if c2 < c or lam > 1e8: break
            lam *= 10
        if lam > 1e8: break
        p, r, c = q, r2, c2; lam = max(lam/10, 1e-9)
        if old - c < 1e-4: break
    return p, c
def early(s, c, first=1650, last=1926):                      # linear estimate, in steps of half a day, of the smallest rise in chi-squared for a shared position in the years before those fitted one by one
    ts = np.arange((first - 2000)*365.25, (last - 2000)*365.25, .5); L = np.linalg.cholesky(c); d0 = (run(s, t0, ts) - run(aT, t0, ts))[:, :3]; G = np.array([(run(s + L[:, i], t0, ts) - run(s - L[:, i], t0, ts))[:, :3]/2 for i in range(6)]).transpose(1, 2, 0)
    x = (d0*np.linalg.solve(np.einsum('tik,tjk->tij', G, G), d0[:, :, None])[:, :, 0]).sum(1); k = x.argmin(); return dict(years=[first, last], smallest_rise=round(x[k], 1), at_year=round(2000 + ts[k]/365.25, 1))
AFTER = 'after the April 2015 images, which already show two bodies: cannot be the parting'
YEARS = [2015.88, 2013.12, 2008.55] + [2003.97 - 4.565*k for k in range(20)]; SETS = {'standard (0.10 arcsec for 2025)': {}, 'tight (0.05 arcsec, two outlying points left out)': dict(err=.05, keep=[0, 1, 2, 3, 4, 5, 8]), 'loose (0.15 arcsec)': dict(err=.15)}
w = csv.writer(open('dates.csv', 'w'), lineterminator='\n'); w.writerow(['weights', 'date', 'decimal_year', 'chi2_increase_over_free_orbit', 'relative_speed_m_s', 'note']); res = {}
for lab, kw in SETS.items():
    o = data(**kw); sK, cK, r = fit(sN, t0, o); base = (r**2).sum(); print(lab, 'free orbit chi2 %.1f for %d' % (base, len(r) - 6)); res[lab] = dict(free_orbit_chi2=round(base, 1), degrees_of_freedom=len(r) - 6, earlier_passages=early(sK, cK)); print('   earlier passages:', res[lab]['earlier_passages'], flush=True)
    for y in YEARS:
        p, c = date(o, y); d = Time(p[0] + JR, format='jd', scale='tdb'); w.writerow([lab, d.isot[:10], '%.2f' % (2000 + p[0]/365.25), '%.2f' % (c - base), '%.2f' % np.linalg.norm(p[1:]), AFTER if y > 2015.3 else '']); print('   %s chi2 +%.2f, %.2f m/s' % (d.isot[:10], c - base, np.linalg.norm(p[1:])), flush=True)
json.dump(dict(positions_of_236777=n, left_out=int((A['sx'] > 50).sum()), separation_2015_arcsec=[round(q[0], 2) for q in s15], projected_km_2015=[round(q[1]) for q in s15], separation_2025_arcsec=[round(q[0], 1) for q in sep], projected_km_2025=[round(q[1]) for q in sep], smallest_true_distance_around_2015=dict(year=smallest[0], km=smallest[1]), chi2_2025_alone=[round((r9**2).sum(), 1), 12], chi2_with_2015=[round((r12**2).sum(), 1), 18],
    orbit_difference_m_s=dict(best=round(dif[0, 0], 2), p5=round(V[0], 2), p50=round(V[1], 2), p95=round(V[2], 2)), gap_along_orbit_deg=dict(best=round(dif[0, 1], 4), p5=round(G[0], 4), p95=round(G[2], 4)), date_fits=res), open('fit_numbers.json', 'w'), indent=1)
