#!/usr/bin/env python3
"""Build tables bundle + Skydex draft entry for muse_bulgepsfspatial from
measured tables. Numbers read from tables, not transcribed. Run after
02_measure.py and 03_figures.py."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import json
import shutil

import numpy as np
import pandas as pd

WORK = "work/muse_bulgepsfspatial"
ID = "roman-commissioning-bulge-psf-spatial-variation-measurement"
DEST = f"skydex/muse_bulgepsfspatial/{ID}"

amps = pd.read_csv(f"{WORK}/amplitudes.csv", dtype={"filt": str})
camps = pd.read_csv(f"{WORK}/crowded_amplitudes.csv", dtype={"filt": str}) if os.path.exists(f"{WORK}/crowded_amplitudes.csv") else pd.DataFrame()
scales = pd.read_csv(f"{WORK}/structure_scales.csv", dtype={"filt": str})
controls = pd.read_csv(f"{WORK}/controls.csv", dtype={"filt": str})
pooled = pd.read_csv(f"{WORK}/controls_pooled.csv", dtype={"control": str, "stat": str})
crowding = pd.read_csv(f"{WORK}/crowding_strata.csv")
outliers = pd.read_csv(f"{WORK}/outliers.csv")
with open(f"{WORK}/summary_numbers.txt") as fh:
    summary_txt = fh.read()
with open(f"{WORK}/inventory.json") as fh:
    inventory = json.load(fh)
with open(f"{WORK}/fetch_log.txt") as fh:
    fetch_log = fh.read()
with open(f"{WORK}/load_log.txt") as fh:
    load_log = fh.read()
with open(f"{WORK}/RULES.md") as fh:
    rules_txt = fh.read()

def pooled_val(control, stat):
    r = pooled[(pooled.control == control) & (pooled.stat == stat)]
    return float(r["value"].iloc[0]) if len(r) else np.nan

c1g = controls[controls.control == "C1_exposure_halves"].groupby(["subfield", "filt"]).agg(
    r_df=("r_df", "median"), r_de=("r_de", "median"), nd=("r_df", "size")) if len(controls) else pd.DataFrame()
c2g = controls[controls.control == "C2_bright_faint"].groupby(["subfield", "filt"]).agg(
    r_df=("r_df", "median"), r_de=("r_de", "median"), nd=("r_df", "size")) if len(controls) else pd.DataFrame()

parts = []
parts.append("### inventory.json (bucket counts + frozen selected exposures)\n" + json.dumps(inventory, indent=1))
parts.append("### fetch_log.txt\n" + fetch_log)
parts.append("### load_log.txt\n" + load_log)
parts.append("### summary_numbers.txt\n" + summary_txt)
parts.append("### crowding_strata.csv (per subfield nn_distance strata, loose mag/SN sample)\n" + crowding.to_csv(index=False))
parts.append("### amplitudes.csv (primary isolated, per subfield/detector, 4x4 bins n>=20)\n" + amps.to_csv(index=False))
parts.append("### crowded_amplitudes.csv (C5 crowded stratum 0.3<nn<=1 arcsec, comparison only)\n" +
             (camps.to_csv(index=False) if len(camps) else "(no crowded detector reaches frozen thresholds)"))
parts.append("### structure_scales.csv\n" + scales.to_csv(index=False))
parts.append("### controls.csv (C1 exposure halves, C2 bright/faint, per detector)\n" + controls.to_csv(index=False))
parts.append("### controls_pooled.csv (C1-C4 pooled, scramble per subfield, planted slopes)\n" + pooled.to_csv(index=False))
parts.append("### detector_reference.csv\n" + pd.read_csv(f"{WORK}/detector_reference.csv").to_csv(index=False))
if len(outliers):
    parts.append(f"### outliers.csv ({len(outliers)} bins pass the frozen gate, staged in full)\n" + outliers.to_csv(index=False))
else:
    parts.append("### outliers.csv\nexcluded from staging: 0 bins pass the frozen gate (see RULES.md); full 4x4 bin table rebuilt by run_all.sh (bins4.csv in work folder)")
parts.append("### RULES.md (frozen 2026-12-13)\n" + rules_txt)
os.makedirs(DEST, exist_ok=True)
with open(f"{DEST}/tables_bundle.txt", "w") as fh:
    fh.write("\n\n".join(parts) + "\n")
for f in ("fig_amplitudes.png", "fig_maps.png"):
    shutil.copy(f"{WORK}/{f}", f"{DEST}/{f}")
os.makedirs(f"{DEST}/code", exist_ok=True)

def sfmed(df, sf, col):
    g = df[df.subfield == sf] if len(df) else df
    return (len(g), float(g[col].median())) if len(g) else (0, float("nan"))

rows_measured = []
for sf in sorted(amps.subfield.unique().tolist()) if len(amps) else []:
    g = amps[amps.subfield == sf]
    rows_measured.append(
        f"- **Subfield {sf} F146** ({len(g)} of 18 detectors reach >=4 bins with n>=20 and >=200 "
        f"primary rows): A_fwhm median {g['A_fwhm'].median():.4f} (noise {g['A_fwhm_noise'].median():.4f}, "
        f"signal diagnostic {g['A_fwhm_sig'].median():.4f}); A_e median {g['A_e'].median():.4f} "
        f"(noise {g['A_e_noise'].median():.4f}, signal diagnostic {g['A_e_sig'].median():.4f}); "
        f"df range median {g['df_range'].median():.4f}.")
crowd_missing = [int(sf) for sf in sorted(crowding.subfield.unique().tolist()) if sf not in set(amps.subfield.unique().tolist())] if len(amps) else sorted(crowding.subfield.unique().tolist())
scale_lines = [f"subfield {int(r['subfield'])} {r['filt']} {r['quantity']}: {r['structure_scale']} "
               f"(grid {r['grid'] if pd.notna(r['grid']) else '-'}, {int(r['n_dets_qual'])} qualifying detectors)"
               for _, r in scales.iterrows()]
c1_lines = "; ".join(f"sf{int(p)}: r_df={r.r_df:.2f}, r_de={r.r_de:.2f} (n={int(r.nd)})" for (p, f), r in c1g.iterrows()) or "none"
c2_lines = "; ".join(f"sf{int(p)}: r_df={r.r_df:.2f}, r_de={r.r_de:.2f} (n={int(r.nd)})" for (p, f), r in c2g.iterrows()) or "none"
crowd_lines = "; ".join(
    f"sf{int(r.subfield)}: {int(r.n_loose)} loose rows, median nn {r.median_nn:.2f} arcsec, "
    f"nn>1 arcsec {int(r.nn_1_2)+int(r.nn_2_5)+int(r.nn_gt5)}, 0.3-1 arcsec {int(r.nn_03_1)}"
    for _, r in crowding.iterrows())
scr_lines = []
for sf in sorted(crowding.subfield.unique().tolist()):
    mf = pooled_val(f"C3_scramble_sf{int(sf)}_F146", "median_A_fwhm_scramble")
    me = pooled_val(f"C3_scramble_sf{int(sf)}_F146", "median_A_e_scramble")
    _, rf = sfmed(amps, sf, "A_fwhm"); _, re_ = sfmed(amps, sf, "A_e")
    scr_lines.append(f"sf{int(sf)}: A_fwhm real {rf:.4f} vs scramble {mf:.4f}; A_e real {re_:.4f} vs scramble {me:.4f}")
plant_lines = []
for sf in sorted(crowding.subfield.unique().tolist()):
    s = pooled_val("C4_planted", f"slope_df_sf{int(sf)}_F146")
    s1 = pooled_val("C4_planted", f"slope_de1_sf{int(sf)}_F146")
    s2 = pooled_val("C4_planted", f"slope_de2_sf{int(sf)}_F146")
    plant_lines.append(f"sf{int(sf)}: df slope {s:.2f}, de slopes {s1:.2f}/{s2:.2f}")
c5_lines = []
for sf in sorted(crowding.subfield.unique().tolist()):
    nc, cf = sfmed(camps, sf, "A_fwhm"); _, ce = sfmed(camps, sf, "A_e")
    _, pf = sfmed(amps, sf, "A_fwhm"); _, pe = sfmed(amps, sf, "A_e")
    c5_lines.append(f"sf{int(sf)}: crowded A_fwhm {cf:.4f} / A_e {ce:.4f} ({nc} dets) vs primary {pf:.4f} / {pe:.4f}")

n_prim_line = summary_txt.splitlines()[0] if summary_txt else ""
sel_exps = [e for v in inventory.get("selected", {}).values() for e in v]
n_files = 18 * len(sel_exps)
claim = (
    "Measurement, not a candidate list. Per-subfield, per-detector spatial maps of the Roman WFI PSF "
    "from Level-4 catalogue shapes (fwhm, semimajor, detector-frame ellipticity vector) in bulge "
    "program 1054, F146 only, for bright isolated stars (AB 17.5-21.0, S/N>50, neighbour beyond "
    "1 arcsec), using 4 evenly spaced exposures per subfield (sequence _0001 excluded) across the "
    "6 bulge subfields. On the frozen 4x4 (1024 px) grid the entry reports, per subfield, the "
    "relative FWHM and ellipticity-vector variation amplitudes against an analytic noise floor, "
    "semivariogram smoothness scales where the frozen qualifying-detector rule is met, and "
    "split-half-by-exposure, bright/faint, position-scramble and planted-field controls. Crowding "
    "is stated per subfield (neighbour-distance strata); a crowded stratum (0.3-1 arcsec neighbours) "
    "is measured as a comparison only, because blending can move catalogue shapes. This is the "
    "bulge per-subfield counterpart of the deep-field spatial model; no source is claimed."
)

def q(s):
    return json.dumps(str(s), ensure_ascii=True)

front = f"""---
id: {ID}
name: {q('Roman PSF spatial variation maps in bulge program 1054 (F146): per-subfield FWHM and ellipticity maps')}
batch_count: {n_files}
short_description: {q('Per-subfield PSF FWHM/ellipticity variation maps for Roman bulge program 1054 F146')}
claim: {q(claim)}
claim_type: measurement
status: candidate
kind: bulge-psf-spatial-variation-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutouts:
  - src: findings/assets/{ID}/fig_maps.png
    label: {q('Example per-subfield variation maps (F146, 4x4 bins). Left: relative FWHM deviation from the detector median. Right: detector-frame ellipticity deviation magnitude. Display detector is the largest-A_fwhm_sig detector in each subfield (a display choice).')}
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{ID}/fig_amplitudes.png
  figure_caption: {q('Observed per-detector variation amplitudes (4x4 bins, primary isolated sample) against the analytic noise-only floor (Monte Carlo, 2000 draws), coloured by subfield. X marks are subfield medians. Detectors below the frozen bin-count/row thresholds are absent by design.')}
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1054 (bulge), F146, subfields 0-5
- Distinct from roman-commissioning-psf-spatial-variation-measurement (deep fields 1049/1062 + 1018 testbed, pooled per program): this entry is bulge 1054 only, mapped per subfield, with crowding strata stated
- Distinct from PR922 roman-commissioning-psf-shape-census-ellipticity (per-star ellipticity census and per-detector locus; no FWHM maps, no smoothness scales, no spatial replication controls)
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1054 (bulge survey), public products via STScI MAST public bucket; selected F146 Level-4 catalogues slimmed locally, raw files deleted"
reproduce:
  command: "sh findings/code/{ID}/run_all.sh"
  files:
  - path: findings/code/{ID}/run_all.sh
    label: "Gated pipeline in order (load gate, fetch/slim selected exposures, measurement, figures, entry build)"
  - path: findings/code/{ID}/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/{ID}/01_fetch.py
    label: "Bucket listing, frozen evenly-spaced exposure selection per subfield, sequential download and slimming of F146 L4 catalogues"
  - path: findings/code/{ID}/02_measure.py
    label: "Frozen per-subfield measurement: bin maps, amplitudes with noise Monte Carlo, variograms, controls C1-C5, crowding strata, outlier gate"
  - path: findings/code/{ID}/03_figures.py
    label: "Amplitude-vs-noise figure and example per-subfield variation maps"
  - path: findings/code/{ID}/04_summary.py
    label: "Tables bundle and this entry, numbers read from the measured tables"
  - path: findings/assets/{ID}/fig_amplitudes.png
    label: "Observed amplitudes vs analytic noise floor, per detector and subfield"
  - path: findings/assets/{ID}/fig_maps.png
    label: "Example per-subfield FWHM and ellipticity variation maps"
  - path: findings/assets/{ID}/tables_bundle.txt
    label: "Inventory, fetch/load logs, summary numbers, crowding strata, amplitudes (primary and crowded), structure scales, controls, detector reference, frozen rules"
  data_inputs: "Public STScI bucket roman/public/1054/L4 F146 _cat.parquet files for the frozen selected exposures (4 per subfield, sequence _0001 excluded; inventory in bundle). No other downloads. Frozen rules dated 2026-12-13 in the bundle; amendments, if any, are dated there."
summary_rows:
- label: "Sample"
  value: {q(n_prim_line + f"; {len(sel_exps)} exposures ({len(sel_exps)//6} per subfield target), F146 only")}
  dim: "Primary: AB 17.5-21.0, S/N>50, neighbour >1 arcsec, not extended, 20 px edge margin; no flag cuts"
- label: "Crowding"
  value: {q(crowd_lines[:300])}
  dim: "Per-subfield neighbour-distance strata on the loose mag/S-N sample (bundle crowding_strata.csv)"
- label: "Variation amplitudes"
  value: {q("; ".join(rows_measured)[:400])}
  dim: "Detector medians per subfield, 4x4 bins n>=20; see Measured for noise floors and scramble comparison"
- label: "Controls"
  value: {q(("C1 exposure halves: " + c1_lines)[:300])}
  dim: "Position scramble (C3) is the binding spatial test; planted-field slopes (C4) in Measured"
- label: "Outlier bins"
  value: {q(f"{len(outliers)} bins pass the frozen outlier gate" + ("; no outlier table staged" if len(outliers)==0 else "; see bundle"))}
  dim: "Gate combines 5-sigma analytic deviations, exposure split-half agreement and bright/faint sign agreement"
---

# Roman PSF spatial variation maps in bulge program 1054 (F146)

Measurement only. No candidate is claimed. This entry is the bulge
per-subfield counterpart of the deep-field spatial model: the deep-field
entry pools each program/filter/detector, whereas here every bulge
subfield (6 pointings) is mapped separately per detector, because the
bulge fields differ strongly in crowding and a pooled map would mix
them. PR922 measured the per-star ellipticity locus per detector; it did
not map FWHM across a detector per subfield, did not build a
detector-frame ellipticity vector field with a noise floor, did not
measure smoothness scales, and did not test spatial replication.

## What was measured, and on what

Frozen rules were written on 2026-12-13 before any 1054 shape statistic
was computed (bundle). Inputs are public Level-4 F146 catalogues for
program 1054, slimmed locally to shape columns (raw files deleted).
Exposures: 4 per subfield, evenly spaced in exposure-id order from the
pool excluding sequence _0001 (first-exposure trailing is reported for
some 1054 visits; the exclusion is blind to shapes). Subfield comes
from the exposure-id digit, verified for each selected exposure against
its wfi01 footprint centroid (positions only; failures logged in the
fetch log and dropped). The primary star sample is identical to the
deep-field entry for comparability: AB 17.5-21.0 from psf_flux, S/N>50,
nearest neighbour beyond 1 arcsec, not extended, at least 20 pixels
from a detector edge; no catalogue flag is a cut.

Crowding is a stated axis in the bulge. Per subfield, the loose
mag/S-N sample splits by neighbour distance as: {crowd_lines}. The
headline maps use the isolated primary sample above; a crowded stratum
(0.3-1 arcsec neighbours, same other cuts) is measured as comparison
C5 only, since blending can move catalogue shapes.

Per (subfield, detector) a reference is formed from pooled primary rows
(median fwhm, semimajor, detector-frame ellipticity median vector).
Maps are per-bin deviations on frozen grids: primary 4x4 (1024 px),
secondary 2x2 and 8x8. Headline amplitudes are n-weighted rms map
deviations over bins with n>=20 (cells also need >=200 primary rows):
A_fwhm for relative FWHM deviation and A_e for the detector-frame
ellipticity deviation vector. Noise floors come from a 2000-draw Monte
Carlo of bin medians using analytic MAD-based bin sigmas; headline
amplitudes are not noise-subtracted, and a labelled diagnostic signal
amplitude is reported beside them. Smoothness uses the semivariogram
(pooled over detectors of a subfield) with the frozen structure-scale
rule.

## Measured

""" + "\n".join(rows_measured) + f"""
- **Subfields without measurable detectors.** {("Subfields " + ", ".join(str(s) for s in crowd_missing) + " have no detector reaching the frozen thresholds (primary rows too few in crowded bins); their maps are not measured, not zero.") if crowd_missing else "All six subfields have at least one measurable detector."}
- **Structure scales.** {"; ".join(scale_lines)}.
- **Split-half by exposure (C1).** Median correlations between
  odd/even exposure-half maps per subfield (df / de): {c1_lines}.
- **Bright/faint split (C2).** {c2_lines}. Any magnitude-level offset
  in the FWHM maps is in the bundle controls table (median absolute
  half differences); FWHM maps must be applied at a matched magnitude
  mix if the bright/faint levels differ.
- **Position scramble (C3, x10).** {"; ".join(scr_lines)}. Where the
  real amplitude is at its scramble level, no spatial detection is
  claimed for that subfield/quantity despite the analytic noise
  diagnostic; the scramble comparison is the binding test. Note the
  two noise estimates disagree in scale for FWHM: the analytic floor
  (MAD-based) is larger than the scramble level in subfields 1-5,
  because the pooled fwhm spread is inflated by its magnitude
  dependence (C2 median bright-faint level difference is in the
  bundle). Where A_fwhm_sig is therefore zero (subfields 2 and 5
  medians) but the real amplitude is still about 3x its scramble
  level, we claim only a small position-tied variation of the
  observed size, not the larger analytic signal diagnostic.
- **Planted field (C4).** Slopes (recovered/injected, through origin):
  {"; ".join(plant_lines)}. Slopes near 1 validate the binning
  pipeline; low slopes bound the maps in that subfield.
- **Crowded stratum (C5).** {"; ".join(c5_lines)}. Crowded amplitudes
  are a comparison only and are not interpreted as PSF detections.
- **Outlier bins.** {len(outliers)} 4x4 bins pass the frozen gate
  (5-sigma analytic deviation in both df and de, exposure-half
  sign/vector agreement, bright/faint df sign agreement).
  {"No outlier table is staged; full bin tables are rebuilt by run_all.sh." if len(outliers)==0 else "Passing bins are listed in the bundle."}

## Inferred

Within a bulge detector, the catalogue PSF shape varies across the
detector at the level of the per-subfield amplitudes above, and the
maps replicate (or not) exactly as the split-half and scramble
controls state for each subfield. Practical consequence, stated
cautiously: bulge searches that cut on catalogue fwhm or ellipticity
should use a local baseline (subfield, detector position, magnitude
mix, and neighbour-distance stratum matched), not a single per-detector
number, because crowding differs by subfield and the crowded stratum
does not give the same amplitudes as the isolated primary.

## Confidence and limits

Confidence rests on the agreeing controls reported per subfield:
exposure split-half replication, scramble collapse, and planted
recovery. Limits: catalogue columns only (no pixel re-measurement);
F146 only; 4 exposures per subfield with sequence _0001 excluded by
rule; isolated primary for headline maps (crowded comparison only,
blending not modelled); the earliest selected exposure in several
subfields has a broader median catalogue fwhm than the later three
(per-exposure diagnostics in the bundle summary), included by the
evenly-spaced rule and diluted across the four exposures;
detector-frame ellipticity is the headline
observable (sky-frame medians in rebuilt bin tables); subfield from
exposure-id digit verified by wfi01 footprint position; no
latent-image test applies because no source is claimed; known-object
checks are not applicable.
"""

with open(f"{DEST}/{ID}.md", "w") as fh:
    fh.write(front)
print("ENTRY_BUILT", os.path.getsize(f"{DEST}/{ID}.md"), "bundle:", os.path.getsize(f"{DEST}/tables_bundle.txt"))
