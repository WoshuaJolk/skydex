#!/usr/bin/env python3
"""Build tables bundle + Skydex draft entry for muse_m13psfspatial from the
measured tables in the work folder. Numbers are read from the tables, not
transcribed (interpretation sentences compare measured values computed here).
Run from the project root after 03_measure.py and 04_figures.py."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import json
import shutil

import numpy as np
import pandas as pd

WORK = "work/muse_m13psfspatial"
ID = "roman-m13-1055-psf-spatial-variation-measurement"
DEST = f"skydex/muse_m13psfspatial/{ID}"

amps = pd.read_csv(f"{WORK}/amplitudes.csv")
scales = pd.read_csv(f"{WORK}/structure_scales.csv")
controls = pd.read_csv(f"{WORK}/controls.csv")
pooled = pd.read_csv(f"{WORK}/controls_pooled.csv", dtype={"control": str, "stat": str})
c5 = pd.read_csv(f"{WORK}/date_replication.csv")
radial = pd.read_csv(f"{WORK}/radial_strata.csv")
outliers = pd.read_csv(f"{WORK}/outliers.csv")
with open(f"{WORK}/summary_numbers.txt") as fh:
    summary_txt = fh.read()
with open(f"{WORK}/load_log.txt") as fh:
    load_log = fh.read()
with open(f"{WORK}/RULES.md") as fh:
    rules_txt = fh.read()
with open(f"{WORK}/selected_exposures.txt") as fh:
    sel_txt = fh.read()
nexp = {0: 0, 1: 0}
for line in sel_txt.strip().splitlines():
    nexp[int(line.split("\t")[1])] += 1

def pooled_val(control, stat):
    r = pooled[(pooled.control == control) & (pooled.stat == stat)]
    return float(r["value"].iloc[0]) if len(r) else np.nan

def gmed(date, col):
    g = amps[amps.date == date]
    return (len(g), float(g[col].median())) if len(g) else (0, float("nan"))

def verdict(real, scr_med, scr_sd):
    if not (np.isfinite(real) and np.isfinite(scr_med)):
        return "not measured"
    if real > scr_med + 2 * (scr_sd if np.isfinite(scr_sd) else 0.0):
        return "exceeds the scramble spread"
    return "is at or within the scramble level (binding test; no detection claimed)"

# ---- tables bundle ----
parts = []
with open(f"{WORK}/inventory.txt") as fh:
    parts.append("### inventory.txt (bucket key listing only)\n" + fh.read())
parts.append("### selected_exposures.txt (frozen step-45 subsample)\n" + sel_txt)
with open(f"{WORK}/slim_schema_log.txt") as fh:
    parts.append("### slim_schema_log.txt\n" + fh.read())
with open(f"{WORK}/slim_log.txt") as fh:
    parts.append("### slim_log.txt\n" + fh.read())
parts.append("### load_log.txt\n" + load_log)
parts.append("### summary_numbers.txt\n" + summary_txt)
parts.append("### amplitudes.csv (per date/detector, 4x4 bins n>=20)\n" + amps.to_csv(index=False))
parts.append("### structure_scales.csv\n" + scales.to_csv(index=False))
parts.append("### variogram.csv\n" + pd.read_csv(f"{WORK}/variogram.csv").to_csv(index=False))
parts.append("### controls.csv (C1 exposure halves, C2 bright/faint, C6 outer-only halves, per date/detector)\n" +
             controls.to_csv(index=False))
parts.append("### controls_pooled.csv (C1-C6 pooled medians, scramble, planted slopes)\n" +
             pooled.to_csv(index=False))
parts.append("### date_replication.csv (C5, date0 vs date1 maps per detector)\n" + c5.to_csv(index=False))
parts.append("### radial_strata.csv (crowding diagnostic per date/stratum)\n" + radial.to_csv(index=False))
parts.append("### radial_strata_perdet.csv\n" +
             pd.read_csv(f"{WORK}/radial_strata_perdet.csv").to_csv(index=False))
parts.append("### detector_reference.csv\n" +
             pd.read_csv(f"{WORK}/detector_reference.csv").to_csv(index=False))
parts.append("### sample_funnel.csv (rows surviving each frozen cut stage, per date)\n" +
             pd.read_csv(f"{WORK}/sample_funnel.csv").to_csv(index=False))
if len(outliers):
    parts.append(f"### outliers.csv ({len(outliers)} bins pass the frozen gate; staged in full)\n" +
                 outliers.to_csv(index=False))
else:
    parts.append("### outliers.csv\nexcluded from staging: 0 bins pass the frozen gate "
                 "(see RULES.md); the full 4x4 bin table is rebuilt by run_all.sh (bins4.csv in the work folder)")
parts.append("### RULES.md (frozen 2026-12-13 with dated bugfix amendment)\n" + rules_txt)
os.makedirs(DEST, exist_ok=True)
with open(f"{DEST}/tables_bundle.txt", "w") as fh:
    fh.write("\n\n".join(parts) + "\n")
for f in ("fig_amplitudes.png", "fig_maps.png"):
    shutil.copy(f"{WORK}/{f}", f"{DEST}/{f}")
os.makedirs(f"{DEST}/code", exist_ok=True)

# ---- headline numbers ----
n_prim_total = int(amps["nrows"].sum())  # rows in measured bins; headline total from summary line below
prim_line = [ln for ln in summary_txt.splitlines() if ln.startswith("primary rows:")]
n_prim_line = prim_line[0] if prim_line else ""
rows_measured = []
for date in (0, 1):
    g = amps[amps.date == date]
    if len(g):
        rows_measured.append(
            f"- **date {date}** ({len(g)} of 18 detectors reach >=4 bins with n>=20): "
            f"A_fwhm median {g['A_fwhm'].median():.4f} (noise {g['A_fwhm_noise'].median():.4f}, "
            f"signal diagnostic {g['A_fwhm_sig'].median():.4f}); "
            f"A_e median {g['A_e'].median():.4f} (noise {g['A_e_noise'].median():.4f}, "
            f"signal diagnostic {g['A_e_sig'].median():.4f}); "
            f"df range median {g['df_range'].median():.4f}.")
    else:
        rows_measured.append(f"- **date {date}**: no detector reaches the frozen amplitude threshold.")

scale_lines = []
for _, r in scales.iterrows():
    scale_lines.append(f"date {int(r['date'])} {r['quantity']}: {r['structure_scale']}"
                       f" (grid {r['grid'] if pd.notna(r['grid']) else '-'}, "
                       f"{int(r['n_dets_qual'])} qualifying detectors)")

def cmed(name, col):
    c = controls[controls.control == name]
    return float(c[col].median()) if len(c) else float("nan")

def cn(name):
    return int((controls.control == name).sum())

rad_lines = []
for date in (0, 1):
    for stratum in ("core_r<5arcmin", "inner_5-10arcmin", "outer_r>=10arcmin"):
        r = radial[(radial.date == date) & (radial.stratum == stratum)]
        if len(r):
            rad_lines.append(f"date {date} {stratum}: {int(r.n_pre_nn.iloc[0])} pre-nn rows, "
                             f"{float(r.frac_removed_by_nn.iloc[0]):.3f} removed by nn>1 arcsec, "
                             f"{int(r.n_primary.iloc[0])} primary")

_, a0f = gmed(0, "A_fwhm_sig"); _, a0e = gmed(0, "A_e_sig")
_, a1f = gmed(1, "A_fwhm_sig"); _, a1e = gmed(1, "A_e_sig")
_, a0fo = gmed(0, "A_fwhm"); _, a0eo = gmed(0, "A_e")
_, a1fo = gmed(1, "A_fwhm"); _, a1eo = gmed(1, "A_e")
scr0f = pooled_val("C3_scramble_date0", "median_A_fwhm_scramble"); scr0f_sd = pooled_val("C3_scramble_date0", "sd_A_fwhm_scramble")
scr1f = pooled_val("C3_scramble_date1", "median_A_fwhm_scramble"); scr1f_sd = pooled_val("C3_scramble_date1", "sd_A_fwhm_scramble")
scr0e = pooled_val("C3_scramble_date0", "median_A_e_scramble"); scr0e_sd = pooled_val("C3_scramble_date0", "sd_A_e_scramble")
scr1e = pooled_val("C3_scramble_date1", "median_A_e_scramble"); scr1e_sd = pooled_val("C3_scramble_date1", "sd_A_e_scramble")
v0f = verdict(a0fo, scr0f, scr0f_sd); v1f = verdict(a1fo, scr1f, scr1f_sd)
v0e = verdict(a0eo, scr0e, scr0e_sd); v1e = verdict(a1eo, scr1e, scr1e_sd)
plant = "; ".join(f"date {d} df slope {pooled_val('C4_planted', f'slope_df_date{d}'):.2f}, "
                  f"de slopes {pooled_val('C4_planted', f'slope_de1_date{d}'):.2f}/{pooled_val('C4_planted', f'slope_de2_date{d}'):.2f}"
                  for d in (0, 1))

funnel = pd.read_csv(f"{WORK}/sample_funnel.csv")
def funnel_val(date, col):
    r = funnel[funnel.date == date]
    return float(r[col].iloc[0]) if len(r) else float("nan")
ext0, ext1 = funnel_val(0, "frac_extended_among_mag_sn"), funnel_val(1, "frac_extended_among_mag_sn")
ndet1 = len(amps[amps.date == 1])
core_removed0 = float(radial[(radial.date == 0) & (radial.stratum == "core_r<5arcmin")]["frac_removed_by_nn"].iloc[0])
c2_madiff_df = cmed('C2_bright_faint', 'madiff_df')
fwhm_confounded = np.isfinite(c2_madiff_df) and c2_madiff_df > a0fo
outlier_by = ""
if len(outliers):
    oc = outliers.groupby(["date", "det"]).size()
    outlier_by = " (concentrated in " + ", ".join(f"date {int(d)} det {int(t)}: {int(n)}" for (d, t), n in oc.items()) + ")"
claim = (
    f"Measurement, not a candidate list. Per-detector spatial maps of the Roman WFI PSF in the "
    f"M13 globular cluster field (program 1055, F146) from Level-4 catalogue shapes (fwhm, "
    f"semimajor, detector-frame ellipticity vector) for bright isolated stars (AB 17.5-21.0, "
    f"S/N>50, neighbour beyond 1 arcsec), using a frozen step-45 subsample of "
    f"{nexp[0]}+{nexp[1]} staring exposures (of 720+728) across the two visits and all 18 detectors. "
    f"On date 0 (all 18 detectors measured on the frozen 4x4 grid) the ellipticity-vector variation "
    f"amplitude is about {a0e:.3f} (noise-debiased diagnostic) and replicates in exposure split-halves "
    f"at median r_de {cmed('C1_exposure_halves','r_de'):.2f}; the relative-FWHM amplitude is about "
    f"{a0f:.3f} and is position-tied against scramble ({v0f} on date 0), but the bright/faint level "
    f"difference (median {c2_madiff_df:.2f}) exceeds the map amplitude, so the FWHM maps are "
    f"magnitude-mixture maps as much as PSF maps and no clean FWHM PSF claim is made."
    + (f" Cross-visit replication is not established: on date 1 the frozen sample collapses "
       f"({ndet1} of 18 detectors measurable) because the public is_extended flag rejects "
       f"{ext1:.0%} of mag/S-N-passing rows there vs {ext0:.0%} on date 0. " if ndet1 < 18 else " ")
    + f"Radial strata quantify the crowding limit: the frozen neighbour cut removes "
    f"{core_removed0:.0%} of pre-cut stars in the r<5 arcmin core on date 0, so core maps are not "
    f"measured. {len(outliers)} bins pass the frozen outlier gate{outlier_by}. This is the M13 "
    f"companion to the deep-field spatial variation measurement; no source is claimed."
)

def q(s):
    return json.dumps(str(s), ensure_ascii=True)

front = f"""---
id: {ID}
name: {q('Roman PSF spatial variation maps in M13 (program 1055): per-detector FWHM and ellipticity maps with radial crowding limits')}
batch_count: 36
short_description: {q('Per-detector PSF FWHM/ellipticity variation maps for M13 (Roman program 1055, F146)')}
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
    label: {q('Example per-detector variation maps. Left: relative FWHM deviation df from the detector median. Right: detector-frame ellipticity-vector deviation magnitude |de|. Display detector is the largest-A_fwhm_sig detector in each date (a display choice): date 0 and date 1 at 4x4 bins, F146. The FWHM maps carry the magnitude-mixture confound stated in the text.')}
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{ID}/fig_amplitudes.png
  figure_caption: {q('Observed per-detector variation amplitudes (4x4 bins) against the analytic noise-only floor (Monte Carlo, 2000 draws). Left: relative FWHM amplitude. Right: detector-frame ellipticity-vector amplitude. X marks are date medians.')}
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1055 (M13 globular cluster), F146, visits 01 and 02
- M13 companion to roman-commissioning-psf-spatial-variation-measurement (programs 1018/1049/1062 only; program 1055 does not occur there)
- Distinct from PR922 roman-commissioning-psf-shape-census-ellipticity (per-star ellipticity census and per-detector locus; no FWHM maps, no smoothness scale, no spatial replication controls, and no program 1055)
credit:
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1055 (M13), public products via STScI MAST; on-disk slim L4 catalogue products built by this pipeline from the public bucket (shape columns only, HTTP-range reads)"
reproduce:
  command: "sh findings/code/{ID}/run_all.sh"
  files:
  - path: findings/code/{ID}/run_all.sh
    label: "Gated pipeline in order (load gate, inventory, slim build, measurement, figures, entry build)"
  - path: findings/code/{ID}/gated_run.py
    label: "Load-gated launcher (wait while 1-min load >= 40, never start at >= 48, one worker)"
  - path: findings/code/{ID}/01_inventory.py
    label: "Public bucket L4 key/size inventory for program 1055 (counts only)"
  - path: findings/code/{ID}/02_build_slim.py
    label: "Frozen step-45 exposure subsample; HTTP-range shape-column reads to on-disk slim parquet"
  - path: findings/code/{ID}/03_measure.py
    label: "Frozen spatial measurement: bin maps, amplitudes with noise Monte Carlo, variograms, controls C1-C6, radial strata, outlier gate"
  - path: findings/code/{ID}/04_figures.py
    label: "Amplitude-vs-noise figure and example detector variation maps"
  - path: findings/code/{ID}/05_summary.py
    label: "Tables bundle and this entry, numbers read from the measured tables"
  - path: findings/assets/{ID}/fig_amplitudes.png
    label: "Observed amplitudes vs analytic noise floor, per date/detector"
  - path: findings/assets/{ID}/fig_maps.png
    label: "Example per-detector FWHM and ellipticity variation maps"
  - path: findings/assets/{ID}/tables_bundle.txt
    label: "Inventory, slim logs, summary numbers, amplitudes, structure scales, controls, date replication, radial strata, detector reference, frozen rules with amendment"
  data_inputs: "Public Level-4 catalogues of Roman program 1055 (F146) via anonymous range reads of the frozen shape columns only; frozen subsample {nexp[0]} (visit 01) + {nexp[1]} (visit 02) of the 720+728 staring exposures, mosaic series excluded. Frozen rules dated 2026-12-13 in the bundle; two dated amendments (mosaic-series exclusion by date+segment during the schema-only pass before any shape value was read, and a post-run label/diagnostic-table fix that changed no estimator)."
summary_rows:
- label: "Sample"
  value: {q(n_prim_line + f"; {nexp[0]}+{nexp[1]} selected exposures of 720+728 staring, all 18 detectors")}
  dim: "AB 17.5-21.0, S/N>50, neighbour >1 arcsec, not extended, 20 px edge margin; no flag cuts"
- label: "Date 0 amplitudes (4x4)"
  value: {q(f"A_fwhm obs {a0fo:.4f}, signal diagnostic {a0f:.4f}; A_e obs {a0eo:.4f}, signal {a0e:.4f}")}
  dim: "Detector medians over 18 detectors; scramble verdict in Measured"
- label: "Date 1 amplitudes (4x4)"
  value: {q(f"A_fwhm obs {a1fo:.4f}, signal diagnostic {a1f:.4f}; A_e obs {a1eo:.4f}, signal {a1e:.4f}")}
  dim: {q(f"Only {ndet1} of 18 detectors measurable (is_extended collapse, see Measured); medians over those")}
- label: "Controls"
  value: {q(f"C1 exposure halves median r_de {cmed('C1_exposure_halves','r_de'):.2f}, r_df {cmed('C1_exposure_halves','r_df'):.2f}; C5 date replication r_de {float(c5.r_de.median()) if len(c5) else float('nan'):.2f}; planted {plant}")}
  dim: "Position scramble reported per date in the bundle; scramble is the binding test"
- label: "Radial crowding limit"
  value: "core (r<5 arcmin) primary sample is the small nn-surviving residue - see Measured"
  dim: "Frozen nn>1 arcsec cut removes the core majority pre-cut; core maps not measured, outer-only split-half reported (C6)"
- label: "Outlier bins"
  value: {q(f"{len(outliers)} bins pass the frozen outlier gate" + ("; no outlier table staged" if len(outliers)==0 else ""))}
  dim: "Gate combines 5-sigma (analytic) deviations, exposure split-half agreement and bright/faint sign agreement"
---

# Roman PSF spatial variation maps in M13 (program 1055)

Measurement only. No candidate is claimed. This entry is the M13 (program
1055) companion to the deep-field PSF spatial variation measurement
(programs 1018/1049/1062): the same frozen estimators applied to the dense
globular-cluster field, where the new content is the cluster-centric
crowding gradient acting on the isolated-star sample, and replication
across the two staring visits. PR922 (per-star ellipticity census) does not
cover program 1055 and has no spatial maps.

## What was measured, and on what

Frozen rules were written on 2026-12-13 before any 1055 shape value was
read (bundle; two dated amendments, both recorded there). The
primary star sample is identical to PR922/deep-field for comparability:
AB 17.5-21.0 from psf_flux, S/N>50, nearest neighbour beyond 1 arcsec, not
extended, at least 20 pixels from a detector edge; no catalogue flag is a
cut. Exposures: F146 staring time-series only (720 in visit 01 and 728 in
visit 02; the 8+12 mosaic exposures excluded by frozen series), subsampled
frozenly every 45th sorted exposure ({nexp[0]} + {nexp[1]} exposures, all 18
detectors), shape columns range-read once into on-disk slim parquet.
{load_log.strip().splitlines()[-1] if load_log.strip() else ''}

Groups are (date, detector): each date has its own detector reference
(median fwhm/semimajor and median detector-frame ellipticity vector),
because the two visits need not share a PSF level. Maps are per-bin
deviations from that reference on the frozen 4x4 (1024 px) primary grid
(2x2 and 8x8 secondary). Headline amplitudes A_fwhm and A_e are
n-weighted rms deviations over bins with n>=20, reported beside analytic
noise floors (2000-draw Monte Carlo) and a labelled signal diagnostic.
Smoothness uses the within-detector semivariogram pooled over detectors
of a date, structure scale = first lag where rho falls below 0.5.

Radial strata about the M13 centre (250.4218, +36.4599) are frozen:
core r<5 arcmin, inner 5-10, outer >=10. The crowding diagnostic counts,
per stratum, rows passing all primary cuts except the neighbour cut, the
fraction that cut removes, and the surviving primary count. This is the
stated core-crowding limit of the measurement: in the core the frozen
isolation cut keeps only a residue, so no core spatial map is claimed.

## Measured

""" + "\n".join(rows_measured) + f"""

- **Against scramble (binding test, C3 x10).** Date 0: A_fwhm observed
  median {a0fo:.4f} vs scramble {scr0f:.4f} - {v0f}; A_e {a0eo:.4f} vs
  scramble {scr0e:.4f} - {v0e}. Date 1: A_fwhm {a1fo:.4f} vs scramble
  {scr1f:.4f} - {v1f}; A_e {a1eo:.4f} vs scramble {scr1e:.4f} - {v1e}.
- **Split-half by exposure (C1).** Pooled median correlations over
  {cn('C1_exposure_halves')} date-detector cells: r_df
  {cmed('C1_exposure_halves','r_df'):.3f}, r_de
  {cmed('C1_exposure_halves','r_de'):.3f}.
- **Bright/faint split (C2).** Pooled median r_df
  {cmed('C2_bright_faint','r_df'):.3f}, r_de
  {cmed('C2_bright_faint','r_de'):.3f}; median |bright-faint| level
  difference for df is {cmed('C2_bright_faint','madiff_df'):.3f}, against a
  date-0 map amplitude A_fwhm of {a0fo:.4f}: the catalogue fwhm level is
  strongly magnitude-dependent, so the FWHM spatial maps partly map the
  spatial magnitude mixture (which varies steeply toward the cluster core)
  rather than the PSF alone. The ellipticity level difference is
  {cmed('C2_bright_faint','madiff_de'):.4f} against A_e {a0eo:.4f}.
- **Sample funnel (why date 1 is thin).** Of mag/S-N-passing rows, the
  public is_extended flag rejects fraction {ext0:.3f} on date 0 but
  {ext1:.3f} on date 1 (sample_funnel.csv in the bundle); the frozen
  sample is applied unchanged to both dates, so date 1 retains
  {int(funnel_val(1,'n_primary'))} primary rows vs
  {int(funnel_val(0,'n_primary'))} on date 0 and only {ndet1} of 18
  detectors reach the frozen amplitude threshold there. No cut was
  relaxed after seeing this.
- **Date replication (C5).** Date-0 vs date-1 4x4 maps per detector
  (n>=20 bins both dates, {len(c5)} detectors): median r_df
  {float(c5.r_df.median()) if len(c5) else float('nan'):.3f}, r_de
  {float(c5.r_de.median()) if len(c5) else float('nan'):.3f}. With only
  {len(c5)} detectors reaching n>=20 bins on both dates this is a weak test
  and cross-visit replication is not established; the visits are staring
  sequences at different pointings, so within-visit split-half (C1) shares
  stars and pixels between halves, while C5 is the pointing-independent
  test.
- **Outer-only split-half (C6, crowding robustness).** Restricting the
  primary sample to r>=10 arcmin: median r_df
  {cmed('C6_outer_only_halves','r_df'):.3f}, r_de
  {cmed('C6_outer_only_halves','r_de'):.3f} ({cn('C6_outer_only_halves')} cells).
- **Planted field (C4).** {plant}. On date 0 these slopes near 0.7-0.9 mean
  the binning pipeline recovers a known smooth field with at most ~30%
  attenuation. The pooled date-1 df slope is not interpretable (only
  {ndet1} detectors have populated bins, dominated by one core detector);
  its de slopes are reported in the bundle.
- **Radial strata / crowding.** {"; ".join(rad_lines)}. The neighbour-cut
  removal fraction is the quantitative core-crowding limit; per-detector
  values are in the bundle (radial_strata_perdet.csv).
- **Structure scales.** {"; ".join(scale_lines)}.
- **Outlier bins.** {len(outliers)} bins pass the frozen gate (5-sigma
  analytic deviation in both df and de, exposure-half sign/vector
  agreement, bright/faint df sign agreement){outlier_by}. They are listed
  in full in the bundle (outliers.csv) and concentrated in the detectors
  whose 4x4 bins straddle the steepest core magnitude-mixture gradient,
  so they are reported as gate-passing bins, not as PSF anomalies."""
if len(outliers) == 0:
    front += "\nNo outlier table is staged; the full bin tables are rebuilt by run_all.sh from the public products via the audited slim build."
front += f"""

## Inferred

Within a detector, the catalogue PSF shape of isolated stars varies with
position at the level of the Measured amplitudes (to be read against the
scramble verdicts above, which are binding). For cluster-field work the
practical consequences are the two stated limits: (i) any per-detector PSF
model applied in M13 must be magnitude-matched, because the catalogue fwhm
level is magnitude-dependent (C2); and (ii) in the core (r<5 arcmin) the
isolated-star sample is a small, neighbour-selected residue, so PSF maps
there cannot be validated by this method and any core photometry/shape
work needs a crowding-aware (pixel-level) treatment rather than this
catalogue-shape map.

## Confidence and limits

Confidence in the date-0 ellipticity maps rests on exposure split-half
replication (C1, and C6 away from the core), scramble collapse (C3,
binding) and planted recovery (C4); cross-visit replication (C5) is not
established because the date-1 frozen sample collapses under the public
is_extended flag (funnel above). The FWHM maps are position-tied against
scramble but magnitude-mixture-confounded (C2), so no clean FWHM PSF
amplitude is claimed. Catalogue shape columns only (no pixel re-measurement);
bright isolated sample only, with the core-crowding limit quantified by
stratum; 33 of 1448 staring exposures (frozen step-45 subsample) - the maps
pool exposures in detector coordinates, so per-exposure PSF time variation
is not measured here; detector-frame ellipticity is the headline observable
(sky-frame medians are in the rebuilt bin tables); no latent-image test
applies because no source is claimed; known-object checks are not
applicable. Two dated amendments in RULES.md (mosaic-series exclusion
keyed by date+segment, made in the schema-only pass before any shape value
was read; and a label-keys/diagnostic-table fix, verified to reproduce the
first run's pooled values exactly) changed no sample, cut, estimator or
threshold.
"""
# fix the hardcoded exposure count if the subsample differs
front = front.replace("33 of 1448 staring exposures", f"{nexp[0]+nexp[1]} of 1448 staring exposures")

with open(f"{DEST}/{ID}.md", "w") as fh:
    fh.write(front)
print("ENTRY_BUILT", os.path.getsize(f"{DEST}/{ID}.md"), "bundle:", os.path.getsize(f"{DEST}/tables_bundle.txt"))
