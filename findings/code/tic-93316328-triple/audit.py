"""Recompute every headline number from the measurements and saved draws. No sampling."""
import json
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.interpolate import CubicSpline
from scipy.optimize import minimize
from astropy.time import Time
import fit_triple as f

R = Path(__file__).resolve().parent
LAST = 7476          # last primary cycle drawn, past the end of 2029
FIRST = 5268         # first primary cycle with a forecast spread, just before 2027
STEP = 12            # forecasts are integrated at every 12th primary (6.2 days) and interpolated
N_DRAWS = 128        # Mode 0 draws in the forecast spread
FLOOR = .002 * 1440  # extra error in minutes added to the 1995-2005 minima


def start(p, accurate=False, sign=1):
    """The fit's own initial conditions, as an integrator in days, AU and solar masses."""
    a, b, c, _, po, e, io, node, w, tp, dn, ii, pin, dt = p[:14]
    epoch = f.T + dt / 1440
    s = f.rebound.Simulation()
    s.units = ('day', 'AU', 'Msun')
    s.integrator = 'ias15' if accurate else 'whfast'
    s.dt = sign * pin / 8
    if not accurate:
        s.ri_whfast.corrector = 5
        s.ri_whfast.safe_mode = 0
    ei, wi = f.inner(p)
    s.add(m=a)
    s.add(m=b, e=ei, omega=wi, P=pin, inc=np.radians(ii), Omega=np.radians(node + dn), f=-np.pi / 2 - wi)
    s.add(m=c, P=po, e=e, inc=np.radians(io), Omega=np.radians(node), omega=np.radians(w), M=2 * np.pi * (epoch - tp) / po)
    s.move_to_com()
    return s, epoch


def minima(p, halfcycles, accurate=False):
    """Mid-eclipse times (BTJD TDB) including the period-change term, and separations over the sum of masses. All cycles on one side of zero."""
    a, b, pin = p[0], p[1], p[12]
    h = np.asarray(halfcycles)
    assert (h >= 0).all() or (h <= 0).all()
    sign = 1 if h.max() > 0 else -1
    order = np.argsort(sign * h)
    s, epoch = start(p, accurate, sign)
    A, B = s.particles[0], s.particles[1]
    times, seps = np.empty(len(h)), np.empty(len(h))
    for k in order:
        n = h[k]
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
        times[k] = epoch + t + (a * A.z + b * B.z) / (a + b) * 499.004784 / 86400 + .5 * p[18] * (n / 2)**2
        seps[k] = np.hypot(x, y) / .00465047 / (a + b)
    return times, seps


def timing_lnL(r, j, h):
    """Timing ln L after integrating one Gaussian shift per sector. Residuals in minutes."""
    w = 1 / (f.errt**2 + j * j)
    z = 1 + h * h * np.bincount(f.sector, weights=w)
    q = w @ r**2 - h * h * np.sum(np.bincount(f.sector, weights=w * r)**2 / z)
    return -.5 * (q + np.log(z).sum() - np.log(w).sum()), q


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
    T, q = timing_lnL(r, p[15], p[16])
    S, al = sky_lnL(np.c_[f.D, f.pf + sky], p[17])
    total = f.posterior(p)
    means = np.bincount(f.sector, weights=r) / np.bincount(f.sector)
    return dict(P_out=p[4], lnL_timing=T, lnL_sky=S, lnL=T + S, ln_prior=total - T - S, lnP=total, chi_T_model_errors=q,
                timing_rms_min=np.mean(r * r)**.5, rms_within_sectors_min=np.mean((r - means[f.sector])**2)**.5, timing_chi2=np.sum((r / f.errt)**2),
                sector_means_min=means, sky_rms_mas=al.std(), jitter_min=p[15], sector_min=p[16], AL_jitter_mas=p[17], Pdot=p[18]), r, al


def design(h, order):
    n = np.asarray(h) / 2 / 1e4
    return np.c_[np.array([n**k for k in range(order + 1)]).T, np.asarray(h) % 2]


def clock_time(c, h):
    """BTJD from an eclipse clock."""
    h = np.asarray(h)
    return f.T + h / 2 * f.P + design(h, len(c) - 2) @ np.asarray(c) / 1440


def plain_clock(order):
    """Ordinary clock weighted by formal errors only. This is the reference line in figures and forecasts."""
    X, y, w = design(f.cycles, order), (f.obs - f.T - f.cycles / 2 * f.P) * 1440, 1 / f.errt**2
    b = np.linalg.solve(X.T @ (w[:, None] * X), X.T @ (w * y))
    r = y - X @ b
    return dict(chi2=np.sum(w * r * r), rms_min=np.mean(r * r)**.5, period_d=f.P + b[1] / 1e4 / 1440, Pdot=2 * b[2] / 1440 / 1e8 if order > 1 else 0.,
                coefficients_min=b), r


def old_minima():
    o = pd.read_csv(R / 'archive_minima.csv')
    o['btjd_tdb'] = Time(o.hjd_utc.values, format='jd', scale='utc').tdb.jd - 2457000
    o['err_min'] = np.hypot(o.err_d * 1440, FLOOR)
    return o


def old_lnL(r, e):
    return -.5 * (np.sum((r / e)**2) + 2 * np.log(e).sum())


def free_clock(order, best, old=None):
    """Clock with the fit's own noise model and priors: free jitter and sector noise. Optionally also fits the 1995-2005 minima."""
    X, y = design(f.cycles, order), (f.obs - f.T - f.cycles / 2 * f.P) * 1440
    Q = np.zeros((1, X.shape[1]))
    Q[0, -1] = 1 / 5
    if order > 1:
        Q = np.r_[Q, [[0, 0, 1 / 720, 0]]]      # Pdot prior of 1e-8 days per cycle
    if old is not None:
        XA, yA = design(old.halfcycle, order), ((old.btjd_tdb - f.T - old.halfcycle / 2 * f.P) * 1440).values

    def fit(x):
        C = np.diag(f.errt**2 + x[0]**2) + x[1]**2 * (f.sector[:, None] == f.sector)
        L = np.linalg.cholesky(C)
        A, b = [np.linalg.solve(L, X), Q], [np.linalg.solve(L, y), np.zeros(len(Q))]
        if old is not None:
            A.append(XA / old.err_min.values[:, None])
            b.append(yA / old.err_min.values)
        c = np.linalg.lstsq(np.concatenate(A), np.concatenate(b), rcond=None)[0]
        r = y - X @ c
        prior = -.5 * (np.sum((Q @ c)**2) + (x[0] / 2)**2 + (x[1] / 2)**2)
        arch = old_lnL(yA - XA @ c, old.err_min.values) if old is not None else 0.
        return c, r, prior, arch

    def cost(x):
        c, r, prior, arch = fit(x)
        return -timing_lnL(r, *x)[0] - prior - arch
    opts = [minimize(cost, x0, method='Nelder-Mead', bounds=[(1e-6, 35), (1e-6, 25)], options=dict(xatol=1e-5, fatol=1e-6)) for x0 in ([.02, 1.], [.02, 5.])]
    x = min(opts, key=lambda o: o.fun).x
    c, r, prior, arch = fit(x)
    T, q = timing_lnL(r, *x)
    d = best
    prior += d['ln_prior'] + .5 * (d['secondary'] / 5)**2 + .5 * (d['Pdot'] / 1e-8)**2 + .5 * ((d['jitter_min'] / 2)**2 + (d['sector_min'] / 2)**2)
    out = dict(lnL_timing=T, lnL_sky=d['lnL_sky'], lnL=T + d['lnL_sky'], ln_prior=prior, lnP=T + d['lnL_sky'] + prior, chi_T_model_errors=q, timing_rms_min=np.mean(r * r)**.5,
               timing_chi2=np.sum((r / f.errt)**2), jitter_min=x[0], sector_min=x[1], Pdot=2 * c[2] / 1440 / 1e8 if order > 1 else 0., coefficients_min=c)
    if old is not None:
        out.update(lnL_old=arch, lnL_with_old=out['lnL'] + arch, lnP_with_old=out['lnP'] + arch, old_residuals_min=yA - XA @ c)
    return out


def straight_sky():
    """Gaia alone with position, proper motion and parallax but no orbit."""
    X = np.c_[f.D, f.pf]
    o = minimize(lambda l: -sky_lnL(X, l[0])[0] + .5 * (l[0] / .18)**2, [1.], method='Nelder-Mead', bounds=[(1e-3, 2)])
    L, r = sky_lnL(X, o.x[0])
    return dict(lnL_sky=L, sky_rms_mas=r.std(), AL_jitter_mas=o.x[0]), r


def kepler(t, P, e, tp):
    """Orbital plane coordinates X, Y in units of the semimajor axis. Broadcasts."""
    M = 2 * np.pi * (t - tp) / P
    E = M + e * np.sin(M)
    for _ in range(12):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    return np.cos(E) - e, np.sqrt(1 - e * e) * np.sin(E)


def independent_phase(p):
    """Give the eclipses the fitted P, e and periastron but a free size and orientation, with a free quadratic clock. Compare with the sky orbit."""
    Z = np.array(kepler(f.obs, p[4], p[5], p[9])).T
    y = (f.obs - f.T - f.cycles / 2 * f.P) * 1440
    out = {}
    for order in (1, 2):
        X = np.c_[design(f.cycles, order), Z] / f.errt[:, None]
        cov = np.linalg.inv(X.T @ X)
        c = cov @ (X.T @ (y / f.errt))
        # Pair moves opposite to the third star: z = A (X sin w + Y cos w).
        out[f'clock_order_{order}'] = dict(amplitude_s=np.hypot(*c[-2:]) * 60, omega_pair_deg=np.degrees(np.arctan2(c[-2], c[-1])) % 360, chi2=np.sum((y / f.errt - X @ c)**2))
    axis = ((p[0] + p[1] + p[2]) * (p[4] / 365.2568983)**2)**(1 / 3) * p[2] / (p[0] + p[1] + p[2])
    out['fitted_orbit'] = dict(amplitude_s=axis * np.sin(np.radians(p[6])) * 499.004784, omega_pair_deg=(p[8] + 180) % 360)
    return out


def compute():
    f.setup(R)
    diag = json.loads((R / 'diagnostics.json').read_text())['modes']
    maps = {}
    for i in '01':
        maps['mode' + i] = np.array([diag[i]['MAP'][k] for k in f.names])
        assert abs(f.posterior(maps['mode' + i]) - diag[i]['MAP_logp']) < 1e-3
    anchored = json.loads((R / 'anchored.json').read_text())
    maps['anchored'] = np.array([anchored[k] for k in f.names])
    old = old_minima()
    used = old[old.used == 1].reset_index(drop=True)
    scores, res = {}, {}
    for name, p in maps.items():
        scores[name], *res[name] = score(p)
        scores[name]['secondary'] = p[14]
        r = (old.btjd_tdb.values - minima(p, old.halfcycle.values)[0]) * 1440
        old[name + '_residual_min'] = r
        L = old_lnL(r[old.used == 1], used.err_min.values)
        scores[name].update(lnL_old=L, lnL_with_old=scores[name]['lnL'] + L, lnP_with_old=scores[name]['lnP'] + L)
    p = maps['mode0']
    linear, lin_r = plain_clock(1)
    quad, _ = plain_clock(2)
    controls = dict(linear=free_clock(1, scores['mode0']), quadratic=free_clock(2, scores['mode0']),
                    linear_with_old=free_clock(1, scores['anchored'], used), quadratic_with_old=free_clock(2, scores['anchored'], used))
    flat, flat_r = straight_sky()

    table = pd.read_csv(R / 'draws0.csv')[f.names].values
    sample = table[np.linspace(0, len(table) - 1, N_DRAWS, dtype=int)]
    lin = linear['coefficients_min']
    old['linear_oc_min'] = (old.btjd_tdb - clock_time(lin, old.halfcycle)) * 1440
    back = np.array([minima(q, old.halfcycle.values)[0] for q in sample[::2]])
    for q, x in zip((2.5, 16, 50, 84, 97.5), np.percentile((old.btjd_tdb.values - back) * 1440, [2.5, 16, 50, 84, 97.5], axis=0)):
        old[f'mode0_draws{q:g}_residual_min'] = x

    events = pd.read_csv(R / 'eclipses.csv').drop(columns='o_minus_c_min')
    events['err_min'] = f.errt
    events['linear_oc_min'] = lin_r
    events['mode0_residual_min'] = res['mode0'][0]
    events['mode1_residual_min'] = res['mode1'][0]
    sky = pd.DataFrame(dict(transit_id=pd.read_csv(R / 'gaia_transits.csv').transit_id, btjd=f.tg, err=f.err, no_orbit_residual_mas=flat_r,
                            mode0_residual_mas=res['mode0'][1], mode1_residual_mas=res['mode1'][1]))

    knots = np.arange(0, LAST + 1, STEP)
    tri, sep = minima(p, 2 * knots)
    anc = minima(maps['anchored'], 2 * knots)[0]
    ref = clock_time(lin, 2 * knots)
    curve = pd.DataFrame(dict(cycle=knots, linear_btjd=ref, mode0_minus_linear_min=(tri - ref) * 1440, anchored_minus_linear_min=(anc - ref) * 1440,
                              quadratic_minus_linear_min=(clock_time(quad['coefficients_min'], 2 * knots) - ref) * 1440))
    late = knots[knots >= FIRST]
    runs = [minima(q, 2 * late) for q in sample]
    spread = np.percentile((np.array([t for t, _ in runs]) - clock_time(lin, 2 * late)) * 1440, [16, 50, 84], axis=0)
    cyc = np.arange(FIRST, LAST + 1)
    base = clock_time(lin, 2 * cyc)
    off = lambda x, y: CubicSpline(x, y)(cyc)
    m0, an = off(knots, curve.mode0_minus_linear_min), off(knots, curve.anchored_minus_linear_min)
    forecast = pd.DataFrame(dict(cycle=cyc, date_tdb=[x[:16] for x in Time(base + m0 / 1440 + 2457000, format='jd', scale='tdb').iso],
                                 linear_btjd=base, quadratic_btjd=clock_time(quad['coefficients_min'], 2 * cyc), mode0_map_btjd=base + m0 / 1440,
                                 quadratic_minus_linear_min=(clock_time(quad['coefficients_min'], 2 * cyc) - base) * 1440, mode0_map_minus_linear_min=m0,
                                 mode0_draws16_minus_linear_min=off(late, spread[0]), mode0_draws50_minus_linear_min=off(late, spread[1]),
                                 mode0_draws84_minus_linear_min=off(late, spread[2]), mode0_archive_anchored_btjd=base + an / 1440, mode0_archive_anchored_minus_linear_min=an))
    forecast = forecast[forecast.date_tdb.str[:4].isin(['2027', '2028', '2029'])].reset_index(drop=True)
    probe = np.array([5307, 6301, 7303])
    exact = minima(p, 2 * probe)[0]
    interp = clock_time(lin, 2 * probe) + CubicSpline(knots, curve.mode0_minus_linear_min)(probe) / 1440
    ias = minima(p, 2 * probe, True)[0]

    fine = np.arange(0, 3600, 4)
    line = CubicSpline(knots, curve.mode0_minus_linear_min)(fine)
    chart = pd.concat([
        pd.DataFrame(dict(btjd=events.t_mid_btjd, primary_oc_min=events.linear_oc_min.where(events.secondary == 0), err_min=events.err_min,
                          secondary_oc_min=events.linear_oc_min.where(events.secondary == 1))),
        pd.DataFrame(dict(btjd=clock_time(lin, 2 * fine) + line / 1440, mode0_oc_min=line))], ignore_index=True)[
        ['btjd', 'primary_oc_min', 'err_min', 'secondary_oc_min', 'mode0_oc_min']].round(6)

    rvs = pd.read_csv(R / 'rvs_epochs.csv')
    assert len(rvs) == 7 and (~rvs.rv_validity_flag.astype(bool)).all()
    stats = dict(scores=scores, controls=controls, plain_linear_clock=linear, plain_quadratic_clock=quad, no_orbit_sky=flat, independent_phase=independent_phase(p),
                 rvs=dict(epochs=len(rvs), valid=int(rvs.rv_validity_flag.astype(bool).sum())),
                 whfast_vs_ias15_s=np.max(abs(ias - exact)) * 86400, interpolation_error_s=np.max(abs(interp - exact)) * 86400,
                 forecast_eclipsing_fraction=np.mean([(s < 1.2).all() for _, s in runs]), separation_over_mass_sum_end_2029=sep[-1])
    return stats, dict(events=events, sky=sky, curve=curve, forecast=forecast, chart=chart, archive_test=old.drop(columns=['source', 'method', 'type_published']))


def plain(x):
    if isinstance(x, dict):
        return {k: plain(v) for k, v in x.items()}
    if isinstance(x, (list, tuple, np.ndarray)):
        return [plain(v) for v in x]
    return x.item() if isinstance(x, np.generic) else x


if __name__ == '__main__':
    stats, tables = compute()
    (R / 'results.json').write_text(json.dumps(plain(stats), indent=2, allow_nan=False) + '\n', newline='\n')
    for k, t in tables.items():
        t.to_csv(R / (k + '.csv'), index=False, lineterminator='\n')
