#!/usr/bin/env python3
"""Check the TIC 152825734 package. Exit code 0 only if every check passes.

Part 1  the numbers printed in the documents against the JSON and CSV files; fixed numbers (names, dates, limits) must be listed
Part 2  selected results recomputed from the tables, with code written apart from the fit script where possible
Part 3  files, sizes, copies, Skydex rules, private paths, e-mail addresses and secrets
Not checked: the photometry, the eclipse timing and the sampling itself, and the literature facts entered by hand.
Works in the source folder, in a Skydex checkout and in the flat Zenodo folder. Needs numpy, scipy, pandas, numba, PyYAML,
Pillow. With rebound installed it also repeats one direct integration. Does not sample. Takes a few minutes."""
import datetime as dt, functools, importlib.util, json, math, pathlib, re, sys

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
print = functools.partial(print, flush=True)
import numpy as np, pandas as pd, yaml
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
ID, PRE = "tic-152825734-triple", "tic152825734_"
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


results = []


def ok(name, cond, detail="", quiet=False):
    results.append(bool(cond))
    if not cond or not quiet:
        print(f"[{'PASS' if cond else 'FAIL'}] {name}" + (f": {detail}" if detail else ""))


def near(name, got, want, tol):
    ok(name, abs(got - want) <= tol, f"{got:.8g} against {want:.8g} (tolerance {tol:.2g})")


cl = module("claims", CODE / f"{PRE}claims.py")
cl.TEMPLATE_DIRS.append(HERE / "templates")
P, D, S, F, K, C = cl.P, cl.D, cl.S, cl.F, cl.K, cl.C
com, BR = cl.com, cl.BRANCHES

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
                results += [True] * len(cl.NUMBER.findall(want))
        else:
            k = next((k for k in range(min(len(want), len(text) - pos)) if want[k] != text[pos + k]), 0)
            bad.append(f"document has '{text[pos + max(0, k - 30):pos + k + 30]}', source gives '{want[max(0, k - 30):k + 30]}'")
            break
    if pos != len(text) and not bad:
        bad.append("extra text at the end")
    ok(f"{doc}: {n_num} printed values equal their sources; {n_static} fixed numbers (names, dates, limits) are listed", not bad, "; ".join(bad[:60]))

ent = yaml.safe_load(ENTRY.read_text(encoding="utf-8").split("---", 2)[1])
secs = {int(x) for x in re.findall(r"\d+", ent["data"]["release"].split(";")[0])}
ok("sectors named in the entry are those of the eclipse table", secs == set(cl.SECTORS), str(sorted(secs)))
near("entry position against context file: RA", ent["coords"]["ra_deg"], cl.X.star.ra_deg, 1e-7)
near("entry position against context file: Dec", ent["coords"]["dec_deg"], cl.X.star.dec_deg, 1e-7)

# ---------------------------------------------------------------- Part 2: results recomputed
print("\n== 2. Results recomputed ==")
DAY, GM, AU_D = 86400.0, 2.9591220828559e-4, 0.0057755183
e = cl.ecl
t, er, cyc, sec = e.t_mid_btjd.to_numpy(), e.t_err_d.to_numpy(), e.cycle.to_numpy(float), e.secondary.to_numpy(float)
c0 = np.round(cyc.mean())
lin = np.column_stack([np.ones(len(t)), cyc - c0 + sec / 2, sec])


def wls(A, y, s):
    B = A / s[:, None]
    n = np.linalg.norm(B, axis=0)
    q = np.linalg.lstsq(B / n, y / s, rcond=None)[0] / n
    return q, float((((y - A @ q) / s) ** 2).sum())


def orbit(tt, p, ec, tp):
    """cos and sin of the true anomaly divided by 1 + e cos(nu); Newton's method"""
    M = np.mod(2 * np.pi * (tt - tp) / p, 2 * np.pi)
    E = M + 0.85 * ec * np.sign(np.sin(M))
    lo, hi = M - ec, M + ec
    for _ in range(20):  # bisection-safe Newton
        f = E - ec * np.sin(E) - M
        lo, hi = np.where(f < 0, E, lo), np.where(f >= 0, E, hi)
        N = E - f / (1 - ec * np.cos(E))
        E = np.where((N > lo) & (N < hi), N, (lo + hi) / 2)
    r = 1 - ec * np.cos(E)
    return np.column_stack([(np.cos(E) - ec), math.sqrt(1 - ec**2) * np.sin(E)]) / (1 - ec**2)


q, chi_line = wls(lin, t - 3234, er)
near("χ² of a constant period", chi_line, K.times.chi2_straight_line, 0.01)
res = pd.DataFrame({"s": e.sector, "x": sec, "r": (t - 3234 - lin @ q), "w": er**-2.0})
g = res.groupby(["s", "x"])[["r", "w"]].apply(lambda d: (d.r * d.w).sum() / d.w.sum()).unstack()
near("primary-secondary correlation of sector means", np.corrcoef(g[0.0], g[1.0])[0, 1], K.times.primary_secondary_correlation, 1e-6)
near("straight-line period (d)", q[1], F.linear_ephemeris.period_d, 1e-9)
near("eclipse count", len(e), 240, 0)
ok("sectors run from 2018 to 2026", (2457000 + t.min() - 2451545) / 365.25 + 2000 > 2018 and 2026 < (2457000 + t.max() - 2451545) / 365.25 + 2000 < 2027)
ok("no eclipse is listed twice", not e.duplicated(["cycle", "secondary"]).any())

a = cl.alias[0]
sh = orbit(t, a.period_d, a.ecc, a.t_peri_btjd)
near("times alone: χ² of the best light-travel orbit", wls(np.column_stack([lin, sh]), t - 3234, er)[1], a.chi2_times, 0.02)
b1 = cl.alias[1]
near("times alone: χ² of the next period", wls(np.column_stack([lin, orbit(t, b1.period_d, b1.ecc, b1.t_peri_btjd)]), t - 3234, er)[1], b1.chi2_times, 0.02)
from scipy.optimize import minimize


def profile(p):
    """Smallest χ² at a fixed period, eccentricity at most 0.9"""
    f = lambda u: wls(np.column_stack([lin, orbit(t, p, min(max(u[0], 0), 0.9), 3234 + u[1] * p)]), t - 3234, er)[1] + 1e6 * (max(u[0] - 0.9, 0) + max(-u[0], 0))
    c = sorted((f((ec, x)), ec, x) for ec in (0.6, 0.75, 0.85, 0.9) for x in np.arange(0, 1, 0.02))[:4]
    return min(minimize(f, v[1:], method="Nelder-Mead", options=dict(xatol=1e-6, fatol=1e-5, maxiter=2000)).fun for v in c)


GT, out0 = K.gaia_orbit_against_times, C.outer
for lab, p in zip(("lower", "upper"), a.period_range_dchi2_1_d):
    near(f"times alone: Δχ² at the {lab} end of the period range", profile(p) - a.chi2_times, 1, 0.05)
near("times alone: Δχ² at Gaia's period", profile(out0.period_d) - a.chi2_times, GT.timing_profile_at_gaia_period_dchi2, 0.05)
ok("Gaia's period lies inside the range of the times alone", a.period_range_dchi2_1_d[0] < out0.period_d < a.period_range_dchi2_1_d[1])


def one_size(p, ec, tp, w):
    """χ² of the times for an orbit of fixed shape and orientation; only the size of the delay is free"""
    o = orbit(t, p, ec, tp)
    return wls(np.column_stack([lin, math.sin(w) * o[:, 0] + math.cos(w) * o[:, 1]]), t - 3234, er)


g_orbit = (out0.period_d, out0.ecc, out0.t_peri_btjd, math.radians(out0.omega_deg))
q1, c1 = one_size(*g_orbit)
near("Gaia's published orbit against the times: χ²", c1, GT.chi2_times, 0.05)
r1 = np.random.default_rng(11)
frac = np.mean([one_size(g_orbit[0], g_orbit[1], g_orbit[2] + g_orbit[0] * u, g_orbit[3])[1] <= c1 for u in r1.random(4000)])
near("share of random phases that match as well", frac, GT.random_phases_as_good_fraction, 0.006)
hit = sum(one_size(math.exp(r1.uniform(math.log(200), math.log(3000))), r1.uniform(0, 0.9), r1.uniform(0, 3000), r1.uniform(0, 2 * math.pi))[1] <= c1 for _ in range(20000))
ok("random orbits rarely match as well", hit <= 8, f"{hit} of 20000; package: {GT.random_orbits_as_good} of {GT.random_orbits}")
scan = []
for p in np.concatenate([np.linspace(780, 890, 12), np.geomspace(200, 780, 90), np.geomspace(890, 4000, 50)]):
    best = min(wls(np.column_stack([lin, orbit(t, p, ec, 3234 + f * p)]), t - 3234, er)[1] for ec in (0.3, 0.6, 0.8, 0.9) for f in np.arange(0, 1, 1 / 24))
    scan.append((best, p))
ok("own coarse scan of the times alone, 200 to 4000 d, is best near the same period", 780 < min(scan)[1] < 890, f"{min(scan)[1]:.0f} d, χ² {min(scan)[0]:.1f}")

ast = pd.read_csv(CODE / f"{PRE}gaia_epoch_astrometry.csv")
ast["w"] = ast.centroid_al_err_mas**-2.0
ast["sn"], ast["cs"] = np.sin(np.radians(ast.scan_pos_angle_deg)), np.cos(np.radians(ast.scan_pos_angle_deg))
gg = ast.groupby("transit_id")
G = pd.DataFrame({c: gg[[c, "w"]].apply(lambda d, c=c: (d[c] * d.w).sum() / d.w.sum()) for c in ("btjd_tdb", "centroid_al_mas", "parallax_factor_al", "sn", "cs")})
near("number of Gaia transits", len(G), 77, 0)
sg = np.sqrt(1 / gg.w.sum().to_numpy() + K.times_alone.gaia_jitter_mas**2)
tg, y = G.btjd_tdb.to_numpy(), G.centroid_al_mas.to_numpy()
yr = (tg - 936.875) / 365.25
sn, cs = G.sn.to_numpy(), G.cs.to_numpy()
base = np.column_stack([sn, cs, yr * sn, yr * cs, G.parallax_factor_al])
near("Gaia χ² without an orbit", wls(base, y, sg)[1], K.times_alone.chi2_gaia_no_orbit, 0.5)


def gaia(p, ec, tp):
    o = orbit(tg, p, ec, tp)
    return wls(np.column_stack([base, *(o[:, i] * v for i in (0, 1) for v in (cs, sn))]), y, sg)[1]


near("Gaia χ² predicted by the timing orbit", gaia(a.period_d, a.ecc, a.t_peri_btjd), a.chi2_gaia, 0.3)
near("Gaia χ² predicted by the rival period", gaia(b1.period_d, b1.ecc, b1.t_peri_btjd), b1.chi2_gaia, 1.5)

L = {b: P["ln_evidence"][b]["value"] for b in BR}
top = max(L.values())
Z = sum(math.exp(v - top) for v in L.values())
for b in BR:
    near(f"weight of {b} from its evidence", math.exp(L[b] - top) / Z, P.branch_weights[b], 2e-4)
near("prograde share", P.branch_weights.prograde_low + P.branch_weights.prograde_high, P.prograde_probability, 1e-9)

key = cl.key
for b in BR:
    near(f"share of draws in {b}", (key.branch == b).mean(), P.branch_weights[b], 4 * math.sqrt(P.branch_weights[b] * (1 - P.branch_weights[b]) / len(key)))
for c in [c for c in key.columns if c.startswith("d_") and c not in ("d_mutual_inclination_deg", "d_inc_in_deg")]:
    lo, mid, hi = np.percentile(key[c], [16, 50, 84])
    w = com[c[2:]]
    tol = 0.03 * (w["plus"] + w["minus"])
    ok(f"median and 68% range of {c[2:]} from the draws", max(abs(mid - w["median"]), abs(hi - mid - w["plus"]), abs(mid - lo - w["minus"])) < tol, f"{mid:.5g} (+{hi - mid:.3g}/−{mid - lo:.3g})")
for n, pro in (("prograde", True), ("retrograde", False)):
    v = key.d_mutual_inclination_deg[key.branch.str.startswith("pro") == pro]
    near(f"median tilt, {n} (deg)", v.median(), P[n]["mutual_inclination_deg"]["median"], 0.3)

dr = pd.read_csv(CODE / f"{PRE}posterior_draws.csv")
k = key.iloc[dr.row].reset_index(drop=True)
po, mab, m3 = np.exp(dr.ln_p_out), np.exp(dr.ln_m_ab), np.exp(dr.ln_m3)
ec = dr.secosw**2 + dr.sesinw**2
qr = np.exp(dr.ln_q_ab)
ma, mb = mab * qr / (1 + qr), mab / (1 + qr)
si, sb = np.sqrt(1 - dr.cos_i_in**2), np.sqrt(1 - dr.cos_i_out**2)
kin = (2 * np.pi * GM * mab / C.inner_period_d) ** (1 / 3) * si * 149597870.7 / DAY
cosm = dr.cos_i_in * dr.cos_i_out + si * sb * np.cos(dr.dnode)
for n, got, col in (("outer period", po, "d_period_out_d"), ("eccentricity", ec, "d_ecc_out"), ("mass A", ma, "d_m_a_msun"), ("mass B", mb, "d_m_b_msun"), ("third mass", m3, "d_m3_msun"),
                    ("velocity of A", kin * mb / mab, "d_k_a_kms"), ("velocity of B", kin * ma / mab, "d_k_b_kms"), ("tilt", np.degrees(np.arccos(cosm)), "d_mutual_inclination_deg"),
                    ("light share of the node twin", 2 * m3 / (mab + m3) - dr.g_fraction_3, "d_light_fraction_3_g_of_node_twin")):  # fmt: skip
    ok(f"{n} of {len(dr)} draws from the sampled parameters", np.max(np.abs(got / k[col] - 1)) < 2e-3, f"largest relative difference {np.max(np.abs(got / k[col] - 1)):.1e}")
near("outer orbit size from Kepler's third law (AU), median", np.median((GM * (mab + m3) * (po / 2 / np.pi) ** 2) ** (1 / 3)), com.a_out_au.median, 0.002)
near("mass function (M☉), median", np.median((m3 * sb) ** 3 / (mab + m3) ** 2), com.mass_function_msun.median, 0.0006)

ck = module("checks", CODE / f"{PRE}package_checks.py")
fit, twin = ck.load("fit_sampled"), ck.load("fit_twin", True)
for i, b in enumerate(BR):
    x = np.array([P.best_fit[b]["parameters"][n] for n in fit.NAMES])
    v = fit.ln_likelihood_parts(x, *fit.DATA.args)
    w = P.best_fit[b]
    ok(f"best point of {b}: χ² of times, Gaia, depths", max(abs(v[3] - w["chi2_times"]), abs(v[4] - w["chi2_gaia"]), abs(v[5] - w["chi2_depths"])) < 0.01, f"{v[3]:.2f}, {v[4]:.2f}, {v[5]:.2f}")
    near(f"best point of {b}: ln(posterior)", fit.ln_posterior(x, i), w["ln_posterior"], 0.01)
    u = twin.ln_likelihood_parts(ck.twin_of(x), *twin.DATA.args)
    ok(f"node twin of {b}: same times and Gaia χ², worse depths", abs(u[3] - v[3]) < 1e-6 and abs(u[4] - v[4]) < 1e-6 and u[5] > v[5] + 100, f"depths {v[5]:.1f} → {u[5]:.1f}")
    r = K["node_twin"]["refitted"][b]
    y2 = np.array(r["twin"]["parameters"])
    near(f"refitted twin of {b}: ln(posterior)", twin.ln_posterior(y2, i), r["twin"]["ln_posterior"], 0.01)
    ok(f"refitted twin of {b} is outside the sampled side", not math.isfinite(fit.ln_posterior(y2, i)))

# The mirror side: short chains
MS = cl.MS
md = pd.read_csv(CODE / f"{PRE}mirror_draws.csv")
lm = np.array([cl.chain("twin", "own", b)["lnZ"][0] for b in BR])
wm = np.exp(np.r_[[L[b] for b in BR], lm] - top)
wm /= wm.sum()
near("share of the evidence on the mirror side", wm[4:].sum(), MS.mirror_share_of_evidence, 1e-3)
near("low-tilt share of both sides", wm[[0, 2, 4, 6]].sum(), MS.low_tilt_share_both_sides, 1e-3)
ls = np.exp(np.array([cl.chain("sampled", "stas", b)["lnZ"][0] for b in BR]) - 1977)
near("low-tilt share with the depths of Stasiulis's first program", (ls[0] + ls[2]) / ls.sum(), MS.low_tilt_share_stasiulis_depths, 1e-3)
for i, b in enumerate(BR):
    r = MS["best_points"][b]
    v = twin.ln_posterior(np.array(r["parameters"]), i)
    near(f"best mirror point of {b}: ln(posterior)", v, r["ln_posterior"], 0.01)
    near(f"smallest gap of {b}", K["node_twin"]["refitted"][b]["sampled"]["ln_posterior"] - max(v, K["node_twin"]["refitted"][b]["twin"]["ln_posterior"]), r["smallest_gap"], 0.01)
    q = md[md.branch == b]
    med = np.median(np.exp(q.ln_m3))
    near(f"third star on the mirror side, {b} (M☉)", med, cl.chain("twin", "own", b)["m3_msun"][1], 0.01)
ok("all mirror draws lie on the mirror side", (md.g_fraction_3 > np.exp(md.ln_m3) / (np.exp(md.ln_m3) + np.exp(md.ln_m_ab))).all(), f"{len(md)} draws")
wd = np.r_[np.full(len(key), wm[:4].sum() / len(key)), md.branch.map({b: wm[4 + i] / (md.branch == b).sum() for i, b in enumerate(BR)})]
mqr = np.exp(md.ln_q_ab)
for n, mir in (("period_out_d", np.exp(md.ln_p_out)), ("ecc_out", md.secosw**2 + md.sesinw**2), ("m3_msun", np.exp(md.ln_m3)), ("m_a_msun", np.exp(md.ln_m_ab) * mqr / (1 + mqr)), ("m_b_msun", np.exp(md.ln_m_ab) / (1 + mqr))):
    lo, mid, hi = np.percentile(key["d_" + n], [16, 50, 84])
    vv = np.r_[key["d_" + n], mir]
    o = np.argsort(vv)
    both = vv[o][np.searchsorted(np.cumsum(wd[o]), 0.5)]
    shift = 2 * (both - mid) / (hi - lo)
    ok(f"both sides together: median of {n}", abs(shift - MS["both_sides"][n]["shift_sigma"]) < 0.02 and abs(shift) < cl.max_shift_bound, f"shift {shift:+.2f}σ")

# Depths: Stasiulis's two programs
for f, col, kk in (("stasiulis_depths", "depth_pct", "growth_stasiulis"), ("stasiulis_second_measurement", "depth_pct", "growth_stasiulis_second")):
    s = pd.read_csv(CODE / f"{PRE}{f}.csv").sort_values("year")
    for n, w in (("primary", "second"), ("secondary", "main")):
        v = s[s.eclipse == w][col]
        near(f"{kk}, {n}", v.iloc[-1] / v.iloc[0], K["depths"][kk][n], 1e-9)
own = e.assign(w=e.depth_err**-2.0)
for n, x in (("primary", False), ("secondary", True)):
    s = own[own.secondary == x]
    d1, d2 = (np.average(q.depth, weights=q.w) for q in (s[s.sector == 1], s[s.sector >= 105]))
    near(f"growth of our depths, {n}", d2 / d1, K["depths"]["growth_ours"][n], 2e-3)

for b in BR:
    d = D["branches"][b]
    rh, ta = max(p["split_rhat"] for p in d["params"].values()), max(p["tau_int"] for p in d["params"].values())
    ok(f"convergence of {b} from its parameters", rh < d["limits"]["max_rhat"] and d["n_steps"] / ta > d["limits"]["min_steps_per_tau"] and d["converged"] and abs(rh - d["max_rhat"]) < 1e-9, f"R-hat {rh:.4f}, {d['n_steps'] / ta:.1f} times tau")

ev = pd.DataFrame(F["eclipses"])
le = F.linear_ephemeris
s2 = (ev.type == "secondary").to_numpy(float)
off = (ev.bjd_tdb - le.bjd_tdb_primary - (ev.cycle - le.cycle_of_that_eclipse) * le.period_d - s2 * (le.period_d / 2 + le.secondary_offset_d)) * 1440
ok(f"offsets of all {len(ev)} forecast eclipses", np.max(np.abs(off - ev.minus_linear_ephemeris_min)) < 0.002, f"largest difference {np.max(np.abs(off - ev.minus_linear_ephemeris_min)):.4f} min")
z0 = dt.datetime(2000, 1, 1, 12)
gap = [abs((z0 + dt.timedelta(days=b - 2451545.0, seconds=-69.184) - dt.datetime.fromisoformat(u)).total_seconds()) for b, u in zip(ev.bjd_tdb, ev.utc_barycentric)]
ok("UTC labels of the forecasts", max(gap) < 1.1, f"largest difference {max(gap):.2f} s")
near("next periastron from the draws", np.median(dr.t_peri + 5 * po), F.periastron_btjd.median, 1.5)
rng = np.random.default_rng(3)
pick = dr.iloc[rng.choice(len(dr), 300, replace=False)]
cy, sc = ev.cycle.to_numpy(float), s2
pred = np.array([fit.predict(r[list(fit.NAMES)].to_numpy(float), np.array([r.t0_btjd_conditional - fit.DATA.t_ref, r.period_in_d_conditional, r.secondary_offset_d_conditional]), cy, sc, fit.DATA)[0] for _, r in pick.iterrows()])
dif = np.abs(np.median(pred, axis=0) + 2457000 - ev.bjd_tdb.to_numpy()) * DAY
ok("forecast times from 300 posterior draws", dif.max() < 15, f"largest difference {dif.max():.1f} s; quoted errors are up to {ev.error_s.max():.0f} s")

runs = cl.runs
ok("all stability runs are stable and full length", runs.stable.all() and runs.bound.all() and (runs.years > 4999).all() and not runs.stars_touch_without_tides.any(), f"{len(runs)} runs")
ok("stability runs: size changes, energy errors", runs.max_relative_change_of_a.max() < 0.1 and runs.relative_energy_error.max() < 1e-5)
ok("every run is above the Mardling-Aarseth limit", runs.mardling_aarseth_ratio.min() > 1, f"smallest ratio {runs.mardling_aarseth_ratio.min():.2f}")
try:
    import rebound  # noqa: F401
except ImportError:
    print("[skip] rebound is not installed: the direct integration is not repeated")
else:
    x = np.array([P.best_fit["prograde_low"]["parameters"][n] for n in fit.NAMES])
    n = fit.nbody_check(x)
    ok("closed-form times against a fresh REBOUND integration", n["max_time_difference_s"] < 3, f"at most {n['max_time_difference_s']:.2f} s")

rv = cl.rv
near("Gaia velocities with a value", rv.radial_velocity.notna().sum(), K.gaia_velocities.with_value, 0)
near("Gaia velocities flagged valid", (rv.rv_validity_flag.astype(bool) & rv.radial_velocity.notna()).sum(), K.gaia_velocities.valid, 0)
near("their median signal-to-noise", rv.expected_sig_to_noise.median(), K.gaia_velocities.median_snr, 1e-3)
cen = pd.read_csv(CODE / f"{PRE}centroids.csv")
near("mean difference-image offset (arcsec)", np.hypot(cen.iloc[:, 2].mean(), cen.iloc[:, 3].mean()), K.difference_images.mean_offset_arcsec, 1e-6)
near("low-tilt share", P.branch_weights.prograde_low + P.branch_weights.retrograde_low, K.low_tilt_weight, 1e-9)

# ---------------------------------------------------------------- Part 3: files
print("\n== 3. Files and rules ==")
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
seen = {**text, **{p: p.read_text(encoding="utf-8", errors="replace") for p in ((HERE.iterdir()) if FLAT else ()) if p.suffix in (".md", ".json", ".csv", ".py", ".txt")}}
if LAYOUT == "source":  # everything that leaves this folder, and what it is made from
    seen |= {p: p.read_text(encoding="utf-8", errors="replace") for d in (HERE, HERE / "zenodo", HERE / "templates", HERE / "skydex_entry") for p in (d.rglob("*") if d != HERE else d.iterdir())
             if p.is_file() and p.suffix in (".md", ".json", ".csv", ".py", ".txt")}  # fmt: skip
mail = sorted({p.name for p, s in seen.items() if re.search(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}\b", s)})
ok("no e-mail address in any file", not mail, ", ".join(mail) or f"{len(seen)} text files")
stale = sorted({f"{p.name}: {m[0]}" for p, s in seen.items() if p.suffix in (".md", ".json", ".txt") for m in [re.search(r"staged|not yet independently reviewed|waiting for independent review|not published|for the reviewers|every number", s)] if m})
ok("no draft wording", not stale, "; ".join(stale))
src = (CODE / f"{PRE}fit_triple.py").read_text(encoding="utf-8")
known = set(sys.stdlib_module_names) | {"numpy", "pandas", "numba", "scipy", "emcee", "rebound"}
used = {m[1] for m in re.finditer(r"^\s*(?:from|import) ([A-Za-z_]\w*)", src, re.M)}
ok("the fit script needs only public packages", used <= known, ", ".join(sorted(used - set(sys.stdlib_module_names))))
ok("the claim has at most two sentences", len(re.findall(r"\.(?:\s|$)", ent["claim"])) <= 2, f"{len(ent['claim'].split())} words")
for phrase in ("not first to see either orbit", "Stasiulis", "gaia-tess-eb-atlas", "probable case", "headline values are conditional", "tried and rejected; no accepted masses", *(f"(assets/{ID}/{f}.webp)" for f in FIGS)):
    ok(f"entry says '{phrase}'", phrase in ENTRY.read_text(encoding="utf-8"), quiet=True)
ok("the notes name both SIMBAD papers", all(w in docs["notes"].read_text(encoding="utf-8") for w in ("2021ApJ...917...23K", "2023A&A...674A..16M")))
if LAYOUT != "skydex":
    md = json.loads((HERE / "metadata.json").read_text(encoding="utf-8"))
    mm = md["metadata"]
    ok("Zenodo metadata", mm["creators"] == [{"name": "Prakash, Saurabh", "affiliation": "Independent Researcher"}] and mm["license"] == "cc-by-4.0" and mm["upload_type"] == "dataset" and len(mm["description"]) > 500 and "@" not in json.dumps(mm))
if LAYOUT == "source":
    same = lambda p, q: p.read_bytes() == q.read_bytes()
    ok("summary.md is the Skydex entry", same(HERE / "summary.md", ENTRY))
    ok("notes.md is the notes file of the entry", same(HERE / "notes.md", CODE / f"{PRE}notes.md"))
    ok("the entry carries this verifier", same(HERE / "verify_152825734.py", CODE / "verify_152825734.py"))
    import zipfile

    z = {p.name: p for p in (HERE / "zenodo").iterdir()}
    src = {p.name: p for p in (*sky, *(HERE / "figs").glob("*.png"), *(HERE / "templates").iterdir(), HERE / "metadata.json")}
    ok("the Zenodo folder holds every file, unchanged", set(z) == set(src) | {"README.md"} and all(same(z[n], src[n]) for n in src), f"{len(z)} files")
    with zipfile.ZipFile(HERE / "zenodo_152825734.zip") as zz:
        ok("the Zenodo archive equals the folder", set(zz.namelist()) == set(z) and all(zz.read(n) == z[n].read_bytes() for n in z))

n = len(results)
print(f"\n{sum(results)} of {n} checks passed ({LAYOUT} layout; each printed value counts as one check)")
print("RESULT:", "100% PASS" if all(results) else f"{n - sum(results)} FAILED")
sys.exit(0 if all(results) else 1)
