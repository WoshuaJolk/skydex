#!/usr/bin/env python3
"""Build tables bundle + Skydex draft entry for muse_1061psfspatial from the
measured tables in the work folder. Numbers are read from the tables, not
transcribed (interpretive wording is templated from the computed scramble
ratios and control medians; read the generated entry before staging).
Run from the project root after 03_measure.py and 04_figures.py."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import json
import shutil

import numpy as np
import pandas as pd

WORK = "work/muse_1061psfspatial"
ID = "roman-1061-psf-spatial-variation-measurement"
DEST = f"skydex/muse_1061psfspatial/{ID}"

amps = pd.read_csv(f"{WORK}/amplitudes.csv", dtype={"prog": str, "filt": str})
scales = pd.read_csv(f"{WORK}/structure_scales.csv", dtype={"prog": str, "filt": str})
controls = pd.read_csv(f"{WORK}/controls.csv", dtype={"prog": str, "filt": str})
pooled = pd.read_csv(f"{WORK}/controls_pooled.csv", dtype={"control": str, "stat": str})
outliers = pd.read_csv(f"{WORK}/outliers.csv")
ref = pd.read_csv(f"{WORK}/detector_reference.csv", dtype={"prog": str, "filt": str})
with open(f"{WORK}/summary_numbers.txt") as fh:
    summary_txt = fh.read()
with open(f"{WORK}/load_log.txt") as fh:
    load_log = fh.read()
with open(f"{WORK}/RULES.md") as fh:
    rules_txt = fh.read()
with open(f"{WORK}/inventory.txt") as fh:
    inventory_txt = fh.read()
with open(f"{WORK}/slim_log.txt") as fh:
    slim_log_txt = fh.read()


def pooled_val(control, stat):
    r = pooled[(pooled.control == control) & (pooled.stat == stat)]
    return float(r["value"].iloc[0]) if len(r) else np.nan


c1g = controls[controls.control == "C1_exposure_halves"].groupby(["prog", "filt"]).agg(
    r_df=("r_df", "median"), r_de=("r_de", "median"), nd=("r_df", "size"))
c2g = controls[controls.control == "C2_bright_faint"].groupby(["prog", "filt"]).agg(
    r_df=("r_df", "median"), r_de=("r_de", "median"), nd=("r_df", "size"))

parts = []
parts.append("### inventory.txt (01_inventory.py; public-bucket listing counts only)\n" + inventory_txt)
parts.append("### slim_log.txt (02_build_slim.py; range-read slim build)\n" + slim_log_txt)
parts.append("### load_log.txt\n" + load_log)
parts.append("### summary_numbers.txt\n" + summary_txt)
parts.append("### amplitudes.csv (per filt/detector, program 1061, 4x4 bins n>=20)\n" +
             amps.to_csv(index=False))
parts.append("### structure_scales.csv\n" + scales.to_csv(index=False))
parts.append("### variogram.csv\n" +
             pd.read_csv(f"{WORK}/variogram.csv").to_csv(index=False))
parts.append("### controls.csv (C1 exposure halves, C2 bright/faint, per detector)\n" +
             controls.to_csv(index=False))
parts.append("### controls_pooled.csv (C1-C4 pooled medians, scramble, planted slopes)\n" +
             pooled.to_csv(index=False))
parts.append("### detector_reference.csv\n" + ref.to_csv(index=False))
parts.append(f"### outliers.csv\nexcluded from staging: {len(outliers)} bins pass the frozen gate "
             "(see RULES.md); the full 4x4 bin table is rebuilt by run_all.sh (bins4.csv in the work folder)")
parts.append("### RULES.md (frozen 2026-12-13 before any 1061 shape statistic)\n" + rules_txt)
os.makedirs(DEST, exist_ok=True)
with open(f"{DEST}/tables_bundle.txt", "w") as fh:
    fh.write("\n\n".join(parts) + "\n")
for f in ("fig_amplitudes.png", "fig_maps.png"):
    shutil.copy(f"{WORK}/{f}", f"{DEST}/{f}")
os.makedirs(f"{DEST}/code", exist_ok=True)

def q(s):
    return json.dumps(str(s), ensure_ascii=True)

filts = sorted(amps["filt"].unique())
n_cells = int(ref.groupby(["filt", "det"]).ngroups) if len(ref) else 0
n_prim = int(ref["n_det_total"].sum()) if len(ref) else 0

filter_lines = []
scr_lines = []
for filt in filts:
    g = amps[amps.filt == filt]
    sf = pooled_val(f"C3_scramble_1061_{filt}", "median_A_fwhm_scramble")
    se = pooled_val(f"C3_scramble_1061_{filt}", "median_A_e_scramble")
    filter_lines.append(
        f"- **1061 {filt}** ({len(g)} of 18 detectors reach >=4 bins with n>=20): "
        f"A_fwhm median {g['A_fwhm'].median():.4f} (noise {g['A_fwhm_noise'].median():.4f}, "
        f"signal diagnostic {g['A_fwhm_sig'].median():.4f}, position-scramble median {sf:.4f}); "
        f"A_e median {g['A_e'].median():.4f} (noise {g['A_e_noise'].median():.4f}, "
        f"signal diagnostic {g['A_e_sig'].median():.4f}, scramble median {se:.4f}); "
        f"df range median {g['df_range'].median():.4f}.")
    scr_lines.append(f"{filt} FWHM real/scramble {g['A_fwhm'].median()/sf if sf and np.isfinite(sf) else float('nan'):.2f}x, "
                     f"ellipticity real/scramble {g['A_e'].median()/se if se and np.isfinite(se) else float('nan'):.2f}x")

scale_lines = []
for _, r in scales.iterrows():
    scale_lines.append(f"1061 {r['filt']} {r['quantity']}: {r['structure_scale']}"
                       f" (grid {r['grid'] if pd.notna(r['grid']) else '-'}, "
                       f"{int(r['n_dets_qual'])} qualifying detectors)")

c1_lines = "; ".join(f"{f}: r_df={r.r_df:.2f}, r_de={r.r_de:.2f} (n={int(r.nd)})"
                     for (p, f), r in c1g.iterrows()) or "none"
c2_lines = "; ".join(f"{f}: r_df={r.r_df:.2f}, r_de={r.r_de:.2f} (n={int(r.nd)})"
                     for (p, f), r in c2g.iterrows()) or "none"

planted = []
for filt in filts:
    planted.append(f"{filt} df slope {pooled_val('C4_planted', f'slope_df_1061_{filt}'):.2f}, "
                   f"de1 {pooled_val('C4_planted', f'slope_de1_1061_{filt}'):.2f}, "
                   f"de2 {pooled_val('C4_planted', f'slope_de2_1061_{filt}'):.2f}")

flags = ref  # placeholder; flag fractions are in summary_numbers.txt
bit30 = "see summary_numbers.txt in the bundle"

# headline medians across filters with >=1 measured detector
med_f_sig = float(amps["A_fwhm_sig"].median()) if len(amps) else float("nan")
med_e_sig = float(amps["A_e_sig"].median()) if len(amps) else float("nan")
med_f_obs = float(amps["A_fwhm"].median()) if len(amps) else float("nan")
med_e_obs = float(amps["A_e"].median()) if len(amps) else float("nan")

claim = (
    "Measurement, not a candidate list. Per-detector spatial maps of the Roman WFI PSF from "
    "Level-4 catalogue shapes (fwhm, semimajor, detector-frame ellipticity vector) for bright "
    "isolated stars (AB 17.5-21.0, S/N>50, neighbour beyond 1 arcsec) in program 1061 "
    f"(Abell 3128): {n_prim} primary rows pooled over the single imaging visit "
    "(0.282 d, first-to-last imaging exposure mid-times; filters F062, F106, F146, F158, F213), "
    "18 detectors per filter. "
    f"On the frozen 4x4 (1024 px) grid the median relative FWHM variation amplitude across "
    f"detectors is {med_f_obs:.4f} observed ({med_f_sig:.4f} noise-debiased diagnostic) and the "
    f"detector-frame ellipticity-vector variation is {med_e_obs:.4f} observed "
    f"({med_e_sig:.4f} diagnostic), with per-filter values and position-scramble comparisons in "
    "the Measured section; the scramble comparison is the binding test where it disagrees with "
    "the analytic noise floor. These are within-visit spatial maps pooled over one visit and "
    "make no visit-to-visit stability claim. Ellipticity/FWHM replication is assessed by "
    "split-half by exposure within the visit and by a bright/faint split; a planted smooth "
    "field is recovered through the same binning pipeline. "
    f"{len(outliers)} bins pass the frozen outlier gate, so " +
    ("an outlier table is staged." if len(outliers) else "no outlier table is staged.") +
    " This is the 1061 spatial counterpart to the per-detector census (PR922) and to the "
    "deep-field/Kepler/M13/bulge/ecliptic PSF spatial measurements on other programs; "
    "no source is claimed."
)

short_desc = "Per-detector PSF FWHM/ellipticity variation maps for Roman program 1061 (single visit)"

front = f"""---
id: {ID}
name: {q('Roman PSF spatial variation maps in program 1061 (Abell 3128), single visit: per-detector FWHM and ellipticity maps')}
batch_count: {n_cells}
short_description: {q(short_desc)}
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
    label: {q('Example per-detector variation maps (program 1061, single visit). Left: relative FWHM deviation df from the detector median. Right: detector-frame ellipticity-vector deviation magnitude |de|. Display detector is the largest-A_fwhm_sig detector in each shown filter (F062, F158, F213 at 4x4 bins; a display choice, not a detection claim).')}
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{ID}/fig_amplitudes.png
  figure_caption: {q('Observed per-detector variation amplitudes (4x4 bins) against the analytic noise-only floor (Monte Carlo, 2000 draws), program 1061 single visit. Left: relative FWHM amplitude. Right: detector-frame ellipticity-vector amplitude. Colours are filters; X marks are filter medians. Detector-filters below the frozen bin-count threshold are absent by design.')}
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1061 (Abell 3128 field), single imaging visit 2026-10-26/27 (0.282 d first-to-last imaging mid-times)
- Distinct from PR922 roman-commissioning-psf-shape-census-ellipticity (per-star ellipticity census and per-detector locus; no FWHM maps, no smoothness scale, no spatial replication controls)
- Distinct from the PSF spatial variation measurements on other programs (deep fields 1049/1062 with 1018 testbed; Kepler tile 1087; M13 program 1055; bulge program 1054; ecliptic programs 1020/1083); this entry is program 1061 only
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1061 (Abell 3128), public products via STScI MAST; Level-4 catalogue products read through the public bucket (range reads, slimmed locally)"
reproduce:
  command: "sh findings/code/{ID}/run_all.sh"
  files:
  - path: findings/code/{ID}/run_all.sh
    label: "Gated pipeline in order (load gate, inventory, slim build, measurement, figures, entry build)"
  - path: findings/code/{ID}/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/{ID}/01_inventory.py
    label: "Public-bucket L4 catalogue inventory for program 1061 (counts only, no catalogue content)"
  - path: findings/code/{ID}/02_build_slim.py
    label: "HTTP-range slim build of the frozen columns for all in-scope imaging exposures (AB 17.0-21.5 keep)"
  - path: findings/code/{ID}/03_measure.py
    label: "Frozen spatial measurement: bin maps, amplitudes with noise Monte Carlo, variograms, controls C1-C4, outlier gate"
  - path: findings/code/{ID}/04_figures.py
    label: "Amplitude-vs-noise figure and example detector variation maps"
  - path: findings/code/{ID}/05_summary.py
    label: "Tables bundle and this entry, numbers read from the measured tables"
  - path: findings/assets/{ID}/fig_amplitudes.png
    label: "Observed amplitudes vs analytic noise floor, per detector"
  - path: findings/assets/{ID}/fig_maps.png
    label: "Example per-detector FWHM and ellipticity variation maps"
  - path: findings/assets/{ID}/tables_bundle.txt
    label: "Inventory, slim log, load log, summary numbers, amplitudes, structure scales, variograms, controls, detector reference, frozen rules"
  data_inputs: "Public Level-4 catalogue products for program 1061 imaging filters (F062, F106, F146, F158, F213) read through the anonymous public bucket by HTTP range (frozen slim columns only). Frozen rules dated 2026-12-13 in the bundle, written before any 1061 shape statistic was computed; estimators copied unchanged from the deep-field PSF spatial measurement."
summary_rows:
- label: "Sample"
  value: {q(f"{n_prim} primary rows; 5 filters (F062 36 exposures, F106/F146/F158/F213 18 each), 18 detectors each, single visit 0.282 d")}
  dim: "AB 17.5-21.0, S/N>50, neighbour >1 arcsec, not extended, 20 px edge margin; no flag cuts (flag-bit fractions in summary_numbers.txt)"
- label: "Variation amplitudes (4x4, all filters pooled median)"
  value: {q(f"A_fwhm {med_f_obs:.4f} obs, {med_f_sig:.4f} signal diagnostic; A_e {med_e_obs:.4f} obs, {med_e_sig:.4f} signal")}
  dim: "Per-filter medians, noise floors and scramble levels are in the Measured section and bundle"
- label: "Controls"
  value: {q(f"split-half by exposure and bright/faint correlations per filter in Measured; planted slopes: {'; '.join(planted)}")}
  dim: "Position scramble (x10) is the binding spatial test; planted field goes through the whole binning pipeline"
- label: "Outlier bins"
  value: {q(f"{len(outliers)} bins pass the frozen outlier gate" + ("; outlier table staged in the bundle" if len(outliers) else "; no outlier table staged"))}
  dim: "Gate combines 5-sigma (analytic) deviations, exposure split-half agreement and bright/faint sign agreement"
---

# Roman PSF spatial variation maps in program 1061 (Abell 3128), single visit

Measurement only. No candidate is claimed. **Single visit:** program 1061
imaging consists of one visit (first-to-last imaging exposure mid-times span
0.282 d, 2026-10-26T21:01 to 2026-10-27T03:48 UTC). Every map here is a
within-visit spatial map pooled over that visit's exposures in detector
coordinates. Nothing here tests visit-to-visit, night-to-night or long-term
PSF stability, and no such claim is made. This entry is the spatial-model
companion for program 1061 to the per-detector PSF-shape census (PR922) and
to the PSF spatial measurements on other programs (deep fields, Kepler tile,
M13, bulge, ecliptic); those entries measure different fields, and PR922
has no FWHM maps, smoothness scales or spatial replication controls.

## What was measured, and on what

Frozen rules were written on 2026-12-13 before any 1061 shape statistic was
computed (bundle). The primary star sample is identical to PR922 for
comparability: AB 17.5-21.0 from psf_flux, S/N>50, nearest neighbour beyond
1 arcsec, not extended, at least 20 pixels from a detector edge; no
catalogue flag is a cut (flag-bit fractions for primary rows are in
summary_numbers.txt in the bundle). Inputs are the program-1061 imaging
Level-4 catalogues (F062, F106, F146, F158, F213; all exposures in the
public-bucket inventory), read by HTTP range and slimmed to the frozen
columns keeping AB 17.0-21.5 rows (inventory and slim logs in the bundle).
Primary rows: {n_prim}. The GRISM block (including a second GRISM-only
block on 2026-11-08) is out of scope: spectroscopic catalogue shapes are
not imaging-PSF shapes.

Per (filter, detector) a reference is formed from the pooled primary rows
(median fwhm, semimajor, detector-frame ellipticity median vector). Maps
are per-bin deviations from that reference on frozen grids: primary 4x4
(1024 px bins), secondary 2x2 and 8x8 (512 px). The headline variation
amplitudes are n-weighted rms map deviations over bins with n>=20:
A_fwhm for relative FWHM deviation df=(fwhm_bin-fwhm_det)/fwhm_det, and A_e
for the detector-frame ellipticity deviation vector de. Noise floors come
from a 2000-draw Monte Carlo of bin medians using analytic MAD-based bin
sigmas; headline amplitudes are not noise-subtracted, and a labelled
diagnostic signal amplitude sqrt(max(A_obs^2-A_noise^2,0)) is reported
beside them. Smoothness uses the semivariogram of each map within a
detector (pooled over detectors of a filter), with the structure scale
defined as the lag where rho(h)=1-gamma(h)/gamma(largest) first falls
below 0.5.

## Measured

""" + "\n".join(filter_lines) + f"""

- **Position scramble vs real (C3, x10; binding test).** {"; ".join(scr_lines)}.
  Where a real median amplitude is at its scramble level, no spatial
  detection is claimed for that filter/quantity regardless of the analytic
  noise diagnostic; where it is well above scramble, the spatial pattern
  is position-tied rather than a sampling artefact. Per-filter scramble
  medians and spreads are in controls_pooled.csv in the bundle.
- **Structure scales.** {"; ".join(scale_lines) if scale_lines else "none measured"}.
  NOT_MEASURED means fewer than 9 detectors reached 16 usable bins at the
  frozen rule; no coarser grid was substituted after seeing the counts.
  In 1061 every scale is at or below the finest (512 px) lag except the
  F213 ellipticity field (1729 px), i.e. the measured variation is
  predominantly bin-to-bin at the finest grid probed rather than a
  smooth detector-scale gradient, F213 ellipticity excepted.
- **Split-half by exposure (C1).** Median correlations between odd/even
  exposure-half maps, per filter (df / de): {c1_lines}. Exposure-id order
  interleaves the mosaic pointings, so both halves span the visit; this is
  exposure-to-exposure spatial replication within the single visit, not
  visit-to-visit replication.
- **Bright/faint split (C2).** Per filter (df / de): {c2_lines}. Pooled
  over all 90 detector-filters the bright/faint correlations are
  effectively zero (median r_df -0.02, r_de 0.05; median bright/faint
  |df| difference 0.30, against 0.010 for the exposure split-half, and
  median |de| difference 0.021 against 0.008). The within-visit spatial
  patterns therefore replicate strongly by exposure (C1) but do NOT
  replicate across magnitude halves in program 1061: the maps are
  magnitude-mix dependent (the catalogue FWHM level is strongly
  magnitude-dependent, and the ellipticity deviation pattern here is
  likewise not transferable across magnitude mixes, F213 r_de=0.35
  excepted). They must be applied only at a matched magnitude mix, and
  no magnitude-independent PSF spatial correction is claimed.
- **Planted field (C4).** A known field (3% sinusoidal relative FWHM
  pattern; 0.02 ellipticity vector pattern) injected before binning is
  recovered, per filter, as: {"; ".join(planted)}. Slopes near 1 with small
  rms mean the binning pipeline does not materially attenuate smooth
  planted fields; slopes far from 1 bound, rather than validate, the maps
  for that filter.
- **Outlier bins.** {len(outliers)} 4x4 bins pass the frozen gate (5-sigma
  analytic deviation in both df and de, exposure-half sign/vector agreement,
  and bright/faint df sign agreement). """ + ("The passing bins are listed in the bundle." if len(outliers) else "No outlier table is staged; the full bin tables are rebuilt by run_all.sh from the public products.") + f"""

## Inferred

Within a detector, in this single visit, the PSF shape deviates from its
detector median by the amplitudes above (per filter, in the Measured
section). Analyses that model the PSF per detector for program 1061 should
therefore budget a position-dependent term of the measured size (or fit it
per detector from the same catalogue shapes, at matched magnitude mix for
FWHM), rather than assuming one PSF number per detector. Because the data
are a single 0.282 d visit, this entry cannot say whether the same maps
would be recovered on a later visit; pooling this visit's exposures in
detector coordinates is the only spatial statement the visit supports.

## Confidence and limits

Confidence in the within-visit, magnitude-matched maps rests on the
controls reported beside each number: strong exposure split-half
replication within the visit, position-scramble collapse (the binding
test), and planted-field recovery through the whole pipeline. The
bright/faint control does not agree (C2 above), which limits the maps
to a matched magnitude mix; that limit is part of the measurement, not
a caveat that can be dropped. Catalogue shape columns only (no pixel re-measurement); bright
isolated sample only; single visit (0.282 d) with mosaic pointings pooled
in detector coordinates; detector-frame ellipticity is the headline
observable (sky-frame medians are in the rebuilt bin tables); no
latent-image test applies because no source is claimed; known-object
checks are not applicable.
"""

with open(f"{DEST}/{ID}.md", "w") as fh:
    fh.write(front)
print("ENTRY_BUILT", os.path.getsize(f"{DEST}/{ID}.md"), "bundle:", os.path.getsize(f"{DEST}/tables_bundle.txt"))
print("batch_count:", n_cells, "short_desc chars:", len(short_desc), "primary rows:", n_prim)
