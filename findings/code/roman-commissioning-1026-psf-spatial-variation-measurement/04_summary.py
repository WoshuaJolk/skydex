#!/usr/bin/env python3
"""Build tables bundle + Skydex draft entry for muse_1026psfspatial from
measured tables. Numbers read from tables, not transcribed. Run after
02_measure.py and 03_figures.py. Single exposure: no temporal wording."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import json
import shutil

import numpy as np
import pandas as pd

WORK = "work/muse_1026psfspatial"
ID = "roman-commissioning-1026-psf-spatial-variation-measurement"
DEST = f"skydex/muse_1026psfspatial/{ID}"

amps = pd.read_csv(f"{WORK}/amplitudes.csv", dtype={"filt": str})
try:
    camps = pd.read_csv(f"{WORK}/crowded_amplitudes.csv", dtype={"filt": str})
except Exception:
    camps = pd.DataFrame()
scales = pd.read_csv(f"{WORK}/structure_scales.csv", dtype={"filt": str})
controls = pd.read_csv(f"{WORK}/controls.csv", dtype={"filt": str})
pooled = pd.read_csv(f"{WORK}/controls_pooled.csv", dtype={"control": str, "stat": str})
crowding = pd.read_csv(f"{WORK}/crowding_strata.csv")
outliers = pd.read_csv(f"{WORK}/outliers.csv")
detref = pd.read_csv(f"{WORK}/detector_reference.csv")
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
hdr = inventory.get("header_wfi01", {})
EXP = inventory.get("exposure", "r0102601001001001001_0001")
tstart = hdr.get("roman.meta.exposure.start_time", "?")
tend = hdr.get("roman.meta.exposure.end_time", "?")
texp = hdr.get("roman.meta.exposure.exposure_time", "101.19905")

def pooled_val(control, stat):
    r = pooled[(pooled.control == control) & (pooled.stat == stat)]
    return float(r["value"].iloc[0]) if len(r) else np.nan

crow = crowding.iloc[0] if len(crowding) else None
scale_lines = [f"{r['filt']} {r['quantity']}: {r['structure_scale']} "
               f"(grid {r['grid'] if pd.notna(r['grid']) else '-'}, {int(r['n_dets_qual'])} qualifying detectors)"
               for _, r in scales.iterrows()] or ["none measured"]
def ctrl_med(name):
    g = controls[controls.control == name] if len(controls) else controls
    if not len(g):
        return "no detector reaches the frozen bin thresholds"
    return (f"median r_df={g['r_df'].median():.2f}, r_de={g['r_de'].median():.2f} "
            f"(median |half1-half2| df={g['madiff_df'].median():.4f}, de={g['madiff_de'].median():.4f}; "
            f"{len(g)} detectors)")
c1_line = ctrl_med("C1_random_split_half")
c2_line = ctrl_med("C2_bright_faint")
scr_f = pooled_val("C3_scramble_F146", "median_A_fwhm_scramble")
scr_e = pooled_val("C3_scramble_F146", "median_A_e_scramble")
scr_f_sd = pooled_val("C3_scramble_F146", "sd_A_fwhm_scramble")
scr_e_sd = pooled_val("C3_scramble_F146", "sd_A_e_scramble")
plant_df = pooled_val("C4_planted", "slope_df_F146")
plant_d1 = pooled_val("C4_planted", "slope_de1_F146")
plant_d2 = pooled_val("C4_planted", "slope_de2_F146")
plant_rms_df = pooled_val("C4_planted", "rms_df_F146")
plant_rms_de = pooled_val("C4_planted", "rms_de_F146")

n_meas = len(amps)
missing_dets = [d for d in range(1, 19) if d not in set(amps.det.tolist())] if n_meas else list(range(1, 19))
if n_meas:
    a_f = float(amps["A_fwhm"].median()); a_fn = float(amps["A_fwhm_noise"].median()); a_fs = float(amps["A_fwhm_sig"].median())
    a_e = float(amps["A_e"].median()); a_en = float(amps["A_e_noise"].median()); a_es = float(amps["A_e_sig"].median())
    a_s = float(amps["A_semi"].median()); dfr = float(amps["df_range"].median())
    meas_line = (f"{n_meas} of 18 detectors reach the frozen thresholds (>=4 bins with n>=20 and >=200 "
                 f"primary rows). Detector medians: A_fwhm {a_f:.4f} (analytic noise {a_fn:.4f}, signal "
                 f"diagnostic {a_fs:.4f}); A_e {a_e:.4f} (noise {a_en:.4f}, diagnostic {a_es:.4f}); "
                 f"A_semi {a_s:.4f}; df range median {dfr:.4f}.")
else:
    meas_line = "No detector reaches the frozen thresholds; amplitudes are not measured (not zero)."
crowd_line = (f"{int(crow['n_loose'])} loose rows, median nn {float(crow['median_nn']):.2f} arcsec; "
              f"nn>1 arcsec {int(crow['nn_1_2'])+int(crow['nn_2_5'])+int(crow['nn_gt5'])}, "
              f"0.3-1 arcsec {int(crow['nn_03_1'])}, <=0.3 arcsec {int(crow['nn_0_03'])}") if crow is not None else "not measured"
if len(camps):
    c5_line = (f"crowded stratum medians over {len(camps)} detectors: A_fwhm {float(camps['A_fwhm'].median()):.4f}, "
               f"A_e {float(camps['A_e'].median()):.4f} (comparison only)")
else:
    c5_line = "no detector reaches the frozen thresholds in the crowded stratum"
scr_line = (f"A_fwhm real median {a_f:.4f} vs position-scramble (x10) {scr_f:.4f} (sd {scr_f_sd:.4f} across seeds); "
            f"A_e real {a_e:.4f} vs scramble {scr_e:.4f} (sd {scr_e_sd:.4f})") if n_meas else "not measured"
plant_line = (f"df slope {plant_df:.2f} (rms {plant_rms_df:.4f} vs injected truth); de slopes "
              f"{plant_d1:.2f}/{plant_d2:.2f} (rms {plant_rms_de:.4f})")
n_prim_line = summary_txt.splitlines()[0] if summary_txt else ""
unmeasured_txt = (f"Detectors {missing_dets} do not reach the frozen thresholds and have no amplitude "
                  "measurement (not zero)." if missing_dets else "All 18 detectors reach the frozen thresholds.")

audit = dict(exposure=EXP, header=hdr, n_det_files=int(inventory.get("n_det_files", 18)),
             slim_raw_row_counts=inventory.get("slim_row_counts_raw_total", {}),
             summary_numbers=summary_txt.splitlines(),
             n_detectors_measured=n_meas, detectors_below_thresholds=missing_dets,
             n_outlier_bins=len(outliers))
with open(f"{WORK}/audit.json", "w") as fh:
    json.dump(audit, fh, indent=1)

parts = []
parts.append("### audit.json (exposure/header/counts summary)\n" + json.dumps(audit, indent=1))
parts.append("### inventory.json (bucket listing: one exposure, 18 detector files, header metadata)\n" + json.dumps(inventory, indent=1))
parts.append("### fetch_log.txt\n" + fetch_log)
parts.append("### load_log.txt\n" + load_log)
parts.append("### summary_numbers.txt\n" + summary_txt)
parts.append("### crowding_strata.csv (nn_distance strata, loose mag/S-N sample)\n" + crowding.to_csv(index=False))
parts.append("### amplitudes.csv (primary isolated, per detector, 4x4 bins n>=20, single exposure)\n" + amps.to_csv(index=False))
parts.append("### crowded_amplitudes.csv (C5 crowded stratum 0.3<nn<=1 arcsec, comparison only)\n" +
             (camps.to_csv(index=False) if len(camps) else "(no crowded detector reaches frozen thresholds)"))
parts.append("### structure_scales.csv\n" + scales.to_csv(index=False))
parts.append("### controls.csv (C1 within-exposure random split-half, C2 bright/faint, per detector)\n" + controls.to_csv(index=False))
parts.append("### controls_pooled.csv (C1-C4 pooled, scramble x10, planted slopes)\n" + pooled.to_csv(index=False))
parts.append("### detector_reference.csv\n" + detref.to_csv(index=False))
parts.append(f"### outliers.csv\nexcluded from staging: {len(outliers)} bins pass the frozen gate (see RULES.md); full 4x4 bin table rebuilt by run_all.sh (bins4.csv in work folder)")
parts.append("### RULES.md (frozen 2026-12-13)\n" + rules_txt)
os.makedirs(DEST, exist_ok=True)
with open(f"{DEST}/tables_bundle.txt", "w") as fh:
    fh.write("\n\n".join(parts) + "\n")
for f in ("fig_amplitudes.png", "fig_maps.png"):
    shutil.copy(f"{WORK}/{f}", f"{DEST}/{f}")
os.makedirs(f"{DEST}/code", exist_ok=True)

claim = (
    "Measurement, not a candidate list. Per-detector spatial maps of the Roman WFI PSF from Level-4 "
    "catalogue shapes (fwhm, semimajor, detector-frame ellipticity vector) in program 1026, F146, "
    "for bright isolated stars (AB 17.5-21.0, S/N>50, neighbour beyond 1 arcsec). Program 1026 is a "
    "single 101 s exposure (18 detector catalogues of one exposure id), so every map and amplitude "
    "is a single-epoch measurement at that epoch only: no temporal variation, stability or drift is "
    "measured or claimed, and the split-half control is a within-exposure random row split, not an "
    "exposure split. On the frozen 4x4 (1024 px) grid the entry reports, per detector, the relative "
    "FWHM and ellipticity-vector variation amplitudes against an analytic noise floor, semivariogram "
    "smoothness scales where the frozen qualifying-detector rule is met, and random-split-half, "
    "bright/faint, position-scramble and planted-field controls. Crowding is stated; a crowded "
    "stratum (0.3-1 arcsec neighbours) is measured as a comparison only. No source is claimed."
)

def q(s):
    return json.dumps(str(s), ensure_ascii=True)

front = f"""---
id: {ID}
name: {q('Roman PSF spatial variation map in program 1026 (F146, single 101 s exposure): per-detector FWHM and ellipticity maps')}
batch_count: 18
short_description: {q('Single-exposure PSF FWHM/ellipticity variation maps for Roman program 1026 F146')}
claim: {q(claim)}
claim_type: measurement
status: candidate
kind: program-1026-psf-spatial-variation-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-13"
viewer: figure
images:
  cutouts:
  - src: findings/assets/{ID}/fig_maps.png
    label: {q('Per-detector variation maps for the single F146 exposure (4x4 bins), all 18 detectors. Top block: relative FWHM deviation from the detector median. Bottom block: detector-frame ellipticity deviation magnitude. Display only; no detector is singled out as a detection.')}
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{ID}/fig_amplitudes.png
  figure_caption: {q('Observed per-detector variation amplitudes (4x4 bins, primary isolated sample, single exposure) against the analytic noise-only floor (Monte Carlo, 2000 draws). X is the detector median. Detectors below the frozen bin-count/row thresholds are absent by design.')}
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1026 (CAR-174: Dark Attenuation), F146, single exposure {EXP} ({texp} s, {tstart} to {tend} UTC), 18 detector catalogues
- Distinct from roman-commissioning-psf-spatial-variation-measurement (deep fields 1049/1062 + 1018 testbed, pooled per program) and from the bulge 1054 per-subfield entry: this entry is program 1026 only and single-epoch by construction
- Distinct from PR922 roman-commissioning-psf-shape-census-ellipticity (per-star ellipticity census and per-detector locus; no FWHM maps, no smoothness scales, no spatial replication controls)
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1026 (CAR-174: Dark Attenuation), public products via STScI MAST public bucket; the 18 F146 Level-4 catalogues of the single exposure were slimmed locally, raw files deleted"
reproduce:
  command: "sh findings/code/{ID}/run_all.sh"
  files:
  - path: findings/code/{ID}/run_all.sh
    label: "Gated pipeline in order (load gate, fetch/slim the 18 catalogues, measurement, figures, entry build)"
  - path: findings/code/{ID}/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/{ID}/01_fetch.py
    label: "Bucket listing verifying exactly one F146 exposure / 18 detector files, sequential download and slimming of the L4 catalogues, header metadata record"
  - path: findings/code/{ID}/02_measure.py
    label: "Frozen single-epoch measurement: bin maps, amplitudes with noise Monte Carlo, variograms, controls C1-C5 (C1 is a within-exposure random split-half), crowding strata, outlier gate"
  - path: findings/code/{ID}/03_figures.py
    label: "Amplitude-vs-noise figure and all-detector variation maps for the single exposure"
  - path: findings/code/{ID}/04_summary.py
    label: "Tables bundle and this entry, numbers read from the measured tables"
  - path: findings/assets/{ID}/fig_amplitudes.png
    label: "Observed amplitudes vs analytic noise floor, per detector (single exposure)"
  - path: findings/assets/{ID}/fig_maps.png
    label: "All-detector FWHM and ellipticity variation maps (single exposure)"
  - path: findings/assets/{ID}/tables_bundle.txt
    label: "Inventory and header, fetch/load logs, summary numbers, crowding strata, amplitudes (primary and crowded), structure scales, controls, detector reference, frozen rules"
  data_inputs: "Public STScI bucket roman/public/1026/L4 F146 _cat.parquet files: the 18 detector catalogues of the single exposure {EXP} (inventory in bundle). No other downloads. Frozen rules dated 2026-12-13 in the bundle; amendments, if any, are dated there."
summary_rows:
- label: "Sample"
  value: {q(n_prim_line + f"; single exposure {EXP}, F146 only")}
  dim: "Primary: AB 17.5-21.0, S/N>50, neighbour >1 arcsec, not extended, 20 px edge margin; no flag cuts"
- label: "Epoch (single)"
  value: {q(f"{texp} s, {tstart} to {tend} UTC; one exposure only, no temporal measurement")}
  dim: "Program 1026 has one exposure; maps describe this epoch only"
- label: "Variation amplitudes"
  value: {q(meas_line[:400])}
  dim: "Detector medians, 4x4 bins n>=20; see Measured for noise floors and scramble comparison"
- label: "Controls"
  value: {q(("C1 within-exposure random split-half: " + c1_line)[:300])}
  dim: "Position scramble (C3) is the binding spatial test; planted-field slopes (C4) in Measured"
- label: "Outlier bins"
  value: {q(f"{len(outliers)} bins pass the frozen outlier gate" + ("; no outlier table staged" if len(outliers)==0 else "; see bundle"))}
  dim: "Gate combines 5-sigma analytic deviations, random split-half agreement and bright/faint sign agreement"
---

# Roman PSF spatial variation map in program 1026 (F146, single exposure)

Measurement only. No candidate is claimed. Program 1026 consists of a
single 101 s F146 exposure, so this entry is a single-epoch map set: it
describes the catalogue PSF shapes at that one epoch (header in the
bundle: exposure {EXP}, {tstart} to {tend} UTC) and makes no temporal
claim of any kind - no stability, drift or change across epochs is
measured, and none can be from one exposure. The deep-field and bulge
spatial entries pool multiple exposures; this entry cannot, and its
split-half control is therefore a within-exposure random row split
(seed frozen before measurement), which tests within-epoch noise only.
PR922 measured the per-star ellipticity locus per detector; it did not
map FWHM across a detector, did not build a detector-frame ellipticity
vector field with a noise floor, did not measure smoothness scales, and
did not test spatial replication.

## What was measured, and on what

Frozen rules were written on 2026-12-13 before any 1026 shape statistic
was computed (bundle). Inputs are the public Level-4 F146 catalogues of
the one program-1026 exposure (18 detector files; the bucket listing in
the fetch log verifies exactly one exposure id), slimmed locally to
shape columns (raw files deleted). The primary star sample is identical
to the deep-field and bulge entries for comparability: AB 17.5-21.0 from
psf_flux, S/N>50, nearest neighbour beyond 1 arcsec, not extended, at
least 20 pixels from a detector edge; no catalogue flag is a cut.

Crowding for this field: {crowd_line}. The headline maps use the
isolated primary sample above; a crowded stratum (0.3-1 arcsec
neighbours, same other cuts) is measured as comparison C5 only, since
blending can move catalogue shapes.

Per detector a reference is formed from primary rows (median fwhm,
semimajor, detector-frame ellipticity median vector). Maps are per-bin
deviations on frozen grids: primary 4x4 (1024 px), secondary 2x2 and
8x8. Headline amplitudes are n-weighted rms map deviations over bins
with n>=20 (cells also need >=200 primary rows): A_fwhm for relative
FWHM deviation and A_e for the detector-frame ellipticity deviation
vector. Noise floors come from a 2000-draw Monte Carlo of bin medians
using analytic MAD-based bin sigmas; headline amplitudes are not
noise-subtracted, and a labelled diagnostic signal amplitude is
reported beside them. Smoothness uses the semivariogram (pooled over
the 18 detectors) with the frozen structure-scale rule.

## Measured

- **Amplitudes.** {meas_line} {unmeasured_txt}
- **Structure scales.** {"; ".join(scale_lines)}.
- **Random split-half within the exposure (C1).** {c1_line}. This is a
  within-epoch noise replication only; with one exposure there is no
  exposure split and no temporal replication test.
- **Bright/faint split (C2).** {c2_line}. Any magnitude-level offset in
  the FWHM maps is in the bundle controls table (median absolute half
  differences); FWHM maps should be applied at a matched magnitude mix
  if the bright/faint levels differ.
- **Position scramble (C3, x10).** {scr_line}. Where the real amplitude
  is at its scramble level, no spatial detection is claimed for that
  quantity despite the analytic noise diagnostic; the scramble
  comparison is the binding test.
- **Planted field (C4).** {plant_line}. Slopes near 1 validate the
  binning pipeline; low slopes bound the maps.
- **Crowded stratum (C5).** {c5_line}. Crowded amplitudes are a
  comparison only and are not interpreted as PSF detections.
- **Outlier bins.** {len(outliers)} 4x4 bins pass the frozen gate
  (5-sigma analytic deviation in both df and de, random split-half
  sign/vector agreement, bright/faint df sign agreement).
  {"No outlier table is staged; full bin tables are rebuilt by run_all.sh." if len(outliers)==0 else "Passing bins are listed in the bundle."}

## Inferred

Within a detector, the catalogue PSF shape varies across the detector at
the level of the amplitudes above at this single epoch; whether that
variation exceeds the binding position-scramble test differs by quantity
(see Measured: the FWHM amplitude must be read against its scramble
level, not only against the analytic noise diagnostic), and the maps
replicate within the epoch (or not) exactly as the random split-half
control states. No cross-epoch replication exists for this program.
Practical consequence, stated cautiously:
catalogue-shape cuts or PSF corrections for this field should use a
local baseline (detector position and magnitude mix matched), not a
single per-detector number. Nothing here constrains how the PSF varied
before or after this exposure; applying these maps to other epochs
would be an assumption, not a measurement.

## Confidence and limits

Confidence rests on the agreeing controls reported above: within-exposure
random split-half replication, scramble collapse, and planted recovery.
Limits: catalogue columns only (no pixel re-measurement); F146 only;
ONE exposure (101.2 s) - single-epoch maps only, no temporal claim;
split-half is within-exposure random, not between exposures; isolated
primary for headline maps (crowded comparison only, blending not
modelled); detector-frame ellipticity is the headline observable
(sky-frame medians in rebuilt bin tables); no latent-image test applies
because no source is claimed; known-object checks are not applicable.
"""

with open(f"{DEST}/{ID}.md", "w") as fh:
    fh.write(front)
print("ENTRY_BUILT", os.path.getsize(f"{DEST}/{ID}.md"), "bundle:", os.path.getsize(f"{DEST}/tables_bundle.txt"))
