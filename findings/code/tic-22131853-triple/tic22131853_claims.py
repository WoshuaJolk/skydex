"""Links the numbers in the documents to their sources.

The documents are written from templates (tic22131853_template_*.txt). A slot such as {{com.ecc_out.median|.3f}} names a value in
the JSON and CSV files of this folder and the way it is printed. The verifier walks through the finished document, reads
what is printed at each slot, and compares it with the source. Numbers outside slots must be listed in STATIC, with a reason."""
import json, math, pathlib, re
import numpy as np, pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
PRE = "tic22131853_"
BRANCHES = ("prograde_low", "prograde_high", "retrograde_low", "retrograde_high")
TEMPLATE_DIRS = [HERE]  # in the source folder, the Zenodo texts have a folder of their own


class Dot(dict):
    """A dictionary that also answers to a.b.c"""

    def __getattr__(self, k):
        try:
            v = self[k]
        except KeyError as e:
            raise AttributeError(k) from e
        return Dot(v) if isinstance(v, dict) else v


def js(n):
    return Dot(json.loads((HERE / f"{PRE}{n}.json").read_text(encoding="utf-8")))


P, D, S, F, K, C, X = (js(n) for n in ("posterior_summary", "diagnostics", "stability", "forecasts", "package_checks", "config", "context"))
com, best, W, out0 = P.combined, P.best_fit, P.branch_weights, C.outer
ecl = pd.read_csv(HERE / f"{PRE}eclipses.csv")
rv = pd.read_csv(HERE / f"{PRE}gaia_epoch_rv.csv")
nss = pd.read_csv(HERE / f"{PRE}gaia_nss_two_body_orbit.csv").set_index("solution_type")
opp = js("opposite_node")
runs = pd.DataFrame(S["integrations"])
nbody = pd.DataFrame(S["closed_form_model_against_nbody"])
twin = {b: Dot(K["node_twin"]["refitted"][b]) for b in BRANCHES}
fit_source = (HERE / f"{PRE}fit_triple.py").read_text(encoding="utf-8")
_two = re.search(r"SECTOR_DEPTH_ERROR, PIPELINE_DEPTH_ERROR = ([\d.]+), ([\d.]+)", fit_source)
FIT = Dot(SECTOR_DEPTH_ERROR=float(_two[1]), PIPELINE_DEPTH_ERROR=float(_two[2]),
          **{k: float(re.search(rf"^{k} = ([\d.]+)", fit_source, re.M)[1]) for k in ("KS_MODEL_ERROR", "RADIUS_SCATTER")})
key = pd.read_csv(HERE / f"{PRE}posterior_key_values.csv")
n_transits = pd.read_csv(HERE / f"{PRE}gaia_epoch_astrometry.csv").transit_id.nunique()
alias = [Dot(a) for a in K["times_alone"]["aliases"]]
SECTORS = sorted(ecl.sector.unique())
YEAR = {s: int(2000 + (t + 5455) / 365.25) for s, t in ecl.groupby("sector").t_mid_btjd.mean().items()}
EXPOSURE = {26: "30 min", 40: "10 min", 52: "10 min", 53: "10 min", 79: "200 s", 80: "200 s"}
near_by = pd.read_csv(HERE / f"{PRE}neighbours.csv")
held, drops, sky = K.gaia_orbit_held, K["gaia_orbit_held"]["without_sector"], K["third_star_on_sky"]["dates"]
low = Dot(zip(("lo", "mid", "hi"), K["third_mass"]["low"]))
high = Dot(zip(("lo", "mid", "hi"), K["third_mass"]["high"]))
hi_runs, lo_runs = runs[runs.branch.str.endswith("high")], runs[runs.branch.str.endswith("low")]


def group(q, d):
    """Median with its 68% range, for one of the two mass groups"""
    a, b = f"{q.hi - q.mid:.{d}f}", f"{q.mid - q.lo:.{d}f}"
    return f"{q.mid:.{d}f}" + (f" ± {a}" if a == b else f" (+{a}/−{b})")


def day(btjd):
    return str(np.datetime64("2000-01-01T12:00") + np.timedelta64(round((btjd + 5455.0) * 1440), "m"))[:10]


def m(s):
    return s.replace("-", "−")


def pm(name, d, b="combined", scale=1.0):
    """Median with its 68% range."""
    v = P[b][name]
    a, u, l = (f"{v[k] * scale:.{d}f}" for k in ("median", "plus", "minus"))
    return m(a) + (f" ± {u}" if u == l else f" (+{u}/−{l})")


def ev(b):
    return f"{P['ln_evidence'][b]['value']:.3f} ± {P['ln_evidence'][b]['half_difference']:.3f}"


FT = K["forecast_by_tilt"]
swing = {n: Dot(v) for n, v in FT["swing_min"].items()}
_log = (HERE / f"{PRE}run_log.txt").read_text(encoding="utf-8")
max_steps, workers = int(re.search(r"of at most (\d+) stored steps", _log)[1]), int(re.search(r"(\d+) workers", _log)[1])
n_extra = 4  # five free orbit parameters (period, eccentricity, phase, two amplitudes) against one amplitude
run_minutes = float(re.search(r"Finished in ([\d.]+) min", _log)[1])
run_command = f"python3 {PRE}fit_triple.py --steps {max_steps} --walkers {D.branches.prograde_low.n_walkers} --thin {D.thin} --years {S.years:.0f} --workers {workers}"


def rng(v, d, sign=""):
    """Median with its 68% range, from a small dictionary"""
    a, u, l = f"{v['median']:{sign}.{d}f}", f"{v['plus']:.{d}f}", f"{v['minus']:.{d}f}"
    return m(a) + (f" ± {u}" if u == l else f" (+{u}/−{l})")


def ft(cycle, kind="primary"):
    return Dot(next(e for e in FT["eclipses"] if e["cycle"] == cycle and e["type"] == kind))


def ft_line(e):
    return (f"| {e['utc_barycentric'][:16].replace('T', ' ')} | {e['type']} | {e['constant_period_bjd_tdb']:.4f} | {rng(e['low_offset_min'], 2, '+')} | "
            f"{rng(e['high_offset_min'], 2, '+')} | {abs(e['gap_sigma']):.1f}σ |")  # fmt: skip


def fc(cycle, kind):
    return Dot(next(e for e in F["eclipses"] if e["cycle"] == cycle and e["type"] == kind))


# --- Tables written by code ---
def plot():
    """Sector halves (weighted means) and the median model, as YAML."""
    lin = F.linear_ephemeris
    oc = lambda c, s, t: (t + 2457000 - lin.bjd_tdb_primary - (c - lin.cycle_of_that_eclipse) * lin.period_d - s * (lin.period_d / 2 + lin.secondary_offset_d)) * 1440
    e = ecl.assign(oc=oc(ecl.cycle, ecl.secondary.astype(int), ecl.t_mid_btjd), err=ecl.t_err_d * 1440)
    out = []
    for sec, lab, col in ((False, "Primary eclipses", "#257de0"), (True, "Secondary eclipses", "#f47230")):
        out += [f'      - label: "{lab}"', f'        color: "{col}"', "        style: points", "        points:"]
        for _, g in e[e.secondary == sec].groupby("sector"):
            for h in np.array_split(np.arange(len(g)), 4):
                q = g.iloc[h]
                w = q.err**-2.0
                out.append(f"          - [{np.average(q.t_mid_btjd, weights=w):.1f}, {np.average(q.oc, weights=w):.2f}, {w.sum() ** -0.5:.2f}]")
    mod = pd.read_csv(HERE / f"{PRE}model_curve.csv")
    for n, col in (("low", "#191919"), ("high", "#a03cb4")):
        out += [f'      - label: "Model, {n} tilt"', f'        color: "{col}"', "        style: line", "        points:"]
        out += [f"          - [{t:.1f}, {v:.2f}]" for t, v in zip(mod.btjd, mod[f"{n}_tilt_offset_min"])]
    return "\n".join(out)


def t_sectors():
    r = ["| Sector | Year | Exposure | Primary | Secondary | Mean offset, primary (min) | Mean offset, secondary (min) |", "|---|---|---|---|---|---|---|"]
    for s in SECTORS:
        g = ecl[ecl.sector == s]
        a, b = K["times"]["sector_mean_offsets_min"][str(s)]
        r.append(f"| {s} | {YEAR[s]} | {EXPOSURE[s]} | {(~g.secondary).sum()} | {g.secondary.sum()} | {m(f'{a:+.2f}')} | {m(f'{b:+.2f}')} |")
    return "\n".join(r)


def t_drop():
    r = ["| Sector left out | χ², constant period | χ², with Gaia's orbit | Fitted amplitude (s) |", "|---|---|---|---|"]
    return "\n".join(r + [f"| {s} | {v['chi2_constant_period']:.1f} | {v['chi2_with_orbit']:.1f} | {abs(v['amplitude_s']):.0f} ± {v['amplitude_err_s']:.0f} |" for s, v in drops.items()])


def t_sky():
    r = ["| Date | Separation (mas) | Angle, sampled side (°) | Angle, node twin (°) |", "|---|---|---|---|"]
    return "\n".join(r + [f"| {d} | {v['separation_mas']:.1f} (+{v['plus']:.1f}/−{v['minus']:.1f}) | {v['position_angle_deg']:.1f} (+{v['pa_plus']:.1f}/−{v['pa_minus']:.1f}) | {v['position_angle_node_twin_deg']:.1f} |" for d, v in sky.items()])


def t_centroids():
    c = pd.read_csv(HERE / f"{PRE}centroids.csv")
    r = ["| Sector | Eclipses | East (″) | North (″) | To the G 12.6 star (″) | To the G 14.6 star (″) |", "|---|---|---|---|---|---|"]
    return "\n".join(r + [f"| {q.sector} | {q.n_eclipses} | {m(f'{q.east_arcsec:.1f}')} ± {q.err_east_arcsec:.1f} | {m(f'{q.north_arcsec:.1f}')} ± {q.err_north_arcsec:.1f} | {q.to_g12p6_star_arcsec:.1f} | {q.to_g14p6_star_arcsec:.1f} |" for q in c.itertuples()])


def t_convergence():
    r = ["| | " + " | ".join(b.replace("_", " ") for b in BRANCHES) + " |", "|---|" + "---|" * 4]
    q = [Dot(D["branches"][b]) for b in BRANCHES]
    row = lambda lab, v: r.append(f"| {lab} | " + " | ".join(v) + " |")
    row("Stored steps kept (dropped)", [f"{d.n_steps} ({d.discard})" for d in q])
    row("Largest split R-hat", [f"{d.max_rhat:.4f}" for d in q])
    row("Longest autocorrelation time (stored steps)", [f"{d.max_tau_int:.1f}" for d in q])
    row("Length in autocorrelation times", [f"{d.n_steps / d.max_tau_int:.1f}" for d in q])
    row("Smallest effective sample size", [f"{min(p['ess'] for p in d['params'].values()):.0f}" for d in q])
    row("Acceptance, as corrected (%)", [f"{100 * K['acceptance']['corrected'][b]:.1f}" for b in BRANCHES])
    return "\n".join(r)


def t_branches():
    r = ["| | " + " | ".join(b.replace("_", " ") for b in BRANCHES) + " |", "|---|" + "---|" * 4]
    row = lambda lab, f: r.append(f"| {lab} | " + " | ".join(f(b) for b in BRANCHES) + " |")
    row("Weight (%)", lambda b: f"{100 * W[b]:.1f}")
    row("ln(evidence)", ev)
    row("Tilt between orbits (deg)", lambda b: pm("mutual_inclination_deg", 1, b))
    row(f"χ², {len(ecl)} times", lambda b: f"{best[b]['chi2_times']:.1f}")
    row(f"χ², {n_transits} Gaia transits", lambda b: f"{best[b]['chi2_gaia']:.1f}")
    row(f"χ², {2 * len(SECTORS)} depths", lambda b: f"{best[b]['chi2_depths']:.1f}")
    row("ln(posterior) of the best sample", lambda b: f"{best[b]['ln_posterior']:.1f}")
    row("Opposite node, worse in ln(posterior) by", lambda b: f"{opp[b]:.1f}")
    return "\n".join(r)


QUANT = (
    ("Outer period (d)", "period_out_d", 1, 1), ("Outer eccentricity", "ecc_out", 3, 1), ("Argument of periastron, pair (deg)", "omega_binary_deg", 1, 1),
    ("Periastron, BJD − 2457000", "t_peri_btjd", 1, 1), ("Outer inclination (deg)", "inc_out_deg", 1, 1), ("Outer node, modulo 180° (deg)", "node_out_deg", 1, 1),
    ("Parallax (mas)", "parallax_mas", 3, 1), ("Mass A (M☉)", "m_a_msun", 3, 1), ("Mass B (M☉)", "m_b_msun", 3, 1), ("Mass A + B (M☉)", "m_ab_msun", 3, 1),
    ("Mass of the third star (M☉)", "m3_msun", 3, 1), ("Mass function (M☉)", "mass_function_msun", 4, 1), ("Radius A (R☉)", "r_a_rsun", 3, 1), ("Radius B (R☉)", "r_b_rsun", 3, 1),
    ("Surface brightness, B over A", "surface_brightness_ratio_b_a", 3, 1), ("Inner orbit size (AU)", "a_in_au", 5, 1), ("Outer orbit size (AU)", "a_out_au", 3, 1),
    ("Third star's share of G light, sampled side", "light_fraction_3_g", 3, 1), ("The same, node twin", "light_fraction_3_g_of_node_twin", 3, 1),
    ("Absolute G of the third star, sampled side", "abs_g_mag_3", 2, 1), ("Orbit of the light centre (mas)", "a_photocentre_mas", 3, 1), ("Light-travel semi-amplitude (s)", "ltt_amplitude_s", 0, 1),
    ("Light-travel delay, peak to peak (s)", "ltt_peak_to_peak_s", 0, 1), ("Third-body delay, peak to peak (s)", "third_body_delay_peak_to_peak_s", 0, 1),
    ("Velocity semi-amplitude of the pair's centre (km/s)", "rv_semi_amplitude_outer_kms", 1, 1), ("Velocity semi-amplitude, star A (km/s)", "k_a_kms", 1, 1),
    ("Velocity semi-amplitude, star B (km/s)", "k_b_kms", 1, 1), ("Change of impact parameter (per year)", "impact_rate_per_yr", 4, 1), ("Extra error, Gaia (mas)", "jitter_gaia_mas", 3, 1),
    ("Extra error, times (s)", "jitter_time_s", 1, 1), ("Extra error, depths (%)", "jitter_depth_rel", 1, 100),
)  # fmt: skip


def t_posterior():
    r = ["| | All | " + " | ".join(b.replace("_", " ") for b in BRANCHES) + " |", "|---|" + "---|" * 5]
    return "\n".join(r + [f"| {lab} | " + " | ".join(pm(n, d, b, sc) for b in ("combined", *BRANCHES)) + " |" for lab, n, d, sc in QUANT])


def t_aliases():
    r = ["| Period (d) | Eccentricity | χ² of the times | Worse by | χ² of Gaia's transits |", "|---|---|---|---|---|"]
    for a in alias[:6]:
        r.append(f"| {a.period_d:.1f} ± {a.period_err_d:.1f} | {a.ecc:.2f}{' (at limit)' if a.ecc > 0.8999 else ''} ± {a.ecc_err:.2f} | {a.chi2_times:.1f} | {a.chi2_times - alias[0].chi2_times:.1f} | {a.chi2_gaia:.0f} |")
    return "\n".join(r)


def t_twin():
    r = ["| | " + " | ".join(f"{b.replace('_', ' ')}" for b in BRANCHES) + " |", "|---|" + "---|" * 4]
    row = lambda lab, f: r.append(f"| {lab} | " + " | ".join(f(twin[b]) for b in BRANCHES) + " |")
    row("Twin worse in ln(posterior) by", lambda t: m(f"{t.twin_worse_by_ln_posterior:.2f}").replace("−0.00", "0.00"))
    for lab, k, d in (("Share of G light", "light_fraction_3_g", 3), ("Tilt (deg)", "mutual_inclination_deg", 1), ("Mass A (M☉)", "m_a_msun", 3), ("Mass B (M☉)", "m_b_msun", 3),
                      ("Mass of the third star (M☉)", "m3_msun", 3), ("Outer period (d)", "period_out_d", 1), ("Eccentricity", "ecc_out", 3), ("χ² of the depths", "chi2_depths", 1),
                      ("Velocity semi-amplitude A (km/s)", "k_a_kms", 1), ("Velocity semi-amplitude B (km/s)", "k_b_kms", 1)):  # fmt: skip
        row(f"{lab}: sampled → twin", lambda t: f"{t.sampled[k]:.{d}f} → {t.twin[k]:.{d}f}")
    return "\n".join(r)


def t_stability():
    r = ["| | " + " | ".join(b.replace("_", " ") for b in BRANCHES) + " |", "|---|" + "---|" * 4]
    g = {b: runs[runs.branch == b] for b in BRANCHES}
    row = lambda lab, f: r.append(f"| {lab} | " + " | ".join(f(g[b]) for b in BRANCHES) + " |")
    row("Draws, all stable", lambda q: f"{int(q.stable.sum())} of {len(q)}")
    row("Draws where the two stars would touch", lambda q: f"{int(q.stars_touch_without_tides.sum())} of {len(q)}")
    row("Largest inner eccentricity reached", lambda q: f"{q.max_ecc_in.max():.5f}")
    row("Closest approach of A and B over their radius sum", lambda q: f"{q.closest_approach_over_radius_sum.min():.4f}")
    row("Largest relative change of either orbit's size", lambda q: f"{q.max_relative_change_of_a.max():.4f}")
    row("Largest relative energy error", lambda q: f"{q.relative_energy_error.max():.1e}".replace("e-0", " × 10^−"))
    row("Smallest ratio to the Mardling & Aarseth limit", lambda q: f"{q.mardling_aarseth_ratio.min():.2f}")
    return "\n".join(r)


def t_forecasts():
    r = ["| UTC, about | Eclipse | Constant period, BJD (TDB) | Low tilt, offset (min) | High tilt, offset (min) | Groups apart |", "|---|---|---|---|---|---|"]
    return "\n".join(r + [ft_line(e) for e in FT["eclipses"][::10]])


def t_yearly():
    r = ["| Year | Primary | Secondary |", "|---|---|---|"]
    a, b = F["yearly"]["primary_depth_over_last_tess_depth"], F["yearly"]["secondary_depth_over_last_tess_depth"]
    f = lambda v: f"{v['median']:.3f} (+{v['plus']:.3f}/−{v['minus']:.3f})"
    return "\n".join(r + [f"| {y} | {f(a[y])} | {f(b[y])} |" for y in a])


def t_depths():
    r = ["| Sector | Primary (%) | Secondary (%) |", "|---|---|---|"]
    for s in SECTORS:
        c = []
        for sec in (False, True):
            g = ecl[(ecl.sector == s) & (ecl.secondary == sec)]
            w = g.depth_err**-2.0
            c.append(f"{100 * np.average(g.depth, weights=w):.2f} ± {100 * w.sum() ** -0.5:.2f}")
        r.append(f"| {s} | " + " | ".join(c) + " |")
    return "\n".join(r)


def t_prior():
    r = ["| Where | Result |", "|---|---|"]
    return "\n".join(r + [f"| {a} | {b} |" for a, b in X["archive_search"]["table"]])


ENV = {k: v for k, v in globals().items() if not k.startswith("_")}
ENV.update({"json": json, "math": math, "Dot": Dot})
SLOT = re.compile(r"\{\{(.+?)\}\}", re.S)


def value(slot):
    expr, _, fmt = slot.rpartition("|") if re.search(r"\|[^|()\[\]'\"]*$", slot) else (slot, "", "")
    v = eval(expr.strip(), ENV)  # expressions come from the template files of this folder
    if not fmt:
        return str(v)
    s = format(v, fmt.strip())
    return m(s) if re.match(r"-", s) else s


def parts(doc):
    """Alternating literal text and slot expressions of a template."""
    return SLOT.split(next(p for p in (d / f"{PRE}template_{doc}.txt" for d in TEMPLATE_DIRS) if p.exists()).read_text(encoding="utf-8"))


def render(doc):
    p = parts(doc)
    return "".join(s if i % 2 == 0 else value(s) for i, s in enumerate(p))


# Numbers that stand outside the slots: (pattern, reason)
STATIC = [
    (r"TIC ?22131853|tic-?22131853|22131853|TIC22131853", "target"),
    (r"4607951737640183296", "Gaia identifier"),
    (r"J17585932\+3555121|J175859\.8\+355519|1RXS|2MASS|HAT-196-0006238", "2MASS, ROSAT and HATNet names"),
    (r"tic-(?:365050914|262605715)-triple", "earlier Skydex entries"),
    (r"\d{4}-\d{2}-\d{2}(?: to \d{4}-\d{2}-\d{2})?", "calendar dates"),
    (r"(?:doi:|https?://doi\.org/)?10\.\d{4,5}/[\w.]*\w", "DOI"),
    (r"arXiv:\d{4}\.\d{4,5}", "arXiv identifier"),
    (r"Zenodo \d{8}", "Zenodo record"),
    (r"(?:Mann|Schweitzer|Hartman|Pribulla|Pecaut & Mamajek|Hejazi|Prša|Kostov|Zasche|Czavalinga|Bhosale|Borkovits|Mardling & Aarseth)(?: et al\.)?,? \(?(?:19|20)\d\d\)?", "citation year"),
    (r"Gaia (?:DR3 and DR4|DR\d)|DR[34]", "data release"),
    (r"BJD(?: TDB)? [−-] 2457000|J2000|J2017\.5", "time zero points"),
    (r"#[0-9a-f]{6}", "colour"),
    (r"(?:68|95)%", "credible interval"),
    (r"180°", "node ambiguity (geometry)"),
    (r"45°", "branch boundary set in the fit script"),
    (r"CC-BY-4\.0|cc-by-4\.0", "licence"),
    (r"^#+ \d+\. ", "section number"),
    (r"M☉|R☉", "units"),
    (r"χ²", "symbol"),
    (r"\bsection \d+\b|\bfigure \d\b", "cross reference"),
    (r"lightninGod100", "author"),
    (r"emcee==3\.1\.6|h5py==3\.12\.1|rebound==4\.4\.7", "pinned in the job file of the run"),
    (r"Python 3\.12|numpy 2\.0\.2|scipy 1\.18\.1|pandas 2\.3\.3|numba 0\.68\.1", "versions with which the checks were run"),
    (r"default is `--thin 20`", "default of the fit script, checked by the verifier"),
    (r"\b2σ", "rounded separation of the two forecasts; the values are in the table"),
    (r"2022ApJ\.\.\.927\.\.122H|dM4\.0", "SIMBAD entries"),
    (r"python3|Python 3", "command"),
    (r"\bv\d+\.\d+\b", "version"),
    (r"2020 to 2024", "span of the TESS sectors, checked against the eclipse table"),
    (r"2027 eclipse|2027 forecast by tilt|shift_2027_min|June 2027|July 2027|eclipses in 2027|the 2027 forecast", "year of the forecast window"),
    (r"fov_arcsec: 60|\"dss2\", \"ps1\"|epoch_mjd: 57936\.375|y_ref: 0", "Skydex display settings; 57936.375 is J2017.5"),
    (r"\(2026-12\)", "month of Gaia DR4"),
    (r"commit 20c2df4c", "names"),
    (r"TESS pixel is 21″", "TESS pixel size"),
    (r"target of 1\.01|above 1\.01", "strict R-hat target from the literature"),
    (r"up to ±?8 minutes", "light-travel time across 1 AU"),
    (r"30 minutes in Sector 26, 10 minutes in Sectors 40, 52 and 53, 200 s later", "TESS exposure times"),
    (r"only 0\.001 d", "rounding in the job's table: 10 significant digits of a BJD"),
    (r"from 150 to 4000 d, eccentricity from 0 to 0\.9", "limits set in the check script"),
    (r"f to 2 × m3/m|\bM_3\b|m3_msun|gaia_dr4", "symbols"),
    (r"within 10%", "definition in the stability file"),
    (r"near(?:ly)?[ -]90°", "name of the high-tilt families; the values are in the slots"),
    (r"^\d\. (?=[A-Z])", "list numbers"),
    (r"code 0", "exit code"),
    (r"(?:Sectors? |S)\d+(?:(?:, |–| and |-)\d+)*", "TESS sectors, checked against the eclipse table"),
]
NUMBER = re.compile(r"\d[\d,.]*")
