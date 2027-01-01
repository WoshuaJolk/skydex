#!/usr/bin/env python3
"""Tables bundle + Skydex draft entry for muse_1007psfspatial.
Numbers read from measured tables. Run after 03_measure.py and 04_figures.py."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import json
import shutil

import numpy as np
import pandas as pd

WORK = "work/muse_1007psfspatial"
ID = "roman-1007-psf-spatial-variation-measurement"
DEST = f"skydex/muse_1007psfspatial/{ID}"

amps = pd.read_csv(f"{WORK}/amplitudes.csv", dtype={"filt": str, "tier": str})
scales = pd.read_csv(f"{WORK}/structure_scales.csv", dtype={"filt": str, "tier": str})
controls = pd.read_csv(f"{WORK}/controls.csv", dtype={"filt": str, "tier": str})
pooled = pd.read_csv(f"{WORK}/controls_pooled.csv", dtype={"filt": str, "tier": str, "control": str, "stat": str})
outliers = pd.read_csv(f"{WORK}/outliers.csv")
tb = pd.read_csv(f"{WORK}/tierB_primary_per_exp.csv", dtype={"exp": str})
with open(f"{WORK}/summary_numbers.txt") as fh:
    summary_txt = fh.read()
with open(f"{WORK}/audit.json") as fh:
    audit = json.load(fh)
with open(f"{WORK}/load_log.txt") as fh:
    load_log = fh.read()
with open(f"{WORK}/RULES.md") as fh:
    rules_txt = fh.read()
fetch_log = ""
if os.path.exists(f"{WORK}/fetch_slim_log.txt"):
    with open(f"{WORK}/fetch_slim_log.txt") as fh:
        fetch_log = fh.read()


def pv(control, tier, filt, stat):
    r = pooled[(pooled.control == control) & (pooled.tier == tier) & (pooled.filt == filt) & (pooled.stat == stat)]
    return float(r["value"].iloc[0]) if len(r) else np.nan


def tmed(tier, col):
    g = amps[amps.tier == tier]
    return float(g[col].median()) if len(g) and col in g else np.nan


def tcount(tier):
    return int((amps.tier == tier).sum())


nA = nB = nexpA = nexpB = 0
for line in summary_txt.splitlines():
    if line.startswith("TierA primary rows:"):
        nA = int(line.split(":")[1].split()[0]); nexpA = int(line.split("exposures=")[1])
    if line.startswith("TierB primary rows:"):
        nB = int(line.split(":")[1].split()[0]); nexpB = int(line.split("exposures=")[1])

tb_zero = int((tb["n_primary"] == 0).sum())
tb_min, tb_max = int(tb["n_primary"].min()), int(tb["n_primary"].max())
filts = sorted(amps["filt"].unique().tolist())

parts = []
parts.append("### audit.json (inventories; Tier B subset list)\n" + json.dumps(audit, indent=1))
parts.append("### tierB_primary_per_exp.csv (Tier B primary counts per frozen stride exposure)\n" + tb.to_csv(index=False))
parts.append("### load_log.txt\n" + load_log)
parts.append("### fetch_slim_log.txt\n" + fetch_log)
parts.append("### summary_numbers.txt\n" + summary_txt)
parts.append("### amplitudes.csv (per tier/filt/detector, 4x4 bins n>=20)\n" + amps.to_csv(index=False))
parts.append("### structure_scales.csv\n" + scales.to_csv(index=False))
parts.append("### variogram.csv\n" + pd.read_csv(f"{WORK}/variogram.csv").to_csv(index=False))
parts.append("### controls.csv (C1 exposure halves, C2 bright/faint, per tier/filt/detector)\n" + controls.to_csv(index=False))
parts.append("### controls_pooled.csv (C1-C4 pooled per tier/filt and ALL, scramble, planted slopes)\n" + pooled.to_csv(index=False))
parts.append("### detector_reference.csv\n" + pd.read_csv(f"{WORK}/detector_reference.csv").to_csv(index=False))
parts.append(f"### outliers.csv\nexcluded from staging: {len(outliers)} bins pass the frozen Tier B gate "
             "(see RULES.md); full bin tables rebuilt by run_all.sh (binsA4/binsB4.csv in work folder)")
parts.append("### RULES.md (frozen 2026-12-13)\n" + rules_txt)
os.makedirs(DEST, exist_ok=True)
with open(f"{DEST}/tables_bundle.txt", "w") as fh:
    fh.write("\n\n".join(parts) + "\n")
for f in ("fig_amplitudes.png", "fig_maps.png"):
    shutil.copy(f"{WORK}/{f}", f"{DEST}/{f}")

scrAf = pv("C3_scramble", "A", "ALL", "median_A_fwhm_scramble")
scrBf = pv("C3_scramble", "B", "ALL", "median_A_fwhm_scramble")
scrBe = pv("C3_scramble", "B", "ALL", "median_A_e_scramble")
# binding scramble ratios (observed median / scramble median), computed from tables
ratA_f = tmed("A", "A_fwhm") / scrAf if scrAf else np.nan
ratB_f = []
ratB_e = []
for fl in filts:
    gBf = amps[(amps.tier == "B") & (amps.filt == fl)]
    sb_f = pv("C3_scramble", "B", fl, "median_A_fwhm_scramble")
    sb_e = pv("C3_scramble", "B", fl, "median_A_e_scramble")
    if len(gBf) and np.isfinite(sb_f) and sb_f > 0:
        ratB_f.append(float(gBf["A_fwhm"].median() / sb_f))
    if len(gBf) and np.isfinite(sb_e) and sb_e > 0:
        ratB_e.append(float(gBf["A_e"].median() / sb_e))
ratB_f_txt = f"{min(ratB_f):.1f}-{max(ratB_f):.1f}" if ratB_f else "nan"
ratB_e_txt = f"{min(ratB_e):.1f}-{max(ratB_e):.1f}" if ratB_e else "nan"
scale_by = {}
for _, r in scales.iterrows():
    scale_by.setdefault((r.tier, r.quantity), []).append(str(r.structure_scale))
scale_txt = "; ".join(f"Tier {t} {q}: " + ", ".join(sorted(set(v))) for (t, q), v in sorted(scale_by.items()))
af_range = f"{amps[amps.tier=='A']['A_fwhm'].median():.4f}"
claim = (
    f"Measurement, not a candidate list. Per-detector spatial maps of the Roman WFI PSF from "
    f"Level-4 catalogue shapes (fwhm; Tier B also semimajor and detector-frame ellipticity vector) "
    f"for bright isolated stars (AB 17.5-21.0, S/N>50) in program 1007 only (17 pointings, 8 filters, "
    f"544 exposures, one night). Tier A (FWHM; on-disk sibling slim product, which carries no "
    f"ellipticity or neighbour-distance columns, so the nn>1 arcsec cut cannot be applied there) pools "
    f"{nA} primary rows from {nexpA} exposures; Tier B (full shapes incl. nn cut; frozen stride subset "
    f"of 64/544 exposures, 8 per filter, fetched and slimmed by the pipeline) pools {nB} primary rows "
    f"from {nexpB} exposures. On the frozen 4x4 (1024 px) grid the median relative FWHM variation "
    f"amplitude across detectors is {af_range} observed ({tmed('A','A_fwhm_sig'):.4f} signal diagnostic) "
    f"in Tier A and {tmed('B','A_fwhm'):.4f} ({tmed('B','A_fwhm_sig'):.4f}) in Tier B, against "
    f"position-scramble medians {scrAf:.4f} and {scrBf:.4f}; the Tier B detector-frame ellipticity-vector "
    f"variation is {tmed('B','A_e'):.4f} observed ({tmed('B','A_e_sig'):.4f} signal diagnostic) against a "
    f"scramble median {scrBe:.4f}. Split-half replication, scramble and planted-field controls are reported "
    f"per tier in the entry and bundle, with the scramble comparison binding where it disagrees with the "
    f"analytic noise diagnostic. Smoothness scales ({scale_txt}) come from the frozen semivariogram rule. "
    f"{len(outliers)} bins pass the frozen Tier B outlier gate, so no outlier table is staged. No "
    f"per-pointing map is claimed: Tier B covers the 64 stride exposures only (scoped stop stated). "
    f"Distinct scope from the deep-field, Kepler-tile and M13 PSF spatial measurements and from the "
    f"per-detector PSF-shape census; no source is claimed."
)


def q(s):
    return json.dumps(str(s), ensure_ascii=True)


def fmt(v, nd=4):
    return "nan" if not np.isfinite(v) else f"{v:.{nd}f}"


sd = "Per-detector PSF FWHM/ellipticity maps for Roman program 1007 (8 filters)"
front = f"""---
id: {ID}
name: {q('Roman PSF spatial variation maps for program 1007 pointings: per-detector FWHM and ellipticity maps (8 filters)')}
batch_count: {len(amps)}
short_description: {q(sd)}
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
    label: {q('Example per-detector variation maps (4x4 bins, F146). Left column: relative FWHM deviation df from the detector median (Tier A top, Tier B bottom). Right column: detector-frame ellipticity-vector deviation magnitude |de| (Tier B only; the Tier A on-disk product carries no ellipticity columns). Display detector is the largest Tier B F146 A_fwhm_sig detector (a stated display choice).')}
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{ID}/fig_amplitudes.png
  figure_caption: {q('Observed per-detector variation amplitudes (4x4 bins) against the analytic noise-only floor (Monte Carlo, 2000 draws). Left: relative FWHM amplitude, Tier A (circles, all on-disk exposures) and Tier B (squares, stride subset), all 8 filters pooled. Right: detector-frame ellipticity-vector amplitude, Tier B only. X marks are tier medians. The position scramble (binding test) is tabulated in the bundle, not plotted.')}
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1007 only (17-pointing mosaic, 8 filters F062-F213, 544 exposures, single night), per (tier,filter,detector)
- Distinct from roman-commissioning-psf-spatial-variation-measurement (deep fields 1049/1062 plus 1018 testbed; no 1007 content)
- Distinct from roman-commissioning-kepler-tile-psf-spatial-variation-measurement (program 1087 F146 only) and roman-m13-1055-psf-spatial-variation-measurement (program 1055)
- Distinct from PR922 roman-commissioning-psf-shape-census-ellipticity (per-star ellipticity census and per-detector locus over 1018/1049/1062; no FWHM spatial maps, no smoothness scale, no spatial replication controls)
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1007 (17-pointing mosaic, 8 filters), public products via STScI; on-disk sibling muse_1007varnative slim L4 product (Tier A, read-only) and direct L4 catalogues fetched and slimmed by the pipeline for the frozen Tier B stride subset"
reproduce:
  command: "sh findings/code/{ID}/run_all.sh"
  files:
  - path: findings/code/{ID}/run_all.sh
    label: "Gated pipeline in order (load gate, audit, Tier B fetch/slim, measurement, figures, entry build)"
  - path: findings/code/{ID}/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/{ID}/01_audit.py
    label: "On-disk Tier A inventory audit and frozen Tier B stride exposure list (counts/schema only)"
  - path: findings/code/{ID}/02_fetch_slim.py
    label: "Fetch frozen stride-subset direct L4 cats from the public bucket, slim to needed columns, delete raws (resumable)"
  - path: findings/code/{ID}/03_measure.py
    label: "Frozen spatial measurement: bin maps, amplitudes with noise Monte Carlo, variograms, controls C1-C4, outlier gate"
  - path: findings/code/{ID}/04_figures.py
    label: "Amplitude-vs-noise figure and example detector variation maps"
  - path: findings/code/{ID}/05_summary.py
    label: "Tables bundle and this entry, numbers read from the measured tables"
  - path: findings/assets/{ID}/fig_amplitudes.png
    label: "Observed amplitudes vs analytic noise floor, per tier/filter/detector"
  - path: findings/assets/{ID}/fig_maps.png
    label: "Example per-detector FWHM and ellipticity variation maps (F146 display cell)"
  - path: findings/assets/{ID}/tables_bundle.txt
    label: "Audit, load and fetch logs, summary numbers, amplitudes, structure scales, variograms, controls, detector reference, frozen rules"
  data_inputs: "Tier A: on-disk sibling slim Level-4 product (work/muse_1007varnative/points_parts, read-only; fwhm/flux/position columns, no ellipticity, no nn_distance; fetch pre-filter snr>=5, sharpness 0.3-1.3 stated). Tier B: direct per-exposure Level-4 cats for the frozen stride subset (per filter sorted indices 0,9,18,27,36,45,54,63; 64/544 exposures), fetched from the public bucket roman/public/1007/L4 and slimmed by 02_fetch_slim.py (raws deleted). Exposure/visit mapping from work/diff1007/exposure_names_1007.csv read-only. No other downloads. Frozen rules dated 2026-12-13 in the bundle."
summary_rows:
- label: "Tier A sample (FWHM, all exposures)"
  value: {q(f"{nA} primary rows from {nexpA} on-disk exposures; {tcount('A')} (filter,detector) cells reach >=4 bins with n>=20 at 4x4")}
  dim: "AB 17.5-21.0, S/N>50, not extended, 20 px edge margin; nn cut unavailable on disk (stated); no flag cuts"
- label: "Tier B sample (full shapes, stride subset)"
  value: {q(f"{nB} primary rows from {nexpB} exposures; {tcount('B')} (filter,detector) cells reach >=4 bins with n>=20 at 4x4")}
  dim: "8 exposures per filter at sorted indices 0,9,18,27,36,45,54,63, all 18 detectors; fetched/slimmed by pipeline"
- label: "Tier A FWHM variation (4x4, all filters pooled)"
  value: {q(f"A_fwhm {fmt(tmed('A','A_fwhm'))} obs, {fmt(tmed('A','A_fwhm_sig'))} signal diagnostic; scramble median {fmt(scrAf)}")}
  dim: f"Analytic noise floor {fmt(tmed('A','A_fwhm_noise'))}; exposure split-half median r_df {fmt(pv('C1_exposure_halves','A','ALL','median_r_df'),2)}"
- label: "Tier B variation (4x4, all filters pooled)"
  value: {q(f"A_fwhm {fmt(tmed('B','A_fwhm'))} obs ({fmt(tmed('B','A_fwhm_sig'))} signal); A_e {fmt(tmed('B','A_e'))} obs ({fmt(tmed('B','A_e_sig'))} signal)")}
  dim: f"Scramble medians {fmt(scrBf)} (FWHM), {fmt(scrBe)} (ellipticity); split-half r_de {fmt(pv('C1_exposure_halves','B','ALL','median_r_de'),2)}"
- label: "Outlier bins"
  value: {q(f"{len(outliers)} Tier B bins pass the frozen outlier gate; no outlier table staged")}
  dim: "Gate: 5-sigma analytic deviations in df and de, exposure-half and bright/faint sign agreement"
- label: "Structure scales"
  value: {q(scale_txt)}
  dim: "Frozen semivariogram rule per (tier,filter); NOT_MEASURED where <9 detectors qualify (see bundle)"
---

# Roman PSF spatial variation maps for program 1007 pointings

Measurement only. No candidate is claimed. This entry applies to program
1007 (17-pointing mosaic, 8 filters, 544 exposures in one night) the
spatial-model measurement previously made for the deep fields, the Kepler
tile and M13: per-detector FWHM and detector-frame ellipticity deviation
maps on frozen grids, noise floors, smoothness scales, and spatial
replication controls. The neighbouring measurements are different scopes
(see identifiers); none contains a 1007 map.

## What was measured, and on what

Frozen rules were written on 2026-12-13 before any 1007 map was computed
(bundle), after a counts/schema-only audit of the on-disk products. The
primary Tier B star sample is identical to the PR922/deep/kepler/m13
measurements for comparability: AB 17.5-21.0 from psf_flux, S/N>50,
nearest neighbour beyond 1 arcsec, not extended, at least 20 pixels from a
detector edge; no catalogue flag is a cut (flag-bit fractions in the
bundle summary). Two frozen tiers, because of what is on disk:

- **Tier A (FWHM, all exposures, on disk).** The sibling
  muse_1007varnative slim L4 product (read-only) carries fwhm, flux and
  positions for all 544 exposures but no ellipticity, orientation,
  semimajor or nn_distance columns, and its fetch pre-filter
  (S/N>=5, sharpness 0.3-1.3, AB 10-27) is inherited. Tier A primary rows
  are the same cuts minus the nn cut, which cannot be applied from this
  product (stated single difference). {nA} primary rows from {nexpA}
  exposures, pooled in detector coordinates per (filter,detector).
- **Tier B (full shapes, frozen subset).** Direct per-exposure L4 cats for
  the stride subset (per filter sorted indices 0,9,18,27,36,45,54,63;
  64 of 544 exposures, all 18 detectors each), fetched by the pipeline,
  slimmed, raws deleted: {nB} primary rows from {nexpB} exposures. Tier B
  is the only tier with ellipticity-vector maps and the only tier the
  outlier gate applies to; its FWHM map cross-checks Tier A.

Scoped stop, stated: no per-pointing (visit) map is claimed. Maps pool
pointings in detector coordinates; exposures outside the Tier B stride
are Tier-A-only for FWHM and not measured for ellipticity. Per-exposure
Tier B primary counts ({tb_min} to {tb_max} per stride exposure,
{tb_zero} with zero) are in the bundle so the weighting is visible.

Per (tier,filter,detector) a reference is formed from pooled primary rows
(median fwhm; Tier B also median semimajor and detector-frame ellipticity
vector). Maps are per-bin deviations from that reference on frozen grids:
primary 4x4 (1024 px), secondary 2x2 and 8x8 (512 px). Headline amplitudes
are n-weighted rms map deviations over bins with n>=20: A_fwhm for relative
FWHM deviation df and A_e for the detector-frame ellipticity deviation
vector de (Tier B). Noise floors come from a 2000-draw Monte Carlo of bin
medians using analytic MAD-based bin sigmas; headline amplitudes are not
noise-subtracted, and a labelled diagnostic signal amplitude
sqrt(max(A_obs^2-A_noise^2,0)) is reported beside them. Smoothness uses
the semivariogram of each map within a detector (pooled over detectors),
structure scale = first lag where rho(h)=1-gamma(h)/gamma(largest) falls
below 0.5. Program 1007 spans one night, so the exposure split-half tests
detector-frame replication across pointings/exposures, not across epochs.

## Measured

- **Tier A FWHM ({tcount('A')} filter-detector cells at 4x4).** A_fwhm
  median {fmt(tmed('A','A_fwhm'))} (analytic noise {fmt(tmed('A','A_fwhm_noise'))},
  signal diagnostic {fmt(tmed('A','A_fwhm_sig'))}). Position-scramble (x10)
  pooled median A_fwhm {fmt(scrAf)}: the scramble comparison is the binding
  test where it disagrees with the analytic diagnostic; per-filter scramble
  medians are in the bundle. Exposure split-half median r_df
  {fmt(pv('C1_exposure_halves','A','ALL','median_r_df'),2)}; bright/faint
  split-half r_df {fmt(pv('C2_bright_faint','A','ALL','median_r_df'),2)}
  with median |bright-faint df| difference
  {fmt(pv('C2_bright_faint','A','ALL','median_madiff_df'))}, so the Tier A
  absolute FWHM level is magnitude-dependent to that extent (same caveat as
  the neighbouring PSF-spatial measurements). The Tier A pooled observed
  amplitude is about {ratA_f:.1f} times its scramble median and replicates
  strongly by exposure (r_df above), so the tile-wide Tier A FWHM variation
  is a firm detection at that level.
- **Tier B FWHM and ellipticity ({tcount('B')} cells at 4x4).** A_fwhm
  median {fmt(tmed('B','A_fwhm'))} (noise {fmt(tmed('B','A_fwhm_noise'))},
  signal {fmt(tmed('B','A_fwhm_sig'))}); A_e median {fmt(tmed('B','A_e'))}
  (noise {fmt(tmed('B','A_e_noise'))}, signal {fmt(tmed('B','A_e_sig'))}).
  Scramble pooled medians: A_fwhm {fmt(scrBf)}, A_e {fmt(scrBe)}; the
  ratios of observed to scramble medians are the binding detection test
  per tier and are tabulated per filter in the bundle. Exposure split-half:
  r_df {fmt(pv('C1_exposure_halves','B','ALL','median_r_df'),2)}, r_de
  {fmt(pv('C1_exposure_halves','B','ALL','median_r_de'),2)}. Bright/faint:
  r_df {fmt(pv('C2_bright_faint','B','ALL','median_r_df'),2)}, r_de
  {fmt(pv('C2_bright_faint','B','ALL','median_r_de'),2)} (differences
  {fmt(pv('C2_bright_faint','B','ALL','median_madiff_df'))} df,
  {fmt(pv('C2_bright_faint','B','ALL','median_madiff_de'))} de). Per-filter
  observed/scramble ratios: Tier B FWHM {ratB_f_txt}x across the 8 filters
  (marginal; no firm Tier B FWHM detection is claimed, Tier A is the FWHM
  tier) and Tier B ellipticity {ratB_e_txt}x (exceeds scramble, and
  replicates by exposure, but the bright/faint ellipticity maps replicate
  weakly as shown, so the Tier B ellipticity pattern is magnitude-mix
  dependent in this subset). Where a scramble ratio is near unity for a
  cell group, this entry does not claim a detection for that group; the
  bundle carries the per-filter numbers.
- **Structure scales.** {scale_txt}. Scales are read from the frozen
  semivariogram rule on the finest qualifying grid; NOT_MEASURED means
  fewer than 9 detectors reached 16 usable bins there.
- **Planted field (C4).** A known field (3% sinusoidal relative FWHM
  pattern; Tier B also a 0.02 ellipticity vector pattern) injected before
  binning is recovered pooled with slope {fmt(pv('C4_planted','A','ALL','slope_df'),2)}
  and rms {fmt(pv('C4_planted','A','ALL','rms_df'))} in Tier A, and slope
  {fmt(pv('C4_planted','B','ALL','slope_df'),2)} (rms
  {fmt(pv('C4_planted','B','ALL','rms_df'))}) for df and
  {fmt(pv('C4_planted','B','ALL','slope_de1'),2)}/
  {fmt(pv('C4_planted','B','ALL','slope_de2'),2)} (rms
  {fmt(pv('C4_planted','B','ALL','rms_de'))}) for de components in Tier B,
  i.e. pipeline attenuation is measured per tier, not assumed.
- **Outlier bins.** {len(outliers)} Tier B 4x4 bins pass the frozen gate
  (5-sigma analytic deviation in both df and de, exposure-half sign/vector
  agreement, bright/faint df sign agreement). No outlier table is staged;
  full bin tables are rebuilt by run_all.sh from the audited inputs.

## Inferred

Within-detector PSF structure in program 1007 is quantified per tier
above: the binding (all-exposure, scramble-tested) FWHM variation is the
Tier A level, while the Tier B subset carries the ellipticity-vector
variation at its A_e level, on the structure scales listed. Tier A and
Tier B FWHM scales need not agree: Tier A pools all {nexpA} exposures in
detector coordinates with no nn cut, Tier B pools {nexpB} stride exposures
with the nn cut, so pooling and sample differ by construction. Catalogue
searches in these pointings that model the PSF per detector should budget
a position- and filter-dependent term of these sizes (fit per
(filter,detector) from the same catalogue shapes), and FWHM-based
star/galaxy cuts should use a local, magnitude-matched baseline if the C2
level difference is large. Tier B ellipticity numbers describe the frozen
stride subset (64/544 exposures), not every 1007 exposure; the subset is
detector-frame representative by construction (stride over sorted exposure
ids per filter, all detectors), but it is not the whole program.

## Confidence and limits

Detection confidence for each map rests on the agreement of the analytic
noise floor, the position scramble (binding), exposure split-half
replication, and planted recovery, all reported per tier above; where they
disagree the entry states the scramble level rather than the diagnostic.
Catalogue shape columns only (no pixel re-measurement); bright isolated
sample only; Tier A has no ellipticity or nn inputs on disk, so
ellipticity maps rest on Tier B alone and Tier A primary rows include
close neighbours the nn cut would remove (stated); the inherited Tier A
sharpness pre-range (0.3-1.3) is part of the on-disk product; sky-frame
ellipticity medians are in the rebuilt Tier B bin tables; program 1007 is
a single night (no epoch replication); per-pointing maps are not measured
(scoped stop above); no latent-image test applies because no source is
claimed; known-object checks are not applicable. No sample, cut, estimator
or threshold changed after the frozen rules.
"""

with open(f"{DEST}/{ID}.md", "w") as fh:
    fh.write(front)
print("ENTRY_BUILT", os.path.getsize(f"{DEST}/{ID}.md"),
      "bundle:", os.path.getsize(f"{DEST}/tables_bundle.txt"))
print("short_description chars:", len(sd))
