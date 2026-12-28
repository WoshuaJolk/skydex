#!/usr/bin/env python3
"""Check the TIC 22131853 package. Exit code 0 only if every check passes.

Part 1  the numbers printed in the documents against the JSON and CSV files (this shows only that they were copied correctly)
Part 2  the main results recomputed from the data, with code written apart from the fit script where possible
Part 3  the fit script on its own, files, sizes, copies, Skydex rules, private paths, e-mail addresses, wording and secrets
The three parts are counted separately at the end.
Not checked: the photometry, the eclipse timing and the sampling itself, and the literature facts entered by hand.
Works in the source folder, in a Skydex checkout and in the flat Zenodo folder. Needs numpy, scipy, pandas, numba, PyYAML,
Pillow. With rebound installed it also repeats one direct integration. Does not sample. Takes about two minutes."""
import datetime as dt, functools, importlib.util, json, math, pathlib, re, shutil, subprocess, sys, tempfile, zipfile

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
print = functools.partial(print, flush=True)
import numpy as np, pandas as pd, yaml
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
ID, PRE = "tic-22131853-triple", "tic22131853_"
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
ok("sectors named in the entry are those of the eclipse table", secs == set(cl.SECTORS), str(sorted(secs)))
near("entry position against context file: RA", ent["coords"]["ra_deg"], cl.X.star.ra_deg, 1e-7)
near("entry position against context file: Dec", ent["coords"]["dec_deg"], cl.X.star.dec_deg, 1e-7)

# ---------------------------------------------------------------- Part 2: results recomputed
part = "science"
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


q, chi_line = wls(lin, t - 2857, er)
near("χ² of a constant period", chi_line, K.times.chi2_straight_line, 0.01)
res = pd.DataFrame({"s": e.sector, "x": sec, "r": (t - 2857 - lin @ q), "w": er**-2.0})
g = res.groupby(["s", "x"])[["r", "w"]].apply(lambda d: (d.r * d.w).sum() / d.w.sum()).unstack()
near("primary-secondary correlation of sector means", np.corrcoef(g[0.0], g[1.0])[0, 1], K.times.primary_secondary_correlation, 1e-6)
near("straight-line period (d)", q[1], F.linear_ephemeris.period_d, 1e-9)
near("eclipse count", len(e), 137, 0)
ok("sectors run from 2020 to 2024", (2457000 + t.min() - 2451545) / 365.25 + 2000 > 2020 and 2024 < (2457000 + t.max() - 2451545) / 365.25 + 2000 < 2025)
ok("no eclipse is listed twice", not e.duplicated(["cycle", "secondary"]).any())

a = cl.alias[0]
sh = orbit(t, a.period_d, a.ecc, a.t_peri_btjd)
near("times alone: χ² of the best light-travel orbit", wls(np.column_stack([lin, sh]), t - 2857, er)[1], a.chi2_times, 0.02)
b1 = cl.alias[1]
near("times alone: χ² of the next period", wls(np.column_stack([lin, orbit(t, b1.period_d, b1.ecc, b1.t_peri_btjd)]), t - 2857, er)[1], b1.chi2_times, 0.02)
o0, held = C.outer, K.gaia_orbit_held
w0 = math.radians(o0.omega_deg)


def held_fit(A, tp, keep=slice(None)):
    """Gaia's orbit fixed, one amplitude free"""
    z = orbit(t, o0.period_d, o0.ecc, tp) @ [math.sin(w0), math.cos(w0)] * (1 - o0.ecc**2)
    return wls(np.column_stack([A, z])[keep], (t - 2857)[keep], er[keep])


q1, chi_held = held_fit(lin, o0.t_peri_btjd)
near("Gaia's orbit held fixed: χ² of the times", chi_held, held.chi2_with_orbit, 0.01)
near("Gaia's orbit held fixed: amplitude (s)", q1[-1] * DAY, held.amplitude_s, 0.1)
fr = np.mean([held_fit(lin, o0.t_peri_btjd + f * o0.period_d)[1] <= chi_held + 1e-9 for f in np.arange(400) / 400])
near("share of phases that fit as well", fr, held.phases_as_good_fraction, 0.003)
S6 = np.column_stack([*((e.sector == s_).to_numpy(float) for s_ in cl.SECTORS), lin[:, 1:]])
near("free sector offsets: what Gaia's orbit still gains", wls(S6, t - 2857, er)[1] - held_fit(S6, o0.t_peri_btjd)[1], held.free_sector_offsets.gain, 1e-3)
for s_ in cl.SECTORS:
    keep = (e.sector != s_).to_numpy()
    near(f"without Sector {s_}: χ² with Gaia's orbit", held_fit(lin, o0.t_peri_btjd, keep)[1], held.without_sector[str(s_)]["chi2_with_orbit"], 0.01)
scan = []
for p in np.geomspace(200, 4000, 150):
    scan.append((min(wls(np.column_stack([lin, orbit(t, p, ec, 2857 + f * p)]), t - 2857, er)[1] for ec in (0.3, 0.6, 0.8, 0.9) for f in np.arange(0, 1, 1 / 24)), p))
rival = min(v for v in scan if not 1300 < v[1] < 1600)
ok("own coarse scan: the times alone do not single out Gaia's period", rival[0] < chi_held + 4, f"{rival[1]:.0f} d gives χ² {rival[0]:.1f}, Gaia's orbit {chi_held:.1f}")

ast = pd.read_csv(CODE / f"{PRE}gaia_epoch_astrometry.csv")
ast["w"] = ast.centroid_al_err_mas**-2.0
ast["sn"], ast["cs"] = np.sin(np.radians(ast.scan_pos_angle_deg)), np.cos(np.radians(ast.scan_pos_angle_deg))
gg = ast.groupby("transit_id")
G = pd.DataFrame({c: gg[[c, "w"]].apply(lambda d, c=c: (d[c] * d.w).sum() / d.w.sum()) for c in ("btjd_tdb", "centroid_al_mas", "parallax_factor_al", "sn", "cs")})
near("number of Gaia transits", len(G), 83, 0)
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
for b in BR:
    near(f"median tilt, {b} (deg)", key.d_mutual_inclination_deg[key.branch == b].median(), P[b]["mutual_inclination_deg"]["median"], 0.6)
lowq = key.branch.str.endswith("low")
for n, qq in (("low", lowq), ("high", ~lowq)):
    v = np.percentile(key.d_m3_msun[qq], [16, 50, 84])
    ok(f"third mass, {n}-tilt group", np.max(np.abs(v - K.third_mass[n])) < 1e-6, f"{v[1]:.4f} ({v[0]:.4f} to {v[2]:.4f})")
ok("the overall median of the third mass lies between the two groups", np.percentile(key.d_m3_msun[lowq], 84) < com.m3_msun.median < np.percentile(key.d_m3_msun[~lowq], 16))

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
    near(f"refitted twin of {b}: as good as the sampled side, in ln(posterior)", r["twin_worse_by_ln_posterior"], 0, 0.1)
    ok(f"refitted twin of {b} is outside the sampled side", not math.isfinite(fit.ln_posterior(y2, i)))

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
near("next periastron from the draws", np.median(dr.t_peri + 2 * po), F.periastron_btjd.median, 1.5)
rng = np.random.default_rng(3)
pick = dr.iloc[rng.choice(len(dr), 300, replace=False)]
cy, sc = ev.cycle.to_numpy(float), s2
pred = np.array([fit.predict(r[list(fit.NAMES)].to_numpy(float), np.array([r.t0_btjd_conditional - fit.DATA.t_ref, r.period_in_d_conditional, r.secondary_offset_d_conditional]), cy, sc, fit.DATA)[0] for _, r in pick.iterrows()])
dif = np.abs(np.median(pred, axis=0) + 2457000 - ev.bjd_tdb.to_numpy()) * DAY
ok("forecast times from 300 posterior draws", dif.max() < 15, f"largest difference {dif.max():.1f} s; quoted errors are up to {ev.error_s.max():.0f} s")

FT, hi_ = K.forecast_by_tilt, dr.branch.str.endswith("high").to_numpy()
pr = ~s2.astype(bool)
own = []
for _, v in dr.iterrows():  # with the straight line written out here
    tt = fit.predict(v[list(fit.NAMES)].to_numpy(float), np.array([v.t0_btjd_conditional - fit.DATA.t_ref, v.period_in_d_conditional, v.secondary_offset_d_conditional]), cy, sc, fit.DATA)[0]
    own.append((tt + 2457000 - le.bjd_tdb_primary - (cy - le.cycle_of_that_eclipse) * le.period_d - s2 * (le.period_d / 2 + le.secondary_offset_d)) * 1440)
own = np.array(own)
for n, qq in (("low", ~hi_), ("high", hi_)):
    sw, w = np.percentile(np.ptp(own[qq][:, pr], axis=1), [16, 50, 84]), FT.swing_min[n]
    ok(f"2027 shift, {n} tilt (min)", max(abs(sw[1] - w["median"]), abs(sw[2] - sw[1] - w["plus"]), abs(sw[1] - sw[0] - w["minus"])) < 1e-3, f"{sw[1]:.2f} (+{sw[2] - sw[1]:.2f}/−{sw[1] - sw[0]:.2f})")
    q3 = np.percentile(own[qq], [16, 50, 84], axis=0)
    w3 = np.array([[x[f"{n}_offset_min"][c] for c in ("minus", "median", "plus")] for x in FT["eclipses"]]).T
    ok(f"2027 offsets of all {len(ev)} eclipses, {n} tilt", max(np.abs(q3[1] - w3[1]).max(), np.abs(q3[1] - q3[0] - w3[0]).max(), np.abs(q3[2] - q3[1] - w3[2]).max()) < 1e-3)
june = np.abs([x["gap_sigma"] for x in FT["eclipses"] if x["utc_barycentric"] >= "2027-06-01"])
ok("from June 2027 the two tilt groups are about 2σ apart", 1.75 < june.min() and june.max() < 2.5, f"{june.min():.2f} to {june.max():.2f}")
near("Δχ² between Gaia's orbit and the best timing orbit", chi_held - a.chi2_times, held.chi2_with_orbit - cl.alias[0].chi2_times, 0.02)

runs = cl.runs
ok("all stability runs are stable and full length", runs.stable.all() and runs.bound.all() and (runs.years > 4999).all(), f"{len(runs)} runs")
hi = runs.branch.str.endswith("high")
ok("without tides the stars touch in every high-tilt run and in no low-tilt run", runs.stars_touch_without_tides[hi].all() and not runs.stars_touch_without_tides[~hi].any() and (runs.closest_approach_over_radius_sum[hi] < 1).all(), f"{hi.sum()} and {(~hi).sum()} runs")
ok("stability runs: size changes, energy errors", runs.max_relative_change_of_a.max() < 0.1 and runs.relative_energy_error.max() < 2e-4, f"largest energy error {runs.relative_energy_error.max():.1e}")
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
near("mean difference-image offset (arcsec)", np.hypot(cen.east_arcsec.mean(), cen.north_arcsec.mean()), K.difference_images.mean_offset_arcsec, 1e-6)
near("low-tilt share", P.branch_weights.prograde_low + P.branch_weights.retrograde_low, K.low_tilt_weight, 1e-9)

for x, n in ((False, "primary"), (True, "secondary")):
    d = e[e.secondary == x].groupby("sector")[["depth", "depth_err"]].apply(lambda d: np.average(d.depth, weights=d.depth_err**-2.0))
    near(f"mean {n} depth (%)", 100 * d.mean(), K.depths[n]["mean_pct"], 0.1)
# Sky position of the third star on one date. Its orbit about the pair has the pair's argument of periastron plus 180°
sk = K["third_star_on_sky"]["dates"]["2029-01-01"]
tday = float((np.datetime64("2029-01-01T00:00") - np.datetime64("2000-01-01T12:00")) / np.timedelta64(1, "D")) - 5455
xy = []
for v in dr.itertuples():
    p_, e_ = math.exp(v.ln_p_out), v.secosw**2 + v.sesinw**2
    c_, s2_ = orbit(np.array([tday]), p_, e_, v.t_peri)[0] * (1 - e_**2)
    u_ = math.atan2(s2_, c_) + math.atan2(v.sesinw, v.secosw) + math.pi
    a_ = (GM * (math.exp(v.ln_m_ab) + math.exp(v.ln_m3)) * (p_ / 2 / math.pi) ** 2) ** (1 / 3) * v.parallax * math.hypot(c_, s2_)
    xy.append((a_ * (math.cos(u_) * math.cos(v.node_out) - math.sin(u_) * math.sin(v.node_out) * v.cos_i_out), a_ * (math.cos(u_) * math.sin(v.node_out) + math.sin(u_) * math.cos(v.node_out) * v.cos_i_out)))
xy = np.array(xy)
near("separation of the third star on 2029-01-01 (mas)", np.median(np.hypot(*xy.T)), sk["separation_mas"], 0.2)
near("its position angle (deg)", math.degrees(math.atan2(np.median(xy[:, 1]), np.median(xy[:, 0]))) % 360, sk["position_angle_deg"], 0.3)

# ---------------------------------------------------------------- Part 3: files
part = "files"
print("\n== 3. Files and rules ==")
# The fit script alone in an empty folder, in a fresh isolated interpreter in which the author's own package cannot be found
FITPY, TABLES = f"{PRE}fit_triple.py", ("eclipses.csv", "gaia_epoch_astrometry.csv", "config.json")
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
d = m.Data(pathlib.Path(sys.argv[2]))
print(len(d.t_ecl), len(d.t_ast), len(d.dep), 'astromoy' in sys.modules)
"""
HELP = BLOCK + "sys.argv = sys.argv[1:]\nrunpy.run_path(sys.argv[0], run_name='__main__')\n"


def alone(code, *args, cwd):
    q = subprocess.run([sys.executable, "-I", "-B", "-c", code, *map(str, args)], cwd=cwd, capture_output=True, text=True, encoding="utf-8", timeout=600)
    return q.returncode, q.stdout.strip(), q.stderr.strip()[-300:]


with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    want = f"{len(e)} {len(G)} {2 * len(cl.SECTORS)} False"
    for lab, sub, pre in (("packaged file names", "a", PRE), ("plain file names", "b", ""), ("plain names in a subfolder inputs", "c", "inputs/")):
        (tmp / sub / "inputs").mkdir(parents=True)
        shutil.copyfile(CODE / FITPY, tmp / sub / FITPY)
        for f in TABLES:
            shutil.copyfile(CODE / f"{PRE}{f}", tmp / sub / f"{pre}{f}")
        rc, so, se = alone(LOAD, tmp / sub / FITPY, tmp / sub, cwd=tmp / sub)
        ok(f"the fit script alone: import and data, {lab}", rc == 0 and so == want, so or se)
    rc, so, se = alone(HELP, tmp / "a" / FITPY, "--help", cwd=tmp / "a")
    ok("the fit script alone: --help", rc == 0 and all(w in so for w in ("--steps", "--walkers", "--thin", "--years", "--inputs", "--outputs")), se or f"{len(so)} characters")
fit_src = (CODE / FITPY).read_text(encoding="utf-8")
used = {m[1] for m in re.finditer(r"^\s*(?:from|import) ([A-Za-z_]\w*)", fit_src, re.M)}
ok("the fit script needs only public packages", used <= set(sys.stdlib_module_names) | {"numpy", "pandas", "numba", "scipy", "emcee", "rebound"}, ", ".join(sorted(used - set(sys.stdlib_module_names))))
ok("the documented command is that of the run", "--steps 6000 --walkers 96 --thin 100 --years 5000" in cl.run_command and '"--thin", type=int, default=20' in fit_src
   and all(cl.run_command in docs[d].read_text(encoding="utf-8") for d in docs if d in ("notes", "zenodo")), cl.run_command)  # fmt: skip
PINS = ("emcee==3.1.6", "h5py==3.12.1", "rebound==4.4.7")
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
ok("plot series are labelled and finite", len(ser) == 4 and all(s["label"] and s["points"] and all(len(r) in (2, 3) and all(map(fin, r)) for r in s["points"]) for s in ser), ", ".join(f"{s['label']} {len(s['points'])}" for s in ser))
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
for phrase in ("not first to see either orbit", "New here", "Hartman", "Gaia DR4", "not sampled", "tilt is not settled", "without tides", "support, not an independent discovery", "2027 eclipse observations can help settle the mutual tilt", "Hejazi", "Pate", *(f"(assets/{ID}/{f}.webp)" for f in FIGS)):
    ok(f"entry says '{phrase}'", phrase in ENTRY.read_text(encoding="utf-8"), quiet=True)
flat = lambda s: re.sub(r"\s+", " ", s)
for d, path in docs.items():
    s = flat(path.read_text(encoding="utf-8"))
    ok(f"{d}: the eclipse times 'support', headline values are conditional", "eclipse times support the eclipsing pair being one member of Gaia's 1,447 d orbit." in s
       and "Headline masses, branch weights, and forecasts are conditional on the sampled side of the 180° photocentre node twin." in s)  # fmt: skip
    ok(f"{d}: contact in the high-tilt runs", all(w in s for w in ("24 of 24", "0.00017 to 0.507", "6.13")))
    ok(f"{d}: conditional masses come before the overall one", 0 < s.find("0.164 ± 0.011") < s.find("0.185 (+") and 0 < s.find("0.231 (+0.025/−0.020)") < s.find("0.185 (+"))
ok("the notes name the SIMBAD papers and the catalogues searched", all(w in docs["notes"].read_text(encoding="utf-8") for w in ("2022ApJ...927..122H", "EB?", "25597508", "25704329", "25668010", "25623996", "25662272", "25652004", "25507298", "25662858")))
if LAYOUT != "skydex":
    md = json.loads((HERE / "metadata.json").read_text(encoding="utf-8"))
    mm = md["metadata"]
    ok("Zenodo metadata", mm["creators"] == [{"name": "Prakash, Saurabh", "affiliation": "Independent Researcher"}] and mm["license"] == "cc-by-4.0" and mm["upload_type"] == "dataset" and len(mm["description"]) > 500 and "@" not in json.dumps(mm))
if LAYOUT == "source":
    same = lambda p, q: p.read_bytes() == q.read_bytes()
    ok("summary.md is the Skydex entry", same(HERE / "summary.md", ENTRY))
    ok("notes.md is the notes file of the entry", same(HERE / "notes.md", CODE / f"{PRE}notes.md"))
    ok("the entry carries this verifier", same(HERE / "verify_22131853.py", CODE / "verify_22131853.py"))
    z = {p.name: p for p in (HERE / "zenodo").iterdir()}
    src = {p.name: p for p in (*sky, *(HERE / "figs").glob("*.png"), *(HERE / "templates").iterdir(), HERE / "metadata.json")}
    ok("the Zenodo folder holds every file, unchanged", set(z) == set(src) | {"README.md"} and all(same(z[n], src[n]) for n in src), f"{len(z)} files")
    with zipfile.ZipFile(HERE / "zenodo_22131853.zip") as zz:
        ok("the Zenodo archive equals the folder", set(zz.namelist()) == set(z) and all(zz.read(n) == z[n].read_bytes() for n in z))

print(f"\n== Totals, {LAYOUT} layout ==")
for n, lab in (("science", "Results recomputed from the data"), ("files", "Files, rules and the fit script on its own"), ("printed", "Printed values against their tables (copying only)")):
    print(f"{lab}: {sum(results[n])} of {len(results[n])} passed")
bad = sum(not v for r in results.values() for v in r)
print("RESULT:", f"{bad} FAILED" if bad else "100% PASS")
sys.exit(1 if bad else 0)
