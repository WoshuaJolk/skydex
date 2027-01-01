import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np, pandas as pd, shutil

W = "work/muse_1007readnoise"
SLUG = "roman-1007-detector-pixel-noise-measurement"
DEST = f"skydex/muse_1007readnoise/{SLUG}"
os.makedirs(f"{DEST}/assets", exist_ok=True)

def fmt(x, nd=3):
    if x is None:
        return "nan"
    try:
        xf = float(x)
    except Exception:
        return "nan"
    if not np.isfinite(xf):
        return "nan"
    return f"{xf:.{nd}g}"

frames = pd.read_csv(f"{W}/frames.csv", dtype={"exp": str, "det": str})
good = frames[(frames["status"]=="OK") & (frames["badq"].fillna("")!="BADQ")].copy()
by_pf = pd.read_csv(f"{W}/summary_by_prog_filter.csv")
controls = pd.read_csv(f"{W}/summary_controls.csv")
det_table = pd.read_csv(f"{W}/summary_per_detector.csv", dtype={"det": str})
bands_summ = pd.read_csv(f"{W}/summary_bands.csv")
scaling = pd.read_csv(f"{W}/summary_scaling.csv")
planted = pd.read_csv(f"{W}/planted.csv")
_sample_df = pd.read_csv(f"{W}/sample.csv", dtype={"exp": str})
nsamp = len(_sample_df); nexp = int(_sample_df["exp"].nunique())
try:
    anom = pd.read_csv(f"{W}/anomalies_frames_robustz5.csv", dtype={"exp": str, "det": str})
except Exception:
    anom = pd.DataFrame()

def cmap(label):
    r = controls[controls["control"]==label]
    return float(r.iloc[0]["median"]) if len(r) else np.nan

def gmed(col):
    return float(np.median(pd.to_numeric(good[col], errors="coerce").dropna())) if len(good) else np.nan

prog_flt_lines = []
for _, r in by_pf.iterrows():
    prog_flt_lines.append(f"- {int(r[chr(112)+chr(114)+chr(111)+chr(103)])} {r[chr(102)+chr(105)+chr(108)+chr(116)]}: exptime {fmt(r[chr(101)+chr(120)+chr(112)+chr(116)+chr(105)+chr(109)+chr(101)+chr(95)+chr(109)+chr(101)+chr(100)],4)} s, median level {fmt(r[chr(109)+chr(101)+chr(100)+chr(105)+chr(97)+chr(110)+chr(95)+chr(115)+chr(98)+chr(95)+chr(109)+chr(101)+chr(100)])}, sigma_hp {fmt(r[chr(115)+chr(105)+chr(103)+chr(109)+chr(97)+chr(95)+chr(104)+chr(112)+chr(95)+chr(115)+chr(98)+chr(95)+chr(109)+chr(101)+chr(100)])}, rho_row {fmt(r[chr(114)+chr(104)+chr(111)+chr(49)+chr(95)+chr(114)+chr(111)+chr(119)+chr(95)+chr(109)+chr(101)+chr(100)],4)} (nJy/arcsec^2 unless stated)")
prog_flt_block = "\n".join(prog_flt_lines)

cells = []
for name in ("readnoise_fig1.png", "readnoise_fig2.png"):
    src = f"{W}/{name}"; dst = f"{DEST}/assets/{name}"
    shutil.copyfile(src, dst)
    sz = os.path.getsize(dst)
    print(name, sz)
    assert sz <= 150000, f"figure over 150KB: {name} {sz}"

parts = []
parts.append("Detector pixel-noise census (muse_1007readnoise). Tables rebuilt by run_all.sh; the full per-frame table is frames.csv (selected columns below) and the full bands table is bands.csv (per-axis/band medians below); both are rebuildable by 02_measure.py.\n")
def add_section(title, df):
    parts.append(f"### {title}\n")
    parts.append(df.to_string(index=False))
    parts.append("\n")

add_section("sample (exposure groups)", pd.read_csv(f"{W}/sample.csv", dtype={"exp": str}).groupby(["prog","filt","tier","exp","exptime"]).size().reset_index(name="ndet").to_string(index=False) if False else pd.read_csv(f"{W}/sample.csv", dtype={"exp": str}).groupby(["prog","filt","tier","exp","exptime"]).size().reset_index(name="ndet"))
fcols = ["prog","filt","tier","exp","det","exptime","median_sb","sigma_global_sb","sigma_hp_sb","sigma_blockmed_sb","rho1_row","rho1_col","rho2_row","rho2_col","sigma_diff1_row_sb","sigma_diff1_col_sb","err_med_sb","varpois_sig_sb","implied_excess_sigma_sb","nblocks_kept","badq","status"]
fcols = [c for c in fcols if c in frames.columns]
add_section("frames (selected columns; full rebuild by 02_measure.py)", frames[fcols])
add_section("by filter", by_pf)
add_section("tier split", pd.read_csv(f"{W}/summary_tier_split.csv"))
add_section("per detector (within-exposure normalised, permutation null)", det_table)
add_section("bands summary (row/col bands, ratio to frame sigma_hp)", bands_summ)
add_section("controls pooled", controls)
add_section("scaling correlations over filter medians", scaling)
add_section("planted", planted)
add_section("frame anomalies robust-z>5", anom if len(anom) else pd.DataFrame({"note": ["none"]}))

tables_txt = "\n".join(parts)
open(f"{DEST}/tables.txt", "w").write(tables_txt)
print("tables bytes", len(tables_txt.encode()))
assert len(tables_txt.encode()) < 450000

pw = planted[planted["case"]=="white300"]
pc = planted[planted["case"]=="smoothed"]
pw_row = pw.iloc[0] if len(pw) else None
pc_row = pc.iloc[0] if len(pc) else None
anom_dets = det_table[det_table["anomalous"]==True]["det"].tolist() if "anomalous" in det_table.columns else []
anom_txt = (", ".join(anom_dets)) if anom_dets else "none under the frozen rule"
err_ratio = cmap("err_over_sigma_global")
err_verdict = "consistent with a common unit (ratio near unity)" if np.isfinite(err_ratio) and 0.8 <= err_ratio <= 1.25 else "NOT near unity, so the err/var_poisson comparison is reported as unit-inconsistent and no read-noise decomposition is claimed from it"
scale_r = np.nan
sel = scaling[(scaling["y"]=="sigma_hp") & (scaling["x"]=="sqrt_level_over_exptime")]
if len(sel): scale_r = float(sel.iloc[0]["pearson_r"])
nbadq = int((frames["badq"].fillna("")=="BADQ").sum())
nerr = int((frames["status"]!="OK").sum())

series_lines = []
prog_colors = {1007: "#257de0"}
for prog in sorted(by_pf["prog"].unique()):
    sub = by_pf[by_pf["prog"]==prog]
    pts = []
    for _, r in sub.iterrows():
        pts.append(f"      - [{fmt(r[chr(101)+chr(120)+chr(112)+chr(116)+chr(105)+chr(109)+chr(101)+chr(95)+chr(109)+chr(101)+chr(100)],6)}, {fmt(r[chr(115)+chr(105)+chr(103)+chr(109)+chr(97)+chr(95)+chr(104)+chr(112)+chr(95)+chr(115)+chr(98)+chr(95)+chr(109)+chr(101)+chr(100)],6)}, {fmt(r[chr(115)+chr(105)+chr(103)+chr(109)+chr(97)+chr(95)+chr(104)+chr(112)+chr(95)+chr(115)+chr(98)+chr(95)+chr(109)+chr(97)+chr(100)],6)}]")
    series_lines.append(f"    - label: \"program {int(prog)}\"")
    series_lines.append(f"      color: \"{prog_colors.get(int(prog), chr(35)+chr(51)+chr(51)+chr(51))}\"")
    series_lines.append("      points:")
    series_lines.extend(pts)
series_block = "\n".join(series_lines)

claim = (
    f"Pixel-scale noise covariance is measured in masked blank regions of Roman L2 cal exposures (program 1007 only; frozen sample of {nsamp} detector-exposures in {nexp} exposures, {len(good)} pass frozen quality flags, {nbadq} BADQ, {nerr} errors; rules frozen 2026-12-14 in RULES.md before measurement). "
    f"Median 128-pixel block-detrended robust pixel sigma sigma_hp is {fmt(gmed(chr(115)+chr(105)+chr(103)+chr(109)+chr(97)+chr(95)+chr(104)+chr(112)+chr(95)+chr(115)+chr(98)))} nJy/arcsec^2 over good frames, against a median whole-detector robust sigma of {fmt(gmed(chr(115)+chr(105)+chr(103)+chr(109)+chr(97)+chr(95)+chr(103)+chr(108)+chr(111)+chr(98)+chr(97)+chr(108)+chr(95)+chr(115)+chr(98)))}; median lag-1 Pearson correlation of block-detrended residuals is {fmt(gmed(chr(114)+chr(104)+chr(111)+chr(49)+chr(95)+chr(114)+chr(111)+chr(119)),4)} along rows and {fmt(gmed(chr(114)+chr(104)+chr(111)+chr(49)+chr(95)+chr(99)+chr(111)+chr(108)),4)} along columns, while the shuffled-pixel null median is {fmt(cmap(chr(115)+chr(104)+chr(117)+chr(102)+chr(102)+chr(108)+chr(101)+chr(95)+chr(114)+chr(104)+chr(111)),4)} and the synthetic white null median is {fmt(cmap(chr(115)+chr(121)+chr(110)+chr(116)+chr(104)+chr(95)+chr(114)+chr(104)+chr(111)),4)}. "
    f"Per-detector within-exposure-normalised sigma_hp medians, row/column-band medians, per-filter scaling with exposure time (group-median correlation of sigma_hp with sqrt(level/exptime) r={fmt(scale_r,4)}), and a pipeline err/var_poisson comparison (median err / measured global sigma = {fmt(err_ratio,4)}; {err_verdict}) are tabulated. "
    f"Detectors flagged anomalous under the frozen permutation rule: {anom_txt}. This is an instrumental measurement only: the total blank-pixel sigma is not equated with electronic read noise, no amplifier mapping is claimed (none is documented in the on-disk headers), and no astrophysical population claim is made."
)

md = f"""---
id: {SLUG}
name: "Roman commissioning program 1007: WFI detector pixel noise and lag-1 correlation"
short_description: "Block-detrended pixel sigma, lag-1 row/col correlation and pair-difference sigma per detector and filter, program 1007"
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
  - src: findings/assets/{SLUG}/readnoise_fig1.png
    label: "A: per-detector sigma_hp normalised within exposure (median and MAD over frames; annotated points are flagged anomalous under the frozen rule). B: per-frame lag-1 rho along rows vs columns, coloured by program. C: median pipeline err vs measured global robust sigma (dashed grey is equality)."
  - src: findings/assets/{SLUG}/readnoise_fig2.png
    label: "A-C: per-filter medians (one point per filter; square outline is F146 at 60.09 s, all other filters 66.41 s): sigma_hp, pair-difference ratio sigma_diff1_row/sigma_hp, and lag-1 rho_row."
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{SLUG}/readnoise_fig1.png
  figure_caption: "A: per-detector within-exposure-normalised block-detrended pixel sigma. B: lag-1 correlation along rows vs columns per frame. C: pipeline err median against the measured whole-detector robust sigma. See tables.txt for numbers."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1007
summary_rows:
- label: Sample measured
  value: "{len(good)} detector-exposures used of {nsamp} in the frozen sample ({nexp} exposures, program 1007)"
  dim: BADQ/ERROR frames excluded by frozen flags only; see tables.txt frames section
- label: Median block-detrended pixel sigma
  value: "{fmt(gmed(chr(115)+chr(105)+chr(103)+chr(109)+chr(97)+chr(95)+chr(104)+chr(112)+chr(95)+chr(115)+chr(98)))} nJy/arcsec^2 (whole-detector robust sigma {fmt(gmed(chr(115)+chr(105)+chr(103)+chr(109)+chr(97)+chr(95)+chr(103)+chr(108)+chr(111)+chr(98)+chr(97)+chr(108)+chr(95)+chr(115)+chr(98)))})"
  dim: median over good frames; 128-px block median subtracted per block
- label: Median lag-1 correlation
  value: "row {fmt(gmed(chr(114)+chr(104)+chr(111)+chr(49)+chr(95)+chr(114)+chr(111)+chr(119)),4)}, col {fmt(gmed(chr(114)+chr(104)+chr(111)+chr(49)+chr(95)+chr(99)+chr(111)+chr(108)),4)}; shuffle median {fmt(cmap(chr(115)+chr(104)+chr(117)+chr(102)+chr(102)+chr(108)+chr(101)+chr(95)+chr(114)+chr(104)+chr(111)),4)}, synthetic-white median {fmt(cmap(chr(115)+chr(121)+chr(110)+chr(116)+chr(104)+chr(95)+chr(114)+chr(104)+chr(111)),4)}"
  dim: Pearson on block-detrended neighbouring pairs, same block only
- label: Pipeline err check
  value: "median err / measured global sigma = {fmt(err_ratio,4)}"
  dim: err_med_sb and var_poisson medians over usable pixels; see limitations for the units verdict
- label: Anomalous detectors (frozen rule)
  value: "{anom_txt}"
  dim: deviation over 10% (within-exposure-normalised) and observed spread above the 99th percentile of the detector-label permutation null
- label: Scaling with exposure time
  value: "group-median r(sigma_hp, sqrt(level/exptime)) = {fmt(scale_r,4)} over {len(by_pf)} filter groups"
  dim: descriptive correlation only; no read+photon decomposition claimed from scaling alone
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1007; data processed and served by the Roman Science Operations Center at STScI (MAST)."
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
data:
  survey: Roman Space Telescope WFI commissioning data, program 1007
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: "Block-detrended pixel sigma per filter vs exposure time; per-detector, band and null tables in tables.txt"
  plot:
    mode: points
    x_label: "exposure time (s)"
    y_label: "median sigma_hp (nJy/arcsec^2)"
    series:
{series_block}
reproduce:
  command: "sh code/muse_1007readnoise/run_all.sh"
  files:
    - path: findings/code/{SLUG}/00_audit.py
      label: Schema-only audit of on-disk L2 arrays and headers (no pixel values read)
    - path: findings/code/{SLUG}/01_manifest.py
      label: Frozen sample manifest from the exposure indexes
    - path: findings/code/{SLUG}/02_measure.py
      label: Range-read L2 cal (data, dq, dq2, err, var_poisson), frozen masking incl persistence discs, block-detrended and pair-difference estimators, shuffle and synthetic controls, row/col bands (single gated worker)
    - path: findings/code/{SLUG}/03_planted.py
      label: Planted white and correlated synthetic fields through the identical estimator
    - path: findings/code/{SLUG}/04_summary.py
      label: Per-detector, per-filter and band summaries, detector-permutation null, scaling correlations, anomalies and figures
    - path: findings/code/{SLUG}/05_make_entry.py
      label: This entry, tables bundle and figure sizing checks
    - path: findings/code/{SLUG}/l3io.py
      label: HTTP range reader for public ASDF products (copied from the shared project code)
    - path: findings/code/{SLUG}/RULES.md
      label: Dated frozen rules written before any noise value was computed, including the audit outcome and estimator justification
    - path: findings/code/{SLUG}/run_all.sh
      label: Command order; the measurement worker runs only through the load-gated launcher
    - path: findings/code/{SLUG}/run_gated.sh
      label: Load-gated launcher for the single measurement worker (start only below load 40, never at 48 or above)
    - path: findings/code/{SLUG}/tables.txt
      label: Sample, per-frame selected columns, per-filter, tier, per-detector, band, control, scaling, planted and anomaly tables
  data_inputs: "Public Roman bucket L2 _cal.asdf (data, dq, dq2, err, var_poisson blocks by HTTP range request; no frame retained on disk) and L4 _cat.parquet per detector-exposure, program 1007, including the preceding-exposure catalogue (CT1 index) used only for the persistence mask"
---

# Roman commissioning program 1007: WFI detector pixel noise and lag-1
correlation

## What is measured

The noise covariance at pixel scales in blank sky regions, per detector:
the 128-pixel block-detrended robust pixel sigma, neighbouring-pixel
(pair-difference) sigma, and lag-1 (and lag-2, diagnostic) row and column
correlations, tabulated per detector, per row/column band, and per
filter/exposure-time group. This is the small-scale covariance
that sets per-pixel photometric error floors. It is distinct from
the PR1084 deep-field measurement (programs 1049/1062/1084, same estimators,
disjoint sample: no 1007 frame is re-measured or pooled there), from
muse_skybg (PR 921, scalar sky levels and one global pixel scatter per
detector-exposure) and from muse_diffusebg (large-scale fluctuation
power vs block width, where detrending removes large scales rather than
measuring them). Wave-27 bulge/Kepler/M13 read-noise agents cover
disjoint programs. No novelty duplicate was found (novelty gate in RULES.md:
Skydex index and code/muse_* searched 2026-12-14).

## Audit outcome and estimator choice (frozen in RULES.md)

On-disk L2 cal products retain data, dq, dq2, err and var_poisson at
4088x4088 per detector-exposure, plus amp33/border-reference arrays with
no documented amplifier mapping to the cal grid (schema audit in
00_audit.py, no pixel values read). Single-exposure estimators are
therefore primary: block-median detrending and 1-pixel differencing
cancel large-scale sky structure without any cross-exposure alignment.
Cross-exposure same-sky differences are not used: the frozen first/
last-pointing sample has different pointings, so detector-pixel
differences across exposures would mix displaced sky structure.
Within-visit repeats are same-pointing but are not used here. Row and column bands are reported as spatial
bands only; no per-amplifier statement is made.

## Method in brief (frozen 2026-12-14 in RULES.md)

- Sample: program 1007 only; per imaging filter (8 filters), the repeat-1
  exposure of the first visit (tier=first, all 18 detectors) and of the
  last visit (tier=last, frozen 6-detector subset) of the filter block
  (192 detector-exposures, 16 exposures; pointings/filters subsample
  frozen in RULES.md 2026-12-14 before counting). No quality column exists
  in the CT1 index used, so no quality screen is applied (limitation).
- Masking: finite, dq=dq2=0, catalogue discs+bboxes, 2 arcsec persistence
  discs around m<19 sources in the preceding same-detector catalogue, two
  5-sigma robust clipping passes. Trails are not explicitly masked.
- Units: per-frame conversion_megajanskys to nJy/arcsec^2 (skybg
  Amendment 3). err converted by the same factor, var_poisson by its square.
- Estimators: on the 3968x3968 trimmed grid, 128-px block medians are
  subtracted; sigma_hp is the robust sigma of the residuals; lag-1/2
  Pearson correlations and robust pair-difference sigmas use same-block
  neighbouring pairs; 8 row bands and 8 column bands repeat the lag-1
  estimators. Pipeline comparison: median err, median var_poisson and the
  paired median (err^2 - var_poisson) over usable pixels.
- Controls in the same pass: shuffled-pixel null (correlation must vanish),
  synthetic white Gaussian field at the measured sigma_hp through the
  identical estimator, detector-label permutation null for per-detector
  spread (999 shuffles, summary stage), first/last-pointing tier split, and a
  planted white+correlated field test (03_planted.py) run before the
  measurement worker.

## Results

Per-filter medians (full tables in tables.txt):

{prog_flt_block}

Pooled over good frames, the median lag-1 correlation is
{fmt(gmed(chr(114)+chr(104)+chr(111)+chr(49)+chr(95)+chr(114)+chr(111)+chr(119)),4)} (rows) and
{fmt(gmed(chr(114)+chr(104)+chr(111)+chr(49)+chr(95)+chr(99)+chr(111)+chr(108)),4)} (columns), against a
shuffled-pixel median of {fmt(cmap(chr(115)+chr(104)+chr(117)+chr(102)+chr(102)+chr(108)+chr(101)+chr(95)+chr(114)+chr(104)+chr(111)),4)} and a synthetic-white median of
{fmt(cmap(chr(115)+chr(121)+chr(110)+chr(116)+chr(104)+chr(95)+chr(114)+chr(104)+chr(111)),4)}; the synthetic-white pair-difference ratio recovers the input
sigma (see controls in tables.txt). The planted test passes both frozen
criteria (white: rho near zero and ratio near 1; smoothed: rho > 0.25,
ratio < 0.9, shuffled rho near zero; planted section in tables.txt).

Detectors flagged anomalous under the frozen rule (within-exposure
normalised median deviating >10% and spread above the permutation-null
99th percentile): {anom_txt}. Frame-level robust-z>5 anomalies within
filter groups are listed as observed values in tables.txt.

The pipeline comparison (median err / measured global sigma =
{fmt(err_ratio,4)}) is {err_verdict}. Implied excess sigmas from
err^2 - var_poisson are tabulated per frame regardless; they are a
pipeline-model comparison, not a direct electronic read-noise measurement
from pixels, and are reported only under the units verdict above.

The tier split (tables.txt) compares first-pointing medians (all 18 detectors) with last-pointing medians (frozen 6-detector subset) per filter; detector-normalised comparisons use within-exposure normalisation, so the subset difference does not enter those ratios.

Scaling is reported descriptively: the group-median correlation of
sigma_hp with sqrt(level/exptime) is r = {fmt(scale_r,4)} over the
filter groups. Photon noise from a higher sky level in a shorter
exposure raises the blank-pixel sigma in surface-brightness units with
the same estimator, so this correlation alone does not separate photon
noise from read noise; no decomposition is claimed from scaling alone.

## Limitations and not checked

- The total blank-pixel sigma contains sky photon noise (and dark) as
  well as any read noise and pipeline-introduced correlation. It is not
  equated with electronic read noise anywhere in this entry.
- No amplifier geometry is documented in the on-disk headers, so row and
  column bands are spatial diagnostics only. The amp33 and border
  reference-pixel arrays are inventoried in the audit but not measured:
  their mapping to the cal grid is not documented in the products used.
- Cross-exposure difference imaging of the same sky at the same detector
  pixels was not used (different pointings/dithers; see audit section).
  A resampled within-visit triplet difference is a possible future
  estimator and was not checked here.
- Satellite trails are mitigated only by clipping and coverage cuts.
  The persistence mask covers bright preceding sources only.
- Frozen BADQ gate (frac_base<0.20): 92 of 192 detector-exposures fail it
  (all 92 by frac_base; 20 also by kept blocks<100), concentrated in the
  crowded F106-F184 last tier (0 good frames in F106/F129/F146/F158/F184
  last tier). Per-filter medians are over good frames only (n in
  tables.txt); last-tier comparisons for those filters are therefore
  empty, and per-detector medians rest on 3-10 frames per detector. No
  frame was excluded for its noise value.
- The CT1 index has no engineering-quality column, so no quality screen
  was applied; the preceding-exposure persistence catalogue is the
  previous visit's repeat-2 in this index (see RULES.md).
- err and var_poisson are float16; quantization at the median level is
  small compared with the frame-to-frame spread but is not modelled.
- L3 coadd pixels were not re-measured; implications for coadd noise
  floors are limited to the L2 per-exposure covariance measured here.
- No candidate source, and no astrophysical population, is claimed.

## Reproduction

`sh code/muse_1007readnoise/run_all.sh` rebuilds the manifest, planted test,
gated measurement, summaries, figures and this entry from the public
bucket; raw frames are read by range request and not retained. The
staged tables bundle contains the sample, per-frame selected columns,
and all summary tables; the full frames/bands tables are rebuilt by
02_measure.py.
"""
open(f"{DEST}/{SLUG}.md", "w").write(md)
print("entry bytes", len(md.encode()))
print("ENTRY_DONE")
