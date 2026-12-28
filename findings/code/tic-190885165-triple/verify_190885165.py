#!/usr/bin/env python3
"""Check the TIC 190885165 package. Exit code 0 only if every check passes.

Part 1  the numbers printed in the documents against the JSON and CSV files (this shows only that they were copied correctly)
Part 2  the main results recomputed from the data, with code written apart from the package's own where possible
Part 3  the fit script on its own, files, sizes, copies, Skydex rules, private paths, e-mail addresses, wording and secrets
The three parts are counted separately at the end.
Not checked: the photometry, the eclipse timing and the sampling itself, and the literature facts entered by hand.
Passing does not mean that the chain has converged. It has not, and part 2 checks that the package says so.
Works in the source folder, in a Skydex checkout and in the flat Zenodo folder; the whole chain is not in the Skydex copy.
Needs rebound==4.4.10, emcee==3.1.6, numpy, scipy, pandas, PyYAML and Pillow. Does not sample. Takes a few minutes."""
import datetime as dt, functools, importlib.util, json, math, pathlib, re, shutil, subprocess, sys, tempfile, zipfile

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
print = functools.partial(print, flush=True)
import emcee, numpy as np, pandas as pd, yaml
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
ID, PRE = "tic-190885165-triple", "tic190885165_"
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
CHAIN = {"source": HERE / "chain" / f"{PRE}chain.npz", "zenodo": HERE / f"{PRE}chain.npz"}.get(LAYOUT)
FIGS = ("velocities", "eclipses", "chain")


def module(name, path):
    sp = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


results = {"printed": [], "science": [], "files": []}
part = "printed"


def ok(name, cond, detail=""):
    results[part].append(bool(cond))
    print(f"[{'PASS' if cond else 'FAIL'}] {name}" + (f": {detail}" if detail else ""))


def near(name, got, want, tol):
    ok(name, abs(got - want) <= tol, f"{got:.8g} against {want:.8g} (tolerance {tol:.2g})")


cl = module("claims", CODE / f"{PRE}claims.py")
cl.TEMPLATE_DIRS.append(HERE / "templates")
D, R, X, V = cl.D, cl.R, cl.X, cl.V
MODES = ("prograde", "retrograde")
table = lambda n: pd.read_csv(CODE / f"{PRE}{n}.csv")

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
                rest = re.sub(pat, lambda m: chr(0) * len(m[0]), rest, flags=re.M)
            n_static += len(cl.NUMBER.findall(s))
            for m in cl.NUMBER.finditer(rest):
                bad.append(f"no source for '{m[0]}' in {s[max(0, m.start() - 30) : m.end() + 25]!r}")
        if text.startswith(want, pos):
            pos += len(want)
            if i % 2:
                k = len(cl.NUMBER.findall(want))
                n_num += k
                results[part] += [True] * k
        else:
            k = next((k for k in range(min(len(want), len(text) - pos)) if want[k] != text[pos + k]), 0)
            bad.append(f"document has '{text[pos + max(0, k - 30):pos + k + 30]}', source gives '{want[max(0, k - 30):k + 30]}'")
            break
    if pos != len(text) and not bad:
        bad.append("extra text at the end")
    ok(f"{doc}: {n_num} printed values equal their sources; {n_static} fixed numbers (names, dates, limits) are listed", not bad, "; ".join(bad[:60]))
ent = yaml.safe_load(ENTRY.read_text(encoding="utf-8").split("---", 2)[1])

# ---------------------------------------------------------------- Part 2: results recomputed
part = "science"
print("\n== 2. Results recomputed ==")
GM, KMS, RSUN = 2.9591220828559e-4, 149597870.7 / 86400, 0.00465047
g = cl.gaia
PG, EG, WG, TPG = g.period, g.eccentricity, math.radians(g.arg_periastron), 936.875 + g.t_periastron
T0, P_IN = 1712.9762, 3.2984184


def true(t, p=PG, e=EG, tp=TPG):
    """True anomaly and radius (orbit of size 1); Newton's method, written apart from the package's fixed-point iteration"""
    M = np.mod(2 * np.pi * (np.asarray(t, float) - tp) / p + np.pi, 2 * np.pi) - np.pi
    E = M + e * np.sin(M)
    for _ in range(12):
        E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    return 2 * np.arctan2(math.sqrt(1 + e) * np.sin(E / 2), math.sqrt(1 - e) * np.cos(E / 2)), 1 - e * np.cos(E)


def drift(t, tp=TPG):
    return np.cos(true(t, tp=tp)[0] + WG) + EG * math.cos(WG)


def fit(A, y):
    q, *_ = np.linalg.lstsq(A, y, rcond=None)
    r = y - A @ q
    return q, r, math.sqrt((r**2).mean())


# Velocities: both stars in one linear fit
rv = table("rv")
t, vB, vA = rv.btjd.to_numpy(), rv.v1.to_numpy(), rv.v2.to_numpy()
near("number of velocity pairs", len(rv), V.n, 0)
ph = np.sin(2 * np.pi * (t - T0) / P_IN)


def pair_fit(extra=None):
    z, o = np.zeros(len(t)), np.ones(len(t))
    A = np.vstack([np.column_stack([o, ph, z]), np.column_stack([o, z, -ph])])
    if extra is not None:
        A = np.column_stack([A, np.r_[extra, extra]])
    q, r, s = fit(A, np.r_[vB, vA])
    return q, np.sqrt(np.diag(np.linalg.inv(A.T @ A)) * (r @ r) / (len(r) - A.shape[1])), s


near("scatter of the velocities without an outer orbit (km/s)", pair_fit()[2], V.rms_without, 1e-6)
q, e, s = pair_fit(drift(t))
near("scatter with Gaia's orbit (km/s)", s, V.rms_with, 1e-6)
near("amplitude of the pair as a whole (km/s)", q[3], V.K_pair, 1e-6)
ok("velocity amplitude has negative sign (180° flip of Gaia light-centre node)", q[3] < 0 and V.K_pair < 0, f"K_pair={q[3]:.3f} km/s")
near("its error (km/s)", e[3], V.K_pair_err, 1e-6)
ok("amplitudes of stars A and B, mean velocity", abs(q[2] - V.K_A) < 1e-6 and abs(q[1] - V.K_B) < 1e-6 and abs(q[0] - V.gamma) < 1e-6, f"{q[2]:.1f}, {q[1]:.1f}, {q[0]:.1f} km/s")
near("scatter with one free step between the seasons (km/s)", pair_fit((t > -1000).astype(float))[2], V.season_offset_rms, 1e-6)
near("share of random outer phases that fit as well (own grid)", np.mean([pair_fit(drift(t, TPG + f * PG))[2] <= s for f in (np.arange(1500) + 0.5) / 1500]), V.phases_as_good, 0.003)
kp = 2 * math.pi * g.semi_major_axis / g.parallax * math.sin(math.radians(g.inclination)) / PG / math.sqrt(1 - EG**2) * KMS
near("amplitude expected from Gaia's orbit of the light centre (km/s)", kp, V.K_pair_from_gaia, 1e-3)
ok("measured and expected amplitude agree within two errors (with 180° node flip)", q[3] < 0 and abs(-q[3] - kp) < 2 * e[3], f"signed {q[3]:.2f} vs -{kp:.2f} km/s (diff {-q[3] - kp:.2f} ± {e[3]:.2f} km/s)")
m3 = lambda k: P_IN * 86400 * ((q[1] + q[2]) * 1e3) ** 2 * k * 1e3 / (2 * math.pi * 1.32712440018e20)
ok("masses of A and B times sin³ i", abs(m3(q[1]) - V.m_A_sin3i) < 1e-4 and abs(m3(q[2]) - V.m_B_sin3i) < 1e-4, f"{m3(q[1]):.4f}, {m3(q[2]):.4f}")
gap = np.abs(vB - vA)
hf = {k: fit(np.abs(np.sin(2 * np.pi * (t - T0) / p))[:, None], gap)[2] for k, p in (("full", P_IN), ("half", P_IN / 2))}
ok("velocity difference repeats at 3.2984 d and not at half of it", hf["full"] < 2 and hf["half"] > 30 and all(abs(hf[k] - V.peak_gap_rms[k]) < 1e-6 for k in hf), f"scatter {hf['full']:.1f} against {hf['half']:.0f} km/s")
ok("the planet candidates have half the period of the binary", all(abs(2 * p / P_IN - 1) < 3e-4 for p in (X.ctoi.period_d, X.kunimoto.period_d)), f"twice the periods: {2 * X.ctoi.period_d:.4f} and {2 * X.kunimoto.period_d:.4f} d")
ok("our period agrees with Prša et al. (2022)", abs(cl.LINE.period_d - X.prsa.period_d) < 2 * X.prsa.period_err_d, f"difference {cl.LINE.period_d - X.prsa.period_d:.5f} ± {X.prsa.period_err_d:.5f} d")

# Third star from single formulas, by bisection
pair = R.third_star_without_fit.pair_mass


def third(a):
    lo, hi = 1e-3, 1.0
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (GM * (pair + m) * (PG / 2 / math.pi) ** 2) ** (1 / 3) * m / (pair + m) < a else (lo, m)
    return lo


near("mass of star C from the light centre, if dark", third(g.semi_major_axis / g.parallax), R.third_star_without_fit.from_light_centre_if_dark, 1e-5)
near("mass of star C from the velocities", third(abs(q[3]) / KMS * PG * math.sqrt(1 - EG**2) / 2 / math.pi / math.sin(math.radians(g.inclination))), R.third_star_without_fit.from_velocities, 1e-5)

# Gaia transits
tr = table("gaia_transits")
a = np.radians(tr.scan_angle_deg.to_numpy())
yr = (tr.btjd.to_numpy() - 936.875) / 365.25
base = np.column_stack([np.sin(a), np.cos(a), yr * np.sin(a), yr * np.cos(a), tr.parallax_factor])
nu, rad = true(tr.btjd)
z = tr.along_scan_mas.to_numpy()
near("Gaia transits: scatter without an orbit (mas)", fit(base, z)[2], R.astrometry.rms_without, 1e-6)
qa, _, sa = fit(np.column_stack([base, *(u * w for u in (rad * np.cos(nu), rad * np.sin(nu)) for w in (np.cos(a), np.sin(a)))]), z)
near("Gaia transits: scatter with the orbit (mas)", sa, R.astrometry.rms_with, 1e-6)
near("Gaia transits: orbit of the light centre against Gaia DR4 (mas)", np.linalg.svd(qa[5:].reshape(2, 2), compute_uv=False)[0], g.semi_major_axis, 3 * g.semi_major_axis_error)

# Eclipse times
ev = table("events")
for lab, d in ev.groupby("product"):
    A = np.column_stack([np.ones(len(d)), d.halfcycle / 2, d.primary])
    n_, r_ = true(d.btjd)
    s0, s1 = fit(A, d.oc_min.to_numpy())[2], fit(np.column_stack([A, r_ * np.sin(n_ + WG)]), d.oc_min.to_numpy())[2]
    ok(f"eclipse times, {lab}: number and scatter without and with Gaia's orbit", len(d) == R.timing[lab].n and abs(s0 - R.timing[lab].rms_without) < 1e-6 and abs(s1 - R.timing[lab].rms_with) < 1e-6, f"{len(d)}, {s0:.2f} → {s1:.2f} min")
spoc = ev[ev["product"] == "SPOC"]
jit = np.median(np.concatenate([table(f"draws_{m}").jitter_min for m in MODES]))
pf = np.polyfit(spoc.halfcycle, (spoc.btjd - T0 - spoc.halfcycle * P_IN / 2) * 1440, 1, w=1 / np.hypot(spoc.err_min, jit))
near("period from the straight line through the TESS times (d)", P_IN + 2 * pf[0] / 1440, cl.LINE.period_d, 1e-9)
near("reference time of that line (BTJD)", T0 + pf[1] / 1440, cl.LINE.t0_btjd, 1e-6)
ok("sectors named in the entry are those of the table of times", {int(x) for x in re.findall(r"\d+", ent["data"]["release"].split(";")[0])} == set(cl.SECTORS), str(cl.SECTORS))
ok("the TESS data run from 2019 to 2024", (min(cl.YEAR.values()), max(cl.YEAR.values())) == (2019, 2024))

# Convergence
mo = table("chain_moments")
names = [c[5:] for c in mo.columns if c.startswith("mean_")]
worst_r = worst_t = 0
for sec in ("all", "kept"):
    ac = table(f"chain_autocorrelation_{sec}")
    for m in MODES:
        d = mo[(mo.section == sec) & (mo["mode"] == m)]
        for n in names:
            want = D["modes"][m][sec]["params"][n]
            rh = math.sqrt((d.steps.iloc[0] - 1) / d.steps.iloc[0] + d[f"mean_{n}"].var(ddof=1) / d[f"var_{n}"].mean())
            f = 2 * np.cumsum(ac[f"{m}_{n}"].to_numpy()) - 1
            f = f[np.argmax(np.arange(len(f)) >= 5 * f)]
            worst_r, worst_t = max(worst_r, abs(rh - want["split_rhat"])), max(worst_t, abs(f / want["tau"] - 1))
near("split R-hat from the means and variances of the walkers, largest difference", worst_r, 0, 1e-4)  # the table has nine digits
near("autocorrelation times from the autocorrelation functions, largest relative difference", worst_t, 0, 1e-3)
for m in MODES:
    k = D["modes"][m]["kept"]
    ok(f"{m} mode: not converged, and recorded as such", k.max_rhat > 1.05 and k.min_steps_per_tau < 50 and k.converged is False, f"R-hat up to {k.max_rhat:.2f}, τ up to {k.max_tau:.0f} steps, length {k.min_steps_per_tau:.1f} τ")
dr = {m: table(f"draws_{m}") for m in MODES}
ok("the draws belong to the right mode", (dr["prograde"].node <= 90).all() and (dr["retrograde"].node > 90).all())
if CHAIN:
    with np.load(CHAIN) as c:
        ch, cn = c["chain"], [str(n) for n in c["names"]]
    ok("chain: 3,000 steps, 48 walkers, 14 parameters", ch.shape == (3000, 48, 14) and cn == names and (D.n_steps, D.n_walkers, D.kept_steps) == (3000, 48, 1500))
    retro = ch[-1, :, 6] > 90
    ok("chain: 24 walkers in each mode, none ever changed", retro.sum() == 24 and ((ch[:, :, 6] > 90) == retro).all() and D.walkers_that_changed_mode == 0)
    for m, w in (("prograde", ~retro), ("retrograde", retro)):
        for sec, x in (("all", ch[:, w]), ("kept", ch[1500:, w])):
            h = len(x) // 2
            y = np.stack([*np.moveaxis(x[:h], 1, 0), *np.moveaxis(x[h:], 1, 0)])  # half walkers, steps, parameters
            rh = np.sqrt((h - 1) / h + y.mean(1).var(0, ddof=1) / y.var(1, ddof=1).mean(0))
            tau = emcee.autocorr.integrated_time(x, tol=0)
            k = D["modes"][m][sec]
            ok(f"chain, {m}, {sec} steps: R-hat and τ", abs(rh.max() - k.max_rhat) < 1e-9 and abs(tau.max() - k.max_tau) < 1e-6 and abs(len(x) / tau.max() - k.min_steps_per_tau) < 1e-6, f"R-hat {rh.max():.3f}, τ {tau.max():.1f}, length {len(x) / tau.max():.2f} τ")
        ok(f"chain, {m}: medians and ranges of all parameters", np.allclose(np.percentile(ch[1500:, w], D.quantile_levels, axis=(0, 1)).T, [D["modes"][m]["quantiles"][n] for n in names], rtol=1e-12))
        near(f"chain, {m}: spread of star C's mass in the last 500 steps", ch[2500:, w, 2].std(), D["modes"][m]["spread_of_mc_by_500_steps"][-1], 1e-12)
    ok("chain, both modes: medians and ranges", np.allclose(np.percentile(ch[1500:], D.quantile_levels, axis=(0, 1)).T, [D.combined_quantiles[n] for n in names], rtol=1e-12))
for m in MODES:
    q_ = np.percentile(dr[m][names], [15.865, 50, 84.135], axis=0)
    w_ = np.array([D["modes"][m]["quantiles"][n][1:4] for n in names]).T
    dev = np.abs(q_ - w_) / ((w_[2] - w_[0]) / 2)
    ok(f"{m}: medians and 68% ranges from the {len(dr[m])} packaged draws", dev.max() < 0.12, f"largest difference {dev.max():.3f} of the half range")

# The packaged fit script against the stored chain
ck = module("checks", CODE / f"{PRE}package_checks.py")
F = ck.fit
for m in MODES:
    k = np.linspace(0, len(dr[m]) - 1, 60).astype(int)
    diff = max(abs(F.lp(p) - v) for p, v in zip(dr[m][names].to_numpy()[k], dr[m].ln_posterior.to_numpy()[k]))
    near(f"{m}: the packaged script returns the stored ln(posterior) of 60 draws, largest difference", diff, 0, 0.01)  # the draws are stored with ten digits
    if CHAIN:
        w = retro if m == "retrograde" else ~retro
        with np.load(CHAIN) as c:
            L = c["logp"]
        near(f"{m}: the same for 30 points of the whole chain in full precision", max(abs(F.lp(ch[i, j]) - L[i, j]) for i, j in zip(np.linspace(1500, 2999, 30).astype(int), np.resize(np.flatnonzero(w), 30))), 0, 1e-5)
    b = np.array(D["modes"][m]["best"])
    near(f"{m}: ln(posterior) at the best point", F.lp(b), D["modes"][m]["best_ln_posterior"], 1e-6)
    mid, sep, pred, al = F.model(b)
    w = R.best[m]
    ok(f"{m}: χ² of times and velocities, light centre at the best point", abs((((mid - F.times) * 1440) ** 2 / (F.err**2 + b[13] ** 2)).sum() - w.chi2_times) < 1e-5 and abs((((pred - [vB, vA]) / 1.25) ** 2).sum() - w.chi2_velocities) < 1e-6 and abs(al - w.light_centre_mas) < 1e-9, f"{w.chi2_times:.1f}, {w.chi2_velocities:.1f}, {al:.3f} mas")

# Derived quantities, formulas written out here
both = pd.concat(dr.values(), ignore_index=True)
for m, d in (*dr.items(), ("combined", both)):
    M = d.ma + d.mb + d.mc
    ao = np.cbrt(GM * M * (d.po / 2 / np.pi) ** 2)
    ai = np.cbrt(GM * (d.ma + d.mb) * (d.pin / 2 / np.pi) ** 2)
    io, ii, no = np.radians(d.iout), np.radians(d.iin), np.radians(d.node)
    n1, n2 = np.array([np.sin(ii) * np.sin(no), -np.sin(ii) * np.cos(no), np.cos(ii)]), np.array([0 * io, -np.sin(io), np.cos(io)])
    own = dict(m_total=M, a_out_au=ao, a_in_rsun=ai / RSUN, period_ratio=d.po / d.pin, tilt_deg=np.degrees(np.arctan2(np.linalg.norm(np.cross(n1.T, n2.T), axis=1), (n1 * n2).sum(0))), size_ratio=ao / ai,
               K_pair_kms=2 * np.pi * ao * d.mc / M * np.sin(io) / d.po / np.sqrt(1 - d.ecc**2) * KMS, delay_s=ao * d.mc / M * np.sin(io) * 499.004784,
               over_stability_limit=ao / ai * (1 - d.ecc) / 2.8 / ((M / (d.ma + d.mb)) * (1 + d.ecc) / np.sqrt(1 - d.ecc)) ** 0.4)  # fmt: skip
    dev = {n: max(abs(u - R["derived"][m][n][k]) for u, k in zip(np.percentile(v, [15.865, 50, 84.135]), ("lo68", "median", "hi68"))) / abs(np.median(v)) for n, v in own.items()}
    ok(f"{m}: {len(own)} derived quantities", max(dev.values()) < 1e-5, f"largest relative difference {max(dev.values()):.1e}")
near("share of draws with star C below 0.075 solar masses", (both.mc < 0.075).mean(), R.share_mc_below_0p075, 1e-12)

# Tilt profile
pr = cl.FOUND
diff = max(abs(F.lp(np.array([u["node_deg" if n == "node" else n] for n in names])) - u["ln_posterior"]) for u in pr.to_dict("records"))
near("tilt profile: ln(posterior) of every listed fit, largest difference", diff, 0, 0.02)

# Stability
st = table("stability")
ok("stability: every draw bound for 5000 years", len(st) == R.stability.draws == R.stability.bound and st.years.min() > 4990 and st.a_in_spread.max() < 0.01 and st.a_out_spread.max() < 0.01 and st.max_e_out.max() < 0.4, f"{len(st)} draws, outer size varies by at most {100 * st.a_out_spread.max():.2f}%")
ok("stability: summary equals the table", abs(st.max_e_in.max() - R.stability.max_e_in) < 1e-6 and abs(st.min_e_out.min() - R.stability.min_e_out) < 1e-6 and abs(st.a_out_spread.max() - R.stability.a_out_spread_max) < 1e-6)
for m in MODES:  # another integrator for a shorter time
    s_, _ = F.system(dr[m][names].to_numpy()[900], accurate=True)
    a0, x = s_.particles[2].orbit(primary=s_.com(0, 2)).a, []
    for y in np.linspace(1, 60, 60) * 365.25:
        s_.integrate(y)
        o = s_.particles[2].orbit(primary=s_.com(0, 2))
        x.append((abs(o.a / a0 - 1), o.e, s_.particles[1].orbit(primary=s_.particles[0]).e))
    x = np.max(x, axis=0)
    ok(f"stability, {m}: one draw for 60 years with IAS15", x[0] < 0.01 and x[1] < 0.3 and x[2] < 0.01, f"outer size within {100 * x[0]:.2f}%, inner eccentricity below {x[2]:.4f}")

# Forecast
fe, fv = cl.ecl, cl.vel
line = cl.LINE.t0_btjd + fe.half_cycle * cl.LINE.period_d / 2 + 2457000
near("constant-period times of the forecast, largest difference (d)", np.abs(line - fe.constant_period_bjd_tdb).max(), 0, 2e-6)
near("offsets of the forecast, largest difference (min)", np.abs((fe.bjd_tdb - fe.constant_period_bjd_tdb) * 1440 - fe.offset_combined_median_min).max(), 0, 2e-3)
zero = dt.datetime(2000, 1, 1, 12)
gp = [abs((zero + dt.timedelta(days=b - 2451545.0, seconds=-69.184) - dt.datetime.fromisoformat(u)).total_seconds()) for b, u in zip(fe.bjd_tdb, fe.utc_barycentric)]
ok("UTC labels of the forecast", max(gp) < 1.2, f"largest difference {max(gp):.2f} s")
ok("the eclipse forecast covers 2027", fe.utc_barycentric.iloc[0] < "2027-01-01" and fe.utc_barycentric.iloc[-1] > "2027-12-31" and (np.diff(fe.half_cycle) == 1).all(), f"{len(fe)} eclipses")
hc = fe.half_cycle.to_numpy()[::12]
other = {}
for m in MODES:
    o = []
    for p in dr[m][names].to_numpy()[7::18]:  # not the draws behind the table
        s_, ep = F.system(p)
        o.append((F.eclipses(s_, ep, p, hc)[0] + 2457000 - line.to_numpy()[::12]) * 1440)
    other[m] = np.array(o)
other["combined"] = np.concatenate([other[m] for m in MODES])
for m, o in other.items():
    c_ = fe[[f"offset_{m}_{k}_min" for k in ("lo68", "median", "hi68")]].to_numpy()[::12].T
    ok(f"eclipse forecast, {m}, from {len(o)} other draws", np.abs(np.median(o, 0) - c_[1]).max() < 0.2 and np.abs((np.percentile(o, 84.135, axis=0) - np.percentile(o, 15.865, axis=0)) / (c_[2] - c_[0]) - 1).max() < 0.3, f"medians within {np.abs(np.median(o, 0) - c_[1]).max():.2f} min")
day = fv.bjd.to_numpy()[::5] - 2457000
pc, pt = cl.PC, table("mean_period")
ok("average outer period: summary equals the table", all(abs(np.percentile(pt.mean_period, a_) - pc.mean_period_d[k_]) < 1e-6 for a_, k_ in ((15.865, "lo68"), (50, "median"), (84.135, "hi68"))) and pt.rms_kms.max() < 0.02, f"{np.median(pt.mean_period):.2f} d")
gap_ = []
for m in MODES:  # average period from the upward crossings of the mean velocity, integrated with IAS15
    for p in dr[m][names].to_numpy()[[300, 1500]]:
        s_, ep = F.system(p, accurate=True)
        tt = np.arange(ep, ep + 13.2 * p[7], 2.0)
        vv = F.velocities(s_, ep, tt, 0.0)
        vv = (p[1] * vv[0] + p[0] * vv[1]) / (p[0] + p[1])
        up = np.flatnonzero((vv[:-1] < 0) & (vv[1:] >= 0))
        x_ = tt[up] - vv[up] * 2.0 / (vv[up + 1] - vv[up])
        gap_.append(p[7] - np.polyfit(np.arange(len(x_)), x_, 1)[0])
near("starting minus average outer period, from velocity crossings with IAS15 (d)", np.mean(gap_), pc.start_minus_mean_d.median, 0.03)
gw = np.exp(-0.5 * (((pt.mean_period - 227.33) / 0.34) ** 2 - ((pt.po - 227.33) / 0.34) ** 2))
near("average period after weighting again (d), mean", (gw * pt.mean_period).sum() / gw.sum(), pc.reweighted.mean_period_d.median, 0.05)
near("mass of star C after weighting again, mean", (gw * pt.mc).sum() / gw.sum(), pc.reweighted.mc.median, 0.002)
sh_ = [(gw * pt[c_]).sum() / gw.sum() - pt[c_].mean() for c_ in pt.columns if c_.startswith(("highest", "lowest_2027-09"))]
ok("shift of the forecast dates after weighting again", all(1.5 < x < 4.5 for x in sh_) and round(cl.HIGH2.shift_d) == round(cl.LOW2.shift_d), " and ".join(f"{x:.1f}" for x in sh_) + " days")
curve = []
for p in both.itertuples():  # Kepler orbit with the average period in place of the three-body integration
    M, w = p.ma + p.mb + p.mc, math.radians(248.50)
    K = 2 * math.pi * (GM * M * (p.po / 2 / math.pi) ** 2) ** (1 / 3) * p.mc / M * math.sin(math.radians(p.iout)) / p.po / math.sqrt(1 - p.ecc**2) * KMS
    ep = 1712.9762 + p.t_offset_min / 1440  # the phase is set at Gaia's periastron date
    anom = 2 * math.pi * (ep - 953.443) / p.po + math.radians(p.mean_long_deg - 248.50)
    pm = p.po - pc.start_minus_mean_d.median
    curve.append(p.gamma - K * (np.cos(true(day, pm, p.ecc, ep - anom * pm / 2 / math.pi)[0] + w) + p.ecc * math.cos(w)))
lo, md_, hi = np.percentile(curve, [15.865, 50, 84.135], axis=0)
f_ = fv[[f"v_pair_combined_{k}_kms" for k in ("lo68", "median", "hi68")]].to_numpy()[::5].T
near("velocity forecast from Kepler orbits of all draws, largest difference of the medians (km/s)", np.abs(md_ - f_[1]).max(), 0, 0.2)
near("velocity forecast: 68% ranges, largest difference (km/s)", max(np.abs(lo - f_[0]).max(), np.abs(hi - f_[2]).max()), 0, 0.3)
half = len(md_) // 3
for e_, k in ((cl.HIGH, md_[: 2 * half].argmax()), (cl.LOW, half + md_[half:].argmin())):
    near(f"date of the {e_.kind} velocity (BJD), Kepler orbits", day[k] + 2457000, e_.bjd.median, 3)
ok("lost light: our star explains it best in every sector", cl.loc.runner_up_residual_ratio.min() > 10 and np.hypot(cl.loc.east_arcsec, cl.loc.north_arcsec).max() < 3, f"next star worse by at least {cl.loc.runner_up_residual_ratio.min():.0f} times")

# ---------------------------------------------------------------- Part 3: files
part = "files"
print("\n== 3. Files and rules ==")
near("entry position against context file: RA", ent["coords"]["ra_deg"], X.star.ra_deg, 1e-7)
near("entry position against context file: Dec", ent["coords"]["dec_deg"], X.star.dec_deg, 1e-7)
# The fit script alone in an empty folder, in a fresh isolated interpreter with the real packages; the author's own package is blocked
FITPY, TABLES = f"{PRE}run.py", ("events.csv", "rv.csv")
BLOCK = """import sys, runpy, importlib.util
class Block:
    def find_spec(self, name, path=None, target=None):
        if name.split('.')[0] == 'astro' + 'moy':
            raise ModuleNotFoundError('blocked: ' + name)
sys.meta_path.insert(0, Block())
"""
LOAD = BLOCK + """import rebound, emcee, numpy
sp = importlib.util.spec_from_file_location('fit', sys.argv[1])
m = importlib.util.module_from_spec(sp); sys.modules['fit'] = m; sp.loader.exec_module(m)
m.use(sys.argv[2])
p = numpy.array([float(x) for x in sys.argv[3:]])
print(rebound.__version__, emcee.__version__, len(m.times), len(m.tr), round(float(m.lp(p)), 5), 'astro' + 'moy' in sys.modules)
"""
MAIN = BLOCK + "sys.argv = sys.argv[1:]\nrunpy.run_path(sys.argv[0], run_name='__main__')\n"


def alone(code, *args, cwd):
    p = subprocess.run([sys.executable, "-I", "-B", "-c", code, *map(str, args)], cwd=cwd, capture_output=True, text=True, encoding="utf-8", timeout=900)
    return p.returncode, p.stdout.strip(), p.stderr.strip()[-300:]


with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    want = f"4.4.10 3.1.6 {len(spoc)} {len(t)} {round(D['modes']['prograde']['best_ln_posterior'], 5)} False"
    for lab, sub, pre in (("packaged file names", "a", PRE), ("plain file names", "b", "")):
        (tmp / sub).mkdir()
        shutil.copyfile(CODE / FITPY, tmp / sub / FITPY)
        for f in TABLES:
            shutil.copyfile(CODE / f"{PRE}{f}", tmp / sub / f"{pre}{f}")
        rc, so, se = alone(LOAD, tmp / sub / FITPY, tmp / sub, *(repr(float(x)) for x in D["modes"]["prograde"]["best"]), cwd=tmp / sub)
        ok(f"the fit script alone: import of the real packages, data and one likelihood, {lab}", rc == 0 and so == want, so or se)
    rc, so, se = alone(MAIN, tmp / "a" / FITPY, "--help", cwd=tmp / "a")
    ok("the fit script alone: --help", rc == 0 and all(w in so for w in ("--smoke", "--inputs", "--outputs", "--steps", "--workers")), se or f"{len(so)} characters")
    rc, so, se = alone(MAIN, tmp / "b" / FITPY, "--smoke", cwd=tmp / "b")
    ok("the fit script alone: --smoke samples two steps", rc == 0 and "acceptance" in so, so.splitlines()[-1] if so else se)
src = (CODE / FITPY).read_text(encoding="utf-8")
used = {m[1] for m in re.finditer(r"^\s*from ([A-Za-z_]\w*)[\w.]* import", src, re.M)} | {x.strip().split(" ")[0].split(".")[0] for m in re.finditer(r"^\s*import (.+)$", src, re.M) for x in m[1].split(",")}
ok("the fit script needs only public packages", used <= set(sys.stdlib_module_names) | {"numpy", "rebound", "emcee"} and {"numpy", "rebound", "emcee"} <= used, ", ".join(sorted(used - set(sys.stdlib_module_names))))
CMDS = (f"python3 {FITPY} --smoke", f"python3 {FITPY} --steps 3000 --workers 8 --outputs fit_output", "pip install rebound==4.4.10 emcee==3.1.6 numpy")
ok("commands and pinned versions are documented", all(c_ in docs[d].read_text(encoding="utf-8") for d in docs if d in ("notes", "zenodo") for c_ in CMDS))
for f in FIGS:
    p = ASSETS / f"{f}.webp"
    im = Image.open(p)
    ok(f"{f}.webp", im.format == "WEBP" and p.stat().st_size <= 150 * 1000 and min(im.size) >= 900, f"{im.size[0]} × {im.size[1]}, {p.stat().st_size / 1000:.0f} kB (limit 150)")
    if LAYOUT != "skydex":
        p = (HERE if FLAT else HERE / "figs") / f"{f}.png"
        ok(f"{f}.png", p.exists() and Image.open(p).size == im.size)
sky = [p for p in ((ENTRY, *CODE.iterdir()) if FLAT else (ENTRY, *CODE.rglob("*"), *ASSETS.rglob("*"))) if p.is_file() and p != CHAIN and p.suffix != ".png"]  # the PNG figures and the chain go to Zenodo only
ok("Skydex files: none over 500 kB, no binary or cache files besides the chain", all(p.stat().st_size <= 500 * 1000 for p in sky) and not any(p.suffix in (".pyc", ".npz", ".h5", ".fits", ".zip") for p in sky), f"{len(sky)} files, {sum(p.stat().st_size for p in sky) / 1e6:.2f} MB")
if not FLAT:
    ok("Skydex totals: at most 100 files and 5 MB", len(sky) <= 100 and sum(p.stat().st_size for p in sky) < 5e6)
need = "id name short_description claim claim_type status kind uat moving discoverer discovered_date viewer images coords identifiers summary_rows viewer_data reproduce credit data known_check reported_to".split()
ok("entry has every field of the earlier entries", list(ent) == need, ", ".join(set(need) ^ set(ent)))
ok("entry id, status, viewer", ent["id"] == ID and ent["status"] == "candidate" and ent["claim_type"] == "link" and ent["viewer"] == "data-plot" and ent["reported_to"] == "not yet")
ok("short description at most 120 characters", len(ent["short_description"]) <= 120, str(len(ent["short_description"])))
ok("discoverer", ent["discoverer"] == "Saurabh Prakash (@lightninGod100)")
fin = lambda v: isinstance(v, (int, float)) and math.isfinite(v)
ser = ent["viewer_data"]["plot"]["series"]
ok("plot series are labelled and finite", len(ser) == 2 and all(s["label"] and s["points"] and all(len(r) in (2, 3) and all(map(fin, r)) for r in s["points"]) for s in ser), ", ".join(f"{s['label']} {len(s['points'])}" for s in ser))
body = ENTRY.read_text(encoding="utf-8").split("---", 2)[2]
ok("body at most 900 words, sections in order", len(body.split()) <= 900 and re.findall(r"^## (.+)$", body, re.M) == ["Plain-language summary", "What was known", "Methods", "Results", "Limits", "Next test"], f"{len(body.split())} words")
paths = [f["path"] for f in ent["reproduce"]["files"]] + [ent["images"]["figure"]]
ok("every file named in the entry exists", all(((HERE / pathlib.Path(p).name) if FLAT else FIND.parent / p).exists() for p in paths), f"{len(paths)} files")
ok("the claim has at most two sentences", len(re.findall(r"[.](?: |$)", ent["claim"])) <= 2, f"{len(ent['claim'].split())} words")
ok("all three figures are in the body of the entry", all(f"](assets/{ID}/{f}.webp)" in body for f in FIGS))

# Every file that is handed on, and what it is made from. The search words are put together here so that this file does not contain them
MAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}\b|" + "g" + r"mail|everything" + "togain", re.I)
STALE = re.compile("|".join(("stag" + "ed", "stag" + "ing", r"\bdra" + r"ft\b", "not yet inde" + "pendently", "waiting for " + "independent", "not " + "published", "for the " + "reviewers", "to be " + "reviewed", r"\bT" + r"ODO\b", r"\bT" + r"BD\b", "astro" + "moy")), re.I)  # fmt: skip
PRIVATE = re.compile(r"[A-Za-z]:[\\/]+Users[\\/]|/" + r"Users/|/" + r"home/|My " + r"Drive|gh[pousr]_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|BEGIN [A-Z ]*PRIVATE KEY")
seen = {}
for top in ((HERE,) if LAYOUT != "skydex" else (CODE, ASSETS)):
    seen |= {str(p.relative_to(top)): p.read_bytes() for p in top.rglob("*") if p.is_file() and "__pycache__" not in p.parts}
seen[ENTRY.name] = ENTRY.read_bytes()
for n in [n for n in seen if n.endswith(".zip")]:
    with zipfile.ZipFile(HERE / n) as zz:
        seen |= {f"{n}!{k}": zz.read(k) for k in zz.namelist()}
        seen[n] = zz.comment
read = {n: b.decode("utf-8", "replace") for n, b in seen.items() if n.endswith((".md", ".json", ".csv", ".py", ".txt"))}
rest = {n: b for n, b in seen.items() if n not in read}
ok("every file is a text, an image, the chain or the archive", all(n.endswith((".png", ".webp", ".zip", "chain.npz")) for n in rest), f"{len(read)} texts, {len(rest)} others")
for lab, pat in (("no e-mail address in any file", MAIL), ("no unfinished wording and no name of a private package in any file", STALE), ("no private paths or secrets in any file", PRIVATE)):
    hit = [f"{n}: {m[0]}" for n, s in read.items() for m in [pat.search(s)] if m]
    ok(lab, not hit, "; ".join(hit) or f"{len(read)} texts")
ok("no e-mail address inside images and archives", not [n for n, b in rest.items() if (b"g" + b"mail") in b.lower()], f"{len(rest)} files")
squash = lambda s: re.sub(r"\s+", " ", s).replace("**", "").replace("<b>", "").replace("</b>", "")
rh = [f"{D['modes'][m]['kept'].max_rhat:.2f}" for m in MODES]
for d, path in docs.items():
    s = squash(path.read_text(encoding="utf-8"))
    ok(f"{d}: missing convergence is stated with both R-hat values", re.search(r"chain has not converged", s) is not None and all(x in s for x in rh) and "provisional" in s)
    ok(f"{d}: earlier work is credited", all(w in s for w in ("Prša", "Skinner", "Kounkel", "Deshpande", "Gaia DR4", "Canli", "APOGEE", "25662858", "embargo", "SIMBAD")) and re.search(r"no earlier triple analysis", s, re.I) is not None)
    ok(f"{d}: the planet candidate is refuted", "CTOI-190885165.01" in s and re.search(r"refuted|not a planet", s) is not None)
    ok(f"{d}: both modes are given", all(cl.q("mc", 3, m) in s and m in s.lower() for m in MODES))
    ok(f"{d}: weak points are given", "random outer phases" in s and re.search(r"(?:eclipse times do not (?:show|detect)|no detection of) the third star by themselves", s, re.I) is not None)
s = squash(docs["notes"].read_text(encoding="utf-8"))
ok("notes: approximations of the model are listed", all(w in s for w in ("conditional", "Gaia enters as a summary only", "fixed at 248.50°", "starts as a circle", "assumed radius sum of 0.78", "Mardling & Aarseth", "Newtonian gravity")))
ok("the script has the settings that the notes name", all(w in src for w in ("OMEGA_OUT = 248.50", "MAX_SEP = 0.78", "RV_ERR = 1.25", "s.dt = pin / 40", "corrector = 11", "/ 8, (alpha", "beta / 0.02", "0.05 < mc < 0.22", "84 < inc < 96")))
ok("notes: the catalogues searched are named", all(w in s for w in ("ExoFOP", "25597508", "25704329", "25668010", "25623996", "25600783", "25662858", "DataCite", "GitHub")))
if LAYOUT != "skydex":
    ok("the README explains the flat layout", "flat layout" in docs["zenodo"].read_text(encoding="utf-8"))
    md = json.loads((HERE / "metadata.json").read_text(encoding="utf-8"))
    mm = md["metadata"]
    ok("Zenodo metadata", mm["creators"] == [{"name": "Prakash, Saurabh", "affiliation": "Independent Researcher"}] and mm["license"] == "cc-by-4.0" and mm["upload_type"] == "dataset" and len(mm["description"]) > 500 and "@" not in json.dumps(mm) and md["package"]["results"]["converged"] is False)
if LAYOUT == "source":
    same = lambda p, q: p.read_bytes() == q.read_bytes()
    ok("summary.md is the Skydex entry", same(HERE / "summary.md", ENTRY))
    ok("notes.md is the notes file of the entry", same(HERE / "notes.md", CODE / f"{PRE}notes.md"))
    ok("the entry carries this verifier", same(HERE / "verify_190885165.py", CODE / "verify_190885165.py"))
    z = {p.name: p for p in (HERE / "zenodo").iterdir()}
    srcs = {p.name: p for p in (*sky, CHAIN, *(HERE / "figs").glob("*.png"), *(HERE / "templates").iterdir(), HERE / "metadata.json")}
    ok("the Zenodo folder holds every file, unchanged", set(z) == set(srcs) | {"README.md"} and all(same(z[n], srcs[n]) for n in srcs), f"{len(z)} files")
    with zipfile.ZipFile(HERE / "zenodo_190885165.zip") as zz:
        ok("the Zenodo archive equals the folder", set(zz.namelist()) == set(z) and all(zz.read(n) == z[n].read_bytes() for n in z))

print(f"\n== Totals, {LAYOUT} layout ==")
for n, lab in (("science", "Results recomputed from the data"), ("files", "Files, rules and the fit script on its own"), ("printed", "Printed values against their tables (copying only)")):
    print(f"{lab}: {sum(results[n])} of {len(results[n])} passed")
bad = sum(not v for r in results.values() for v in r)
print("RESULT:", f"{bad} FAILED" if bad else "all checks passed. The chain itself has not converged; see the notes, section 4")
sys.exit(1 if bad else 0)
