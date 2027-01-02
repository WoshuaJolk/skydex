"""Recompute every headline number from the measurements, saved draws and saved control fits. No sampling."""
import json
from pathlib import Path
import numpy as np
import pandas as pd
from astropy.time import Time
import fit_triple as f

R = Path(__file__).resolve().parent
KMS = 149597870.7 / 86400
LIGHT = 499.004784 / 86400   # days per AU
LAST = 254                   # last primary cycle with a forecast, end of 2029
N_DRAWS = 64                 # posterior draws per ensemble in the forecast spread
IX = f.IX


def predict(p, halfcycles, gr=True):
    """The fit's own eclipse integration for any half-cycles: times (days from T, no clock terms) and separations (solar radii)."""
    keep = {k: getattr(f, k) for k in ('tg', 'u', 'v', 'cycles', 'sec', 'obs', 'GM_C2')}
    h = np.asarray(halfcycles)
    try:
        f.tg, f.u, f.v = np.array([]), np.array([]), np.array([])
        f.cycles, f.sec, f.obs = h, h % 2, np.zeros(len(h))
        f.GM_C2 = f.GM_C2 if gr else 0.
        return f.orbit(p)[1:]
    finally:
        for k, x in keep.items():
            setattr(f, k, x)


def vector(d):
    """Sampled parameters from a saved draw. Angles go back into the prior's ranges, because the run stored them unwrapped."""
    p = np.array([d[k] for k in f.names], float)
    for k, low in (('Omega_fold', 197.), ('lambda_mid', -6.), ('dnode', -180.)):
        p[IX[k]] = low + (p[IX[k]] - low) % 360
    return p


def count(h):
    """Cycle number, with the secondary at its own phase, as in the fit."""
    h = np.asarray(h)
    return h // 2 + (h % 2) * f.PHASE


def terms(h):
    h = np.asarray(h)
    return np.c_[np.ones(len(h)), count(h) - f.shape, h % 2]


def plain_fit(y, X=None):
    """Least squares with the formal errors only. Minutes in, chi-square, rms (s), coefficients and residuals out."""
    X = f.norm_t if X is None else X
    w = 1 / f.errt
    b = np.linalg.lstsq(X * w[:, None], y * w, rcond=None)[0]
    r = y - X @ b
    return dict(chi2=float(np.sum((r * w)**2)), rms_s=float(60 * np.mean(r * r)**.5), coefficients=b.tolist()), r


def flat(y):
    """A prediction (minutes) with its own best clock removed."""
    return plain_fit(y)[1]


# ---- Light travel time only: two fixed Kepler orbits, no perturbation of the pair by the outer star ----
def kepler(t, po, e, w, i, node, M0, t0, a):
    """Relative position (north, east, receding) in AU. Angles in radians, mean longitude minus w equals M0 at t0."""
    M = M0 + 2 * np.pi * (np.asarray(t) - t0) / po
    E = M + e * np.sin(M)
    for _ in range(12):
        E -= (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    x, y = a * (np.cos(E) - e), a * np.sqrt(1 - e * e) * np.sin(E)
    X, Y = x * np.cos(w) - y * np.sin(w), x * np.sin(w) + y * np.cos(w)
    return np.array([X * np.cos(node) - Y * np.sin(node) * np.cos(i), X * np.sin(node) + Y * np.cos(node) * np.cos(i), Y * np.sin(i)])


def ltte_orbit(p, gr=True, halfcycles=None):
    """Same parameters, light shares and relativistic term as the fit, but both orbits stay fixed. Separations are constant."""
    a, b, c = p[:3]
    M = a + b + c
    beta, node, _ = f.sky_node(p)
    po, e, w, _, M0 = f.elements(p)
    io, dn, ii = [np.radians(p[IX[k]]) for k in ('i_out', 'dnode', 'i_in')]
    node = np.radians(node)
    ei, wi = f.inner(p)
    outer = lambda t: kepler(t, po, e, np.radians(w), io, node, M0, f.TMID, (M * (po / 365.2568983)**2)**(1 / 3))
    fE = -np.pi / 2 - wi
    E0 = 2 * np.arctan(np.sqrt((1 - ei) / (1 + ei)) * np.tan(fE / 2))
    near = kepler(f.tg, f.P, ei, wi, ii, node + dn, E0 - ei * np.sin(E0), f.T, ((a + b) * (f.P / 365.2568983)**2)**(1 / 3))
    far = outer(f.tg)
    AB = -c / M * far
    fb = (1 - beta) * p[IX['fB_in']]
    photo = (1 - beta - fb) * (AB - b / (a + b) * near) + fb * (AB + a / (a + b) * near) + beta * (a + b) / M * far
    sky = f.v * photo[0] + f.u * photo[1]
    h = f.cycles if halfcycles is None else np.asarray(halfcycles)
    t = count(h) * f.P
    mids = t - c / M * outer(f.T + t)[2] * LIGHT
    if gr:
        rate = 6 * np.pi * f.GM_C2 * (a + b) / ((a + b) * (f.P / 365.2568983)**2)**(1 / 3) / (1 - ei * ei) / f.P
        g = np.where(h % 2 == 1, .5, -.5) * np.pi - wi
        mids = mids - f.P / (2 * np.pi) * (1 - ei * ei)**1.5 / (1 + ei * np.cos(g))**2 * rate * t
    return sky, mids, np.zeros(len(h))


def split(p, sky, mids, sep):
    """ln L of times, sky and depths, and ln prior. The sum is the quantity the sampler used."""
    jit = [p[IX[k]] for k in ('jitter_min', 'sector_min', 'split_min')]
    ct, chi, mt, _ = f.timing_cost(mids, *jit)
    ca, chi_a, _, _, res = f.astro_cost(sky, p)
    prior = f.log_prior(p)
    depth = f.depth_term(sep, p)
    y = (f.obs - f.T - mids) * 1440
    plain = plain_fit(y)[0]
    L = -.5 * (ct + ca) + depth
    return dict(P_out=float(np.exp(p[IX['lnP_out']])), lnL_timing=-.5 * ct, lnL_sky=-.5 * ca, lnL_depth=depth, lnL=L, ln_prior=prior, lnP=L + prior,
                timing_chi2=plain['chi2'], timing_rms_s=plain['rms_s'], timing_chi2_model_weighted=chi, sky_chi2=chi_a, sky_rms_mas=res.std(),
                jitter_min=jit[0], sector_min=jit[1], split_min=jit[2]), y, res


def nbody(p, gr=True):
    keep = f.GM_C2
    try:
        f.GM_C2 = keep if gr else 0.
        return f.orbit(p)
    finally:
        f.GM_C2 = keep


def straight_clock(p):
    """No third star in the timing at all. The sky orbit and the other parameters stay."""
    sky = f.orbit(p)[0]
    return sky, count(f.cycles) * f.P, np.zeros(len(f.cycles))


def timing_scan(periods, e_grid=np.arange(0, .86, .05), phases=48):
    """Best light-travel-time curve of ANY size and direction for each outer period, eclipse times only, formal errors.
    'one' has one eclipse period, 'two' lets primary and secondary have different periods (steady apsidal motion)."""
    t = f.obs
    w = 1 / f.errt
    y = (t - f.T - count(f.cycles) * f.P) * 1440 * w
    n = count(f.cycles) - f.shape
    out = []
    for po in periods:
        best = dict(one=np.inf, two=np.inf)
        for e in e_grid:
            M = 2 * np.pi * ((t - f.TMID) / po - np.arange(phases)[:, None] / phases)
            E = M + e * np.sin(M)
            for _ in range(10):
                E -= (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
            c, s = np.cos(E) - e, np.sin(E)
            for key, X in (('one', f.norm_t), ('two', np.c_[f.norm_t, n * f.sec])):
                Q = np.linalg.qr(X * w[:, None])[0]
                z = y - Q @ (Q.T @ y)
                a, b = [(k * w) - (k * w) @ Q @ Q.T for k in (c, s)]
                aa, bb, ab, az, bz = (a * a).sum(1), (b * b).sum(1), (a * b).sum(1), a @ z, b @ z
                gain = (bb * az**2 - 2 * ab * az * bz + aa * bz**2) / (aa * bb - ab**2)
                best[key] = min(best[key], z @ z - gain.max())
        out.append((po, best['one'], best['two']))
    return pd.DataFrame(out, columns=['P_out', 'chi2_one_period', 'chi2_two_periods'])


def velocities(p, t):
    """Receding velocities (km/s) of A, B, C and of the pair's centre."""
    t = np.asarray(t)
    out = np.empty((len(t), 4))
    a, b, c = p[:3]
    _, node, _ = f.sky_node(p)
    po, e, w, _, M0 = f.elements(p)
    io, dn, ii = [np.radians(p[IX[k]]) for k in ('i_out', 'dnode', 'i_in')]
    ei, wi = f.inner(p)
    for side in (-1, 1):
        s = f.rebound.Simulation()
        s.units = ('day', 'AU', 'Msun')
        s.add(m=a)
        s.add(m=b, e=ei, omega=wi, P=f.P, inc=ii, Omega=np.radians(node) + dn, f=-np.pi / 2 - wi)
        s.add(m=c, P=po, e=e, inc=io, Omega=np.radians(node), omega=np.radians(w), M=M0 + 2 * np.pi * (f.T - f.TMID) / po)
        s.move_to_com()
        s.dt = side * .1
        ids = np.flatnonzero((t - f.T) * side >= 0)
        for k in ids[np.argsort(abs(t[ids] - f.T))]:
            s.integrate(t[k] - f.T)
            A, B, C = [q.vz * KMS for q in s.particles]
            out[k] = A, B, C, (a * A + b * B) / (a + b)
    return out.T


def rv_audit(p):
    rv = pd.read_csv(R / 'rvs_check.csv')
    assert len(rv) == 20 and int(rv.valid.sum()) == 1
    y, e = rv.radial_velocity.values, rv.radial_velocity_error.values

    def offset(pred):
        w = 1 / e**2
        m = np.sum(w * (y - pred)) / w.sum()
        return dict(chi2=float(np.sum(w * (y - pred - m)**2)), rms_km_s=float(np.std(y - pred - m)), offset_km_s=float(m))
    names = ['star_A', 'star_B', 'star_C', 'pair_centre']
    v = velocities(p, rv.btjd_tdb.values)
    out = dict(epochs=20, valid=1, constant=offset(0 * y), **{k: offset(x) for k, x in zip(names, v)})
    for k, x in zip(names, v):
        rv['map_' + k] = x
    out['spread_km_s'] = float(np.ptp(y))
    out['predicted_star_A_range_km_s'] = float(np.ptp(v[0]))
    out['predicted_pair_centre_range_km_s'] = float(np.ptp(v[3]))
    return out, rv


def sample(i, n=N_DRAWS):
    c = pd.read_csv(R / f'draws{i}.csv')
    return c.iloc[np.linspace(0, len(c) - 1, n, dtype=int)]


def compute():
    f.setup(R)
    diag = json.loads((R / 'diagnostics.json').read_text())
    saved = json.loads((R / 'controls.json').read_text())
    full = vector
    maps = [full(diag['modes'][i]['MAP']) for i in '01']
    for i, p in enumerate(maps):
        assert abs(f.posterior(p)[0] - diag['modes'][str(i)]['MAP_logp']) < 1e-6
    p = maps[0]
    S = {}
    S['triple_map_0'], y_triple, al = split(p, *nbody(p))
    S['triple_map_1'] = split(maps[1], *nbody(maps[1]))[0]
    S['triple_no_relativity_same_orbit'] = split(p, *nbody(p, False))[0]
    S['triple_polished'] = split(full(saved['triple_polished']), *nbody(full(saved['triple_polished'])))[0]
    q = full(saved['triple_no_relativity'])
    S['triple_no_relativity_refitted'] = split(q, *nbody(q, False))[0]
    S['ltte_same_orbit'] = split(p, *ltte_orbit(p))[0]
    q = full(saved['ltte_only'])
    S['ltte_refitted'] = split(q, *ltte_orbit(q))[0]
    q = full(saved['linear_clock'])
    S['linear_clock'] = split(q, *straight_clock(q))[0]
    S['mirror_best_draw'] = split(full(saved['mirror_best_draw']), *nbody(full(saved['mirror_best_draw'])))[0]
    beta = {k: float(f.sky_node(q)[0]) for k, q in (('map_0', p), ('mirror_best_draw', full(saved['mirror_best_draw'])))}
    beta['dwarf_rule_map_0'] = float(p[2]**4 / (p[:3]**4).sum())

    # Clocks with formal errors only
    raw = (f.obs - f.T - count(f.cycles) * f.P) * 1440
    line, lin_r = plain_fit(raw)
    two = plain_fit(raw, np.c_[f.norm_t, (count(f.cycles) - f.shape) * f.sec])[0]
    scan = pd.read_csv(R / 'ltte_scan.csv')
    best = scan.loc[[scan.chi2_one_period.idxmin(), scan.chi2_two_periods.idxmin()]]
    again = timing_scan(best.P_out.values)
    assert np.allclose(again, best, rtol=1e-6)
    clocks = dict(linear=line, two_periods=two, period_d=f.P + line['coefficients'][1] / 1440,
                  ltte_any_orbit=dict(P_out=float(best.P_out.iloc[0]), chi2=float(best.chi2_one_period.iloc[0])),
                  ltte_any_orbit_two_periods=dict(P_out=float(best.P_out.iloc[1]), chi2=float(best.chi2_two_periods.iloc[1])))

    # Size of each effect at the measured eclipses, with its own best clock removed
    with_gr, without = nbody(p)[1], nbody(p, False)[1]
    lt, newton = ltte_orbit(p, False)[1], count(f.cycles) * f.P
    parts = dict(light_travel=(lt - newton) * 1440, dynamical=(without - lt) * 1440, relativity=(with_gr - without) * 1440)
    parts = {k: flat(x) for k, x in parts.items()}
    size = {k: dict(peak_to_peak_s=60 * np.ptp(x), rms_s=60 * x.std()) for k, x in parts.items()}

    events = pd.read_csv(R / 'eclipses.csv')[['t_mid_btjd', 't_err_d', 'depth', 'depth_err', 'secondary', 'sector', 'halfcycle']].sort_values('halfcycle').reset_index(drop=True)
    events['err_min'] = f.errt
    events['linear_oc_min'] = lin_r
    events['triple_residual_min'] = plain_fit(y_triple)[1]
    q = full(saved['ltte_only'])
    events['ltte_refitted_residual_min'] = plain_fit((f.obs - f.T - ltte_orbit(q)[1]) * 1440)[1]
    for k, x in parts.items():
        events[k + '_min'] = x
    events['separation_Rsun'] = nbody(p)[2]
    gaia = pd.read_csv(R / 'gaia_transits.csv')
    l = p[IX['AL_jitter_mas']]
    X = np.c_[f.D, f.pf] / np.sqrt(f.err**2 + l * l)[:, None]
    none = f.y - np.c_[f.D, f.pf] @ np.linalg.lstsq(X, f.y / np.sqrt(f.err**2 + l * l), rcond=None)[0]
    sky = pd.DataFrame(dict(transit_id=gaia.transit_id, btjd=f.tg, err=f.err, no_orbit_residual_mas=none, triple_residual_mas=al))

    # Calendar: the best clock of the best draw, and each other draw with its own stored clock terms
    h = np.arange(-2, 2 * LAST + 2)
    clock = lambda b: (terms(h) @ b) / 1440
    lin = f.T + count(h) * f.P + clock(line['coefficients'])
    mean = f.timing_cost(nbody(p)[1], *[p[IX[k]] for k in ('jitter_min', 'sector_min', 'split_min')])[2]
    mids, sep = predict(p, h)
    best_t = f.T + mids + clock(mean)
    curve = pd.DataFrame(dict(halfcycle=h, secondary=h % 2, linear_btjd=lin, triple_btjd=best_t, triple_minus_linear_min=(best_t - lin) * 1440, separation_Rsun=sep))
    date = Time(best_t + 2457000, format='jd', scale='tdb').iso
    keep = (h % 2 == 0) & np.isin([x[:4] for x in date], ['2027', '2028', '2029'])
    hp = h[keep]
    draws, seps = [], []
    for i in range(2):
        for _, r in sample(i).iterrows():
            a, s = predict(vector(r), hp)
            draws.append(r.T0_btjd + a + count(hp) * (r.P_in - f.P))
            seps.append(s / (r.M_A + r.M_B))
    forecast = curve[keep].reset_index(drop=True)
    forecast.insert(0, 'cycle', hp // 2)
    forecast.insert(1, 'date_tdb', [x[:16] for x in date[keep]])
    forecast = forecast.drop(columns=['halfcycle', 'secondary']).rename(columns=dict(triple_btjd='map_btjd', triple_minus_linear_min='map_minus_linear_min', separation_Rsun='map_separation_Rsun'))
    for k, x in zip((16, 50, 84), np.percentile((np.array(draws) - forecast.linear_btjd.values) * 1440, [16, 50, 84], axis=0)):
        forecast[f'draws{k}_minus_linear_min'] = x
    limit = dict(map_first=float(forecast.map_separation_Rsun.iloc[0]), map_last=float(forecast.map_separation_Rsun.iloc[-1]),
                 largest_over_mass_sum=float(np.max(seps)), measured_max=float(events.separation_Rsun.max()))

    grid = curve[curve.triple_btjd <= 3700]
    blank = lambda s, k: s.where(events.secondary == k)
    chart = pd.concat([
        pd.DataFrame(dict(btjd=events.t_mid_btjd, primary_oc_min=blank(events.linear_oc_min, 0), secondary_oc_min=blank(events.linear_oc_min, 1), err_min=events.err_min)),
        pd.DataFrame(dict(btjd=grid.triple_btjd, triple_primary_min=grid.triple_minus_linear_min.where(grid.secondary == 0),
                          triple_secondary_min=grid.triple_minus_linear_min.where(grid.secondary == 1)))], ignore_index=True)[
        ['btjd', 'primary_oc_min', 'secondary_oc_min', 'err_min', 'triple_primary_min', 'triple_secondary_min']].round(6)

    rvs, vel = rv_audit(p)
    mids_ias = f.orbit(p, True)[1]
    stats = dict(scores=S, beta_G=beta, clocks=clocks, effect_size=size, rvs=rvs, separation=limit,
                 whfast_vs_ias15_s=float(86400 * abs(mids_ias - with_gr).max()),
                 primary_forecast_rows=len(forecast), sky_rms_no_orbit_mas=float(none.std()))
    return stats, dict(events=events, sky=sky, velocities=vel, forecast=forecast, curve=curve, chart=chart)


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
