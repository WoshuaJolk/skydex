"""Recompute every headline number from the measurements and saved draws. No sampling."""
import json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.optimize import minimize
from astropy.time import Time
import fit_triple as f

R = Path(__file__).resolve().parent
KMS = 149597870.7 / 86400
LAST = 1580          # last primary cycle, past the end of 2029
FIRST = 1110         # first primary cycle with a forecast spread, just before 2027
SPAN = 720           # last primary cycle drawn in the observed-span chart
N_DRAWS = 64         # posterior draws per ensemble in the spreads


def start(p, accurate=False):
    """The fit's own initial conditions, as an integrator in days, AU and solar masses."""
    a, b, c, _, po, e, io, node, w, tp, dn, ii, pin, dt = p[:14]
    epoch = f.T + dt / 1440
    s = f.rebound.Simulation()
    s.units = ('day', 'AU', 'Msun')
    s.integrator = 'ias15' if accurate else 'whfast'
    s.dt = pin / 12
    if not accurate:
        s.ri_whfast.corrector = 11
        s.ri_whfast.safe_mode = 0
    ei, wi = f.inner(p)
    s.add(m=a)
    s.add(m=b, e=ei, omega=wi, P=pin, inc=np.radians(ii), Omega=np.radians(node + dn), f=-np.pi / 2 - wi)
    s.add(m=c, P=po, e=e, inc=np.radians(io), Omega=np.radians(node), omega=np.radians(w), M=2 * np.pi * (epoch - tp) / po)
    s.move_to_com()
    return s, epoch


def minima(p, halfcycles, accurate=False):
    """Mid-eclipse times (BTJD TDB) and projected separations over the sum of masses (solar units), with no cuts."""
    a, b, pin = p[0], p[1], p[12]
    s, epoch = start(p, accurate)
    A, B = s.particles[0], s.particles[1]
    times, seps = [], []
    for n in halfcycles:
        t = (n // 2 + (n % 2) * f.phase) * pin
        for _ in range(8):
            s.integrate(t)
            s.synchronize()
            x, y, vx, vy = B.x - A.x, B.y - A.y, B.vx - A.vx, B.vy - A.vy
            step = (x * vx + y * vy) / (vx * vx + vy * vy)
            if abs(step) < 1e-8:
                break
            t -= step
        assert abs(step) < 1e-6
        times.append(epoch + t + (a * A.z + b * B.z) / (a + b) * 499.004784 / 86400)
        seps.append(np.hypot(x, y) / .00465047 / (a + b))
    return np.array(times), np.array(seps)


def timing_lnL(r, j, h):
    """Timing ln L after integrating one Gaussian shift per sector. Residuals in minutes."""
    w = 1 / (f.errt**2 + j * j)
    z = 1 + h * h * np.bincount(f.sector, weights=w)
    q = w @ r**2 - h * h * np.sum(np.bincount(f.sector, weights=w * r)**2 / z)
    return -.5 * (q + np.log(z).sum() - np.log(w).sum())


def sky_lnL(X, l):
    """Along-scan ln L after integrating the linear terms under flat priors."""
    v = f.err**2 + l * l
    N = (X.T / v) @ X
    r = f.y - X @ np.linalg.solve(N, (X.T / v) @ f.y)
    return -.5 * (r @ (r / v) + np.log(v).sum() + np.linalg.slogdet(N)[1]), r


def score(p):
    """Split the fit's ln posterior into timing ln L, sky ln L and ln prior."""
    sky, m, _ = f.orbit(p)
    r = (f.obs - m) * 1440
    T = timing_lnL(r, p[15], p[16])
    S, al = sky_lnL(np.c_[f.D, f.pf + sky], p[17])
    total = f.posterior(p)
    out = dict(P_out=p[4], lnL_timing=T, lnL_sky=S, lnL=T + S, ln_prior=total - T - S, lnP=total,
               timing_rms_min=np.mean(r * r)**.5, timing_chi2=np.sum((r / f.errt)**2),
               sky_rms_mas=al.std(), jitter_min=p[15], sector_min=p[16], AL_jitter_mas=p[17])
    return out, r, al, m


def clock(order, best):
    """Polynomial eclipse clock with a free secondary offset. Sky terms and every other prior stay at the refined values."""
    n = f.cycles // 2 + f.sec * .5
    X = np.c_[[((n - 360) / 360)**k for k in range(order + 1)]].T
    X = np.c_[X, f.sec]
    y = (f.obs - f.T - n * f.P) * 1440

    def fit(x):
        C = np.diag(f.errt**2 + x[0]**2) + x[1]**2 * (f.sector[:, None] == f.sector)
        W = np.linalg.inv(C)
        b = np.linalg.solve(X.T @ W @ X, X.T @ W @ y)
        return b, y - X @ b

    def cost(x):
        return -timing_lnL(fit(x)[1], *x) + .5 * ((x[0] / 2)**2 + (x[1] / 2)**2)
    opts = [minimize(cost, x0, method='Nelder-Mead', bounds=[(0, 35), (0, 25)], options=dict(xatol=1e-7, fatol=1e-9, maxiter=4000)) for x0 in ([1., 3.], [4., 1.], [.05, .5])]
    x = min(opts, key=lambda o: o.fun).x
    b, r = fit(x)
    # Same residual comparison with the formal errors only.
    w = 1 / f.errt**2
    bw = np.linalg.solve(X.T @ (w[:, None] * X), X.T @ (w * y))
    rw = y - X @ bw
    T = timing_lnL(r, *x)
    prior = best['ln_prior'] + .5 * ((best['jitter_min'] / 2)**2 + (best['sector_min'] / 2)**2) - .5 * ((x[0] / 2)**2 + (x[1] / 2)**2)
    L = T + best['lnL_sky']
    return dict(lnL_timing=T, lnL_sky=best['lnL_sky'], lnL=L, ln_prior=prior, lnP=L + prior, timing_rms_min=np.mean(r * r)**.5,
                timing_chi2=np.sum((r / f.errt)**2), chi2_formal_fit=np.sum(w * rw**2), rms_formal_fit_min=np.mean(rw * rw)**.5,
                jitter_min=x[0], sector_min=x[1], coefficients_min=b.tolist()), r


def clock_time(c, halfcycles):
    """Linear clock in BTJD."""
    n = np.asarray(halfcycles) // 2 + (np.asarray(halfcycles) % 2) * .5
    b = c['coefficients_min']
    return f.T + n * f.P + (b[0] + b[1] * (n - 360) / 360 + b[2] * (np.asarray(halfcycles) % 2)) / 1440


def straight_sky():
    """Gaia alone with position, proper motion and parallax but no orbit."""
    X = np.c_[f.D, f.pf]
    o = minimize(lambda l: -sky_lnL(X, l[0])[0] + .5 * (l[0] / .18)**2, [1.], method='Nelder-Mead', bounds=[(1e-3, 2)])
    L, r = sky_lnL(X, o.x[0])
    return dict(lnL_sky=L, sky_rms_mas=r.std(), AL_jitter_mas=o.x[0]), r


def rv_data():
    rv = pd.read_csv(R / 'rvs_check.csv')
    c = pd.read_csv(R / 'rv_clock.csv')
    assert len(rv) == 48 and np.allclose(c.obs_time_rv, rv.obs_time_rv, rtol=0, atol=1e-9)
    rv['btjd'] = Time(2455197.5 + rv.obs_time_rv.values + c.obs_time_bary_corr.values / 86400e9, format='jd', scale='tcb').tdb.jd - 2457000
    return rv


def velocities(p, t):
    s, epoch = start(p, True)
    out = []
    for x in t:
        s.integrate(x - epoch)
        out.append([q.vz * KMS for q in s.particles])
    A, B, C = np.array(out).T
    return A, B, C, (p[0] * A + p[1] * B) / (p[0] + p[1])


def rv_fit(y, e, X, fixed=0.):
    """Weighted fit of free terms X after subtracting a fixed prediction."""
    X = np.atleast_2d(np.asarray(X, float))
    X = X if len(X) == len(y) else X.T
    z = y - fixed
    w = 1 / e
    cov = np.linalg.inv((X * w[:, None]).T @ (X * w[:, None]))
    b = cov @ (X.T @ (z * w * w))
    r = z - X @ b
    chi = np.sum((r * w)**2)
    return dict(free=X.shape[1], chi2=chi, lnL=-.5 * (chi + np.log(e * e).sum()), rms=np.mean(r * r)**.5,
                wrms=(np.sum((r * w)**2) / np.sum(w * w))**.5, coefficients=b.tolist(), errors=np.sqrt(np.diag(cov)).tolist())


def rv_checks(maps, linear):
    rv = rv_data()
    y, e, t = rv.radial_velocity.values, rv.radial_velocity_error.values, rv.btjd.values
    one = np.ones(len(y))
    out = dict(constant=rv_fit(y, e, one))
    # Receding velocity of A is zero and rising at primary eclipse, up to the sign absorbed in the amplitude.
    b = linear['coefficients_min']
    period = f.P + b[1] / 360 / 1440
    phase = 2 * np.pi * (t - clock_time(linear, [0])[0]) / period
    out['binary_linear_clock'] = rv_fit(y, e, np.c_[one, np.sin(phase)])
    out['binary_linear_clock_drift'] = rv_fit(y, e, np.c_[one, np.sin(phase), (t - t.mean()) / 1000])
    for name, p in maps.items():
        A, B, C, AB = velocities(p, t)
        out[name] = dict(A=rv_fit(y, e, one, A), A_inner_only=rv_fit(y, e, one, A - AB), B=rv_fit(y, e, one, B), C=rv_fit(y, e, one, C),
                         A_inner_scaled=rv_fit(y, e, np.c_[one, A - AB], AB), inner_scaled_no_outer=rv_fit(y, e, np.c_[one, A - AB]),
                         both_scaled=rv_fit(y, e, np.c_[one, A - AB, AB]))
        rv[name + '_A'], rv[name + '_outer'], rv[name + '_offset'] = A, AB, out[name]['A']['coefficients'][0]
    rv['outer_signal'] = y - (rv.refined_A - rv.refined_outer) - rv.refined_offset
    return out, rv


def draws(i, prefix='', n=N_DRAWS):
    c = pd.read_csv(R / f'{prefix}draws{i}.csv')
    return c[f.names].values[np.linspace(0, len(c) - 1, n, dtype=int)]


def compute():
    f.setup(R)
    maps = {}
    for name, prefix, i in [('refined', '', 0), ('refined_1', '', 1), ('original_0', 'initial_', 0), ('mirrored', 'initial_', 1)]:
        d = json.loads((R / (prefix + 'diagnostics.json')).read_text())['modes'][str(i)]
        maps[name] = np.array([d['MAP'][k] for k in f.names])
        assert abs(f.posterior(maps[name]) - d['MAP_logp']) < 1e-3
    scores, res = {}, {}
    for name, p in maps.items():
        scores[name], *res[name] = score(p)
    linear, lin_r = clock(1, scores['refined'])
    quad, _ = clock(2, scores['refined'])
    flat, flat_r = straight_sky()
    rvs, vel = rv_checks({k: maps[k] for k in ('refined', 'refined_1', 'mirrored')}, linear)
    p = maps['refined']

    events = pd.read_csv(R / 'eclipses.csv').drop(columns='oc_min')
    events['err_min'] = f.errt
    events['linear_oc_min'] = lin_r
    events['triple_residual_min'] = res['refined'][0]
    sky = pd.DataFrame(dict(transit_id=pd.read_csv(R / 'gaia_transits.csv').transit_id, btjd=f.tg, err=f.err,
                            no_orbit_residual_mas=flat_r, triple_residual_mas=res['refined'][1]))

    ids = np.arange(0, 2 * LAST + 1, 2)
    best, sep = minima(p, ids)
    lin = clock_time(linear, ids)
    sample, seps, tests = [], [], []
    for i in range(2):
        for q in draws(i):
            t, s = minima(q, ids[ids >= 2 * FIRST])
            sample.append(t)
            seps.append(s)
        for q in draws(i, n=16):
            A, B, C, AB = velocities(q, vel.btjd.values)
            y, e = vel.radial_velocity.values, vel.radial_velocity_error.values
            g = rv_fit(y, e, np.c_[np.ones(48), A - AB, AB])
            tests.append([rv_fit(y, e, np.ones(48), A)['chi2'], rv_fit(y, e, np.c_[np.ones(48), A - AB], AB)['chi2'], g['coefficients'][2]])
    rvs['draws'] = dict(zip(['A_chi2', 'A_inner_scaled_chi2', 'outer_scale'], np.percentile(tests, [16, 50, 84], axis=0).T.tolist()))
    curve = pd.DataFrame(dict(cycle=ids // 2, linear_btjd=lin, triple_btjd=best, triple_minus_linear_min=(best - lin) * 1440))
    late = curve[curve.cycle >= FIRST].reset_index(drop=True)
    for q, x in zip((16, 50, 84), np.percentile((np.array(sample) - late.linear_btjd.values) * 1440, [16, 50, 84], axis=0)):
        late[f'draws{q}_minus_linear_min'] = x
    late['grazing_fraction'] = np.mean(np.array(seps) > 1.2, axis=0)
    date = Time(late.triple_btjd.values + 2457000, format='jd', scale='tdb').iso
    late.insert(1, 'date_tdb', [x[:16] for x in date])
    forecast = late[late.date_tdb.str[:4].isin(['2027', '2028', '2029'])].reset_index(drop=True)

    seen = curve[curve.cycle <= SPAN]
    chart = pd.concat([
        pd.DataFrame(dict(btjd=events.t_mid_btjd, primary_oc_min=events.linear_oc_min.where(events.secondary == 0), err_min=events.err_min,
                          secondary_oc_min=events.linear_oc_min.where(events.secondary == 1))),
        pd.DataFrame(dict(btjd=seen.triple_btjd, triple_oc_min=seen.triple_minus_linear_min))], ignore_index=True)[
        ['btjd', 'primary_oc_min', 'err_min', 'secondary_oc_min', 'triple_oc_min']].round(6)

    grid = np.linspace(vel.btjd.min() - 20, vel.btjd.max() + 20, 240)
    outer = pd.DataFrame(dict(btjd=grid, refined_outer=velocities(p, grid)[3], mirrored_outer=velocities(maps['mirrored'], grid)[3]))
    offsets = [vel[k + '_offset'].iloc[0] for k in ('refined', 'mirrored')]
    outer['mirrored_outer'] += offsets[1] - offsets[0]

    chain = pd.concat([pd.read_csv(R / f'draws{i}.csv') for i in range(2)])
    check = minima(p, ids[[1110, 1300, 1570]], True)[0]
    stats = dict(scores=scores, linear_clock=linear, quadratic_clock=quad, no_orbit_sky=flat, rvs=rvs,
                 whfast_vs_ias15_s=float(np.max(abs(check - best[[1110, 1300, 1570]])) * 86400),
                 separation_over_mass_sum=dict(first=sep[0], cycle_720=sep[720], end_2029=sep[int(forecast.cycle.max())]),
                 compact_rows=len(chain))
    return stats, dict(events=events, sky=sky, velocities=vel, outer_curve=outer, forecast=forecast, curve=curve[curve.cycle <= forecast.cycle.max()], chart=chart)


def plain(x):
    if isinstance(x, dict):
        return {k: plain(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [plain(v) for v in x]
    return x.item() if isinstance(x, np.generic) else x


if __name__ == '__main__':
    stats, tables = compute()
    (R / 'results.json').write_text(json.dumps(plain(stats), indent=2, allow_nan=False) + '\n', newline='\n')
    for k, t in tables.items():
        t.to_csv(R / (k + '.csv'), index=False, lineterminator='\n')
