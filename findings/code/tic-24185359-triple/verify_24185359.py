#!/usr/bin/env python3
"""Check the TIC 24185359 package. Exit code 0 only if every check passes.

Part 1  the numbers printed in the documents against the JSON and CSV files (this shows only that they were copied correctly)
Part 2  the main results recomputed from the data, with code written apart from the fit script where possible
Part 3  the fit script on its own, files, sizes, copies, Skydex rules, private paths, e-mail addresses, wording and secrets
The three parts are counted separately at the end.
Not checked: the photometry, the eclipse timing and the sampling itself, and the literature facts entered by hand.
Works in the source folder, in a Skydex checkout and in the flat Zenodo folder. Needs numpy, scipy, pandas, PyYAML, Pillow.
Does not sample. Takes about two minutes."""
import datetime as dt, functools, importlib.util, json, math, pathlib, re, shutil, subprocess, sys, tempfile, zipfile

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
print = functools.partial(print, flush=True)
import numpy as np, pandas as pd, yaml
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
ID, PRE = "tic-24185359-triple", "tic24185359_"
if (HERE / "skydex_entry").is_dir():
    LAYOUT, FIND = "source", HERE / "skydex_entry/findings"
elif (HERE / f"{ID}.md").exists():
    LAYOUT, FIND = "zenodo", HERE
else:
    LAYOUT, FIND = "skydex", HERE.parents[1]
FLAT = LAYOUT == "zenodo"
CODE = HERE if FLAT else FIND / "code" / ID
ASSETS = HERE if FLAT else FIND / "assets" / ID
ENTRY = FIND / f"{ID}.md"
FIGS = ("etv_fit", "gaia_orbit", "phase_fold")


def module(name, path):
    sp = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


results = {"printed": [], "science": [], "files": []}
part = "printed"


def ok(name, cond, detail="", quiet=False):
    results[part].append(bool(cond))
    if not cond or not quiet:
        print(f"[{'PASS' if cond else 'FAIL'}] {name}" + (f": {detail}" if detail else ""))


def near(name, got, want, tol):
    ok(name, abs(got - want) <= tol, f"{got:.8g} against {want:.8g} (tolerance {tol:.2g})")


cl = module("claims", CODE / f"{PRE}claims.py")
cl.TEMPLATE_DIRS.append(HERE / "templates")
P, D, K, com, T, S, G, F, H = cl.P, cl.D, cl.K, cl.com, cl.T, cl.S, cl.G, cl.F, cl.H

# ---------------------------------------------------------------- Part 1: numbers in the documents
docs = {"summary": ENTRY, "notes": CODE / f"{PRE}notes.md"}
if LAYOUT == "source":  # part 3 checks that the entry and its notes are byte-identical to these two
    docs = {"summary": HERE / "summary.md", "notes": HERE / "notes.md", "metadata": HERE / "metadata.json", "zenodo": HERE / "zenodo/README.md"}
if FLAT:
    docs |= {"metadata": HERE / "metadata.json", "zenodo": HERE / "README.md"}
print("== 1. Numbers in the documents ==")
for doc, path in docs.items():
    text, tpl, pos, n_num, n_static, bad = path.read_text(encoding="utf-8"), cl.parts(doc), 0, 0, 0, []
    for i, s in enumerate(tpl):
        want = s if i % 2 == 0 else cl.value(s)
        if i % 2 == 0:  # fixed text: must be there, and its numbers must be listed as identifiers, dates and so on
            rest = s
            for pat, _why in cl.STATIC:
                rest = re.sub(pat, lambda m: "\x00" * len(m[0]), rest, flags=re.M)
            loose = [m for m in cl.NUMBER.finditer(rest)]
            n_static += len(cl.NUMBER.findall(s))
            for m in loose:
                ctx = s[max(0, m.start() - 30) : m.end() + 25].replace("\n", " ")
                bad.append(f"no source for '{m[0]}' in '{ctx}'")
        if text.startswith(want, pos):
            pos += len(want)
            if i % 2:
                n_num += len(cl.NUMBER.findall(want))
                results[part] += [True] * len(cl.NUMBER.findall(want))
        else:
            k = next((k for k in range(min(len(want), len(text) - pos)) if want[k] != text[pos + k]), 0)
            bad.append(f"document has '{text[pos + max(0, k - 30):pos + k + 30]}', source gives '{want[max(0, k - 30):k + 30]}'")
            break
    if pos != len(text) and not bad:
        bad.append("extra text at the end")
    ok(f"{doc}: {n_num} printed values equal their sources; {n_static} fixed numbers (names, dates, limits) are listed", not bad, "; ".join(bad[:60]))

ent = yaml.safe_load(ENTRY.read_text(encoding="utf-8").split("---", 2)[1])
part = "files"
secs = {int(x) for x in re.findall(r"\d+", ent["data"]["release"].split(";")[0])}
ok("sectors named in the entry are those of the table of times", secs == set(cl.SECTORS), str(sorted(secs)))
near("entry position against context file: RA", ent["coords"]["ra_deg"], cl.X.star.ra_deg, 1e-7)
near("entry position against context file: Dec", ent["coords"]["dec_deg"], cl.X.star.dec_deg, 1e-7)

# ---------------------------------------------------------------- Part 2: results recomputed
part = "science"
print("\n== 2. Results recomputed ==")
GM, AU_MIN, DAY = 2.9591220828559e-4, 499.004784 / 60, 86400.0
r = cl.ROWS
t, y, er, cyc = r.btjd.to_numpy(), r.oc_min.to_numpy(), np.hypot(r.err_min, 0.15).to_numpy(), r.cycle.to_numpy(float)
lin = np.column_stack([np.ones(len(t)), (cyc - 1000) / 1000])
g = cl.gaia
P0, E0, W0, TP0 = g.period, g.eccentricity, math.radians(g.arg_periastron), 936.875 + g.t_periastron


def wls(A, v, s):
    """Weighted linear fit: parameters, their errors, chi2"""
    B = A / s[:, None]
    n = np.linalg.norm(B, axis=0)
    q = np.linalg.lstsq(B / n, v / s, rcond=None)[0] / n
    return q, np.sqrt(np.diag(np.linalg.pinv((B / n).T @ (B / n)))) / n, float((((v - A @ q) / s) ** 2).sum())


def orbit(tt, p, ec, tp):
    """r cos(nu) and r sin(nu) for an orbit of size 1; Newton's method kept inside a shrinking bracket"""
    M = np.mod(2 * np.pi * (tt - tp) / p, 2 * np.pi)
    E = M + 0.85 * ec * np.sign(np.sin(M))
    lo, hi = M - ec - 1e-12, M + ec + 1e-12
    for _ in range(30):
        f = E - ec * np.sin(E) - M
        lo, hi = np.where(f < 0, E, lo), np.where(f >= 0, E, hi)
        N = E - f / (1 - ec * np.cos(E))
        E = np.where((N >= lo) & (N <= hi), N, (lo + hi) / 2)
    return np.column_stack([np.cos(E) - ec, math.sqrt(1 - ec**2) * np.sin(E)])


def delay(tt, p=P0, ec=E0, w=W0, tp=TP0):
    return orbit(tt, p, ec, tp) @ [math.sin(w), math.cos(w)]


# Times
near("number of eclipses", r.n.sum(), T.n_eclipses, 0)
ql, _, chi_line = wls(lin, y, er)
near("χ² of a constant period", chi_line, T.chi2_constant, 1e-3)
near("χ² of a steadily changing period", wls(np.column_stack([lin, lin[:, 1] ** 2]), y, er)[2], T.chi2_quadratic, 1e-3)
near("spacing of the eclipses, straight line (d)", cl.TT.P + ql[1] / 1000 / 1440, cl.LINE_SPACING, 1e-10)
full_a = np.column_stack([lin, delay(t)])
qo, eo, chi_o = wls(full_a, y, er)
near("Gaia's orbit held fixed: χ² of the times", chi_o, T.chi2_gaia_orbit, 1e-3)
near("Gaia's orbit held fixed: amplitude (min)", qo[2], T.amplitude, 1e-4)
near("spacing of the eclipses once the delay is removed (d)", cl.TT.P + qo[1] / 1000 / 1440, T.eclipse_spacing_d, 1e-10)
near("error of the amplitude (min)", eo[2], T.amplitude_err, 1e-4)
for s_ in cl.SECTORS:
    k = (r.sector != s_).to_numpy()
    q_, e_, c_ = wls(full_a[k], y[k], er[k])
    w = T.without_sector[str(s_)]
    ok(f"without Sector {s_}: both χ² and the amplitude", max(abs(c_ - w["chi2_orbit"]), abs(wls(lin[k], y[k], er[k])[2] - w["chi2_constant"]), abs(q_[2] - w["amplitude"])) < 1e-3, f"{c_:.1f}, {abs(q_[2]):.2f} ± {e_[2]:.2f} min")
free = np.column_stack([*((r.sector == s_).to_numpy(float) for s_ in cl.SECTORS), lin[:, 1]])
near("free offsets per sector: what Gaia's orbit still gains", wls(free, y, er)[2] - wls(np.column_stack([free, delay(t)]), y, er)[2], T.gain_with_free_sector_offsets, 1e-3)
qp, ep, _ = wls(np.column_stack([full_a, r.parity.to_numpy(float)]), y, er)
ok("odd minus even eclipses (min)", abs(qp[3] - T.odd_minus_even_min[0]) < 1e-4 and abs(ep[3] - T.odd_minus_even_min[1]) < 1e-4, f"{qp[3]:.2f} ± {ep[3]:.2f}")
ok("the sectors run from 2020 to 2025", list(cl.YEAR.values()) == [2020, 2021, 2023, 2025])

# Chance rate, with other random numbers and a projection instead of a fit for every orbit
rg = np.random.default_rng(2024)
Qm = np.linalg.qr(lin / er[:, None])[0]
proj = lambda v: v - Qm @ (Qm.T @ v)
yy, hit, N = proj(y / er), np.zeros(3), 20000
for _ in range(N):
    z = proj(delay(t, P0, rg.uniform(0, 0.8), rg.uniform(0, 2 * np.pi), rg.uniform(0, P0)) / er)
    a_ = z @ yy / (z @ z)
    c_ = yy @ yy - a_**2 * (z @ z)
    hit += [c_ <= chi_o, c_ <= chi_o + 4, c_ <= chi_o + 4 and 7.5 <= abs(a_) <= 10.3]
hit /= N
near("chance rate: fits as good as Gaia's orbit", hit[0], K.chance.as_good, 0.004)
near("chance rate: within Δχ² = 4", hit[1], K.chance.within_4, 0.012)
near("chance rate: and with the expected amplitude", hit[2], K.chance.within_4_and_amplitude_7p5_to_10p3, 0.009)
n_ok = 0
for p in np.geomspace(300, 5000, 40):
    n_ok += min(wls(np.column_stack([lin, orbit(t, p, ec, 2100 + f * p)]), y, er)[2] for ec in (0.2, 0.5, 0.8) for f in np.arange(0, 1, 1 / 20)) <= chi_o + 4
ok("own coarse scan: many other outer periods fit the times as well", n_ok >= 16 and K.periods.within_4 / K.periods.n > 0.4, f"{n_ok} of 40; the package's finer scan {K.periods.within_4} of {K.periods.n}")

# Astrometry: Thiele-Innes orbit, nothing taken from the fit script but the extra error of the best point
tr = cl.transits
ps, yr = np.radians(tr.psi_deg.to_numpy()), (tr.btjd.to_numpy() - 936.875) / 365.25
sn, cs, tg, yg = np.sin(ps), np.cos(ps), tr.btjd.to_numpy(), tr.y.to_numpy()
sg = np.hypot(tr.err.to_numpy(), K.astrometry.extra_error_mas)
base = np.column_stack([sn, cs, yr * sn, yr * cs, tr.pf])
near("number of Gaia transits", len(tr), K.astrometry.n, 0)
near("Gaia χ² without an orbit", wls(base, yg, sg)[2], K.astrometry.chi2_no_orbit, 0.01)
sky = lambda p, ec, tp: np.column_stack([base, *(orbit(tg, p, ec, tp)[:, i] * v for i in (0, 1) for v in (cs, sn))])
from scipy.optimize import minimize

b = minimize(lambda x: wls(sky(P0 + 10 * x[0], E0 + 0.05 * x[1], TP0 + 10 * x[2]), yg, sg)[2], np.zeros(3), method="Nelder-Mead", options=dict(xatol=1e-4, fatol=1e-4, maxiter=2000))
p_, e_, tp_ = P0 + 10 * b.x[0], E0 + 0.05 * b.x[1], TP0 + 10 * b.x[2]
ok("own free orbit through the transits: χ² at or just below the joint fit", -8 < b.fun - K.astrometry.chi2_best_joint < 0.01, f"{b.fun:.1f} against {K.astrometry.chi2_best_joint:.1f}")
near("its period against Gaia DR4 (d)", p_, P0, 3 * g.period_error)
near("its eccentricity against Gaia DR4", e_, E0, 3 * g.eccentricity_error)
qa = wls(sky(p_, e_, tp_), yg, sg)[0]
A_, B_, F_, G_ = qa[5:9]
u_, v_ = (A_**2 + B_**2 + F_**2 + G_**2) / 2, A_ * G_ - B_ * F_
size = math.sqrt(u_ + math.sqrt(u_**2 - v_**2))
near("its orbit of the light centre against Gaia DR4 (mas)", size, g.semi_major_axis, 4 * g.semi_major_axis_error)
near("its inclination against Gaia DR4 (deg)", math.degrees(math.acos(v_ / size**2)), g.inclination, 4 * g.inclination_error)
near("its parallax against Gaia DR4 (mas)", qa[4], g.parallax, 4 * g.parallax_error)

# Posterior from the draws, with the formulas written out here
dr = pd.concat([pd.read_csv(CODE / f"{PRE}posterior_draws_{i}.csv") for i in (1, 2)], ignore_index=True)
ec, mt, sb = dr.sqrte_cosw**2 + dr.sqrte_sinw**2, dr.m1 + dr.m_ab, np.sqrt(1 - dr.cos_i**2)
ma, mb = dr.m_ab / (1 + dr.q_ba), dr.m_ab * dr.q_ba / (1 + dr.q_ba)
ao = np.cbrt(GM * mt * (dr.P_out / 2 / np.pi) ** 2)
ai = np.cbrt(GM * dr.m_ab * (cl.P_IN / 2 / np.pi) ** 2)
kms = 149597870.7 / DAY
own = dict(P_out_d=dr.P_out, ecc_out=ec, omega_binary_deg=np.degrees(np.arctan2(dr.sqrte_sinw, dr.sqrte_cosw)) % 360, T_peri_btjd=dr.T_peri, i_out_deg=np.degrees(np.arccos(dr.cos_i)), node_deg=np.degrees(dr.node) % 360,
           parallax_mas=dr.plx, m1_msun=dr.m1, m_pair_msun=dr.m_ab, m_a_msun=ma, m_b_msun=mb, m_total_msun=mt, a_out_au=ao, a_in_rsun=ai / 0.00465047, i_in_deg=np.degrees(np.arccos(dr.cos_i_in)),
           ltt_K_min=dr.m1 / mt * ao * sb * AU_MIN, K1_out_kms=2 * np.pi * dr.m_ab / mt * ao * sb / dr.P_out / np.sqrt(1 - ec**2) * kms, K_in_kms=np.pi * ai / cl.P_IN * kms)  # fmt: skip
for n, v in own.items():
    lo, mid, hi = np.percentile(v, [15.9, 50, 84.1])
    w = com[n]
    ok(f"{n}: median and 68% range from {len(dr)} draws", max(abs(mid - w.median), abs(hi - mid - w.plus), abs(mid - lo - w.minus)) < 2e-3 * (w.plus + w.minus) + 2e-6 * abs(mid), f"{mid:.5g} (+{hi - mid:.3g}/−{mid - lo:.3g})")
near("share of draws in which star b is the heavier", (mb > ma).mean(), G.share_b_heavier, 1e-9)
i1, i2 = np.degrees(np.arccos(dr.cos_i)), np.degrees(np.arccos(dr.cos_i_in))
low = np.minimum(abs(i1 - i2), abs(i1 - 180 + i2))
ok("smallest tilt that the two inclinations allow (deg)", abs(low.median() - G.smallest_tilt_deg) < 1e-4 and abs(np.percentile(low, 2.3) - G.smallest_tilt_lo95_deg) < 1e-3 and abs(180 - low.median() - G.largest_tilt_deg) < 1e-4, f"{low.median():.1f}")
near("outer over inner orbit size", (ao / ai).median(), G.size_ratio.median, 0.01)
ma01 = 2.8 / (1 - ec) * ((1 + dr.m1 / dr.m_ab) * (1 + ec) / np.sqrt(1 - ec)) ** 0.4
near("orbit size over the Mardling-Aarseth limit", (ao / ai / ma01).median(), G.mardling_aarseth_ratio, 0.002)

# The packaged fit script at the best point
ck = module("checks", CODE / f"{PRE}package_checks.py")
fit = ck.fit
xb = np.array(P.best)
near("fit script at the best point: ln(posterior)", fit.ln_posterior(xb), P.best_ln_posterior, 1e-6)
near("fit script at the best point: χ² of the times", fit.model(xb)[1], G.chi2_at_best, 1e-6)
_, ep_, tpb, wb = xb[0], xb[1] ** 2 + xb[2] ** 2, xb[3], math.atan2(xb[2], xb[1])
mtb = xb[7] + xb[8]
own_ltt = xb[7] / mtb * (GM * mtb * (xb[0] / 2 / math.pi) ** 2) ** (1 / 3) * math.sqrt(1 - xb[4] ** 2) * AU_MIN * delay(t, xb[0], ep_, wb, tpb)
near("light-travel delay at the best point, own code, largest difference (min)", np.abs(own_ltt - fit.model(xb, True)["_ltt"]).max(), 0, 1e-4)
near("χ² of the times without the direct pull", wls(lin, y - own_ltt, er)[2], G.ltt_only_chi2_at_best, 1e-3)
full = [fit.model(x, True) for x in dr[fit.NAMES].to_numpy()]
for n in ("light_pair_G", "a_phot_mas", "R_a_rsun", "R_b_rsun", "dyn_semi_range_min", "chi2_times", "chi2_astrometry", "chi2_eclipses", "chi2_mags"):
    near(f"{n} from the draws, with the packaged fit script", np.median([d[n] for d in full]), com[n].median, 1e-6 * max(1, abs(com[n].median)))
fl, plx_a = np.array([d["light_pair_G"] for d in full]), (dr.plx * ao).to_numpy()
near("orbit of the light centre from masses and light share, own formula, largest difference (mas)", np.abs(np.abs(plx_a * (dr.m1 / mt - 1 + fl)) - [d["a_phot_mas"] for d in full]).max(), 0, 1e-4)

# Convergence from the walker means and variances, and from the autocorrelation functions
mo, ac = pd.read_csv(CODE / f"{PRE}chain_moments.csv"), pd.read_csv(CODE / f"{PRE}chain_autocorrelation.csv")
worst_r = worst_t = 0
nh = mo.steps.iloc[0]
for n, d in D["params"].items():
    rh = math.sqrt((nh - 1) / nh + mo[f"mean_{n}"].var(ddof=1) / mo[f"var_{n}"].mean())
    tau = 2 * np.cumsum(ac[n].to_numpy()) - 1
    tau = tau[np.argmax(np.arange(len(tau)) >= 5 * tau)]
    worst_r, worst_t = max(worst_r, abs(rh - d["split_rhat"])), max(worst_t, abs(tau / d["tau_int"] - 1))
near("split R-hat of all parameters from the chain moments, largest difference", worst_r, 0, 2e-5)
near("autocorrelation times, largest relative difference", worst_t, 0, 2e-4)
ok("convergence limits are met", D.converged and D.max_rhat < D.limits.max_rhat and D.n_steps / D.max_tau_int > D.limits.min_steps_per_tau and abs(cl.min_ess - D.n_steps * D.n_walkers / D.max_tau_int) < 1, f"R-hat {D.max_rhat:.4f}, {D.n_steps / D.max_tau_int:.0f} autocorrelation times")

# Other surveys: the likelihood written out here, with the depths of the best point
arch = pd.read_csv(CODE / f"{PRE}archival_points.csv")


def survey_total(a):
    """-2 ln(likelihood) of all surveys but Gaia, for a delay of a times the shape of the light centre's orbit"""
    q = wls(lin, y - a * delay(t), er)[0]
    tot = 0
    for n, d in arch[arch.survey != "Gaia-G"].groupby("survey"):
        tt, half = d.btjd.to_numpy(), d.exposure_d.iloc[0] / 2
        k = np.round((tt - cl.TT.T0) / cl.TT.P)
        x = tt - cl.TT.T0 - k * cl.TT.P - (q[0] + q[1] * (k - 1000) / 1000 + a * delay(tt)) / 1440
        shp = np.mean([np.clip((1 - np.abs(x + o) * 2 / cl.TT.width_d) / (1 - cl.TT.flat), 0, 1) for o in np.linspace(-half, half, 7)], axis=0)
        z = (d.dip.to_numpy() - S.by_survey[n].model_depth * shp) / d.err.to_numpy()
        tot -= 2 * np.log(0.98 * np.exp(-z * z / 2) + 0.002).sum()
    return tot


s0, s8 = survey_total(0), survey_total(-8)
near("other surveys: Δχ² of Gaia's orbit over a constant period", s0 - s8, S.orbit_over_constant, 1e-3)
near("other surveys: over the opposite sign", survey_total(8) - s8, S.orbit_over_reversed, 1e-3)
near("other surveys: best amplitude on a coarse grid (min)", max(range(4, 17), key=lambda a: -survey_total(-a)), S.best_amplitude, 0.5)
near("points of the other surveys", (arch.survey != "Gaia-G").sum(), S.points, 0)

# Depths
dp, de = r.depth.to_numpy() / 1e4, r.depth_err.to_numpy() / 1e4
par = r.parity.to_numpy(float)
q1, _, c1 = wls(np.column_stack([1 - par, par]), dp, de)
q2, e2, c2 = wls(np.column_stack([1 - par, par, (t - t.mean()) / 365.25]), dp, de)
near("depths: χ² of one value each for even and odd", c1, H.constant.chi2, 1e-3)
near("depths: even minus odd (percentage points)", q1[0] - q1[1], H.constant.even_minus_odd_pct, 1e-6)
ok("depths: common trend", abs(c2 - H.trend.chi2) < 1e-3 and abs(q2[2] - H.trend.values_pct[2]) < 1e-6, f"{q2[2]:.3f} ± {e2[2]:.3f} per year, χ² {c2:.0f}")

# Forecast
fc = cl.fcast
ref = cl.TT.T0 + fc.cycle * cl.TT.P + 2457000
near("constant-period times of the forecast, largest difference (d)", np.abs(ref + (ql[0] + ql[1] * (fc.cycle - 1000) / 1000) / 1440 - fc.constant_period_bjd_tdb).max(), 0, 2e-8)
near("offsets of the forecast, largest difference (min)", np.abs((fc.bjd_tdb - fc.constant_period_bjd_tdb) * 1440 - fc.offset_from_constant_period_min).max(), 0, 1e-4)
z0 = dt.datetime(2000, 1, 1, 12)
gap = [abs((z0 + dt.timedelta(days=b - 2451545.0, seconds=-69.184) - dt.datetime.fromisoformat(u)).total_seconds()) for b, u in zip(fc.bjd_tdb, fc.utc_barycentric)]
ok("UTC labels of the forecast", max(gap) < 1.2, f"largest difference {max(gap):.2f} s")
cy = fc.cycle.to_numpy()
f_ = fit.forecast(full, cy, seed=77)  # other random numbers for the ephemeris than in the table
lo, mid, hi = np.percentile(f_, [15.9, 50, 84.1], axis=0)
near("forecast from all draws, largest difference of the medians (min)", np.abs(mid / 1440 + ref - fc.bjd_tdb).max() * 1440, 0, 0.12)
ok("forecast errors from all draws", np.abs((hi - lo) / (fc.plus_min + fc.minus_min) - 1).max() < 0.08, f"largest relative difference {np.abs((hi - lo) / (fc.plus_min + fc.minus_min) - 1).max():.3f}")
i, j = np.searchsorted(cy, [F.from_cycle, F.to_cycle])
near("change of the offset over the forecast window (min)", np.median(f_[:, j] - f_[:, i]) - ql[1] * (cy[j] - cy[i]) / 1000, F.change_min.median, 0.05)
near("next periastron", (dr.T_peri + 3 * dr.P_out).median(), F.periastron_btjd.median, 1e-4)

# Small tables
cen = pd.read_csv(CODE / f"{PRE}centroids.csv")
ok("offsets of the lost light", all(abs(21 * math.hypot(q.dx_px, q.dy_px) - K.offsets_arcsec[str(int(q.sector))]) < 1e-6 for q in cen.itertuples()), f"at most {max(K.offsets_arcsec.values()):.1f} arcsec")
rv = pd.read_csv(CODE / f"{PRE}gaia_epoch_rv.csv")
ok("Gaia velocities: epochs, valid ones, signal-to-noise", (len(rv), int((rv.valid & rv.radial_velocity.notna()).sum())) == (K.gaia_velocities.epochs, K.gaia_velocities.valid) and abs(rv.expected_sig_to_noise.median() - K.gaia_velocities.median_snr) < 1e-6)
near("largest dip found anywhere in the half-period search (ppm)", pd.read_csv(CODE / f"{PRE}half_period_search.csv").depth_ppm.abs().max(), 0, 2000)
near("one normal dwarf as companion fails", ck.explain(1, -1, abs(T.amplitude), T.amplitude_err)["chi2"], cl.Q.one_star.chi2, 0.5)

# ---------------------------------------------------------------- Part 3: files
part = "files"
print("\n== 3. Files and rules ==")
# The fit script alone in an empty folder, in a fresh isolated interpreter in which the author's own package cannot be found
FITPY, TABLES = f"{PRE}fit_triple.py", ("tess_times.json", "gaia_transits.csv", "fold.csv", "dwarf_sequence.csv")
BLOCK = """import sys, runpy, importlib.util
class Block:
    def find_spec(self, name, path=None, target=None):
        if name.split('.')[0] == 'astromoy':
            raise ModuleNotFoundError('blocked: ' + name)
sys.meta_path.insert(0, Block())
"""
LOAD = BLOCK + """import pathlib
sp = importlib.util.spec_from_file_location('fit', sys.argv[1])
m = importlib.util.module_from_spec(sp); sys.modules['fit'] = m; sp.loader.exec_module(m)
d = m.use(pathlib.Path(sys.argv[2]))
print(len(d.t), len(d.tg), len(d.folds), round(m.ln_posterior(m.start()), 6), 'astromoy' in sys.modules)
"""
HELP = BLOCK + "sys.argv = sys.argv[1:]\nrunpy.run_path(sys.argv[0], run_name='__main__')\n"


def alone(code, *args, cwd):
    q = subprocess.run([sys.executable, "-I", "-B", "-c", code, *map(str, args)], cwd=cwd, capture_output=True, text=True, encoding="utf-8", timeout=600)
    return q.returncode, q.stdout.strip(), q.stderr.strip()[-300:]


with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    want = f"{len(t)} {len(tg)} 4 {round(fit.ln_posterior(fit.start()), 6)} False"
    for lab, sub, pre in (("packaged file names", "a", PRE), ("plain file names", "b", ""), ("plain names in a subfolder inputs", "c", "inputs/")):
        (tmp / sub / "inputs").mkdir(parents=True)
        shutil.copyfile(CODE / FITPY, tmp / sub / FITPY)
        for f in TABLES:
            shutil.copyfile(CODE / f"{PRE}{f}", tmp / sub / f"{pre}{f}")
        rc, so, se = alone(LOAD, tmp / sub / FITPY, tmp / sub, cwd=tmp / sub)
        ok(f"the fit script alone: import, data and one likelihood, {lab}", rc == 0 and so == want, so or se)
    rc, so, se = alone(HELP, tmp / "a" / FITPY, "--help", cwd=tmp / "a")
    ok("the fit script alone: --help", rc == 0 and all(w in so for w in ("--steps", "--walkers", "--thin", "--workers", "--inputs", "--outputs")), se or f"{len(so)} characters")
fit_src = (CODE / FITPY).read_text(encoding="utf-8")
used = {m[1] for m in re.finditer(r"^\s*(?:from|import) ([A-Za-z_]\w*)", fit_src, re.M)}
ok("the fit script needs only public packages", used <= set(sys.stdlib_module_names) | {"numpy", "pandas", "scipy", "emcee"}, ", ".join(sorted(used - set(sys.stdlib_module_names))))
ok("the documented command is that of the run", "--steps 40000 --walkers 96 --thin 10 --workers 8" in cl.run_command and cl.run_command in fit_src
   and all(cl.run_command in docs[d].read_text(encoding="utf-8") for d in docs if d in ("notes", "zenodo")), cl.run_command)  # fmt: skip
PINS = ("emcee==3.1.6", "h5py==3.12.1")
ok("pinned versions are documented", all(v in docs[d].read_text(encoding="utf-8") for d in docs if d in ("notes", "zenodo") for v in PINS), ", ".join(PINS))
for f in FIGS:
    p = ASSETS / f"{f}.webp"
    im = Image.open(p)
    ok(f"{f}.webp", im.format == "WEBP" and p.stat().st_size <= 150 * 1024 and min(im.size) >= 900, f"{im.size[0]} × {im.size[1]}, {p.stat().st_size / 1024:.0f} KB (limit 150)")
    if LAYOUT != "skydex":
        p = (HERE if FLAT else HERE / "figs") / f"{f}.png"
        ok(f"{f}.png", p.exists() and Image.open(p).size == im.size)
sky = [ENTRY, *CODE.iterdir()] if FLAT else [p for p in (ENTRY, *CODE.rglob("*"), *ASSETS.rglob("*")) if p.is_file()]
ok("no file over 500 KB, no binary or cache files", all(p.stat().st_size <= 500 * 1024 or p.suffix == ".png" for p in sky) and not any(p.suffix in (".pyc", ".npz", ".h5", ".fits", ".zip") for p in sky), f"{len(sky)} files, {sum(p.stat().st_size for p in sky) / 1e6:.2f} MB")
if not FLAT:
    ok("Skydex totals: at most 100 files and 5 MB", len(sky) <= 100 and sum(p.stat().st_size for p in sky) < 5e6)
need = "id name short_description claim claim_type status kind uat moving discoverer discovered_date viewer images coords identifiers summary_rows viewer_data reproduce credit data known_check reported_to".split()
ok("entry has every field of the earlier entries", list(ent) == need, ", ".join(set(need) ^ set(ent)))
ok("entry id, status, viewer", ent["id"] == ID and ent["status"] == "candidate" and ent["claim_type"] == "link" and ent["viewer"] == "data-plot" and ent["reported_to"] == "not yet")
ok("short description at most 120 characters", len(ent["short_description"]) <= 120, str(len(ent["short_description"])))
ok("discoverer", ent["discoverer"] == "Saurabh Prakash (@lightninGod100)")
fin = lambda v: isinstance(v, (int, float)) and math.isfinite(v)
ser = ent["viewer_data"]["plot"]["series"]
ok("plot series are labelled and finite", len(ser) == 3 and all(s["label"] and s["points"] and all(len(r) in (2, 3) and all(map(fin, r)) for r in s["points"]) for s in ser), ", ".join(f"{s['label']} {len(s['points'])}" for s in ser))
body = ENTRY.read_text(encoding="utf-8").split("---", 2)[2]
ok("body at most 900 words, sections in order", len(body.split()) <= 900 and re.findall(r"^## (.+)$", body, re.M) == ["Plain-language summary", "What was known", "Methods", "Results", "Limits", "Next test"], f"{len(body.split())} words")
paths = [f["path"] for f in ent["reproduce"]["files"]] + [ent["images"]["figure"]]
ok("every file named in the entry exists", all(((HERE / pathlib.Path(p).name) if FLAT else FIND.parent / p).exists() for p in paths), f"{len(paths)} files")
text = {p: p.read_text(encoding="utf-8", errors="replace") for p in sky if p.suffix in (".md", ".json", ".csv", ".py", ".txt")}
private = re.compile(r"[A-Za-z]:[\\/]+Users[\\/]|/" + r"Users/|/" + r"home/|gh[pousr]_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|BEGIN [A-Z ]*PRIVATE KEY")
hits = [p.name for p, s in text.items() if private.search(s)]
ok("no private paths or secrets", not hits, ", ".join(hits))
# Every file that is handed on, and what it is made from. The search words are put together here so that this file does not contain them
MAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}\b|" + "g" + r"mail|everything" + "togain", re.I)
STALE = re.compile("|".join(("stag" + "ed", "stag" + "ing", r"\bdra" + r"ft\b", "not yet inde" + "pendently", "waiting for " + "independent", "not " + "published", "for the " + "reviewers",
                             "to be " + "reviewed", "moving " + "partner", "is what " + "moves", "every " + "number")), re.I)  # fmt: skip
TEXT = (".md", ".json", ".csv", ".py", ".txt")
seen = {}
for top in ((HERE,) if LAYOUT != "skydex" else (CODE, ASSETS)):
    seen |= {str(p.relative_to(top)): p.read_bytes() for p in top.rglob("*") if p.is_file() and "__pycache__" not in p.parts}
seen[ENTRY.name] = ENTRY.read_bytes()
for n in [n for n in seen if n.endswith(".zip")]:
    with zipfile.ZipFile(HERE / n) as zz:
        seen |= {f"{n}!{k}": zz.read(k) for k in zz.namelist()}
        seen[n] = zz.comment
read = {n: b.decode("utf-8", "replace") for n, b in seen.items() if n.endswith(TEXT)}
other = {n: b for n, b in seen.items() if n not in read}
ok("every file is a text, an image or the archive", all(n.endswith((".png", ".webp", ".zip")) for n in other), f"{len(read)} texts, {len(other)} others")
mail = [f"{n}: {m[0]}" for n, s in read.items() for m in [MAIL.search(s)] if m] + [n for n, b in other.items() if (b"g" + b"mail") in b.lower()]
ok("no e-mail address in any file", not mail, "; ".join(mail) or f"{len(seen)} files")
stale = [f"{n}: {m[0]}" for n, s in read.items() for m in [STALE.search(s)] if m]
ok("no unfinished or withdrawn wording in any file", not stale, "; ".join(stale) or f"{len(read)} texts")
ok("the claim has two sentences", len(re.findall(r"[.](?: |$)", ent["claim"])) == 2, f"{len(ent['claim'].split())} words")
for phrase in ("Gaia's discovery, not ours", "Pinsonneault", "25397634", "as a rotation period", "No earlier triple or eclipse-timing analysis found", "Pate", "25662858", "assumes three normal dwarfs", "Four dates are not many",
               "WISE, ZTF, PTF and ASAS-SN", "support, not proof", "depths change between sectors", "poorly separated", *(f"(assets/{ID}/{f}.webp)" for f in FIGS)):  # fmt: skip
    ok(f"entry says '{phrase}'", phrase in ENTRY.read_text(encoding="utf-8"), quiet=True)
flat = lambda s: re.sub(r"\s+", " ", s)
for d, path in docs.items():
    s = flat(path.read_text(encoding="utf-8"))
    ok(f"{d}: prior work, chance rate, other surveys, assumed dwarfs, embargo are disclosed", all(w in s for w in ("25397634", "25662858", "5% of random orbits", "Δχ² = 9.3", "three normal dwarfs", "no earlier triple or eclipse-timing analysis" if d != "summary" else "We found no earlier triple")))
ok("the notes name the catalogues searched", all(w in docs["notes"].read_text(encoding="utf-8") for w in ("SIMBAD", "ExoFOP", "25597508", "25704329", "25668010", "25623996", "25662272", "25652004", "25507298", "25662858")))
if FLAT or LAYOUT == "source":
    ok("the README explains the flat layout", "flat layout" in docs["zenodo"].read_text(encoding="utf-8"))
if LAYOUT != "skydex":
    md = json.loads((HERE / "metadata.json").read_text(encoding="utf-8"))
    mm = md["metadata"]
    ok("Zenodo metadata", mm["creators"] == [{"name": "Prakash, Saurabh", "affiliation": "Independent Researcher"}] and mm["license"] == "cc-by-4.0" and mm["upload_type"] == "dataset" and len(mm["description"]) > 500 and "@" not in json.dumps(mm))
if LAYOUT == "source":
    same = lambda p, q: p.read_bytes() == q.read_bytes()
    ok("summary.md is the Skydex entry", same(HERE / "summary.md", ENTRY))
    ok("notes.md is the notes file of the entry", same(HERE / "notes.md", CODE / f"{PRE}notes.md"))
    ok("the entry carries this verifier", same(HERE / "verify_24185359.py", CODE / "verify_24185359.py"))
    z = {p.name: p for p in (HERE / "zenodo").iterdir()}
    src = {p.name: p for p in (*sky, *(HERE / "figs").glob("*.png"), *(HERE / "templates").iterdir(), HERE / "metadata.json")}
    ok("the Zenodo folder holds every file, unchanged", set(z) == set(src) | {"README.md"} and all(same(z[n], src[n]) for n in src), f"{len(z)} files")
    with zipfile.ZipFile(HERE / "zenodo_24185359.zip") as zz:
        ok("the Zenodo archive equals the folder", set(zz.namelist()) == set(z) and all(zz.read(n) == z[n].read_bytes() for n in z))

print(f"\n== Totals, {LAYOUT} layout ==")
for n, lab in (("science", "Results recomputed from the data"), ("files", "Files, rules and the fit script on its own"), ("printed", "Printed values against their tables (copying only)")):
    print(f"{lab}: {sum(results[n])} of {len(results[n])} passed")
bad = sum(not v for r in results.values() for v in r)
print("RESULT:", f"{bad} FAILED" if bad else "100% PASS")
sys.exit(1 if bad else 0)
