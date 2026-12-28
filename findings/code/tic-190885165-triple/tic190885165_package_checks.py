"""Calculations made after the fit: velocity and timing tests, astrometry, masses, stability and the forecast for 2027.

Reads the tables of this folder and writes results.json, stability.csv, forecast_eclipses.csv and forecast_velocities.csv
(all with the prefix tic190885165_). With --profile it writes node_profile.csv instead: the best fit for other directions of
the inner orbit, which the chain never visited. With --period it writes mean_period.csv and period_check.json: the average outer
period of the integrated orbits against the starting value `po`. Needs numpy, scipy, pandas and rebound==4.4.10. Takes 5 to 20 minutes on 8 processes."""
import importlib.util, json, math, multiprocessing as mp, pathlib, sys

sys.dont_write_bytecode = True
import numpy as np, pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
PRE = "tic190885165_"
_sp = importlib.util.spec_from_file_location("fit", HERE / f"{PRE}run.py")
fit = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(fit)
fit.use(HERE)
table = lambda n: pd.read_csv(HERE / f"{PRE}{n}.csv")
GM, AU_KMS, AU_S, RSUN = 2.9591220828559e-4, 1731.45684, 499.004784, 0.00465047
NODES = ("prograde", "retrograde")
gaia = table("gaia_nss_orbit").iloc[0]
P_IN, T0 = 3.2984184, fit.T
P_G, E_G, W_G, TP_G = gaia.period, gaia.eccentricity, math.radians(gaia.arg_periastron), gaia.t_periastron + 936.875
YEARS = 5000


def kepler(t, p, e, tp):
    """cos and sin of the eccentric anomaly"""
    m = 2 * np.pi * (np.asarray(t, float) - tp) / p
    E = m.copy()
    for _ in range(40):
        E = m + e * np.sin(E)
    return np.cos(E), np.sin(E)


def rv_shape(t, p=P_G, e=E_G, w=W_G, tp=TP_G):
    c, s = kepler(t, p, e, tp)
    return ((c - e) * math.cos(w) - math.sqrt(1 - e * e) * s * math.sin(w)) / (1 - e * c) + e * math.cos(w)


def delay_shape(t, p=P_G, e=E_G, w=W_G, tp=TP_G):
    c, s = kepler(t, p, e, tp)
    return (c - e) * math.sin(w) + math.sqrt(1 - e * e) * s * math.cos(w)


def lsq(A, y):
    q = np.linalg.lstsq(A, y, rcond=None)[0]
    r = y - A @ q
    return q, r


# ------------------------------------------------------------------ velocities, without the three-body model
def sb2(t, vb, va, *extra, period=P_IN):
    """Circular orbits of both stars with one mean velocity; optional further columns shared by both stars"""
    s = np.sin(2 * np.pi * (t - T0) / period)
    o = np.ones(len(t))
    A = np.column_stack([np.tile(o, 2), np.r_[s, 0 * s], np.r_[0 * s, -s], *(np.tile(x, 2) for x in extra)])
    q, r = lsq(A, np.r_[vb, va])
    cov = np.linalg.inv(A.T @ A) * (r @ r) / (len(r) - A.shape[1])
    return q, np.sqrt(np.diag(cov)), float(np.sqrt(np.mean(r * r)))


def assign(t, x, y):
    """Give the two peaks to stars B and A by the phase of the eclipses"""
    up = np.sin(2 * np.pi * (t - T0) / P_IN) > 0
    return np.where(up == (x > y), x, y), np.where(up == (x > y), y, x)


def velocity_tests():
    t, vb, va = fit.tr, fit.bobs, fit.aobs
    q0, _, r0 = sb2(t, vb, va)
    q, e, r = sb2(t, vb, va, rv_shape(t))
    n = len(t)
    drop = [sb2(np.delete(t, i), np.delete(vb, i), np.delete(va, i), rv_shape(np.delete(t, i)))[0][3] for i in range(n)]
    season = sb2(t, vb, va, (t > -1000).astype(float))
    good = close = 0
    for f in np.arange(1000) / 1000:
        q_, _, r_ = sb2(t, vb, va, rv_shape(t, tp=TP_G + f * P_G))
        good += r_ <= r
        close += r_ <= r and 3 <= abs(q_[3]) <= 5
    s = table("rv_skinner")
    sb, sa = assign(s.btjd.to_numpy(), s.primary_kms.to_numpy(), s.secondary_kms.to_numpy())
    k0, k1 = sb2(s.btjd.to_numpy(), sb, sa), sb2(s.btjd.to_numpy(), sb, sa, rv_shape(s.btjd.to_numpy()))
    KB, KA = q[1], q[2]
    m3 = lambda k: 1e-7 * 1.036149 * P_IN * (KA + KB) ** 2 * k
    # Separation of the two velocity peaks against the two trial periods; the sign is not used
    gap = np.abs(vb - va)
    half = {}
    for name, p in (("full", P_IN), ("half", P_IN / 2)):
        s_ = np.abs(np.sin(2 * np.pi * (t - T0) / p))[:, None]
        half[name] = float(np.sqrt(np.mean(lsq(s_, gap)[1] ** 2)))
    a_phot = gaia.semi_major_axis / gaia.parallax
    k_pred = 2 * math.pi * a_phot * math.sin(math.radians(gaia.inclination)) / P_G / math.sqrt(1 - E_G**2) * AU_KMS
    return dict(n=n, rms_without=r0, rms_with=r, K_pair=q[3], K_pair_err=e[3], K_A=KA, K_B=KB, K_err=e[1], gamma=q[0], K_pair_from_gaia=k_pred, m_A_sin3i=m3(KB), m_B_sin3i=m3(KA), drop_one=[min(drop), max(drop)],
                season_offset_rms=season[2], phases_as_good=good / 1000, phases_as_good_and_3_to_5=close / 1000, skinner=dict(n=len(s), rms_without=k0[2], rms_with=k1[2], K_pair=k1[0][3]), peak_gap_rms=half)  # fmt: skip


def third_mass(m_pair, a_au=None, k=None):
    """Mass of star C from the size of the pair's orbit (AU) or its velocity amplitude (km/s)"""
    if k is not None:
        a_au = k / AU_KMS * P_G * math.sqrt(1 - E_G**2) / 2 / math.pi / math.sin(math.radians(gaia.inclination))
    from scipy.optimize import brentq

    return brentq(lambda m: (GM * (P_G / 2 / math.pi) ** 2) ** (1 / 3) * m / (m_pair + m) ** (2 / 3) - a_au, 0.001, 2)


# ------------------------------------------------------------------ eclipse times and Gaia transits, without the three-body model
def timing_tests():
    ev = pd.read_csv(HERE / f"{PRE}events.csv")
    out = {}
    for lab, d in ev.groupby("product"):
        t, y, n = d.btjd.to_numpy(), d.oc_min.to_numpy(), d.halfcycle.to_numpy() / 2
        A = np.column_stack([np.ones(len(t)), n, d.primary])
        q0, r0 = lsq(A, y)
        fits = [lsq(np.column_stack([A, delay_shape(t, tp=TP_G + f * P_G)]), y) for f in np.arange(1000) / 1000]
        rms = np.array([np.sqrt(np.mean(r * r)) for _, r in fits])
        out[lab] = dict(n=len(t), sectors=sorted(int(s) for s in d.sector.unique()), rms_without=float(np.sqrt(np.mean(r0**2))), rms_with=float(rms[0]), amplitude_min=float(fits[0][0][3]), period_d=P_IN + float(fits[0][0][1]) / 1440, phases_as_good=float(np.mean(rms <= rms[0] + 1e-12)))
    return out


def astrometry():
    g = table("gaia_transits")
    t, a = g.btjd.to_numpy(), np.radians(g.scan_angle_deg.to_numpy())
    y = (t - 936.875) / 365.25
    S, K = np.sin(a), np.cos(a)
    base = np.column_stack([S, K, y * S, y * K, g.parallax_factor])
    c, s = kepler(t, P_G, E_G, TP_G)
    X, Y = c - E_G, math.sqrt(1 - E_G**2) * s
    z = g.along_scan_mas.to_numpy()
    _, r0 = lsq(base, z)
    q, r1 = lsq(np.column_stack([base, X * K, X * S, Y * K, Y * S]), z)
    A, B, F, G = q[5:]
    u, v = (A * A + B * B + F * F + G * G) / 2, A * G - B * F
    size = math.sqrt(u + math.sqrt(u * u - v * v))
    return dict(n=len(t), rms_without=float(np.sqrt(np.mean(r0**2))), rms_with=float(np.sqrt(np.mean(r1**2))), size_mas=size, inclination_deg=math.degrees(math.acos(v / size**2)), parallax_mas=float(q[4]))


# ------------------------------------------------------------------ quantities derived from posterior draws
def derived(p):
    """Further quantities from an array of draws (rows) in the order of the fit"""
    ma, mb, mc, pin, dt, inc, node, po, e, io = np.asarray(p)[:, :10].T
    m = ma + mb + mc
    ci = lambda x: np.cos(np.radians(x))
    si = lambda x: np.sin(np.radians(x))
    ao, ai = np.cbrt(GM * m * (po / 2 / np.pi) ** 2), np.cbrt(GM * (ma + mb) * (pin / 2 / np.pi) ** 2)
    k = 2 * np.pi * ao * mc / m * si(io) / po / np.sqrt(1 - e * e) * AU_KMS
    return dict(m_pair=ma + mb, m_total=m, q_ba=mb / ma, tilt_deg=np.degrees(np.arccos(np.clip(ci(inc) * ci(io) + si(inc) * si(io) * ci(node), -1, 1))), a_out_au=ao, a_in_rsun=ai / RSUN, size_ratio=ao / ai, period_ratio=po / pin,
                K_pair_kms=k, K_c_kms=k * (ma + mb) / mc, delay_s=ao * mc / m * si(io) * AU_S, K_A_kms=2 * np.pi * ai * mb / (ma + mb) * si(inc) / pin * AU_KMS, K_B_kms=2 * np.pi * ai * ma / (ma + mb) * si(inc) / pin * AU_KMS,
                over_stability_limit=ao / ai / (2.8 / (1 - e) * ((1 + mc / (ma + mb)) * (1 + e) / np.sqrt(1 - e)) ** 0.4), mc_mjup=mc * 1047.57)  # fmt: skip


def linearised(p):
    """Errors from the curvature at the best sampled point, with the orientation of the inner orbit and the jitter held fixed.
    The chain is slow; this asks only whether its widths have the right size."""
    free = [i for i in range(13) if fit.names[i] not in ("iin", "node")]
    v = np.sqrt(fit.err**2 + p[13] ** 2)

    def res(x):
        mid, sep, pred, al = fit.model(x)
        return np.r_[(mid - fit.times) * 1440 / v, ((pred - [fit.bobs, fit.aobs]) / fit.RV_ERR).ravel(), (x[7] - 227.33) / 0.34, (x[8] - 0.103) / 0.046, (x[9] - 94.22) / 1.25, (x[10] - 248.5) / 8, (al - 0.87636) / 0.02, x[11] / 0.02]

    step = dict(ma=1e-3, mb=1e-3, mc=1e-3, pin=2e-6, t_offset_min=0.05, po=0.05, ecc=5e-3, iout=0.2, mean_long_deg=1, beta_G=1e-3, gamma=0.05)
    J = []
    for i in free:
        h = np.zeros(14)
        h[i] = step[fit.names[i]]
        J.append((res(p + h) - res(p - h)) / 2 / h[i])
    J = np.array(J).T
    return dict(zip([fit.names[i] for i in free], np.sqrt(np.diag(np.linalg.inv(J.T @ J))).tolist()))


# ------------------------------------------------------------------ N-body: stability and forecast
def _load():
    fit.use(HERE)


def stability(job):
    """Point masses under Newtonian gravity for 5000 years; the elements are recorded at 5000 random dates"""
    mode, k, p = job
    s, _ = fit.system(np.array(p))
    s.dt = p[3] / 25
    e0 = s.energy()
    a = []
    for t in np.sort(np.random.default_rng(k).uniform(0, YEARS * 365.25, 5000)):
        s.integrate(t, exact_finish_time=0)
        s.synchronize()
        i, o = s.particles[1].orbit(primary=s.particles[0]), s.particles[2].orbit(primary=s.com(0, 2))
        a.append((i.a, i.e, o.a, o.e, o.a * (1 - o.e) / i.a / (1 + i.e)))
    a = np.array(a)
    lo, hi = a.min(0), a.max(0)
    return dict(mode=mode, draw=k, years=s.t / 365.25, a_in_spread=(hi[0] - lo[0]) / a[:, 0].mean(), max_e_in=hi[1], a_out_spread=(hi[2] - lo[2]) / a[:, 2].mean(), min_e_out=lo[3], max_e_out=hi[3], smallest_gap_ratio=lo[4], energy_error=abs(s.energy() / e0 - 1))


def best_at_node(node):
    """Best ln(posterior) found with the node difference held at one value: a grid of inner inclinations, then a simplex search"""
    from scipy.optimize import minimize

    def recentre(p):
        p = p.copy()
        for _ in range(3):
            try:
                mid, sep, _, _ = fit.model(p)
            except ValueError:
                return None, 99.0
            a, b = np.polyfit(fit.cycles / 2, mid - fit.times, 1)
            p[3] -= a
            p[4] -= b * 1440
        return p, float(sep.max())

    tried = []
    for inc in np.arange(84.5, 96, 0.5):
        p = fit.start.copy()
        p[[0, 1, 2, 5, 6, 13]] = 0.348, 0.334, 0.093, inc, node, 0.4
        q, sep = recentre(p)
        if q is not None:
            tried.append((fit.lp(q), sep, inc, q))
    if not tried:
        return dict(node_deg=node, visible_start=False)
    good = max(tried, key=lambda x: x[0])
    row = dict(node_deg=node, visible_start=bool(np.isfinite(good[0])), smallest_max_separation_rsun=min(x[1] for x in tried))
    if not np.isfinite(good[0]):
        return row
    free = [i for i in range(14) if i != 6]
    unit = np.array([0.003, 0.003, 0.004, 5e-6, 0.2, 0.5, 1, 0.2, 0.03, 0.8, 4, 0.004, 0.2, 0.1])[free]

    def f(x):
        p = good[3].copy()
        p[free] += x * unit
        v = -fit.lp(p)
        return v if np.isfinite(v) else 1e6

    x = np.zeros(len(free))
    for _ in range(3):
        simplex = np.vstack([x, x + np.eye(len(free))])
        x = minimize(f, x, method="Nelder-Mead", options=dict(maxfev=1200, xatol=1e-3, fatol=1e-3, initial_simplex=simplex, adaptive=True)).x
    p = good[3].copy()
    p[free] += x * unit
    return row | dict(ln_posterior=-f(x), tilt_deg=float(derived(p[None])["tilt_deg"][0]), **{n: p[i] for i, n in enumerate(fit.names) if n != "node"})


def profile():
    with mp.Pool(8, initializer=_load) as pool:
        rows = pool.map(best_at_node, [float(x) for x in range(-80, 270, 10)], chunksize=1)
    pd.DataFrame(rows).to_csv(HERE / f"{PRE}node_profile.csv", index=False, float_format="%.9g", lineterminator="\n")
    print(pd.DataFrame(rows)[["node_deg", "visible_start", "smallest_max_separation_rsun", "ln_posterior", "tilt_deg", "iin", "mc"]].to_string())


HALF = np.arange(1633, 1855)  # half cycles that cover the year 2027
DAYS = np.arange(4406.5, 4772.0)  # 2027-01-01 to 2028-01-01, 0 h (BTJD)


def predict(p):
    p = np.asarray(p)
    s, ep = fit.system(p)
    v = fit.velocities(s, ep, DAYS, p[12])
    s, ep = fit.system(p)
    return fit.eclipses(s, ep, p, HALF)[0], (p[1] * v[0] + p[0] * v[1]) / (p[0] + p[1])



def mean_period(p):
    """Average outer period: a Kepler curve fitted to the integrated velocity of the pair from the reference eclipse to the end
    of 2027. The starting period `po` is that of the two-body orbit that touches the path at the first moment; it differs."""
    from scipy.optimize import least_squares

    p = np.asarray(p)
    s, ep = fit.system(p)
    t = np.linspace(ep, DAYS[-1], 300)
    v = fit.velocities(s, ep, t, 0.0)
    v = (p[1] * v[0] + p[0] * v[1]) / (p[0] + p[1])
    tp = ep - p[7] * ((ep - fit.TP_GAIA) / p[7] + (p[10] - fit.OMEGA_OUT) / 360)
    f = lambda x: x[0] * rv_shape(t, x[1], x[2], x[3], x[4]) + x[5] - v
    r = least_squares(f, [-3.9, p[7] - 0.25, p[8], math.radians(fit.OMEGA_OUT), tp, 0], x_scale=[1, 0.1, 0.01, 0.1, 3, 0.1])
    s, ep = fit.system(p)
    w = fit.velocities(s, ep, DAYS, p[12])
    return r.x[1], float(np.sqrt(np.mean(r.fun**2))), (p[1] * w[0] + p[0] * w[1]) / (p[0] + p[1])


def period_check():
    """How much does it matter that the fit compared the starting period, not the average one, with Gaia's period?
    The draws are weighted again with Gaia's period applied to the average period. Rough: few draws, unconverged chain."""
    X = {m: table(f"draws_{m}")[fit.names].to_numpy() for m in NODES}
    X = np.concatenate([X[m][np.linspace(0, len(X[m]) - 1, 600).astype(int)] for m in NODES])
    with mp.Pool(8, initializer=_load) as pool:
        out = pool.map(mean_period, X.tolist(), chunksize=10)
    pm, rms, vel = (np.array(x) for x in zip(*out))
    w = np.exp(-0.5 * (((pm - 227.33) / 0.34) ** 2 - ((X[:, 7] - 227.33) / 0.34) ** 2))
    w /= w.sum()

    def wq(x):
        o = np.argsort(x)
        return dict(zip(("lo95", "lo68", "median", "hi68", "hi95"), np.interp(np.array(Q) / 100, np.cumsum(w[o]) - w[o] / 2, x[o]).tolist()))

    turn = {}
    for e in json.loads((HERE / f"{PRE}results.json").read_text(encoding="utf-8"))["forecast"]["turning_points"]:
        i = int(round(e["bjd"]["median"] - 2457000 - DAYS[0]))
        a, b = max(0, i - 60), min(len(DAYS), i + 61)
        turn[f"{e['kind']}_{e['date']}"] = DAYS[a + ((1 if e["kind"] == "highest" else -1) * vel[:, a:b]).argmax(1)] + 2457000
    pd.DataFrame(dict(po=X[:, 7], mean_period=pm, rms_kms=rms, mc=X[:, 2], weight=w, **turn)).to_csv(HERE / f"{PRE}mean_period.csv", index=False, float_format="%.8f", lineterminator="\n")
    res = dict(draws=len(X), mean_period_d=band(pm), start_minus_mean_d=band(X[:, 7] - pm), kepler_rms_kms_max=float(rms.max()), effective_draws=float(1 / (w * w).sum()),
               reweighted=dict(mean_period_d=wq(pm), start_period_d=wq(X[:, 7]), mc=wq(X[:, 2]), turning_points={k: wq(x) | dict(date=utc(wq(x)["median"] - 2457000 + 0.0008)[:10], shift_d=wq(x)["median"] - float(np.median(x))) for k, x in turn.items()}))  # fmt: skip
    (HERE / f"{PRE}period_check.json").write_text(json.dumps(res, indent=1), encoding="utf-8", newline="\n")
    print(json.dumps(res, indent=1))


def utc(btjd):
    return str(np.datetime64("2000-01-01T12:00:00") + np.timedelta64(round((btjd + 5455.0) * 86400 - 69.184), "s"))


Q = [2.275, 15.865, 50, 84.135, 97.725]
band = lambda x: dict(zip(("lo95", "lo68", "median", "hi68", "hi95"), np.percentile(x, Q).tolist()))


def main():
    diag = json.loads((HERE / f"{PRE}diagnostics.json").read_text())
    draws = {m: table(f"draws_{m}") for m in NODES}
    X = {m: d[fit.names].to_numpy() for m, d in draws.items()}
    R = dict(velocities=velocity_tests(), timing=timing_tests(), astrometry=astrometry())
    v = R["velocities"]
    pair = v["m_A_sin3i"] + v["m_B_sin3i"]
    R["third_star_without_fit"] = dict(pair_mass=pair, from_light_centre_if_dark=third_mass(pair, a_au=gaia.semi_major_axis / gaia.parallax), from_velocities=third_mass(pair, k=abs(v["K_pair"])),
                                       from_velocities_lo=third_mass(pair, k=abs(v["K_pair"]) - v["K_pair_err"]), from_velocities_hi=third_mass(pair, k=abs(v["K_pair"]) + v["K_pair_err"]))  # fmt: skip
    both = np.concatenate(list(X.values()))
    R["derived"] = {k: {n: band(x) for n, x in derived(p).items()} for k, p in (*X.items(), ("combined", both))}
    R["share_mc_below_0p075"] = float((both[:, 2] < 0.075).mean())
    R["best"] = {}
    for m in NODES:
        p = np.array(diag["modes"][m]["best"])
        mid, sep, pred, al = fit.model(p)
        ref = fit.model(p, True)
        R["best"][m] = dict(chi2_times=float((((mid - fit.times) * 1440) ** 2 / (fit.err**2 + p[13] ** 2)).sum()), rms_times_min=float(np.std((mid - fit.times) * 1440)), chi2_velocities=float((((pred - [fit.bobs, fit.aobs]) / fit.RV_ERR) ** 2).sum()),
                            rms_velocities=float(np.sqrt(np.mean((pred - [fit.bobs, fit.aobs]) ** 2))), light_centre_mas=float(al), max_separation_rsun=float(sep.max()), ias15_difference_s=float(np.abs(mid - ref[0]).max() * 86400), linearised_errors=linearised(p))  # fmt: skip
    pick = {m: np.linspace(0, len(X[m]) - 1, 50).astype(int) for m in NODES}
    fc = {m: np.linspace(0, len(X[m]) - 1, 600).astype(int) for m in NODES}
    with mp.Pool(8, initializer=_load) as pool:
        st = pd.DataFrame(pool.map(stability, [(m, int(k), X[m][k].tolist()) for m in NODES for k in pick[m]], chunksize=2))
        F = {m: pool.map(predict, X[m][fc[m]].tolist(), chunksize=10) for m in NODES}
    st.to_csv(HERE / f"{PRE}stability.csv", index=False, float_format="%.6g", lineterminator="\n")
    R["stability"] = dict(years=YEARS, draws=len(st), a_in_spread_max=st.a_in_spread.max(), a_out_spread_max=st.a_out_spread.max(), max_e_in=st.max_e_in.max(), max_e_out=st.max_e_out.max(), min_e_out=st.min_e_out.min(), smallest_gap_ratio=st.smallest_gap_ratio.min(), energy_error_max=st.energy_error.max(),
                          bound=int(((st.a_in_spread < 0.1) & (st.a_out_spread < 0.1) & (st.max_e_out < 0.6)).sum()))  # fmt: skip
    # Straight line through the TESS times alone
    n = fit.cycles
    w = 1 / np.sqrt(fit.err**2 + np.median(both[:, 13]) ** 2)
    A = np.column_stack([np.ones(len(n)), n / 1000])
    y = (fit.times - T0 - n * P_IN / 2) * 1440
    q = np.linalg.lstsq(A * w[:, None], y * w, rcond=None)[0]
    chi = float((((y - A @ q) * w) ** 2).sum())
    C = np.linalg.inv((A * w[:, None]).T @ (A * w[:, None])) * max(1, chi / (len(n) - 2))
    R["line"] = dict(t0_btjd=T0 + q[0] / 1440, period_d=P_IN + q[1] * 2 / 1000 / 1440, period_err_d=math.sqrt(C[1, 1]) * 2 / 1000 / 1440, t0_err_min=math.sqrt(C[0, 0]), chi2=chi, n=len(n))
    line = T0 + HALF * P_IN / 2 + (q[0] + q[1] * HALF / 1000) / 1440
    line_err = np.sqrt(C[0, 0] + 2 * C[0, 1] * HALF / 1000 + C[1, 1] * (HALF / 1000) ** 2)
    mid = {m: np.array([a for a, _ in F[m]]) for m in NODES}
    mid["combined"] = np.concatenate([mid[m] for m in NODES])
    med = np.median(mid["combined"], 0)
    T = pd.DataFrame(dict(half_cycle=HALF, hidden_star=np.where(HALF % 2 == 0, "A", "B"), utc_barycentric=[utc(t) for t in med], bjd_tdb=np.round(med + 2457000, 6), constant_period_bjd_tdb=np.round(line + 2457000, 6), constant_period_err_min=line_err))
    for m in ("combined", *NODES):
        z = np.percentile((mid[m] - line) * 1440, Q, axis=0)
        for k, r in zip(("lo95", "lo68", "median", "hi68", "hi95"), z):
            T[f"offset_{m}_{k}_min"] = r
    T.to_csv(HERE / f"{PRE}forecast_eclipses.csv", index=False, float_format="%.6f", lineterminator="\n")
    vel = {m: np.array([b for _, b in F[m]]) for m in NODES}
    vel["combined"] = np.concatenate([vel[m] for m in NODES])
    V = pd.DataFrame(dict(date_utc=[utc(t + 0.0008)[:10] for t in DAYS], bjd=DAYS + 2457000))
    for m in ("combined", *NODES):
        for k, r in zip(("lo95", "lo68", "median", "hi68", "hi95"), np.percentile(vel[m], Q, axis=0)):
            V[f"v_pair_{m}_{k}_kms"] = r
    V.to_csv(HERE / f"{PRE}forecast_velocities.csv", index=False, float_format="%.4f", lineterminator="\n")
    # Dates of extreme velocity of the pair, from the draws; each is the turning point nearest to the median curve's own
    c = V.v_pair_combined_median_kms.to_numpy()
    turn = [i for i in range(1, len(c) - 1) if (c[i] - c[i - 1]) * (c[i + 1] - c[i]) < 0]
    ex = []
    for i in turn:
        sgn = 1 if c[i] > c[i - 1] else -1
        a, b = max(0, i - 60), min(len(c), i + 61)
        d = a + (sgn * vel["combined"][:, a:b]).argmax(1)
        ex.append(dict(kind="highest" if sgn > 0 else "lowest", bjd=band(DAYS[d] + 2457000), velocity=band(vel["combined"][np.arange(len(d)), d]), date=utc(float(np.median(DAYS[d])) + 0.0008)[:10], inside_window=bool(((d > a) & (d < b - 1)).mean() > 0.97)))
    R["forecast"] = dict(draws_per_mode=600, eclipses=len(HALF), turning_points=ex, half_width68_min=[float(x) for x in np.percentile((T.offset_combined_hi68_min - T.offset_combined_lo68_min) / 2, [0, 50, 100])],
                         wiggle_min=float(np.ptp(T.offset_combined_median_min)), offset_range_min=[float(T.offset_combined_median_min.min()), float(T.offset_combined_median_min.max())], line_err_min=[float(line_err.min()), float(line_err.max())])  # fmt: skip
    (HERE / f"{PRE}results.json").write_text(json.dumps(R, indent=1, default=float), encoding="utf-8", newline="\n")
    print(json.dumps({k: R[k] for k in R if k != "derived"}, indent=1, default=float))
    for k, x in R["derived"].items():
        print(k, {n: [round(b[j], 4) for j in ("lo68", "median", "hi68")] for n, b in x.items()})


if __name__ == "__main__":
    profile() if "--profile" in sys.argv else period_check() if "--period" in sys.argv else main()
