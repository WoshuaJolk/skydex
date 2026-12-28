"""Links the numbers in the documents to their sources.

The documents are written from templates (tic24185359_template_*.txt). A slot such as {{com.ecc_out.median|.3f}} names a value in
the JSON and CSV files of this folder and the way it is printed. The verifier walks through the finished document, reads
what is printed at each slot, and compares it with the source. Numbers outside slots must be listed in STATIC, with a reason."""
import json, math, pathlib, re
import numpy as np, pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
PRE = "tic24185359_"
TEMPLATE_DIRS = [HERE]  # in the source folder, the Zenodo texts have a folder of their own


class Dot(dict):
    """A dictionary that also answers to a.b.c"""

    def __getitem__(self, k):
        v = super().__getitem__(k)
        return Dot(v) if isinstance(v, dict) else v

    def __getattr__(self, k):
        try:
            return self[k]
        except KeyError as e:
            raise AttributeError(k) from e


def js(n):
    return Dot(json.loads((HERE / f"{PRE}{n}.json").read_text(encoding="utf-8")))


P, D, K, X, TT = (js(n) for n in ("posterior", "diagnostics", "package_checks", "context", "tess_times"))
com, T, S, G, F, H, Q = P.posterior, K.timing, K.surveys, K.geometry, K.forecast, K.depths, K.explanations
nss = pd.read_csv(HERE / f"{PRE}gaia_nss_two_body_orbit.csv").set_index("solution_type")
gaia = nss.loc["OrbitalAlternative"]  # the solution of higher significance; the other one is in the notes
fcast = pd.read_csv(HERE / f"{PRE}forecast.csv").set_index("cycle", drop=False)
transits = pd.read_csv(HERE / f"{PRE}gaia_transits.csv")
ROWS = pd.DataFrame(TT["rows"])
SECTORS = sorted(int(s) for s in ROWS.sector.unique())
YEAR = {s: int(2000 + (t + 5455) / 365.25) for s, t in ROWS.groupby("sector").btjd.mean().items()}
EXPOSURE = {30: "10 min", 43: "10 min", 70: "200 s", 97: "200 s"}
P_IN = com.P_in_d.median
EPHEMERIS_T0 = 2457000 + TT.T0 + (T.line[0] - T.line[1]) / 1440  # straight line at cycle 0
LINE_SPACING = TT.P + T.line[1] / 1000 / 1440  # its slope; T.eclipse_spacing_d is the spacing once the orbit is removed
_log = (HERE / f"{PRE}run_log.txt").read_text(encoding="utf-8")
sampler_steps = (D.n_steps + D.discard) * 10  # every tenth step was stored
last_logged_s = float(re.findall(r"^step \d+ (\d+) s", _log, re.M)[-1])
run_command = f"python3 {PRE}fit_triple.py --steps {sampler_steps} --walkers {D.n_walkers} --thin 10 --workers 8"
_src = (HERE / f"{PRE}fit_triple.py").read_text(encoding="utf-8")
_num = r"([\d.]+)"
_rs = re.search(rf"^RADIUS_SCATTER, BRIGHTNESS_SCATTER, COLOUR_SCATTER = {_num}, {_num}, {_num}", _src, re.M)
fit = Dot(TIME_FLOOR=float(re.search(rf"^TIME_FLOOR = {_num}", _src, re.M)[1]), RADIUS_SCATTER=float(_rs[1]), BRIGHTNESS_SCATTER=float(_rs[2]), COLOUR_SCATTER=float(_rs[3]))
draws_n = range(sum(len(pd.read_csv(HERE / f"{PRE}posterior_draws_{i}.csv", usecols=[0])) for i in (1, 2)))
min_ess = min(p["ess"] for p in D["params"].values())
mean_offset = float(21 * math.hypot(*pd.read_csv(HERE / f"{PRE}centroids.csv")[["dx_px", "dy_px"]].mean()))
W1 = S["by_survey"]["WISE-W1"]
light_ratio_period = 100 * (1 - X.pinsonneault.rotation_period_d / P_IN)  # per cent below the eclipse period


def m(s):
    return s.replace("-", "−")


def rng(v, d, sign="", scale=1.0):
    """Median with its 68% range"""
    a, u, l = f"{v['median'] * scale:{sign}.{d}f}", f"{v['plus'] * scale:.{d}f}", f"{v['minus'] * scale:.{d}f}"
    return m(a) + (f" ± {u}" if u == l else f" (+{u}/−{l})")


def pm(name, d, scale=1.0):
    return rng(P["posterior"][name], d, scale=scale)


def tp_error(d):
    """Error of the next periastron, days"""
    a, b = f"{F.periastron_btjd.plus:.{d}f}", f"{F.periastron_btjd.minus:.{d}f}"
    return f"± {a}" if a == b else f"+{a}/−{b}"


def day(btjd):
    return str(np.datetime64("2000-01-01T12:00") + np.timedelta64(round((btjd + 5455.0) * 1440), "m"))[:10]


def off(c, d=1):
    """Offset of one forecast eclipse from the constant period, minutes"""
    q = fcast.loc[c]
    return rng(dict(median=q.offset_from_constant_period_min, plus=q.plus_min, minus=q.minus_min), d)


# --- Tables written by code ---
def plot():
    """Eclipse times against the constant period, and the median model, as YAML."""
    k = (ROWS.cycle - 1000) / 1000
    r = ROWS.assign(oc=ROWS.oc_min - T.line[0] - T.line[1] * k, e=np.hypot(ROWS.err_min, 0.15))
    out = []
    for par, lab, col in ((0, "Even eclipses", "#257de0"), (1, "Odd eclipses", "#f47230")):
        out += [f'      - label: "{lab}"', f'        color: "{col}"', "        style: points", "        points:"]
        out += [f"          - [{q.btjd:.1f}, {q.oc:.2f}, {q.e:.2f}]" for q in r[r.parity == par].sort_values("btjd").itertuples()]
    mod = pd.read_csv(HERE / f"{PRE}model_curve.csv")
    out += ['      - label: "Joint fit (median)"', '        color: "#191919"', "        style: line", "        points:"]
    return "\n".join(out + [f"          - [{q.btjd:.1f}, {q.offset_min:.2f}]" for q in mod.itertuples()])


def t_sectors():
    r = ["| Sector | Year | Exposure | Mean times | Eclipses | Mean offset from a constant period (min) | Offset of the lost light (″) |", "|---|---|---|---|---|---|---|"]
    for s in SECTORS:
        g, a = ROWS[ROWS.sector == s], T["sector_means"][str(s)]
        r.append(f"| {s} | {YEAR[s]} | {EXPOSURE[s]} | {len(g)} | {int(g.n.sum())} | {m(f'{a[0]:+.2f}')} ± {a[1]:.2f} | {K['offsets_arcsec'][str(s)]:.1f} |")
    return "\n".join(r)


def t_drop():
    r = ["| Sector left out | χ², constant period | χ², with Gaia's orbit | Fitted amplitude (min) |", "|---|---|---|---|"]
    return "\n".join(r + [f"| {s} | {v['chi2_constant']:.1f} | {v['chi2_orbit']:.1f} | {abs(v['amplitude']):.2f} ± {v['amplitude_err']:.2f} |" for s, v in T["without_sector"].items()])


def t_surveys():
    r = ["| Survey and band | Points in eclipse | Depth found (%) | Depth in the best joint fit (%) | Δχ², Gaia's orbit over a constant period |", "|---|---|---|---|---|"]
    for n, v in S["by_survey"].items():
        d, g = m(f"{100 * v['depth']:.2f}"), m(f"{v['orbit_over_constant']:+.2f}")
        r.append(f"| {n}{' (not in the sums)' if n == 'Gaia-G' else ''} | {v['in_eclipse']} | {d} ± {100 * v['depth_err']:.2f} | {100 * v['model_depth']:.2f} | {g} |")
    return "\n".join(r)


def t_depths():
    r = ["| Sector | Even eclipses, star a hidden (%) | Odd eclipses, star b hidden (%) |", "|---|---|---|"]
    return "\n".join(r + [f"| {s} | " + " | ".join(f"{a:.2f} ± {e:.2f}" for a, e in v) + " |" for s, v in H["by_sector"].items()])


def t_explanations():
    r = ["| Companion of the single star | χ² | Mass 1 (M☉) | Companion (M☉) |", "|---|---|---|---|"]
    lab = dict(pair="Pair of dwarfs, light centre follows the single star (our solution)", pair_node_twin="Pair of dwarfs, light centre follows the pair",
               one_star="One dwarf, light centre follows star 1", one_star_node_twin="One dwarf, light centre follows the companion")  # fmt: skip
    return "\n".join(r + [f"| {lab[k]} | {v['chi2']:.1f} | {v['m1']:.2f} | {v['companion']:.2f} |" for k, v in Q.items()])


def t_convergence():
    r = ["| Parameter | Split R-hat | Autocorrelation time (stored steps) | Effective sample size |", "|---|---|---|---|"]
    return "\n".join(r + [f"| {k} | {v['split_rhat']:.4f} | {v['tau_int']:.1f} | {v['ess']:.0f} |" for k, v in D["params"].items()])


QUANT = (
    ("Outer period (d)", "P_out_d", 2, 1), ("Outer eccentricity", "ecc_out", 4, 1), ("Argument of periastron of the pair (°)", "omega_binary_deg", 2, 1),
    ("Periastron, BJD − 2457000", "T_peri_btjd", 1, 1), ("Outer inclination (°)", "i_out_deg", 2, 1), ("Node of the outer orbit (°)", "node_deg", 2, 1),
    ("Parallax (mas)", "parallax_mas", 3, 1), ("Mass of the single star (M☉)", "m1_msun", 3, 1), ("Mass of the pair (M☉)", "m_pair_msun", 3, 1), ("Mass of star a (M☉)", "m_a_msun", 3, 1),
    ("Mass of star b (M☉)", "m_b_msun", 3, 1), ("Total mass (M☉)", "m_total_msun", 3, 1), ("Radius of star a (R☉)", "R_a_rsun", 3, 1), ("Radius of star b (R☉)", "R_b_rsun", 3, 1),
    ("Outer orbit size (AU)", "a_out_au", 3, 1), ("Inner orbit size (R☉)", "a_in_rsun", 2, 1), ("Inner inclination, or 180° minus it (°)", "i_in_deg", 2, 1),
    ("Orbit of the light centre (mas)", "a_phot_mas", 3, 1), ("Light-travel semi-amplitude (min)", "ltt_K_min", 2, 1), ("Direct pull of the single star, half range (min)", "dyn_semi_range_min", 2, 1),
    ("Pair's share of the G light (%)", "light_pair_G", 1, 100), ("Pair's share of the TESS light (%)", "light_pair_T", 1, 100), ("Pair's share of the Ks light (%)", "light_pair_Ks", 1, 100),
    ("Pair's share of the W1 light (%)", "light_pair_W1", 1, 100), ("Velocity semi-amplitude of the single star (km/s)", "K1_out_kms", 2, 1), ("Mean velocity semi-amplitude of a and b (km/s)", "K_in_kms", 1, 1),
    ("χ² of the 20 times", "chi2_times", 1, 1), ("χ² of the 89 Gaia transits", "chi2_astrometry", 1, 1), ("χ² of the eclipse profiles, with a log term", "chi2_eclipses", 1, 1), ("χ² of the four magnitudes", "chi2_mags", 1, 1),
)  # fmt: skip


def t_posterior():
    r = ["| | Median and 68% | 95% |", "|---|---|---|"]
    return "\n".join(r + [f"| {lab} | {pm(n, d, sc)} | {com[n]['lo95'] * sc:.{d}f} to {com[n]['hi95'] * sc:.{d}f} |" for lab, n, d, sc in QUANT])


def fc_line(c):
    q = fcast.loc[c]
    return f"| {q.cycle} | {q.utc_barycentric[:16]} | {q.eclipse} | {q.constant_period_bjd_tdb:.4f} | {off(c, 1)} |"


def t_forecasts():
    r = ["| Cycle | UTC, about | Eclipse | Constant period, BJD (TDB) | Offset (min) |", "|---|---|---|---|---|"]
    return "\n".join(r + [fc_line(c) for c in range(2450, 2901, 25)])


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
    return "".join(s if i % 2 == 0 else value(s) for i, s in enumerate(parts(doc)))


# Numbers that stand outside the slots: (pattern, reason)
STATIC = [
    (r"tic-?24185359|TIC ?24185359|24185359", "target"),
    (r"2524486363891919616", "Gaia identifier"),
    (r"2MASS J00575068-0601571|J00575068-0601571|UCAC4 420-001184|WISE J005750\.66-060157\.5|2MASS|UCAC4|APASS 2855179", "catalogue names"),
    (r"\d{4}-\d{2}-\d{2}(?: to \d{4}-\d{2}-\d{2})?", "calendar dates"),
    (r"(?:doi:|https?://doi\.org/)?10\.\d{4,5}/[\w.]*\w", "DOI"),
    (r"arXiv:\d{4}\.\d{4,5}", "arXiv identifier"),
    (r"Zenodo \d{8}", "Zenodo record"),
    (r"(?:Mann|Pecaut & Mamajek|Pinsonneault|Mardling & Aarseth)(?: et al\.)?,? \(?(?:19|20)\d\d\)?", "citation year"),
    (r"Gaia (?:DR3 and DR4|DR\d)|DR[34]", "data release"),
    (r"BJD(?: TDB)? [−-] 2457000|J2000|J2017\.5", "time zero points"),
    (r"#[0-9a-f]{6}", "colour"),
    (r"(?:68|95)%", "credible interval"),
    (r"180°", "geometry"),
    (r"CC-BY-4\.0|cc-by-4\.0", "licence"),
    (r"^#+ \d+\. ", "section number"),
    (r"χ²", "symbol"),
    (r"\bsection \d+\b", "cross reference"),
    (r"lightninGod100", "author"),
    (r"emcee==3\.1\.6|h5py==3\.12\.1", "pinned in the job file of the run"),
    (r"Python 3\.12|numpy 2\.0\.2|scipy 1\.18\.1|pandas 2\.3\.3", "versions with which the checks were run"),
    (r"python3|Python 3", "command"),
    (r"\bv\d+\.\d+\b", "version"),
    (r"2020 to 2025|2020, 2021, 2023 and 2025", "years of the TESS sectors, checked against the table of times"),
    (r"fov_arcsec: 60|\"dss2\", \"ps1\"|epoch_mjd: 57936\.375|y_ref: 0", "Skydex display settings; 57936.375 is J2017.5"),
    (r"commit 9891d55b", "names"),
    (r"TESS pixel is 21″", "TESS pixel size"),
    (r"stricter target of 1\.01", "strict R-hat target from the literature"),
    (r"up to 8 minutes", "light-travel time across 1 AU"),
    (r"periods from 300 to 5000 d|eccentricity from 0 to 0\.8|between 7\.5 and 10\.3 minutes|2% of the points|every tenth", "limits set in the scripts"),
    (r"q ≤ 1\.15", "prior limit in the fit script"),
    (r"by 1\.2\b", "error factor in the fit script"),
    (r"W[12]\b|\bm1\b|_out\b", "symbols"),
    (r"^\d\. (?=[A-Z*])", "list numbers"),
    (r"code 0", "exit code"),
    (r"\b[Ss]tar 1\b","name of the single star"),
    (r"(?:December|March|June) 202[678]", "months of the forecast"),
    (r"posterior_draws_1|gaia_dr4|m1_single|delta_chi2", "names in files"),
    (r"1 to 2 minutes", "timing precision asked for"),
    (r"(?:Sectors? |S)\d+(?:(?:, |–| and |-)\d+)*", "TESS sectors, checked against the table of times"),
]
NUMBER = re.compile(r"\d[\d,.]*")
