import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np, pandas as pd, shutil

W = "work/muse_m13readnoise"
SLUG = "roman-m13-1055-stare-detector-read-noise-measurement"
DEST = f"skydex/muse_m13readnoise/{SLUG}"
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
by_block = pd.read_csv(f"{W}/summary_by_block.csv")
controls = pd.read_csv(f"{W}/summary_controls.csv")
det_table = pd.read_csv(f"{W}/summary_per_detector.csv", dtype={"det": str})
coverage = pd.read_csv(f"{W}/summary_coverage_per_detector.csv", dtype={"det": str})
date_stab = pd.read_csv(f"{W}/summary_date_stability.csv", dtype={"det": str})
exp_med_tab = pd.read_csv(f"{W}/summary_exposure_medians.csv", dtype={"exp": str})
trend = pd.read_csv(f"{W}/summary_trend.csv")
bands_summ = pd.read_csv(f"{W}/summary_bands.csv")
planted = pd.read_csv(f"{W}/planted.csv")
try:
    anom = pd.read_csv(f"{W}/anomalies_frames_robustz5.csv", dtype={"exp": str, "det": str})
except Exception:
    anom = pd.DataFrame()

def cmap(label):
    r = controls[controls["control"]==label]
    return float(r.iloc[0]["median"]) if len(r) else np.nan

def gmed(col):
    return float(np.median(pd.to_numeric(good[col], errors="coerce").dropna())) if len(good) else np.nan

block_lines = []
for _, r in by_block.iterrows():
    block_lines.append(f"- {r['block']} block: {int(r['nframes'])} good detector-exposures in {int(r['nexp'])} exposures, exptime {fmt(r['exptime_med'],4)} s, median level {fmt(r['median_sb_med'])}, sigma_hp {fmt(r['sigma_hp_sb_med'])}, rho1_row {fmt(r['rho1_row_med'],4)}, rho1_col {fmt(r['rho1_col_med'],4)}, median base coverage {fmt(r['frac_base_med'],3)} (nJy/arcsec^2 unless stated)")
block_block = "\n".join(block_lines)

for name in ("m13readnoise_fig1.png", "m13readnoise_fig2.png"):
    src = f"{W}/{name}"; dst = f"{DEST}/assets/{name}"
    shutil.copyfile(src, dst)
    sz = os.path.getsize(dst)
    print(name, sz)
    assert sz <= 150000, f"figure over 150KB: {name} {sz}"

parts = []
parts.append("M13 1055 F146 stare detector noise (muse_m13readnoise). Tables rebuilt by run_all.sh; the full per-frame table is frames.csv (selected columns below) and the full bands table is bands.csv (per-axis/band medians below); both are rebuildable by 02_measure.py.\n")
def add_section(title, df):
    parts.append(f"### {title}\n")
    parts.append(df.to_string(index=False))
    parts.append("\n")

sample = pd.read_csv(f"{W}/sample.csv", dtype={"exp": str})
add_section("sample (exposure groups)", sample.groupby(["block","stare_index","exp","date","exptime"]).size().reset_index(name="ndet"))
fcols = ["block","stare_index","exp","det","exptime","median_sb","sigma_global_sb","sigma_hp_sb","sigma_blockmed_sb","rho1_row","rho1_col","sigma_diff1_row_sb","sigma_diff1_col_sb","err_med_sb","varpois_sig_sb","implied_excess_sigma_sb","frac_base","nblocks_kept","badq","status"]
fcols = [c for c in fcols if c in frames.columns]
add_section("frames (selected columns; full rebuild by 02_measure.py)", frames[fcols])
add_section("by block", by_block)
add_section("per detector (within-exposure normalised, permutation null)", det_table)
add_section("coverage per detector (all OK frames incl BADQ)", coverage)
add_section("date stability per detector (block-label permutation)", date_stab)
add_section("per-exposure medians", exp_med_tab)
add_section("trend correlations (descriptive)", trend)
add_section("bands summary (row/col bands, ratio to frame sigma_hp)", bands_summ)
add_section("controls pooled", controls)
add_section("planted", planted)
add_section("frame anomalies robust-z>5", anom if len(anom) else pd.DataFrame({"note": ["none"]}))
tables_txt = "\n".join(parts)
open(f"{DEST}/tables.txt", "w").write(tables_txt)
print("tables bytes", len(tables_txt.encode()))
assert len(tables_txt.encode()) < 450000

anom_dets = det_table[det_table["anomalous"]==True]["det"].tolist() if "anomalous" in det_table.columns else []
anom_txt = (", ".join(anom_dets)) if anom_dets else "none under the frozen rule"
unstable = date_stab[date_stab["date_unstable"]==True]["det"].tolist() if "date_unstable" in date_stab.columns else []
unstable_txt = (", ".join(unstable)) if unstable else "none under the frozen rule"
ratios = pd.to_numeric(date_stab["ratio_norm_nov_over_oct"], errors="coerce").dropna()
ratio_min = float(ratios.min()) if len(ratios) else np.nan
ratio_max = float(ratios.max()) if len(ratios) else np.nan
err_ratio = cmap("err_over_sigma_global")
err_verdict = "consistent with a common unit (ratio inside the frozen [0.8, 1.25] band)" if np.isfinite(err_ratio) and 0.8 <= err_ratio <= 1.25 else "NOT inside the frozen [0.8, 1.25] band, so the err/var_poisson comparison is reported as unit-inconsistent and no read-noise decomposition is claimed from it"
nbadq = int((frames["badq"].fillna("")=="BADQ").sum())
nerr = int((frames["status"]!="OK").sum())
nsample = len(sample)
pw = planted[planted["case"]=="white300"]; pc = planted[planted["case"]=="smoothed"]
pw_pass = "pass" if len(pw) and abs(float(pw.iloc[0]["rho1_row"]))<=0.05 and abs(float(pw.iloc[0]["rho1_col"]))<=0.05 else "fail"
pc_pass = "pass" if len(pc) and float(pc.iloc[0]["rho1_row"])>0.25 and float(pc.iloc[0]["rho1_col"])>0.25 else "fail"

def trend_r(block, y):
    sel = trend[(trend["block"]==block) & (trend["y"]==y)]
    return float(sel.iloc[0]["pearson_r"]) if len(sel) else np.nan

blk_oct = by_block[by_block["block"]=="oct"]; blk_nov = by_block[by_block["block"]=="nov"]
oct_sig = float(blk_oct.iloc[0]["sigma_hp_sb_med"]) if len(blk_oct) else np.nan
nov_sig = float(blk_nov.iloc[0]["sigma_hp_sb_med"]) if len(blk_nov) else np.nan
cov_min_det = coverage.iloc[int(coverage["frac_base_med"].idxmin())] if len(coverage) else None
cov_txt = f"lowest per-detector median base coverage is {fmt(cov_min_det['frac_base_med'],3)} ({cov_min_det['det']})" if cov_min_det is not None else "coverage not available"

series_lines = []
blk_colors = {"oct": "#257de0", "nov": "#d1495b"}
for block in ("oct","nov"):
    sub = exp_med_tab[exp_med_tab["block"]==block].sort_values("stare_index")
    pts = []
    for _, r in sub.iterrows():
        pts.append(f"      - [{fmt(r['hours_from_block_start'],5)}, {fmt(r['sigma_hp_sb_med'],6)}, {fmt(r['sigma_hp_sb_mad'],5)}]")
    series_lines.append(f"    - label: \"{block} block\"")
    series_lines.append(f'      color: "{blk_colors[block]}"')
    series_lines.append("      points:")
    series_lines.extend(pts)
series_block = "\n".join(series_lines)

claim = (
    f"Pixel-scale noise covariance is measured in source-masked blank regions of the crowded M13 field in Roman L2 cal exposures (program 1055, F146 stare, dither NONE; frozen sample of {nsample} detector-exposures in 14 exposures, {len(good)} pass frozen quality flags, {nbadq} BADQ, {nerr} errors; rules frozen 2026-12-14 in RULES.md before any 1055 noise value was computed). "
    f"Median 128-pixel block-detrended robust pixel sigma sigma_hp is {fmt(gmed('sigma_hp_sb'))} nJy/arcsec^2 over good frames (oct block median {fmt(oct_sig)}, nov block median {fmt(nov_sig)}), against a median whole-detector robust sigma of {fmt(gmed('sigma_global_sb'))}; median lag-1 Pearson correlation of block-detrended residuals is {fmt(gmed('rho1_row'),4)} along rows and {fmt(gmed('rho1_col'),4)} along columns, while the shuffled-pixel null median is {fmt(cmap('shuffle_rho'),4)} and the synthetic white null median is {fmt(cmap('synth_rho'),4)}. "
    f"Per-detector within-exposure-normalised sigma_hp medians, row/column-band medians, per-detector coverage ({cov_txt}), a pipeline err/var_poisson comparison (median err / measured global sigma = {fmt(err_ratio,4)}; {err_verdict}), and date stability between the two stare blocks (per-detector normalised nov/oct median ratios span {fmt(ratio_min,3)} to {fmt(ratio_max,3)}; date-unstable under the frozen permutation rule: {unstable_txt}) are tabulated. "
    f"Detectors flagged anomalous under the frozen permutation rule: {anom_txt}. This is an instrumental measurement only: the total blank-pixel sigma is not equated with electronic read noise, no amplifier mapping is claimed (none is documented in the on-disk headers), and no astrophysical population claim is made."
)

md = f"""---
id: {SLUG}
name: "Roman commissioning: M13 1055 F146 stare WFI detector pixel noise and date stability"
short_description: "Block-detrended pixel sigma, lag-1 correlation and oct-nov stability per detector in the M13 F146 stare"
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
  - src: findings/assets/{SLUG}/m13readnoise_fig1.png
    label: "A: per-detector sigma_hp normalised within exposure (median and MAD over frames; annotated points are flagged anomalous under the frozen rule). B: per-frame lag-1 rho along rows vs columns, coloured by stare block. C: median pipeline err vs measured global robust sigma (dashed grey is equality)."
  - src: findings/assets/{SLUG}/m13readnoise_fig2.png
    label: "A: per-detector oct vs nov median sigma_hp (grey diagonal is equality; annotated points are date-unstable under the frozen rule). B: per-exposure median sigma_hp vs stare index within block. C: per-detector normalised nov/oct median ratio (dashed grey lines are 0.9 and 1.1)."
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{SLUG}/m13readnoise_fig1.png
  figure_caption: "A: per-detector within-exposure-normalised block-detrended pixel sigma. B: lag-1 correlation along rows vs columns per frame. C: pipeline err median against the measured whole-detector robust sigma. See tables.txt for numbers."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1055
- M13 (NGC 6205) F146 stare
summary_rows:
- label: Sample measured
  value: "{len(good)} detector-exposures used of {nsample} in the frozen sample (14 exposures, program 1055 F146 stare)"
  dim: BADQ/ERROR frames excluded by frozen flags only; see tables.txt frames section
- label: Median block-detrended pixel sigma
  value: "{fmt(gmed('sigma_hp_sb'))} nJy/arcsec^2 (whole-detector robust sigma {fmt(gmed('sigma_global_sb'))})"
  dim: median over good frames; 128-px block median subtracted per block
- label: Median lag-1 correlation
  value: "row {fmt(gmed('rho1_row'),4)}, col {fmt(gmed('rho1_col'),4)}; shuffle median {fmt(cmap('shuffle_rho'),4)}, synthetic-white median {fmt(cmap('synth_rho'),4)}"
  dim: Pearson on block-detrended neighbouring pairs, same block only
- label: Date stability (nov/oct)
  value: "per-detector normalised ratios {fmt(ratio_min,3)} to {fmt(ratio_max,3)}; unstable: {unstable_txt}"
  dim: frozen block-label permutation rule D1 in RULES.md; block medians oct {fmt(oct_sig)} and nov {fmt(nov_sig)} nJy/arcsec^2
- label: Pipeline err check
  value: "median err / measured global sigma = {fmt(err_ratio,4)}"
  dim: err_med_sb and var_poisson medians over usable pixels; see limitations for the units verdict
- label: Anomalous detectors (frozen rule)
  value: "{anom_txt}"
  dim: deviation over 10% (within-exposure-normalised) and observed spread above the 99th percentile of the detector-label permutation null
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1055 (M13 F146 stare); data processed and served by the Roman Science Operations Center at STScI (MAST)."
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
data:
  survey: Roman Space Telescope WFI commissioning data, program 1055
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: "Per-exposure median block-detrended pixel sigma vs hours from block start; per-detector, band, coverage and stability tables in tables.txt"
  plot:
    mode: points
    x_label: "hours from block start"
    y_label: "per-exposure median sigma_hp (nJy/arcsec^2)"
    series:
{series_block}
reproduce:
  command: "sh code/muse_m13readnoise/run_all.sh"
  files:
    - path: findings/code/{SLUG}/00_audit.py
      label: Schema-only audit of on-disk L2 arrays and headers (no pixel values read)
    - path: findings/code/{SLUG}/01_manifest.py
      label: Frozen sample manifest from the exposure index (F146 NONE stare indices per block, all 18 detectors)
    - path: findings/code/{SLUG}/02_measure.py
      label: Range-read L2 cal (data, dq, dq2, err, var_poisson), frozen masking incl persistence discs, block-detrended and pair-difference estimators, shuffle and synthetic controls, row/col bands (single gated worker)
    - path: findings/code/{SLUG}/03_planted.py
      label: Planted white and correlated synthetic fields through the identical estimator
    - path: findings/code/{SLUG}/04_summary.py
      label: Per-block, per-detector, coverage and band summaries, detector and block-label permutation nulls, date-stability and trend tables, anomalies and figures
    - path: findings/code/{SLUG}/05_make_entry.py
      label: This entry, tables bundle and figure sizing checks
    - path: findings/code/{SLUG}/l3io.py
      label: HTTP range reader for public ASDF products (copied from the shared project code)
    - path: findings/code/{SLUG}/RULES.md
      label: Dated frozen rules written before any 1055 noise value was computed, including the audit outcome, estimator justification and stability rules
    - path: findings/code/{SLUG}/run_all.sh
      label: Command order; the measurement worker runs only through the load-gated launcher
    - path: findings/code/{SLUG}/run_gated.sh
      label: Load-gated launcher for the single measurement worker (launch only while 1-min load is below 40)
    - path: findings/code/{SLUG}/tables.txt
      label: Sample, per-frame selected columns, per-block, per-detector, coverage, date-stability, trend, band, control, planted and anomaly tables
  data_inputs: "Public Roman bucket L2 _cal.asdf (data, dq, dq2, err, var_poisson blocks by HTTP range request; no frame retained on disk) and L4 _cat.parquet per detector-exposure, program 1055 F146 stare, including the preceding-exposure catalogue used only for the persistence mask"
---

# Roman commissioning: M13 1055 F146 stare detector pixel noise and date stability

## What is measured

The noise covariance at pixel scales in blank sky regions, per detector,
in the crowded M13 field: the 128-pixel block-detrended robust pixel
sigma, neighbouring-pixel (pair-difference) sigma, and lag-1 (and lag-2,
diagnostic) row and column correlations, tabulated per detector, per
row/column band, and per stare block. The new content relative to the
PR1084 read-noise entry (programs 1049, 1062, 1084; earliest/latest
exposures per filter) is the program 1055 F146 stare at fixed filter,
fixed 66.41 s exposure time and essentially fixed pointing: estimator
stability between the 2026-10-02 and 2026-11-04/05 stare blocks about
33 days apart, and the within-block trend over the stare index, with
the crowded-field source masking of that entry applied unchanged. No
novelty duplicate was found (novelty gate in RULES.md: Skydex index,
gh PR titles and folder checks searched 2026-12-14).

## Audit outcome and estimator choice (frozen in RULES.md)

On-disk L2 cal products retain data, dq, dq2, err and var_poisson at
4088x4088 per detector-exposure, plus amp33/border-reference arrays with
no documented amplifier mapping to the cal grid (schema audit in
00_audit.py, no pixel values read). Single-exposure estimators are
therefore primary: block-median detrending and 1-pixel differencing
cancel large-scale sky structure without any cross-exposure alignment.
Detector-pixel differences across exposures are not used: the stare
drifts by of order a pixel per exposure, so such differences would mix
displaced sky structure. Row and column bands are reported as spatial
bands only; no per-amplifier statement is made.

## Method in brief (frozen 2026-12-14 in RULES.md)

- Sample: program 1055, F146, dither NONE (stare) only, quality OK;
  oct block (2026-10-02) and nov block (2026-11-04/05); frozen stare
  indices 0, 120, 240, 360, 480, 600 and the last index in each block;
  all 18 detectors at every sampled exposure ({nsample} detector-exposures).
- Masking: finite, dq=dq2=0, catalogue discs+bboxes, 2 arcsec persistence
  discs around m<19 sources in the preceding same-detector catalogue, two
  5-sigma robust clipping passes. Trails are not explicitly masked.
  In this crowded field coverage is the limiting factor; per-detector
  base coverage is tabulated and the frozen BADQ rule (coverage below
  0.20 or fewer than 100 kept blocks) is applied unchanged.
- Units: per-frame conversion_megajanskys to nJy/arcsec^2. err converted
  by the same factor, var_poisson by its square.
- Estimators: on the 3968x3968 trimmed grid, 128-px block medians are
  subtracted; sigma_hp is the robust sigma of the residuals; lag-1/2
  Pearson correlations and robust pair-difference sigmas use same-block
  neighbouring pairs; 8 row bands and 8 column bands repeat the lag-1
  estimators. Pipeline comparison: median err, median var_poisson and the
  paired median (err^2 - var_poisson) over usable pixels.
- Controls in the same pass: shuffled-pixel null (correlation must
  vanish), synthetic white Gaussian field at the measured sigma_hp
  through the identical estimator, detector-label permutation null for
  per-detector spread (999 shuffles within block), planted white and
  correlated fields through the identical estimator (white {pw_pass},
  correlated {pc_pass} under the frozen criteria), the oct/nov block
  split, a block-label permutation null for per-detector date stability
  (999 shuffles within detector), and a descriptive within-block trend
  correlation.

## Results

Per-block medians (full tables in tables.txt):

{block_block}

Pooled over good frames, the median lag-1 correlation is
{fmt(gmed('rho1_row'),4)} (rows) and
{fmt(gmed('rho1_col'),4)} (columns), against a
shuffled-pixel median of {fmt(cmap('shuffle_rho'),4)} and a synthetic-white median of
{fmt(cmap('synth_rho'),4)}; the synthetic-white pair-difference ratio recovers the input
sigma (see controls in tables.txt). The planted test outcomes are white
{pw_pass} and correlated {pc_pass} under the frozen criteria (planted
section in tables.txt).

Date stability: per-detector within-exposure-normalised nov/oct median
sigma_hp ratios span {fmt(ratio_min,3)} to {fmt(ratio_max,3)} across the
{len(ratios)} detectors measurable in both blocks. Detectors flagged
date-unstable under the frozen rule (ratio outside [0.9, 1.1] and beyond
the 99th percentile of its own block-label permutation null):
{unstable_txt}. The pooled block medians are {fmt(oct_sig)} (oct) and
{fmt(nov_sig)} (nov) nJy/arcsec^2 at the same filter and exposure time.
Within-block descriptive trends of the per-exposure median sigma_hp
against stare index are r = {fmt(trend_r('oct','sigma_hp_sb_med'),3)} (oct) and
r = {fmt(trend_r('nov','sigma_hp_sb_med'),3)} (nov); no trend gate is applied.

Detectors flagged anomalous under the frozen rule (within-exposure
normalised median deviating >10% and spread above the permutation-null
99th percentile): {anom_txt}. Frame-level robust-z>5 anomalies within
block are listed as observed values in tables.txt.

The pipeline comparison (median err / measured global sigma =
{fmt(err_ratio,4)}) is {err_verdict}. Implied excess sigmas from
err^2 - var_poisson are tabulated per frame regardless; they are a
pipeline-model comparison, not a direct electronic read-noise measurement
from pixels, and are reported only under the units verdict above.

## Limitations and not checked

- The total blank-pixel sigma contains sky photon noise (and dark) as
  well as any read noise and pipeline-introduced correlation. It is not
  equated with electronic read noise anywhere in this entry.
- Crowding: the catalogue disc+bbox mask in the M13 core leaves reduced
  coverage ({cov_txt}); kept blocks already require at least 50% usable
  coverage, and BADQ frames are excluded from medians by the frozen rule.
  Residual faint-source wings below the catalogue limit are mitigated
  only by the robust clipping passes.
- No amplifier geometry is documented in the on-disk headers, so row and
  column bands are spatial diagnostics only. The amp33 and border
  reference-pixel arrays are inventoried in the audit but not measured:
  their mapping to the cal grid is not documented in the products used.
- Cross-exposure detector-pixel differences were not used (stare drift
  of order a pixel per exposure; see audit section). The two blocks are
  compared through per-exposure estimators, not pixel differences.
- Satellite trails are mitigated only by clipping and coverage cuts.
  The persistence mask covers bright preceding sources only.
- err and var_poisson are float16; quantization at the median level is
  small compared with the frame-to-frame spread but is not modelled.
- Only the frozen stare subsample (7 exposures per block) is measured;
  the remaining F146 stare exposures are not. L3 coadd pixels were not
  re-measured; implications for coadd noise floors are limited to the
  L2 per-exposure covariance measured here.
- No candidate source, and no astrophysical population, is claimed.

## Reproduction

`sh code/muse_m13readnoise/run_all.sh` rebuilds the manifest, planted test,
gated measurement, summaries, figures and this entry from the public
bucket; raw frames are read by range request and not retained. The
staged tables bundle contains the sample, per-frame selected columns,
and all summary tables; the full frames/bands tables are rebuilt by
02_measure.py.
"""
open(f"{DEST}/{SLUG}.md", "w").write(md)
print("entry bytes", len(md.encode()))
print("ENTRY_DONE")
