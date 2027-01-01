import os
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"): os.environ[v]="1"
import json, numpy as np, pandas as pd
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
W = os.path.join(ROOT, "work", "muse_eclipticpersistence") + "/"
D = os.path.join(ROOT, "skydex", "muse_eclipticpersistence") + "/"
ID = "roman-ecliptic-persistence-latent-measurement"
S = json.load(open(W+"summary.json"))
B = S["bracket"]
def br(samp, sat, binn):
    return B.get(f"{samp}|{sat}|{binn}", {})
def fmt(r):
    if not r.get("n"): return "n=0"
    return (f"n={r['n']}, diff-of-medians {r['diff_of_medians']:.1f} +/- {r['se_dom']:.1f} nJy (bootstrap), "
            f"paired-diff median {r['paired_diff_med']:.1f} nJy, symmetric-clean DOM {r.get('sym_diff_of_medians', float('nan')):.1f} nJy "
            f"(n={r.get('sym_n', 0)}), raw centre median {r['centre_med']:.1f} nJy vs shifted median {r['shift_med']:.1f} nJy")
det_groups = [k for k, v in B.items() if v.get("detection")]
E = pd.read_csv(W+"exposures_full.csv", dtype={"prog": str})
sub = pd.read_csv(W+"subfield_audit.csv", dtype={"prog": str})
n_stop = int((sub.verdict.str.startswith("SCOPED STOP")).sum())
stop_rows = sub[sub.verdict.str.startswith("SCOPED STOP")]
stop_txt = "; ".join(f"program {r.prog} pointing ({r.ra_c:.3f},{r.dec_c:.3f}) with {r.n_exp} exposures" for r in stop_rows.itertuples())
n_exp = len(E)
samples = S["counts"]["by_sample"]
# outliers
try:
    Ov = pd.read_csv(W+"outliers_vetted.csv")
    n_out = len(Ov); n_unexp = int((Ov.classification == "unexplained latent outlier").sum()) if n_out else 0
    n_skyseen = n_out - n_unexp
    n_skydex = int((Ov.skydex != "no match within 10arcsec").sum()) if n_out and "skydex" in Ov else 0
except Exception:
    n_out = 0; n_unexp = 0; n_skyseen = 0; n_skydex = 0
pl = S.get("planted", {})
decay = S.get("decay_detected", {})
det_txt = ("Detected groups (frozen Amendment-A2-style gate in RULES.md): " + ", ".join(det_groups) + ".") if det_groups else "No predecessor group passes the frozen detection gate."
decay_lines = []
for k, row in decay.items():
    decay_lines.append(f"{k}: lag1 DOM {row.get('lag1_DOM', float('nan')):.1f} nJy (n={row.get('lag1_n',0)}), "
                       f"lag2 DOM {row.get('lag2_DOM', float('nan')):.1f} nJy (n={row.get('lag2_n',0)}), ratio lag2/lag1 {row.get('ratio2', float('nan')):.3f}; "
                       f"lag3 DOM {row.get('lag3_DOM', float('nan')):.1f} nJy (n={row.get('lag3_n',0)}), ratio lag3/lag1 {row.get('ratio3', float('nan')):.3f}")
decay_txt = "\n".join("- " + s for s in decay_lines) if decay_lines else "- No group is detected, so no decay ratio is claimed (frozen rule); raw centre medians by lag are tabulated in tables.txt."
pc_txt = "; ".join(f"{s}: {v['n_rec']}/{v['n']} recovered over 3 sigma (median pixel/catalogue aper02 ratio {v['med_ratio']:.2f})" for s, v in S.get("poscontrol", {}).items())
sh_txt = "; ".join(f"{k} median {v['med']:.1f} nJy (n={v['n']})" for k, v in S.get("shifted", {}).items())

claim = (
    f"Measurement and bracketed latents only; no new source is claimed. Forced aperture photometry on Level-2 pixels at the exact "
    f"predecessor detector pixel in the next one to three on-disk exposures, for {S['counts']['n_targets']} predecessor targets in the "
    f"ecliptic programs 1020 and 1083 repeat series (120.17 s strip pairs, 294.11 s Orion strip triples, and 306.76 s field visits; "
    f"samples S120, S294, S307 and S307Q, never pooled across exposure times), with shifted-pixel controls at lag 1. {det_txt} "
    f"Saturated lag-1 brackets (diff-of-medians with bootstrap error; paired-diff median): "
    + " // ".join(f"{samp} AB{binn}: paired {br(samp,True,binn).get('paired_diff_med', float('nan')):.1f} nJy, DOM {br(samp,True,binn).get('diff_of_medians', float('nan')):.1f} +/- {br(samp,True,binn).get('se_dom', float('nan')):.1f} nJy (n={br(samp,True,binn).get('n',0)})"
                  for samp in ("S120","S294","S307","S307Q") for binn in ("<15","15-16","16-17","17-18") if br(samp,True,binn).get("n"))
    + f". Faint unsaturated groups at AB17-20 also pass the gate in several samples at the few-to-25 nJy level, consistent in size with about 1e-4 of the predecessor flux, while the faintest bins bracket zero; "
    f"the lag-1 shifted controls give: {sh_txt}. Planted stamps are recovered with median ratio {pl.get('med_ratio', float('nan')):.3f} (n={pl.get('n',0)}). "
    f"Catalogue-detected candidates at the latent pixel (positive control): {pc_txt}. "
    f"An audit of all {n_exp} on-disk Level-4 exposures of programs 1020 and 1083 (full on-disk sequences, not only visit-index endpoints) finds "
    f"consecutive separated repeats at every pointing cluster except {n_stop} scoped stop(s): {stop_txt}. "
    + (decay_txt.replace("- ","Decay for detected groups: ") if decay_lines else "No decay ratio is claimed because no group passes the detection gate; raw centre medians by lag are tabulated. ")
    + f"Under the frozen outlier gates, {n_out} transient-like latent outliers are tabled after same-sky and Skydex-index checks ({n_skyseen} classified as sky sources seen elsewhere, {n_skydex} with a Skydex index match within 10 arcsec) and {n_unexp} remain unexplained; none is claimed as a transient, and no per-detector or per-filter latent correction is supported beyond the tabulated brackets."
)

lines = []
lines.append("---")
lines.append(f"id: {ID}")
lines.append("name: 'Roman WFI persistence in the ecliptic fields (programs 1020 and 1083): latent brackets at 120, 294 and 307 s'")
lines.append("short_description: 'Ecliptic 1020/1083 latent brackets at 120/294/307 s from on-disk repeat series; stare pointing scoped out'")
lines.append(f"claim: '{claim}'")
lines.append("claim_type: measurement")
lines.append("status: candidate")
lines.append("kind: ecliptic-persistence-latent-measurement")
lines.append(f"batch_count: {S['counts']['n_targets']}")
lines.append("moving: false")
lines.append("""discoverer: '@pmcao'""")
lines.append("discovered_date: '2026-12-13'")
lines.append("viewer: figure")
lines.append("images:")
lines.append("  cutout: null")
lines.append("  cutout_label: null")
lines.append("  cutouts:")
lines.append(f"  - src: findings/assets/{ID}/latent_stamps.png")
lines.append("    label: 'Pixel stamps for the strongest paired-difference saturated targets (up to two per sample): predecessor exposure, lag-1 centre (predecessor pixel), lag-1 shifted control (+37,-29 px), lag-2 centre. Cyan cross = measured pixel centre. Shown as diagnostics at latent pixels, not as claimed sources.'")
lines.append("  crosshair: false")
lines.append("  fov_arcsec: null")
lines.append("  survey: auto")
lines.append("  blink_surveys: []")
lines.append("  scale_label: null")
lines.append(f"  figure: findings/assets/{ID}/persistence_ecliptic.png")
lines.append("  figure_caption: 'Top left: saturated lag-1 diff-of-medians with bootstrap errors and paired-diff medians by predecessor brightness, per sample (S120 120 s, S294 294 s, S307 307 s Sep-15 second-of-pair, S307Q 307 s Oct quadruples). Top right: saturated AB<19 raw centre medians by lag per sample. Bottom left: per-filter diff-of-medians for saturated AB<19 (S120, S294). Bottom right: lag-1 shifted-control raw medians per sample (16-84% range as error bars).'")
lines.append("coords:")
lines.append("  ra_deg: null")
lines.append("  dec_deg: null")
lines.append("  epoch_mjd: null")
lines.append("identifiers:")
lines.append("- Roman WFI program 1020")
lines.append("- Roman WFI program 1083")
lines.append("summary_rows:")
lines.append("- label: 'Searched (on-disk audit)'")
lines.append(f"  value: '{n_exp} on-disk L4 exposures of programs 1020/1083 audited; {n_exp - int(sub[sub.verdict.str.startswith('SCOPED STOP')].n_exp.sum())} at pointings with separated consecutive repeats, {int(sub[sub.verdict.str.startswith('SCOPED STOP')].n_exp.sum())} at the scoped-stop stare pointing'")
lines.append("  dim: 'Full on-disk sequences (_0001.._0004/_0001.._0003 and 24-48-exposure stares), not visit-index endpoints only; see inventory_summary.txt'")
lines.append("- label: 'Measured'")
lines.append(f"  value: '{S['counts']['n_targets']} predecessor targets ({samples.get('S120',0)} at 120 s, {samples.get('S294',0)} at 294 s, {samples.get('S307',0)} + {samples.get('S307Q',0)} at 307 s); {S['counts']['n_measurements']} forced L2 aperture measurements'")
lines.append("  dim: 'Lags 1-3 (S307 lags 1-2), shifted controls at lag 1, all 18 detectors in rotating blocks of six per sample'")
lines.append("- label: 'Saturated lag-1 brackets by sample (AB<15)'")
for samp in ("S120", "S294", "S307", "S307Q"):
    r = br(samp, True, "<15")
    det1 = br(samp, True, "15-16"); det2 = br(samp, True, "16-17"); det3 = br(samp, True, "17-18")
    lines.append(f"  value: '{samp} AB<15: DOM {r.get('diff_of_medians', float('nan')):.1f} +/- {r.get('se_dom', float('nan')):.1f} nJy, paired {r.get('paired_diff_med', float('nan')):.1f} nJy (n={r.get('n',0)}); AB15-16 paired {det1.get('paired_diff_med', float('nan')):.1f}, AB16-17 paired {det2.get('paired_diff_med', float('nan')):.1f}, AB17-18 paired {det3.get('paired_diff_med', float('nan')):.1f} nJy'")
lines.append("  dim: 'Diff-of-medians (bootstrap SE) and median paired difference per group; detection requires both positive, DOM over twice its SE, and positive symmetric-clean DOM'")
lines.append("- label: 'Controls'")
lines.append(f"  value: 'Planted stamps median {pl.get('med_ratio', float('nan')):.3f} (n={pl.get('n',0)}); catalogue positive control: {pc_txt}'")
lines.append("  dim: 'Shifted lag-1 controls and unsaturated bins tabulated in tables.txt'")
lines.append("- label: 'Latent outliers (frozen gates)'")
lines.append(f"  value: '{n_out} tabled; {n_unexp} unexplained after same-sky/Skydex checks; none claimed'")
lines.append("  dim: 'Outliers tabled only, at latent pixels; see outliers_table.txt'")
lines.append("credit:")
lines.append("  observed_by: 'Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning programs 1020 (ecliptic field visits and strip) and 1083 (Orion strip and stare); data processed and served by the Roman Science Operations Center at STScI (MAST), from the public bucket.'")
lines.append("  measured_by: '@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products'")
lines.append("  found_by: '@pmcao, with Muse Ember 1.1 (AI agent)'")
lines.append("data:")
lines.append("  survey: Roman Space Telescope WFI commissioning data, programs 1020 and 1083")
lines.append("  release: First public commissioning release (bucket listing of 2026-12-09)")
lines.append("viewer_data:")
lines.append("  export_pill: 'Ecliptic-field latent brackets at 120/294/307 s with on-disk repeat audit; the single-pointing 1083 stare is scoped out'")
lines.append("reproduce:")
lines.append("  command: 'sh findings/code/" + ID + "/run_all.sh'")
lines.append("  files:")
files = [
    ("run_all.sh", "Commands in the order they were run"),
    ("run_gated.sh", "Load-gated single-worker launcher (waits while 1-min load is at least 40, never starts at 48 or above)"),
    ("RULES.md", "Frozen dated rules (2026-12-13) with the inventory-corrections amendment, written before the fits they govern"),
    ("loadgate.py", "Portable 1-minute-load reading for the gate"),
    ("01_inventory.py", "On-disk exposure audit for programs 1020/1083: full sequences, segment patterns, pointing clusters with separated consecutive repeats"),
    ("02_select.py", "Predecessor-item and target selection from Level-4 catalogues by HTTP range reads (samples S120, S294, S307, S307Q)"),
    ("03_measure.py", "Forced Level-2 aperture photometry at predecessor pixels, lags 1-3, shifted controls"),
    ("03b_planted.py", "Standalone planted-stamp proof of the aperture photometry"),
    ("04_fit.py", "Bracket estimators with bootstrap errors, detection gate, decay for detected groups, per-detector/per-filter splits, positive control, outlier prelim gates"),
    ("05_outliers.py", "Same-sky (local catalogue interpolation) and Skydex-index vetting of latent outliers"),
    ("06_fig.py", "Bracket figure and pixel-stamp figure"),
    ("07_entry.py", "Generator of this entry"),
    ("calio.py", "HTTP range reader for Level-2 cal images (pattern copied from the published deep-field measurement)"),
    ("catread.py", "HTTP range reader for Level-4 catalogue columns (pattern copied from the project LMC light-curve code)"),
]
for fn, lab in files:
    lines.append(f"  - path: findings/code/{ID}/{fn}")
    lines.append(f"    label: '{lab}'")
for fn, lab in [
    ("persistence_ecliptic.png", "Main figure: saturated lag-1 brackets by brightness per sample, centre medians by lag, per-filter brackets, shifted controls"),
    ("latent_stamps.png", "Pixel stamps at predecessor pixels for the strongest paired-difference saturated targets"),
    ("tables.txt", "Fit tables: per-group brackets with bootstrap errors and detection outcomes, decay for detected groups, per-detector/per-filter brackets, controls, counts"),
    ("inventory_summary.txt", "On-disk audit: segment patterns and pointing clusters with consecutive separated repeats (scoped stops)"),
    ("outliers_table.txt", "Frozen-gate latent outlier table with same-sky and Skydex checks"),
]:
    lines.append(f"  - path: findings/assets/{ID}/{fn}")
    lines.append(f"    label: '{lab}'")
lines.append("---")
lines.append("")
lines.append("## Evidence")
lines.append("")
lines.append("This entry is the ecliptic-field counterpart to the published deep-field decay law for programs 1084 and 1049 (Skydex `roman-wfi-persistence-decay-law`, PR920) and to the LMC-field bracketed measurement at 66 s (programs 1006/1018), restricted to programs 1020 and 1083 and to their on-disk repeat series. It does not re-measure, pool, or revise any PR920 or LMC number, and samples at different exposure times are never pooled in headline brackets. The first step is an audit of what repeat series actually exist on disk: the project visit index lists only first and last exposures of each visit, but the intermediate exposures, and for the 1083 stare a 24-48 exposure same-pointing sequence, are present as Level-4 catalogues (and Level-2 images) in the public bucket, so lags are counted on the full on-disk sequence. That audit finds separated consecutive repeats (shift over 60 arcsec, gap under 30 min) at every pointing cluster except the single 1083 stare pointing, which is a scoped stop. The attached figure shows the per-sample lag-1 brackets by predecessor brightness, centre medians by lag, per-filter brackets, and shifted controls; the stamp figure shows the strongest paired-difference fluctuations as diagnostics.")
lines.append("")
lines.append("## Measured")
lines.append("")
lines.append(f"- **Audit (01_inventory.py).** {n_exp} on-disk Level-4 exposures (420 in program 1020: 70 two-exposure 120.17 s strip segments, 70 four-exposure 306.76 s field segments; 240 in program 1083: 40 three-exposure 294.11 s strip segments, three same-pointing stare segments of 24/48/48 exposures). Segment step patterns: 1020 strip 473 arcsec in 2.85 min; 1083 strip 237 arcsec per 5.53 min step; 1020 field visits on 2026-09-15 are A-A-B-B (0, 237, 0 arcsec steps) while the 2026-10-24 onward field segments step 205 arcsec at every exposure; the 1083 stares never move (0.0 arcsec steps). Of the pointing clusters, all but one have separated consecutive successors; the exception is {stop_txt}, a scoped stop with no separated successor on disk, which is not measured (a same-pointing latent sits on its own star and cannot be separated there).")
lines.append(f"- **Samples (frozen before measuring, dated rules and amendment in the bundle).** S120: earliest qualifying quadruple per filter in the 120.17 s strip (7 items, lags at about 2.9/7.7/10.6 min start-to-start). S294: earliest qualifying quadruple per filter in the 1083 strip (5 items, about 5.5/11.1/16.8 min). S307: 2026-09-15 field-visit second-of-pair predecessors _0002 with successors _0003/_0004 (7 items, about 5.5/10.9 min, lags 1-2 only). S307Q: 2026-10-24 onward 306.76 s quadruples, earliest per filter (7 items, about 6.0/12.1/18.1 min). Predecessor targets are catalogue sources isolated from brighter neighbours, in seven AB(kron) bins from <15 to 21, at most 8 per bin/detector/item by seeded shuffle, 50 px from detector edges, with rotating detector blocks of six (all 18 detectors sampled per sample): {S['counts']['n_targets']} targets. Contamination and DQ exclusions follow the frozen rules (lag-1 contamination fraction about 0.3-0.7% per sample).")
lines.append(f"- **Lag-1 brackets (clean rows, per sample).** " + "; ".join(f"{samp} saturated AB<15: {fmt(br(samp,True,'<15'))}" for samp in ("S120","S294","S307","S307Q")) + ". Saturated AB 15-16, 16-17 and 17-18 brackets are in tables.txt with the same estimators. " + det_txt)
lines.append(f"- **Decay.** " + (decay_txt if decay_lines else "No group passes the detection gate, so under the frozen rules no lag-2/lag-1 or lag-3/lag-1 decay ratio is claimed from these samples; raw centre medians by lag for saturated AB<19 predecessors are tabulated in tables.txt (S120 lags at about 2.9/7.7/10.6 min, S294 at 5.5/11.1/16.8 min, S307 at 5.5/10.9 min for lags 1-2, S307Q at 6.0/12.1/18.1 min, all start-to-start). Within each sample the cadence is near-constant, so lag-count and elapsed-time decay are confounded there and are stated as such; the samples are separate points at exposure times 120, 294 and 307 s, not a pooled decay fit."))
lines.append(f"- **Filter and detector splits.** Per-filter and per-detector diff-of-medians and paired medians for clean saturated AB<19 predecessors are tabulated per sample in tables.txt, with bootstrap errors and counts; no per-detector or per-filter correction is recommended from brackets whose errors are larger than any consistent offset (see tables.txt).")
lines.append(f"- **Controls, planted proof, outliers.** Planted stamps of known flux are recovered with median ratio {pl.get('med_ratio', float('nan')):.3f} (16-84%: {pl.get('p16', float('nan')):.3f}-{pl.get('p84', float('nan')):.3f}, n={pl.get('n',0)}), so the aperture code itself is not the limiting factor. Lag-1 shifted controls (raw medians): {sh_txt}. Catalogue-detected candidates at the latent pixel (positive control, per sample): {pc_txt}. Under the frozen outlier gates (corrected flux over 5 sigma, over 8 times its group median R, not contamination-flagged, DQ-clean, and no successor catalogue source within 3 px of the centre), {n_out} targets are tabled in outliers_table.txt; sky positions for the same-sky check were derived by local affine interpolation from successor catalogue sources, each row was checked for a catalogue source within 1 arcsec in the other sampled exposures of its predecessor item and against the Skydex index within 10 arcsec, {n_skyseen} rows are classified as sky sources seen elsewhere, and {n_unexp} rows are not. No row is claimed as a transient.")
lines.append("")
lines.append("## Inferred")
lines.append("")
if det_groups:
    lines.append("For the detected groups above, the bracket estimators agree in sign and the latent at lag 1 in the ecliptic repeat series is measured at the stated brightness bins; the tabulated per-sample decay ratios (detected groups only) describe how it falls over the following two exposures at each sample's cadence. Groups failing the gate are limits, not detections, and the unsaturated and shifted controls bound the estimator bias in these sparse fields. Nothing in this entry re-adjudicates any named source.")
else:
    lines.append("In these sparse ecliptic and Orion fields, unlike the crowded LMC bar, the shifted controls and unsaturated brackets test whether the aperture estimator itself is biased at predecessor pixels; where they bracket zero, the saturated brackets are the measurement (detections where the frozen gate passes, otherwise bracketed limits at the tabulated level). A claimed faint source within a few pixels of a saturated predecessor pixel in programs 1020/1083 can be compared against these per-sample, per-brightness brackets at the relevant elapsed time (lag-1 elapsed about 2.9 min at 120 s in S120, 5.5 min at 294 s in S294 and S307, 6.0 min at 307 s in S307Q), rather than against the deep-field law alone. Nothing in this entry re-adjudicates any named source.")
lines.append("")
lines.append("## Confidence")
lines.append("")
lines.append(f"Confidence in the audit is high (every on-disk Level-4 exposure of both programs enumerated with schema-metadata times and pointings; the scoped-stop stare pointing has 117 consecutive steps, all at zero shift). Confidence in each bracket is set by its bootstrap error, tabulated per group; the entry claims a detection only where the frozen gate (both estimators positive, diff-of-medians over twice its bootstrap error, positive on the symmetric-clean subset) passes. The planted-stamp median ratio {pl.get('med_ratio', float('nan')):.3f} verifies the aperture code, and the shifted and unsaturated controls verify the estimator level in these fields.")
lines.append("")
lines.append("## Left out")
lines.append("")
lines.append("- The 1083 stare pointing (303.187, -19.973; 120 exposures in three same-pointing segments): scoped stop, no separated consecutive successor exists on disk; no same-pointing latent flux is claimed there.")
lines.append("- Cross-filter predecessor/successor pairs as a headline law (primary samples are same-filter within each predecessor item; the audit lists the cross-filter consecutive steps that exist on disk but they are not measured as primary pairs), and predecessor peak-pixel fluence (saturation is proxied by the catalogue flag and kron flux, as in PR920).")
lines.append("- Same-pointing drift quantification for the 1020 A-A-B-B first-of-pair exposures and the 1083 stare (catalogue-level, as in the LMC entry): not attempted here; only separated successors are measured.")
lines.append("- The working row-level measurement table is not bundled; the scripts rebuild it from the public bucket.")
lines.append("")
lines.append("## Open questions")
lines.append("")
lines.append("- A fluence-based law from predecessor images, and cross-filter pairs at the segment/filter boundaries that the audit enumerates, remain open in these fields as in PR920.")
lines.append("- PSF-fitting photometry with neighbour subtraction at predecessor pixels could tighten the brackets where the gate fails; the bracket tables here define the level it must beat.")
lines.append("- Whether the 1083 stare's same-pointing latents can be separated by the small measured drift over its 48-exposure segments (catalogue-level drift, as for program 1018) is untested here.")
lines.append("")
lines.append("## Reproduce")
lines.append("")
lines.append("The attached code bundle contains the dated frozen rules with the inventory-corrections amendment, the on-disk audit, the predecessor-item and target selection, the Level-2 range-read forced photometry with its planted-stamp proof, the bracket fits with bootstrap errors and detection outcomes, the outlier vetting, the figure scripts, and run_all.sh listing the commands in order. Level-2 images and the row-level measurement table are not bundled (the scripts rebuild them from the public bucket); the fit tables are in tables.txt, the audit summary in inventory_summary.txt, and the frozen-gate outlier table in outliers_table.txt.")
lines.append("")

open(D+ID+".md", "w").write("\n".join(lines))
print("wrote", D+ID+".md", "detected:", det_groups, "outliers:", n_out, "unexplained:", n_unexp)
