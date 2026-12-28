"""Links the numbers in the documents to their sources.

The documents are written from templates (tic190885165_template_*.txt). A slot such as {{R.velocities.K_pair|.2f}} names a value
in the JSON and CSV files of this folder and the way it is printed. The verifier walks through the finished document, reads
what is printed at each slot, and compares it with the source. Numbers outside slots must be listed in STATIC, with a reason."""
import json, math, pathlib, re
import numpy as np, pandas as pd

HERE = pathlib.Path(__file__).resolve().parent
PRE = "tic190885165_"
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


table = lambda n: pd.read_csv(HERE / f"{PRE}{n}.csv")
D, R, X = (js(n) for n in ("diagnostics", "results", "context"))
V, TT, S, FC, LINE = R.velocities, R.timing, R.stability, R.forecast, R.line
PC = js("period_check")  # average outer period against the starting value
RW = PC.reweighted
PRO, RET = D["modes"].prograde, D["modes"].retrograde
gaia = table("gaia_nss_orbit").iloc[0]
events, ecl, vel, loc, prof = (table(n) for n in ("events", "forecast_eclipses", "forecast_velocities", "localization", "node_profile"))
spoc = events[events["product"] == "SPOC"]
SECTORS = sorted(int(s) for s in spoc.sector.unique())
YEAR = {s: int(2000 + (t + 5455) / 365.25) for s, t in spoc.groupby("sector").btjd.mean().items()}
FOUND = prof[prof.ln_posterior.notna()]
BEST_LNP = max(PRO.best_ln_posterior, RET.best_ln_posterior)
within = FOUND[FOUND.ln_posterior > max(BEST_LNP, FOUND.ln_posterior.max()) - 2]
HIGH, LOW = next(Dot(e) for e in FC.turning_points if e["kind"] == "highest"), Dot(FC.turning_points[-1])
HIGH2, LOW2 = (Dot(RW.turning_points[f"{e.kind}_{e.date}"]) for e in (HIGH, LOW))  # with the average period compared with Gaia's
QNAMES = ("lo95", "lo68", "median", "hi68", "hi95")
steps_done = D.n_steps


def m(s):
    return s.replace("-", "−")


def rng(v, d, scale=1.0):
    """Median with its 68% range"""
    a, u, l = (f"{x * scale:.{d}f}" for x in (v["median"], v["hi68"] - v["median"], v["median"] - v["lo68"]))
    return m(a) + (f" ± {u}" if u == l else f" (+{u}/−{l})")


def par(name, mode="combined"):
    return dict(zip(QNAMES, D.combined_quantiles[name] if mode == "combined" else D["modes"][mode]["quantiles"][name]))


def q(name, d, mode="combined"):
    return rng(par(name, mode), d)


def dq(name, d, mode="combined"):
    return rng(R["derived"][mode][name], d)


def trip(name, d, mode="combined"):
    v = par(name, mode)
    return "[" + ", ".join(f"{x:.{d}f}" for x in (v["median"], v["hi68"] - v["median"], v["median"] - v["lo68"])) + "]"


def limits95(v, d):
    return m(f"{v['lo95']:.{d}f}") + " to " + m(f"{v['hi95']:.{d}f}")


def days(e):
    """Error of a date, days"""
    a, b = f"{e.bjd.hi68 - e.bjd.median:.0f}", f"{e.bjd.median - e.bjd.lo68:.0f}"
    return f"± {a}" if a == b else f"+{a}/−{b}"


def offset(n, d=1, mode="combined"):
    r = ecl.set_index("half_cycle").loc[n]
    return rng({k: r[f"offset_{mode}_{k}_min"] for k in QNAMES}, d)


# --- Tables written by code ---
def plot():
    """Mean velocity of the pair against the date, with Gaia's orbit, as YAML"""
    import importlib.util

    sp = importlib.util.spec_from_file_location("checks", HERE / f"{PRE}package_checks.py")
    ck = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(ck)
    r = table("rv").sort_values("btjd")
    g = (r.v1 * V.K_A + r.v2 * V.K_B) / (V.K_A + V.K_B)
    e = V.rms_with / math.sqrt(2)
    out = ['      - label: "APOGEE, mean velocity of the pair"', '        color: "#257de0"', "        style: points", "        points:"]
    out += [f"          - [{t:.1f}, {a:.2f}, {e:.2f}]" for t, a in zip(r.btjd, g)]
    t = np.arange(-1200, -699, 10.0)
    out += ['      - label: "Gaia DR4 orbit, amplitude fitted"', '        color: "#191919"', "        style: line", "        points:"]
    return "\n".join(out + [f"          - [{a:.0f}, {b:.2f}]" for a, b in zip(t, V.gamma + V.K_pair * ck.rv_shape(t))])


def t_convergence():
    r = ["| Parameter | R-hat, prograde | τ, prograde | Steps/τ | R-hat, retrograde | τ, retrograde | Steps/τ |", "|---|---|---|---|---|---|---|"]
    a, b = PRO.kept["params"], RET.kept["params"]
    return "\n".join(r + [f"| {n} | {a[n].split_rhat:.2f} | {a[n].tau:.0f} | {a[n].steps_per_tau:.1f} | {b[n].split_rhat:.2f} | {b[n].tau:.0f} | {b[n].steps_per_tau:.1f} |" for n in a])


def t_modes():
    r = ["| | Prograde mode | Retrograde mode |", "|---|---|---|"]
    row = lambda lab, f: f"| {lab} | {f(PRO)} | {f(RET)} |"
    return "\n".join(r + [
        row("Walkers", lambda x: x.walkers),
        row("Largest split R-hat, kept 1,500 steps", lambda x: f"**{x.kept.max_rhat:.2f}**"), row("Largest autocorrelation time τ, kept steps", lambda x: f"{x.kept.max_tau:.0f}"), row("Steps / τ, kept steps", lambda x: f"**{x.kept.min_steps_per_tau:.1f}**"),
        row("Largest split R-hat, all 3,000 steps", lambda x: f"{x.all.max_rhat:.2f}"), row("Largest τ, all steps", lambda x: f"{x.all.max_tau:.0f}"), row("Steps / τ, all steps", lambda x: f"{x.all.min_steps_per_tau:.1f}"),
        row("Spread of M_C in steps 1 to 500 (M☉)", lambda x: f"{x.spread_of_mc_by_500_steps[0]:.4f}"), row("Spread of M_C in the last 500 steps (M☉)", lambda x: f"{x.spread_of_mc_by_500_steps[-1]:.4f}"),
        row("Best ln(posterior)", lambda x: m(f"{x.best_ln_posterior:.2f}")), row("Converged by our limits", lambda x: "yes" if x.kept.converged else "**no**")])  # fmt: skip


PARAMS = (("Mass of star A (M☉)", "ma", 3, 0), ("Mass of star B (M☉)", "mb", 3, 0), ("Mass of star C (M☉)", "mc", 3, 0), ("Tilt between the orbits (°)", "tilt_deg", 1, 1), ("Direction of the inner orbit's node, `node` (°)", "node", 1, 0),
          ("Inner period at the reference date (d)", "pin", 5, 0), ("Inner inclination (°)", "iin", 1, 0), ("Outer period, starting value (d)", "po", 2, 0), ("Outer eccentricity", "ecc", 3, 0), ("Outer inclination (°)", "iout", 1, 0),
          ("Outer mean longitude at Gaia's periastron date (°)", "mean_long_deg", 1, 0), ("Star C's share of the G light", "beta_G", 4, 0), ("Mean velocity of the system (km/s)", "gamma", 2, 0), ("Extra timing scatter (min)", "jitter_min", 2, 0),
          ("Total mass (M☉)", "m_total", 3, 1), ("Size of the outer orbit (AU)", "a_out_au", 4, 1), ("Size of the inner orbit (R☉)", "a_in_rsun", 2, 1), ("Outer over inner period", "period_ratio", 2, 1),
          ("Velocity semi-amplitude of the pair as a whole (km/s)", "K_pair_kms", 2, 1), ("Velocity semi-amplitude of star C (km/s)", "K_c_kms", 1, 1), ("Light-travel semi-amplitude (s)", "delay_s", 1, 1))  # fmt: skip


def t_posterior():
    r = ["| | Prograde | Retrograde | Both, equal weight |", "|---|---|---|---|"]
    f = lambda n, d, der, md: dq(n, d, md) if der else q(n, d, md)
    return "\n".join(r + [f"| {lab} | {f(n, d, der, 'prograde')} | {f(n, d, der, 'retrograde')} | {'two groups' if n in ('node', 'tilt_deg') else f(n, d, der, 'combined')} |" for lab, n, d, der in PARAMS])


def t_linear():
    r = ["| | Chain, prograde | Curvature, prograde | Chain, retrograde | Curvature, retrograde |", "|---|---|---|---|---|"]
    w = lambda n, md, d: f"{(par(n, md)['hi68'] - par(n, md)['lo68']) / 2:.{d}f}"
    return "\n".join(r + [f"| {lab} | {w(n, 'prograde', d)} | {R.best.prograde.linearised_errors[n]:.{d}f} | {w(n, 'retrograde', d)} | {R.best.retrograde.linearised_errors[n]:.{d}f} |" for lab, n, d in (("Mass of star A (M☉)", "ma", 4), ("Mass of star B (M☉)", "mb", 4), ("Mass of star C (M☉)", "mc", 4), ("Outer period (d)", "po", 2), ("Outer eccentricity", "ecc", 3), ("Outer inclination (°)", "iout", 2), ("Mean velocity (km/s)", "gamma", 2))])


def t_products():
    lab = dict(SPOC="SPOC, 2 min (used in the fit)", FFI="TESS-SPOC full-frame images", QLP="QLP full-frame images")
    r = ["| Light curves | Eclipses | Scatter, constant period (min) | Scatter, with Gaia's orbit (min) | Share of random outer phases that fit as well |", "|---|---|---|---|---|"]
    return "\n".join(r + [f"| {lab[k]} | {TT[k].n} | {TT[k].rms_without:.2f} | {TT[k].rms_with:.2f} | {100 * TT[k].phases_as_good:.0f}% |" for k in lab])


def t_sectors():
    r = ["| Sector | Year | SPOC eclipses | Depth, star A hidden (%) | Depth, star B hidden (%) | Offset of the lost light (″) | Second-best star fits worse by |", "|---|---|---|---|---|---|---|"]
    for s in SECTORS:
        d, l = spoc[spoc.sector == s], loc.set_index("sector").loc[s]
        dep = [f"{100 * x.mean():.2f} ± {100 * x.sem():.2f}" for x in (d.depth[d.primary == 0], d.depth[d.primary == 1])]
        r.append(f"| {s} | {YEAR[s]} | {len(d)} | {dep[0]} | {dep[1]} | {math.hypot(l.east_arcsec, l.north_arcsec):.1f} | {l.runner_up_residual_ratio:.0f} times |")
    return "\n".join(r)


def t_velocities():
    r = ["| Date (JD − 2457000) | Star B (km/s) | Star A (km/s) | Pair as a whole (km/s) |", "|---|---|---|---|"]
    return "\n".join(r + [m(f"| {a.btjd:.3f} | {a.v1:.2f} | {a.v2:.2f} | {(a.v1 * V.K_A + a.v2 * V.K_B) / (V.K_A + V.K_B):.2f} |") for a in table("rv").sort_values("btjd").itertuples()])


def t_eclipses(step):
    r = ["| Half cycle | UTC, about | Hidden star | Constant period, BJD (TDB) | Offset, both modes (min) | Prograde | Retrograde |", "|---|---|---|---|---|---|---|"]
    return "\n".join(r + [f"| {a.half_cycle} | {a.utc_barycentric[:16].replace('T', ' ')} | {a.hidden_star} | {a.constant_period_bjd_tdb:.4f} ± {a.constant_period_err_min / 1440:.4f} | {offset(a.half_cycle)} | {offset(a.half_cycle, 1, 'prograde')} | {offset(a.half_cycle, 1, 'retrograde')} |" for a in ecl.iloc[1::step].itertuples()])


def t_forecast_velocities(step):
    r = ["| Date | Pair as a whole, median and 68% (km/s) | 95% |", "|---|---|---|"]
    f = lambda a: {k: getattr(a, f"v_pair_combined_{k}_kms") for k in QNAMES}
    return "\n".join(r + [f"| {a.date_utc} | {rng(f(a), 1)} | {limits95(f(a), 1)} |" for a in vel.iloc[::step].itertuples()])


def t_profile():
    r = ["| `node` (°) | Tilt between the orbits (°) | Eclipses always visible? | Best ln(posterior) found | M_C there (M☉) |", "|---|---|---|---|---|"]
    out = []
    for a in prof.itertuples():
        if np.isfinite(a.ln_posterior):
            out.append(m(f"| {a.node_deg:.0f} | {a.tilt_deg:.0f} | yes | {a.ln_posterior:.1f} | {a.mc:.3f} |"))
        else:
            out.append(m(f"| {a.node_deg:.0f} | n/a | no start found | n/a | n/a |"))
    return "\n".join(r + out)


def t_prior():
    return "\n".join(["| Where | Result |", "|---|---|"] + [f"| {a} | {b} |" for a, b in X["prior_art"]])


# --- What the search at fixed `node` says about the tilt ---
_pro, _ret = within[within.tilt_deg < 90], within[within.tilt_deg > 90]
_drop = FOUND.ln_posterior.max() - FOUND.ln_posterior.min()
tilt_text_short = f"A separate search finds fits about as good for tilts up to about {_pro.tilt_deg.max():.0f}° and above about {_ret.tilt_deg.min():.0f}°; orbits at right angles fit worse but are not excluded."
tilt_text = m(
    f"**Many tilts fit about as well.** Fits within 2 of the best ln(posterior) exist for tilts up to {_pro.tilt_deg.max():.0f}° and from {_ret.tilt_deg.min():.0f}° upwards. "
    f"The worst value, near a right angle, is {_drop:.1f} below the best: disfavoured, not excluded. "
    f"The best fit of this search, {FOUND.ln_posterior.max():.1f} at a tilt of {FOUND.loc[FOUND.ln_posterior.idxmax()].tilt_deg:.0f}°, is better than the best point of the chain, {BEST_LNP:.1f}. This is a further sign that the chain had not explored the whole solution. "
    f"Star C's mass at these best fits stays between {FOUND.mc.min():.3f} and {FOUND.mc.max():.3f} M☉, so it depends little on the tilt.")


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
    (r"CTOI-190885165\.01|tic-?190885165|TIC ?190885165|190885165", "target"),
    (r"1972599455956632448", "Gaia identifier"),
    (r"2MASS J21442066\+4211363|J21442066\+4211363|LSPM J2144\+4211|WISEA? J214420\.84\+421139\.2|2MASS", "catalogue names"),
    (r"\d{4}-\d{2}-\d{2}|(?:24 )?December 2026", "calendar dates"),
    (r"commit 86fd63c5", "commit of the Skydex repository"),
    (r"(?:doi:|https?://doi\.org/)?10\.\d{4,5}/[\w./()-]*\w", "DOI"),
    (r"Zenodo \d{8}", "Zenodo record"),
    (r"(?:Deshpande|Skinner|Kounkel|Prša|Kunimoto|Canli|Li|Mardling & Aarseth|Boubée|Roberts|Pate)(?: et al\.)?,? \(?(?:24 December )?(?:19|20)\d\d\)?", "citation year"),
    (r"Gaia (?:DR3 and DR4|DR\d)|DR1?[3467]\b", "data release"),
    (r"(?:BJD(?: TDB)?|JD) [−-] 2457000|J2017\.5", "time zero points"),
    (r"#[0-9a-f]{6}", "colour"),
    (r"(?:68|95)%", "credible interval"),
    (r"CC-BY-4\.0|cc-by-4\.0", "licence"),
    (r"^#+ \d+\. ", "section number"),
    (r"χ²", "symbol"),
    (r"\bsections? \d+(?: (?:and|to) \d+)?\b", "cross reference"),
    (r"lightninGod100", "author"),
    (r"rebound==4\.4\.10|emcee==3\.1\.6|REBOUND 4\.4\.10", "pinned in the run"),
    (r"Python 3\.12|numpy 2\.0\.2|scipy 1\.18\.1|pandas 2\.3\.3", "versions with which the checks were run"),
    (r"python3|Python 3", "command"),
    (r"\bv\d+\.\d+\b", "version"),
    (r"2019 to 2024|2011 (?:to|and) 2012|\b2027\b|\b2028\b", "years of the data and of the forecast"),
    (r"fov_arcsec: 60|\"dss2\", \"ps1\"|epoch_mjd: 57936\.375", "Skydex display settings; 57936.375 is J2017.5"),
    (r"R-hat below 1\.05|limit 1\.05|limit of 1\.05|1\.05 and 50|at least 50|limit 50|limit of 50", "convergence limits"),
    (r"248\.50°|0\.78 R☉|1\.25 km/s|WHFast|corrector of order 11|IAS15|40 steps|25 steps|± 8°|± 0\.02|from 84 to 96°|0\.05 to 0\.22 M☉", "settings in the fit script and in the checks"),
    (r"48 walkers|3,000 steps|1,500 steps|last 1,500|first 1,500|24 walkers|every 20th", "size of the run, checked in part 2"),
    (r"about 0\.075 M☉|0\.075", "hydrogen-burning limit"),
    (r"3 and 5 km/s", "limits set in the checks"),
    (r"within 2 of the best|every 10°|\b0° and 180°|0° or 180°|\b0 or 180°|near 0 and 180°", "settings of the profile"),
    (r"180°", "astrometric 180° node ambiguity"),
    (r"about \d+ minutes|up to 8 minutes", "run times; light time across 1 AU"),
    (r"^\d+\. (?=[A-Z*])", "list numbers"),
    (r"code 0", "exit code"),
    (r"--steps 3000 --workers 8", "command"),
    (r"(?<=of )Sector 83", "row of the table of sectors, checked in part 2"),
    (r"two dates in 2011 and nine in 2012", "years of the velocities, checked in part 2"),
    (r"× 10⁻¹¹|half cycle / 2|repeats sections 6 to 10|\"gaia_dr4\"", "unit, formula, cross reference, field name"),
    (r"draws_\d|K_1|sin³", "names and symbols"),
    (r"2-min|2 min", "TESS exposure"),
    (r"TESS pixel is 21″", "TESS pixel size"),
    (r"(?<=node. up to )90°|(?<=node. above )90°", "definition of the modes"),
    (r"prior of 0 (?=± )|prior of 0\b|zero light", "prior in the fit script"),
    (r"J/A[A-Za-z/]+/\d+/\d+", "VizieR table"),
]
NUMBER = re.compile(r"\d[\d,.]*")
