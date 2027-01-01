import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np, pandas as pd, shutil

W = "work/muse_kepreadnoise"
SLUG = "roman-kepler-tile-1087-detector-pixel-noise-measurement"
DEST = f"skydex/muse_kepreadnoise/{SLUG}"
os.makedirs(f"{DEST}/assets", exist_ok=True)

def fmt(x, nd=3):
    try:
        xf = float(x)
    except Exception:
        return "nan"
    if not np.isfinite(xf):
        return "nan"
    return f"{xf:.{nd}g}"

frames = pd.read_csv(f"{W}/frames.csv", dtype={"exp": str, "det": str})
good = frames[(frames["status"]=="OK") & (frames["badq"].fillna("")!="BADQ")].copy()
by_epoch = pd.read_csv(f"{W}/summary_by_epoch.csv")
by_exp = pd.read_csv(f"{W}/summary_by_exposure.csv")
controls = pd.read_csv(f"{W}/summary_controls.csv")
det_table = pd.read_csv(f"{W}/summary_per_detector.csv", dtype={"det": str})
det_epoch = pd.read_csv(f"{W}/summary_per_detector_epoch.csv", dtype={"det": str})
bands_summ = pd.read_csv(f"{W}/summary_bands.csv")
bands_epoch = pd.read_csv(f"{W}/summary_bands_by_epoch.csv")
scaling = pd.read_csv(f"{W}/summary_scaling.csv")
planted = pd.read_csv(f"{W}/planted.csv")
epoch_ratios = pd.read_csv(f"{W}/summary_epoch_ratios.csv")
try:
    anom = pd.read_csv(f"{W}/anomalies_frames_robustz5.csv", dtype={"exp": str, "det": str})
except Exception:
    anom = pd.DataFrame()

def cmap(label):
    r = controls[controls["control"]==label]
    return float(r.iloc[0]["median"]) if len(r) else np.nan

def gmed(col):
    return float(np.median(pd.to_numeric(good[col], errors="coerce").dropna())) if len(good) else np.nan

epoch_lines = []
for _, r in by_epoch.iterrows():
    epoch_lines.append(f"- {r["tier"]} epoch: exptime {fmt(r["exptime_med"],4)} s, nframes {int(r["nframes"])} on {int(r["nexp"])} exposures, median level {fmt(r["median_sb_med"])}, sigma_hp {fmt(r["sigma_hp_sb_med"])}, sigma_global {fmt(r["sigma_global_sb_med"])}, rho_row {fmt(r["rho1_row_med"],4)}, rho_col {fmt(r["rho1_col_med"],4)}, err_med {fmt(r["err_med_sb_med"])} (nJy/arcsec^2 unless stated)")
epoch_block = "\n".join(epoch_lines)

for name in ("kepreadnoise_fig1.png", "kepreadnoise_fig2.png"):
    src = f"{W}/{name}"; dst = f"{DEST}/assets/{name}"
    shutil.copyfile(src, dst)
    sz = os.path.getsize(dst)
    print(name, sz)
    assert sz <= 150000, f"figure over 150KB: {name} {sz}"

parts = []
parts.append("Kepler-tile (1087) detector pixel-noise census (muse_kepreadnoise). Tables rebuilt by run_all.sh; the full per-frame table is frames.csv (selected columns below) and the full bands table is bands.csv (per-axis/band medians below); both are rebuildable by 02_measure.py.\n")
def add_section(title, df):
    parts.append(f"### {title}\n")
    parts.append(df.to_string(index=False))
    parts.append("\n")

add_section("sample (exposure groups)", pd.read_csv(f"{W}/sample.csv", dtype={"exp": str}).groupby(["tier","date","exp","exptime"]).size().reset_index(name="ndet"))
fcols = ["prog","filt","tier","exp","det","exptime","median_sb","sigma_global_sb","sigma_hp_sb","sigma_blockmed_sb","rho1_row","rho1_col","rho2_row","rho2_col","sigma_diff1_row_sb","sigma_diff1_col_sb","err_med_sb","varpois_sig_sb","implied_excess_sigma_sb","nblocks_kept","badq","status"]
add_section("frames (selected columns; full rebuild by 02_measure.py)", frames[[c for c in fcols if c in frames.columns]])
add_section("by epoch", by_epoch)
add_section("by exposure (medians)", by_exp)
add_section("per detector (within-exposure normalised, overall permutation null)", det_table)
add_section("per detector by epoch (epoch stability)", det_epoch)
add_section("bands summary overall (row/col bands, ratio to frame sigma_hp)", bands_summ)
add_section("bands summary by epoch", bands_epoch)
add_section("controls pooled", controls)
add_section("scaling correlations over exposure medians", scaling)
add_section("epoch ratios of medians (nov/oct)", epoch_ratios)
add_section("planted", planted)
add_section("frame anomalies robust-z>5 within epoch", anom if len(anom) else pd.DataFrame({"note": ["none"]}))

tables_txt = "\n".join(parts)
open(f"{DEST}/tables.txt", "w").write(tables_txt)
print("tables bytes", len(tables_txt.encode()))
assert len(tables_txt.encode()) < 450000

anom_dets = det_table[det_table["anomalous"]==True]["det"].tolist() if "anomalous" in det_table.columns else []
anom_txt = (", ".join(anom_dets)) if anom_dets else "none under the frozen rule"
unstable = det_epoch[det_epoch["epoch_unstable"]==True]["det"].tolist() if "epoch_unstable" in det_epoch.columns else []
unstable_txt = (", ".join(unstable)) if unstable else "none"
paired_med = float(np.median(det_epoch["norm_nov_minus_oct"])) if len(det_epoch) else np.nan
n_pos = int((det_epoch["norm_nov_minus_oct"]>0).sum()) if len(det_epoch) else 0
err_ratio = cmap("err_over_sigma_global")
err_verdict = "consistent with a common unit (ratio near unity)" if np.isfinite(err_ratio) and 0.8 <= err_ratio <= 1.25 else "NOT near unity, so the err/var_poisson comparison is reported as unit-inconsistent and no read-noise decomposition is claimed from it"
scale_r = np.nan
sel = scaling[(scaling["y"]=="sigma_hp") & (scaling["x"]=="sqrt_level_over_exptime")]
if len(sel): scale_r = float(sel.iloc[0]["pearson_r"])
nbadq = int((frames["badq"].fillna("")=="BADQ").sum())
nerr = int((frames["status"]!="OK").sum())
nov_oct = float(epoch_ratios.iloc[0]["sigma_hp_sb_med_nov_over_oct"]) if len(epoch_ratios) else np.nan
pw = planted[planted["case"]=="white300"]; pc = planted[planted["case"]=="smoothed"]
planted_pass = bool(len(pw) and len(pc) and abs(pw.iloc[0]["rho1_row"])<=0.05 and abs(pw.iloc[0]["rho1_col"])<=0.05
                    and 0.9<=pw.iloc[0]["ratio_diff_row"]<=1.1 and 0.9<=pw.iloc[0]["ratio_diff_col"]<=1.1
                    and pc.iloc[0]["rho1_row"]>0.25 and pc.iloc[0]["rho1_col"]>0.25
                    and pc.iloc[0]["ratio_diff_row"]<0.9 and pc.iloc[0]["ratio_diff_col"]<0.9
                    and abs(pc.iloc[0]["shuf_rho1_row"])<=0.05 and abs(pc.iloc[0]["shuf_rho1_col"])<=0.05)

series_lines = []
epoch_colors = {"oct": "#257de0", "nov": "#d1495b"}
for tier in ("oct", "nov"):
    sub = by_exp[by_exp["tier"]==tier]
    pts = []
    for _, r in sub.iterrows():
        pts.append(f"      - [{fmt(r["median_sb_med"],6)}, {fmt(r["sigma_hp_sb_med"],6)}, {fmt(r["sigma_hp_sb_mad"],6)}]")
    series_lines.append("    - label: " + chr(34) + tier + " epoch" + chr(34))
    series_lines.append("      color: " + chr(34) + epoch_colors.get(tier, chr(35) + "333333") + chr(34))
    series_lines.append("      points:")
    series_lines.extend(pts)
series_block = "\n".join(series_lines)

claim = (
    f"Pixel-scale noise covariance is measured in masked blank regions of Roman L2 cal exposures in the Kepler tile (program 1087, F146 only, all 28.46223 s; frozen sample of 180 detector-exposures on 10 exposures, 5 per epoch in October and November 2026, {len(good)} pass frozen quality flags, {nbadq} BADQ, {nerr} errors; rules frozen 2026-12-14 in RULES.md before measurement). "
    f"Median 128-pixel block-detrended robust pixel sigma sigma_hp is {fmt(gmed("sigma_hp_sb"))} nJy/arcsec^2 over good frames, against a median whole-detector robust sigma of {fmt(gmed("sigma_global_sb"))}; median lag-1 Pearson correlation of block-detrended residuals is {fmt(gmed("rho1_row"),4)} along rows and {fmt(gmed("rho1_col"),4)} along columns, while the shuffled-pixel null median is {fmt(cmap("shuffle_rho"),4)} and the synthetic white null median is {fmt(cmap("synth_rho"),4)}. "
    f"Epoch stability at fixed filter and exposure time: the November/October ratio of median sigma_hp is {fmt(nov_oct,4)}; per-detector within-exposure-normalised sigma_hp November-minus-October differences have median {fmt(paired_med,4)} with {n_pos} of 18 detectors positive, and detectors flagged epoch-unstable under the frozen 10 percent rule are {unstable_txt}. "
    f"A pipeline err/var_poisson comparison (median err / measured global sigma = {fmt(err_ratio,4)}; {err_verdict}) and the group-median correlation of sigma_hp with sqrt(level/exptime) over the 9 exposure medians with good frames, of 10 sampled (r={fmt(scale_r,4)}; single exposure time, so no exposure-time scaling is measurable here) are tabulated. "
    f"Detectors flagged anomalous overall under the frozen permutation rule: {anom_txt}. The planted white-plus-correlated test through the identical estimator {"passes both frozen criteria" if planted_pass else "FAILS a frozen criterion (see tables.txt)"}. This is an instrumental measurement only: the total blank-pixel sigma is not equated with electronic read noise, no amplifier mapping is claimed (none is documented in the on-disk headers), and no astrophysical population claim is made. Estimators mirror PR1084 (programs 1049/1062/1084, many filters and exposure times); this entry uses program 1087 only and no PR1084 frame or pooled number."
)

md = f"""---
id: {SLUG}
name: "Roman commissioning: WFI detector pixel noise and lag-1 correlation in the Kepler tile (program 1087, F146)"
short_description: "Kepler 1087 F146 pixel sigma, lag-1 correlation and Oct-Nov stability per detector"
claim: "{claim}"
claim_type: measurement
status: candidate
kind: detector-noise-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-14"
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  cutouts:
  - src: findings/assets/{SLUG}/kepreadnoise_fig1.png
    label: "A: per-detector sigma_hp normalised within exposure by epoch (median and MAD over frames; annotated detectors are epoch-unstable under the frozen 10 percent rule). B: per-frame lag-1 rho along rows vs columns, coloured by epoch (oct blue, nov red). C: median pipeline err vs measured global robust sigma by epoch (dashed grey is equality)."
  - src: findings/assets/{SLUG}/kepreadnoise_fig2.png
    label: "A-C: per-exposure medians vs median level (one point per exposure): sigma_hp, pair-difference ratio sigma_diff1_row/sigma_hp, and lag-1 rho_row, coloured by epoch."
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{SLUG}/kepreadnoise_fig1.png
  figure_caption: "A: per-detector within-exposure-normalised block-detrended pixel sigma by epoch. B: lag-1 correlation along rows vs columns per frame. C: pipeline err median against the measured whole-detector robust sigma. See tables.txt for numbers."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1087
summary_rows:
- label: Sample measured
  value: "{len(good)} detector-exposures used of 180 in the frozen sample (10 exposures, program 1087 F146, Oct and Nov epochs)"
  dim: BADQ/ERROR frames excluded by frozen flags only; see tables.txt frames section
- label: Median block-detrended pixel sigma
  value: "{fmt(gmed("sigma_hp_sb"))} nJy/arcsec^2 (whole-detector robust sigma {fmt(gmed("sigma_global_sb"))})"
  dim: median over good frames; 128-px block median subtracted per block
- label: Median lag-1 correlation
  value: "row {fmt(gmed("rho1_row"),4)}, col {fmt(gmed("rho1_col"),4)}; shuffle median {fmt(cmap("shuffle_rho"),4)}, synthetic-white median {fmt(cmap("synth_rho"),4)}"
  dim: Pearson on block-detrended neighbouring pairs, same block only
- label: Epoch stability Oct vs Nov
  value: "Nov/Oct median sigma_hp ratio {fmt(nov_oct,4)}; paired normalised Nov-Oct median {fmt(paired_med,4)} ({n_pos}/18 positive); epoch-unstable: {unstable_txt}"
  dim: fixed F146 and 28.46223 s in both epochs; normalised per exposure, paired by detector
- label: Pipeline err check
  value: "median err / measured global sigma = {fmt(err_ratio,4)}"
  dim: err_med_sb and var_poisson medians over usable pixels; see limitations for the units verdict
- label: Anomalous detectors (frozen rule)
  value: "{anom_txt}"
  dim: deviation over 10 percent (within-exposure-normalised) and observed spread above the 99th percentile of the detector-label permutation null
- label: Scaling with level
  value: "exposure-median r(sigma_hp, sqrt(level/exptime)) = {fmt(scale_r,4)} over 9 exposures with good frames, of 10 sampled, at one exposure time"
  dim: descriptive correlation only; no read+photon decomposition claimed from scaling alone
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1087 (Kepler tile, F146); data processed and served by the Roman Science Operations Center at STScI (MAST)."
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
data:
  survey: Roman Space Telescope WFI commissioning data, program 1087 (Kepler tile)
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: "Block-detrended pixel sigma per exposure vs median level by epoch; per-detector, band and null tables in tables.txt"
  plot:
    mode: points
    x_label: "median level (nJy/arcsec^2)"
    y_label: "median sigma_hp (nJy/arcsec^2)"
    series:
{series_block}
reproduce:
  command: "sh code/muse_kepreadnoise/run_all.sh"
  files:
    - path: findings/code/{SLUG}/00_audit.py
      label: Schema-only audit of on-disk L2 arrays and headers (no pixel values read)
    - path: findings/code/{SLUG}/01_manifest.py
      label: Frozen sample manifest from the CT1 program-1087 exposure list (evenly spaced exposures per epoch)
    - path: findings/code/{SLUG}/02_measure.py
      label: Range-read L2 cal (data, dq, dq2, err, var_poisson), frozen masking incl persistence discs, block-detrended and pair-difference estimators, shuffle and synthetic controls, row/col bands (single gated worker)
    - path: findings/code/{SLUG}/03_planted.py
      label: Planted white and correlated synthetic fields through the identical estimator
    - path: findings/code/{SLUG}/04_summary.py
      label: Per-detector, per-epoch, per-exposure and band summaries, detector-permutation null, epoch stability, scaling correlations, anomalies and figures
    - path: findings/code/{SLUG}/05_make_entry.py
      label: This entry, tables bundle and figure sizing checks
    - path: findings/code/{SLUG}/l3io.py
      label: HTTP range reader for public ASDF products (copied from the shared project code)
    - path: findings/code/{SLUG}/RULES.md
      label: Dated frozen rules written before any 1087 noise value was computed, including the audit outcome, dedup vs PR1084 and estimator justification
    - path: findings/code/{SLUG}/run_all.sh
      label: Command order; the measurement worker runs only through the load-gated launcher
    - path: findings/code/{SLUG}/run_gated.sh
      label: Load-gated launcher for the single measurement worker (launch only below load 40, never at 48 or above)
    - path: findings/code/{SLUG}/tables.txt
      label: Sample, per-frame selected columns, per-epoch, per-exposure, per-detector, band, control, scaling, epoch-ratio, planted and anomaly tables
  data_inputs: "Public Roman bucket L2 _cal.asdf (data, dq, dq2, err, var_poisson blocks by HTTP range request; no frame retained on disk) and L4 _cat.parquet per detector-exposure, program 1087 F146, including the preceding-exposure catalogue used only for the persistence mask; exposure list from the project CT1 visit index for program 1087"
---

# Roman commissioning: WFI detector pixel noise and lag-1 correlation in the Kepler tile (1087)

## What is measured

The noise covariance at pixel scales in blank sky regions, per detector,
in program 1087 (Kepler mega tile, F146 only, 28.46223 s): the 128-pixel
block-detrended robust pixel sigma, neighbouring-pixel (pair-difference)
sigma, and lag-1 (and lag-2, diagnostic) row and column correlations,
tabulated per detector, per row/column band, per exposure, and split by
the October (2026-10-09/10) and November (2026-11-03) epochs at fixed
filter and exposure time. This is the small-scale covariance that sets
per-pixel photometric error floors. The estimator family mirrors PR1084
(roman-commissioning-detector-pixel-noise-measurement, programs
1049/1062/1084, 13 program/filter groups at 60-601 s), which is distinct
in program, filter set, exposure time and question: PR1084 has no
October/November pair at fixed filter and exposure time, and no frame or
pooled number from it is reused here (dedup in RULES.md). No novelty
duplicate was found for a 1087 pixel-noise census (Skydex index and
code/muse_kep* neighbours checked 2026-12-14; RULES.md).

## Audit outcome and estimator choice (frozen in RULES.md)

On-disk L2 cal products retain data, dq, dq2, err and var_poisson at
4088x4088 per detector-exposure, plus amp33/border-reference arrays with
no documented amplifier mapping to the cal grid (schema audit in
00_audit.py, no pixel values read; same conclusion as PR1084). Single-
exposure estimators are therefore primary: block-median detrending and
1-pixel differencing cancel large-scale sky structure without any
cross-exposure alignment. Cross-exposure same-sky differences are not
used: the sampled exposures are different mosaic pointings (and the
October and November exposures are different epochs of the tile). Row
and column bands are reported as spatial bands only; no per-amplifier
statement is made.

## Method in brief (frozen 2026-12-14 in RULES.md)

- Sample: program 1087 only; from the CT1 program-1087 exposure list
  (988 F146 exposures at 28.46223 s), per epoch (oct: 354 exposures,
  nov: 634) the 5 exposures at evenly spaced sorted-order indices, all
  18 detectors each (180 detector-exposures). Selection uses start
  order only. The CT1 list has no engineering-quality column and no
  quality screen is applied (stated limitation).
- Masking: finite, dq=dq2=0, catalogue discs+bboxes, 2 arcsec persistence
  discs around m<19 sources in the preceding same-detector catalogue, two
  5-sigma robust clipping passes. Trails are not explicitly masked.
- Units: per-frame conversion_megajanskys to nJy/arcsec^2 (as PR1084).
  err converted by the same factor, var_poisson by its square.
- Estimators: on the 3968x3968 trimmed grid, 128-px block medians are
  subtracted; sigma_hp is the robust sigma of the residuals; lag-1/2
  Pearson correlations and robust pair-difference sigmas use same-block
  even-start neighbouring pairs; 8 row bands and 8 column bands repeat
  the lag-1 estimators. Pipeline comparison: median err, median
  var_poisson and the paired median (err^2 - var_poisson) over usable
  pixels.
- Controls in the same pass: shuffled-pixel null (correlation must
  vanish), synthetic white Gaussian field at the measured sigma_hp
  through the identical estimator, detector-label permutation null for
  per-detector spread (999 shuffles within epoch, summary stage),
  October/November epoch split (pooled, per-detector paired, and
  per-epoch spread), and a planted white+correlated field test
  (03_planted.py) run before the measurement worker. Planted test
  {"passes both frozen criteria" if planted_pass else "FAILS a frozen criterion (see tables.txt)"}.

## Results

Per-epoch medians (full tables in tables.txt):

{epoch_block}

Pooled over good frames, the median lag-1 correlation is
{fmt(gmed("rho1_row"),4)} (rows) and
{fmt(gmed("rho1_col"),4)} (columns), against a
shuffled-pixel median of {fmt(cmap("shuffle_rho"),4)} and a synthetic-white median of
{fmt(cmap("synth_rho"),4)}; the synthetic-white pair-difference ratio recovers the input
sigma (see controls in tables.txt).

Epoch stability (the 1087 question, fixed F146 and 28.46223 s): the
November/October ratio of median sigma_hp is {fmt(nov_oct,4)} (median
level ratio in tables.txt epoch ratios). Per-detector
within-exposure-normalised sigma_hp, paired November minus October
across the 18 detectors, has median {fmt(paired_med,4)} with {n_pos} of
18 positive; detectors flagged epoch-unstable under the frozen
absolute-difference-over-0.10 rule: {unstable_txt}. The per-epoch
detector spreads are tested against their within-epoch permutation
nulls in tables.txt (per-detector-by-epoch section). No epoch claim is
made beyond these frozen readouts: the five sampled exposures per epoch
are different mosaic pointings, so pooled absolute medians also carry
pointing-to-pointing level differences, which the within-exposure
normalisation and the level column are there to expose.

Detectors flagged anomalous overall under the frozen rule
(within-exposure normalised median deviating over 10 percent and spread
above the permutation-null 99th percentile): {anom_txt}. Frame-level
robust-z>5 anomalies within epoch groups are listed as observed values
in tables.txt.

The pipeline comparison (median err / measured global sigma =
{fmt(err_ratio,4)}) is {err_verdict}. Implied excess sigmas from
err^2 - var_poisson are tabulated per frame regardless; they are a
pipeline-model comparison, not a direct electronic read-noise
measurement from pixels, and are reported only under the units verdict
above.

Scaling is reported descriptively over the 9 exposure medians with good frames, of 10 sampled: the
correlation of sigma_hp with sqrt(level/exptime) is r = {fmt(scale_r,4)}
(exposure time is constant here, so this is a level correlation and no
exposure-time scaling is measurable in this sample). Photon noise from
a higher sky level in a fixed exposure raises the blank-pixel sigma in
surface-brightness units with the same estimator, so this correlation
alone does not separate photon noise from read noise; no decomposition
is claimed from scaling alone.

## Limitations and not checked

- The total blank-pixel sigma contains sky photon noise (and dark) as
  well as any read noise and pipeline-introduced correlation. It is not
  equated with electronic read noise anywhere in this entry. With a
  single filter, single exposure time and two epochs, October-vs-November
  stability of the estimator is measured, but a photon/read decomposition
  is not.
- No amplifier geometry is documented in the on-disk headers, so row and
  column bands are spatial diagnostics only. The amp33 and border
  reference-pixel arrays are inventoried in the audit but not measured:
  their mapping to the cal grid is not documented in the products used.
- Cross-exposure difference imaging of the same sky at the same detector
  pixels was not used (different mosaic pointings/epochs; see audit
  section).
- Coverage: 45 of 180 frames are BADQ under the frozen coverage flag (frac_base<0.20, in some cases also fewer than 100 kept blocks), 44 of them in November: one sampled November exposure is BADQ on all 18 detectors and two more lose 12-13 detectors, so November medians rest on 46 good frames from 4 exposures against October 89 from 5. The BADQ pointings are those whose catalogue masks leave the least usable area (per-frame frac_base and ncat in tables.txt).
- No engineering-quality screen is applied: the CT1 program-1087 list
  used for the manifest has no quality column. Frames are excluded only
  by the frozen BADQ/ERROR flags.
- Satellite trails are mitigated only by clipping and coverage cuts.
  The persistence mask covers bright preceding sources only.
- err and var_poisson are float16; quantization at the median level is
  small compared with the frame-to-frame spread but is not modelled.
- L3 coadd pixels were not re-measured; implications for coadd noise
  floors are limited to the L2 per-exposure covariance measured here.
- No candidate source, and no astrophysical population, is claimed.

## Reproduction

`sh code/muse_kepreadnoise/run_all.sh` rebuilds the audit, manifest,
planted test, gated measurement, summaries, figures and this entry from
the public bucket; raw frames are read by range request and not retained.
The staged tables bundle contains the sample, per-frame selected columns,
and all summary tables; the full frames/bands tables are rebuilt by
02_measure.py.
"""
open(f"{DEST}/{SLUG}.md", "w").write(md)
print("entry bytes", len(md.encode()))
print("ENTRY_DONE")
