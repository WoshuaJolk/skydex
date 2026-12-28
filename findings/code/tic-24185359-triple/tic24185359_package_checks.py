"""Checks made after the fit, from the tables in this folder. Writes package_checks.json and forecast.csv. Does not sample.

Timing tests, chance rate, other surveys, other explanations, tilt limits, eclipse depths, forecast. Takes about two minutes."""
import datetime as dt, importlib.util, json, math, pathlib, sys

sys.dont_write_bytecode = True
import numpy as np, pandas as pd
from scipy.optimize import minimize

HERE = pathlib.Path(__file__).resolve().parent
PRE = "tic24185359_"
_s = importlib.util.spec_from_file_location("fit", HERE / f"{PRE}fit_triple.py")
fit = importlib.util.module_from_spec(_s)
sys.modules["fit"] = fit
_s.loader.exec_module(fit)
D = fit.use(HERE)
nss = pd.read_csv(HERE / f"{PRE}gaia_nss_two_body_orbit.csv").set_index("solution_type").loc["OrbitalAlternative"]
P_G, E_G, W_G, TP_G = nss.period, nss.eccentricity, math.radians(nss.arg_periastron), 936.875 + nss.t_periastron
draws = pd.concat([pd.read_csv(HERE / f"{PRE}posterior_draws_{i}.csv") for i in (1, 2)], ignore_index=True)
post = json.loads((HERE / f"{PRE}posterior.json").read_text(encoding="utf-8"))
SECTORS = (30, 43, 70, 97)
WIDTH, FLAT = (json.loads((HERE / f"{PRE}tess_times.json").read_text(encoding="utf-8"))[k] for k in ("width_d", "flat"))
rng3 = lambda v: dict(zip(("minus", "median", "plus"), (float(np.median(v) - np.percentile(v, 15.9)), float(np.median(v)), float(np.percentile(v, 84.1) - np.median(v)))))


def shape(t, p=P_G, e=E_G, w=W_G, tp=TP_G):
    """Light-travel delay for a semi-amplitude of 1, with the argument of periastron of the light centre"""
    nu = fit.true_anomaly(t, p, e, tp)
    return (1 - e * e) / (1 + e * np.cos(nu)) * np.sin(nu + w)


def times(cols=(), keep=slice(None)):
    a = np.column_stack([np.ones(len(D.y)), D.k, *cols])[keep] / D.e[keep, None]
    q = np.linalg.lstsq(a, D.y[keep] / D.e[keep], rcond=None)[0]
    return float(((D.y[keep] / D.e[keep] - a @ q) ** 2).sum()), q, np.sqrt(np.diag(np.linalg.pinv(a.T @ a)))


def timing():
    line, orb = times(), times([shape(D.t)])
    out = dict(n=len(D.y), n_eclipses=int(D.rows.n.sum()), chi2_constant=line[0], line=list(map(float, line[1])), chi2_quadratic=times([D.k**2])[0], chi2_gaia_orbit=orb[0],
               amplitude=float(orb[1][2]), amplitude_err=float(orb[2][2]), eclipse_spacing_d=D.ref_p + orb[1][1] / 1000 / 1440, without_sector={}, sector_means={})  # fmt: skip
    for s in SECTORS:
        k = (D.rows.sector != s).to_numpy()
        a, b = times((), k), times([shape(D.t)], k)
        out["without_sector"][s] = dict(chi2_constant=a[0], chi2_orbit=b[0], amplitude=float(b[1][2]), amplitude_err=float(b[2][2]))
        r, w = (D.y - np.column_stack([np.ones(len(D.y)), D.k]) @ line[1])[~k], D.e[~k] ** -2.0
        out["sector_means"][s] = [float((r * w).sum() / w.sum()), float(w.sum() ** -0.5)]
    # Free offset per sector: is anything left for the orbit inside the sectors?
    dum = np.column_stack([*((D.rows.sector == s).to_numpy(float) for s in SECTORS), D.k])
    f = lambda a: float(((D.y / D.e - (a / D.e[:, None]) @ np.linalg.lstsq(a / D.e[:, None], D.y / D.e, rcond=None)[0]) ** 2).sum())
    out["gain_with_free_sector_offsets"] = f(dum) - f(np.column_stack([dum, shape(D.t)]))
    # Even against odd eclipses: two ephemerides offset by a constant
    par = (D.rows.parity == 1).to_numpy(float)
    c, q, e = times([shape(D.t), par])
    out["odd_minus_even_min"] = [float(q[3]), float(e[3])]
    return out


def astrometry():
    """Gaia transits: no orbit, and the best joint point (measured errors plus the extra error of that point)"""
    x = np.array(post["best"])
    sg = np.sqrt(D.eg**2 + math.exp(2 * x[14]))
    a = np.column_stack([D.lin, D.pf]) / sg[:, None]
    y = D.yg / sg
    return dict(n=len(y), chi2_no_orbit=float(((y - a @ np.linalg.lstsq(a, y, rcond=None)[0]) ** 2).sum()), chi2_best_joint=float(fit.model(x)[2]), extra_error_mas=math.exp(x[14]))


def chance(limit, n=20000):
    """Random orbits with Gaia's period: how often do they fit the times nearly as well?"""
    rng, hit = np.random.default_rng(3), np.zeros(3)
    for _ in range(n):
        e, w, tp = rng.uniform(0, 0.8), rng.uniform(0, 2 * np.pi), rng.uniform(0, P_G)
        c, q, _e = times([shape(D.t, e=e, w=w, tp=tp)])
        hit += [c <= limit, c <= limit + 4, c <= limit + 4 and 7.5 <= abs(q[2]) <= 10.3]
    return dict(n=n, as_good=hit[0] / n, within_4=hit[1] / n, within_4_and_amplitude_7p5_to_10p3=hit[2] / n)


def periods(limit):
    """Other outer periods, times only: any eccentricity up to 0.8, phase, orientation and size"""
    ps, best = np.geomspace(300, 5000, 100), []
    for p in ps:
        c = min(times([np.cos(nu) / (1 + e * np.cos(nu)), np.sin(nu) / (1 + e * np.cos(nu))])[0] for e in (0, 0.2, 0.4, 0.6, 0.8) for f in np.arange(0, 1, 1 / 24) for nu in [fit.true_anomaly(D.t, p, e, 2100 + f * p)])
        best.append(c)
    best = np.array(best)
    return dict(n=len(ps), from_d=300, to_d=5000, within_4=int((best <= limit + 4).sum()), chi2=[round(float(v), 2) for v in best], period_d=[round(float(v), 1) for v in ps])


# ---------------------------------------------------------------- photometry of other surveys
arch = pd.read_csv(HERE / f"{PRE}archival_points.csv")
DEPTH = dict(zip("ZTF-g ZTF-r PTF-R WISE-W1 WISE-W2 ASASSN-g ASASSN-V Gaia-G".split(), "g r r W1 W1 g g G".split()))


def ephemeris(a):
    """Straight line through the TESS times once a light-travel orbit of amplitude a (min) is removed"""
    m = np.column_stack([np.ones(len(D.y)), D.k]) / D.e[:, None]
    return np.linalg.lstsq(m, (D.y - a * shape(D.t)) / D.e, rcond=None)[0]


def template(d, a):
    t = d.btjd.to_numpy()
    k, c = np.round((t - D.ref_t0) / D.ref_p), ephemeris(a)
    x = t - D.ref_t0 - k * D.ref_p - (c[0] + c[1] * (k - 1000) / 1000 + a * shape(t)) / 1440
    return np.mean([np.clip((1 - np.abs(x + o * d.exposure_d.iloc[0]) / (WIDTH / 2)) / (1 - FLAT), 0, 1) for o in np.linspace(-0.5, 0.5, 7)], 0)


def surveys():
    """-2 ln(likelihood) with the depths of the best joint model; 2% of the points may be outliers"""
    best = fit.model(np.array(post["best"]), True)
    dep = {k: float(best[f"depth_{v}"]) for k, v in DEPTH.items()}
    grid, st, out = np.arange(-16, 16.1, 0.5), {}, {}
    val = lambda d, s, m: float(-2 * np.sum(np.log(0.98 * np.exp(-0.5 * ((d.dip - m) / s) ** 2) + 0.002)))
    for k, d in arch.groupby("survey"):
        s = d.err * (2.5 if k == "Gaia-G" else 1)
        v, none = np.array([val(d, s, dep[k] * template(d, a)) for a in grid]), val(d, s, 0)
        m, w = template(d, -8.25), d.err**-2.0
        st[k] = (v, none)
        out[k] = dict(in_eclipse=int((m > 0.1).sum()), depth=float((w * m * d.dip).sum() / (w * m * m).sum()), depth_err=float((w * m * m).sum() ** -0.5), model_depth=dep[k],
                      orbit_over_constant=float(v[grid == 0][0] - v[grid == -8][0]))  # fmt: skip
    use = [k for k in st if k != "Gaia-G"]
    v = sum(st[k][0] for k in use)
    i = v.argmin()
    a = v < v[i] + 1
    b = v < v[i] + 4
    return dict(by_survey=out, orbit_over_constant=float(v[grid == 0][0] - v[grid == -8][0]), orbit_over_reversed=float(v[grid == 8][0] - v[grid == -8][0]), eclipses_over_none=float(sum(st[k][1] for k in use) - v[grid == -8][0]),
                best_amplitude=float(-grid[i]), amplitude_68=[float(x) for x in sorted(-grid[a][[0, -1]])], amplitude_95=[float(x) for x in sorted(-grid[b][[0, -1]])], points=int(sum(len(d) for k, d in arch.groupby("survey") if k in use)))  # fmt: skip


# ---------------------------------------------------------------- other explanations of light, orbit and times
def explain(stars, side, amp, amp_err):
    """Best chi2 of normal dwarfs for four magnitudes, the orbit of the light centre and the size of the delay.
    stars: 2 (eclipsing pair) or 1 (a single companion). side -1: light centre follows star 1; +1: it follows the companion"""

    def f(x):
        m1, mc, q, d1, dc_, co = x
        parts = [mc / (1 + q), mc * q / (1 + q)] if stars == 2 else [mc]
        if not (0.4 <= q <= 1) or min(m1, *parts) < 0.09 or max(m1, *parts) > 0.72:
            return 1e6
        l1, lc = 10 ** (-0.4 * fit.mags(m1, d1, co)), sum(10 ** (-0.4 * fit.mags(m, dc_, co)) for m in parts)
        tot, mt = l1 + lc, m1 + mc
        a = (fit.GM * mt * (P_G / 2 / np.pi) ** 2) ** (1 / 3)
        app = -2.5 * np.log10(tot) + 5 * math.log10(100 / nss.parallax)
        z = [*(app[:4] - fit.MAG_OBS) / fit.MAG_ERR, (nss.parallax * a * (m1 / mt - l1[1] / tot[1]) - side * nss.semi_major_axis) / nss.semi_major_axis_error,
             (m1 / mt * a * fit.AU_DAYS * 1440 * math.sin(math.radians(nss.inclination)) - amp) / amp_err, d1 / 0.08, dc_ / 0.08, co / 0.2]  # fmt: skip
        return float(np.dot(z, z))

    best = None
    for m1 in (0.2, 0.35, 0.5, 0.57, 0.68):
        for mc in (0.3, 0.5, 0.65, 0.9, 1.2) if stars == 2 else (0.2, 0.35, 0.5, 0.65):
            x = np.array([m1, mc, 0.9, 0, 0, 0])
            for _ in range(4):
                r = minimize(f, x, method="Nelder-Mead", options=dict(maxiter=3000, maxfev=3000, xatol=1e-5, fatol=1e-4))
                x = r.x
            if best is None or r.fun < best.fun:
                best = r
    return dict(chi2=float(best.fun), m1=float(best.x[0]), companion=float(best.x[1]))


def predicted_amplitude():
    """Delay expected from Gaia's orbit and the magnitudes alone, no eclipse time used"""
    rng, k, w = np.random.default_rng(1), [], []
    for _ in range(60000):
        m1, mab, q = rng.uniform(0.3, 0.71), rng.uniform(0.16, 1.0), rng.uniform(0.4, 1.0)
        d1, d2, dc = rng.normal(0, 0.08), rng.normal(0, 0.08), rng.normal(0, 0.2)
        ma, mb = mab / (1 + q), mab * q / (1 + q)
        if mb < 0.08 or ma > 0.7:
            continue
        f1, fa, fb = (10 ** (-0.4 * fit.mags(m, d, dc)) for m, d in ((m1, d1), (ma, d2), (mb, d2)))
        tot, mt = f1 + fa + fb, m1 + mab
        a = (fit.GM * mt * (P_G / 2 / np.pi) ** 2) ** (1 / 3)
        ap = nss.parallax * a * (m1 / mt - f1[1] / tot[1])
        app = -2.5 * np.log10(tot) + 5 * np.log10(100 / nss.parallax)
        k.append(m1 / mt * a * fit.AU_DAYS * 1440 * math.sin(math.radians(nss.inclination)))
        w.append(math.exp(-0.5 * (((abs(ap) - nss.semi_major_axis) / nss.semi_major_axis_error) ** 2 + (((fit.MAG_OBS - app[:4]) / fit.MAG_ERR) ** 2).sum())) * (ap < 0))
    k, w = np.array(k), np.array(w)
    o = np.argsort(k)
    c = np.cumsum(w[o]) / w.sum()
    p = [float(k[o][np.searchsorted(c, v)]) for v in (0.025, 0.16, 0.5, 0.84, 0.975)]
    return dict(median=p[2], plus=p[3] - p[2], minus=p[2] - p[1], lo95=p[0], hi95=p[4], effective_samples=float(w.sum() ** 2 / (w**2).sum()))


# ---------------------------------------------------------------- geometry, depths, forecast
def geometry(full):
    io = np.array([d["i_out_deg"] for d in full])
    ii = np.array([d["i_in_deg"] for d in full])  # below 90 by definition; 180 - ii fits the eclipses equally well
    low = np.minimum(np.abs(io - ii), np.abs(io - (180 - ii)))
    lim = [float(np.percentile(low, 2.3)), float(np.median(low))]
    a_ratio = np.array([d["a_out_au"] / (d["a_in_rsun"] * fit.RSUN_AU) for d in full])
    e, q = np.array([d["ecc_out"] for d in full]), np.array([d["m1_msun"] / d["m_pair_msun"] for d in full])
    crit = 2.8 / (1 - e) * ((1 + q) * (1 + e) / np.sqrt(1 - e)) ** 0.4
    b = np.array([d["m_b_msun"] > d["m_a_msun"] for d in full])
    return dict(smallest_tilt_deg=lim[1], smallest_tilt_lo95_deg=lim[0], largest_tilt_deg=180 - lim[1], size_ratio=rng3(a_ratio), mardling_aarseth_ratio=float(np.median(a_ratio / crit)), mardling_aarseth_ratio_min=float((a_ratio / crit).min()),
                share_b_heavier=float(b.mean()), q_at_limit_share=float((draws.q_ba > 1.12).mean()),
                ltt_only_chi2_at_best=float(times_at_best(False)), chi2_at_best=float(times_at_best(True)))  # fmt: skip


def times_at_best(pull):
    d = fit.model(np.array(post["best"]), True)
    y = (D.y - d["_ltt"] - (d["_pull"] if pull else 0)) / D.e
    return ((y - D.design @ np.linalg.lstsq(D.design, y, rcond=None)[0]) ** 2).sum()


def depths():
    """Mean depth of even and odd eclipses per sector, from the timing fits; and a straight line through them"""
    out, r = {}, D.rows
    for s in SECTORS:
        g = [r[(r.sector == s) & (r.parity == p)] for p in (0, 1)]
        w = [q.depth_err**-2.0 for q in g]
        out[s] = [[float((q.depth * v).sum() / v.sum() / 1e4), float(v.sum() ** -0.5 / 1e4)] for q, v in zip(g, w)]
    yr = ((r.btjd - r.btjd.mean()) / 365.25).to_numpy()
    par = r.parity.to_numpy(float)
    f = {}
    for n, cols in (("constant", [1 - par, par]), ("trend", [1 - par, par, yr])):
        a = np.column_stack(cols) / r.depth_err.to_numpy()[:, None]
        q = np.linalg.lstsq(a, r.depth / r.depth_err, rcond=None)[0]
        f[n] = dict(chi2=float(((r.depth / r.depth_err - a @ q) ** 2).sum()), values_pct=(q / 1e4).tolist(), errors_pct=(np.sqrt(np.diag(np.linalg.inv(a.T @ a))) / 1e4).tolist())
    f["constant"]["even_minus_odd_pct"] = f["constant"]["values_pct"][0] - f["constant"]["values_pct"][1]
    f["constant"]["even_minus_odd_err_pct"] = math.hypot(*f["constant"]["errors_pct"])
    return dict(by_sector=out, **f)


def utc(btjd):
    return (dt.datetime(2000, 1, 1, 12) + dt.timedelta(days=btjd + 5455.0, seconds=-69.184)).replace(microsecond=0).isoformat(sep=" ")


def make_forecast(full, line):
    cyc = np.unique(np.concatenate([np.arange(2426, 2901), np.arange(2900, 4151, 50)]))
    f = fit.forecast(full, cyc, seed=0)  # minutes from ref_t0 + cycle * ref_p
    lo, mid, hi = np.percentile(f, [15.9, 50, 84.1], axis=0)
    ref, lin = D.ref_t0 + cyc * D.ref_p, line[0] + line[1] * (cyc - 1000) / 1000
    t = pd.DataFrame(dict(cycle=cyc, eclipse=np.where(cyc % 2 == 0, "even (a hidden)", "odd (b hidden)"), utc_barycentric=[utc(v) for v in ref + mid / 1440], bjd_tdb=2457000 + ref + mid / 1440, minus_min=mid - lo, plus_min=hi - mid,
                          constant_period_bjd_tdb=2457000 + ref + lin / 1440, offset_from_constant_period_min=mid - lin))  # fmt: skip
    t.to_csv(HERE / f"{PRE}forecast.csv", index=False, lineterminator="\n", float_format="%.8f")
    # From the date when the eclipses are earliest to the end of the dense part of the table; the ephemeris errors partly cancel
    c0, c1 = int(cyc[:475][np.argmin((mid - lin)[:475])]), 2900
    i, j = np.searchsorted(cyc, [c0, c1])
    base = (f[:, j] - f[:, i]) - (lin[j] - lin[i])
    tp = np.array([d["T_peri_btjd"] + 3 * d["P_out_d"] for d in full])
    run = pd.read_csv(HERE / f"{PRE}forecast_of_run.csv")
    own = np.percentile(fit.forecast(full[:1000], run.cycle.to_numpy(), seed=None), [15.9, 50, 84.1], axis=0)
    width = lambda c: float(np.ptp(np.percentile(fit.forecast(full, np.array([c]), 0), [15.9, 84.1])))
    ratio = [width(c) / float((run.minus + run.plus)[run.cycle == c].iloc[0]) for c in (2000, 2600, 3200)]
    return dict(periastron_btjd=rng3(tp), periastron_utc=utc(np.median(tp)), from_cycle=c0, to_cycle=c1, from_utc=utc(ref[i])[:10], to_utc=utc(ref[j])[:10], change_min=rng3(base), run_table_max_difference_min=float(np.abs(own[1] - run.oc_min).max()),
                run_errors_too_small_by={str(c): float(v) for c, v in zip((2000, 2600, 3200), ratio)})  # fmt: skip


if __name__ == "__main__":
    res = dict(timing=timing())
    T = res["timing"]
    res["astrometry"] = astrometry()
    res["chance"] = chance(T["chi2_gaia_orbit"])
    res["periods"] = periods(T["chi2_gaia_orbit"])
    res["predicted_amplitude"] = predicted_amplitude()
    res["surveys"] = surveys()
    amp = (abs(T["amplitude"]), T["amplitude_err"])
    res["explanations"] = dict(pair=explain(2, -1, *amp), pair_node_twin=explain(2, 1, *amp), one_star=explain(1, -1, *amp), one_star_node_twin=explain(1, 1, *amp))
    p2, full = fit.summarise(draws[fit.NAMES].to_numpy())
    res["draws_against_posterior_max_relative"] = max(abs(p2[k]["median"] / v["median"] - 1) for k, v in post["posterior"].items())
    res["geometry"], res["depths"] = geometry(full), depths()
    res["forecast"] = make_forecast(full, T["line"])
    h = pd.read_csv(HERE / f"{PRE}half_period_search.csv")
    res["half_period"] = dict(depth_ppm=float(h.depth_ppm[(h.phase - 0.5).abs().argmin()]), scatter_ppm=float(h.depth_ppm.std(ddof=0)))
    c = pd.read_csv(HERE / f"{PRE}centroids.csv")
    res["offsets_arcsec"] = {str(int(q.sector)): float(21 * math.hypot(q.dx_px, q.dy_px)) for q in c.itertuples()}
    v = pd.read_csv(HERE / f"{PRE}gaia_epoch_rv.csv")
    ok = v.valid & v.radial_velocity.notna()
    res["gaia_velocities"] = dict(epochs=len(v), with_value=int(v.radial_velocity.notna().sum()), valid=int(ok.sum()), median_snr=float(v.expected_sig_to_noise.median()), median_error_valid=float(v.radial_velocity_error[ok].median()))
    (HERE / f"{PRE}package_checks.json").write_text(json.dumps(res, indent=1), encoding="utf-8", newline="\n")
    show = {k: v for k, v in res.items() if k != "periods"}
    print(json.dumps(show, indent=1), res["periods"]["within_4"], "of", res["periods"]["n"])
