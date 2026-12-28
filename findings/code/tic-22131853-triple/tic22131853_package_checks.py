#!/usr/bin/env python3
"""Checks added after the MCMC, from the small tables next to this file. No sampling. Writes tic22131853_package_checks.json.

numpy, scipy, pandas and numba; about 3 minutes. It asks: how strongly do the times support Gaia's orbit, do they find it
alone, how good are the fits against simpler ones, and does the unsampled node twin really fit as well?"""
import json, math, pathlib, sys, types
from multiprocessing import Pool
import numpy as np, pandas as pd
from scipy.optimize import least_squares, minimize

HERE = pathlib.Path(__file__).resolve().parent
PRE = "tic22131853_"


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

    # 1b. Gaia's published orbit held fixed: only the size of the light-travel delay is free (plus epoch, period, secondary offset)
    o = D.cfg["outer"]

    def held(tp=None, keep=None, flip=1.0, offsets=False, model=None):
        """(chi2 without, chi2 with the orbit, amplitude in s, its error)"""
        q = np.ones(len(y), bool) if keep is None else keep
        lin = D.d_ecl[q]
        if offsets:  # one free offset per sector instead of one epoch: only drifts within sectors count
            sec = D.ecl.sector.to_numpy()[q]
            lin = np.column_stack([*(1.0 * (sec == s_) for s_ in np.unique(sec)), lin[:, 1:]])
        nu = F.true_anomaly(D.t_ecl[q], o["period_d"], o["ecc"], o["t_peri_btjd"] if tp is None else tp)
        z = flip * (1 - o["ecc"] ** 2) / (1 + o["ecc"] * np.cos(nu)) * np.sin(nu + math.radians(o["omega_deg"]))
        a = np.column_stack([lin, z])
        c0_ = F.marginal(y[q], lin, D.e_ecl[q] ** 2)[1]
        _, c1_, k_, v_ = F.marginal(y[q], a, D.e_ecl[q] ** 2)
        return float(c0_), float(c1_), float(k_[-1] * 86400), float(v_[-1, -1] ** 0.5 * 86400)

    c0_, c1_, amp, amp_e = held()
    phases = [held(o["t_peri_btjd"] + f * o["period_d"])[1] for f in np.arange(400) / 400]
    secs = [int(v) for v in np.unique(D.ecl.sector)]
    lo_, hi_ = held(offsets=True)[:2]
    lt_x = np.sum(F.delays(D.t_ecl, best["prograde_low"], D.p_in, D.t_ref)[:2], axis=0)
    secd = np.column_stack([*(1.0 * (D.ecl.sector.to_numpy() == s_) for s_ in secs), D.d_ecl[:, 1:]])
    out["gaia_orbit_held"] = {
        "note": "Gaia DR4 'Orbital' period, eccentricity, periastron time and direction held fixed; one amplitude fitted; measured errors only. "
                "Amplitude is of (1-e^2) sin(nu+w)/(1+e cos nu), with Gaia's w. Astrometry leaves w open by 180 deg (together with the node), so Gaia does not predict the sign; a negative one means that the pair has Gaia's w + 180 deg.",
        "chi2_constant_period": c0_, "chi2_with_orbit": c1_, "gain": c0_ - c1_, "amplitude_s": amp, "amplitude_err_s": amp_e,
        "phases_tried": 400, "phases_as_good_fraction": float(np.mean(np.array(phases) <= c1_)),
        "photocentre_amplitude_s": o["a_phot_mas"] / o["parallax_mas"] * math.sin(math.radians(o["inc_deg"])) * 499.005,
        "free_sector_offsets": {"chi2_constant_period": lo_, "chi2_with_orbit": hi_, "gain": lo_ - hi_,
                                "chi2_joint_model": float(F.marginal(y - lt_x, secd, D.e_ecl**2)[1])},
        "without_sector": {str(s_): (lambda r_: {"chi2_constant_period": r_[0], "chi2_with_orbit": r_[1], "gain": r_[0] - r_[1], "amplitude_s": r_[2], "amplitude_err_s": r_[3]})(held(keep=D.ecl.sector.to_numpy() != s_)) for s_ in secs},
    }  # fmt: skip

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
        err = np.sqrt(np.diag(np.linalg.pinv(s.jac.T @ s.jac)))
        fits.append({"period_d": s.x[0], "period_err_d": err[0], "ecc": s.x[1], "ecc_err": err[1], "t_peri_btjd": s.x[2], "chi2_times": 2 * s.cost})
    fits.sort(key=lambda f: f["chi2_times"])
    alias = []
    for f in fits:  # one entry per period, 3% apart
        if all(abs(math.log(f["period_d"] / a["period_d"])) > 0.03 for a in alias):
            alias.append({**f, "chi2_gaia": gaia((f["period_d"], f["ecc"], f["t_peri_btjd"]))})
    top = alias[0]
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

    # 4. Eclipse depths: is there a trend?
    dep, err = D.depths, np.sqrt(np.diag(D.c_dep))
    out["depths"] = {}
    for sec, name in ((False, "primary"), (True, "secondary")):
        q = (dep.secondary == sec).to_numpy()
        yr = (dep.btjd[q].to_numpy() - 2857.0) / 365.25
        v, e_ = 100 * dep.depth[q].to_numpy(), 100 * err[q]
        _, c_flat, m_, _ = F.marginal(v, np.ones((q.sum(), 1)), e_**2)
        _, _, k_, cv_ = F.marginal(v, np.column_stack([np.ones(q.sum()), yr]), e_**2)
        out["depths"][name] = {"mean_pct": float(m_[0]), "chi2_constant": float(c_flat), "n": int(q.sum()), "slope_pct_per_yr": float(k_[1]), "slope_err_pct_per_yr": float(cv_[1, 1] ** 0.5)}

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
                              "scatter_kms": float(v.std()), "added_error_kms": 5.0, "sine_amplitude_kms": float(-c[1]), "sine_amplitude_err_kms": float(cov[1, 1] ** 0.5),
                              "chi2_constant": float((((v - np.average(v, weights=er**-2)) / er) ** 2).sum()), "chi2_sine": float(((v / er - A @ c) ** 2).sum()),
                              "sign": "positive = moves like star A, the brighter one, which is behind at the primary eclipse"}  # fmt: skip

    # 6. Position of the lost light, and small items
    n = pd.read_csv(HERE / f"{PRE}centroids.csv")
    off = np.hypot(n.east_arcsec, n.north_arcsec)
    mean = n[["east_arcsec", "north_arcsec"]].mean()
    out["difference_images"] = {"sectors": len(n), "eclipses": int(n.n_eclipses.sum()), "largest_offset_arcsec": float(off.max()), "smallest_offset_arcsec": float(off.min()),
                                "mean_offset_arcsec": float(np.hypot(*mean)), "error_arcsec": float(np.hypot(*(n[["east_arcsec", "north_arcsec"]].std(ddof=1) / math.sqrt(len(n))))),
                                "closest_to_g12p6_star_arcsec": float(n.to_g12p6_star_arcsec.min()), "closest_to_g14p6_star_arcsec": float(n.to_g14p6_star_arcsec.min())}  # fmt: skip
    so = com["secondary_offset_d"]["median"]
    out["inner_ecosw"] = math.pi / 2 * so / com["period_in_d"]["median"]
    out["secondary_offset_s"] = so * 86400
    out["low_tilt_weight"] = post["branch_weights"]["prograde_low"] + post["branch_weights"]["retrograde_low"]
    out["outer_orbits_covered_by_tess"] = float(np.ptp(D.t_ecl) / com["period_out_d"]["median"])
    diag = json.loads((HERE / f"{PRE}diagnostics.json").read_text())["branches"]
    out["acceptance"] = {"note": "emcee counts accepted moves only in every 100th step, which is stored; the script divided by all steps, so its figure is 100 times too low",
                         "in_diagnostics": {b: diag[b]["acceptance_fraction"] for b in diag}, "corrected": {b: 100 * diag[b]["acceptance_fraction"] for b in diag}}  # fmt: skip
    nb = pd.DataFrame(json.loads((HERE / f"{PRE}stability.json").read_text())["closed_form_model_against_nbody"])
    out["closed_form_max_error_s"] = float(nb.max_time_difference_s.max())
    key = pd.read_csv(HERE / f"{PRE}posterior_key_values.csv")
    lowq = key.branch.str.endswith("low")
    out["third_mass"] = {"low": np.percentile(key.d_m3_msun[lowq], [16, 50, 84]).tolist(), "high": np.percentile(key.d_m3_msun[~lowq], [16, 50, 84]).tolist(),
                         "note": "both senses of rotation together; the combined median lies between the two groups"}  # fmt: skip

    # 7. Where is the third star on the sky? From the draws; forecasts.json has no astrometry
    rows_ = {}
    for day in ("2027-01-01", "2027-04-29", "2027-07-01", "2028-01-01", "2029-01-01", "2030-01-01"):
        t_ = np.array([(np.datetime64(day) - np.datetime64("2000-01-01T12:00:00")) / np.timedelta64(1, "s") / 86400 + 2451545 - 2457000])
        sp_, pa_ = [], []
        for v in X:
            po_, ec_, om_, mab_, _, _, m3_ = F.unpack(v)
            a_ = (F.GM_SUN * (mab_ + m3_) * (po_ / (2 * math.pi)) ** 2) ** (1 / 3)
            p_, q_, _ = F.frame(v[5], v[4], om_)
            nu = F.true_anomaly(t_, po_, ec_, v[3])[0]
            r_ = -a_ * (1 - ec_**2) / (1 + ec_ * math.cos(nu)) * (math.cos(nu) * p_ + math.sin(nu) * q_) * v[10]  # third star relative to the pair
            sp_.append(math.hypot(r_[0], r_[1])); pa_.append(math.degrees(math.atan2(r_[1], r_[0])) % 360)
        ref = math.degrees(math.atan2(np.mean(np.sin(np.radians(pa_))), np.mean(np.cos(np.radians(pa_))))) % 360
        rel = (np.array(pa_) - ref + 180) % 360 - 180
        q1, q2, q3 = np.percentile(sp_, [16, 50, 84])
        g1, g2, g3 = np.percentile(rel, [16, 50, 84])
        rows_[day] = {"separation_mas": q2, "minus": q2 - q1, "plus": q3 - q2, "position_angle_deg": (ref + g2) % 360, "pa_minus": g2 - g1, "pa_plus": g3 - g2, "position_angle_node_twin_deg": (ref + g2 + 180) % 360}
    out["third_star_on_sky"] = {"note": "Derived from the thinned posterior draws; angle of the third star from the pair, north through east", "dates": rows_}

    # 8. The 2027 forecast, separately for the two tilt groups. A median over both would lie where neither group does
    fc = json.loads((HERE / f"{PRE}forecasts.json").read_text())
    line = fc["linear_ephemeris"]
    lin_ = np.array([line["bjd_tdb_primary"] - 2457000 - D.t_ref, line["period_d"], line["secondary_offset_d"]])
    cyc_ = np.array([v["cycle"] for v in fc["eclipses"]], float)
    sec_ = np.array([v["type"] == "secondary" for v in fc["eclipses"]])
    base_ = D.t_ref + D.ephemeris_design(cyc_, sec_) @ lin_
    eph_ = np.column_stack([draws.t0_btjd_conditional - D.t_ref, draws.period_in_d_conditional, draws.secondary_offset_d_conditional])
    oc_ = np.array([(F.predict(v, q, cyc_, sec_, D)[0] - base_) * 1440 for v, q in zip(X, eph_)])
    peri_ = (draws.t_peri + 2 * np.exp(draws.ln_p_out)).to_numpy()
    high_ = draws.branch.str.endswith("high").to_numpy()

    def rng68(v):
        lo, mid, hi = np.percentile(v, [16, 50, 84])
        return {"median": mid, "plus": hi - mid, "minus": mid - lo}

    grp = {"low": ~high_, "high": high_}
    tab = []
    for k_, v in enumerate(fc["eclipses"]):
        g_ = {n: rng68(oc_[q, k_]) for n, q in grp.items()}
        gap_ = g_["low"]["median"] - g_["high"]["median"]
        near_ = (g_["low"]["minus"], g_["high"]["plus"]) if gap_ > 0 else (g_["low"]["plus"], g_["high"]["minus"])  # the sides that face each other
        tab.append({"cycle": v["cycle"], "type": v["type"], "utc_barycentric": v["utc_barycentric"], "constant_period_bjd_tdb": 2457000 + base_[k_],
                    **{f"{n}_offset_min": g_[n] for n in g_}, "gap_min": gap_, "gap_sigma": gap_ / math.hypot(*near_)})  # fmt: skip
    out["forecast_by_tilt"] = {
        "note": "Offsets from the constant period of forecasts.json, medians and 68% ranges of the thinned posterior draws of each tilt group (both senses of rotation together). "
                "swing_min: largest minus smallest offset of the primary eclipses in the window.",
        "draws": {n: int(q.sum()) for n, q in grp.items()},
        "swing_min": {n: rng68(np.ptp(oc_[q][:, ~sec_], axis=1)) for n, q in grp.items()},
        "periastron_btjd": {n: rng68(peri_[q]) for n, q in grp.items()}, "eclipses": tab,
    }  # fmt: skip
    out["smallest_ess"] = min(p["ess"] for b in diag.values() for p in b["params"].values())
    (HERE / f"{PRE}package_checks.json").write_text(json.dumps(out, indent=1, default=float), encoding="utf-8")
    print(json.dumps({k: v for k, v in out.items() if k != "node_twin"}, indent=0, default=float)[:6000])
    for n, r in rows.items():
        print(n, "twin worse by", round(r["twin_worse_by_ln_posterior"], 2))


if __name__ == "__main__":
    main()
