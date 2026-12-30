#!/usr/bin/env python3
"""Check the TIC 415969582 package. Exit code 0 only if every check passes.

Part 1  the numbers printed in the documents against the JSON and CSV files (this shows only that they were copied correctly)
Part 2  the main results recomputed from the data, with code written apart from the package's own where possible
Part 3  the fit script on its own, files, sizes, copies, Skydex rules, private paths, e-mail addresses, wording and secrets
The three parts are counted separately at the end.
Not checked: the photometry, the eclipse timing and the sampling itself, and the literature facts entered by hand.
Passing does not mean that the chains have converged. They miss the limits, and part 2 checks that the package says so.
Works in the source folder, in a Skydex checkout and in the flat Zenodo folder; the whole chain is not in the Skydex copy.
Needs rebound==4.4.10, emcee==3.1.6, numpy, scipy, pandas, PyYAML and Pillow. Does not sample, apart from a short software test. Takes a few minutes."""
import datetime as dt, functools, importlib.util, json, math, pathlib, re, shutil, subprocess, sys, tempfile, zipfile

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding="utf-8")
print = functools.partial(print, flush=True)
import emcee, numpy as np, pandas as pd, yaml
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
ID, PRE = "tic-415969582-triple", "tic415969582_"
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
FIGS = ("clock", "evidence", "chain")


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
D, R, X, M, TT = cl.D, cl.R, cl.X, cl.M, cl.TT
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
GM, AU_KM, C_KMS, RSUN = 2.9591220828559e-4, 149597870.7, 299792.458, 0.00465047
KMS, LIGHT_MIN = AU_KM / 86400, AU_KM / C_KMS / 60
g = cl.gaia
PG, EG, WG, TPG = g.period, g.eccentricity, math.radians(g.arg_periastron), 936.875 + g.t_periastron
T0, P_IN = cl.T0, cl.P_IN


def anomaly(t, p=PG, e=EG, tp=TPG):
    """True anomaly and radius (orbit of size 1); Newton's method, written apart from the package's fixed-point iteration"""
    a = np.mod(2 * np.pi * (np.asarray(t, float) - tp) / p + np.pi, 2 * np.pi) - np.pi
    E = a + e * np.sin(a)
    for _ in range(12):
        E = E - (E - e * np.sin(E) - a) / (1 - e * np.cos(E))
    return 2 * np.arctan2(math.sqrt(1 + e) * np.sin(E / 2), math.sqrt(1 - e) * np.cos(E / 2)), 1 - e * np.cos(E)


def depth_along_sight(t, tp=TPG):
    f, r = anomaly(t, tp=tp)
    return r * np.sin(f + WG)


def wls(A, y, w):
    q, *_ = np.linalg.lstsq(A * w[:, None], y * w, rcond=None)
    return q, float((((y - A @ q) * w) ** 2).sum())


# Eclipse times, formal errors
ev = table("eclipses")
ok("78 different eclipses, 54 deep and 24 shallow, in Sectors 29, 42, 69, 92 and 96", len(ev) == TT.all.n == 78 and ev.halfcycle.is_unique and (ev.secondary == 0).sum() == 54 and sorted(ev.sector.unique()) == [29, 42, 69, 92, 96] == cl.SECTORS)
year = lambda t: 2000 + (t + 5455) / 365.25
ok("the timed eclipses run from 2020 to 2025", (int(year(ev.t_mid_btjd.min())), int(year(ev.t_mid_btjd.max()))) == (2020, 2025))
ok("sectors named in the entry are those of the table of places", {int(x) for x in re.findall(r"\d+", ent["data"]["release"].split(";")[0])} == set(table("localization").sector))


def clock(d, tp=TPG, sign_free=True):
    n, y, w = d.halfcycle.to_numpy() / 2, ((d.t_mid_btjd - T0 - d.halfcycle * P_IN / 2) * 1440).to_numpy(), 1 / (d.t_err_d.to_numpy() * 1440)
    A = [np.ones(len(d)), n] + ([d.secondary.to_numpy()] if d.secondary.nunique() > 1 else [])
    q0, c0 = wls(np.column_stack(A), y, w)
    q1, c1 = wls(np.column_stack([*A, depth_along_sight(d.t_mid_btjd, tp)]), y, w)
    return c0, c1, q1[-1]


for lab, d, want in [("all", ev, TT.all), ("deep only", ev[ev.secondary == 0], TT.primary), ("shallow only", ev[ev.secondary == 1], TT.secondary)] + [(f"without Sector {s}", ev[ev.sector != s], TT.drop[str(s)]) for s in cl.SECTORS]:
    a, b, c = clock(d)
    ok(f"eclipse times, {lab}: χ² without and with Gaia's orbit, amplitude", abs(a - want.chi2_without) < 1e-4 and abs(b - want.chi2_with) < 1e-4 and abs(c - want.amplitude) < 1e-5 and abs(a - b - want.gain) < 1e-4, f"{a:.1f} → {b:.1f}, {c:.2f} min")
full = clock(ev)
near("share of random outer phases that fit as well (own grid)", np.mean([clock(ev, TPG + f * PG)[1] <= full[1] for f in (np.arange(1500) + 0.5) / 1500]), TT.phases_as_good, 0.004)
ok("deep and shallow eclipses agree in amplitude", abs(TT.primary.amplitude - TT.secondary.amplitude) < math.hypot(TT.primary.error, TT.secondary.error), f"difference {abs(TT.primary.amplitude - TT.secondary.amplitude):.2f} ± {math.hypot(TT.primary.error, TT.secondary.error):.2f} min")

# The same with extra scatter and one shared shift per sector. Written out sector by sector instead of with a matrix; grid instead of a search
def noise_fit(d, amplitude, prior, js=np.linspace(0.6, 2.8, 45), hs=np.linspace(0.01, 9, 181)):
    y = ((d.t_mid_btjd - T0 - d.halfcycle * P_IN / 2) * 1440).to_numpy() - amplitude * depth_along_sight(d.t_mid_btjd)
    A = np.column_stack([np.ones(len(d)), d.halfcycle / 2000, d.secondary, y])
    e2, sec = (d.t_err_d.to_numpy() * 1440) ** 2, d.sector.to_numpy()
    groups = [sec == s for s in np.unique(sec)]
    best = -np.inf
    for j in js:
        w = 1 / (e2 + j * j)
        S0 = (A.T * w) @ A
        gs = [(w[k].sum(), (A[k].T * w[k]).sum(1)) for k in groups]
        for h in hs:
            S = S0 - sum(h * h / (1 + h * h * W) * np.outer(u, u) for W, u in gs)
            ld = -np.log(w).sum() + sum(math.log(1 + h * h * W) for W, _ in gs)
            N = S[:3, :3]
            v = -0.5 * (S[3, 3] - S[3, :3] @ np.linalg.solve(N, S[:3, 3]) + ld + np.linalg.slogdet(N)[1])
            best = max(best, v - (0.5 * ((j / 3) ** 2 + (h / 1.5) ** 2) if prior else 0))
    return best


for lab, prior in (("free", False), ("prior", True)):
    w = TT.with_sector_shifts[lab]
    v = {k: noise_fit(ev, a, prior) for k, a in (("listed", w.expected), ("none", 0.0), ("mirror", -w.expected), ("best", w.best_amplitude))}
    ok(f"shared shifts per sector, {lab}: loss without a link and with the mirrored node", abs(v["best"] - v["none"] - w.loss_no_link) < 0.02 and abs(v["listed"] - v["mirror"] - w.mirror_against_expected) < 0.02, f"{v['best'] - v['none']:.2f} and {v['listed'] - v['mirror']:.2f}")
for s in cl.SECTORS:
    d, w = ev[ev.sector != s], TT.drop_with_sector_shifts[str(s)]
    a = w.mirror_against_expected
    near(f"shared shifts, without Sector {s}: loss with the mirrored node", noise_fit(d, TT.with_sector_shifts.prior.expected, True) - noise_fit(d, -TT.with_sector_shifts.prior.expected, True), a, 0.03)
ok("the mirrored node loses whichever sector is left out; the link is much weaker without Sector 69", min(cl.drops_mirror) > 5 and TT.drop_with_sector_shifts["69"].no_link_against_expected < 2)
pf = table("amplitude_profile")
for lab in ("free", "prior"):
    y = pf[f"ln_likelihood_{lab}"].to_numpy()
    w = np.exp(y - y.max())
    c = (np.cumsum(w) - w / 2) / w.sum()
    ok(f"amplitude with shared shifts, {lab}: range and share of negative values from the profile", all(abs(np.interp(p, c, pf.amplitude_min) - TT.with_sector_shifts[lab].amplitude[k]) < 0.01 for p, k in ((0.16, "lo68"), (0.5, "median"), (0.84, "hi68"))) and abs(w[pf.amplitude_min < 0].sum() / w.sum() - TT.with_sector_shifts[lab].share_negative) < 1e-4)

# Gaia transits
tr = table("gaia_transits")
a = np.radians(tr.psi_deg.to_numpy())
yr = (tr.btjd.to_numpy() - 936.875) / 365.25
base = np.column_stack([np.sin(a), np.cos(a), yr * np.sin(a), yr * np.cos(a), tr.pf])
nu, rad = anomaly(tr.btjd)
z, one = tr.y.to_numpy(), np.ones(len(tr))
rms = lambda A: (lambda q: float(np.std(z - A @ q)))(wls(A, z, one)[0])
near("Gaia: number of transits", len(tr), cl.A.n, 0)
near("Gaia: scatter without an orbit (mas)", rms(base), cl.A.rms_without, 1e-6)
F4 = np.column_stack([base, *(u * w for u in (rad * np.cos(nu), rad * np.sin(nu)) for w in (np.cos(a), np.sin(a)))])
near("Gaia: scatter with the orbit (mas)", rms(F4), cl.A.rms_with, 1e-6)
near("Gaia: orbit of the light centre against Gaia DR4 (mas)", np.linalg.svd(wls(F4, z, one)[0][5:].reshape(2, 2), compute_uv=False)[0], g.semi_major_axis, 3 * g.semi_major_axis_error)


def third(pair, size):
    lo, hi = 1e-3, 3.0
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if (GM * (pair + m) * (PG / 2 / math.pi) ** 2) ** (1 / 3) * m / (pair + m) < size else (lo, m)
    return lo


T3 = R.third_star_without_fit
ok("mass of star C if dark, for pairs of 0.8, 1.0 and 1.2 solar masses", all(abs(third(p, g.semi_major_axis / g.parallax) - T3[f"mass_if_dark_pair_{n}"]) < 1e-5 for p, n in ((0.8, "0p8"), (1.0, "1p0"), (1.2, "1p2"))))
near("light delay if star C is dark (min)", g.semi_major_axis / g.parallax * math.sin(math.radians(g.inclination)) * LIGHT_MIN, T3.delay_if_dark_min, 1e-4)

# Gaia velocities: phase on a grid, not from sine and cosine terms
rv = table("rvs_check")
t, y = rv.obs_time_rv.to_numpy() + 2455197.5 - 2457000, rv.radial_velocity.to_numpy()
w = 1 / np.sqrt(rv.radial_velocity_error.to_numpy() ** 2 + 9)
ok("20 valid Gaia velocities from 2014 to 2019", len(rv) == cl.V.all.n == 20 and int(year(t.min())) == 2014 and int(year(t.max())) == 2019)
for lab, k in (("all", y > -1e9), ("without_outlier", y < y.max())):
    best = min((wls(np.column_stack([np.ones(k.sum()), -np.sin(2 * np.pi * (t[k] - T0) / P_IN - math.radians(o))]), y[k], w[k])[::-1] + (o,) for o in np.arange(-90, 90, 0.25)), key=lambda x: x[0])
    v = cl.V[lab]
    ok(f"Gaia velocities, {lab.replace('_', ' ')}: χ², amplitude and phase against the eclipses", abs(best[0] - v.full.chi2) < 0.1 and abs(abs(best[1][1]) - v.full.K) < 0.1 and best[1][1] > 0 and abs(best[2] - v.full.phase_offset_deg) < 0.3, f"χ² {best[0]:.0f}, {best[1][1]:.0f} km/s, {best[2]:.1f}°")
    half = min(wls(np.column_stack([np.ones(k.sum()), np.sin(4 * np.pi * (t[k] - T0) / P_IN - o)]), y[k], w[k])[1] for o in np.radians(np.arange(0, 180, 0.25)))
    ok(f"Gaia velocities, {lab.replace('_', ' ')}: half the period fits worse", abs(half - v.half.chi2) < 0.1 and half > 1.5 * v.full.chi2, f"{half:.0f} against {v.full.chi2:.0f}")

# Place of the lost light
lo_ = table("localization")
dist = np.hypot(lo_.east_arcsec, lo_.north_arcsec)
nd = np.hypot(lo_.east_arcsec - lo_.neighbour_east, lo_.north_arcsec - lo_.neighbour_north)
ok("lost light: both eclipses in six sectors, deep ones within 3.2 arcsec, always nearer to the star than to the neighbour", len(lo_) == 12 and dist[lo_.secondary == 0].max() < 3.2 and (nd > 2.5 * dist).all() and (lo_.neighbour_misfit_ratio > 3).all() and np.abs(nd - lo_.neighbour_distance).max() < 1e-3, f"up to {dist[lo_.secondary == 0].max():.1f} and {dist.max():.1f} arcsec; neighbour at least {nd.min():.1f}")

# Convergence
mo, ac = table("chain_moments"), table("chain_autocorrelation")
names = [c[5:] for c in mo.columns if c.startswith("mean_")]
fitted = names[:18]
worst_r = worst_t = 0
for k in (0, 1):
    d = mo[mo["mode"] == k]
    for n in names:
        rh = math.sqrt((d.steps.iloc[0] - 1) / d.steps.iloc[0] + d[f"mean_{n}"].var(ddof=1) / d[f"var_{n}"].mean())
        f = 2 * np.cumsum(ac[f"mode{k}_{n}"].to_numpy()) - 1
        f = f[np.argmax(np.arange(len(f)) >= 5 * f)] * D.thin
        worst_r, worst_t = max(worst_r, abs(rh - M[k].split_rhat[n])), max(worst_t, abs(f / M[k].tau_steps[n] - 1))
near("split R-hat from the means and variances of the walkers, largest difference", worst_r, 0, 2e-4)
near("autocorrelation times from the autocorrelation functions, largest relative difference", worst_t, 0, 1e-3)
for k in (0, 1):
    ok(f"mode {k}: limits missed, and recorded as such", cl.max_r[k] > 1.05 and cl.length[k] < 50 and M[k].converged is False and D.converged is False, f"R-hat {min(cl.phys[k]):.3f} to {max(cl.phys[k]):.3f}, tilt {cl.tilt_r[k][0]:.3f}, length {cl.length[k]:.1f} τ")
ok("run: 64 walkers, 6,000 steps per mode, 4,000 kept", (D.walkers, D.steps_per_node, D.thin, cl.KEPT) == (64, 6000, 5, 4000))
dr = {k: table(f"draws_mode{k}") for k in (0, 1)}
ok("the draws belong to the right mode", all(dr[0].Omega_out.between(120, 210)) and all(dr[1].Omega_out.between(300, 390)) and all(len(d) == 1600 for d in dr.values()))
if CHAIN:
    with np.load(CHAIN) as c:
        ch, L, cn = c["chain"], c["logp"], [str(n) for n in c["names"]]
    ok("chain: 2 modes, 1,200 saved steps, 64 walkers, 20 columns", ch.shape == (2, 1200, 64, 20) and cn == names)
    for k in (0, 1):
        x = ch[k, 400:]
        y_ = np.concatenate([x[:400], x[400:]], axis=1)
        rh = np.sqrt(399 / 400 + y_.mean(0).var(0, ddof=1) / y_.var(0, ddof=1).mean(0))
        tau = emcee.autocorr.integrated_time(x, tol=0) * 5
        ok(f"chain, mode {k}: R-hat and τ of all columns", np.allclose(rh, [M[k].split_rhat[n] for n in names], atol=1e-9) and np.allclose(tau, [M[k].tau_steps[n] for n in names], rtol=1e-9), f"R-hat up to {rh.max():.3f}, τ up to {tau.max():.0f}")
        ok(f"chain, mode {k}: medians and ranges of all columns", all(np.allclose(np.percentile(x, float(q_), axis=(0, 1)), [M[k].quantiles[q_][n] for n in names], rtol=1e-12) for q_ in cl.QK.values()))
        near(f"chain, mode {k}: best ln(posterior) of the kept steps", L[k, 400:].max(), M[k].MAP_logp, 1e-9)
for k in (0, 1):
    q_ = np.percentile(dr[k][names], [16, 50, 84], axis=0)
    w_ = np.array([[M[k].quantiles[p][n] for n in names] for p in ("16", "50", "84")])
    dev = pd.Series(np.abs(q_ - w_).max(0) / ((w_[2] - w_[0]) / 2), names)
    ok(f"mode {k}: medians and 68% ranges from the {len(dr[k])} packaged draws", dev.max() < 0.2, f"largest difference {dev.max():.3f} of the half range ({dev.idxmax()})")

# The packaged fit script against the stored chain
ck = module("checks", CODE / f"{PRE}package_checks.py")
F = ck.fit
best = {k: np.array([M[k].MAP[n] for n in fitted]) for k in (0, 1)}
for k in (0, 1):
    i = np.linspace(0, len(dr[k]) - 1, 60).astype(int)
    diff = max(abs(F.posterior(p) - v) for p, v in zip(dr[k][fitted].to_numpy()[i], dr[k].ln_posterior.to_numpy()[i]))
    near(f"mode {k}: the packaged script returns the stored ln(posterior) of 60 draws, largest difference", diff, 0, 0.01)  # the draws are stored with eleven digits
    if CHAIN:
        near(f"mode {k}: the same for 30 points of the whole chain in full precision", max(abs(F.posterior(ch[k, i_, j_, :18]) - L[k, i_, j_]) for i_, j_ in zip(np.linspace(400, 1199, 30).astype(int), np.arange(30) * 2)), 0, 1e-5)
    near(f"mode {k}: ln(posterior) at the best point", F.posterior(best[k]), M[k].MAP_logp, 1e-8)
near("difference of the best points, listed node minus mirrored node", M[0].MAP_logp - M[1].MAP_logp, R.modes.gain_best, 1e-6)
near("difference of the medians", dr[0].ln_posterior.median() - dr[1].ln_posterior.median(), R.modes.gain_median, 1e-6)
flip = lambda n: (cl.par(n, 1)["median"] - cl.par(n, 0)["median"]) % 360
ok("mode 1 is the mirror of mode 0: node and periastron turned by 180°", abs(flip("Omega_out") - 180) < 0.5 and abs(flip("omega_out") - 180) < 1, f"{flip('Omega_out'):.1f}° and {flip('omega_out'):.1f}°")
ok("mode 0 has the node that Gaia lists, star C opposite to the light centre", abs(cl.par("Omega_out")["median"] - g.pos_ascending_node) < 1 and abs(cl.par("omega_out")["median"] + 180 - g.arg_periastron) < 1)
# The light delay of the two best points as single Kepler orbits must have opposite signs and explain the sector means
for k, sign in ((0, 1), (1, -1)):
    p = dict(zip(fitted, best[k]))
    f, r = anomaly(ev.t_mid_btjd, p["P_out"], p["ecc"], p["T_peri"])
    z_ = -r * np.sin(f + math.radians(p["omega_out"]))
    ok(f"mode {k}: the delay of the pair runs {'with' if sign > 0 else 'against'} Gaia's listed orbit", sign * np.corrcoef(z_, depth_along_sight(ev.t_mid_btjd))[0, 1] > 0.99)

# Derived quantities, formulas written out here
for k, d in dr.items():
    Mt = d.M_A + d.M_B + d.M_C
    ao, ai = np.cbrt(GM * Mt * (d.P_out / 2 / np.pi) ** 2), np.cbrt(GM * (d.M_A + d.M_B) * (d.P_in / 2 / np.pi) ** 2)
    io, ii, no = np.radians(d.i_out), np.radians(d.i_in), np.radians(d.dnode)
    own = dict(m_total=Mt, q_ba=d.M_B / d.M_A, a_out_au=ao, a_in_rsun=ai / RSUN, delay_min=ao * d.M_C / Mt * np.sin(io) * LIGHT_MIN, K_pair_kms=2 * np.pi * ao * d.M_C / Mt * np.sin(io) / d.P_out / np.sqrt(1 - d.ecc**2) * KMS,
               K_A_kms=2 * np.pi * ai * d.M_B / (d.M_A + d.M_B) * np.sin(ii) / d.P_in * KMS, over_stability_limit=ao / ai * (1 - d.ecc) / 2.8 / ((Mt / (d.M_A + d.M_B)) * (1 + d.ecc) / np.sqrt(1 - d.ecc)) ** 0.4,
               kozai_time_yr=Mt / d.M_C * d.P_out**2 / d.P_in / 2 / np.pi * (1 - d.ecc**2) ** 1.5 / 365.25)  # fmt: skip
    dev = {n: max(abs(u - R["derived"][f"mode{k}"][n][q_]) for u, q_ in zip(np.percentile(v, [16, 50, 84]), ("lo68", "median", "hi68"))) / abs(np.median(v)) for n, v in own.items()}
    ok(f"mode {k}: {len(own)} derived quantities", max(dev.values()) < 1e-5, f"largest relative difference {max(dev.values()):.1e}")
    tilt = np.degrees(np.arccos(np.clip(np.cos(io) * np.cos(ii) + np.sin(io) * np.sin(ii) * np.cos(no), -1, 1)))
    near(f"mode {k}: tilt and star C's light in the draws, largest difference", max(np.abs(tilt - d.mutual_deg).max(), 100 * np.abs(d.M_C / Mt - d.alpha_AU / ao - d.beta_G).max()), 0, 1e-3)
ok("masses of stars A and B return their priors", abs(cl.par("M_A")["median"] - 0.58) < 0.02 and R.width_over_prior.M_A > 0.85, f"width {100 * R.width_over_prior.M_A:.0f}% of the prior")

# Stability
st = table("stability")
wh, ia = st[st.integrator == "WHFast"].set_index("draw"), st[st.integrator == "IAS15"].set_index("draw")
S = R.stability
ok("stability: 100 draws of mode 0, every one bound for 5,000 years", len(wh) == S.draws == S.bound == 100 and st.years.min() > 4990 and S.years == 5000 and wh.a_out_spread.max() < 0.1 and wh.a_in_spread.max() < 0.1 and wh.max_e_out.max() < 0.6, f"outer size varies by at most {100 * wh.a_out_spread.max():.2f}%")
ok("stability: summary equals the table", abs(wh.max_e_in.max() - S.e_in_max) < 1e-5 and (wh.max_e_in > 0.1).sum() == S.e_in_above_0p1 and (wh.smallest_gap_rsun < wh.radii_rsun).sum() == S.touching and abs(wh.energy_error.max() / S.energy_error_max - 1) < 1e-4 and wh.tilt_deg.between(39.2, 140.8).sum() == S.tilted)
ok("stability: the inner orbit becomes eccentric only where the orbits are strongly tilted", wh[wh.max_e_in > 0.1].tilt_deg.between(35, 145).all(), f"tilts {wh[wh.max_e_in > 0.1].tilt_deg.min():.0f} to {wh[wh.max_e_in > 0.1].tilt_deg.max():.0f}°")
near("stability: IAS15 repeats, largest difference in the largest inner eccentricity", np.abs(ia.max_e_in - wh.max_e_in.reindex(ia.index)).max(), S.ias15_largest_e_difference, 1e-5)
s_, _ = F.system(dr[0][fitted].to_numpy()[700], accurate=True)
a0, x = s_.particles[2].orbit(primary=s_.com(0, 2)).a, []
for y_ in np.linspace(1, 60, 60) * 365.25:
    s_.integrate(y_)
    o = s_.particles[2].orbit(primary=s_.com(0, 2))
    x.append((abs(o.a / a0 - 1), o.e))
x = np.max(x, axis=0)
ok("stability: one more draw for 60 years with IAS15", x[0] < 0.01 and x[1] < 0.4, f"outer size within {100 * x[0]:.2f}%")
p = {n: cl.par(n)["median"] for n in ("M_A", "M_B", "P_in")}
ai = (GM * (p["M_A"] + p["M_B"]) * (p["P_in"] / 2 / math.pi) ** 2) ** (1 / 3)
near("time for relativity to turn the inner orbit by one radian (years)", p["P_in"] / (6 * math.pi * GM * (p["M_A"] + p["M_B"]) / ai / 173.144633**2) / 365.25, R.precession.relativity_yr, 0.5)
ok("tides and relativity turn the inner orbit faster than the cycles need", R.precession.tides_yr < 0.2 * R["derived"].mode0.kozai_time_yr.median, f"{R.precession.tides_yr:.0f} against {R['derived'].mode0.kozai_time_yr.median:.0f} years per radian")

# Forecast
fe, fd = cl.ecl, cl.day
j, h = cl.par("jitter_min")["median"], cl.par("sector_min")["median"]
near("noise used for the straight line", abs(cl.LINE.jitter - j) + abs(cl.LINE.shared - h), 0, 0.15)
A_ = np.column_stack([np.ones(len(ev)), ev.halfcycle / 2, ev.secondary])
V_ = np.diag((ev.t_err_d * 1440) ** 2 + cl.LINE.jitter**2) + cl.LINE.shared**2 * (ev.sector.to_numpy()[:, None] == ev.sector.to_numpy()[None])
Vi = np.linalg.inv(V_)
q = np.linalg.solve(A_.T @ Vi @ A_, A_.T @ Vi @ ((ev.t_mid_btjd - T0 - ev.halfcycle * P_IN / 2) * 1440).to_numpy())
near("period of the straight line through the TESS times (d)", P_IN + q[1] / 1440, cl.LINE.period_d, 1e-9)
near("reference time of that line (BTJD)", T0 + q[0] / 1440, cl.LINE.t0_btjd, 1e-7)
line = cl.LINE.t0_btjd + fe.half_cycle * cl.LINE.period_d / 2 + (fe.half_cycle % 2) * cl.LINE.secondary_shift_min / 1440 + 2457000
near("straight line of the forecast, largest difference (d)", np.abs(line - fe.line_bjd_tdb).max(), 0, 2e-6)
near("offsets of the forecast, largest difference (min)", np.abs((fe.bjd_tdb - fe.line_bjd_tdb) * 1440 - fe.offset_mode0_median_min).max(), 0, 3e-3)
zero = dt.datetime(2000, 1, 1, 12)
gp = [abs((zero + dt.timedelta(days=b - 2451545.0, seconds=-69.184) - dt.datetime.fromisoformat(u)).total_seconds()) for b, u in zip(fe.bjd_tdb, fe.utc_barycentric)]
ok("UTC labels of the forecast", max(gp) < 1.2, f"largest difference {max(gp):.2f} s")
ok("the forecast covers 2027 and 2028", fd.date_utc.iloc[0] == "2027-01-01" and fd.date_utc.iloc[-1] == "2029-01-01" and len(fd) == 732 and fe.utc_barycentric.iloc[0] < "2027-01-02" and fe.utc_barycentric.iloc[-1] > "2028-12-30" and (np.diff(fe.half_cycle) == 1).all(), f"{len(fe)} eclipses, {len(fd)} days")
day = fd.bjd.to_numpy()[::6] - 2457000
for k, d in dr.items():  # one Kepler orbit per draw in place of the three-body integration
    v_, z_ = [], []
    for p in d.itertuples():
        Mt = p.M_A + p.M_B + p.M_C
        ab = (GM * Mt * (p.P_out / 2 / math.pi) ** 2) ** (1 / 3) * p.M_C / Mt * math.sin(math.radians(p.i_out))
        f, r = anomaly(day, p.P_out, p.ecc, p.T_peri)
        w = math.radians(p.omega_out) + math.pi
        v_.append(2 * math.pi * ab / p.P_out / math.sqrt(1 - p.ecc**2) * KMS * (np.cos(f + w) + p.ecc * math.cos(w)))
        z_.append(ab * r * np.sin(f + w) * LIGHT_MIN)
    for lab, y_, col, tol in (("velocity", v_, "v_pair_mode{}_{}_kms", 0.25), ("light delay", z_, "delay_mode{}_{}_min", 0.25)):
        got = np.percentile(y_, [16, 50, 84], axis=0)
        want = fd[[col.format(k, n) for n in ("lo68", "median", "hi68")]].to_numpy()[::6].T
        near(f"mode {k}, forecast of the {lab}: Kepler orbits of all draws, largest difference", np.abs(got - want).max(), 0, tol)
other = {}
hc = fe.half_cycle.to_numpy()[::20]
for k in (0, 1):  # eclipse times from other draws than those behind the table
    o = []
    for p in dr[k][fitted].to_numpy()[5::16]:
        keep = F.cycles, F.obs
        F.cycles, F.obs = hc, hc * 0.0
        o.append((F.orbit(p)[1] + (hc % 2) * p[14] / 1440 + 2457000 - line.to_numpy()[::20]) * 1440)
        F.cycles, F.obs = keep
    c_ = fe[[f"offset_mode{k}_{n}_min" for n in ("lo68", "median", "hi68")]].to_numpy()[::20].T
    half_ = (c_[2] - c_[0]) / 2
    ok(f"mode {k}, eclipse forecast from {len(o)} other draws", (np.abs(np.median(o, 0) - c_[1]) / half_).max() < 0.5 and np.abs((np.percentile(o, 84, axis=0) - np.percentile(o, 16, axis=0)) / 2 / half_ - 1).max() < 0.35, f"medians within {np.abs(np.median(o, 0) - c_[1]).max():.2f} min")
for name in cl.EX:
    e = cl.EX[name]
    k, lab, kind = name.split("_")
    c_ = fd[f"{'v_pair' if lab == 'velocity' else 'delay'}_{k}_median_{'kms' if lab == 'velocity' else 'min'}"]
    i = c_.idxmax() if kind == "highest" else c_.idxmin()
    ok(f"date and size of the {kind} {lab}, {k}", abs(fd.bjd[i] - e.bjd.median) < 25 and abs(c_[i] - e.value.median) < 0.25, f"{fd.date_utc[i]} and {e.date}, {c_[i]:.1f} and {e.value.median:.1f}")
near("next periastron (BJD)", np.median(dr[0].T_peri + 4 * dr[0].P_out) + 2457000, cl.FC.periastron.median, 0.01)
ok("the two modes predict opposite drifts of the pair", np.corrcoef(fd.v_pair_mode0_median_kms, fd.v_pair_mode1_median_kms)[0, 1] < -0.95)

# ---------------------------------------------------------------- Part 3: files
part = "files"
print("\n== 3. Files and rules ==")
near("entry position against context file: RA", ent["coords"]["ra_deg"], X.star.ra_deg, 1e-7)
near("entry position against Gaia DR4: Dec", ent["coords"]["dec_deg"], g.dec, 1e-7)
# The fit script alone in an empty folder, in a fresh isolated interpreter with the real packages
FITPY, TABLES = f"{PRE}run.py", ("eclipses.csv", "gaia_transits.csv")
LOAD = """import sys, importlib.util, rebound, emcee, numpy
sp = importlib.util.spec_from_file_location('fit', sys.argv[1])
m = importlib.util.module_from_spec(sp); sys.modules['fit'] = m; sp.loader.exec_module(m)
m.setup(sys.argv[2])
p = numpy.array([float(x) for x in sys.argv[3:]])
print(rebound.__version__, emcee.__version__, len(m.obs), len(m.tg), round(float(m.posterior(p)), 5))
"""


def alone(*args, cwd):
    p = subprocess.run([sys.executable, *map(str, args)], cwd=cwd, capture_output=True, text=True, encoding="utf-8", timeout=1800)
    return p.returncode, p.stdout.strip(), p.stderr.strip()[-300:]


with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    want = f"4.4.10 3.1.6 {len(ev)} {len(tr)} {round(M[0].MAP_logp, 5)}"
    for lab, sub, pre in (("packaged file names", "a", PRE), ("plain file names", "b", "")):
        (tmp / sub).mkdir()
        shutil.copyfile(CODE / FITPY, tmp / sub / FITPY)
        for f in TABLES:
            shutil.copyfile(CODE / f"{PRE}{f}", tmp / sub / f"{pre}{f}")
        rc, so, se = alone("-I", "-B", "-c", LOAD, tmp / sub / FITPY, tmp / sub, *(repr(float(x)) for x in best[0]), cwd=tmp / sub)
        ok(f"the fit script alone: import of the real packages, data and one likelihood, {lab}", rc == 0 and so == want, so or se)
    rc, so, se = alone("-I", "-B", tmp / "a" / FITPY, "--help", cwd=tmp / "a")
    ok("the fit script alone: --help", rc == 0 and all(w in so for w in ("--smoke", "--inputs", "--outputs", "--steps", "--walkers", "--workers", "--thin")), se or f"{len(so)} characters")
    rc, so, se = alone("-I", "-B", tmp / "b" / FITPY, "--smoke", "--steps", "6", "--walkers", "36", "--workers", "4", "--outputs", tmp / "out", cwd=tmp / "b")
    done = tmp / "out/diagnostics.json"
    ok("the fit script alone: --smoke runs both modes to the end", rc == 0 and "acceptance" in so and done.exists() and set(json.loads(done.read_text())["modes"]) == {"0", "1"}, [x for x in so.splitlines() if "acceptance" in x][-1] if "acceptance" in so else se)
src = (CODE / FITPY).read_text(encoding="utf-8")
used = {m[1] for m in re.finditer(r"^\s*from ([A-Za-z_]\w*)[\w.]* import", src, re.M)} | {x.strip().split(" ")[0].split(".")[0] for m in re.finditer(r"^\s*(?:try:)?import (.+)$", src, re.M) for x in m[1].split(",")}
ok("the fit script needs only public packages", used <= set(sys.stdlib_module_names) | {"numpy", "pandas", "rebound", "emcee", "matplotlib"} and {"numpy", "rebound", "emcee"} <= used and "except ImportError" in src, ", ".join(sorted(used - set(sys.stdlib_module_names))) + " (matplotlib optional)")
CMDS = (f"python3 {FITPY} --smoke", f"python3 {FITPY} --steps 6000 --walkers 64 --thin 5 --workers 8 --outputs fit_output", "pip install rebound==4.4.10 emcee==3.1.6 h5py==3.12.1 numpy scipy pandas")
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
MAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}\b", re.I)
STALE = re.compile("|".join(("stag" + "ed", "stag" + "ing", r"\bdra" + r"ft\b", "not yet inde" + "pendently", "waiting for " + "independent", "not " + "published", "for the " + "reviewers", "to be " + "reviewed", r"\bT" + r"ODO\b", r"\bT" + r"BD\b")), re.I)  # fmt: skip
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
for lab, pat in (("no e-mail address in any file", MAIL), ("no unfinished wording in any file", STALE), ("no private paths or secrets in any file", PRIVATE)):
    hit = [f"{n}: {m[0]}" for n, s in read.items() for m in [pat.search(s)] if m]
    ok(lab, not hit, "; ".join(hit) or f"{len(read)} texts")
ok("no e-mail address inside images, chain and archives", not [n for n, b in rest.items() if re.search(rb"(?<![A-Za-z0-9])[A-Za-z0-9._%+-]{3,}@[A-Za-z0-9-]{3,}(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,6}(?![A-Za-z0-9])", b)], f"{len(rest)} files")
squash = lambda s: re.sub(r"\s+", " ", s).replace("**", "").replace("<b>", "").replace("</b>", "")
for d, path in docs.items():
    s = squash(path.read_text(encoding="utf-8"))
    ok(f"{d}: missed convergence limits are stated with the R-hat values of the parameters and of the tilt, both modes", re.search(r"chains miss our (?:convergence )?limits", s) is not None and re.search(r"converged`?\"?: false", s) is not None and all(f"{v:.2f}" in s for k in (0, 1) for v in (max(cl.phys[k]), cl.tilt_r[k][0])))
    ok(f"{d}: earlier work and gaps of the search are named", all(w in s for w in ("Snowstar38", "R8116", "Kostov", "VSX", "Gaia DR4", "25662858", "embargo", "SIMBAD")) and re.search(r"no earlier timing link|We found no earlier|nobody did this before", s) is not None)
    ok(f"{d}: both modes are given", all(cl.q(n, dg, k) in s for n, dg in (("M_C", 3), ("Omega_out", 1), ("omega_out", 1)) for k in (0, 1)) and all(cl.m(f"{M[k].MAP_logp:.2f}") in s for k in (0, 1)))
    ok(f"{d}: weak points are given", "random outer phases" in s and re.search(r"formal errors", s, re.I) is not None and re.search(r"prior", s) is not None and re.search(r"tilt between the orbits is not measured|Not measured: the tilt", s) is not None)
s = squash(docs["notes"].read_text(encoding="utf-8"))
ok("notes: approximations of the model are listed", all(w in s for w in ("starts as a circle", "No tides, no relativity", "fourth power of mass", "one shared random shift per sector", "not a computed evidence ratio")))
ok("the script has the settings that the notes name", all(w in src for w in ("corrector=11", "s.dt=pin/16", "/.045", "+b+.06", "(h/1.5)**2", "(a-.58)/.075", "(b/a-.78)/.18", "(c-.26)/.15", "(K-65.81)/23")))
ok("notes: the catalogues searched are named", all(w in s for w in ("ExoFOP", "25597508", "25704329", "25668010", "25623996", "25600783", "25662858", "DataCite", "GitHub", "OpenAlex", "arXiv", "ASASSN-V J224904.36-182705.8")))
if LAYOUT != "skydex":
    ok("the README explains the flat layout", "flat layout" in docs["zenodo"].read_text(encoding="utf-8"))
    md = json.loads((HERE / "metadata.json").read_text(encoding="utf-8"))
    mm, pr = md["metadata"], md["package"]["results"]
    ok("Zenodo metadata", mm["creators"] == [{"name": "Prakash, Saurabh", "affiliation": "Independent Researcher"}] and mm["license"] == "cc-by-4.0" and mm["upload_type"] == "dataset" and len(mm["description"]) > 500 and "@" not in json.dumps(mm))
    ok("Zenodo metadata: machine-readable results", pr["converged"] is False and abs(pr["delta_ln_posterior"] - R.modes.gain_best) < 1e-3 and abs(pr["split_rhat_dnode"]["mode0"] - M[0].split_rhat.dnode) < 1e-4 and set(pr["mode0"]) == set(pr["mode1"]))
if LAYOUT == "source":
    same = lambda p, q: p.read_bytes() == q.read_bytes()
    ok("summary.md is the Skydex entry", same(HERE / "summary.md", ENTRY))
    ok("notes.md is the notes file of the entry", same(HERE / "notes.md", CODE / f"{PRE}notes.md"))
    ok("the entry carries this verifier", same(HERE / "verify_415969582.py", CODE / "verify_415969582.py"))
    z = {p.name: p for p in (HERE / "zenodo").iterdir()}
    srcs = {p.name: p for p in (*sky, CHAIN, *(HERE / "figs").glob("*.png"), *(HERE / "templates").iterdir(), HERE / "metadata.json")}
    ok("the Zenodo folder holds every file, unchanged", set(z) == set(srcs) | {"README.md"} and all(same(z[n], srcs[n]) for n in srcs), f"{len(z)} files")
    with zipfile.ZipFile(HERE / "zenodo_415969582.zip") as zz:
        ok("the Zenodo archive equals the folder", set(zz.namelist()) == set(z) and all(zz.read(n) == z[n].read_bytes() for n in z))

print(f"\n== Totals, {LAYOUT} layout ==")
for n, lab in (("science", "Results recomputed from the data"), ("files", "Files, rules and the fit script on its own"), ("printed", "Printed values against their tables (copying only)")):
    print(f"{lab}: {sum(results[n])} of {len(results[n])} passed")
bad = sum(not v for r in results.values() for v in r)
print("RESULT:", f"{bad} FAILED" if bad else "all checks passed. The chains themselves miss the convergence limits; see the notes, section 4")
sys.exit(1 if bad else 0)
