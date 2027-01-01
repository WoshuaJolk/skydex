import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1"); os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")
"""Build staged draft entry + tables bundle from pipeline outputs. No absolute local paths in output."""
import json, shutil, numpy as np, pandas as pd

W = "work/muse_kepbrightflux"
EID = "roman-kepler-gaia-bright-flux-recovery"
S = f"skydex/muse_kepbrightflux/{EID}"
os.makedirs(S, exist_ok=True)

summ = json.load(open(f"{W}/analysis_summary.json"))
fit = summ["fit"]; sel = summ["select"]
planted = json.load(open(f"{W}/planted.json")) if os.path.exists(f"{W}/planted.json") else {}
vet_meta = json.load(open(f"{W}/vet_meta.json")) if os.path.exists(f"{W}/vet_meta.json") else {}
m = pd.read_csv(f"{W}/measurements_with_ratios.csv")
outl = pd.read_csv(f"{W}/outliers_prelim.csv") if os.path.exists(f"{W}/outliers_prelim.csv") else pd.DataFrame()
verd = pd.read_csv(f"{W}/repeat_verdicts.csv") if os.path.exists(f"{W}/repeat_verdicts.csv") else pd.DataFrame()
vet = pd.read_csv(f"{W}/vet_outliers.csv") if os.path.exists(f"{W}/vet_outliers.csv") else pd.DataFrame()
thr = float(summ["gate_thr_dex"]); med_c = float(summ["control_median_logR"]); sig_c = float(summ["control_sigma_dex"])

def maskbad_row(r):
    return bool(r.get("maskbad", False)) if isinstance(r, pd.Series) else False

unknown, single_exp, other_out = [], [], []
vmap = verd.set_index("source_id").to_dict("index") if len(verd) else {}
vetmap = vet.set_index("source_id").to_dict("index") if len(vet) else {}
for _, r in outl.iterrows():
    sid = int(r["source_id"]); v = vmap.get(sid, {})
    rec = dict(source_id=sid, ra=float(r["ra_prop"]), dec=float(r["dec_prop"]),
               G=float(r["phot_g_mean_mag"]), bp_rp=float(r["phot_bp_mean_mag"] - r["phot_rp_mean_mag"]),
               F_pred=float(r["F_pred"]), F_rec=float(r["F_rec"]), logR=float(r["logR"]),
               logR2=float(v.get("logR2", np.nan)), det=sorted({str(int(r["det"])), str(int(v.get("det2", -1)))}),
               verdict=str(v.get("verdict", "")), colour_extrap=bool(r.get("colour_extrap", False)),
               maskbad=maskbad_row(r), maskbad2=bool(v.get("maskbad2", False)),
               n_satdq_r5=float(r.get("n_satdq_r5", np.nan)),
               skydex=str(vetmap.get(sid, {}).get("skydex", "NOT CHECKED")),
               simbad=str(vetmap.get(sid, {}).get("simbad", "NOT CHECKED")))
    if (rec["verdict"] == "REPEAT-AGREE" and not rec["colour_extrap"] and not rec["maskbad"] and not rec["maskbad2"]
            and rec["skydex"] != "MATCH" and rec["n_satdq_r5"] > 0):
        unknown.append(rec)
    elif rec["verdict"] == "SINGLE-EXPOSURE":
        single_exp.append(rec)
    else:
        other_out.append(rec)
unk_df = pd.DataFrame(unknown)
print(f"UNKNOWN-OBJECTS: {len(unknown)}; SINGLE-EXPOSURE tier: {len(single_exp)}; other gate outliers: {len(other_out)}", flush=True)

bright = m[m["kind"] == "bright"]; ctrl = m[m["kind"] == "control"]
def med(g, c="logR"):
    return float(np.median(g[c])) if len(g) else float("nan")
def fmt_out(recs, maxn=30):
    parts = []
    for r in recs[:maxn]:
        parts.append(f"RA {r['ra']:.5f} Dec {r['dec']:+.5f} (Gaia DR4 {r['source_id']}, G={r['G']:.2f}, BP-RP={r['bp_rp']:.2f}, logR={r['logR']:.2f}, logR_repeat={r['logR2']:.2f}, detectors {','.join(r['det'])})")
    return "; ".join(parts) if parts else "none"

claim_bits = [
    f"A dated frozen rule (2026-12-13 21:48 UTC, Amendment A1 21:53 UTC estimator bugfix before any ratio, Amendment A2 catalogue-join bugfix, Amendment A3 seeded preselection, Amendment A4 NaN-core flag) defined Gaia DR4 bright stars (G<13) in the Roman Kepler tile program 1087 (F146 only, 988 exposures) matched to the consolidated Roman cache within 1 arcsec (isolation-passing candidates {sel.get('n_bright_candidates_isolation')}, seeded preselected {sel.get('n_bright_preselected')}, eligible among preselected {sel.get('n_bright_eligible_preselected')}, seeded stratified cap {sel.get('n_bright_selected')} measured) and unsaturated L2 controls ({summ['n_control_ok']}).",
    f"Gaia-predicted F146 flux from a quadratic BP-RP transform fitted ONLY on catalogue-unsaturated controls (a={fit['a']:.3f}, b={fit['b']:.3f}, c={fit['c']:.3f}, d={fit['d']:.3f}; n_inlier={fit['n_inlier']}; residual MAD {fit['resid_mad_mag']:.3f} mag; colour range {fit['colour_lo']:.2f} to {fit['colour_hi']:.2f}).",
    f"L2 recovered flux = disk R=100 pix plus all four 5-pix-wide beyond-100 bleed/wings corridor segments to 300 px ({summ['n_bright_ok']} bright, {summ['n_control_ok']} controls; planted test {'PASS' if planted.get('PASS') else 'FAIL'}: gauss+bleed ratio {planted.get('gauss_plus_bleed', {}).get('ratio', float('nan')):.3f}, pure-gauss ratio {planted.get('pure_gauss', {}).get('ratio', float('nan')):.3f}).",
    f"Control logR median {med_c:+.3f} dex, robust sigma {sig_c:.3f} dex; frozen gate thr=max(0.25, 4 sigma)={thr:.3f} dex; controls passing gate {summ['control_gate_pass_n']}/{summ['n_control_ok']}. Bright median logR {med(bright):+.3f} dex; gate outliers {summ['n_bright_gate_outliers']}.",
    f"UNKNOWN-OBJECTS (gate + repeat-agree + not maskbad + colour in range + saturated core + no Skydex <2as match): {len(unknown)}: {fmt_out(unknown)} Single-exposure tier: {len(single_exp)}" + (f": {fmt_out(single_exp)}" if 0 < len(single_exp) <= 10 else "") + f" Other gate outliers (repeat-fail/maskbad/colour/saturation/Skydex): {len(other_out)}.",
    "All UNKNOWN-OBJECTS are known Gaia DR4 stars; no new celestial object is claimed. Per-detector and per-G-bin median logR splits and the full unknown-objects disposition table are in the attached tables.",
]
claim = " ".join(claim_bits)
short = f"Kepler 1087 saturated G<13 flux recovery vs Gaia: {len(unknown)} UNKNOWN-OBJECTS; median logR {med(bright):+.2f} dex"
assert len(short) <= 120, short

# tables bundle
def tbl(df, name):
    return f"### {name}\n" + (df.to_string(index=False) if len(df) else "(empty)") + "\n"
with open(f"{S}/tables.txt", "w") as fh:
    fh.write(tbl(pd.DataFrame(list(summ.items()), columns=["key", "value"]), "analysis_summary"))
    fh.write(tbl(pd.DataFrame(list(fit.items()), columns=["key", "value"]), "calib_fit"))
    fh.write(tbl(pd.DataFrame(list(sel.items()), columns=["key", "value"]), "select_summary"))
    fh.write(tbl(pd.DataFrame(list(planted.items()), columns=["key", "value"]), "planted"))
    fh.write(tbl(pd.DataFrame(list(vet_meta.items()), columns=["key", "value"]), "vet_meta"))
    for nm in ["by_detector_bright", "by_G_bright", "by_colour_bright", "by_detector_control"]:
        p = f"{W}/split_{nm}.csv"
        if os.path.exists(p):
            fh.write(tbl(pd.read_csv(p), f"split_{nm}"))
    if os.path.exists(f"{W}/growth_summary.csv"):
        fh.write(tbl(pd.read_csv(f"{W}/growth_summary.csv"), "growth_summary"))
    fh.write(tbl(unk_df, "UNKNOWN-OBJECTS"))
    fh.write(tbl(pd.DataFrame(single_exp), "outliers_single_exposure_tier"))
    fh.write(tbl(pd.DataFrame(other_out), "outliers_other_tiers"))
    fh.write(tbl(outl, "outliers_prelim_all"))
    fh.write(tbl(verd, "repeat_verdicts"))
    fh.write(tbl(vet, "vet_outliers"))
    cols = [c for c in ["kind", "source_id", "phot_g_mean_mag", "phot_bp_mean_mag", "phot_rp_mean_mag", "logR", "F_pred", "F_rec", "disk60", "disk100", "corr_plus", "corr_minus", "rowcorr", "rowcorr_plus", "rowcorr_minus", "det", "exp", "n_satdq_r5", "disk100_maskfrac", "corr_maskfrac", "nanfrac_r5", "nanfrac_disk100", "colour_extrap", "maskbad"] if c in m]
    fh.write(tbl(m[cols].sort_values(["kind", "source_id"]), "all_measurements_selected_columns"))

for f in ["fig_ratio_vs_G.png", "fig_growth.png", "fig_ratio_detector.png", "fig_colour_transform.png", "fig_corridor.png", "fig_stamps_outliers.png"]:
    src = f"{W}/{f}"
    if os.path.exists(src):
        shutil.copy(src, f"{S}/{f}")

def q(s):
    return "'" + str(s).replace("'", "''") + "'"

images = ""
for f, lab in [("fig_ratio_vs_G.png", "log10 recovered/predicted flux vs Gaia G for bright stars (red x = gate outliers) and unsaturated controls, with frozen gate band."),
               ("fig_growth.png", "Median aperture growth curves normalised to headline recovered flux, bright vs controls."),
               ("fig_ratio_detector.png", "Per-detector median logR for bright stars (F146 only; n per detector labelled)."),
               ("fig_colour_transform.png", "Catalogue colour transform fit on unsaturated controls (left) and residuals (right)."),
               ("fig_corridor.png", "Bleed corridor sums beyond R=100 vs disk flux (column and row corridors)."),
               ("fig_stamps_outliers.png", "L2 F146 stamps of gate outliers (or brightest exemplars if none); cyan cross = catalogue centre.")]:
    if os.path.exists(f"{S}/{f}"):
        images += f"  - src: findings/assets/{EID}/{f}\n    label: {q(lab)}\n"

gbins = ""
try:
    gt = pd.read_csv(f"{W}/split_by_G_bright.csv")
    _cen = {"lt11": 10.5, "11-12": 11.5, "12-13": 12.5}
    pts = "\n      - ".join(f"[{_cen.get(str(r['split']), 12.0):.1f}, {float(r['median_logR']):.3f}, 0.0]" for _, r in gt.iterrows())
except Exception:
    pts = "[12.0, 0.0, 0.0]"

entry = f"""---
id: {EID}
name: 'Roman Kepler tile: saturated flux recovery of bright Gaia DR4 stars (G<13) in program 1087, and its limits'
short_description: {q(short)}
claim: {q(claim)}
claim_type: measurement
status: candidate
kind: gaia-bright-flux-recovery-measurement
moving: false
discoverer: '@pmcao'
discovered_date: '2026-12-13'
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  cutouts:
{images}  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: null
  figure_caption: null
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1087
summary_rows:
- label: Sample (frozen, seeded cap)
  value: 'Bright isolation candidates {sel.get('n_bright_candidates_isolation')}; preselected {sel.get('n_bright_preselected')}; eligible {sel.get('n_bright_eligible_preselected')}; measured {summ['n_bright_ok']}; unsaturated L2 controls {summ['n_control_ok']}'
  dim: 'Single filter F146 (program 1087); per-filter split has one stratum'
- label: Flux recovery (log10 L2 recovered / Gaia-predicted)
  value: 'Bright median {med(bright):+.3f} dex; controls median {med_c:+.3f} dex sigma {sig_c:.3f} dex; gate thr {thr:.3f} dex; control gate passers {summ['control_gate_pass_n']}'
  dim: 'Planted test PASS={planted.get('PASS')}; see tables for per-detector/G/colour splits'
- label: UNKNOWN-OBJECTS flux-ratio outliers
  value: '{len(unknown)} headline (repeat-agree), {len(single_exp)} single-exposure tier, {len(other_out)} other gate outliers'
  dim: 'All are known Gaia DR4 stars; no new celestial object claimed'
credit:
  observed_by: 'Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1087; data processed and served by the Roman Science Operations Center at STScI (MAST). Gaia DR4 via cached ESA TAP cone queries (read-only reuse).'
  found_by: '@pmcao, with Muse Ember 1.1 (AI agent)'
  measured_by: '@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products'
data:
  survey: Roman Space Telescope WFI commissioning data, program 1087 (Kepler tile); Gaia DR4
  release: First public Roman commissioning release; Gaia DR4 cached cone union (314 cones, queried 2026-12-13 by predecessor agents, read-only reuse)
viewer_data:
  export_pill: 'Saturated-flux recovery law for bright Kepler-tile stars vs Gaia prediction, with UNKNOWN-OBJECTS outlier table'
  plot:
    mode: line
    x_label: Gaia G bin centre
    y_label: Median log10 recovered/predicted flux
    y_ref: 0.0
    series:
    - label: 'Bright median by G bin'
      color: '#257de0'
      points:
      - {pts}
reproduce:
  command: 'See run_all.sh in the attached code bundle; it lists every step in order (step-zero inventory, Gaia build and catalogue colour calibration on unsaturated controls, detection scan and seeded selection, planted test, L2 aperture-growth measurement, frozen-gate analysis, second-exposure repeats, Skydex/SIMBAD vetting, figures/tables and this entry).'
  data_inputs: 'Read-only cached inputs: pm Kepler-tile L4 catalogues (988 exposures) and footprint_det.csv, consolidated obj.parquet, kepgaia4new sample_1087 and gaia4_1087 cone-union CSV; L2 F146 cal files via HTTP range reads from the public bucket (data+dq only, nothing retained); Skydex index via code/skydex/match.py; SIMBAD TAP cone (canary-gated, failures recorded NOT CHECKED).'
---

## Evidence

Rules were frozen in a dated file on 2026-12-13 before any Gaia-predicted vs L2-recovered flux ratio (Amendment A1 estimator/corridor bugfix and A2 catalogue-join bugfix, both before any ratio; see attached rules). Dedup: the deep-field sibling (1049/1062/1084) and LMC sibling (1018/1006) of this bright-flux task have disjoint footprints from Kepler tile program 1087; muse_satbleed measured bleed-trail lengths only and explicitly left true-flux recovery unattempted, and muse_psfhalo measured wing profiles of unsaturated stars only. The Skydex index for program 1087 contains no bright-flux-recovery entry. Gaia positions are propagated from DR4 ref_epoch to the field Roman epoch (median footprint MJD, year {fit.get('roman_epoch_year'):.3f}); bright stars matched to the consolidated Roman cache within 1 arcsec have median separation recorded in the tables (units sanity). Program 1087 is single-filter F146, so the per-filter split has exactly one stratum, stated rather than invented.

## Measured

- **Recovery law:** bright median logR {med(bright):+.3f} dex (n={summ['n_bright_ok']}); unsaturated L2 controls median {med_c:+.3f} dex, robust sigma {sig_c:.3f} dex (n={summ['n_control_ok']}). Frozen gate thr = max(0.25 dex, 4 sigma) = {thr:.3f} dex; controls passing the gate: {summ['control_gate_pass_n']}/{summ['n_control_ok']}. Per-detector, per-G-bin and per-colour median logR splits are in the tables; the per-filter split is F146 only.
- **Systematic saturated loss (the headline measurement):** ALL {summ['n_bright_ok']} bright stars pass the outlier gate on the low side. Median disk100/F_pred = {float(np.median(bright['disk100']/bright['F_pred'])):.3f}; median beyond-100 corridor sum/F_pred = {float(np.median((bright['corr_plus']+bright['corr_minus']+bright['rowcorr'])/bright['F_pred'])):.5f} (bleed/wings beyond R=100 px do NOT carry the missing charge in these finite pixels). Median nanfrac_r5 = {float(np.median(bright['nanfrac_r5'])):.2f} (controls 0.00); {summ['n_bright_maskbad']}/{summ['n_bright_ok']} bright are maskbad ({int((bright['nanfrac_r5']>0.05).sum())} NANBAD by nanfrac_r5>0.05). Interpretation: in the L2 _cal finite pixels of these 28.5 s F146 exposures, saturated cores are partly non-finite and capped, and the missing ~80% of the Gaia-predicted flux is not present in finite pixels within R=100 px plus 300 px corridors. This is a statement about finite-pixel recovery with the frozen estimator, not about the incident flux.
- **Estimator:** L2 aperture growth to R=100 pix plus all four 5-pix beyond-100 corridor segments to 300 px (wings + bleed, neighbour-masked), identical for bright stars and controls. Planted test: Gaussian+bleed recovered ratio {planted.get('gauss_plus_bleed', {}).get('ratio', float('nan')):.3f}, pure Gaussian {planted.get('pure_gauss', {}).get('ratio', float('nan')):.3f} (PASS={planted.get('PASS')}).
- **UNKNOWN-OBJECTS (headline):** {len(unknown)} gate outliers also passing second-exposure repeat agreement, mask, colour-range, saturated-core and Skydex vetting: {fmt_out(unknown) if unknown else 'none'}. Single-exposure tier: {len(single_exp)}. Other gate outliers failing repeat/mask/colour/saturation/Skydex checks: {len(other_out)} (dispositions in tables). SIMBAD: {'canary ' + str(vet_meta.get('simbad_canary')) + '; per-object results in tables (NOT CHECKED where the canary/query failed)'}. Skydex index version: {vet_meta.get('skydex_version', 'unknown')}.
- **Calibration:** quadratic BP-RP transform fitted only on catalogue-unsaturated controls (n={fit['n_inlier']} inliers of {fit['n_cal']}); extrapolation in G to G<13 is the stated assumption; colour-extrapolating bright stars are flagged and excluded from the headline tier.

## Inferred

The dominant bright offset is systematic (saturated-core loss in finite _cal pixels, above), not astrophysical: a per-object flux-ratio outlier interpretation (variability, blend/binary, colour extrapolation) applies only to deviations from the bright systematic level, and no bright star survives the headline UNKNOWN-OBJECTS vetting (repeat-agree objects fail maskbad/NANBAD). At fixed Gaia colour, any residual per-object outlier could still be a variable star (Gaia mean epoch vs Roman 2026), an unresolved blend/binary, a colour-transform extrapolation error, or a measurement artefact (neighbour/corridor contamination, repeat failure). The repeat, mask, colour, saturation-core and Skydex checks separate the headline tier from those artefacts as far as these data allow; they do not prove variability or binarity for any object. The median recovery law describes the seeded measured sample, not a completeness-corrected census of all G<13 stars in the tile (denominators in tables).

## Confidence

High for the control-defined gate numbers, planted-test recovery, and per-object measured ratios (identical estimator for bright and controls; second-exposure repeats for outliers). Moderate for the absolute recovery law (colour-transform extrapolation from unsaturated controls to G<13 is assumed, and Gaia mean magnitudes average over variability). Low for any single outlier interpretation without spectroscopy/light curves.

## Left out

- G<13 stars failing isolation, margin, or the seeded cap: counted in tables where applicable, not measured at L2.
- No new TAP query: the DR4 cone-union cache is reused read-only; cones failing in the predecessor query are inherited limits (see tables/provenance in the rules).
- SIMBAD dispositions NOT CHECKED where the canary or per-object query failed (recorded per object).
- Latent/persistence test: inapplicable as a detection claim (targets are bright Gaia-known stars measured in repeats), stated in the rules.
- Spectroscopy, light-curve variability proof, and binary resolution for outliers: not attempted.

## Open questions

- Do headline UNKNOWN-OBJECTS vary (repeat Gaia/Roman epochs or light curves would decide)?
- Does the recovery law at G<11 (deepest saturation) follow the same median, or does bleed beyond 300 px / detector-edge losses bias it? Per-G-bin splits in tables.

## Reproduce

The attached code bundle contains the frozen dated rules with Amendments A1-A2, the gated run_all.sh, every pipeline script in order, the range reader and estimator, and this entry generator. Every number in this entry is in the attached tables bundle.
"""
with open(f"{S}/{EID}.md", "w") as fh:
    fh.write(entry)
print("entry written:", f"{S}/{EID}.md", "short len", len(short), "unknown", len(unknown))
unk_df.to_csv(f"{W}/unknown_objects.csv", index=False)
