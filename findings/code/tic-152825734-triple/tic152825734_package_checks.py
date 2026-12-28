#!/usr/bin/env python3
"""Checks added after the MCMC, from the small tables next to this file. No sampling. Writes tic152825734_package_checks.json.

numpy, scipy, pandas and numba; about 5 minutes. It asks: do the times alone find Gaia's orbit, how good are the fits against
simpler ones, and does the unsampled node twin really fit as well?"""
import json, math, pathlib, sys, types
from multiprocessing import Pool
import numpy as np, pandas as pd
from scipy.optimize import brentq, least_squares, minimize

HERE = pathlib.Path(__file__).resolve().parent
PRE = "tic152825734_"

def load(name, twin=False):
    """The fit script as a module; with `twin` the prior keeps the other side of the node twin."""
    src = (HERE / f"{PRE}fit_triple.py").read_text(encoding="utf-8")
    if twin:
        old = "and x[9] < m3 / (m_ab + m3)"
        assert src.count(old) == 1
        src = src.replace(old, "and x[9] > m3 / (m_ab + m3)")
    m = types.ModuleType(name)
    m.__file__ = str(HERE / f"{PRE}fit_triple.py")
    sys.modules[name] = m
    exec(compile(src, name, "exec"), m.__dict__)
    m.DATA = m.Data(HERE)
    return m


def init():
    global F, W
    F, W = load("fit_sampled"), load("fit_twin", True)


def twin_of(x):
    """Same sky motion and times: node + 180 deg, and the third star's share of G light on the other side of m3/m_total."""
    y, m3, mab = np.array(x), math.exp(x[8]), math.exp(x[6])
    y[9], y[5] = 2 * m3 / (mab + m3) - x[9], x[5] + math.pi
    return y


def climb(job):
    side, b, x0 = job
    m = (F, W)[side]
    s = m.scales(m.DATA)

    def cost(u):
        v = -m.ln_posterior(x0 + s * u, b)
        return v if math.isfinite(v) else 1e12

    u = np.zeros(m.NDIM)
    if cost(u) >= 1e12:
        return None
    for _ in range(3):
        u = minimize(cost, u, method="Nelder-Mead", options=dict(maxfev=9000, adaptive=True, xatol=1e-3, fatol=1e-3)).x
    return side, b, -cost(u), (x0 + s * u).tolist()


def main():
    init()
    D, out = F.DATA, {}
    post = json.loads((HERE / f"{PRE}posterior_summary.json").read_text())
    best = {b: np.array([post["best_fit"][b]["parameters"][n] for n in F.NAMES]) for b in F.BRANCHES}
    y, w = D.t_ecl - D.t_ref, D.e_ecl**-2.0

    # 1. Simple fits to the times, with the measured errors only
    _, c, k, _ = F.marginal(y, D.d_ecl, D.e_ecl**2)
    r = (y - D.d_ecl @ k) * 1440
    e = D.ecl.assign(r=r, w=w)
    g = e.groupby(["sector", "secondary"])[["r", "w"]].apply(lambda d: np.average(d.r, weights=d.w)).unstack()
    out["times"] = {"n": len(y), "chi2_straight_line": c, "rms_straight_line_min": r.std(), "median_error_s": float(np.median(D.e_ecl) * 86400),
                    "sector_mean_offsets_min": {str(s): [float(v) for v in g.loc[s]] for s in g.index},
                    "primary_secondary_correlation": float(np.corrcoef(g[False], g[True])[0, 1]), "best_points": {}}  # fmt: skip
    for b, x in best.items():
        ltt, dyn, _ = F.delays(D.t_ecl, x, D.p_in, D.t_ref)
        row = {}
        for lab, dl in (("full", ltt + dyn), ("light_travel_only_same_parameters", ltt)):
            _, c, k, _ = F.marginal(y - dl, D.d_ecl, D.e_ecl**2)
            row[lab] = {"chi2": c, "rms_min": float(((y - dl - D.d_ecl @ k) * 1440).std())}
        out["times"]["best_points"][b] = row

    # 2. Orbits from the times alone (light-travel time only), then compared with Gaia
    def shape(t, p, ec, tp):
        nu = F.true_anomaly(t, p, ec, tp)
        q = 1 / (1 + ec * np.cos(nu))
        return np.column_stack([q * np.cos(nu), q * np.sin(nu)])

    def resid(p):
        a = np.column_stack([D.d_ecl, shape(D.t_ecl, *p)]) / D.e_ecl[:, None]
        s, z = np.linalg.norm(a, axis=0), y / D.e_ecl
        return z - a / s @ np.linalg.lstsq(a / s, z, rcond=None)[0]

    jit = post["best_fit"]["prograde_low"]["derived"]["jitter_gaia_mas"]  # so that the best point's own chi2 is comparable
    var = D.e_ast**2 + jit**2

    def gaia(p):
        q = shape(D.t_ast, *p)
        a = np.column_stack([D.d_ast, D.pf, *(q[:, i] * t for i in (0, 1) for t in (D.cos_psi, D.sin_psi))])
        return float(F.marginal(D.y_ast, a, var)[1])

    fits = []
    for p0 in np.geomspace(150, 4000, 110):
        start = min(((resid((p0, e0, D.t_ref + f * p0)) ** 2).sum(), p0, e0, D.t_ref + f * p0) for e0 in (0.2, 0.5, 0.8) for f in np.arange(0, 1, 0.1))
        s = least_squares(resid, start[1:], bounds=([100, 0, -np.inf], [6000, 0.9, np.inf]), x_scale=[p0 * 0.01, 0.05, p0 * 0.02])
        fits.append({"period_d": s.x[0], "ecc": s.x[1], "t_peri_btjd": s.x[2], "chi2_times": 2 * s.cost})
    fits.sort(key=lambda f: f["chi2_times"])
    alias = []
    for f in fits:  # one entry per period, 3% apart
        if all(abs(math.log(f["period_d"] / a["period_d"])) > 0.03 for a in alias):
            alias.append({**f, "chi2_gaia": gaia((f["period_d"], f["ecc"], f["t_peri_btjd"]))})
    top = alias[0]

    # The error of the period: chi2 at fixed period, minimised over eccentricity (up to 0.9) and time of periastron. The best
    # eccentricity sits at that limit, so a symmetric error from the curvature at the best point would mean nothing.
    def profile(p, a):
        near = a["t_peri_btjd"] + round((D.t_ref - a["t_peri_btjd"]) / a["period_d"]) * a["period_d"]
        starts = sorted(((resid((p, e0, near + f * p)) ** 2).sum(), e0, near + f * p) for e0 in (0.5, 0.65, 0.75, 0.85, 0.899) for f in np.arange(-0.5, 0.5, 0.02))[:6]
        return min(2 * least_squares(lambda q: resid((p, *q)), q0[1:], bounds=([0, -np.inf], [0.9, np.inf]), x_scale=[0.05, p * 0.02]).cost for q0 in starts)

    for a in alias[:3] + [next(a for a in alias if 420 < a["period_d"] < 430)]:
        ends = []
        for sign in (-1, 1):
            f, step = (lambda p, a=a: profile(p, a) - a["chi2_times"] - 1), 0.002 * a["period_d"]
            p = a["period_d"] + sign * step
            while f(p) < 0:
                p += sign * step
            ends.append(brentq(f, p - sign * step, p, xtol=0.01))
        a["period_range_dchi2_1_d"] = ends
    gaia_p = D.cfg["outer"]["period_d"]

    # Gaia's published orbit with its period, eccentricity, phase and orientation fixed; only the size of the delay is free
    t, (g_e, g_t, g_w) = D.t_ecl, (D.cfg["outer"][k] for k in ("ecc", "t_peri_btjd", "omega_deg"))
    qr, sig = np.linalg.qr(D.d_ecl / D.e_ecl[:, None])[0], D.e_ecl
    y0 = y / sig - qr @ (qr.T @ (y / sig))

    def fixed(p, ec, tp, w):
        nu = F.true_anomaly(t, p, ec, tp)
        s = (1 - ec * ec) * np.sin(nu + w) / (1 + ec * np.cos(nu)) / sig
        s -= qr @ (qr.T @ s)
        k = s @ y0 / (s @ s)
        return float(((y0 - k * s) ** 2).sum()), float(abs(k) * 86400)

    chi_g, size = fixed(gaia_p, g_e, g_t, math.radians(g_w))
    r2, n1, n2 = np.random.default_rng(5), 20000, 200000
    phase = np.array([fixed(gaia_p, g_e, g_t + gaia_p * u, math.radians(g_w))[0] for u in r2.random(n1)])
    other = np.array([fixed(math.exp(r2.uniform(math.log(200), math.log(3000))), r2.uniform(0, 0.9), r2.uniform(0, 3000), r2.uniform(0, 2 * math.pi))[0] for _ in range(n2)])
    out["gaia_orbit_against_times"] = {
        "note": "Period, eccentricity, periastron time and argument of periastron fixed at Gaia's values; free: ephemeris and the size of the light-travel delay (either sign). "
        "Random phases keep the rest; random orbits: period log-uniform 200 to 3000 d, eccentricity 0 to 0.9, any phase and orientation.",
        "chi2_times": chi_g, "delay_semi_amplitude_s": size, "random_phases": n1, "random_phases_as_good_fraction": float((phase <= chi_g).mean()),
        "random_orbits": n2, "random_orbits_as_good": int((other <= chi_g).sum()),
        "timing_profile_at_gaia_period_dchi2": profile(gaia_p, top) - top["chi2_times"], "timing_ecc_limit": 0.9}  # fmt: skip
    rng = np.random.default_rng(0)
    rand = [gaia((top["period_d"], top["ecc"], top["t_peri_btjd"] + top["period_d"] * u)) for u in rng.uniform(size=2000)]
    single = float(F.marginal(D.y_ast, np.column_stack([D.d_ast, D.pf]), var)[1])
    out["times_alone"] = {"note": "Light-travel time only, eccentricity 0 to 0.9. chi2_gaia leaves position, motion, parallax, size and direction on the sky free; "
                          "period, eccentricity and phase come from the times. Errors include the fitted jitter.",
                          "aliases": alias[:10], "gaia_jitter_mas": jit, "chi2_gaia_no_orbit": single, "random_phases": len(rand),
                          "random_phases_as_good_fraction": float(np.mean(np.array(rand) <= top["chi2_gaia"]))}  # fmt: skip

    # 3. The node twin
    x = best["prograde_low"]
    a, b = F.ln_likelihood_parts(x, *F.DATA.args), W.ln_likelihood_parts(twin_of(x), *W.DATA.args)
    draws = pd.read_csv(HERE / f"{PRE}posterior_draws.csv")
    X, br = draws[list(F.NAMES)].to_numpy(), draws.branch.map({n: i for i, n in enumerate(F.BRANCHES)}).to_numpy()
    lt = np.array([W.ln_posterior(twin_of(v), i) for v, i in zip(X, br)])
    jobs = []
    for i, n in enumerate(F.BRANCHES):
        idx = np.where((br == i) & np.isfinite(lt))[0]
        idx = idx[np.argsort(-lt[idx])[:4]]
        jobs += [(0, i, best[n]), (1, i, twin_of(best[n]))] + [(1, i, twin_of(X[k])) for k in idx] + [(0, i, X[k]) for k in idx]
    with Pool(8, initializer=init) as pool:
        found = [f for f in pool.map(climb, jobs, chunksize=1) if f]
    rows = {}
    for i, n in enumerate(F.BRANCHES):
        rows[n] = {}
        for side, lab in enumerate(("sampled", "twin")):
            top_ = max((f for f in found if f[0] == side and f[1] == i), key=lambda f: f[2])
            m = (F, W)[side]
            p, d = m.ln_likelihood_parts(np.array(top_[3]), *m.DATA.args), m.derive(np.array(top_[3]), m.DATA)
            rows[n][lab] = {"ln_posterior": top_[2], "chi2_times": p[3], "chi2_gaia": p[4], "chi2_depths": p[5], "parameters": top_[3],
                            **{q: float(d[q]) for q in ("m_a_msun", "m_b_msun", "m3_msun", "light_fraction_3_g", "abs_g_mag_3", "mutual_inclination_deg",
                                                        "period_out_d", "ecc_out", "k_a_kms", "k_b_kms", "r_a_rsun", "r_b_rsun")}}  # fmt: skip
        rows[n]["twin_worse_by_ln_posterior"] = rows[n]["sampled"]["ln_posterior"] - rows[n]["twin"]["ln_posterior"]
    # Main-sequence mass that goes with an absolute G magnitude: Pecaut & Mamajek (2013) table, version online on 2026-12-28
    mg, ms = np.array([8.98, 9.29, 9.67, 10.05, 10.87, 11.21, 12.04]), np.array([0.47, 0.44, 0.40, 0.37, 0.27, 0.23, 0.184])
    com = post["combined"]
    g_tot = D.cfg["g_mag"] - 5 * math.log10(100 / com["parallax_mas"]["median"])
    mags = {"sampled": com["abs_g_mag_3"]["median"], "twin": g_tot - 2.5 * math.log10(com["light_fraction_3_g_of_node_twin"]["median"])}
    out["node_twin"] = {
        "unchanged_parameters": {"chi2_times": [a[3], b[3]], "chi2_gaia": [a[4], b[4]], "chi2_depths": [a[5], b[5]]},
        "refitted": rows, "abs_g_mag_3": mags, "main_sequence_mass_for_that_g_msun": {k: float(np.interp(v, mg, ms)) for k, v in mags.items()},
    }  # fmt: skip

    # 4. Eclipse depths: ours against the photometry of Stasiulis (2026), relative to Sector 1
    s = pd.read_csv(HERE / f"{PRE}stasiulis_depths.csv")
    own = D.depths.assign(w=lambda d: d.depth_err**-2)
    late = own[own.sector >= 105].groupby("secondary")[["depth", "w"]].apply(lambda d: np.average(d.depth, weights=d.w))
    first = own[own.sector == 1].set_index("secondary").depth
    dep = {"ours_sector_1_pct": {}, "ours_sectors_105_106_pct": {}, "growth_ours": {}, "growth_stasiulis": {}, "stasiulis_first_last_pct": {}}
    for sec, name in ((False, "primary"), (True, "secondary")):
        q = s[s.eclipse == ("main" if sec else "second")].sort_values("year")  # Stasiulis calls the deeper one the main eclipse
        dep["ours_sector_1_pct"][name], dep["ours_sectors_105_106_pct"][name] = 100 * first[sec], 100 * late[sec]
        dep["growth_ours"][name], dep["growth_stasiulis"][name] = late[sec] / first[sec], q.depth_pct.iloc[-1] / q.depth_pct.iloc[0]
        dep["stasiulis_first_last_pct"][name] = [q.depth_pct.iloc[0], q.depth_err_pct.iloc[0], q.depth_pct.iloc[-1], q.depth_err_pct.iloc[-1]]
    # The second program of Stasiulis (2026), and the growth as defined there: change over the largest depth
    s2 = pd.read_csv(HERE / f"{PRE}stasiulis_second_measurement.csv")
    dep.update({"stasiulis_second_first_last_pct": {}, "growth_stasiulis_second": {}, "deeper_eclipse_change_over_largest_depth_pct": {}})
    for sec, name in ((False, "primary"), (True, "secondary")):
        q = s2[s2.eclipse == ("main" if sec else "second")].sort_values("year")
        dep["stasiulis_second_first_last_pct"][name] = [q.depth_pct.iloc[0], q.error_pct.iloc[0], q.depth_pct.iloc[-1], q.error_pct.iloc[-1]]
        dep["growth_stasiulis_second"][name] = q.depth_pct.iloc[-1] / q.depth_pct.iloc[0]
    for lab, g in (("ours", dep["growth_ours"]), ("stasiulis", dep["growth_stasiulis"]), ("stasiulis_second", dep["growth_stasiulis_second"])):
        dep["deeper_eclipse_change_over_largest_depth_pct"][lab] = 100 * (1 - 1 / g["secondary"])
    out["depths"] = dep

    # 5. Gaia's epoch velocities (not fitted), folded on the pair's orbit
    rv = pd.read_csv(HERE / f"{PRE}gaia_epoch_rv.csv")
    ok = rv[rv.rv_validity_flag.astype(bool) & rv.radial_velocity.notna()]
    t, v = ok.btjd_tdb.to_numpy(), ok.radial_velocity.to_numpy()
    er = np.hypot(ok.radial_velocity_error.to_numpy(), 5.0)
    ltt, dyn, _ = F.delays(t, x, D.p_in, D.t_ref)
    pl = post["prograde_low"]
    ph = 2 * np.pi * (t - ltt - dyn - pl["t0_bjd_tdb"]["median"] + 2457000) / pl["period_in_d"]["median"]
    A = np.column_stack([np.ones(len(t)), np.sin(ph)]) / er[:, None]
    cov = np.linalg.inv(A.T @ A)
    c = cov @ (A.T @ (v / er))
    out["gaia_velocities"] = {"rows": len(rv), "with_value": int(rv.radial_velocity.notna().sum()), "valid": len(ok), "median_snr": float(rv.expected_sig_to_noise.median()),
                              "scatter_kms": float(v.std()), "added_error_kms": 5.0, "sine_amplitude_kms": float(c[1]), "sine_amplitude_err_kms": float(cov[1, 1] ** 0.5),
                              "chi2_constant": float((((v - np.average(v, weights=er**-2)) / er) ** 2).sum()), "chi2_sine": float(((v / er - A @ c) ** 2).sum()),
                              "sign": "positive = moves like star B, the brighter one, which is in front at the primary eclipse"}  # fmt: skip

    # 6. Small items
    n = pd.read_csv(HERE / f"{PRE}centroids.csv").to_numpy()[:, 2:].astype(float)
    off = n[:, :2]
    out["difference_images"] = {"n": len(off), "mean_offset_arcsec": float(np.hypot(*off.mean(0))), "error_arcsec": float(np.hypot(*(off.std(0, ddof=1) / math.sqrt(len(off))))),
                                "largest_offset_arcsec": float(np.hypot(*off.T).max()), "largest_offset_from_star_image_arcsec": float(np.hypot(*(n[:, :2] - n[:, 2:]).T).max())}  # fmt: skip
    so = com["secondary_offset_d"]["median"]
    out["inner_ecosw"] = math.pi / 2 * so / com["period_in_d"]["median"]
    out["secondary_offset_s"] = so * 86400
    out["low_tilt_weight"] = post["branch_weights"]["prograde_low"] + post["branch_weights"]["retrograde_low"]
    out["outer_orbits_covered_by_tess"] = float(np.ptp(D.t_ecl) / com["period_out_d"]["median"])
    diag = json.loads((HERE / f"{PRE}diagnostics.json").read_text())["branches"]
    out["acceptance"] = {"note": "emcee counts accepted moves only in every 100th step, which is stored; the script divided by all steps, so its figure is 100 times too low",
                         "in_diagnostics": {b: diag[b]["acceptance_fraction"] for b in diag}, "corrected": {b: 100 * diag[b]["acceptance_fraction"] for b in diag}}  # fmt: skip
    out["smallest_ess"] = min(p["ess"] for b in diag.values() for p in b["params"].values())
    (HERE / f"{PRE}package_checks.json").write_text(json.dumps(out, indent=1, default=float), encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k != "node_twin"}, indent=0, default=float)[:6000])
    for n, r in rows.items():
        print(n, "twin worse by", round(r["twin_worse_by_ln_posterior"], 2))


if __name__ == "__main__":
    main()
