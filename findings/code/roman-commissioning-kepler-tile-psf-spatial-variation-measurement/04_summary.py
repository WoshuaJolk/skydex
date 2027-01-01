#!/usr/bin/env python3
"""Build tables bundle + Skydex draft entry for muse_keplerpsfspatial from the
measured tables. Numbers are read from the tables, not transcribed.
Run from the project root after 02_measure.py and 03_figures.py."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import json
import shutil

import numpy as np
import pandas as pd

WORK = "work/muse_keplerpsfspatial"
ID = "roman-commissioning-kepler-tile-psf-spatial-variation-measurement"
DEST = f"skydex/muse_keplerpsfspatial/{ID}"

amps = pd.read_csv(f"{WORK}/amplitudes.csv", dtype={"prog": str, "filt": str})
scales = pd.read_csv(f"{WORK}/structure_scales.csv", dtype={"prog": str, "filt": str})
controls = pd.read_csv(f"{WORK}/controls.csv", dtype={"prog": str, "filt": str})
pooled = pd.read_csv(f"{WORK}/controls_pooled.csv", dtype={"control": str, "tier": str, "stat": str})
outliers = pd.read_csv(f"{WORK}/outliers.csv")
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

# Tier B per-exposure primary counts (diagnostic counts file, written post-measure)
tb_counts = pd.read_csv(f"{WORK}/tierB_primary_per_exp.csv", dtype={"exp": str})
tb_sorted = tb_counts.sort_values("exp")
tb_first9_share = float(tb_sorted["n_primary"].iloc[:9].sum() / tb_sorted["n_primary"].sum())
tb_zero = int((tb_counts["n_primary"] == 0).sum())
tb_min, tb_max = int(tb_counts["n_primary"].min()), int(tb_counts["n_primary"].max())


def pv(control, tier, stat):
    r = pooled[(pooled.control == control) & (pooled.tier == tier) & (pooled.stat == stat)]
    return float(r["value"].iloc[0]) if len(r) else np.nan


def tmed(tier, col):
    g = amps[amps.tier == tier]
    return float(g[col].median()) if len(g) else np.nan


def tcount(tier):
    return int((amps.tier == tier).sum())


# primary counts parsed from summary_numbers.txt (first two lines)
nA = nB = nexpA = nexpB = 0
for line in summary_txt.splitlines():
    if line.startswith("TierA primary rows:"):
        nA = int(line.split(":")[1].split()[0]); nexpA = int(line.split("exposures=")[1])
    if line.startswith("TierB primary rows:"):
        nB = int(line.split(":")[1].split()[0]); nexpB = int(line.split("exposures=")[1])

c1A = controls[(controls.control == "C1_exposure_halves") & (controls.tier == "A")]
c1B = controls[(controls.control == "C1_exposure_halves") & (controls.tier == "B")]
c2A = controls[(controls.control == "C2_bright_faint") & (controls.tier == "A")]
c2B = controls[(controls.control == "C2_bright_faint") & (controls.tier == "B")]

parts = []
parts.append("### audit.json (inventories; Tier B subset list abbreviated)\n" +
             json.dumps({"tierA": audit["tierA"],
                         "tierB_keys": {k: v for k, v in audit["tierB_keys"].items() if k != "subset"}},
                        indent=1))
parts.append("### tierB_primary_per_exp.csv (Tier B primary counts per stride exposure)\n" +
             tb_counts.to_csv(index=False))
parts.append("### load_log.txt\n" + load_log)
parts.append("### fetch_slim_log.txt\n" + fetch_log)
parts.append("### summary_numbers.txt\n" + summary_txt)
parts.append("### amplitudes.csv (per tier/detector, 4x4 bins n>=20)\n" + amps.to_csv(index=False))
parts.append("### structure_scales.csv\n" + scales.to_csv(index=False))
parts.append("### controls.csv (C1 exposure halves, C2 bright/faint, per detector)\n" +
             controls.to_csv(index=False))
parts.append("### controls_pooled.csv (C1-C4 pooled medians, scramble, planted slopes)\n" +
             pooled.to_csv(index=False))
parts.append("### detector_reference.csv\n" +
             pd.read_csv(f"{WORK}/detector_reference.csv").to_csv(index=False))
parts.append(f"### outliers.csv\nexcluded from staging: {len(outliers)} bins pass the frozen gate "
             "(see RULES.md); the full 4x4 bin tables are rebuilt by run_all.sh (binsA4/binsB4.csv in the work folder)")
parts.append("### RULES.md (frozen 2026-12-13)\n" + rules_txt)
os.makedirs(DEST, exist_ok=True)
with open(f"{DEST}/tables_bundle.txt", "w") as fh:
    fh.write("\n\n".join(parts) + "\n")
for f in ("fig_amplitudes.png", "fig_maps.png"):
    shutil.copy(f"{WORK}/{f}", f"{DEST}/{f}")

scale_lines = "; ".join(f"tier {r.tier} {r.quantity}: {r.structure_scale} "
                        f"(grid {r.grid if pd.notna(r.grid) else '-'}, {int(r.n_dets_qual)} qualifying detectors)"
                        for _, r in scales.iterrows())

claim = (
    f"Measurement, not a candidate list. Per-detector spatial maps of the Roman WFI PSF from "
    f"Level-4 catalogue shapes (fwhm, and Tier B semimajor and detector-frame ellipticity vector) "
    f"for bright isolated stars (AB 17.5-21.0, S/N>50, neighbour beyond 1 arcsec) in Kepler-tile "
    f"program 1087, F146 only. Tier A (FWHM; on-disk pm slim product, which carries no ellipticity "
    f"columns) pools {nA} primary rows from {nexpA} on-disk exposures; Tier B (full shapes; frozen "
    f"every-40th-exposure stride subset of direct L4 cats fetched and slimmed by the pipeline) pools "
    f"{nB} primary rows from {nexpB} exposures. On the frozen 4x4 (1024 px) grid the median relative "
    f"FWHM variation amplitude across a detector is {tmed('A','A_fwhm'):.4f} observed "
    f"({tmed('A','A_fwhm_sig'):.4f} signal diagnostic) in Tier A and {tmed('B','A_fwhm'):.4f} "
    f"({tmed('B','A_fwhm_sig'):.4f}) in Tier B, against position-scramble medians "
    f"{pv('C3_scramble','A','median_A_fwhm_scramble'):.4f} and {pv('C3_scramble','B','median_A_fwhm_scramble'):.4f}; "
    f"the Tier B detector-frame ellipticity-vector variation is {tmed('B','A_e'):.4f} observed "
    f"({tmed('B','A_e_sig'):.4f} signal diagnostic) against a scramble median "
    f"{pv('C3_scramble','B','median_A_e_scramble'):.4f}. Split-half replication, scramble and planted-field "
    f"controls are reported per tier in the entry and bundle, with the scramble comparison binding "
    f"where it disagrees with the analytic noise diagnostic. Smoothness scales come from the frozen "
    f"semivariogram rule. {len(outliers)} bins pass the frozen outlier gate, so no outlier table is "
    f"staged. Distinct scope from the deep-field PSF spatial measurement (1049/1062/1018) and from the "
    f"per-detector PSF-shape census; no source is claimed."
)


def q(s):
    return json.dumps(str(s), ensure_ascii=True)


tA_noise = tmed("A", "A_fwhm_noise"); c1A_r = float(c1A["r_df"].median())
scrBf = pv("C3_scramble", "B", "median_A_fwhm_scramble")
scrBe = pv("C3_scramble", "B", "median_A_e_scramble")
c1B_rde = float(c1B["r_de"].median())


front = f"""---
id: {ID}
name: {q('Roman PSF spatial variation maps in the Kepler tile (program 1087, F146): per-detector FWHM and ellipticity maps')}
batch_count: 36
short_description: {q('Per-detector PSF FWHM/ellipticity variation maps for Kepler tile 1087 F146')}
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
    label: {q('Example per-detector variation maps (4x4 bins). Left: relative FWHM deviation df from the detector median. Right: detector-frame ellipticity-vector deviation magnitude |de| (Tier B only; the Tier A pm slim product carries no ellipticity columns). Display detector is the largest-A_fwhm_sig detector in each tier (a display choice): Tier A pools all on-disk exposures, Tier B is the frozen stride subset.')}
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{ID}/fig_amplitudes.png
  figure_caption: {q('Observed per-detector variation amplitudes (4x4 bins) against the analytic noise-only floor (Monte Carlo, 2000 draws). Left: relative FWHM amplitude, Tier A (circles, all on-disk exposures) and Tier B (squares, stride subset). Right: detector-frame ellipticity-vector amplitude, Tier B only. X marks are tier medians.')}
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1087 (Kepler tile), F146 only
- Distinct from roman-commissioning-psf-spatial-variation-measurement (deep fields 1049/1062 plus 1018 testbed; no 1087 content)
- Distinct from PR922 roman-commissioning-psf-shape-census-ellipticity (per-star ellipticity census and per-detector locus over other programs; no FWHM maps, no smoothness scale, no spatial replication controls)
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1087 (Kepler tile), F146, public products via STScI MAST; on-disk pm slim L4 product (Tier A, read-only) and direct L4 catalogues fetched and slimmed by the pipeline (Tier B)"
reproduce:
  command: "sh findings/code/{ID}/run_all.sh"
  files:
  - path: findings/code/{ID}/run_all.sh
    label: "Gated pipeline in order (load gate, audit, Tier B fetch/slim, measurement, figures, entry build)"
  - path: findings/code/{ID}/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/{ID}/00_fetch_slim.py
    label: "Fetch frozen stride-subset direct L4 cats from the public bucket, slim to needed columns, delete raws (resumable)"
  - path: findings/code/{ID}/01_audit.py
    label: "On-disk Tier A inventory audit and frozen Tier B stride exposure list (counts/schema only)"
  - path: findings/code/{ID}/02_measure.py
    label: "Frozen spatial measurement: bin maps, amplitudes with noise Monte Carlo, variograms, controls C1-C4, outlier gate"
  - path: findings/code/{ID}/03_figures.py
    label: "Amplitude-vs-noise figure and example detector variation maps"
  - path: findings/code/{ID}/04_summary.py
    label: "Tables bundle and this entry, numbers read from the measured tables"
  - path: findings/assets/{ID}/fig_amplitudes.png
    label: "Observed amplitudes vs analytic noise floor, per detector and tier"
  - path: findings/assets/{ID}/fig_maps.png
    label: "Example per-detector FWHM and ellipticity variation maps"
  - path: findings/assets/{ID}/tables_bundle.txt
    label: "Audit, load and fetch logs, summary numbers, amplitudes, structure scales, controls, detector reference, frozen rules"
  data_inputs: "Tier A: on-disk pm slim Level-4 product in the project repository (work/pm/kepler1087/roman, read-only; fwhm/flux/position columns, no ellipticity). Tier B: direct per-exposure Level-4 cats for the frozen every-40th-exposure stride subset, fetched from the public bucket roman/public/1087/L4 and slimmed by 00_fetch_slim.py (raws deleted). No other downloads. Frozen rules dated 2026-12-13 in the bundle."
summary_rows:
- label: "Tier A sample (FWHM, tile-wide)"
  value: {q(f"{nA} primary rows from {nexpA} on-disk exposures; {tcount('A')} of 18 detectors reach >=4 bins with n>=20 at 4x4")}
  dim: "AB 17.5-21.0, S/N>50, neighbour >1 arcsec, not extended, 20 px edge margin; no flag cuts"
- label: "Tier B sample (full shapes, stride subset)"
  value: {q(f"{nB} primary rows from {nexpB} exposures; {tcount('B')} of 18 detectors reach >=4 bins with n>=20 at 4x4")}
  dim: "Every 40th direct F146 exposure in sorted key order, all 18 detectors; fetched and slimmed by the pipeline"
- label: "Tier A FWHM variation (4x4)"
  value: {q(f"A_fwhm {tmed('A','A_fwhm'):.4f} obs, {tmed('A','A_fwhm_sig'):.4f} signal diagnostic; scramble median {pv('C3_scramble','A','median_A_fwhm_scramble'):.4f}")}
  dim: "Analytic noise floor {tA_noise:.4f}; exposure split-half median r_df {c1A_r:.2f}"
- label: "Tier B variation (4x4)"
  value: {q(f"A_fwhm {tmed('B','A_fwhm'):.4f} obs ({tmed('B','A_fwhm_sig'):.4f} signal); A_e {tmed('B','A_e'):.4f} obs ({tmed('B','A_e_sig'):.4f} signal)")}
  dim: "Scramble medians {scrBf:.4f} (FWHM), {scrBe:.4f} (ellipticity); split-half r_de {c1B_rde:.2f}"
- label: "Outlier bins"
  value: {q(f"{len(outliers)} bins pass the frozen Tier B outlier gate; no outlier table staged")}
  dim: "Gate combines 5-sigma (analytic) deviations in df and de, exposure split-half agreement and bright/faint df sign agreement"
---

# Roman PSF spatial variation maps in the Kepler tile (program 1087, F146)

Measurement only. No candidate is claimed. This entry applies to the Kepler
tile (program 1087, F146 only) the spatial-model measurement previously made
for the deep fields 1049/1062 with the 1018 testbed: per-detector FWHM and
detector-frame ellipticity deviation maps on frozen grids, noise floors,
smoothness scales, and spatial replication controls. The neighbouring
deep-field measurement and the PR922 per-detector census are different
scopes (see identifiers); neither contains a 1087 map.

## What was measured, and on what

Frozen rules were written on 2026-12-13 before any Kepler map was computed
(bundle). The primary star sample is identical to PR922 and to the
deep-field measurement for comparability: AB 17.5-21.0 from psf_flux,
S/N>50, nearest neighbour beyond 1 arcsec, not extended, at least 20 pixels
from a detector edge; no catalogue flag is a cut (flag-bit fractions are in
the bundle summary). Two frozen tiers, because of what is on disk:

- **Tier A (FWHM, tile-wide).** The on-disk pm slim L4 product for 1087
  (read-only) carries fwhm and positions but no ellipticity, orientation or
  semimajor columns. All {audit['tierA']['nfiles']} on-disk exposure files
  are pooled in detector coordinates: {nA} primary rows from {nexpA}
  exposures. Tier A measures the FWHM map over the whole tile.
- **Tier B (full shapes, frozen subset).** Direct per-exposure F146 L4 cats
  for every 40th exposure in sorted key order ({audit['tierB_keys']['n_subset']}
  exposures fetched by the audit stride, {nexpB} of them contributing primary
  rows; all 18 detectors each), fetched by the pipeline, slimmed to
  the needed columns, raws deleted. {nB} primary rows. Tier B is the only
  tier with ellipticity-vector maps and the only tier the outlier gate
  applies to; its FWHM map cross-checks Tier A.

Per detector a reference is formed from pooled primary rows (median fwhm,
and Tier B median semimajor and detector-frame ellipticity vector). Maps are
per-bin deviations from that reference on frozen grids: primary 4x4
(1024 px bins), secondary 2x2 and 8x8 (512 px). Headline amplitudes are
n-weighted rms map deviations over bins with n>=20: A_fwhm for relative FWHM
deviation df and A_e for the detector-frame ellipticity deviation vector de
(Tier B). Noise floors come from a 2000-draw Monte Carlo of bin medians using
analytic MAD-based bin sigmas; headline amplitudes are not noise-subtracted,
and a labelled diagnostic signal amplitude sqrt(max(A_obs^2-A_noise^2,0)) is
reported beside them. Smoothness uses the semivariogram of each map within a
detector (pooled over detectors), structure scale = first lag where
rho(h)=1-gamma(h)/gamma(largest) falls below 0.5. Tier A exposures are many
distinct pointings of the mosaic pooled in detector coordinates, so the
exposure split-half tests detector-frame replication across pointings.

## Measured

- **Tier A FWHM (18 detectors at 4x4: {tcount('A')}).** A_fwhm median
  {tmed('A','A_fwhm'):.4f} (analytic noise {tmed('A','A_fwhm_noise'):.4f},
  signal diagnostic {tmed('A','A_fwhm_sig'):.4f}); df range median
  {tmed('A','df_range'):.4f}. Position-scramble (x10) median A_fwhm
  {pv('C3_scramble','A','median_A_fwhm_scramble'):.4f} (sd across scrambles
  {pv('C3_scramble','A','sd_A_fwhm_scramble'):.4f}): the scramble comparison
  is the binding test where it disagrees with the analytic diagnostic. The
  Tier A observed amplitude is about {tmed('A','A_fwhm')/pv('C3_scramble','A','median_A_fwhm_scramble'):.1f} times
  its scramble median and the exposure split-half replicates at r_df
  {c1A['r_df'].median():.2f}, so the tile-wide Tier A FWHM map is a firm
  detection; its bright/faint level difference is large (C2 below), so its
  absolute level is magnitude-dependent.
- **Tier B FWHM and ellipticity (18 detectors at 4x4: {tcount('B')}).**
  A_fwhm median {tmed('B','A_fwhm'):.4f} (noise {tmed('B','A_fwhm_noise'):.4f},
  signal {tmed('B','A_fwhm_sig'):.4f}); A_e median {tmed('B','A_e'):.4f}
  (noise {tmed('B','A_e_noise'):.4f}, signal {tmed('B','A_e_sig'):.4f});
  df range median {tmed('B','df_range'):.4f}. Scramble medians:
  A_fwhm {pv('C3_scramble','B','median_A_fwhm_scramble'):.4f},
  A_e {pv('C3_scramble','B','median_A_e_scramble'):.4f}. The Tier B FWHM
  amplitude is only about {tmed('B','A_fwhm')/pv('C3_scramble','B','median_A_fwhm_scramble'):.1f} times its
  scramble median, so the Tier B FWHM map alone is marginal and no firm
  Tier B FWHM detection is claimed; Tier A is the FWHM tier. The Tier B
  ellipticity amplitude is about {tmed('B','A_e')/pv('C3_scramble','B','median_A_e_scramble'):.1f} times its
  scramble median and replicates by exposure (r_de {c1B['r_de'].median():.2f}),
  but the bright/faint ellipticity maps do not replicate (C2 r_de
  {c2B['r_de'].median():.2f}), so the Tier B ellipticity pattern is
  magnitude-mix dependent in this subset. Tier B primary counts per stride
  exposure range from {tb_min} to {tb_max} ({tb_zero} of the 25 fetched
  exposures contribute zero primary rows; the first nine exposures in
  sorted order contribute {tb_first9_share:.0%} of Tier B primary rows), so
  Tier B is effectively weighted toward those exposures; no cut was changed
  after seeing this.
- **Structure scales.** {scale_lines}. Scales are read from the frozen
  semivariogram rule on the finest qualifying grid; NOT_MEASURED means
  fewer than 9 detectors reached 16 usable bins there.
- **Split-half by exposure (C1).** Median correlations between odd/even
  exposure-half maps per detector: Tier A r_df {c1A['r_df'].median():.2f}
  (n={len(c1A)} detectors); Tier B r_df {c1B['r_df'].median():.2f},
  r_de {c1B['r_de'].median():.2f} (n={len(c1B)}). Median half-to-half
  |df| differences: Tier A {pv('C1_exposure_halves','A','median_madiff_df'):.4f},
  Tier B {pv('C1_exposure_halves','B','median_madiff_df'):.4f}
  (Tier B ellipticity {pv('C1_exposure_halves','B','median_madiff_de'):.4f}).
- **Bright/faint split (C2).** Tier A r_df {c2A['r_df'].median():.2f}
  (median |bright-faint df| difference {pv('C2_bright_faint','A','median_madiff_df'):.4f});
  Tier B r_df {c2B['r_df'].median():.2f}, r_de {c2B['r_de'].median():.2f}
  (differences {pv('C2_bright_faint','B','median_madiff_df'):.4f} df,
  {pv('C2_bright_faint','B','median_madiff_de'):.4f} de). A large bright/faint
  df level difference means the FWHM level is magnitude-dependent in this
  sample and maps must be applied at a matched magnitude mix.
- **Planted field (C4).** A known field (3% sinusoidal relative FWHM
  pattern; Tier B also a 0.02 ellipticity vector pattern) injected before
  binning is recovered with slope {pv('C4_planted','A','slope_df'):.2f} and
  rms {pv('C4_planted','A','rms_df'):.4f} in Tier A, and slope
  {pv('C4_planted','B','slope_df'):.2f} (rms {pv('C4_planted','B','rms_df'):.4f})
  for df and {pv('C4_planted','B','slope_de1'):.2f}/{pv('C4_planted','B','slope_de2'):.2f}
  (rms {pv('C4_planted','B','rms_de'):.4f}) for de components in Tier B,
  i.e. pipeline attenuation is measured, not assumed.
- **Outlier bins.** {len(outliers)} Tier B 4x4 bins pass the frozen gate
  (5-sigma analytic deviation in both df and de, exposure-half sign/vector
  agreement, bright/faint df sign agreement). No outlier table is staged;
  full bin tables are rebuilt by run_all.sh from the audited inputs.

## Inferred

Within-detector PSF structure in the Kepler tile is quantified per tier
above: the binding (tile-wide, scramble-tested) FWHM variation is the
Tier A level, A_fwhm {tmed('A','A_fwhm'):.4f} observed with structure scale
from the list below, while the Tier B subset FWHM amplitude is larger but
only marginal against its scramble; the detector-frame ellipticity locus
moves at the Tier B A_e level ({tmed('B','A_e'):.4f} observed) on its
structure scale. The Tier A and Tier B FWHM scales need not agree: Tier A
pools {nexpA} exposures (many pointings and visits) in detector coordinates
and Tier B pools {nexpB} stride exposures with very uneven primary counts,
so pooling breadth differs by construction. Catalogue searches in this tile that model the PSF per detector
should budget a position-dependent term of these sizes (fit per detector
from the same catalogue shapes), and FWHM-based star/galaxy cuts should use a
local, magnitude-matched baseline if the C2 level difference is large.
Tier B ellipticity numbers describe the frozen stride subset of exposures,
not every 1087 exposure; the subset is detector-frame representative by
construction (stride over sorted exposure ids, all detectors), but it is
not the whole tile.

## Confidence and limits

Detection confidence for each map rests on the agreement of the analytic
noise floor, the position scramble (binding), exposure split-half
replication, and planted recovery, all reported per tier above; where they
disagree the entry states the scramble level rather than the diagnostic.
Catalogue shape columns only (no pixel re-measurement); bright isolated
sample only; Tier A has no ellipticity inputs on disk (pm slim product), so
ellipticity maps rest on Tier B alone, whose per-exposure primary counts
range {tb_min} to {tb_max} over the 25 fetched stride exposures
({tb_zero} contributes zero; {nexpA} of the {audit['tierA']['nfiles']} Tier A
files contribute at least one primary row); sky-frame ellipticity medians are in
the rebuilt Tier B bin tables; no latent-image test applies because no
source is claimed; known-object checks are not applicable. Dated amendments
in the bundle record a figure-text mechanics fix and this entry-text
sharpening; no sample, cut, estimator or threshold changed.
"""

with open(f"{DEST}/{ID}.md", "w") as fh:
    fh.write(front)
print("ENTRY_BUILT", os.path.getsize(f"{DEST}/{ID}.md"),
      "bundle:", os.path.getsize(f"{DEST}/tables_bundle.txt"))
print("short_description chars:", len("Per-detector PSF FWHM/ellipticity variation maps for Kepler tile 1087 F146"))
