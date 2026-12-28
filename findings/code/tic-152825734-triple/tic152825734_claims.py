"""Links every number in the documents to its source.

The documents are written from templates (tic152825734_template_*.txt). A slot such as {{com.ecc_out.median|.3f}} names a value in
the JSON and CSV files of this folder and the way it is printed. The verifier walks through the finished document, reads
what is printed at each slot, and compares it with the source. Numbers outside slots must be listed in STATIC, with a reason."""
import json, math, pathlib, re
import numpy as np, pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
PRE = "tic152825734_"
BRANCHES = ("prograde_low", "prograde_high", "retrograde_low", "retrograde_high")
TEMPLATE_DIRS = [HERE]  # the source folder adds its own, for the Zenodo texts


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
MS = js("mirror_sampling")
GT = K.gaia_orbit_against_times
run_minutes = float(re.search(r"Finished in ([\d.]+) min", (HERE / f"{PRE}run_log.txt").read_text(encoding="utf-8"))[1])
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
YEAR = {1: 2018, 28: 2020, 68: 2023, 95: 2025, 96: 2025, 105: 2026, 106: 2026}


def m(s):
    return s.replace("-", "−")


def pm(name, d, b="combined", scale=1.0):
    """Median with its 68% range."""
    v = P[b][name]
    a, u, l = (f"{v[k] * scale:.{d}f}" for k in ("median", "plus", "minus"))
    return m(a) + (f" ± {u}" if u == l else f" (+{u}/−{l})")


def ev(b):
    return f"{P['ln_evidence'][b]['value']:.3f} ± {P['ln_evidence'][b]['half_difference']:.3f}"


def fc(cycle, kind):
    return Dot(next(e for e in F["eclipses"] if e["cycle"] == cycle and e["type"] == kind))


def fc_line(cycle, kind):
    e = fc(cycle, kind)
    return f"| {e.utc_barycentric[:16].replace('T', ' ')} | {kind} | {e.bjd_tdb:.4f} | {e.error_s / 60:.2f} | {e.minus_linear_ephemeris_min:+.2f} |".replace("| -", "| −")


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
    out += ['      - label: "Three-body model"', '        color: "#191919"', "        style: line", "        points:"]
    out += [f"          - [{t:.1f}, {v:.2f}]" for t, v in zip(mod.btjd, mod.offset_min)]
    return "\n".join(out)


def t_sectors():
    r = ["| Sector | Year | Photometry | Primary | Secondary | Mean offset, primary (min) | Mean offset, secondary (min) |", "|---|---|---|---|---|---|---|"]
    for s in SECTORS:
        g = ecl[ecl.sector == s]
        a, b = K["times"]["sector_mean_offsets_min"][str(s)]
        ph = {"tess_spoc": "TESS-SPOC", "ffi_aperture": "our aperture"}[g.photometry.iloc[0]]
        r.append(f"| {s} | {YEAR[s]} | {ph} | {(~g.secondary).sum()} | {g.secondary.sum()} | {m(f'{a:+.2f}')} | {m(f'{b:+.2f}')} |")
    return "\n".join(r)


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
    row("χ², 240 times", lambda b: f"{best[b]['chi2_times']:.1f}")
    row("χ², 77 Gaia transits", lambda b: f"{best[b]['chi2_gaia']:.1f}")
    row("χ², 14 depths", lambda b: f"{best[b]['chi2_depths']:.1f}")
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


def growth(who, which):
    return f"+{100 * (K['depths'][f'growth_{who}'][which] - 1):.1f}%"


def growth_since_28(table, eclipse):
    s = pd.read_csv(HERE / f"{PRE}stasiulis_{table}.csv")
    s = s[(s.eclipse == eclipse) & (s.year > 2019)].sort_values("year").depth_pct
    return f"+{100 * (s.iloc[-1] / s.iloc[0] - 1):.0f}%"


def chain(side, dep, branch):
    return next(c for c in MS["chains"] if (c["side"], c["dep"], c["branch"]) == (side, dep, branch))


def sens(q, d):
    """Median of the prograde low family: main fit → refit with the depths of Stasiulis's first program."""
    return f"{P['prograde_low'][q]['median']:.{d}f} → {chain('sampled', 'stas', 'prograde_low')[q][1]:.{d}f}"


def gaps():
    g = [f"{MS['best_points'][b]['smallest_gap']:.2f}" for b in BRANCHES]
    return ", ".join(g[:3]) + " and " + g[3]


_shift = max(abs(v["shift_sigma"]) for k, v in MS["both_sides"].items() if k != "light_fraction_3_g")
max_shift_bound = math.ceil(10 * _shift) / 10  # the next tenth above the largest shift


def t_mirror():
    r = ["| | Main fit | Mirror side | Both together | Shift (σ) |", "|---|---|---|---|---|"]
    for lab, k, d in (("Outer period (d)", "period_out_d", 1), ("Eccentricity", "ecc_out", 3), ("Mass A (M☉)", "m_a_msun", 3), ("Mass B (M☉)", "m_b_msun", 3), ("Mass of the third star (M☉)", "m3_msun", 3),
                      ("Tilt, prograde (deg)", "tilt_prograde", 1), ("Tilt, retrograde (deg)", "tilt_retrograde", 1), ("Third star's share of G light", "light_fraction_3_g", 3)):  # fmt: skip
        v, two = MS["both_sides"][k], k == "light_fraction_3_g"
        f = lambda q: f"{q[1]:.{d}f} (+{q[2] - q[1]:.{d}f}/−{q[1] - q[0]:.{d}f})"
        r.append(f"| {lab} | {f(v['main'])} | {f(v['mirror'])} | {'two values' if two else f(v['both'])} | {'n/a' if two else m(format(v['shift_sigma'], '+.2f'))} |")
    return "\n".join(r)


def t_aliases():
    r = ["| Period (d) | Range with Δχ² below 1 (d) | Eccentricity | χ² of the times | Worse by | χ² of Gaia's transits |", "|---|---|---|---|---|---|"]
    for a in alias[:3] + [next(a for a in alias if 420 < a.period_d < 430)]:
        r.append(f"| {a.period_d:.1f} | {a.period_range_dchi2_1_d[0]:.1f} to {a.period_range_dchi2_1_d[1]:.1f} | {a.ecc:.2f}{' (at limit)' if a.ecc > 0.8999 else ''} | {a.chi2_times:.1f} | {a.chi2_times - alias[0].chi2_times:.1f} | {a.chi2_gaia:.0f} |")
    return "\n".join(r)


def t_twin():
    r = ["| | " + " | ".join(f"{b.replace('_', ' ')}" for b in BRANCHES) + " |", "|---|" + "---|" * 4]
    row = lambda lab, f: r.append(f"| {lab} | " + " | ".join(f(twin[b]) for b in BRANCHES) + " |")
    row("Twin worse in ln(posterior) by, local search", lambda t: f"{t.twin_worse_by_ln_posterior:.2f}")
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
    row("Largest inner eccentricity reached", lambda q: f"{q.max_ecc_in.max():.3f}")
    row("Closest approach of A and B over their radius sum", lambda q: f"{q.closest_approach_over_radius_sum.min():.3f}")
    row("Largest relative change of either orbit's size", lambda q: f"{q.max_relative_change_of_a.max():.4f}")
    row("Largest relative energy error", lambda q: f"{q.relative_energy_error.max():.1e}".replace("e-0", " × 10^−"))
    row("Smallest ratio to the Mardling & Aarseth limit", lambda q: f"{q.mardling_aarseth_ratio.min():.2f}")
    return "\n".join(r)


def t_forecasts():
    r = ["| UTC | Eclipse | BJD (TDB) | Error (± min) | Offset from constant period (min) |", "|---|---|---|---|---|"]
    return "\n".join(r + [fc_line(e["cycle"], e["type"]) for e in F["eclipses"][::9]])


def t_yearly():
    r = ["| Year | Primary | Secondary |", "|---|---|---|"]
    a, b = F["yearly"]["primary_depth_over_last_tess_depth"], F["yearly"]["secondary_depth_over_last_tess_depth"]
    f = lambda v: f"{v['median']:.3f} (+{v['plus']:.3f}/−{v['minus']:.3f})"
    return "\n".join(r + [f"| {y} | {f(a[y])} | {f(b[y])} |" for y in a])


def t_depths():
    st = pd.read_csv(HERE / f"{PRE}stasiulis_depths.csv")
    r = ["| | Primary | Secondary |", "|---|---|---|"]
    k = K.depths
    pair = lambda f: " | ".join(f(n) for n in ("primary", "secondary"))
    r.append(f"| Ours, Sector 1 (%) | {pair(lambda n: f'{k.ours_sector_1_pct[n]:.2f}')} |")
    r.append(f"| Ours, Sectors 105 and 106 (%) | {pair(lambda n: f'{k.ours_sectors_105_106_pct[n]:.2f}')} |")
    r.append(f"| **Ours, growth** | {pair(lambda n: growth('ours', n))} |")
    for lab, k1, k2 in (("first program", "stasiulis_first_last_pct", "stasiulis"), ("second program", "stasiulis_second_first_last_pct", "stasiulis_second")):
        for i, y in ((0, st.year.min()), (2, st.year.max())):
            r.append(f"| Stasiulis (2026), {lab}, {y:.1f} (%) | {pair(lambda n: '{:.2f} ± {:.2f}'.format(*k[k1][n][i:i + 2]))} |")
        r.append(f"| **Stasiulis (2026), {lab}, growth** | {pair(lambda n: growth(k2, n))} |")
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
    (r"TIC ?152825734|tic-?152825734|152825734|TIC152825734", "target"),
    (r"6543142367741479552", "Gaia identifier"),
    (r"J22583029-4042451|J225830\.33-404245\.1|2MASS|2M", "2MASS and WISE names"),
    (r"tic-(?:365050914|262605715)-triple", "earlier Skydex entries"),
    (r"\d{4}-\d{2}-\d{2}(?: to \d{4}-\d{2}-\d{2})?", "calendar dates"),
    (r"(?:doi:|https?://doi\.org/)?10\.\d{4,5}/[\w.]*\w", "DOI"),
    (r"arXiv:\d{4}\.\d{5}", "arXiv identifier"),
    (r"Zenodo \d{8}(?:, \d{8})*", "Zenodo record"),
    (r"\d{4}(?:ApJ\.\.\.|A&A\.\.\.)\d+[A.]\.+\d+[A-Z]", "bibcode"),
    (r"--steps 6000 --walkers 96 --thin 100 --years 5000 --workers 8|`--thin 100`|the default is 20|on 8 cores", "command of the published run"),
    (r"emcee 3\.1\.6|h5py 3\.12\.1|rebound 4\.4\.7|Python 3\.12", "package versions"),
    (r"Δχ² = 1(?=[,)])", "definition of the range"),
    (r"about 1 in|periods from 200 to 3000 d", "wording and limits of the test with random orbits, set in the check script"),
    (r"[Tt]he 30-minute exposures", "TESS exposure time"),
    (r"(?:Mann|Schweitzer|Stasiulis|Pecaut & Mamajek|Prša|Kostov|Zasche|Kerr|Mowlavi|Boubée|Roberts|Czavalinga|Bhosale|Borkovits|Mardling & Aarseth)(?: et al\.)? \(?(?:19|20)\d\d\)?", "citation year"),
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
    (r"\bsections? \d+(?: and \d+)?\b|\bfigure \d\b", "cross reference"),
    (r"lightninGod100", "author"),
    (r"python3|Python 3", "command"),
    (r"\bv\d+\.\d+\b", "version"),
    (r"2018 to 2026", "span of the TESS sectors, checked against the eclipse table"),
    (r"(?:the|October|eclipses in) 2027(?= forecast|\"|, figures)", "year of the forecast window"),
    (r"fov_arcsec: 60|\"dss2\", \"ps1\"|epoch_mjd: 57936\.375|y_ref: 0", "Skydex display settings; 57936.375 is J2017.5"),
    (r"\(2022\)|\(2026-12\)", "years of Gaia DR3 and DR4"),
    (r"doddo15|(?:pair|as) P20|commit b285204d5", "names"),
    (r"within 5 arcsec", "radius of the catalogue search"),
    (r"target of 1\.01|above 1\.01", "strict R-hat target from the literature"),
    (r"up to ±?8 minutes", "light-travel time across 1 AU"),
    (r"30 minutes in Sector 1, 10 minutes in Sector 28, 200 s later", "TESS exposure times"),
    (r"only 0\.001 d", "rounding in the job's table: 10 significant digits of a BJD"),
    (r"from 150 to 4000 d, eccentricity from 0 to 0\.9", "limits set in the check script"),
    (r"f to 2 × m3/m|\bM_3\b|m3_msun|gaia_dr4", "symbols"),
    (r"within 10%", "definition in the stability file"),
    (r"brighter than G 17 within 70″", "limits of the neighbour list"),
    (r"^\d\. (?=[A-Z])", "list numbers"),
    (r"code 0", "exit code"),
    (r"(?:Sectors? |S)\d+(?:(?:, |–| and |-)\d+)*", "TESS sectors, checked against the eclipse table"),
]
NUMBER = re.compile(r"\d[\d,.]*")
