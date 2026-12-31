"""Recompute the headline numbers of gaia-dr4-life-m-dwarf-companion-limits from the bundled tables and check them
against the entry. Front matter and body are checked separately; each number is anchored in its sentence.
Standard library only. Usage: python3 -I verify.py <attachments folder> <entry .md>"""
import csv
import json
import os
import statistics
import sys

att, md = sys.argv[1], sys.argv[2]
text = open(md, encoding="utf-8").read()
assert text.startswith("---\n"), "front matter must open the page"
fm, body = text[4:].split("\n---\n", 1)
norm = lambda s: " ".join(s.split())
FM, BODY = norm(fm), norm(body)
fails = 0


with open(os.path.join(att, "nss_multiple_orbits.csv"), newline="", encoding="utf-8") as _f:
    MULT = {r["source_id"]: r for r in csv.DictReader(_f)}  # DR4 tables not queried at first (correction of 2026-12-31)


def rows(name):
    """The bundled tables hold the DR4 status of 2026-12-16; stars of the two later tables are marked here."""
    with open(os.path.join(att, name), newline="", encoding="utf-8") as f:
        out = list(csv.DictReader(f))
    for r in out:
        if r.get("nss_types") == "" and r["source_id"] in MULT:
            r["nss_types"] = "multiple"
    return out


def check(label, ok, detail):
    global fails
    print(("PASS " if ok else "FAIL ") + label + ": " + detail)
    fails += 0 if ok else 1


FANCH = []  # every front-matter string checked, for the front-matter coverage check


def inf(*p):
    FANCH.extend(norm(x) for x in p)
    return all(norm(x) in FM for x in p)


ANCH = []  # every body string checked, for the coverage check at the end


def inb(*p):
    ANCH.extend(norm(x) for x in p)
    return all(norm(x) in BODY for x in p)


def fmfield(key):
    for line in fm.splitlines():
        if line.startswith(key + ":"):
            return line.split(":", 1)[1].strip()
    return None


T = lambda v: str(v).strip().lower() in ("true", "1")
F = lambda v: float(v) if v not in ("", None) else float("nan")
med = statistics.median

# front-matter type fields and the claim's two sentences
check("claim type and status", fmfield("claim_type") == "null-result" and fmfield("status") == "candidate", "null-result / candidate")
c1 = ("claim: Gaia DR4 epoch astrometry would have detected, with 90% completeness, a dark companion (e up to 0.5, isotropic "
      "orientation) above a median 1.0 M_J at 243 d and 0.51 M_J at 854 d around the 1197 LIFE M-dwarf targets within 20 pc "
      "without a detection above our thresholds (0.52 M_J and at most 0.3 M_J for the 139 within 10 pc).")
c2 = ("None of the 12 vetted detections not already known as DR4 solutions, flagged binaries, blends or pair members, or DR4 nearby-star "
      "accelerators is a new companion with a constrained orbit.")

# sample
life, tg, ls, ns = rows("life_sample.csv"), rows("targets.csv"), rows("limits_summary.csv"), rows("not_searched.csv")
# 10 pc stratum recomputed from the distances (DR4 parallax distance, else LIFE distance; prereg Deviation 3)
dist = {r["source_id"]: F(r["dist_pc_dr4"]) if r["dist_pc_dr4"] != "" else F(r["dist_st_value"]) for r in tg}
for r in ls:
    assert T(r["within10"]) == (dist[r["source_id"]] <= 10), r["source_id"]
w10 = sum(dist[r["source_id"]] <= 10 for r in ls)
check("name and short description", inf("name: Gaia DR4 companion search of 1542 LIFE M dwarfs within 20 pc, with mass limits for 1197",
      "short_description: Gaia DR4 search for unseen companions of the 1542 LIFE target-list M dwarfs within 20 pc, with limits for 1197"), "")
check("sample counts", (len(life), len(tg), len(ls), len(ns), w10) == (1558, 1546, 1542, 4, 213) and len(ls) + len(ns) == len(tg)
      and inb("lists 1558 M dwarfs within 20 pc with G 6-16 and a Gaia DR3 identifier; 1546 have a DR4 source and 1542 have the 20 transits needed.")
      and inf("value: '1542 (LIFE M dwarfs within 20 pc with DR4 epochs)'", "dim: '213 within 10 pc; 4 not searched (fewer than 20 transits)'"),
      f"{len(life)} / {len(tg)} / {len(ls)} searched, {len(ns)} not, {w10} within 10 pc")

# calibration and post hoc history
fin = json.load(open(os.path.join(att, "final.json"), encoding="utf-8"))
old = json.load(open(os.path.join(att, "final_pre_amendment3.json"), encoding="utf-8"))
k0, p1, p2 = fin["K0"], fin["PC1"], fin["PC2_stage1"]
check("K0", (k0["n_controls"], k0["exceed"], k0["max_allowed"], k0["passed"]) == (364, 1, 1, True)
      and inb("1 of 364 control M dwarfs at 20-30 pc exceeds a threshold, the most the pre-registered check allows;",
              "false alarms are therefore bounded at about 1% per star, not zero, and the controls are cleaner (RUWE below 1.4) than the targets.")
      and inf("false alarms up to about 1% per star"), f"{k0['exceed']}/{k0['n_controls']}")
check("PC1", (p1["n"], p1["detected"], p1["P_within10"]) == (48, 48, 46)
      and inb("All 48 targets with a significant orbit at 30-3000 d in DR4's two-body tables are detected, 46 at a period within 10% of DR4's; so are ten more that have one only in the multiple-motion tables, all within 10%."), "48/48, 46")
pm = rows("pc2_models.csv")
n_acc = sum(F(r["z_accjerk_vs_acc"]) <= 3 for r in pm)
n_jrk = sum(F(r["z_accjerk_vs_jrk"]) <= 3 for r in pm)
check("PC2 now and as pre-registered", (p2["agree"], p2["n"], p2["reference_model"], n_jrk, n_acc, len(pm)) == (60, 68, "jrk", 60, 49, 68)
      and inb("For 60 of 68 stars within 10 pc with a significant DR4 acceleration (Gaia Collaboration, Kervella et al. 2026), our acceleration agrees within 3 sigma.",
              "The pre-registered acceleration check failed (49 of 68 agree, against the DR4 acceleration-only model);"),
      f"jrk {n_jrk}/68, acc {n_acc}/68")
era = json.load(open(os.path.join(att, "era_scaling.json"), encoding="utf-8"))
m = [b["median"] for b in era["bins"]]
check("late-era factor and post hoc label", round(min(m), 1) == 1.2 and round(max(m), 1) == 2.0
      and inb("The DR4 scatter of M dwarfs is 1.2-2.0 times larger after 2018.5 (control stars, per G bin), as the pre-registered test found and as Ghavami (2026) reported earlier (2.7 times at G 11-13).",
              "It was replaced, after the results were seen, by one late-era factor per G bin taken from the controls (amendment 3); the superseded run had 283 detections.")
      and old["n_detections"] == 283 and inf("amendment 3 post hoc"), f"{min(m):.3f}-{max(m):.3f}; old run {old['n_detections']}")

# design (sample paragraph)
alpha_tot = fin["alpha"] * fin["N_searched"]
pre = open(os.path.join(att, "prereg.md"), encoding="utf-8").read()
import re
n_amend = len(set(re.findall(r"^## Amendment (\d+)", pre, re.M)) | {"1"} if "\n## Amendments\n1. (" in pre else set())
n_dev = len(re.findall(r"^(?:## |- )Deviation", pre, re.M))
check("design", abs(alpha_tot - 0.025) < 1e-9 and (n_amend, n_dev) == (6, 3)
      and inb("Thresholds come from 100 noise-only simulations per star, pooled by number of transits, with an exponential tail fit, at a false-alarm probability of 0.025 per statistic over all stars.",
              "Design, thresholds, vetting and claim wording were committed before any epoch data were read; six amendments and three deviations are logged in prereg.md.",
              "Each star is judged against its own scatter."),
      f"alpha x N = {alpha_tot:.4f}; amendments {n_amend}, deviations {n_dev}")

# limits
grid = rows("limits_grid.csv")
Pc = sorted([c for c in grid[0] if c.startswith("M90_")], key=lambda c: float(c[4:]))
check("injection grid", len(Pc) == 12 and Pc[0] == "M90_30" and Pc[-1] == "M90_3000"
      and inb("1920 simulated dark companions (12 periods from 30 to 3000 d x 10 masses, 0.3-80 M_J, e up to 0.5)"), f"{len(Pc)} periods")
gnd = {r["source_id"]: r for r in grid}
nd = [r for r in ls if not T(r["detected"])]
nd10 = [r for r in nd if T(r["within10"])]
# the summary columns are the 243 d and 854 d grid columns
eq = lambda x, y: (x == y) or abs(x - y) < 6e-4  # inf = 90% not reached by 80 M_J
same = all(eq(F(r["M90_P243_MJ"]), F(gnd[r["source_id"]]["M90_243"])) and eq(F(r["M90_P854_MJ"]), F(gnd[r["source_id"]]["M90_854"])) for r in nd)
a1, a2 = med([F(r["M90_P243_MJ"]) for r in nd]), med([F(r["M90_P854_MJ"]) for r in nd])
b1, b2 = med([F(r["M90_P243_MJ"]) for r in nd10]), med([F(r["M90_P854_MJ"]) for r in nd10])
check("limits: counts and medians", same and (len(nd), len(nd10)) == (1197, 139) and round(a1, 1) == 1.0 and round(a2, 2) == 0.51
      and round(b1, 2) == 0.52 and b2 <= 0.3 + 1e-6 and inf(c1) and inf("- label: Median M90 at 243 d / 854 d", "value: 1.0 / 0.51 M_J",
      "dim: 'Within 10 pc: 0.52 / at most 0.3 M_J (grid floor); dark companion, e up to 0.5; amendment 3 post hoc'")
      and inb("For the 1197 stars without a detection (66 of them have DR4 non-single-star solutions that we did not detect) the median M90 is 1.0 M_J at 243 d and 0.51 M_J at 854 d (the grid periods); within 10 pc it is 0.52 M_J and the 0.3 M_J grid floor."),
      f"{a1:.3f}/{a2:.3f}; within 10 pc {b1:.3f}/{b2:.3f}")
ok = True
# each series: its label line, then style, then its points line; the label names the stratum the points must match
fl = fm.splitlines()
ser = [(fl[i].split("label:", 1)[1].strip().strip("'"), fl[i + 2]) for i in range(len(fl))
       if fl[i].strip().startswith("- label:") and i + 2 < len(fl) and "points:" in fl[i + 2]]
strata = {"Within 10 pc (139 stars)": nd10, "10-20 pc (1,058 stars)": [r for r in nd if not T(r["within10"])]}
lines = [l for _, l in ser]
ok &= [lab for lab, _ in ser] == list(strata)
for lab, line in ser:
    sel = strata.get(lab, [])
    if not sel:
        ok = False
        continue
    inf("- label: '" + lab + "'", line.strip())
    pts = json.loads(line.split("points:")[1].strip())
    ok &= len(pts) == 12 and len(sel) == int(lab.split("(")[1].split()[0].replace(",", ""))
    for (p, v), c in zip(pts, Pc):
        ok &= abs(med([F(gnd[r["source_id"]][c]) for r in sel]) - v) < 0.0015 and abs(float(c[4:]) - p) < 1
check("plot points are stratum medians", ok and len(lines) == 2, "2 x 12 points")
check("one-year dip", med([F(gnd[r["source_id"]]["M90_370"]) for r in nd]) > med([F(gnd[r["source_id"]]["M90_243"]) for r in nd])
      and inb("Sensitivity drops near a one-year period, where an orbit mimics parallax."), "M90 at 370 d above 243 d")
nop = [r for r in ls if r["dist_pc"] == ""]
infany = sum(any(F(gnd[r["source_id"]][c]) == float("inf") for c in Pc) for r in nd)
infall = sum(all(F(gnd[r["source_id"]][c]) == float("inf") for c in Pc) for r in nd)
tnss = {r["source_id"]: r["nss_types"] for r in tg}
nd_nss = sum(tnss[r["source_id"]] != "" for r in nd)
tbf = {r["source_id"]: T(r["binary_flag"]) for r in tg}
def strat(flag):
    s = [r for r in ls if tbf[r["source_id"]] == flag]
    n_ = [r for r in s if not T(r["detected"])]
    return (round(med([F(r["M90_P243_MJ"]) for r in n_]), 2), round(med([F(r["M90_P854_MJ"]) for r in n_]), 2),
            round(100 * sum(T(r["detected"]) for r in s) / len(s)))
sT, sF = strat(True), strat(False)
check("NSS among non-detections; binary-flag strata", nd_nss == 66 and sT == (1.01, 0.50, 38) and sF == (1.0, 0.51, 11)
      and inb("Stars with and without a LIFE binary flag have the same medians (1.01 / 0.50 and 1.00 / 0.51 M_J); 38% and 11% of them are detected."),
      f"{nd_nss}; flag {sT}, no flag {sF}")
# flag rule (diag/curv_trigger.py): for either statistic, real S >= 0.85 T and >= 10% of the small short-period injections pass
hi = []
for r in nd:
    fr = [F(r[s + "_trigger_frac"]) for s in ("orb", "curv") if F(r["S_" + s + "_over_T"]) >= 0.85 and F(r[s + "_trigger_frac"]) >= 0.1]
    assert T(r["lifted"]) == bool(fr), r["source_id"]
    if fr:
        hi.append(max(fr))
check("sub-threshold signals lift injections", len(hi) == 10 and round(100 * min(hi)) == 10 and round(100 * max(hi)) == 25
      and inb("For 10 stars a real signal just below a threshold lifts 10-25% of the small short-period injections over it, so their short-period completeness is optimistic (flagged in limits_summary.csv)."),
      f"{len(hi)} stars, {min(hi):.3f}-{max(hi):.3f}")
check("limits not reached", (infany, infall) == (8, 3) and inb("Eight stars without a detection do not reach 90% completeness below 80 M_J at some periods (three at any period)."),
      f"{infany} at some period, {infall} at all")
check("caveats", len(nop) == 61 and sum(not T(r["detected"]) for r in nop) == 13
      and inb("Companions are assumed dark, so limits and masses are underestimates for luminous companions.",
              "Injected orbits have e up to 0.5.", "Detected stars get no limits.",
              "Periods beyond the about 5-year DR4 span are poorly constrained.",
              "61 stars (13 without a detection) lack a DR4 parallax and use the LIFE distance; 19 searched stars (6 without a detection) are beyond 20 pc by DR4 parallax."), "61 / 13; five caveat sentences")

# detections and vetting
v = rows("vetting.csv")
vet = lambda r, k: T(r["K2a_pass"]) and T(r["K3_pass"]) and r["K6"] != "FAIL" and (r[k] == "" or F(r[k]) > 0.0027)
nv, nv_w = sum(vet(r, "K2b_p") for r in v), sum(vet(r, "K2b_p_formal") for r in v)
nv_w_non = sum(vet(r, "K2b_p_formal") and r["nss_types"] == "" for r in v)
orbn = [r for r in v if "Orbital" in r["nss_types"] and r["K2b_p"] != ""]
k6 = [r["name"] for r in v if r["K6"] == "FAIL"]
check("detections and vetting", (fin["n_detections"], fin["n_detections_with_nss"], sum(r["nss_types"] != "" for r in v), len(v), nv) == (345, 191, 216, 345, 289)
      and inb("345 stars pass a threshold; 216 have DR4 non-single-star solutions.", "split halves and perspective acceleration from the DR4 radial velocity; 289 pass.")
      and inf("value: '345 (216 in the DR4 tables of orbits, accelerations or multiple motions; corrected 31 December 2026)'", "dim: '289 pass vetting; perspective acceleration explains 10 (Barnard, Kapteyn, Teegarden...)'"),
      f"{fin['n_detections']}, {fin['n_detections_with_nss']}, vetted {nv}")
check("perspective", len(k6) == 10 and any("Barnard" in n for n in k6) and "HD  33793" in k6 and any("Teegarden" in n for n in k6)
      and inb("Perspective acceleration explains 10, among them Barnard's, Kapteyn's and Teegarden's stars."), "10 (Kapteyn's star = HD 33793)")
nf, ns_ = sum(F(r["K2b_p_formal"]) > 0.0027 for r in orbn), sum(F(r["K2b_p"]) > 0.0027 for r in orbn)
check("split halves as pre-registered", (nf, ns_, len(orbn), nv_w, nv_w_non) == (27, 60, 65, 236, 90)
      and inb("The pre-registered split-halves test, with formal errors, passed only 27 of 65 stars with orbits in DR4's two-body tables (236 detections vetted, 90 of them without a DR4 non-single-star solution);"),
      f"formal {nf}/65, scaled {ns_}/65; written rule vetted {nv_w} ({nv_w_non} non-NSS)")
c = rows("candidates.csv")
cs0 = [r for r in c if T(r["vet_scaled"])]  # as of 2026-12-16
cs = [r for r in cs0 if r["source_id"] not in MULT]
full0 = [r for r in cs0 if r["cls"] in ("clean", "unconstrained_fit")]  # the 17 checked in full
full = [r for r in full0 if r["source_id"] not in MULT]
sim = {r["source_id"]: r for r in rows("prior_simbad_status.csv")}
def simbad_mult(sid):  # SIMBAD multiplicity support, as in the quick check (prior_claims.md)
    r = sim[sid]
    return (r["otype"] in ("**", "SB*", "EB*", "El*") or any(t in r["neighbours"] for t in ("(**", "(SB*", "(EB*", "(BD*", "(Pl"))
            or F(r["n_kw_refs_small"] or 0) > 0)
blend = sorted(r["name"] for r in cs if r["cls"] == "flagged_binary_or_blend" and not T(r["binary_flag"]) and T(r["blend_flag"])
               and not simbad_mult(r["source_id"]))
det_nonss = sum(r["nss_types"] == "" for r in rows("detections.csv"))
check("non-NSS detections failing vetting", det_nonss - len(cs) == 30
      and inb("The 30 detections without a DR4 solution that fail vetting were not checked against the literature."), f"{det_nonss} - {len(cs)}")
check("vetted without NSS solution", (len(cs), len(full), len(cs) - len(full), len(cs0), len(full0)) == (99, 12, 87, 122, 17) and inf(c2)
      and sorted(" ".join(r["name"].split()) for r in full0 if r["source_id"] in MULT) == ["L 106-15", "LP 440-17", "LP 716-10", "LSR J1809-0219", "RX J0448.7+1003"]
      and inb("Of the 99 vetted detections without a DR4 non-single-star solution, 12 are not already flagged as binaries, blends, pair members or DR4 nearby-star accelerators. These 12, and five more that do have DR4 solutions (LP 440-17, RX J0448.7+1003, L 106-15, LP 716-10 and LSR J1809-0219), were checked against the literature in full.",
              "The other 87 vetted detections got only a quick check"), f"{len(cs)}, full {len(full)}, quick {len(cs) - len(full)}")
pc = open(os.path.join(att, "prior_claims.md"), encoding="utf-8").read()
tab = [l.split("|") for l in pc.splitlines() if l.startswith("| ") and not l.startswith("| Star")]
verd = {x[1].strip(): x[4].strip() for x in tab}
known = [k for k, x in verd.items() if x.startswith("known")]
susp = [k for k, x in verd.items() if x.startswith("suspected")]
none = sorted(k for k, x in verd.items() if x.startswith("no "))
g250 = [x for x in tab if x[1].strip() == "G 250-34"]
check("G 250-34 known only by acceleration", len(g250) == 1 and "HGCA accelerator (Brandt 2021)" in g250[0][3] and g250[0][4].strip() == "known", "")
check("prior-claim verdicts", (len(verd), len(known), len(susp)) == (17, 12, 2) and sorted(susp) == ["LEHPM 3115", "LP 440-17"] and none == ["G 205-47", "StM 193", "V* V1274 Her"]
      and inb("Of the 17, twelve are known binaries or companion hosts (G 250-34 only through astrometric acceleration, e.g. Brandt 2021);", "LP 440-17 and LEHPM 3115 are suspected binaries; for LP 440-17 DR4 lists a weak 83-d orbit (significance 5.1, eccentricity not measured) with a changing acceleration.", "G 205-47, StM 193 and V1274 Her have no confirmed companion;", "Notes on individual fits are in prior_claims.md.")
      and inf("result: No per-star DR4 detection limits for the LIFE M dwarfs found, except the TRAPPIST-1 entry and the census entry's limits for four known planets. Of the 17 fully checked detections (5 have DR4 solutions, see Correction), 12 are known binaries or companion hosts, 2 are suspected binaries, and 3 (G 205-47, StM 193, V1274 Her) have no confirmed companion."),
      f"{len(known)} known, {len(susp)} suspected, none: {none}")
gec = rows("prior_dr4_gec.csv")
fullids = {x["source_id"] for x in full0}
check("blend-only stars named; DR4 exoplanet table", len(blend) == 6 and all(" ".join(n.split()) in BODY for n in blend)
      and not any(r["source_id"] in fullids for r in gec) and len(gec) == 24
      and inb("Six have only a second DR4 source within 2\" and no literature companion:", "they are not claimed as companions.")
      and inf("- label: New companions value: none claimed dim: 'Unexplained signals: G 205-47, StM 193, V1274 Her (unconstrained orbits), suspected binaries LP 440-17 (DR4 lists a weak orbit) and LEHPM 3115, six possible blends (DR4 lists four as bound pairs) and 9 quick-checked binaries with unmatched orbit fits; false alarms up to about 1% per star'"),
      f"{blend}; GEC rows {len(gec)}, none among the 17")
byn = {r["name"]: r for r in v}
rx, gj = byn["RX J0448.7+1003"], byn["BD+25  3173"]
g1, l3 = byn["G 154-43"], byn["LEHPM 3115"]
def dark_mass_mj(a0, P, mh, plx):  # dark companion mass (M_J) from photocentre a0 (mas), P (d), host mass (M_sun), parallax (mas)
    Py, lo, hi_m = P / 365.25, 1e-7, 50.0
    f = lambda m: (Py ** 2 * (mh + m)) ** (1 / 3) * m / (mh + m) - a0 / plx
    for _ in range(200):
        mid = (lo + hi_m) / 2
        lo, hi_m = (mid, hi_m) if f(mid) < 0 else (lo, mid)
    return lo * 1047.57
tgn = {r["source_id"]: r for r in tg}
def masses(r):
    t_ = tgn[r["source_id"]]
    a = (F(r["a0_mas"]), F(r["P"]), F(t_["m_host"]))
    return dark_mass_mj(*a, F(t_["parallax"])), dark_mass_mj(*a, 1000 / F(t_["dist_st_value"]))
mg, ml = masses(g1), masses(l3)
lp = {r["name"]: r for r in rows("lehpm_plx.csv")}["LEHPM 3115"]
a3 = (F(l3["a0_mas"]), F(l3["P"]), F(tgn[l3["source_id"]]["m_host"]))
m_fit, m_dr4, m_pub = (dark_mass_mj(*a3, F(lp["plx_orbit"])), ml[0], dark_mass_mj(*a3, 57.5))
plx_lo, plx_hi = F(tgn[l3["source_id"]]["parallax"]), F(lp["plx_orbit"])
check("notes on individual fits (prior_claims.md)", round(F(g1["P"])) == 52 and round(F(l3["P"])) == 99
      and round(mg[0]) == 11872 == round(F(g1["m_comp_MJ"])) and mg[1] / 1047.57 > 5
      and round(m_dr4) == 2314 and round(m_dr4 / 1047.57, 1) == 2.2 and round(m_fit / 1047.57, 1) == 1.4 and round(m_pub) == 441
      and (round(plx_lo), round(plx_hi)) == (27, 33) and abs(F(lp["a0_mas"]) - F(l3["a0_mas"])) < 0.01
      and abs(F(lp["plx_orbit"]) - 57.5) > 10 * F(lp["plx_orbit_err_scaled"])
      and [(T(r["vet_written"]), T(r["vet_scaled"])) for r in rows("candidates.csv") if r["source_id"] == l3["source_id"]] == [(False, True)]
      and "Plx=57.5000" in open(os.path.join(att, "prior_vizier_dump.txt"), encoding="utf-8").read()
      and "19.7 yr" in pc and all(norm(x) in norm(pc) for x in (  # notes on individual fits live in prior_claims.md
          "The 52-d fit of G 154-43 (not its known 19.7-yr orbit) would need a dark companion of 11872 M_J, so it is not a physical orbit.",
          "LEHPM 3115's 99-d fit would need a dark companion of 1.4-2.2 M_sun at the parallaxes DR4 and the fit itself give (27-33 mas); the published 57.5 mas (Finch et al. 2018, giving 441 M_J) is inconsistent with the DR4 epochs, which an unresolved companion may have corrupted, so the fit is unreliable (it passes vetting only under the post hoc split-halves rule).")),
      f"G 154-43 {mg[0]:.0f} M_J; LEHPM 3115 {m_dr4:.0f} M_J at {plx_lo:.1f} mas (DR4), {m_fit:.0f} at {plx_hi:.1f} +- {F(lp['plx_orbit_err_scaled']):.1f} mas (fit), {m_pub:.0f} at 57.5 mas")
qb0 = [r for r in cs0 if r["cls"] not in ("clean", "unconstrained_fit") and F(r["P"]) < 1800 and F(r["e"]) < 0.949]
qb = [r for r in qb0 if r["source_id"] not in MULT]
off = sorted(" ".join(r["name"].split()) for r in qb0 if r["source_id"] in MULT and abs(F(MULT[r["source_id"]]["period_d"]) / F(r["P"]) - 1) > 0.1)
fbs = {r["name"]: r for r in cs}["FBS 0444-113B"]
check("quick-checked bounded fits", (len(qb0), len(qb), off) == (15, 7, ["G 165-61", "G 78-28"]) and round(F(fbs["P"])) == 169
      and inb("In all, 7 quick-checked detections have fits with periods below 1800 d and e below 0.95 that were not compared with a published orbit; two with DR4 orbits (G 165-61 and G 78-28) have fits that differ from DR4's by more than 10%.",
              "The other 87 vetted detections got only a quick check (a known binary, blend, pair or DR4 nearby-star acceleration).",
              "That does not exclude an inner companion: for some, the known companion is too wide to give the fitted orbit (e.g. FBS 0444-113B, 169 d, with its companion at 1.5\").",
              "their signals may come from the blend, but DR4 lists four of them (all except L 108-87 and L 159-126) as bound pairs.")
      and inf("six possible blends (DR4 lists four as bound pairs) and 9 quick-checked binaries with unmatched orbit fits"), f"{len(qb)}")
check("recovered periods", round(F(rx["P"])) == 981 and abs(F(rx["P"]) / 983 - 1) < 0.005 and round(F(gj["P"])) == 595
      and abs(F(gj["P"]) / 598.3 - 1) < 0.01 and F(gj["e"]) >= 0.949
      and inb("RX J0448.7+1003 (981 d against a published 983 d; DR4 gives 913 +- 12 d)", "GJ 649 (595 d against the 598-605 d of its radial-velocity planet, which also has an ESA DR4 known-system fit; our e is at the bound)"),
      f"{F(rx['P']):.1f} d, {F(gj['P']):.1f} d (e {F(gj['e']):.2f})")
spans = {r["source_id"]: F(r["span_d"]) for r in ls}
msp = med(list(spans.values()))
check("data span about 5 yr", 4.5 < msp / 365.25 < 5.5 and inb("Periods beyond the about 5-year DR4 span are poorly constrained."), f"median {msp:.0f} d")
check("unconstrained-orbit sentence", inb("G 205-47, StM 193 and V1274 Her have no confirmed companion; their orbits are unconstrained (e at the 0.95 bound, periods beyond each star's data span) and they are not claimed as companions."), "")
for n in ("G 205-47", "StM 193", "V* V1274 Her"):
    r = byn[n]
    span = spans[r["source_id"]]
    check(f"{n} unconstrained", F(r["e"]) >= 0.949 and F(r["P"]) > span and r["nss_types"] == "",
          f"P {F(r['P']):.0f} d (span {span:.0f} d), e {F(r['e']):.2f}, S {F(r['S']):.0f} vs T {F(r['T']):.1f}")

# the correction of 2026-12-31
gone = [r for r in v if r["nss_types"] == "multiple"]
strong = [r for r in MULT.values() if F(r["significance"]) > 20 and 30 < F(r["period_d"]) < 3000]
weak = min(F(r["significance"]) for r in MULT.values())
short = sorted(F(MULT[r["source_id"]]["period_d"]) for r in gone if F(MULT[r["source_id"]]["period_d"]) < 30)
oth = rows("nss_other_tables.csv")
pairs, trend = {r["source_id"] for r in oth if "ResolvedPair" in r["table"]}, {r["source_id"] for r in oth if r["table"] == "NssNonLinearSpectro"}
div = {i for i in pairs if all(r["solution_type"].startswith("Diverse") for r in oth if r["source_id"] == i and "ResolvedPair" in r["table"])}
left = {r["source_id"] for r in v if r["nss_types"] == ""}
bl = [r for r in cs if " ".join(r["name"].split()) in ("UPM J0151+4652", "L 744-10", "LP 846-7", "L 108-87", "L 159-126", "PM J21142-7633")]
check("other DR4 tables", (len(left), len(pairs), len(trend), len(pairs | trend)) == (129, 57, 2, 59) and pairs | trend <= left and len(bl) == 6
      and sum(r["source_id"] in div for r in cs if r not in full) == 14
      and inb("For 14 of the 87, DR4's pair model leaves an acceleration that the visible pair does not explain, which DR4 reads as a likely third body.")
      and sorted(" ".join(r["name"].split()) for r in bl if r["source_id"] not in pairs) == ["L 108-87", "L 159-126"]
      and not pairs & {r["source_id"] for r in full} and all(byn[n]["source_id"] in left - pairs - trend for n in ("G 205-47", "StM 193", "V* V1274 Her"))
      and inb("their signals may come from the blend, but DR4 lists four of them (all except L 108-87 and L 159-126) as bound pairs."),
      f"{len(pairs)} in pairs, {len(trend)} trends, of {len(left)}")
lpq, rxq = next(r for r in MULT.values() if r["name"] == "LP 440-17"), MULT[rx["source_id"]]
check("correction", (len(MULT), len(gone), len(gone) + sum(r["nss_types"] == "" for r in v), sum(tnss[r["source_id"]] == "multiple" for r in nd)) == (44, 25, 154, 6)
      and len(strong) == 14 and sum(not T(tgn[r["source_id"]]["pc1"]) for r in strong) == 10 and all(T(r["detected"]) and abs(F(r["our_period_d"]) / F(r["period_d"]) - 1) < 0.1 for r in strong)
      and round(weak, 1) == 0.7 and (round(short[0]), round(short[-1])) == (1, 18) and (lpq["significance"], lpq["period_d"][:2], int(lpq["flags"]) >> 40 & 1) == ("5.12", "83", 1)
      and (rxq["period_d"][:5], rxq["period_error_d"]) == ("912.9", "11.9")
      and inb("We had not queried all of DR4's non-single-star tables. Those of stars with more than one motion (nss_multiple_orbits and its supplement) list 25 of the 154 detections that we had given as having no DR4 solution, and six stars without a detection (nss_multiple_orbits.csv). The counts below now include them; \"non-single-star solution\" below means an entry in the tables of two-body orbits, accelerations or multiple motions. We also looked up the other 129 detections in DR4's remaining tables: 57 are in those of resolved pairs and two in that of velocity trends (nss_other_tables.csv); G 205-47, StM 193 and V1274 Her, the three without a confirmed companion, are in none of them. The limits, the thresholds and the conclusion are unchanged. Of the orbits with multiple motions, 14 are strong (significance above 20, periods of 30-3000 d); our search had detected all 14 stars, each at a period within 10% of DR4's. The others have lower significance (down to 0.7) or periods of 1-18 d, so a listing does not always explain our signal."),
      f"{len(MULT)} stars, {len(gone)} detections, {len(strong)} strong orbits, weakest {weak}, short periods {short}")

# prior work: every known_check source line, whole (dropping or changing a credit must fail)
src = [l.strip() for l in fm.split("  sources:\n", 1)[1].split("  result:", 1)[0].splitlines()]
check("prior-work credits", len(src) == 11 and all(inf(x) for x in [
    "- Skydex findings and PRs (M dwarf, LIFE, detection limits); Skydex PRs searched by the names of the unexplained signals",
    "- arXiv API title and abstract search (Gaia DR4 with M dwarfs, detection limits, LIFE)",
    "- Skydex entry gaia-dr4-known-planet-hosts-census (RV-constrained 95% upper masses of 0.05-0.16 M_J for GJ 687 c, G 192-15 c, GJ 163 d and GJ 1151 c, all without a detection here; blind search of planet hosts)",
    "- DR4 gaia_exoplanet_candidates for all detections",
    "- Skydex entry trappist-1-gaia-dr4-joint-outer-planet-limits (TRAPPIST-1 is in this sample; different statistics)",
    "- Skydex entries gdr4-mdwarf-astrometric-bd-candidates and gaia-dr4-bd-companions-late-m-hendrik (DR4 searches within 100 pc; their candidates, at 67-98 pc, are outside this sample)",
    "- Gaia Collaboration, Kervella et al. 2026 (arXiv 2612.03619), DR4 dynamics of the stars within 10 pc",
    "- Destriez et al. 2026 (arXiv 2610.31006), GaiaPMEX V, DR3-based detection limits for 50 M-dwarf hosts within 15 pc",
    "- Ghavami 2026 (Zenodo 10.5281/zenodo.25138179), DR4 orbit search of 26,588 stars within 50 pc (36 signals not in DR4 tables; in this sample only GJ 3512 b, none of the 17) and the DR4 error excess of red dwarfs after mid-2018",
    "- 'Skydex companion entries for sample stars (gaia-dr4-fifteen-exoplanet-astrometric-orbits, gj-1128-gaia-dr4-cold-jupiter, lp-368-128-gaia-carmenes-jwst, lp-768-113-b, upm-j1358-2752, elg-25-j103239): all six stars are detected here with DR4 non-single-star solutions, none among the 17'",
    "- For the 17 fully checked detections, SIMBAD and VizieR (CfA mirrors), Gaia DR3, arXiv and the NASA Exoplanet Archive"]), f"{len(src)} lines")
gx = rows("prior_ghavami_xmatch.csv")
cen = {r["object"]: r for r in rows("prior_census_limits.csv")}
nd_ids = {r["source_id"] for r in nd}
okc = sorted(cen) == ["G 192-15 c", "GJ 1151 c", "GJ 163 d", "GJ 687 c"] and all(c["source_id"] in nd_ids for c in cen.values())
lo, hi_ = min(F(c["m2_MJ_95cap"]) for c in cen.values()), max(F(c["m2_MJ_95cap"]) for c in cen.values())
check("Ghavami and census cross-matches", len(gx) == 1 and gx[0]["their_label"] == "GJ 3512 b" and not T(gx[0]["in_full_check"]) and okc
      and (lo, hi_) == (0.05, 0.16), f"Ghavami {[r['name'] for r in gx]}; census {sorted(cen)} {lo}-{hi_} M_J")
st, vh = byn["StM 193"], byn["V* V1274 Her"]
far = [r for r in ls if F(r["dist_pc"]) > 20]
check("notes on strong signals (prior_claims.md); stars beyond 20 pc", round(F(st["S"])) == 869 and round(F(st["T"])) == 41 and round(F(vh["ruwe"])) == 62
      and (len(far), sum(not T(r["detected"]) for r in far)) == (19, 6)
      and norm("StM 193's signal is strong (S 869 against a threshold of 41) and V1274 Her has a DR4 RUWE of 62.") in norm(pc)
      and inb("61 stars (13 without a detection) lack a DR4 parallax and use the LIFE distance; 19 searched stars (6 without a detection) are beyond 20 pc by DR4 parallax."),
      f"S {F(st['S']):.0f}/T {F(st['T']):.0f}, RUWE {F(vh['ruwe']):.1f}; {len(far)} beyond 20 pc")

check("plot title and axes", inf("title: Median M90 of stars without a detection (0.3 M_J is the grid floor, read as at most 0.3)",
      "x_label: Orbital period (d)", "y_label: Companion mass detected at 90% completeness (M_J)", "x_log: true", "y_log: true",
      "export_pill: Median 90% completeness mass vs period, stars without a detection"), "")

# method sentences, tied to the bundled data where they carry a number
scal = open(os.path.join(att, "scaling_issue.md"), encoding="utf-8").read()
check("superseded-fix sentence", "S_orb/n <= 1 for 99% of 1,907 stars" in scal and "T_orb (~41)" in scal
      and inb("The pre-registered fix rescaled each star's errors by its own residuals, which absorbed real signals too: for 99% of stars the orbit statistic could not exceed the number of transits, so stars with fewer than about 41 transits could not be detected by it."), "")
check("model sentences", inb("For each star the DR4 along-scan epochs were searched for an orbit (30-3000 d) and for an acceleration with jerk, using the statistics of the white-dwarf entry gaia-dr4-polluted-white-dwarf-companion-limits.",
      "The pre-registered acceleration check failed (49 of 68 agree, against the DR4 acceleration-only model); it now compares against the DR4 model with jerk, the same model as ours (amendment 4).",
      "its errors are now scaled to the residuals of each half (amendment 6).")
      and "## Amendment 4 (2026-12-16, POST HOC: after the amendment-3 PC2 failure" in pre and "## Amendment 6 (2026-12-16, POST HOC" in pre
      and (Pc[0], Pc[-1]) == ("M90_30", "M90_3000"), f"grid {Pc[0]}-{Pc[-1]}")
gridcols = [c for c in grid[0] if c.startswith("M90_")]
check("injection sentences", len(gridcols) == 12 and inb("were added to its real data and searched with the same rule.",
      "At each period, M90 is the mass at which 90% are detected.", "Per-star limits on the full period grid are in limits_grid.csv.")
      and all(("M50_" + c[4:]) in grid[0] for c in gridcols), f"{len(gridcols)} grid periods")
vt = rows("vetting.csv")
check("file labels", len(vt) == 345 and inf("label: Vetting of all 345 detections", "- path: findings/code/gaia-dr4-life-m-dwarf-companion-limits/nss_multiple_orbits.csv", "label: The 44 sample stars in DR4's tables of multiple solutions (correction)",
      "- path: findings/code/gaia-dr4-life-m-dwarf-companion-limits/nss_other_tables.csv", "label: The 59 other detections in DR4's tables of resolved pairs and velocity trends (correction)", "label: Per-star M90 and M50 on the 30-3000 d period grid",
      "label: Recomputes the headline numbers from the bundled tables"), f"{len(vt)} vetting rows")

import re
src_c = open(os.path.join(att, "code", "search_c.py"), encoding="utf-8").read()
ok_txt = inb("The LIFE target database lists 1558 M dwarfs within 20 pc with G 6-16 and a Gaia DR3 identifier; 1546 have a DR4 source and 1542 have the 20 transits needed.",
              "For every star, 1920 simulated dark companions (12 periods from 30 to 3000 d x 10 masses, 0.3-80 M_J, e up to 0.5) were added to its real data and searched with the same rule.",
              "Vetting used a time-block jackknife, a scan-angle model, split halves and perspective acceleration from the DR4 radial velocity; 289 pass.",
              "twelve are known binaries or companion hosts (G 250-34 only through astrometric acceleration, e.g. Brandt 2021); RX J0448.7+1003 (981 d against a published 983 d; DR4 gives 913 +- 12 d) and GJ 649 (595 d against the 598-605 d of its radial-velocity planet, which also has an ESA DR4 known-system fit; our e is at the bound) are recovered at their known periods.",
              "Six have only a second DR4 source within 2\" and no literature companion: UPM J0151+4652, L 744-10, LP 846-7, L 108-87, L 159-126 and PM J21142-7633; their signals may come from the blend, but DR4 lists four of them (all except L 108-87 and L 159-126) as bound pairs.",
              "differ from DR4's by more than 10%. The 30 detections without a DR4 solution that fail vetting were not checked against the literature. See prior_claims.md.")
check("injected orbits: e uniform 0-0.5, isotropic", "e = rng.uniform(0, 0.5, k)" in src_c and "np.arccos(rng.uniform(-1, 1, k))" in src_c, "search_c.py")
check("remaining sentences", ok_txt and "np.log(30), np.log(3000), 12)" in src_c and "np.log(0.3), np.log(80), 10)" in src_c
      and re.search(r"^ND = 16\s*$", src_c, re.M) is not None and len(gridcols) * 10 * 16 == 1920, "1920 = 12 x 10 x 16")

# coverage: every sentence piece of the body must lie inside a string checked above, so no sentence can change unseen
import re
ev = body.split("## Evidence", 1)[1]
heads = re.findall(r"\*\*[^*]+\*\*", ev)
check("section headings", heads == ["**Correction (31 December 2026).**", "**Sample and search.**", "**Post hoc changes.**", "**Calibration.**", "**Limits.**",
      "**Detections.**", "**Not fully checked.**", "**Caveats.**"] and norm(body).startswith("## Evidence **Correction (31 December 2026).**"), str(len(heads)))
plain = re.sub(r"\*\*[^*]+\*\*", " ", ev)
pieces = [norm(x) for x in re.split(r"(?<=[.;:])\s+", plain) if norm(x)]
miss = [x for x in pieces if not any(x in a for a in ANCH)]
check("every body sentence anchored", not miss, f"{len(pieces)} pieces, {len(miss)} unanchored: " + " | ".join(m[:60] for m in miss[:8]))

bad = []
for l in fl:
    x = l.strip()
    if x.startswith("- ") and not x.startswith("- label:") and not x.startswith("- path:") and x[2:3] not in "'\"[" and ": " in x[2:]:
        bad.append(x[:60])
check("front-matter list items load as text", not bad, f"{len(bad)} mapping-like items: " + " | ".join(bad))

# front matter: whole claim, exact summary-row labels, then every line must lie inside a checked string
claim_lines = []
for i, l in enumerate(fl):
    if l.startswith("claim:"):
        claim_lines = [l[6:]] + [x for x in fl[i + 1:i + 8] if x.startswith("  ") and not x.lstrip().startswith("-")]
        break
claim_txt = norm(" ".join(claim_lines))
labels = [l.split("label:", 1)[1].strip() for l in fl[fl.index("summary_rows:") + 1:fl.index("reproduce:")] if l.startswith("- label:")]
check("claim and summary labels exact", claim_txt == norm(c1[len("claim: "):] + " " + c2)
      and labels == ["Stars searched", "Median M90 at 243 d / 854 d", "Detections", "New companions"], f"{len(labels)} rows")
META = [  # descriptive metadata lines, checked as text
    "id: gaia-dr4-life-m-dwarf-companion-limits", "kind: m-dwarf-astrometric-detection-limits", "moving: false",
    "discoverer: '@lbillings-pixel with Claude (Anthropic)'", "discovered_date: '2026-12-16'", "viewer: data-plot", "viewer_data:", "plot:",
    "mode: scatter", "legend_pos: top-right", "series:", "style: line", "summary_rows:", "reproduce:",
    "command: python3 findings/code/gaia-dr4-life-m-dwarf-companion-limits/verify.py findings/code/gaia-dr4-life-m-dwarf-companion-limits findings/gaia-dr4-life-m-dwarf-companion-limits.md",
    "files:", "- path: findings/code/gaia-dr4-life-m-dwarf-companion-limits/verify.py", "- path: findings/code/gaia-dr4-life-m-dwarf-companion-limits/limits_grid.csv",
    "- path: findings/code/gaia-dr4-life-m-dwarf-companion-limits/vetting.csv",
    "data_inputs: LIFE target database (Menti et al. 2024, arXiv 2410.23892; life_td.star_basic, GAVO TAP); Gaia DR4 EPOCH_ASTROMETRY from the Gaia DataLink service; DR4 gaia_source, nss_two_body_orbit, nss_acceleration_astro, nss_multiple_orbits, nss_resolved_pair (each with its supplement), nss_non_linear_spectro, nss_vim_fl and nearest_stars_dynamics.",
    "credit:", "observed_by: ESA Gaia Mission (DR4)", "measured_by: AI-assisted archival analysis (Claude)", "found_by: '@lbillings-pixel with Claude (Anthropic)'",
    "data:", "survey: Gaia DR4", "release: Gaia DR4 epoch astrometry and non-single-star tables",
    "usage_rules: Public archive data (ESA Gaia Archive); LIFE target database (GAVO)", "known_check:", "date: '2026-12-16'", "sources:",
    "- label: Stars searched", "- label: Detections", "reported_to: not yet", "claim_type: null-result", "status: candidate", "claim: " + claim_txt]
inf(*META)
fmiss = [norm(l) for l in fl if norm(l) and not any(norm(l) in a for a in FANCH)]
check("every front-matter line checked", not fmiss, f"{len(fl)} lines, {len(fmiss)} unchecked: " + " | ".join(m[:50] for m in fmiss[:6]))

print("ALL PASS" if fails == 0 else f"{fails} FAIL")
sys.exit(1 if fails else 0)
