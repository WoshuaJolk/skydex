import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np, pandas as pd, shutil

W = "work/muse_1026readnoise"
SLUG = "roman-1026-detector-pixel-noise-measurement"
DEST = f"skydex/muse_1026readnoise/{SLUG}"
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
sample = pd.read_csv(f"{W}/sample.csv", dtype={"exp": str})
good = frames[(frames["status"]=="OK") & (frames["badq"].fillna("")!="BADQ")].copy()
by_pf = pd.read_csv(f"{W}/summary_by_prog_filter.csv")
controls = pd.read_csv(f"{W}/summary_controls.csv")
det_table = pd.read_csv(f"{W}/summary_per_detector.csv", dtype={"det": str})
bands_summ = pd.read_csv(f"{W}/summary_bands.csv")
scaling = pd.read_csv(f"{W}/summary_scaling.csv")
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

prog_flt_lines = []
for _, r in by_pf.iterrows():
    prog_flt_lines.append(f"- {int(r['prog'])} {r['filt']}: exptime {fmt(r['exptime_med'],4)} s, median level {fmt(r['median_sb_med'])}, sigma_hp {fmt(r['sigma_hp_sb_med'])}, rho_row {fmt(r['rho1_row_med'],4)} (nJy/arcsec^2 unless stated)")
prog_flt_block = "\n".join(prog_flt_lines)

for name in ("readnoise_fig1.png", "readnoise_fig2.png"):
    src = f"{W}/{name}"; dst = f"{DEST}/assets/{name}"
    shutil.copyfile(src, dst)
    sz = os.path.getsize(dst)
    print(name, sz)
    assert sz <= 150000, f"figure over 150KB: {name} {sz}"

parts = []
parts.append("Detector pixel-noise census (muse_1026readnoise). Tables rebuilt by run_all.sh; the full per-frame table is frames.csv (selected columns below) and the full bands table is bands.csv (per-axis/band medians below); both are rebuildable by 02_measure.py.\n")
def add_section(title, df):
    parts.append(f"### {title}\n")
    parts.append(df.to_string(index=False))
    parts.append("\n")

add_section("sample (exposure groups)", sample.groupby(["prog","filt","tier","exp","exptime"]).size().reset_index(name="ndet"))
fcols = ["prog","filt","tier","exp","det","exptime","median_sb","sigma_global_sb","sigma_hp_sb","sigma_blockmed_sb","rho1_row","rho1_col","rho2_row","rho2_col","sigma_diff1_row_sb","sigma_diff1_col_sb","err_med_sb","varpois_sig_sb","implied_excess_sigma_sb","nblocks_kept","persist_ok","badq","status"]
fcols = [c for c in fcols if c in frames.columns]
add_section("frames (selected columns; full rebuild by 02_measure.py)", frames[fcols])
add_section("by program/filter", by_pf)
add_section("tier split (single tier expected)", pd.read_csv(f"{W}/summary_tier_split.csv"))
add_section("per detector (within-exposure normalised; descriptive outlier flag frozen in RULES)", det_table)
add_section("bands summary (row/col bands, ratio to frame sigma_hp)", bands_summ)
add_section("controls pooled", controls)
add_section("scaling correlations over program/filter medians (not applicable: one group)", scaling)
add_section("planted", planted)
add_section("frame anomalies robust-z>5 across detectors", anom if len(anom) else pd.DataFrame({"note": ["none"]}))

tables_txt = "\n".join(parts)
open(f"{DEST}/tables.txt", "w").write(tables_txt)
print("tables bytes", len(tables_txt.encode()))
assert len(tables_txt.encode()) < 450000

outliers = det_table[det_table["descriptive_outlier"]==True]["det"].tolist() if "descriptive_outlier" in det_table.columns else []
anom_txt = (", ".join(outliers)) if outliers else "none under the frozen descriptive rule"
err_ratio = cmap("err_over_sigma_global")
err_verdict = "consistent with a common unit (ratio near unity)" if np.isfinite(err_ratio) and 0.8 <= err_ratio <= 1.25 else "NOT near unity, so the err/var_poisson comparison is reported as unit-inconsistent and no read-noise decomposition is claimed from it"
nsample = len(sample)
nexp = int(sample["exp"].nunique())
filt0 = str(sample["filt"].iloc[0]) if nsample else "?"
exptime0 = float(sample["exptime"].iloc[0]) if nsample else np.nan
exp0 = str(sample["exp"].iloc[0]) if nsample else "?"
date0 = str(sample["date"].iloc[0]) if nsample else "?"
nbadq = int((frames["badq"].fillna("")=="BADQ").sum())
nerr = int((frames["status"]!="OK").sum())

pts = []
for _, r in det_table.iterrows():
    dnum = int(str(r["det"])[3:])
    pts.append(f"      - [{dnum}, {fmt(r['sigma_hp_sb'],6)}, {fmt(r['sigma_hp_norm'],6)}]")
series_block = "\n".join(pts)

shuf_med = cmap("shuffle_rho"); synth_med = cmap("synth_rho")
claim = (
    f"Pixel-scale noise covariance is measured in masked blank regions of the single program 1026 exposure ({exp0}, {filt0}, {fmt(exptime0,6)} s, {date0}; frozen sample of {nsample} detector-exposures in {nexp} exposure, {len(good)} pass frozen quality flags, {nbadq} BADQ, {nerr} errors; rules frozen 2026-12-14 in RULES.md before measurement). "
    f"Median 128-pixel block-detrended robust pixel sigma sigma_hp is {fmt(gmed('sigma_hp_sb'))} nJy/arcsec^2 over the detector-exposures, against a median whole-detector robust sigma of {fmt(gmed('sigma_global_sb'))}; median lag-1 Pearson correlation of block-detrended residuals is {fmt(gmed('rho1_row'),4)} along rows and {fmt(gmed('rho1_col'),4)} along columns, while the shuffled-pixel null median is {fmt(shuf_med,4)} and the synthetic white null median is {fmt(synth_med,4)}. "
    f"Per-detector within-exposure-normalised sigma_hp values, row/column-band medians, and a pipeline err/var_poisson comparison (median err / measured global sigma = {fmt(err_ratio,4)}; {err_verdict}) are tabulated. "
    f"Detectors listed as descriptive outliers under the frozen rule (normalised sigma deviating over 10% and robust z over 3.5 across the 18 detectors): {anom_txt}. Program 1026 has exactly one exposure in this release, so filter/exposure-time scaling, tier or epoch stability and a preceding-exposure persistence mask are not measurable and are stated as scope limits, not filled in. "
    f"This is an instrumental measurement of that single exposure only: the total blank-pixel sigma is not equated with electronic read noise, no amplifier mapping is claimed (none is documented in the on-disk headers), and no astrophysical population claim is made."
)

md = f"""---
id: {SLUG}
name: "Roman commissioning: WFI detector pixel noise in the sole program 1026 exposure"
short_description: "Block-detrended pixel sigma and lag-1 correlation per detector in the single 1026 F146 exposure"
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
    label: "A: per-detector sigma_hp normalised within the exposure (annotated points are descriptive outliers under the frozen rule). B: per-detector lag-1 rho along rows vs columns. C: median pipeline err vs measured global robust sigma (dashed grey is equality)."
  - src: findings/assets/{SLUG}/readnoise_fig2.png
    label: "A: per-detector sigma_hp and global sigma. B: row/column-band sigma_hp ratio to the frame value. C: lag-1 rho_row by spatial band."
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{SLUG}/readnoise_fig1.png
  figure_caption: "A: per-detector within-exposure-normalised block-detrended pixel sigma for the sole 1026 exposure. B: lag-1 correlation along rows vs columns per detector. C: pipeline err median against the measured whole-detector robust sigma. See tables.txt for numbers."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1026
summary_rows:
- label: Sample measured
  value: "{len(good)} detector-exposures used of {nsample} in the frozen sample ({nexp} exposure, {exp0}, program 1026 {filt0})"
  dim: BADQ/ERROR frames excluded by frozen flags only; see tables.txt frames section
- label: Median block-detrended pixel sigma
  value: "{fmt(gmed('sigma_hp_sb'))} nJy/arcsec^2 (whole-detector robust sigma {fmt(gmed('sigma_global_sb'))})"
  dim: median over detector-exposures; 128-px block median subtracted per block
- label: Median lag-1 correlation
  value: "row {fmt(gmed('rho1_row'),4)}, col {fmt(gmed('rho1_col'),4)}; shuffle median {fmt(shuf_med,4)}, synthetic-white median {fmt(synth_med,4)}"
  dim: Pearson on block-detrended neighbouring pairs, same block only
- label: Pipeline err check
  value: "median err / measured global sigma = {fmt(err_ratio,4)}"
  dim: err_med_sb and var_poisson medians over usable pixels; see limitations for the units verdict
- label: Descriptive outlier detectors (frozen rule)
  value: "{anom_txt}"
  dim: normalised sigma deviation over 10% and absolute robust z over 3.5 across the 18 detectors; descriptive only
- label: Scope limits from the single exposure
  value: "1 filter (F146), 1 exposure time ({fmt(exptime0,6)} s), 1 date ({date0}); no scaling, tier or persistence-predecessor test"
  dim: program 1026 has exactly one exposure in this release; see Limitations
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1026; data processed and served by the Roman Science Operations Center at STScI (MAST)."
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
data:
  survey: Roman Space Telescope WFI commissioning data, program 1026
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: "Per-detector block-detrended pixel sigma for the sole 1026 F146 exposure; band and null tables in tables.txt"
  plot:
    mode: points
    x_label: "detector number (wfiNN)"
    y_label: "sigma_hp (nJy/arcsec^2)"
    series:
    - label: "program 1026 F146 single exposure, per detector"
      color: "#257de0"
      points:
{series_block}
reproduce:
  command: "sh code/muse_1026readnoise/run_all.sh"
  files:
    - path: findings/code/{SLUG}/00_audit.py
      label: Schema-only audit of on-disk L2 arrays and headers (no pixel values read)
    - path: findings/code/{SLUG}/01_manifest.py
      label: Frozen sample manifest from the exposure index
    - path: findings/code/{SLUG}/02_measure.py
      label: Range-read L2 cal (data, dq, dq2, err, var_poisson), frozen masking, block-detrended and pair-difference estimators, shuffle and synthetic controls, row/col bands (single gated worker)
    - path: findings/code/{SLUG}/03_planted.py
      label: Planted white and correlated synthetic fields through the identical estimator
    - path: findings/code/{SLUG}/04_summary.py
      label: Per-detector, band and control summaries, descriptive outlier flags, anomalies and figures
    - path: findings/code/{SLUG}/05_make_entry.py
      label: This entry, tables bundle and figure sizing checks
    - path: findings/code/{SLUG}/l3io.py
      label: HTTP range reader for public ASDF products (copied from the shared project code)
    - path: findings/code/{SLUG}/RULES.md
      label: Dated frozen rules written before any noise value was computed, including the single-exposure audit, feasibility scope and estimator justification
    - path: findings/code/{SLUG}/run_all.sh
      label: Command order; the measurement worker runs only through the load-gated launcher
    - path: findings/code/{SLUG}/run_gated.sh
      label: Load-gated launcher for the single measurement worker (launch only below load 40, never at 48 or above)
    - path: findings/code/{SLUG}/tables.txt
      label: Sample, per-frame selected columns, per-program/filter, tier, per-detector, band, control, scaling, planted and anomaly tables
  data_inputs: "Public Roman bucket L2 _cal.asdf (data, dq, dq2, err, var_poisson blocks by HTTP range request; no frame retained on disk) and L4 _cat.parquet per detector-exposure, program 1026 sole exposure {exp0}"
---

# Roman commissioning: WFI detector pixel noise in the sole program 1026 exposure

## What is measured

The noise covariance at pixel scales in blank sky regions, per detector,
in the one program 1026 exposure in this release
({exp0}, {filt0}, {fmt(exptime0,6)} s, {date0}): the 128-pixel
block-detrended robust pixel sigma, neighbouring-pixel
(pair-difference) sigma, and lag-1 (and lag-2, diagnostic) row and column
correlations, tabulated per detector and per row/column band, with a
pipeline err/var_poisson comparison. This is the small-scale covariance
that sets per-pixel photometric error floors. It is distinct from
muse_skybg (PR 921, scalar sky levels and one global pixel scatter per
detector-exposure) and from muse_diffusebg (large-scale fluctuation
power vs block width, where detrending removes large scales rather than
measuring them). No novelty duplicate was found (novelty gate in RULES.md:
PR1084 deep fields 1049/1062/1084 and the wave-27/28 per-program
read-noise agents on 1007/1043/1054/1055/1061/1087/1018 and ecliptic
fields are disjoint programs; other 1026 agents measure PSF widths,
variability, bright flux, cosmics, hot pixels or flat patterns, not this).

## Audit outcome and estimator choice (frozen in RULES.md)

Program 1026 contains exactly one L2 exposure (18 detector cal files,
18 per-detector L4 catalogues, 180 L3 sky cells made from that same
exposure). On-disk L2 cal products retain data, dq, dq2, err and
var_poisson at 4088x4088 per detector-exposure, plus amp33/border-reference
arrays with no documented amplifier mapping to the cal grid (schema audit
in 00_audit.py, no pixel values read). Single-exposure estimators are
therefore primary and sufficient for the per-detector census:
block-median detrending and 1-pixel differencing cancel large-scale sky
structure without any cross-exposure alignment. Cross-exposure
differences are not used (there is no second exposure to difference
against). Row and column bands are spatial bands only; no per-amplifier
statement is made.

## Method in brief (frozen 2026-12-14 in RULES.md)

- Sample: program 1026 only; the frozen PR1084 algorithm (first OK
  imaging exposure per filter/date tier) selects the sole {filt0} exposure
  {exp0}, all 18 detectors ({nsample} detector-exposures). One date, so
  no latest tier, no duplicate exposure.
- Masking: finite, dq=dq2=0, catalogue discs+bboxes, two 5-sigma robust
  clipping passes. The preceding-exposure persistence discs of PR1084 are
  persist_unknown for every frame here (no preceding 1026 exposure
  exists; added-pixel count 0). Trails are not explicitly masked.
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
  through the identical estimator, per-detector band tables, and a
  planted white+correlated field test (03_planted.py) run before the
  measurement worker. The PR1084 detector-label permutation null is not
  applicable with one frame per detector (permuting labels cannot change
  the spread of the 18 values) and is replaced by the frozen descriptive
  outlier rule below; no permutation p-value is quoted.

## Results

Per-program/filter medians (full tables in tables.txt):

{prog_flt_block}

Pooled over the {len(good)} good detector-exposures, the median lag-1
correlation is {fmt(gmed('rho1_row'),4)} (rows) and
{fmt(gmed('rho1_col'),4)} (columns), against a shuffled-pixel median of
{fmt(shuf_med,4)} and a synthetic-white median of {fmt(synth_med,4)}; the
synthetic-white pair-difference ratio recovers the input sigma (see
controls in tables.txt). The planted test passes both frozen criteria
(white: rho near zero and ratio near 1; smoothed: rho > 0.25, ratio < 0.9,
shuffled rho near zero; planted section in tables.txt).

Detectors listed as descriptive outliers under the frozen rule
(within-exposure normalised sigma_hp deviating >10% and absolute robust
z >3.5 across the 18 detectors): {anom_txt}. Frame-level robust-z>5
anomalies across the detectors of the single exposure are listed as
observed values in tables.txt. Descriptive flags only; no hardware cause
is attributed.

The pipeline comparison (median err / measured global sigma =
{fmt(err_ratio,4)}) is {err_verdict}. Implied excess sigmas from
err^2 - var_poisson are tabulated per frame regardless; they are a
pipeline-model comparison, not a direct electronic read-noise measurement
from pixels, and are reported only under the units verdict above.

## Limitations and not checked

- Scope is the single 1026 exposure only. Program 1026 has one exposure,
  one filter ({filt0}) and one exposure time ({fmt(exptime0,6)} s) in this
  release, so filter/exposure-time scaling, earliest/latest tier
  contrast, epoch stability and any cross-exposure difference estimator
  are not measurable here and are not claimed; the scaling table records
  ngroups=1 (not applicable, value nan) rather than a fabricated trend.
- The total blank-pixel sigma contains sky photon noise (and dark) as
  well as any read noise and pipeline-introduced correlation. It is not
  equated with electronic read noise anywhere in this entry.
- No amplifier geometry is documented in the on-disk headers, so row and
  column bands are spatial diagnostics only. The amp33 and border
  reference-pixel arrays are inventoried in the audit but not measured:
  their mapping to the cal grid is not documented in the products used.
- No preceding 1026 exposure exists, so the PR1084 persistence-mask
  discs could not be applied (persist_unknown for all frames). Residual
  persistence from an unlisted earlier exposure on the same detector
  cannot be excluded by this test; such signal would sit in the clipped
  bright tail and in catalogue-masked regions in the first instance.
- The detector-label permutation null is degenerate with one frame per
  detector; per-detector flags are descriptive (frozen rule in RULES.md),
  and no permutation significance is quoted.
- Satellite trails are mitigated only by clipping and coverage cuts.
- err and var_poisson are float16; quantization at the median level is
  small compared with the detector-to-detector spread but is not modelled.
- L3 coadd pixels were not re-measured; implications for coadd noise
  floors are limited to the L2 single-exposure covariance measured here.
- No candidate source, and no astrophysical population, is claimed.

## Reproduction

`sh code/muse_1026readnoise/run_all.sh` rebuilds the manifest, planted test,
gated measurement, summaries, figures and this entry from the public
bucket; raw frames are read by range request and not retained. The
staged tables bundle contains the sample, per-frame selected columns,
and all summary tables; the full frames/bands tables are rebuilt by
02_measure.py.
"""
open(f"{DEST}/{SLUG}.md", "w").write(md)
print("entry bytes", len(md.encode()))
print("ENTRY_DONE")
