#!/usr/bin/env python3
"""Build tables bundle + Skydex draft entry for muse_eclipticpsfspatial from
measured tables. Numbers read from tables, not transcribed. Run from root
after 03_measure.py and 04_figures.py."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import json, shutil
import numpy as np
import pandas as pd
WORK = "work/muse_eclipticpsfspatial"
ID = "roman-ecliptic-1020-1083-psf-spatial-variation-measurement"
DEST = f"skydex/muse_eclipticpsfspatial/{ID}"

def rd(name, **kw):
    p = f"{WORK}/{name}"
    if not (os.path.exists(p) and os.path.getsize(p) > 0): return pd.DataFrame()
    try:
        return pd.read_csv(p, **kw)
    except pd.errors.EmptyDataError:
        return pd.DataFrame()
amps = rd("amplitudes.csv"); scales = rd("structure_scales.csv"); controls = rd("controls.csv")
pooled = rd("controls_pooled.csv", dtype={"control": str, "stat": str})
audit = rd("subfield_audit.csv"); outliers = rd("outliers.csv")
repeat = rd("repeat_pointing.csv")
def txt(name):
    p = f"{WORK}/{name}"
    return open(p).read() if os.path.exists(p) else ""
summary_txt, load_log, rules_txt, inv_txt = txt("summary_numbers.txt"), txt("load_log.txt"), txt("RULES.md"), txt("inventory.txt")
sel_txt = txt("selected_exposures.txt")
nexp_total = len([l for l in sel_txt.splitlines() if l.strip()])

def pooled_val(control, stat):
    if not len(pooled): return np.nan
    r = pooled[(pooled.control == control) & (pooled.stat == stat)]
    return float(r["value"].iloc[0]) if len(r) else np.nan
def cmed(name, col):
    c = controls[controls.control == name] if len(controls) else controls
    return float(c[col].median()) if len(c) else np.nan
def cn(name):
    return int((controls.control == name).sum()) if len(controls) else 0
def prog_cells(prog):
    if not len(amps): return amps
    return amps[amps.subfield.astype(str).str.startswith(prog + "_")]
def scramble_med(prog, stat):
    # median across measured subfields of this program of per-subfield scramble medians
    vals = []
    if len(pooled) and len(audit):
        for s in audit[audit.status == "MEASURED"].subfield.astype(str):
            if s.startswith(prog + "_"):
                v = pooled_val(f"C3_scramble_{s}", stat)
                if np.isfinite(v): vals.append(v)
    return (float(np.median(vals)), float(np.std(vals))) if vals else (np.nan, np.nan)
def verdict(real, scr_med, scr_sd):
    if not (np.isfinite(real) and np.isfinite(scr_med)): return "not measured"
    if real > scr_med + 2 * (scr_sd if np.isfinite(scr_sd) else 0.0): return "exceeds the scramble spread"
    return "is at or within the scramble level (binding test; no detection claimed for that program/quantity)"

# ---- bundle ----
parts = []
parts.append("### inventory.txt (bucket key listing only)\n" + inv_txt)
parts.append("### selected_exposures.txt (frozen F158 subsample)\n" + sel_txt)
parts.append("### slim_schema_log.txt\n" + txt("slim_schema_log.txt"))
parts.append("### slim_log.txt\n" + txt("slim_log.txt"))
parts.append("### load_log.txt\n" + load_log)
parts.append("### summary_numbers.txt\n" + summary_txt)
parts.append("### subfield_audit.csv (per-subfield counts and MEASURED/NOT_MEASURED status)\n" + audit.to_csv(index=False) if len(audit) else "### subfield_audit.csv\n(empty)")
parts.append("### amplitudes.csv (per subfield/detector, 4x4 bins n>=20)\n" + amps.to_csv(index=False) if len(amps) else "### amplitudes.csv\n(empty: no cell reaches frozen threshold)")
parts.append("### structure_scales.csv\n" + scales.to_csv(index=False) if len(scales) else "### structure_scales.csv\n(empty)")
parts.append("### variogram.csv\n" + rd("variogram.csv").to_csv(index=False))
parts.append("### controls.csv (C1 exposure halves, C2 bright/faint, per subfield/detector)\n" + controls.to_csv(index=False) if len(controls) else "### controls.csv\n(empty)")
parts.append("### controls_pooled.csv (C1/C2 pooled medians, per-subfield scramble, planted slopes)\n" + pooled.to_csv(index=False) if len(pooled) else "### controls_pooled.csv\n(empty)")
parts.append("### repeat_pointing.csv (C5, 1020_A030B030 vs 1020_A040B030 per detector)\n" + repeat.to_csv(index=False) if len(repeat) else "### repeat_pointing.csv\n(empty)")
parts.append("### detector_reference.csv\n" + rd("detector_reference.csv").to_csv(index=False))
parts.append("### outliers.csv (frozen gate passes)\n" + outliers.to_csv(index=False) if len(outliers) else f"### outliers.csv\nexcluded from staging: {len(outliers)} bins pass the frozen gate (see RULES.md); full 4x4 bin table rebuilt by run_all.sh (bins4.csv in work folder)")
parts.append("### RULES.md (frozen 2026-12-13)\n" + rules_txt)
os.makedirs(DEST, exist_ok=True)
with open(f"{DEST}/tables_bundle.txt", "w") as fh: fh.write("\n\n".join(parts) + "\n")
for f in ("fig_amplitudes.png", "fig_maps.png"):
    if os.path.exists(f"{WORK}/{f}"): shutil.copy(f"{WORK}/{f}", f"{DEST}/{f}")
os.makedirs(f"{DEST}/code", exist_ok=True)

# ---- headline ----
n_sub = int(len(audit)) if len(audit) else 0
meas_subs = audit[audit.status == "MEASURED"].subfield.astype(str).tolist() if len(audit) else []
notmeas_subs = audit[audit.status == "NOT_MEASURED"].subfield.astype(str).tolist() if len(audit) else []
prim_line = [l for l in summary_txt.splitlines() if l.startswith("primary rows:")]
n_prim_line = prim_line[0] if prim_line else ""
prog_info = {}
for prog in ("1020", "1083"):
    g = prog_cells(prog)
    if len(g):
        # per-subfield binding scramble verdicts (real subfield median vs scramble median+2sd across 10 seeds)
        nf = ne = ns = 0
        for s, gs in g.groupby("subfield"):
            sf = pooled_val(f"C3_scramble_{s}", "median_A_fwhm_scramble"); sfs = pooled_val(f"C3_scramble_{s}", "sd_A_fwhm_scramble")
            se = pooled_val(f"C3_scramble_{s}", "median_A_e_scramble"); ses = pooled_val(f"C3_scramble_{s}", "sd_A_e_scramble")
            if np.isfinite(sf) and np.isfinite(se):
                ns += 1
                nf += int(float(gs.A_fwhm.median()) > sf + 2 * (sfs if np.isfinite(sfs) else 0.0))
                ne += int(float(gs.A_e.median()) > se + 2 * (ses if np.isfinite(ses) else 0.0))
        prog_info[prog] = dict(ncells=len(g), afo=float(g.A_fwhm.median()), afs=float(g.A_fwhm_sig.median()),
            aeo=float(g.A_e.median()), aes=float(g.A_e_sig.median()),
            vf=f"exceeds the scramble spread in {nf} of {ns} measured subfields",
            ve=f"exceeds the scramble spread in {ne} of {ns} measured subfields")
    else:
        prog_info[prog] = dict(ncells=0)
def plant_med(prefix):
    vals = [pooled_val(c, s) for c, s in zip(pooled.control, pooled.stat)] if len(pooled) else []
    sel = pooled[pooled.stat.str.startswith(prefix)] if len(pooled) else pooled
    return float(sel.value.median()) if len(sel) else np.nan
plant_df, plant_e1, plant_e2 = plant_med("slope_df_"), plant_med("slope_de1_"), plant_med("slope_de2_")
audit_lines = []
if len(audit):
    for _, r in audit.iterrows():
        audit_lines.append(f"{r.subfield}: {int(r.n_exp_selected)} exposures, {int(r.n_primary)} primary rows, {int(r.n_dets_measured)}/18 detectors measured -> {r.status}")
scale_meas = []
if len(scales):
    m = scales[scales.structure_scale.astype(str) != "NOT_MEASURED"]
    for _, r in m.iterrows(): scale_meas.append(f"{r.subfield} {r.quantity}: {r.structure_scale} (grid {r.grid}, {int(r.n_dets_qual)} dets)")
n_notmeas_scale = int((scales.structure_scale.astype(str) == "NOT_MEASURED").sum()) if len(scales) else 0

claim_parts = [f"Measurement, not a candidate list. Per-detector spatial maps of the Roman WFI PSF in the ecliptic "
 f"programs 1020 and 1083 (F158) from Level-4 catalogue shapes for bright isolated stars (AB 17.5-21.0, S/N>50, "
 f"neighbour beyond 1 arcsec), {nexp_total} frozenly selected exposures across 29 subfield pointings and all 18 detectors. "
 f"Of the 29 subfields, {len(meas_subs)} reach the frozen 4x4 amplitude thresholds in at least one detector "
 f"({len(amps)} subfield-detector cells measured); the remaining subfields are stated NOT_MEASURED scoped stops with counts in the bundle."]
for prog in ("1020", "1083"):
    pi = prog_info[prog]
    if pi.get("ncells"):
        claim_parts.append(f"Program {prog} ({pi['ncells']} cells): noise-debiased relative-FWHM amplitude about {pi['afs']:.3f} and "
         f"ellipticity-vector amplitude about {pi['aes']:.3f} (detector medians); against the binding scramble test the FWHM "
         f"amplitude {pi['vf']} and the ellipticity amplitude {pi['ve']}.")
    else:
        claim_parts.append(f"Program {prog}: no subfield-detector cell reaches the frozen amplitude thresholds, so no spatial amplitude is claimed for this program.")
claim_parts.append(f"{len(outliers)} bins pass the frozen outlier gate. This is the ecliptic companion to the deep-field, bulge and M13 spatial variation measurements; no source is claimed.")
claim = " ".join(claim_parts)

def q(s): return json.dumps(str(s), ensure_ascii=True)
def prog_row(prog):
    pi = prog_info[prog]
    if pi.get("ncells"):
        return (f"A_fwhm obs {pi['afo']:.4f}, signal diagnostic {pi['afs']:.4f}; A_e obs {pi['aeo']:.4f}, signal {pi['aes']:.4f}",
                "Detector medians over measured subfield-detector cells; scramble verdict in Measured")
    return ("no cell reaches frozen thresholds", "Scoped stop for this program at the frozen thresholds; counts in bundle")
pr1020_v, pr1020_d = prog_row("1020"); pr1083_v, pr1083_d = prog_row("1083")
front = f"""---
id: {ID}
name: {q('Roman PSF spatial variation maps in the ecliptic programs 1020/1083: per-subfield FWHM and ellipticity maps with scoped stops')}
batch_count: 522
short_description: {q('Per-subfield PSF FWHM/ellipticity maps for ecliptic Roman programs 1020/1083 (F158)')}
claim: {q(claim)}
claim_type: measurement
status: candidate
kind: psf-spatial-variation-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutouts:
  - src: findings/assets/{ID}/fig_maps.png
    label: {q('Example per-detector variation maps. Left: relative FWHM deviation from the detector median. Right: detector-frame ellipticity-vector deviation magnitude. Display cell is the largest-A_e_sig measured cell in each program (a display choice): 4x4 bins, F158.')}
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{ID}/fig_amplitudes.png
  figure_caption: {q('Observed per-subfield-detector variation amplitudes (4x4 bins) against the analytic noise-only floor (Monte Carlo, 2000 draws), coloured by program. Left: relative FWHM amplitude. Right: detector-frame ellipticity-vector amplitude. X marks are program medians over measured cells.')}
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI programs 1020 and 1083 (ecliptic stares/strips), F158, 29 subfield pointings
- Ecliptic companion to roman-commissioning-psf-spatial-variation-measurement (programs 1018/1049/1062 only), roman-commissioning-bulge-psf-spatial-variation-measurement (1054 only) and roman-m13-1055-psf-spatial-variation-measurement (1055 only); none of those covers 1020/1083
- Distinct from PR922 roman-commissioning-psf-shape-census-ellipticity (per-star ellipticity census and per-detector locus; no FWHM maps, no subfield maps, no smoothness scale, no spatial replication controls, and no 1020/1083)
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning programs 1020 and 1083 (ecliptic), public products via STScI MAST; on-disk slim L4 catalogue products built by this pipeline from the public bucket (shape columns only, HTTP-range reads)"
reproduce:
  command: "sh findings/code/{ID}/run_all.sh"
  files:
  - path: findings/code/{ID}/run_all.sh
    label: "Gated pipeline in order (load gate, inventory, slim build, measurement, figures, entry build)"
  - path: findings/code/{ID}/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/{ID}/01_inventory.py
    label: "Public bucket L4 key/size inventory for programs 1020/1083 (counts only)"
  - path: findings/code/{ID}/02_build_slim.py
    label: "Frozen F158 per-subfield exposure selection; HTTP-range shape-column reads to on-disk slim parquet"
  - path: findings/code/{ID}/03_measure.py
    label: "Frozen spatial measurement: subfield audit, bin maps, amplitudes with noise Monte Carlo, variograms, controls C1-C5, outlier gate"
  - path: findings/code/{ID}/04_figures.py
    label: "Amplitude-vs-noise figure and example detector variation maps"
  - path: findings/code/{ID}/05_summary.py
    label: "Tables bundle and this entry, numbers read from the measured tables"
  - path: findings/assets/{ID}/fig_amplitudes.png
    label: "Observed amplitudes vs analytic noise floor, per subfield/detector"
  - path: findings/assets/{ID}/fig_maps.png
    label: "Example per-detector FWHM and ellipticity variation maps"
  - path: findings/assets/{ID}/tables_bundle.txt
    label: "Inventory, slim logs, subfield audit, amplitudes, structure scales, controls, repeat-pointing replication, detector reference, frozen rules"
  data_inputs: "Public Level-4 catalogues of Roman programs 1020 (F158) and 1083 (F158) via anonymous range reads of the frozen shape columns only; {nexp_total} frozenly selected exposures over 29 subfield pointings (all exposures for subfields with <=8 F158 exposures; 8 evenly spaced of 48 for 1083_stare), all 18 detectors. Frozen rules dated 2026-12-13 in the bundle; subfield mapping from exposure ids verified against position-only visit-index centres before any shape value was read."
summary_rows:
- label: "Sample"
  value: {q(n_prim_line + f"; {nexp_total} selected F158 exposures, 29 subfields, all 18 detectors")}
  dim: "AB 17.5-21.0, S/N>50, neighbour >1 arcsec, not extended, 20 px edge margin; no flag cuts"
- label: "Subfield audit"
  value: {q(f"{len(meas_subs)} of {n_sub} subfields measurable at frozen thresholds; {len(notmeas_subs)} NOT_MEASURED scoped stops")}
  dim: "Per-subfield exposures, primary rows and measured detectors in Measured and in the bundle (subfield_audit.csv)"
- label: "Program 1020 amplitudes (4x4)"
  value: {q(pr1020_v)}
  dim: {q(pr1020_d)}
- label: "Program 1083 amplitudes (4x4)"
  value: {q(pr1083_v)}
  dim: {q(pr1083_d)}
- label: "Controls"
  value: {q(f"C1 exposure halves median r_de {cmed('C1_exposure_halves','r_de'):.2f}, r_df {cmed('C1_exposure_halves','r_df'):.2f}; C5 repeat-pointing {'r_de ' + format(float(repeat.r_de.median()), '.2f') if len(repeat) else 'scoped stop (both subfields NOT_MEASURED)'}; planted df slope (subfield median) {plant_df:.2f}")}
  dim: "Per-subfield position scramble (binding) and planted slopes reported in the bundle"
- label: "Outlier bins"
  value: {q(f"{len(outliers)} bins pass the frozen outlier gate" + ("; no outlier table staged" if len(outliers)==0 else ""))}
  dim: "Gate combines 5-sigma (analytic) deviations, exposure split-half agreement and bright/faint sign agreement"
---

# Roman PSF spatial variation maps in the ecliptic programs 1020/1083

Measurement only. No candidate is claimed. This entry applies the frozen
spatial estimators of the sibling deep-field (1018/1049/1062), bulge (1054)
and M13 (1055) measurements to the ecliptic programs 1020 and 1083, per
subfield pointing. Its new content is the per-subfield audit: which of the
29 ecliptic subfields yield repeatable detector-frame PSF shape maps at the
frozen thresholds, and which are stated NOT_MEASURED scoped stops. PR922
(per-star ellipticity census) does not cover 1020/1083 and has no spatial maps.

## What was measured, and on what

Frozen rules were written on 2026-12-13 before any 1020/1083 shape value
was read (bundle). The primary star sample is identical to PR922/siblings:
AB 17.5-21.0 from psf_flux, S/N>50, nearest neighbour beyond 1 arcsec, not
extended, at least 20 pixels from a detector edge; no catalogue flag is a
cut. Filter F158 only (present in every subfield; other filters are a stated
limit). Subfields are the 29 pointings defined structurally from exposure
ids in the frozen rules (10 multi-filter 1020 stares including the repeat
pointing pair, 10 1020 strip pointings, the 1083 long stare, and 8 1083
strip pointings), verified position-only against the existing visit-index
centres. Exposures were frozenly subsampled per subfield (all F158 exposures
where n<=8; 8 evenly spaced of 48 for 1083_stare): {nexp_total} exposures,
all 18 detectors, shape columns range-read once into on-disk slim parquet.
{n_prim_line}.

Groups are (subfield, detector). Each group has its own detector reference
(median fwhm/semimajor and median detector-frame ellipticity vector).
Maps are per-bin deviations from that reference on the frozen 4x4 (1024 px)
primary grid (2x2 and 8x8 secondary). Headline amplitudes A_fwhm and A_e are
n-weighted rms deviations over bins with n>=20 (>=4 such bins required),
reported beside analytic noise floors (2000-draw Monte Carlo) and a labelled
signal diagnostic. A subfield with no detector reaching those thresholds is
NOT_MEASURED: a scoped stop, stated with its counts, not a silently dropped
field and not re-cut after the fact.

### Subfield audit (frozen thresholds)

""" + "\n".join("- " + l for l in audit_lines) + f"""

## Measured

"""
for prog in ("1020", "1083"):
    pi = prog_info[prog]
    if pi.get("ncells"):
        front += (f"- **Program {prog}** ({pi['ncells']} measured subfield-detector cells): "
                  f"A_fwhm observed median {pi['afo']:.4f} (signal diagnostic {pi['afs']:.4f}); "
                  f"A_e observed median {pi['aeo']:.4f} (signal diagnostic {pi['aes']:.4f}). "
                  f"Scramble (binding, C3): FWHM {pi['vf']}; ellipticity {pi['ve']}.\n")
    else:
        front += f"- **Program {prog}**: no subfield-detector cell reaches the frozen amplitude thresholds at F158; no spatial amplitude is claimed for this program (scoped stop; counts in the audit above).\n"
front += f"""
- **Split-half by exposure (C1).** Pooled median correlations over {cn('C1_exposure_halves')} subfield-detector cells: r_df {cmed('C1_exposure_halves','r_df'):.3f}, r_de {cmed('C1_exposure_halves','r_de'):.3f}.
- **Bright/faint split (C2).** Pooled median r_df {cmed('C2_bright_faint','r_df'):.3f}, r_de {cmed('C2_bright_faint','r_de'):.3f} ({cn('C2_bright_faint')} cells); median |half1-half2| for df {cmed('C2_bright_faint','madiff_df'):.3f} (magnitude-level systematic on FWHM, as in the sibling fields, if large beside the map amplitude).
- **Repeat-pointing replication (C5).** 1020_A030B030 vs 1020_A040B030 (same sky pointing, different visits; identified position-only before freezing): {len(repeat)} detectors with n>=20 bins in both{", median r_df " + f"{float(repeat.r_df.median()):.3f}" + ", r_de " + f"{float(repeat.r_de.median()):.3f}" if len(repeat) else " - both subfields are NOT_MEASURED at the frozen thresholds (see audit), so this control is a scoped stop, not a failed replication"}.
- **Planted field (C4).** Across measured subfields, median recovered-vs-injected slopes: df {plant_df:.2f}, de1 {plant_e1:.2f}, de2 {plant_e2:.2f} (per-subfield values in the bundle). Slopes near 1 mean the binning pipeline recovers a known smooth field without large attenuation.
- **Structure scales.** {len(scale_meas)} subfield-quantity entries measured ({n_notmeas_scale} NOT_MEASURED): {"; ".join(scale_meas) if scale_meas else "none measured at the frozen >=9-detector rule"}.
- **Outlier bins.** {len(outliers)} bins pass the frozen gate (5-sigma analytic deviation in both df and de, exposure-half sign/vector agreement, bright/faint df sign agreement){"" if len(outliers)==0 else "; the passing bin(s) are listed in the bundle (outliers.csv): " + "; ".join(f"{r.subfield} det {int(r.det)} bx {int(r.bx)} by {int(r.by)} df {r.df:.3f} |de| {r.absde:.3f} n={int(r.n)}" for _, r in outliers.iterrows())}."""
if len(outliers) == 0:
    front += "\nNo outlier table is staged; the full bin tables are rebuilt by run_all.sh from the public products via the slim build."
else:
    front += "\nThe passing outlier bin table is staged in the bundle (outliers.csv)."
front += """

## Inferred

Within a detector, the catalogue PSF shape of isolated stars varies with
position at the level of the Measured amplitudes (to be read against the
per-subfield scramble verdicts, which are binding). The subfield audit is
the practical result for ecliptic-field work: long-stare subfields with
many exposures can support detector-frame shape maps at the frozen
thresholds, while two-to-three-exposure strip pointings are stated
NOT_MEASURED where they fail those thresholds, so no per-pointing PSF map
should be quoted for them from this method. Any per-detector PSF model
applied here must be magnitude-matched, because the catalogue fwhm level
is magnitude-dependent (C2), as in the sibling fields.

## Confidence and limits

Confidence in a map component rests on the agreeing controls reported
above: exposure split-half replication (C1), repeat-pointing replication
(C5, one pair), scramble collapse (C3, binding), and planted recovery
(C4). Catalogue shape columns only (no pixel re-measurement); bright
isolated sample only; F158 only; frozen subsample (8 of 48 exposures for
1083_stare, all exposures elsewhere); subfields failing the frozen bin
thresholds are NOT_MEASURED scoped stops with counts stated; per-exposure
PSF time variation is not measured (maps pool exposures in detector
coordinates); detector-frame ellipticity is the headline observable
(sky-frame medians are in the rebuilt bin tables); no latent-image test
applies because no source is claimed; known-object checks are not applicable.
"""
with open(f"{DEST}/{ID}.md", "w") as fh: fh.write(front)
print("ENTRY_BUILT", os.path.getsize(f"{DEST}/{ID}.md"), "bundle:", os.path.getsize(f"{DEST}/tables_bundle.txt"))
print("measured subfields:", len(meas_subs), "not:", len(notmeas_subs), "cells:", len(amps))
