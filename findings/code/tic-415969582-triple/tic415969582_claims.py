"""Links the numbers in the documents to their sources.

The documents are written from templates (tic415969582_template_*.txt). A slot such as {{R.astrometry.rms_with|.3f}} names a value
in the JSON and CSV files of this folder and the way it is printed. The verifier walks through the finished document, reads
what is printed at each slot, and compares it with the source. Numbers outside slots must be listed in STATIC, with a reason."""
import json, math, pathlib, re
import numpy as np, pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
PRE = "tic415969582_"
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


js = lambda n: Dot(json.loads((HERE / f"{PRE}{n}.json").read_text(encoding="utf-8")))
table = lambda n: pd.read_csv(HERE / f"{PRE}{n}.csv")
D, R, X = (js(n) for n in ("diagnostics", "results", "context"))
A, V, TT, S, FC, LINE = R.astrometry, R.velocities, R.timing, R.stability, R.forecast, R.line
NOISE = TT.with_sector_shifts
nss = table("gaia_nss_orbit").set_index("solution_type")
gaia, gaia2 = nss.loc["OrbitalAlternative"], nss.loc["Orbital"]
times, ecl, day, loc, stab, tr = (table(n) for n in ("eclipses", "forecast_eclipses", "forecast_daily", "localization", "stability", "gaia_transits"))
M = {0: D["modes"]["0"], 1: D["modes"]["1"]}
QK = {"lo95": "2.5", "lo68": "16", "median": "50", "hi68": "84", "hi95": "97.5"}
SECTORS = sorted(int(s) for s in times.sector.unique())
YEAR = {2: 2018} | {s: int(2000 + (t + 5455) / 365.25) for s, t in times.groupby("sector").t_mid_btjd.mean().items()}
T0, P_IN = 2089.18278, 1.708282617  # reference eclipse and trial period of the fit script
NB_DIST = math.hypot(loc.neighbour_east[0], loc.neighbour_north[0])
KEPT = (D.steps_per_node // D.thin - D.steps_per_node // D.thin // 3) * D.thin
ORIENT = ("dnode", "mutual_deg")  # the two numbers for the tilt between the orbits
phys = {m: [v for k, v in M[m].split_rhat.items() if k not in ORIENT] for m in M}
tilt_r = {m: [M[m].split_rhat[k] for k in ORIENT] for m in M}
max_r = {m: max(M[m].split_rhat.values()) for m in M}
max_tau = {m: max(M[m].tau_steps.values()) for m in M}
length = {m: KEPT / max_tau[m] for m in M}
PRIM, SEC_ = loc[loc.secondary == 0], loc[loc.secondary == 1]
off = lambda d: np.hypot(d.east_arcsec, d.north_arcsec)
EX = FC.extremes
drops = [TT.drop[str(s)] for s in SECTORS]
drops_mirror = [TT.drop_with_sector_shifts[str(s)].mirror_against_expected for s in SECTORS]
drops_none = [TT.drop_with_sector_shifts[str(s)].no_link_against_expected for s in SECTORS]


def m(s):
    return s.replace("-", "−")


def rng(v, d):
    """Median with its 68% range"""
    a, u, l = (f"{x:.{d}f}" for x in (v["median"], v["hi68"] - v["median"], v["median"] - v["lo68"]))
    return m(a) + (f" ± {u}" if u == l else f" (+{u}/−{l})")


def par(name, mode=0):
    return {k: M[mode].quantiles[i][name] for k, i in QK.items()}


def q(name, d, mode=0):
    return rng(par(name, mode), d)


def dq(name, d, mode=0):
    return rng(R["derived"][f"mode{mode}"][name], d)


def limits(v, d, a="lo95", b="hi95"):
    return m(f"{v[a]:.{d}f}") + " to " + m(f"{v[b]:.{d}f}")


def trip(name, d, mode=0):
    v = par(name, mode)
    return "[" + ", ".join(f"{x:.{d}f}" for x in (v["median"], v["hi68"] - v["median"], v["median"] - v["lo68"])) + "]"


def days(v):
    a, b = f"{v['hi68'] - v['median']:.0f}", f"{v['median'] - v['lo68']:.0f}"
    return f"± {a} d" if a == b else f"+{a}/−{b} d"


def sci(x):
    e = math.ceil(-math.log10(x))
    return f"{x * 10**e:.1f} × 10⁻" + "".join("⁰¹²³⁴⁵⁶⁷⁸⁹"[int(c)] for c in str(e))


# --- Sentences whose form depends on the results ---
_hi, _lo = EX.mode0_velocity_highest, EX.mode0_velocity_lowest
_a, _b = sorted((_hi, _lo), key=lambda e: e.date)
_f = lambda e: m(f"{e.value.median:+.1f}")
SWING = f"{_f(_a)} ({_a.date}) to {_f(_b)} ({_b.date})"
NEXT_TEST = f"Between about {_a.date} and {_b.date} the velocity of the pair as a whole should change from {_f(_a)} to {_f(_b)} km/s, measured from the system's mean."
STABLE_SHORT = f"{S.bound} of {S.draws} draws of mode 0 stay bound for {S.years:,} years as point masses. In {S.e_in_above_0p1}, with strongly tilted orbits, the inner orbit becomes eccentric, in {S.touching} so much that the stars would collide. Tidal and relativistic precession, which the test leaves out, may suppress these excursions."


def t_extremes():
    r = ["| | Mode 0 | Mode 1 |", "|---|---|---|"]
    when = lambda e: f"{e.date} ({days(e.bjd)})" if e.inside_window > 0.5 else f"at the start of the forecast ({e.date}), already past the peak"
    g = lambda k, w, u: (lambda e: f"{when(e)}, {rng(e.value, 1)} {u}")(EX[f"mode{k}_{w}"])
    return "\n".join(r + [f"| {lab} | {g(0, w, u)} | {g(1, w, u)} |" for lab, w, u in (("Pair fastest away from us", "velocity_highest", "km/s"), ("Pair fastest toward us", "velocity_lowest", "km/s"), ("Eclipses latest", "delay_highest", "min"), ("Eclipses earliest", "delay_lowest", "min"))])


# --- Tables written by code ---
def sector_points():
    """Mean lateness per sector after the straight line that belongs to the fit with Gaia's orbit; formal errors plus the white scatter"""
    import importlib.util

    sp = importlib.util.spec_from_file_location("checks", HERE / f"{PRE}package_checks.py")
    ck = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(ck)
    k = ck.Times(times)
    j, h = NOISE.prior.jitter, NOISE.prior.shared
    qq = k.gls(np.column_stack([k.base, k.shape]), jitter=j, shared=h)[0]
    y, w = k.y - k.base @ qq[:3], 1 / (k.err**2 + j * j)
    pts = [(np.average(k.t[k.sec == s], weights=w[k.sec == s]), np.average(y[k.sec == s], weights=w[k.sec == s]), 1 / math.sqrt(w[k.sec == s].sum())) for s in SECTORS]
    return pts, float(qq[3]), ck


def plot():
    """Sector means against Gaia's orbit, as YAML for the entry"""
    pts, amp, ck = sector_points()
    out = ['      - label: "TESS, mean of the eclipse times per sector"', '        color: "#257de0"', "        style: points", "        points:"]
    out += [f"          - [{t:.1f}, {y:.2f}, {e:.2f}]" for t, y, e in pts]
    t = np.arange(2040, 3981, 40.0)
    out += ['      - label: "Gaia DR4 orbit as light delay, height fitted"', '        color: "#191919"', "        style: line", "        points:"]
    return "\n".join(out + [f"          - [{a:.0f}, {b:.2f}]" for a, b in zip(t, amp * ck.delay_shape(t))])


NAMES = dict(M_A="Mass of star A (M☉)", M_B="Mass of star B (M☉)", M_C="Mass of star C (M☉)", alpha_AU="Orbit of the light centre (AU)", P_out="Outer period (d)", ecc="Outer eccentricity", i_out="Outer inclination (°)", Omega_out="Node of star C's orbit, Ω (°)", omega_out="Argument of periastron of star C, ω (°)", T_peri="Periastron date (BTJD)",
             dnode="Node of the inner orbit minus Ω (°)", i_in="Inner inclination (°)", P_in="Inner period at the reference date (d)", epoch_min="Shift of the reference eclipse (min)", secondary_min="Shift of the shallow eclipses (min)", jitter_min="Extra scatter of single times (min)", sector_min="Shared shift per sector, `sector_jitter` (min)", AL_jitter_mas="Extra scatter of Gaia's transits (mas)", beta_G="Star C's share of the G light", mutual_deg="Tilt between the orbits (°)")  # fmt: skip
DIG = dict(M_A=3, M_B=3, M_C=3, alpha_AU=4, P_out=1, ecc=3, i_out=1, Omega_out=1, omega_out=1, T_peri=0, dnode=0, i_in=1, P_in=6, epoch_min=1, secondary_min=1, jitter_min=2, sector_min=2, AL_jitter_mas=3, beta_G=3, mutual_deg=0)
DER = dict(m_total=("Total mass (M☉)", 2), q_ba=("Mass of star B over star A", 2), a_out_au=("Size of the outer orbit (AU)", 3), a_in_rsun=("Size of the inner orbit (R☉)", 2), delay_min=("Light-travel semi-amplitude of the pair (min)", 2), K_pair_kms=("Velocity semi-amplitude of the pair as a whole (km/s)", 2), K_c_kms=("Velocity semi-amplitude of star C (km/s)", 1), K_A_kms=("Velocity semi-amplitude of star A in the pair (km/s)", 0), over_stability_limit=("Outer orbit over the stability limit of Mardling & Aarseth", 1))  # fmt: skip


def t_posterior():
    r = ["| | **Mode 0** (Gaia's listed node), median and 68% | Mode 0, 95% | **Mode 1** (mirrored node), median and 68% | Mode 1, 95% |", "|---|---|---|---|---|"]
    for n, lab in NAMES.items():
        m1_med = f"{q(n, DIG[n], 1)} (wraps at ±180°)" if n == "dnode" else q(n, DIG[n], 1)
        r.append(f"| {lab} | {q(n, DIG[n], 0)} | {limits(par(n, 0), DIG[n])} | {m1_med} | {limits(par(n, 1), DIG[n])} |")
    g = lambda n, k: R["derived"][f"mode{k}"][n]
    return "\n".join(r + [f"| {lab} | {rng(g(n, 0), d)} | {limits(g(n, 0), d)} | {rng(g(n, 1), d)} | {limits(g(n, 1), d)} |" for n, (lab, d) in DER.items()])


def t_short():
    rows = (("Star A (M☉)", "M_A", 2), ("Star B (M☉)", "M_B", 2), ("**Star C (M☉)**", "M_C", 3), ("Outer period (d)", "P_out", 1), ("Eccentricity", "ecc", 3), ("Node Ω of star C (°)", "Omega_out", 1), ("Periastron ω of star C (°)", "omega_out", 1), ("`sector_jitter` (min)", "sector_min", 2))
    r = ["| | Mode 0, preferred | Mode 1, mirrored node |", "|---|---|---|"] + [f"| {lab} | {q(n, d, 0)} | {q(n, d, 1)} |" for lab, n, d in rows]
    return "\n".join(r + [f"| Best ln(posterior) | **{m(f'{M[0].MAP_logp:.2f}')}** | {m(f'{M[1].MAP_logp:.2f}')} |"])


def t_convergence():
    r = ["| Parameter | R-hat, mode 0 | τ, mode 0 | Steps/τ | R-hat, mode 1 | τ, mode 1 | Steps/τ |", "|---|---|---|---|---|---|---|"]
    return "\n".join(r + [f"| {lab} | {M[0].split_rhat[n]:.3f} | {M[0].tau_steps[n]:.0f} | {KEPT / M[0].tau_steps[n]:.1f} | {M[1].split_rhat[n]:.3f} | {M[1].tau_steps[n]:.0f} | {KEPT / M[1].tau_steps[n]:.1f} |" for n, lab in NAMES.items()])


def t_modes():
    row = lambda lab, f: f"| {lab} | {f(0)} | {f(1)} |"
    return "\n".join(["| | Mode 0 (Gaia's listed node) | Mode 1 (mirrored node) |", "|---|---|---|",
        row("Split R-hat, all parameters but the tilt", lambda k: f"{min(phys[k]):.2f} to **{max(phys[k]):.2f}**"), row("Split R-hat, `dnode` and `mutual_deg` (tilt)", lambda k: f"**{tilt_r[k][0]:.2f}** and {tilt_r[k][1]:.2f}"),
        row("Largest autocorrelation time τ (steps)", lambda k: f"{max_tau[k]:.0f}"), row("Kept steps / largest τ", lambda k: f"**{length[k]:.1f}**"), row("Accepted moves", lambda k: f"{100 * M[k].acceptance:.0f}%"),
        row("Best ln(posterior)", lambda k: m(f"{M[k].MAP_logp:.2f}")), row("`converged` in the diagnostics file", lambda k: "**" + json.dumps(M[k].converged) + "**")])  # fmt: skip


def t_priors():
    p, w = R.priors, R.width_over_prior
    f = lambda k, d: f"{p[k].centre:.{d}f} ± {p[k].sigma:.{d}f}"
    return "\n".join(["| | Prior | Posterior, mode 0 | Width against the prior |", "|---|---|---|---|", f"| Star A (M☉) | {f('M_A', 3)} | {q('M_A', 3)} | {100 * w.M_A:.0f}% |", f"| Star B over star A | {f('q_ba', 2)} | {dq('q_ba', 2)} | {100 * w.q_ba:.0f}% |", f"| Star C (M☉) | {f('M_C', 2)} | {q('M_C', 3)} | {100 * w.M_C:.0f}% |"])


def t_sectors():
    r = ["| Sector | Year | Light curve | Eclipse times used, deep + shallow | Offset of the lost light, deep eclipses (″) | Shallow eclipses (″) | Neighbour fits worse by, deep / shallow |", "|---|---|---|---|---|---|---|"]
    for s in sorted(loc.sector.unique()):
        a, b = PRIM.set_index("sector").loc[s], SEC_.set_index("sector").loc[s]
        k = times[times.sector == s]
        f = lambda e: f"{math.hypot(e.east_arcsec, e.north_arcsec):.1f} ± {math.hypot(e.east_err, e.north_err) / math.sqrt(2):.1f}"
        r.append(f"| {s} | {YEAR[s]} | {'TESS-SPOC' if s in (2, 29, 42, 69) else 'full-frame images'} | {f'{(k.secondary == 0).sum()} + {(k.secondary == 1).sum()}' if len(k) else 'none, see below'} | {f(a)} | {f(b)} | {a.neighbour_misfit_ratio:.1f} / {b.neighbour_misfit_ratio:.1f} times |")
    return "\n".join(r)


def t_timing():
    r = ["| Eclipses | Number | χ², constant period | χ², with Gaia's orbit | Gain | Amplitude (min) |", "|---|---|---|---|---|---|"]
    f = lambda lab, e: f"| {lab} | {e.n} | {e.chi2_without:.1f} | {e.chi2_with:.1f} | {e.gain:.1f} | {e.amplitude:.2f} ± {e.error:.2f} |"
    return "\n".join(r + [f("**All**", TT.all), f("Deep only (star A hidden)", TT.primary), f("Shallow only (star B hidden)", TT.secondary)] + [f(f"Without Sector {s}", TT.drop[str(s)]) for s in SECTORS])


def t_noise():
    r = ["| | Shared shifts free (ln likelihood) | With the fit's noise priors (ln profile posterior) |", "|---|---|---|"]
    row = lambda lab, f: f"| {lab} | {f(NOISE.free)} | {f(NOISE.prior)} |"
    return "\n".join(r + [row("Signed amplitude (min)", lambda e: f"**{rng(e.amplitude, 1)}**"), row("95% range (min)", lambda e: limits(e.amplitude, 1)), row("Normalized profile weight on negative amplitudes (uncalibrated)", lambda e: f"{100 * e.share_negative:.1f}%"),
        row("Profile log-value lost without any link (ln L / ln P)", lambda e: f"{e.loss_no_link:.1f}"), row(f"Profile log-value lost with the mirrored node, −{NOISE.prior.expected:.2f} instead of +{NOISE.prior.expected:.2f} min (ln L / ln P)", lambda e: f"**{e.mirror_against_expected:.1f}**"),
        row("Shared shift per sector needed: listed node, no link, mirrored node (min)", lambda e: f"{e.shared_expected:.1f}, {e.shared_no_link:.1f}, {e.shared_mirror:.1f}")])  # fmt: skip


def t_noise_drop():
    r = ["| Left out | Mirrored node against listed node (ln profile posterior loss) | No link against listed node |", "|---|---|---|"]
    return "\n".join(r + [f"| Sector {s} | {TT.drop_with_sector_shifts[str(s)].mirror_against_expected:.1f} | {TT.drop_with_sector_shifts[str(s)].no_link_against_expected:.1f} |" for s in SECTORS])


def t_rvs():
    r = ["| | All 20 epochs | Without the outlier |", "|---|---|---|"]
    row = lambda lab, f: f"| {lab} | {f(V.all)} | {f(V.without_outlier)} |"
    return "\n".join(r + [row("χ², constant velocity", lambda e: f"{e.chi2_constant:.0f}"), row("χ², circle at the full period", lambda e: f"**{e.full.chi2:.0f}**"), row("χ², circle at half the period", lambda e: f"{e.half.chi2:.0f}"), row("Semi-amplitude at the full period (km/s)", lambda e: f"{e.full.K:.0f}"), row("Phase against the one that the eclipses predict (°)", lambda e: m(f"**{e.full.phase_offset_deg:.0f}**"))])


def t_eclipses(step):
    r = ["| Half cycle | UTC, about | Hidden star | Straight line, BJD (TDB) | Mode 0, offset (min) | Mode 1, offset (min) |", "|---|---|---|---|---|---|"]
    g = lambda a, k: rng({n: getattr(a, f"offset_mode{k}_{n}_min") for n in QK}, 1)
    return "\n".join(r + [f"| {a.half_cycle} | {a.utc_barycentric[:16].replace('T', ' ')} | {a.hidden_star} | {a.line_bjd_tdb:.4f} ± {a.line_err_min / 1440:.4f} | {g(a, 0)} | {g(a, 1)} |" for a in ecl[ecl.half_cycle % 2 == 0].iloc[::step].itertuples()])


def t_daily(step):
    r = ["| Date | Velocity of the pair, mode 0 (km/s) | Mode 1 (km/s) | Light delay of the pair, mode 0 (min) | Mode 1 (min) |", "|---|---|---|---|---|"]
    g = lambda a, lab, k: rng({n: getattr(a, f"{lab}_mode{k}_{n}_{'kms' if lab == 'v_pair' else 'min'}") for n in QK}, 1)
    return "\n".join(r + [f"| {a.date_utc} | {g(a, 'v_pair', 0)} | {g(a, 'v_pair', 1)} | {g(a, 'delay', 0)} | {g(a, 'delay', 1)} |" for a in day.iloc[::step].itertuples()])


def t_prior():
    return "\n".join(["| Where | Result |", "|---|---|"] + [f"| {a} | {b} |" for a, b in X["prior_art"]])


ENV = {k: v for k, v in globals().items() if not k.startswith("_")}
SLOT = re.compile(r"\{\{(.+?)\}\}", re.S)


def value(slot):
    expr, _, fmt = slot.rpartition("|") if re.search(r"\|[^|()\[\]'\"]*$", slot) else (slot, "", "")
    v = eval(expr.strip(), ENV)  # expressions come from the template files of this folder
    if not fmt:
        return str(v)
    s = format(v, fmt.strip())
    return m(s) if re.match(r"-", s) else s


def parts(doc):
    """Alternating literal text and slot expressions of a template"""
    return SLOT.split(next(p for p in (d / f"{PRE}template_{doc}.txt" for d in TEMPLATE_DIRS) if p.exists()).read_text(encoding="utf-8"))


def render(doc):
    return "".join(s if i % 2 == 0 else value(s) for i, s in enumerate(parts(doc)))


# Numbers that stand outside the slots: (pattern, reason)
STATIC = [
    (r"tic-?415969582|TIC ?415969582|415969582", "target"),
    (r"24029768943643(?:58144|56224)", "Gaia identifiers"),
    (r"2MASS J22490436-1827050|2MASS|ASASSN-V J224904\.36-182705\.8", "catalogue names"),
    (r"\d{4}-\d{2}-\d{2}|29 December 2026", "calendar dates"),
    (r"commit 3e2c4157", "commit of the Skydex repository"),
    (r"Snowstar38|R8116", "name and number of the earlier review"),
    (r"10\.\d{4,5}/[\w./()-]*\w", "DOI"),
    (r"Zenodo \d{8}", "Zenodo record"),
    (r"(?:Kostov|Oddo|Mardling & Aarseth)(?: et al\.)?,? \(?(?:19|20)\d\d\)?|\(2025, table 2\)", "citation"),
    (r"\btable 2\b", "table of Kostov et al. (2025)"),
    (r"1\.7068 d", "period in VSX"),
    (r"Gaia DR\d|DR\d", "data release"),
    (r"BJD(?: TDB)? − 2457000", "time zero point"),
    (r"#[0-9a-f]{6}", "colour"),
    (r"(?:68|95)%", "credible interval"),
    (r"cc-by-4\.0", "licence"),
    (r"^#+ \d+\. ", "section number"),
    (r"χ²", "symbol"),
    (r"\bsections? \d+(?: (?:and|to) \d+)?\b", "cross reference"),
    (r"lightninGod100", "author"),
    (r"rebound==4\.4\.10|emcee==3\.1\.6|h5py==3\.12\.1", "pinned in the run"),
    (r"Python 3\.12|numpy 2\.0\.2|scipy 1\.18\.1|pandas 2\.3\.3", "versions with which the checks were run"),
    (r"python3", "command"),
    (r"\bv\d+\.\d+\b", "version"),
    (r"2020 to 2025|2014 to 2019|From 2020|\b2027 and 2028\b|end of 2028", "years of the data and of the forecast, checked in part 2"),
    (r"fov_arcsec: 60|\"dss2\", \"ps1\"|epoch_mjd: 57936\.375", "Skydex display settings; 57936.375 is J2017.5"),
    (r"R-hat 1\.05(?:, 50| and 50)|limits 1\.05 and 50|limit of 1\.05|limit of 50|below 1\.05|at least 50|reach 50", "convergence limits"),
    (r"[Mm]odes? [01]\b|mode[01]\b", "name of the mode"),
    (r"Sectors 2, 29, 42, 69, 92(?: and|,) 96|Sector (?:2|69)\b|'69'", "TESS sectors, checked in part 2"),
    (r"180°", "mirror of the node"),
    (r"corrector of order 11|16 steps per inner orbit|25 steps per inner orbit, 200 where|scatter of 0\.045|mass \+ 0\.03|every 32nd|floor of 3 km/s", "settings in the fit script and in the checks"),
    (r"± 0\.105 d|above 5 times|0\.005 d|0\.011 d|at least 3 accepted", "selection of the eclipse times and transits"),
    (r"30 minutes|30-minute|errors of 7\.7 min|TESS pixel is 21″", "TESS exposure and pixel; error found when Sector 2 was tried"),
    (r"64 walkers|6,000 steps|first 2,000|2 modes, 1,200 saved steps", "size of the run, checked in part 2"),
    (r"about 0\.075 M☉", "hydrogen-burning limit"),
    (r"0\.8, 1\.0 or 1\.2 M☉", "trial masses, named in the field of the results file"),
    (r"passes 0\.1\b", "limit set in the checks"),
    (r"about 39 and 141°", "limits of the Kozai-Lidov mechanism"),
    (r"up to 8 minutes", "light time across 1 AU"),
    (r"5,000 years are short", "length of the stability test, checked in part 2"),
    (r"^\d+\. (?=[A-Z*])", "list numbers"),
    (r"code 0", "exit code"),
    (r"IAS15", "name of the integrator"),
    (r"--steps 6000 --walkers 64 --thin 5 --workers 8", "command"),
    (r"half cycle / 2|\"gaia_dr4\"", "formula, field name"),
]
NUMBER = re.compile(r"\d[\d,.]*")
