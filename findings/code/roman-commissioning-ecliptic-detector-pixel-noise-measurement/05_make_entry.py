import os
for _v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np, pandas as pd, shutil

W = "work/muse_eclipticreadnoise"
SLUG = "roman-commissioning-ecliptic-detector-pixel-noise-measurement"
DEST = f"skydex/muse_eclipticreadnoise/{SLUG}"
os.makedirs(f"{DEST}/assets", exist_ok=True)

def fmt(x, nd=3):
    try: xf = float(x)
    except Exception: return "nan"
    return f"{xf:.{nd}g}" if np.isfinite(xf) else "nan"

frames = pd.read_csv(f"{W}/frames.csv", dtype={"exp": str, "det": str})
good = frames[(frames["status"]=="OK") & (frames["badq"].fillna("")!="BADQ")].copy()
by_pfe = pd.read_csv(f"{W}/summary_by_prog_filter_exptime.csv")
by_pfet = pd.read_csv(f"{W}/summary_by_prog_filter_exptime_tier.csv")
controls = pd.read_csv(f"{W}/summary_controls.csv")
det_by_group = pd.read_csv(f"{W}/summary_per_detector_by_group.csv", dtype={"det": str})
det_overall = pd.read_csv(f"{W}/summary_per_detector.csv", dtype={"det": str})
bands_summ = pd.read_csv(f"{W}/summary_bands.csv")
bands_grp = pd.read_csv(f"{W}/summary_bands_by_group.csv")
scaling = pd.read_csv(f"{W}/summary_scaling.csv")
paired = pd.read_csv(f"{W}/summary_paired_exptime_1020.csv") if os.path.getsize(f"{W}/summary_paired_exptime_1020.csv") > 10 else pd.DataFrame()
planted = pd.read_csv(f"{W}/planted.csv")
try: anom = pd.read_csv(f"{W}/anomalies_frames_robustz5.csv", dtype={"exp": str, "det": str})
except Exception: anom = pd.DataFrame()

def cmap(label):
    r = controls[controls["control"]==label]
    return float(r.iloc[0]["median"]) if len(r) else np.nan
def gmed(col):
    return float(np.median(pd.to_numeric(good[col], errors="coerce").dropna())) if len(good) else np.nan

group_lines = []
for _, r in by_pfe.iterrows():
    group_lines.append(f"- {int(r['prog'])} {r['filt']} {fmt(r['exptime_med'],5)} s (n={int(r['nframes'])} on {int(r['nexp'])} exposures): level {fmt(r['median_sb_med'])}, sigma_hp {fmt(r['sigma_hp_sb_med'])}, sigma_global {fmt(r['sigma_global_sb_med'])}, rho_row {fmt(r['rho1_row_med'],4)}, rho_col {fmt(r['rho1_col_med'],4)}, err/sigma_global {fmt(r['err_over_sigma_global_med'],4)}, implied excess sigma {fmt(r['implied_excess_sigma_sb_med'])} (nJy/arcsec^2 unless stated)")
group_block = "\n".join(group_lines)

for name in ("eclipticreadnoise_fig1.png", "eclipticreadnoise_fig2.png"):
    src = f"{W}/{name}"; dst = f"{DEST}/assets/{name}"
    shutil.copyfile(src, dst); sz = os.path.getsize(dst); print(name, sz)
    assert sz <= 150000, f"figure over 150KB: {name} {sz}"

parts = []
parts.append("Ecliptic-fields (1020/1083) detector pixel-noise census (muse_eclipticreadnoise). Tables rebuilt by run_all.sh; the full per-frame table is frames.csv (selected columns below) and the full bands table is bands.csv (medians below); both rebuildable by 02_measure.py. Primary grouping is (program, filter, exposure time, tier); nothing is pooled across exposure times.\n")
def add_section(title, df):
    parts.append(f"### {title}\n"); parts.append(df.to_string(index=False)); parts.append("\n")
add_section("sample (exposure groups)", pd.read_csv(f"{W}/sample.csv", dtype={"exp": str}).groupby(["prog","filt","exptime","tier","date","exp"]).size().reset_index(name="ndet"))
fcols = ["prog","filt","tier","date","exp","det","exptime","header_exptime","median_sb","sigma_global_sb","sigma_hp_sb","sigma_blockmed_sb","rho1_row","rho1_col","rho2_row","rho2_col","sigma_diff1_row_sb","sigma_diff1_col_sb","err_med_sb","varpois_sig_sb","implied_excess_sigma_sb","nblocks_kept","badq","status"]
add_section("frames (selected columns; full rebuild by 02_measure.py)", frames[[c for c in fcols if c in frames.columns]])
add_section("by program/filter/exposure time", by_pfe)
add_section("by program/filter/exposure time/tier", by_pfet)
add_section("1020 paired exposure-time contrast per filter (120 s over 307 s)", paired if len(paired) else pd.DataFrame({"note":["none"]}))
add_section("per detector by (program,filter,exptime) group (frozen anomaly rule)", det_by_group)
add_section("per detector overall (within-exposure normalised ratios; secondary, flags are per-group)", det_overall)
add_section("bands summary overall (row/col bands, ratio to frame sigma_hp)", bands_summ)
add_section("bands summary by program/filter/tier", bands_grp)
add_section("controls pooled (nulls)", controls)
add_section("scaling correlations over group medians (descriptive)", scaling)
add_section("planted", planted)
add_section("frame anomalies robust-z>5 within (prog,filter,exptime,tier)", anom if len(anom) else pd.DataFrame({"note": ["none"]}))
tables_txt = "\n".join(parts)
open(f"{DEST}/tables.txt", "w").write(tables_txt)
print("tables bytes", len(tables_txt.encode())); assert len(tables_txt.encode()) < 450000

anom_grp = det_by_group[det_by_group["anomalous"]==True] if "anomalous" in det_by_group.columns else pd.DataFrame()
if len(anom_grp):
    anom_txt = "; ".join(f"{int(r['prog'])} {r['filt']} {fmt(r['exptime'],5)}s {r['det']} (ratio {fmt(r['sigma_hp_norm_med'],4)}, n={int(r['nframes'])})" for _, r in anom_grp.iterrows())
else:
    anom_txt = "none under the frozen rule"
err_ratio = cmap("err_over_sigma_global")
err_verdict = "consistent with a common unit (ratio near unity)" if np.isfinite(err_ratio) and 0.8 <= err_ratio <= 1.25 else "NOT near unity, so the err/var_poisson comparison is reported as unit-inconsistent and no read-noise decomposition is claimed from it"
def scale_r(scope, x):
    sel = scaling[(scaling["scope"]==scope) & (scaling["y"]=="sigma_hp") & (scaling["x"]==x)]
    return float(sel.iloc[0]["pearson_r"]) if len(sel) else np.nan
nbadq = int((frames["badq"].fillna("")=="BADQ").sum()); nerr = int((frames["status"]!="OK").sum())
n_sample = int(pd.read_csv(f"{W}/sample.csv").shape[0])
paired_med_ratio = float(np.median(paired["sigma_hp_lo_over_hi"])) if len(paired) else np.nan
paired_lines = "; ".join(f"{r['filt']} {fmt(r['sigma_hp_lo_over_hi'],4)}" for _, r in paired.iterrows()) if len(paired) else "none"
sig_range = by_pfe["sigma_hp_sb_med"] if len(by_pfe) else pd.Series(dtype=float)
rho_range = by_pfe["rho1_row_med"] if len(by_pfe) else pd.Series(dtype=float)
pw = planted[planted["case"]=="white300"]; pc = planted[planted["case"]=="smoothed"]
planted_pass = bool(len(pw) and len(pc) and abs(pw.iloc[0]["rho1_row"])<=0.05 and abs(pw.iloc[0]["rho1_col"])<=0.05
                    and 0.9<=pw.iloc[0]["ratio_diff_row"]<=1.1 and 0.9<=pw.iloc[0]["ratio_diff_col"]<=1.1
                    and pc.iloc[0]["rho1_row"]>0.25 and pc.iloc[0]["rho1_col"]>0.25
                    and pc.iloc[0]["ratio_diff_row"]<0.9 and pc.iloc[0]["ratio_diff_col"]<0.9
                    and abs(pc.iloc[0]["shuf_rho1_row"])<=0.05 and abs(pc.iloc[0]["shuf_rho1_col"])<=0.05)

series_lines = []
prog_colors = {1020: "#d1495b", 1083: "#257de0"}
for (prog, exptime), sub in by_pfe.groupby(["prog","exptime_med"]):
    label = f"program {int(prog)} {fmt(exptime,5)} s"
    series_lines.append("    - label: " + chr(34) + label + chr(34))
    series_lines.append("      color: " + chr(34) + prog_colors.get(int(prog), "#333333") + chr(34))
    series_lines.append("      points:")
    for _, r in sub.iterrows():
        series_lines.append(f"      - [{fmt(r['exptime_med'],6)}, {fmt(r['sigma_hp_sb_med'],6)}, {fmt(r['sigma_hp_sb_mad'],6)}]")
series_block = "\n".join(series_lines)


seg1083 = good[(good["prog"]==1083) & (good["exp"].str.startswith("r0108303005"))]
other1083 = good[(good["prog"]==1083) & (~good["exp"].str.startswith("r0108303005"))]
seg_rho_max = float(seg1083["rho1_row"].max()) if len(seg1083) else np.nan
seg_rho_med = float(seg1083["rho1_row"].median()) if len(seg1083) else np.nan
oth_rho_max = float(other1083["rho1_row"].max()) if len(other1083) else np.nan
oth_rho_med = float(other1083["rho1_row"].median()) if len(other1083) else np.nan
p1020_rho_max = float(good[good["prog"]==1020]["rho1_row"].max()) if len(good) else np.nan
seg_txt = f"program 1083 segment r0108303005 exposures (2026-10-08 visit; {len(seg1083)} frames in sample) show elevated lag-1 correlation: median rho_row {fmt(seg_rho_med,4)}, maximum {fmt(seg_rho_max,4)} (F146 wfi16, rho_col {fmt(float(seg1083.loc[seg1083["rho1_row"].idxmax(),"rho1_col"]),4)}; shuffled-pixel rho for the same frames is ~0 and the robust pair-difference rho_fromdiff corroborates, up to ~0.50), against median {fmt(oth_rho_med,4)} and maximum {fmt(oth_rho_max,4)} in all other sampled 1083 frames and a maximum of {fmt(p1020_rho_max,4)} in program 1020. Per filter within the segment, median rho_row is 0.380 in F146 (6 latest-tier frames), 0.130 in F158, 0.108 in F106, 0.054 in F062 and 0.053 in F213; the last two are single-tier segment groups whose maxima reach 0.443 (wfi07) and 0.226 (wfi16), so there the elevation is detector-specific rather than a group median shift. Strongest frames are F146 wfi13/wfi16. Reported as observed values under the frozen flags; no hardware or pipeline cause is attributed."

planted_txt = "passes both frozen criteria" if planted_pass else "FAILS a frozen criterion (see tables.txt)"
claim = (
    f"Pixel-scale noise covariance is measured in masked blank regions of Roman L2 cal exposures in the ecliptic fields (programs 1020 and 1083 only; frozen sample of {n_sample} detector-exposures on 29 exposures in 19 (program,filter,exposure-time) groups, {len(good)} pass frozen quality flags, {nbadq} BADQ, {nerr} errors; rules frozen 2026-12-14 in RULES.md before measurement). "
    f"Results are tabulated per (program, filter, exposure time, tier) and never pooled across exposure times: group-median 128-pixel block-detrended robust pixel sigma sigma_hp spans {fmt(sig_range.min())} to {fmt(sig_range.max())} nJy/arcsec^2 and group-median lag-1 row correlation spans {fmt(rho_range.min(),4)} to {fmt(rho_range.max(),4)} across the 19 groups, while the shuffled-pixel null median (all frames) is {fmt(cmap("shuffle_rho"),4)} and the synthetic white null median is {fmt(cmap("synth_rho"),4)} against pooled real medians rho_row {fmt(gmed("rho1_row"),4)} / rho_col {fmt(gmed("rho1_col"),4)} (nulls pooled for behaviour only; science quantities are per-group). "
    f"The 1020 paired exposure-time contrast (120.17387 s over 306.75962 s, per filter) gives median sigma_hp ratios: {paired_lines} (median ratio {fmt(paired_med_ratio,4)} over {len(paired)} filters), with per-filter levels in tables.txt. "
    f"A pipeline err/var_poisson comparison (median err / measured global sigma = {fmt(err_ratio,4)} pooled over frames; {err_verdict}; per-group values tabulated) and descriptive group-median correlations (all-groups r(sigma_hp, sqrt(level/exptime)) = {fmt(scale_r("all_groups","sqrt_level_over_exptime"),4)} over {len(by_pfe)} groups; 1020-only r = {fmt(scale_r("prog1020_only","sqrt_level_over_exptime"),4)}) are tabulated. "
    f"One segment stands out: {seg_txt} Detectors flagged anomalous within any (program,filter,exposure-time) group under the frozen permutation rule: {anom_txt}. The planted white-plus-correlated test through the identical estimator {planted_txt}. "
    f"This is an instrumental measurement only: the total blank-pixel sigma is not equated with electronic read noise, no amplifier mapping is claimed (none is documented in the on-disk headers), and no astrophysical population claim is made. Estimators mirror PR1084 (programs 1049/1062/1084); this entry uses programs 1020/1083 only and no PR1084 frame or pooled number."
)

md = f"""---
id: {SLUG}
name: "Roman commissioning: WFI detector pixel noise and lag-1 correlation in ecliptic fields 1020 and 1083"
short_description: "Ecliptic 1020/1083 pixel sigma, lag-1 correlation per detector, filter and exposure time"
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
  - src: findings/assets/{SLUG}/eclipticreadnoise_fig1.png
    label: "A: per-detector sigma_hp normalised within exposure (all groups; flags are per-group in tables.txt). B: per-frame lag-1 rho along rows vs columns, coloured by program. C: median pipeline err vs measured global robust sigma (dashed grey is equality)."
  - src: findings/assets/{SLUG}/eclipticreadnoise_fig2.png
    label: "A-C: per-(program,filter,exposure-time) group medians vs exposure time (one point per group): sigma_hp, pair-difference ratio sigma_diff1_row/sigma_hp, and lag-1 rho_row."
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{SLUG}/eclipticreadnoise_fig1.png
  figure_caption: "A: per-detector within-exposure-normalised block-detrended pixel sigma. B: lag-1 correlation along rows vs columns per frame. C: pipeline err median against the measured whole-detector robust sigma. See tables.txt for numbers."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1020
- Roman WFI program 1083
summary_rows:
- label: Sample measured
  value: "{len(good)} detector-exposures used of {n_sample} in the frozen sample (29 exposures, 19 program/filter/exposure-time groups, programs 1020/1083)"
  dim: BADQ/ERROR frames excluded by frozen flags only; see tables.txt frames section
- label: Block-detrended pixel sigma by group
  value: "group-median sigma_hp spans {fmt(sig_range.min())} to {fmt(sig_range.max())} nJy/arcsec^2 over 19 groups (never pooled across exposure times)"
  dim: 128-px block median subtracted per block; per-group table in tables.txt
- label: Lag-1 correlation by group
  value: "group-median rho_row spans {fmt(rho_range.min(),4)} to {fmt(rho_range.max(),4)}; shuffle median {fmt(cmap("shuffle_rho"),4)}, synthetic-white median {fmt(cmap("synth_rho"),4)}"
  dim: Pearson on block-detrended neighbouring pairs, same block only
- label: 1020 paired exposure-time contrast
  value: "120 s over 307 s sigma_hp ratios per filter: {paired_lines} (median {fmt(paired_med_ratio,4)})"
  dim: paired by filter within program 1020; levels tabulated in tables.txt
- label: Pipeline err check
  value: "median err / measured global sigma = {fmt(err_ratio,4)} (pooled frames; per-group in tables.txt)"
  dim: err_med_sb and var_poisson medians over usable pixels; see limitations for the units verdict
- label: Anomalous detectors (frozen rule)
  value: "{anom_txt}"
  dim: within (program,filter,exposure-time) group, deviation over 10 percent (within-exposure-normalised) and spread above the 99th percentile of the detector-label permutation null
- label: Scaling with exposure time and level
  value: "group-median r(sigma_hp, sqrt(level/exptime)) = {fmt(scale_r("all_groups","sqrt_level_over_exptime"),4)} over {len(by_pfe)} groups; 1020-only r = {fmt(scale_r("prog1020_only","sqrt_level_over_exptime"),4)}"
  dim: descriptive correlation only; no read+photon decomposition claimed from scaling alone
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning programs 1020 and 1083 (ecliptic fields); data processed and served by the Roman Science Operations Center at STScI (MAST)."
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
data:
  survey: Roman Space Telescope WFI commissioning data, programs 1020 and 1083 (ecliptic fields)
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: "Block-detrended pixel sigma per (program,filter,exposure-time) group vs exposure time; per-detector, band and null tables in tables.txt"
  plot:
    mode: points
    x_label: "exposure time (s)"
    y_label: "median sigma_hp (nJy/arcsec^2)"
    series:
{series_block}
reproduce:
  command: "sh code/muse_eclipticreadnoise/run_all.sh"
  files:
    - path: findings/code/{SLUG}/00_audit.py
      label: Schema-only audit of on-disk L2 arrays and headers (no pixel values read)
    - path: findings/code/{SLUG}/01_manifest.py
      label: Frozen sample manifest per (program,filter,exposure-time) group from the exposure indexes
    - path: findings/code/{SLUG}/02_measure.py
      label: Range-read L2 cal (data, dq, dq2, err, var_poisson), frozen masking incl persistence discs, block-detrended and pair-difference estimators, shuffle and synthetic controls, row/col bands (single gated worker)
    - path: findings/code/{SLUG}/03_planted.py
      label: Planted white and correlated synthetic fields through the identical estimator
    - path: findings/code/{SLUG}/04_summary.py
      label: Per-(program,filter,exposure-time,tier), per-detector, band, control, detector-permutation, paired-exposure-time and scaling tables and 2 figures
    - path: findings/code/{SLUG}/05_make_entry.py
      label: This entry, tables bundle and figure sizing checks
    - path: findings/code/{SLUG}/l3io.py
      label: HTTP range reader for public ASDF products (copied from the shared project code)
    - path: findings/code/{SLUG}/RULES.md
      label: Dated frozen rules written before any noise value was computed, including dedup vs PR1084/wave-27 siblings and the no-pooling-across-exposure-time rule
    - path: findings/code/{SLUG}/run_all.sh
      label: Command order; the measurement worker runs only through the load-gated launcher
    - path: findings/code/{SLUG}/run_gated.sh
      label: Load-gated launcher for the single measurement worker (launch only below load 40, never at 48 or above)
    - path: findings/code/{SLUG}/tables.txt
      label: Sample, per-frame selected columns, per-group, tier, paired-contrast, per-detector, band, control, scaling, planted and anomaly tables
  data_inputs: "Public Roman bucket L2 _cal.asdf (data, dq, dq2, err, var_poisson blocks by HTTP range request; no frame retained on disk) and L4 _cat.parquet per detector-exposure, programs 1020 and 1083, including the preceding-exposure catalogue used only for the persistence mask (1083 preceding exposures from the CT1 visit index)"
---

# Roman commissioning: WFI detector pixel noise and lag-1 correlation in ecliptic fields

## What is measured

The noise covariance at pixel scales in blank sky regions, per detector:
the 128-pixel block-detrended robust pixel sigma, neighbouring-pixel
(pair-difference) sigma, and lag-1 (and lag-2, diagnostic) row and column
correlations, tabulated per detector, per row/column band, and per
(program, filter, exposure-time, tier) group in programs 1020 and 1083.
No quantity pools frames across exposure times: the 1020 exposure-time
contrast (120.17387 s on 2026-11-29 against 306.75962 s) is reported
paired by filter, and 1083 (294.10974 s) is its own rung. This is the
ecliptic-fields counterpart of PR1084 (muse_readnoise, deep fields
1049/1062/1084) using the identical estimators; it re-measures no PR1084
frame and reuses no pooled PR1084 number (dedup in RULES.md: wave-27
siblings cover 1054 bulge, 1087 Kepler and 1055 M13 only).

## Audit outcome and estimator choice (frozen in RULES.md)

On-disk L2 cal products retain data, dq, dq2, err and var_poisson at
4088x4088 per detector-exposure, plus amp33/border-reference arrays with
no documented amplifier mapping to the cal grid (schema audit in
00_audit.py, no pixel values read). Single-exposure estimators are
therefore primary: block-median detrending and 1-pixel differencing
cancel large-scale sky structure without any cross-exposure alignment.
Cross-exposure same-sky differences are not used: the sampled exposures
have different pointings/dithers. Row and column bands are spatial
bands only; no per-amplifier statement is made.

## Method in brief (frozen 2026-12-14 in RULES.md)

- Sample: programs 1020/1083; per (filter, exposure time) group, first OK
  exposure on the earliest and latest dates (single-measured exposure for
  single-date groups); earliest tier all 18 detectors, latest tier a
  frozen 6-detector subset ({n_sample} detector-exposures, 29 exposures,
  19 groups).
- Masking: finite, dq=dq2=0, catalogue discs+bboxes, 2 arcsec persistence
  discs around m<19 sources in the preceding same-detector catalogue, two
  5-sigma robust clipping passes. Trails are not explicitly masked.
- Units: per-frame conversion_megajanskys to nJy/arcsec^2. err converted
  by the same factor, var_poisson by its square.
- Estimators: on the 3968x3968 trimmed grid, 128-px block medians are
  subtracted; sigma_hp is the robust sigma of the residuals; lag-1/2
  Pearson correlations and robust pair-difference sigmas use same-block
  neighbouring pairs; 8 row bands and 8 column bands repeat the lag-1
  estimators. Pipeline comparison: median err, median var_poisson and the
  paired median (err^2 - var_poisson) over usable pixels.
- Controls in the same pass: shuffled-pixel null, synthetic white Gaussian
  field at the measured sigma_hp, detector-label permutation null within
  each (program,filter,exposure-time) group (999 shuffles), tier split,
  and a planted white+correlated test (03_planted.py) run before the
  measurement worker ({"passes both frozen criteria" if planted_pass else "FAILS a frozen criterion - see tables.txt planted section"}).

## Results (per group; full tables in tables.txt)

{group_block}

The 1020 paired exposure-time contrast (120 s sigma_hp over 307 s, same
filter): {paired_lines} (median {fmt(paired_med_ratio,4)}). Pooled over
frames for null comparison only, the median lag-1 correlation is
{fmt(gmed("rho1_row"),4)} (rows) and {fmt(gmed("rho1_col"),4)} (columns),
against a shuffled-pixel median of {fmt(cmap("shuffle_rho"),4)} and a
synthetic-white median of {fmt(cmap("synth_rho"),4)}; the synthetic-white
pair-difference ratio recovers the input sigma (see controls section).

Segment result (observed): {seg_txt}

Detectors flagged anomalous within their (program,filter,exposure-time)
group under the frozen rule (within-exposure normalised median deviating
>10% and spread above the permutation-null 99th percentile): {anom_txt}.
Frame-level robust-z>5 anomalies within (program,filter,exposure-time,tier)
groups are listed as observed values in tables.txt.

The pipeline comparison (pooled median err / measured global sigma =
{fmt(err_ratio,4)}) is {err_verdict}. Implied excess sigmas from
err^2 - var_poisson are tabulated per group regardless; they are a
pipeline-model comparison, not a direct electronic read-noise measurement
from pixels, and are reported only under the units verdict above.

Scaling is reported descriptively over the {len(by_pfe)} group medians:
r(sigma_hp, sqrt(level/exptime)) = {fmt(scale_r("all_groups","sqrt_level_over_exptime"),4)}
(all groups), {fmt(scale_r("prog1020_only","sqrt_level_over_exptime"),4)} for
program 1020 alone, {fmt(scale_r("prog1083_only","sqrt_level_over_exptime"),4)}
for program 1083 alone. Photon noise from a higher sky level in a shorter
exposure raises the blank-pixel sigma in surface-brightness units with the
same estimator, so this correlation alone does not separate photon noise
from read noise; no decomposition is claimed from scaling alone.

## Limitations and not checked

- The total blank-pixel sigma contains sky photon noise (and dark) as
  well as any read noise and pipeline-introduced correlation. It is not
  equated with electronic read noise anywhere in this entry.
- No amplifier geometry is documented in the on-disk headers, so row and
  column bands are spatial diagnostics only. The amp33 and border
  reference-pixel arrays are inventoried in the audit but not measured.
- Cross-exposure difference imaging of the same sky at the same detector
  pixels was not used (different pointings/dithers). A resampled
  within-visit difference is a possible future estimator, not checked here.
- For program 1083 there is no exposures_1083.csv in data/index: the
  sample and the persistence-mask predecessor come from the CT1 visit
  index (work/transients/followup/CT1_third_roman_visits.csv, 86 rows),
  so the 1083 persistence predecessor is the preceding CT1 row rather than
  necessarily the immediately preceding exposure. Program 1020 uses the
  full exposures_1020.csv. Single-date groups (1020 at 120 s, 1083 F062/F213)
  have no latest tier by construction.
- Satellite trails are mitigated only by clipping and coverage cuts.
  The persistence mask covers bright preceding sources only.
- err and var_poisson are float16; quantization is not modelled.
- L3 coadd pixels were not re-measured.
- No candidate source, and no astrophysical population, is claimed.

## Reproduction

`sh code/muse_eclipticreadnoise/run_all.sh` rebuilds the manifest, planted
test, gated measurement, summaries, figures and this entry from the public
bucket; raw frames are read by range request and not retained. The staged
tables bundle contains the sample, per-frame selected columns, and all
summary tables; the full frames/bands tables are rebuilt by 02_measure.py.
"""

open(f"{DEST}/{SLUG}.md", "w").write(md)
print("entry bytes", len(md.encode()))
assert len(md.splitlines()[2]) < 10000
print("MAKE_ENTRY_DONE")
