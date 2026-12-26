"""Can an orbit that turns (precession) save the old period? Run next to check_orbit.py and the csv files:
uv run --with numpy,scipy python turning_orbit.py                              the best orbits found, from turning_orbits.csv, worked out again (seconds)
uv run --with numpy,scipy python turning_orbit.py 3.46188 12 flat 5000 1       a new search: period, 8 or 12 places (all with Gaia), kind of turning, tries, seed (20 minutes or more)

flat: turning as a flattened Huya would cause it: node backwards by up to 400 degrees a year, long axis forwards by up to 720, tilt up to 30 degrees
any:  either way, up to 1,500 degrees a year, tilt up to 80 degrees"""
import sys, csv, numpy as np
from scipy.optimize import least_squares
from check_orbit import t, k, E, N, sE, sN, e, n, G, al, s, proj, yg, axes, T0
NAMES = ['a_km', 'period_d', 'pole_ra', 'pole_dec', 'longitude', 'e_cos_w', 'e_sin_w', 'tilt', 'node', 'node_deg_per_yr', 'axis_deg_per_yr']
XS = np.array([50, 1e-4, 3, 3, 5, .03, .03, 3, 10, 10, 10.])
def place(p, tt):                           # km; pole = axis round which the orbit turns, longitude and node at T0
    w, x, y = axes(p[2], p[3]); dt = tt - T0; ec = min(np.hypot(p[5], p[6]), .7); om = np.arctan2(p[6], p[5]) + np.radians(p[10]*dt/365.25); O = np.radians(p[8] + p[9]*dt/365.25); m = np.radians(p[4]) + 2*np.pi*dt/p[1] - om; ea = m + ec*np.sin(m)
    for _ in range(9): ea = ea - (ea - ec*np.sin(ea) - m)/(1 - ec*np.cos(ea))
    c, d, th = np.cos(ea) - ec, np.sqrt(1 - ec*ec)*np.sin(ea), om - O; u, v = p[0]*(c*np.cos(th) - d*np.sin(th)), p[0]*(c*np.sin(th) + d*np.cos(th)); I = np.radians(p[7])
    return (u*np.cos(O) - v*np.cos(I)*np.sin(O))[:, None]*x + (u*np.sin(O) + v*np.cos(I)*np.cos(O))[:, None]*y + (v*np.sin(I))[:, None]*w
def miss(p, m):                             # misses in units of the error: first m places east, north, then the Gaia passes (light shift fitted)
    r = place(p, np.r_[t[:m], G['t_tdb']]); q, g = r[:m], proj((r[m:]*al).sum(1)*G['mas_per_km']/s)
    return np.r_[((q*e[:m]).sum(1)*k[:m] - E[:m])/sE[:m], ((q*n[:m]).sum(1)*k[:m] - N[:m])/sN[:m], yg - g*(g @ yg)/(g @ g)]
def limits(P, kind):
    if kind == 'flat': return np.array([1500, P - .01, -60, -30, -1e5, -.3, -.3, 0, -1e5, -400, 0]), np.array([2300, P + .01, 110, 85, 1e5, .3, .3, 30, 1e5, 0, 720])
    return np.array([1200, P - .01, -200, -88, -1e5, -.5, -.5, 0, -1e5, -1500, -1500]), np.array([2600, P + .01, 300, 88, 1e5, .5, .5, 80, 1e5, 1500, 1500])
def fit(p, m, P, kind, nf=40):
    lo, hi = limits(P, kind); q = least_squares(miss, np.clip(p, lo + 1e-9*(hi - lo), hi - 1e-9*(hi - lo)), args=(m,), x_scale=XS, bounds=(lo, hi), max_nfev=nf); return 2*q.cost, q.x
def line(p, m): r = miss(p, m); a = (r[:2*m]**2).sum(); return f'places {a:6.1f} + Gaia {(r[2*m:]**2).sum():6.1f} = {r @ r:6.1f} | {p[1]:.5f} d, a {p[0]:.0f} km, e {np.hypot(p[5], p[6]):.2f}, tilt {p[7]:.0f}, node {p[9]:+.0f} and long axis {p[10]:+.0f} degrees a year'
def search(P, m, kind, tries, seed):        # a third of the tries from random starts, the rest from jumps away from the 12 best so far
    rng = np.random.default_rng(seed); lo, hi = limits(P, kind); step = np.array([40, 2e-4, 6, 6, 10, .05, .05, 8, 30, 40, 40.]); pop = []
    for j in range(tries):
        if j < tries/3: p = np.r_[rng.normal(1880, 60), P + rng.normal(0, 1e-3), rng.normal(25, 15), rng.normal(32, 15), rng.uniform(0, 360), rng.normal(0, .08, 2), rng.uniform(0, min(hi[7], 50)), rng.uniform(0, 360), rng.uniform(lo[9], hi[9]), rng.uniform(lo[10], hi[10])]
        else: p = pop[min(int(rng.exponential(3)), len(pop) - 1)][1] + (rng.random(11) < rng.choice([.2, .5, 1.]))*step*rng.standard_t(2, 11)*rng.choice([.5, 1, 3])
        try: z = fit(p, m, P, kind)
        except Exception: continue
        near = [q for q in pop if np.all(abs(q[1][[1, 9, 10]] - z[1][[1, 9, 10]]) < [2e-5, 3, 3])]
        if near and z[0] >= near[0][0]: continue
        pop = sorted([q for q in pop if not (near and q is near[0])] + [z], key=lambda q: q[0])[:12]
    return pop
if __name__ == '__main__':
    if len(sys.argv) > 5:
        P, m, kind, tries, seed = float(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5]); print(*sys.argv[1:])
        for c, p in search(P, m, kind, tries, seed)[:4]: print('  ', line(p, m)); print('      ', ','.join(f'{x:.8g}' for x in p), flush=True)
    else:
        for r in csv.DictReader(open('turning_orbits.csv')): print(f'{r["kind"]:4s} turning, fitted to {r["places"]:>2s} places and Gaia: chi2', line(np.array([float(r[x]) for x in NAMES]), int(r['places'])))
