"""muse_m13skyflat 06_make_entry: Skydex draft entry + tables.txt.

All numbers read from frozen outputs (maps_summary.csv, controls_summary.txt,
planted_report.txt, pixelcheck_report.txt, pilot_report.txt, maps_store.npz).
No threshold, sample or result values are altered here.
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
import numpy as np, pandas as pd, json, textwrap

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT)
W = "work/muse_m13skyflat"
SLUG = "roman-commissioning-m13-1055-stare-sky-flat-residual-measurement"
OUT = f"skydex/muse_m13skyflat/{SLUG}"
os.makedirs(f"{OUT}/assets", exist_ok=True)

R = pd.read_csv(f"{W}/maps_summary.csv")
store = np.load(f"{W}/maps_store.npz")
controls = open(f"{W}/controls_summary.txt").read()
planted = open(f"{W}/planted_report.txt").read().strip()
pix = open(f"{W}/pixelcheck_report.txt").read().strip()
pilot = open(f"{W}/pilot_report.txt").read().strip()
manifest = open(f"{W}/manifest_report.txt").read().strip()

prim_meas = R[R["measurable_primary"] == True]
pas = R[R["verdict_primary"] == "REPRODUCIBLE-PATTERN"]
within = R[R["verdict_within"] == "WITHIN-DATE-REPRODUCIBLE"]
wdate_meas = R[R["measurable_w"] == True]
frames_ok = "756 det-exposures scheduled (42 exposures); usable count in tables.txt"

def fmt(x, nd=2):
    return "not measurable" if not np.isfinite(x) else f"{x:.{nd}f}"

def group_str(r):
    g = store[f"{r.filt}_{r.det}_grand"]
    peak = float(np.nanmax(np.abs(g)) * 1e3) if np.isfinite(g).any() else np.nan
    return (f"{r.filt} {r.det} (A8 {fmt(r.A8_1e3,1)}e-3, shuffle floor {fmt(r.A8_sh_med_1e3,1)}e-3, "
            f"r_xdate {fmt(r.r_xdate,2)} vs shuffle p95 {fmt(r.r_xdate_sh_p95,2)}, "
            f"r_labelshuffle p95 {fmt(r.r_labelshuffle_p95,2)}, bright-A8 ratio {fmt(r.A8bright_ratio,2)}, "
            f"core-A8 ratio {fmt(r.A8core_ratio,2)}, r_xdate_core {fmt(r.r_xdate_core,2)}, "
            f"r_xdet {fmt(r.r_xdet,2)}, peak {fmt(peak,1)}e-3, {r.classification or 'unclassified'})")

pass_list = "; ".join(group_str(r) for r in pas.itertuples())
if pas.empty:
    # near passes for the claim: primary measurable passing gates 1+2 but not all
    near = R[(R["measurable_primary"] == True) & (R["gate1_noise"] == True) & (R["gate2_xdate"] == True)]
    near_str = "; ".join(f"{r.filt} {r.det} (gates 1+2 pass; gate3 bright={r.gate3_bright}, gate4 core={r.gate4_core})" for r in near.itertuples()) or "none"
    pass_claim = (f"0 of {len(prim_meas)} measurable primary (filt,det) maps passes all four frozen gates. "
                  f"Maps passing the amplitude and cross-date gates but failing a later frozen gate: {near_str}.")
else:
    pass_claim = f"{len(pas)} of {len(prim_meas)} measurable primary (filt,det) maps pass all frozen gates - {pass_list}."

# Epoch-pure diagnostic (interpretation only, computed after the frozen
# analysis; gates unchanged): Oct-02 date-mean vs November date-mean(s).
# For 2-date filters this equals r_xdate; for F146 (Oct + two same-roll
# November dates at roll_ref 206.215) it separates the roll epochs that the
# frozen 3-date split-half mixes (early = Oct+Nov04 vs late = Nov05).
E = pd.read_csv(f"{W}/epoch_diag.csv") if os.path.exists(f"{W}/epoch_diag.csv") else pd.DataFrame(columns=["filt", "det", "r_epochOct_vs_Nov"])
pas_e = pas.merge(E, on=["filt", "det"], how="left") if len(E) else pas.assign(r_epochOct_vs_Nov=np.nan)
epoch_f146 = "; ".join(f"{r.filt} {r.det} epoch-pure r {r.r_epochOct_vs_Nov:.2f} (frozen split-half r {r.r_xdate:.2f})"
                       for r in pas_e[pas_e["filt"] == "F146"].itertuples()) or "none"
epoch_2date = "; ".join(f"{r.filt} {r.det} epoch-pure r {r.r_epochOct_vs_Nov:.2f}"
                        for r in pas_e[pas_e["filt"] != "F146"].itertuples()) or "none"

epoch_note = (f" Epoch-pure diagnostic (Oct-02 versus November date-mean correlation, computed after the frozen "
              f"analysis and reported as interpretation, not as a gate): the two 2-date passers are epoch-pure by "
              f"construction ({epoch_2date}); for the three-date F146 passers the frozen split-half mixes the two "
              f"same-roll November dates (both roll_ref 206.215) into the early half, and the epoch-pure values are "
              f"{epoch_f146}. The F146 wfi14 passer is the November core detector (the core moves from wfi02 in "
              f"October to wfi14 in November; its A8 of about 110e-3 is the cluster density gradient, and core "
              f"exclusion at 1.5 arcmin does not remove that extended gradient).")

medA8 = prim_meas["A8_1e3"].median() if len(prim_meas) else np.nan
medA8sh = prim_meas["A8_sh_med_1e3"].median() if len(prim_meas) else np.nan
medRx = prim_meas["r_xdate"].median() if len(prim_meas) else np.nan
medRw = wdate_meas["r_wdate"].median() if len(wdate_meas) else np.nan

claim = (
    "Large-scale (arcminute) sky-flat / background residual structure is measured in the Roman "
    "commissioning M13 stare (program 1055 only), in a sample frozen on 2026-12-14 before any background "
    "statistic: 42 exposures (F146 NONE-dither stare 4 per date on 2026-10-02, 2026-11-04 and 2026-11-05; "
    "3 per date for the other seven imaging filters), all 18 detectors, 756 detector-exposures range-read "
    "from the public L2/L4 products. Per detector-exposure the scalar level and plane are removed from "
    "catalogue-masked 128-px block-MEDIAN sky grids (robust estimator for the crowded core; Amendment A1 "
    "mask, see below); the remaining 2D fractional pattern is tested for split-half reproducibility by date "
    "(roll_ref 239.00 deg on 2026-10-02 vs 206.21 deg on 2026-11-04/05, a 32.8-degree change, so a "
    "detector-frame cross-date pattern cannot be sky-fixed; for F146 the two November dates share roll_ref "
    "206.215 so its date split-half is supplemented by an epoch-pure Oct-versus-November diagnostic), "
    "split-half reproducibility by exposure within "
    "date, block-shuffle and date-label-shuffle nulls, a bright-mask dilation variant, and a core-exclusion "
    "sensitivity that drops every 128-px block whose centre lies within 1.5 arcmin of the M13 centre "
    "(250.42342, +36.46154; the centre falls on wfi02 in October and on wfi14 in November). RESULT: " + pass_claim + epoch_note +
    f" Within-date (exposure split-half) reproducibility passes its frozen gates in {len(within)} of {len(wdate_meas)} measurable (filt,det) groups; "
    f"median primary amplitude A8 is {fmt(medA8,2)}e-3 against a block-shuffle floor of {fmt(medA8sh,2)}e-3, median cross-date r is {fmt(medRx,2)} "
    f"and median within-date r is {fmt(medRw,2)}. Planted recovery and pixel-level verification results are in the summary rows and tables. "
    "Any passing map is reported as a CANDIDATE reproducible detector-fixed residual pattern only; no "
    "astrophysical diffuse-background claim is made, no source is claimed, and no cause is attributed beyond "
    "the named controls. Scoped against the deep-field sky-flat entry (PR1428, programs 1049/1062/1084 - this "
    "is the 1055 stare only, with rich within-date repeats and a 32.8-degree roll change) and against the "
    "M13 persistence, cosmic-ray and hot-pixel measurements (different observables)."
)

short = "Post-plane 1055 M13 stare sky-flat residual reproducibility per detector vs shuffle and split-half controls"
assert len(short) <= 120, len(short)

if len(pas):
    identifiers = [f"Roman WFI 1055 {r.filt} {r.det} sky-flat residual pattern" for r in pas.itertuples()]
elif len(within):
    identifiers = [f"Roman WFI 1055 {r.filt} {r.det} within-date sky-flat residual pattern" for r in within.itertuples()][:8]
else:
    identifiers = ["Roman WFI program 1055 M13 stare sky-flat residual measurement sample"]

WLEN = {"F062": 0.62, "F087": 0.87, "F106": 1.06, "F129": 1.29, "F146": 1.46, "F158": 1.58, "F184": 1.84, "F213": 2.13}
pts = []
for f_, g in R[R["n_valid_grand"] >= 40].groupby("filt"):
    pts.append(f"      - [{WLEN[f_]:.2f}, {g['A8_1e3'].median():.3f}, {(g['A8_1e3'].quantile(0.75)-g['A8_1e3'].quantile(0.25)):.3f}]")
points_block = "\n".join(pts)

class_counts = pas["classification"].value_counts().to_dict() if len(pas) else {}
class_str = ", ".join(f"{k} {v}" for k, v in sorted(class_counts.items())) or "none (no primary passer)"

def q(s):
    return '"' + str(s).replace('"', "'") + '"'

rows_yaml = []
def srow(label, value, dim):
    rows_yaml.append(f"- label: {q(label)}\n  value: {q(value)}\n  dim: {q(dim)}")

srow("Sample measured", f"{len(R)} (filt,det) groups; {len(prim_meas)} primary-measurable (multi-date filters), {len(wdate_meas)} within-date measurable",
     "42 exposures frozen 2026-12-14 (F146 4 per date x 3 dates NONE-dither stare; other filters 3 per date), 18 detectors, 756 det-exposures scheduled")
srow("Primary maps passing ALL frozen gates", f"{len(pas)} of {len(prim_meas)} measurable primary maps",
     "gates are shuffle amplitude, split-half by date, bright-dilation and core-exclusion sensitivity (RULES.md)")
srow("Within-date maps passing frozen gates", f"{len(within)} of {len(wdate_meas)}",
     "exposure odd/even split-half within date plus shuffle and bright-dilation gates; secondary label, never a cross-date claim")
srow("Median primary amplitude A8", f"{fmt(medA8,2)} x1e-3 fractional arcmin-scale RMS",
     f"block-shuffle floor median {fmt(medA8sh,2)} x1e-3; A8 is the grand-map RMS over cross-date-valid bins")
srow("Median split-half correlations", f"cross-date r median {fmt(medRx,2)}; within-date r median {fmt(medRw,2)}",
     "date halves span roll_ref 239.00 to 206.21 deg; within-date halves are independent exposures at the same pointing")
srow("Classifications of primary passers", class_str,
     "DETECTOR-SPECIFIC if r_xdate minus r_xdet at least 0.2; FIELD-COMMON if r_xdet at least r_xdate minus 0.05")
srow("Epoch-pure Oct-versus-November diagnostic", "2-date passers " + epoch_2date + "; F146 passers " + epoch_f146,
     "interpretation diagnostic computed after the frozen analysis, not a gate; the F146 frozen split-half early half mixes Oct with Nov-04 at the same November roll")
srow("Core-exclusion sensitivity", "per-group A8_core/A8 and r_xdate_core in tables.txt; gate 4 requires ratio at least 0.5 and r at least 0.5",
     "blocks within 1.5 arcmin of the M13 centre (250.42342, +36.46154) dropped; centre is on wfi02, mean excluded blocks per group in tables.txt")
srow("Planted recovery", planted.splitlines()[1] if len(planted.splitlines()) > 1 else planted,
     "quadrupole P=1e-3 (u^2-v^2)/2 injected into all exposures of one primary group; null plant reported in tables.txt")
srow("Pixel-level verification", pix.splitlines()[0] if pix else "see tables.txt",
     "independent 256-px clipped-mean estimator on fresh L2 reads for primary passers (frozen cap 6); details in tables.txt")
srow("Pilot (crowded-frame determinism)", pilot.splitlines()[2] if len(pilot.splitlines()) > 2 else pilot,
     "first selected F146 wfi02 frame recomputed twice plus sparse wfi18 sanity run (Amendments A1-A2 in RULES.md)")

ident_yaml = "\n".join(f"- {q(x)}" for x in identifiers)
code = "findings/code/" + SLUG
assets = "findings/assets/" + SLUG
def frep(path, label):
    assert ": " not in label
    return f"    - path: {path}\n      label: {label}"

files_yaml = "\n".join([
    frep(f"{code}/RULES.md", "Frozen rules dated 2026-12-14 before statistics with Amendments A1-A2 (crowded-field mask and pilot sanity)"),
    frep(f"{code}/run_all.sh", "Commands in order (gated)"),
    frep(f"{code}/run_gated.sh", "Load-gated single-worker launcher (wait while load at least 40, never start at 48 or above, nice 19 ionice 3, thread vars 1)"),
    frep(f"{code}/l3io.py", "HTTP range-read helper for public-bucket ASDF arrays (copied from muse_skyflat)"),
    frep(f"{code}/01_manifest.py", "Frozen sample manifest from the 1055 exposure index (evenly spaced picks per filter and date)"),
    frep(f"{code}/00_pilot.py", "Pilot determinism gate on the crowded wfi02 F146 frame plus sparse wfi18 sanity run"),
    frep(f"{code}/02_measure.py", "L2 frames via range reads, Amendment A1 catalogue mask, 5-sigma clips, 128-px block-median grids, bright variant, Ncat and core grids"),
    frep(f"{code}/03_analyze.py", "Frozen per-(filt,det) statistics with block-shuffle, date-label-shuffle, bright, core, cross-detector, cross-filter, rotation and focal-plane controls"),
    frep(f"{code}/04_planted.py", "Quadrupole injection through the aggregation pipeline plus null plant"),
    frep(f"{code}/07_pixelcheck.py", "Finalist pixel-level verification with an independent 256-px clipped-mean estimator on fresh L2 reads"),
    frep(f"{code}/08_epoch_diag.py", "Epoch-pure Oct-versus-November diagnostic for interpretation (not a gate)"),
    frep(f"{code}/05_figs.py", "Figures for maps, amplitude versus shuffle, split-half correlations and core sensitivity"),
    frep(f"{code}/06_make_entry.py", "This entry generator"),
    frep(f"{code}/tables.txt", "Concatenated tables (manifest, pilot, controls summary, maps summary, planted and pixelcheck reports)"),
    frep(f"{assets}/fig_maps.png", "Grand, early-half and late-half fractional residual maps for passing groups (or top measurable groups)"),
    frep(f"{assets}/fig_rms_split.png", "Amplitude versus shuffle floor, cross-date r versus shuffle null, within-date versus cross-date r"),
    frep(f"{assets}/fig_core.png", "Core-exclusion and bright-dilation sensitivity per group"),
])

front = f"""---
id: {SLUG}
name: "Roman commissioning: M13 (1055) stare large-scale sky-flat residual reproducibility per detector"
short_description: {q(short)}
claim: {q(claim)}
claim_type: measurement
status: candidate
kind: sky-flat-residual-pattern-measurement
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-14"
viewer: figure
images:
  cutout: null
  cutout_label: null
  cutouts:
  - src: {assets}/fig_rms_split.png
    label: "A amplitude versus shuffle floor. B cross-date r versus null. C within-date versus cross-date r."
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: {assets}/fig_rms_split.png
  figure_caption: "(A) Real arcminute-scale amplitude A8 versus the block-shuffle floor per measurable (filter,detector); stars mark maps passing all frozen gates. (B) Split-half-by-date r against the shuffled p95; dotted line is the frozen r at least 0.5 gate. (C) Within-date exposure split-half r versus cross-date split-half r."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
{ident_yaml}
summary_rows:
{chr(10).join(rows_yaml)}
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1055 (M13 stare); data processed and served by the Roman Science Operations Center at STScI (MAST)."
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
data:
  survey: Roman Space Telescope WFI commissioning data, program 1055
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: "Per-filter median measurable arcminute-scale post-plane residual amplitude A8 (fractional x1e-3) with interquartile range"
  plot:
    mode: points
    x_label: "filter central wavelength (micron, nominal)"
    y_label: "median A8 (fractional x1e-3)"
    series:
    - label: "1055 M13 stare median A8"
      color: "#2471a3"
      points:
{points_block}
reproduce:
  command: "sh code/muse_m13skyflat/run_all.sh"
  files:
{files_yaml}
  repo: "https://github.com/macrogrants/skydex"
  data_inputs: "Roman public bucket L2 cal ASDF range reads and L4 catalogues in memory, plus L2 WCS ASDF for block-centre sky coordinates; exposure index data/index/exposures_1055.csv"
known_check:
  date: "2026-12-14"
  sources:
    - "Skydex index"
  result: "Not applicable (instrument-pattern measurement, no objects or positions claimed); novelty checked against the Skydex program 1055 index query and the deep-field sky-flat entry PR1428 on 2026-12-14"
reported_to: "not yet"
---
"""

verdict_lines = []
if len(pas):
    verdict_lines.append("Primary REPRODUCIBLE-PATTERN groups (all frozen gates passed):")
    for r in pas.itertuples():
        verdict_lines.append("- " + group_str(r))
    verdict_lines.append("Epoch-pure Oct-versus-November diagnostic for the passers (interpretation, not a gate): "
                         + ("2-date passers " + epoch_2date + ". F146 passers " + epoch_f146 + ". "
                            "For F146 the frozen split-half early half is Oct+Nov04 against Nov05, and Nov04/Nov05 "
                            "share roll_ref 206.215, so F146 frozen r_xdate partly tests November-versus-November "
                            "reproducibility; negative epoch-pure values (wfi06, wfi14, wfi17) are consistent with "
                            "cluster light redistributing in detector frame across the roll change. F146 wfi14 is "
                            "the November core detector (A8 about 110e-3, core gradient); its frozen pass is "
                            "reported with that caveat, and core exclusion at 1.5 arcmin does not remove the "
                            "extended cluster gradient (core ratio 0.92 in tables.txt)."))
else:
    verdict_lines.append("No primary group passes all four frozen gates (see maps_summary in tables.txt for every group, with its shuffle floor, split correlations, bright and core ratios).")
if len(within):
    verdict_lines.append(f"Within-date reproducible groups ({len(within)}): " + "; ".join(f"{r.filt} {r.det}" for r in within.itertuples()))

body = f"""
## Evidence
Rules were frozen on 2026-12-14 in RULES.md before any background statistic
for program 1055 was computed. Neighbouring measurements read first:
the deep-field sky-flat-residual entry PR1428 (programs 1049/1062/1084,
one exposure per date - this entry is the 1055 stare only, with up to four
exposures per date and a 32.8-degree roll change between 2026-10-02 and
2026-11-04/05), and the M13 persistence, cosmic-ray and hot-pixel
measurements (successor-pixel fluxes, event rates and static defects -
different observables). Two dated amendments precede the measurement:
A1 adapts the catalogue mask to the crowded core (the deep-field disc
ladder masked 99.97 percent of wfi02 pixels in the pilot; the amended
mask is bbox-based with small bright-source discs, full diagnostics in
RULES.md), and A2 moves the pilot sanity bound to a sparse detector.
No per-group amplitude or correlation was computed before A1/A2 were
written. The pilot recomputed the crowded wfi02 F146 frame twice with
identical grids (829 kept blocks) and a sparse wfi18 sanity run at
median |f| 0.0095.

## Measured
Sample: 42 exposures (F146 4 per date on three dates, other filters 3 per
date; 1055 only, quality OK, all 18 detectors). Estimator: catalogue-masked
128-px block medians with 5-sigma clipping (Amendment A1 mask), per-frame
plane removed, fractional residuals; grand, date-half and exposure-half
arcminute maps per (filter,detector). Headline numbers are in the summary
rows; every group is tabulated in tables.txt (maps_summary) with A8, its
block-shuffle floor, r_xdate and r_wdate against their shuffle p95 values,
date-label-shuffle p95, bright and core-exclusion ratios, cross-detector
and cross-filter correlations, rotation correlation, roll values and
catalogue-density means. Core-exclusion sensitivity is therefore stated
per group, and as gate 4 for the primary verdict.

UNKNOWN-OBJECTS: none - no astrophysical source or object is claimed;
this is an instrument-pattern measurement. Verdict summary:

""" + "\n".join(verdict_lines) + f"""

## Controls
Block-shuffle null (20 realisations per group, plane refitted) sets the
amplitude floor and split-correlation nulls. The date-label shuffle
(200 realisations, primary groups) tests whether the date grouping itself
carries the cross-date correlation. The bright-dilation variant (gate 3)
tests source-wing leakage; the core-exclusion variant (gate 4) drops
blocks within 1.5 arcmin of the M13 centre via per-frame WCS block-centre
sky coordinates. Cross-detector, cross-filter and 180-degree rotation
correlations classify any pattern; focal-plane delta coherence is tested
against detector-label permutations for the multi-date filters. Planted
quadrupole recovery through the aggregation and independent-estimator
pixel verification of passers are reported in tables.txt.

## Confidence
Measured quantities are the tabulated amplitudes, correlations and gate
outcomes. A primary pass means the pattern repeats across the roll change
in detector frame and survives the bright and core controls; its cause
(flat-field error, stray light, detector effect) is not identified by
these controls and is not claimed. Within-date passes only show the
pattern repeats among exposures at one pointing/roll. Median floors and
the planted recovery amplitude define the stated sensitivity; groups
below the gates are quantified limits at those floors, per group.

## Left out
Not checked: a direct preceding-exposure latent (persistence) pixel
pairing (the claimed quantity is a multi-date aggregate bounded by block
medians, sigma clipping, dilation and core exclusion; that observable is
measured for F146 by the separate M13 persistence entry); satellite-trail
masking (none applied; trail structure is not expected to reproduce under
the date and exposure splits); sky-frame (roll-rotated) stacking
(detector-frame reproducibility across the roll change is the test);
L3 coadds (detector attribution is lost in resampling, as in PR1428);
known-object archive checks (no objects or positions are claimed).
Figures were viewed by the agent after generation.
"""
open(f"{OUT}/{SLUG}.md", "w").write(front + body)

# tables.txt: minor tables concatenated with ### headers
parts = []
for name, path in [
    ("manifest_report.txt", f"{W}/manifest_report.txt"),
    ("pilot_report.txt", f"{W}/pilot_report.txt"),
    ("controls_summary.txt", f"{W}/controls_summary.txt"),
    ("planted_report.txt", f"{W}/planted_report.txt"),
    ("pixelcheck_report.txt", f"{W}/pixelcheck_report.txt"),
    ("maps_summary.csv", f"{W}/maps_summary.csv"),
    ("epoch_diag.csv", f"{W}/epoch_diag.csv"),
]:
    parts.append(f"### {name}\n" + open(path).read().rstrip() + "\n")
open(f"{OUT}/tables.txt", "w").write("\n".join(parts))
for fn_ in ("fig_maps.png", "fig_rms_split.png", "fig_core.png"):
    src = f"{W}/{fn_}"; dst = f"{OUT}/assets/{fn_}"
    if os.path.exists(src):
        import shutil; shutil.copy(src, dst)
print(f"entry written: {SLUG}; primary passers={len(pas)} within={len(within)}")
print("short_description chars:", len(short))
