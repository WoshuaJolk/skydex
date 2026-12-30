"""Calculations made after the fit: timing, astrometry and velocity tests, derived quantities, stability and the forecast.

Reads the tables of this folder and writes results.json, stability.csv, forecast_eclipses.csv and forecast_daily.csv, all with
the prefix tic415969582_. Needs numpy, scipy, pandas, emcee==3.1.6 and rebound==4.4.10. Takes 10 to 40 minutes on 8 processes."""
import importlib.util, json, math, multiprocessing as mp, pathlib, sys

sys.dont_write_bytecode = True
import numpy as np, pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
PRE = "tic415969582_"
_sp = importlib.util.spec_from_file_location("fit", HERE / f"{PRE}run.py")
fit = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(fit)
fit.setup(HERE)
table = lambda n: pd.read_csv(HERE / f"{PRE}{n}.csv")
GM, AU_KMS, AU_MIN, RSUN = 2.9591220828559e-4, 1731.45684, 499.004784 / 60, 0.00465047
T0, P_IN = fit.T, fit.P
MODES = ("mode0", "mode1")
gaia = table("gaia_nss_orbit").set_index("solution_type").loc["OrbitalAlternative"]  # the solution with the higher significance; the fit started from it
P_G, E_G, W_G, TP_G = gaia.period, gaia.eccentricity, math.radians(gaia.arg_periastron), gaia.t_periastron + 936.875
YEARS = 5000
Q = [2.5, 16, 50, 84, 97.5]
QN = ("lo95", "lo68", "median", "hi68", "hi95")
band = lambda x: dict(zip(QN, np.percentile(x, Q).tolist()))


def utc(btjd):
    return str(np.datetime64("2000-01-01T12:00:00") + np.timedelta64(round((btjd + 5455.0) * 86400 - 69.184), "s"))


def delay_shape(t, tp=TP_G):
    """Distance of Gaia's light centre along the line of sight, over a sin i. Positive: farther away, eclipses late"""
    m = 2 * np.pi * (np.asarray(t, float) - tp) / P_G
    E = m.copy()
    for _ in range(60):
        E = m + E_G * np.sin(E)
    return (np.cos(E) - E_G) * math.sin(W_G) + math.sqrt(1 - E_G**2) * np.sin(E) * math.cos(W_G)


# ------------------------------------------------------------------ eclipse times without the three-body model
class Times:
    def __init__(self, d):
        self.t, self.n, self.s, self.sec = (d[c].to_numpy() for c in ("t_mid_btjd", "halfcycle", "secondary", "sector"))
        self.y, self.err = (self.t - T0 - self.n * P_IN / 2) * 1440, d.t_err_d.to_numpy() * 1440
        self.base = np.column_stack([np.ones(len(d)), self.n / 2000] + ([self.s] if len(set(self.s)) > 1 else []))
        self.shape = delay_shape(self.t)
        self.same = (self.sec[:, None] == self.sec[None]) * 1.0

    def gls(self, A, y=None, jitter=0.0, shared=0.0):
        """Weighted least squares; optional extra white scatter and one common random shift per sector (minutes)"""
        L = np.linalg.cholesky(np.diag(self.err**2 + jitter**2) + shared**2 * self.same)
        a, b = np.linalg.solve(L, A), np.linalg.solve(L, self.y if y is None else y)
        N = a.T @ a
        q = np.linalg.solve(N, a.T @ b)
        r = b - a @ q
        return q, np.sqrt(np.diag(np.linalg.inv(N))), float(r @ r), -0.5 * float(r @ r + np.linalg.slogdet(N)[1]) - np.log(np.diag(L)).sum()

    def best_noise(self, amplitude, prior):
        """ln(likelihood) at a fixed signed amplitude, highest value over both noise terms, with or without the priors of the fit"""
        from scipy.optimize import minimize

        y = self.y - amplitude * self.shape
        f = lambda p: -self.gls(self.base, y, *np.exp(p))[3] + (0.5 * ((np.exp(p[0]) / 3) ** 2 + (np.exp(p[1]) / 1.5) ** 2) if prior else 0) + (1e3 if max(np.abs(p)) > 6 else 0)
        r = min((minimize(f, x, method="Nelder-Mead", options=dict(xatol=1e-3, fatol=1e-5)) for x in ([0.3, -0.5], [0.3, 1.0])), key=lambda r: r.fun)
        return -r.fun, *np.exp(r.x)


def simple(d):
    """Formal errors only: chi-square without and with Gaia's orbit, amplitude free in size and sign"""
    k = Times(d)
    a, b = k.gls(k.base), k.gls(np.column_stack([k.base, k.shape]))
    return dict(n=len(d), chi2_without=a[2], chi2_with=b[2], gain=a[2] - b[2], amplitude=float(b[0][-1]), error=float(b[1][-1]))


GRID = np.round(np.arange(-8, 12.01, 0.1), 1)


def _noise(job):
    keep, a, prior = job
    d = table("eclipses")
    return Times(d if keep is None else d[d.sector != keep]).best_noise(a, prior)


def timing_tests(pool, expected):
    d = table("eclipses")
    k = Times(d)
    R = dict(all=simple(d), primary=simple(d[d.secondary == 0]), secondary=simple(d[d.secondary == 1]), drop={str(s): simple(d[d.sector != s]) for s in sorted(d.sector.unique())})
    q0, q1 = k.gls(k.base)[0], k.gls(np.column_stack([k.base, k.shape]))[0]
    R["rms_without"], R["rms_with"] = float(np.std(k.y - k.base @ q0)), float(np.std(k.y - np.column_stack([k.base, k.shape]) @ q1))
    f = np.arange(1000) / 1000
    z = [k.gls(np.column_stack([k.base, delay_shape(k.t, TP_G + x * P_G)])) for x in f]
    ok = np.array([x[2] for x in z]) <= z[0][2] + 1e-9
    R["phases_as_good"], R["phases_as_good_same_sign"] = float(ok.mean()), float((ok & (np.array([x[0][-1] for x in z]) > 0)).mean())
    rows, noise = {"amplitude_min": GRID}, {}
    for lab, prior in (("free", False), ("prior", True)):
        L = np.array(pool.map(_noise, [(None, a, prior) for a in GRID], chunksize=8))
        i = L[:, 0].argmax()
        w = np.exp(L[:, 0] - L[i, 0])
        c = (np.cumsum(w) - w / 2) / w.sum()
        e = np.array(pool.map(_noise, [(None, a, prior) for a in (expected, 0.0, -expected)]))
        noise[lab] = dict(best_amplitude=float(GRID[i]), jitter=L[i, 1], shared=L[i, 2], amplitude=dict(zip(QN, np.interp(np.array(Q) / 100, c, GRID).tolist())), share_negative=float(w[GRID < 0].sum() / w.sum()),
                          expected=expected, loss_expected=L[i, 0] - e[0, 0], loss_no_link=L[i, 0] - e[1, 0], loss_mirror=L[i, 0] - e[2, 0], mirror_against_expected=e[0, 0] - e[2, 0], shared_expected=e[0, 2], shared_no_link=e[1, 2], shared_mirror=e[2, 2])  # fmt: skip
        rows[f"ln_likelihood_{lab}"] = L[:, 0]
    pd.DataFrame(rows).to_csv(HERE / f"{PRE}amplitude_profile.csv", index=False, float_format="%.5f", lineterminator="\n")
    R["with_sector_shifts"] = noise
    S = [str(s) for s in sorted(d.sector.unique())]
    e = pool.map(_noise, [(int(s), a, True) for s in S for a in (expected, 0.0, -expected)])
    R["drop_with_sector_shifts"] = {s: dict(mirror_against_expected=e[3 * i][0] - e[3 * i + 2][0], no_link_against_expected=e[3 * i][0] - e[3 * i + 1][0]) for i, s in enumerate(S)}
    return R


# ------------------------------------------------------------------ Gaia transits and velocities
def astrometry():
    t, y, pf, ang, err = table("gaia_transits")[["btjd", "y", "pf", "psi_deg", "err"]].to_numpy().T
    u, v, yr = np.sin(np.radians(ang)), np.cos(np.radians(ang)), (t - 936.875) / 365.25
    base = np.column_stack([u, v, u * yr, v * yr, pf])
    m = 2 * np.pi * (t - TP_G) / P_G
    E = m.copy()
    for _ in range(60):
        E = m + E_G * np.sin(E)
    X, Y = np.cos(E) - E_G, math.sqrt(1 - E_G**2) * np.sin(E)
    r0 = y - base @ np.linalg.lstsq(base, y, rcond=None)[0]
    A = np.column_stack([base, X * v, X * u, Y * v, Y * u])
    q = np.linalg.lstsq(A, y, rcond=None)[0]
    a_, b_, f_, g_ = q[5:]
    p, w = (q[5:] ** 2).sum() / 2, a_ * g_ - b_ * f_
    size = math.sqrt(p + math.sqrt(p * p - w * w))
    return dict(n=len(t), rms_without=float(np.std(r0)), rms_with=float(np.std(y - A @ q)), size_mas=size, inclination_deg=math.degrees(math.acos(w / size**2)), parallax_mas=float(q[4]), median_error=float(np.median(err)))


def velocity_test():
    """Circular orbit of the brighter star through Gaia's RVS epochs. The eclipses predict its phase: v = -K sin(phase)"""
    d = table("rvs_check")
    t, y, e = d.obs_time_rv.to_numpy() - 1802.5, d.radial_velocity.to_numpy(), d.radial_velocity_error.to_numpy()
    out = {}
    worst = int(np.argmax(y))
    for lab, k in (("all", np.ones(len(t), bool)), ("without_outlier", np.arange(len(t)) != worst)):
        w = 1 / np.hypot(e[k], 3)
        c = lambda A: (lambda q: (q, float((((y[k] - A @ q) * w) ** 2).sum())))(np.linalg.lstsq(A * w[:, None], y[k] * w, rcond=None)[0])
        r = dict(n=int(k.sum()), chi2_constant=c(np.ones((k.sum(), 1)))[1])
        for name, p in (("full", P_IN), ("half", P_IN / 2)):
            u = 2 * np.pi * (t[k] - T0) / p
            q, x = c(np.column_stack([np.ones(k.sum()), -np.sin(u), np.cos(u)]))
            r[name] = dict(chi2=x, K=float(np.hypot(q[1], q[2])), phase_offset_deg=float(np.degrees(np.arctan2(q[2], q[1]))), gamma=float(q[0]))
        out[lab] = r
    return out | dict(outlier_kms=float(y[worst]), median_error=float(np.median(e)), first_btjd=float(t.min()), last_btjd=float(t.max()))


# ------------------------------------------------------------------ quantities derived from posterior draws
def derived(p):
    a, b, c, alpha, po, e, io, node, w, tp, dn, ii, pin = np.asarray(p)[:, :13].T
    m = a + b + c
    ao, ai = np.cbrt(GM * m * (po / 2 / np.pi) ** 2), np.cbrt(GM * (a + b) * (pin / 2 / np.pi) ** 2)
    si, sj = np.sin(np.radians(io)), np.sin(np.radians(ii))
    k = 2 * np.pi * ao * c / m * si / po / np.sqrt(1 - e * e) * AU_KMS
    return dict(m_pair=a + b, m_total=m, q_ba=b / a, a_out_au=ao, a_in_rsun=ai / RSUN, size_ratio=ao / ai, period_ratio=po / pin, K_pair_kms=k, K_c_kms=k * (a + b) / c, delay_min=ao * c / m * si * AU_MIN,
                K_A_kms=2 * np.pi * ai * b / (a + b) * sj / pin * AU_KMS, over_stability_limit=ao / ai / (2.8 / (1 - e) * ((1 + c / (a + b)) * (1 + e) / np.sqrt(1 - e)) ** 0.4),
                kozai_time_yr=(m / c) * po**2 / pin / (2 * np.pi) * (1 - e * e) ** 1.5 / 365.25)  # fmt: skip


def third_mass(m_pair, a_au):
    from scipy.optimize import brentq

    return brentq(lambda m: (GM * (P_G / 2 / math.pi) ** 2) ** (1 / 3) * m / (m_pair + m) ** (2 / 3) - a_au, 0.001, 3)


def precession(p, k2=0.07):
    """Rough times (years per radian) of the turning of the inner orbit by relativity and by tidal bulges, with R/Rsun = M/Msun + 0.03 as in the fit"""
    a, b, pin = p["M_A"], p["M_B"], p["P_in"]
    n, ai = 2 * math.pi / pin, (GM * (a + b) * (pin / 2 / math.pi) ** 2) ** (1 / 3)
    gr = 3 * n * GM * (a + b) / ai / 173.144633**2
    ra, rb = (a + 0.03) * RSUN / ai, (b + 0.03) * RSUN / ai
    tide = 15 * n * k2 * (b / a * ra**5 + a / b * rb**5)
    return dict(k2=k2, relativity_yr=1 / gr / 365.25, tides_yr=1 / tide / 365.25)


# ------------------------------------------------------------------ N-body: stability and forecast
def stability(job):
    """Point masses under Newtonian gravity; the elements are recorded at 5000 random dates"""
    k, p, how, per_orbit = job
    p = np.array(p)
    s, _ = fit.system(p, how == "IAS15")
    if how == "WHFast":
        s.dt = p[12] / per_orbit
    e0, a = s.energy(), []
    for t in np.sort(np.random.default_rng(k).uniform(0, YEARS * 365.25, 5000)):
        s.integrate(t, exact_finish_time=0)
        s.synchronize()
        i, o = s.particles[1].orbit(primary=s.particles[0]), s.particles[2].orbit(primary=s.com(0, 2))
        a.append((i.a, i.e, o.a, o.e, i.a * (1 - i.e) / RSUN))
    a = np.array(a)
    lo, hi = a.min(0), a.max(0)
    return dict(draw=k, integrator=how, steps_per_orbit=per_orbit, tilt_deg=float(fit.derived(p)[1]), years=s.t / 365.25, a_in_spread=(hi[0] - lo[0]) / a[:, 0].mean(), max_e_in=hi[1], a_out_spread=(hi[2] - lo[2]) / a[:, 2].mean(), min_e_out=lo[3], max_e_out=hi[3], smallest_gap_rsun=lo[4], radii_rsun=p[0] + p[1] + 0.06, energy_error=abs(s.energy() / e0 - 1))


DAYS = np.arange(4406.5, 5138.0)  # 2027-01-01 to 2029-01-01, 0 h (BTJD)
HALF = np.arange(math.ceil((DAYS[0] - T0) * 2 / P_IN), math.floor((DAYS[-1] - T0) * 2 / P_IN) + 1)


def predict(p):
    """Eclipse times with the shift of the shallow eclipses, and per day the velocity (km/s) and light-travel delay (min) of the pair; change of the inner inclination"""
    p = np.asarray(p)
    a, b, pin, ds = p[0], p[1], p[12], p[14]
    s, ep = fit.system(p)
    A, B = s.particles[0], s.particles[1]
    inc0 = B.orbit(primary=A).inc
    mids = []
    for n in HALF:
        t = n * pin / 2
        for _ in range(5):
            s.integrate(t)
            s.synchronize()
            x, y, vx, vy = B.x - A.x, B.y - A.y, B.vx - A.vx, B.vy - A.vy
            step = (x * vx + y * vy) / (vx * vx + vy * vy)
            if abs(step) < 1e-8:
                break
            t -= step
        mids.append(ep + t + (a * A.z + b * B.z) / (a + b) * 499.004784 / 86400 + (n % 2) * ds / 1440)
    inc1 = B.orbit(primary=A).inc
    s, ep = fit.system(p)
    A, B = s.particles[0], s.particles[1]
    v, z = [], []
    for t in DAYS:
        s.integrate(t - ep)
        s.synchronize()
        v.append((a * A.vz + b * B.vz) / (a + b) * AU_KMS), z.append((a * A.z + b * B.z) / (a + b) * AU_MIN)
    return np.array(mids), np.array(v), np.array(z), math.degrees(inc1 - inc0)


def main():
    diag = json.loads((HERE / f"{PRE}diagnostics.json").read_text())
    X = {m: table(f"draws_{m}")[fit.names].to_numpy() for m in MODES}
    R = dict(astrometry=astrometry(), velocities=velocity_test())
    a_phot = gaia.semi_major_axis / gaia.parallax
    dark = a_phot * math.sin(math.radians(gaia.inclination)) * AU_MIN
    R["third_star_without_fit"] = dict(light_centre_au=a_phot, delay_if_dark_min=dark, **{f"mass_if_dark_pair_{str(m).replace('.', 'p')}": third_mass(m, a_phot) for m in (0.8, 1.0, 1.2)})
    R["derived"] = {m: {n: band(x) for n, x in derived(p).items()} for m, p in X.items()}
    prior = lambda c, s: dict(centre=c, sigma=s)
    R["priors"] = dict(M_A=prior(0.58, 0.075), q_ba=prior(0.78, 0.18), M_C=prior(0.26, 0.15), K_A=prior(65.81, 23), sector_min=1.5)
    qa = lambda x: float(np.percentile(x, 84) - np.percentile(x, 16)) / 2
    R["width_over_prior"] = dict(M_A=qa(X["mode0"][:, 0]) / 0.075, q_ba=qa(X["mode0"][:, 1] / X["mode0"][:, 0]) / 0.18, M_C=qa(X["mode0"][:, 2]) / 0.15)
    R["best"] = {}
    for m in MODES:
        b = diag["modes"][m[-1]]["MAP"]
        p = np.array([b[n] for n in fit.names])
        x, mid = fit.posterior(p, True), fit.orbit(p)[1]
        res = (fit.obs - mid) * 1440 - p[14] * fit.sec
        w = 1 / (fit.errt**2 + p[15] ** 2)
        R["best"][m] = dict(ln_posterior=x["logp"], rms_AL=float(x["rms_AL"]), chi2_AL=float(x["chi_AL"]), rms_times_min=float(np.std(res)), sector_means={str(s): [float(np.average(res[fit.sector == i], weights=w[fit.sector == i])), float(1 / np.sqrt(w[fit.sector == i].sum()))] for i, s in enumerate((29, 42, 69, 92, 96))},
                            ias15_difference_s=float(np.abs(mid - fit.orbit(p, True)[1]).max() * 86400), prior_cost_sector=0.5 * (p[16] / 1.5) ** 2)  # fmt: skip
    L = [table(f"draws_{m}").ln_posterior for m in MODES]
    R["modes"] = dict(gain_best=R["best"]["mode0"]["ln_posterior"] - R["best"]["mode1"]["ln_posterior"], gain_median=float(L[0].median() - L[1].median()))
    R["precession"] = precession(diag["modes"]["0"]["quantiles"]["50"])
    with mp.Pool(8) as pool:
        R["timing"] = timing_tests(pool, R["derived"]["mode0"]["delay_min"]["median"])
        print(json.dumps({k: v for k, v in R.items() if k != "derived"}, indent=1, default=float), flush=True)
        pick = np.linspace(0, len(X["mode0"]) - 1, 100).astype(int)
        job = lambda k, how="WHFast", per=25: (int(k), X["mode0"][k].tolist(), how, per)
        st = pd.DataFrame(pool.map(stability, [job(k) for k in pick], chunksize=1))
        again = st.draw[st.max_e_in > 0.1]  # shorter steps where the inner orbit becomes eccentric
        fine = pd.DataFrame(pool.map(stability, [job(k, per=200) for k in again], chunksize=1))
        order = st.sort_values("max_e_in").draw.to_numpy()
        check = pd.DataFrame(pool.map(stability, [job(k, "IAS15", 0) for k in order[[0, 33, 66, 80]]], chunksize=1))
        st = pd.concat([st[~st.draw.isin(again)], fine]).sort_values("draw")
        pd.concat([st, check]).to_csv(HERE / f"{PRE}stability.csv", index=False, float_format="%.6g", lineterminator="\n")
        print(st.describe().T, check, sep="\n", flush=True)
        fc = np.linspace(0, len(X["mode0"]) - 1, 600).astype(int)
        F = {m: pool.map(predict, X[m][fc].tolist(), chunksize=5) for m in MODES}
    low = st.tilt_deg.between(39.2, 140.8)
    R["stability"] = dict(years=YEARS, draws=len(st), bound=int(((st.a_in_spread < 0.1) & (st.a_out_spread < 0.1) & (st.max_e_out < 0.6)).sum()), a_in_spread_max=st.a_in_spread.max(), a_out_spread_max=st.a_out_spread.max(), max_e_out=st.max_e_out.max(), min_e_out=st.min_e_out.min(), energy_error_max=st.energy_error.max(),
                          e_in_median=st.max_e_in.median(), e_in_max=st.max_e_in.max(), e_in_above_0p1=int((st.max_e_in > 0.1).sum()), tilted=int(low.sum()), e_in_max_not_tilted=st.max_e_in[~low].max(), touching=int((st.smallest_gap_rsun < st.radii_rsun).sum()), checked_with_ias15=len(check),
                          ias15_largest_e_difference=float(np.abs(check.set_index("draw").max_e_in - st.set_index("draw").max_e_in.reindex(check.draw)).max()))  # fmt: skip

    # Straight line through the TESS times, with the noise found for mode 0
    k = Times(table("eclipses"))
    j, h = (float(np.median(X["mode0"][:, fit.names.index(n)])) for n in ("jitter_min", "sector_min"))
    q, e, chi, _ = k.gls(k.base, jitter=j, shared=h)
    V = np.diag(k.err**2 + j * j) + h * h * k.same
    cov = np.linalg.inv(k.base.T @ np.linalg.solve(V, k.base))
    G = np.column_stack([np.ones(len(HALF)), HALF / 2000, HALF % 2])
    line, lerr = T0 + HALF * P_IN / 2 + G @ q / 1440, np.sqrt(np.einsum("ij,jk,ik->i", G, cov, G))
    R["line"] = dict(t0_btjd=T0 + q[0] / 1440, period_d=P_IN + q[1] / 1000 / 1440, secondary_shift_min=q[2], t0_err_min=e[0], period_err_d=e[1] / 1000 / 1440, secondary_err_min=e[2], jitter=j, shared=h, forecast_err_min=[lerr.min(), lerr.max()])
    mid = {m: (np.array([x[0] for x in F[m]]) - line) * 1440 for m in MODES}
    T = pd.DataFrame(dict(half_cycle=HALF, hidden_star=np.where(HALF % 2 == 0, "A", "B"), utc_barycentric=[utc(t) for t in line + np.median(mid["mode0"], 0) / 1440], bjd_tdb=np.round(line + np.median(mid["mode0"], 0) / 1440 + 2457000, 6), line_bjd_tdb=np.round(line + 2457000, 6), line_err_min=lerr))
    D = pd.DataFrame(dict(date_utc=[utc(t + 0.0008)[:10] for t in DAYS], bjd=DAYS + 2457000))
    for m in MODES:
        for n, x in zip(QN, np.percentile(mid[m], Q, axis=0)):
            T[f"offset_{m}_{n}_min"] = x
        for i, lab in ((1, "v_pair_{}_{}_kms"), (2, "delay_{}_{}_min")):
            for n, x in zip(QN, np.percentile([f[i] for f in F[m]], Q, axis=0)):
                D[lab.format(m, n)] = x
    for c in ("bjd_tdb", "line_bjd_tdb"):
        T[c] = T[c].map("{:.6f}".format)
    T.to_csv(HERE / f"{PRE}forecast_eclipses.csv", index=False, float_format="%.4f", lineterminator="\n")
    D.to_csv(HERE / f"{PRE}forecast_daily.csv", index=False, float_format="%.3f", lineterminator="\n")
    ex = {}
    for m in MODES:
        for i, lab in ((1, "velocity"), (2, "delay")):
            y = np.array([f[i] for f in F[m]])
            for kind, d in (("highest", y.argmax(1)), ("lowest", y.argmin(1))):
                ex[f"{m}_{lab}_{kind}"] = dict(bjd=band(DAYS[d] + 2457000), value=band(y[np.arange(len(d)), d]), date=utc(float(np.median(DAYS[d])) + 0.0008)[:10], inside_window=float(((d > 0) & (d < len(DAYS) - 1)).mean()))
    tp = X["mode0"][:, fit.names.index("T_peri")] + 4 * X["mode0"][:, fit.names.index("P_out")]
    # How well single dates separate the two modes
    sep = lambda u, v: (np.median(u, 0) - np.median(v, 0)) / np.hypot(*((np.percentile(w, 84, 0) - np.percentile(w, 16, 0)) / 2 for w in (u, v)))
    even = HALF % 2 == 0
    s_ = sep(mid["mode0"], mid["mode1"])
    best = int(np.where(even, np.abs(s_), 0).argmax())
    # A change between two dates does not depend on the zero point of the clock
    drift = {m: band([f[3] for f in F[m]]) for m in MODES}
    R["forecast"] = dict(draws_per_mode=len(fc), eclipses=len(HALF), extremes=ex, periastron=band(tp + 2457000) | dict(date=utc(float(np.median(tp)))[:10]), best_eclipse=dict(half_cycle=int(HALF[best]), date=T.utc_barycentric[best][:10], separation_sigma=float(abs(s_[best])), difference_min=float(np.median(mid["mode0"], 0)[best] - np.median(mid["mode1"], 0)[best])),
                         inclination_change_deg=drift, inclination_change_abs68=float(np.percentile(np.abs([f[3] for f in F["mode0"]]), 68)))  # fmt: skip
    (HERE / f"{PRE}results.json").write_text(json.dumps(R, indent=1, default=float), encoding="utf-8", newline="\n")
    print(json.dumps({k: R[k] for k in ("stability", "line", "forecast", "derived")}, indent=1, default=float))


if __name__ == "__main__":
    main()
