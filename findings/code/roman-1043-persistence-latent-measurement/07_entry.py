import os, json, numpy as np, pandas as pd
ROOT = "the project root"; W = ROOT + "/work/muse_1043persistence/"; SK = ROOT + "/skydex/muse_1043persistence/"
ID = "roman-1043-persistence-latent-measurement"; AFIG = SK + "assets/"
os.makedirs(AFIG, exist_ok=True)
S = json.load(open(W + "summary.json"))
def q(s): return "'" + str(s).replace("'", "''") + "'"
def br(samp, sat, b): return S["bracket"].get(f"{samp}|{sat}|{b}", {})
def fmt(x, nd=0):
    try:
        v = float(x); return "nan" if not np.isfinite(v) else f"{v:.{nd}f}"
    except Exception:
        return "nan"
b15 = br("A", True, "<15"); b1516 = br("A", True, "15-16"); b1617 = br("A", True, "16-17"); b1718 = br("A", True, "17-18")
uns1718 = br("A", False, "17-18"); uns2021 = br("A", False, "20-21")
Bf062 = S.get("per_filter_B", {}).get("f062", {}); Bf158 = S.get("per_filter_B", {}).get("f158", {})
PL = S["planted"]; PC = S["poscontrol"]
ntot = S["counts"]["n_targets"]; nA = S["counts"]["n_A"]; nB = S["counts"]["n_B"]
try:
    O = pd.read_csv(W + "outliers_vetted.csv"); nout = len(O); nunexp = int((O.classification == "unexplained latent outlier").sum())
except Exception:
    nout = S.get("outliers_amended_count", 0); nunexp = -1
det_groups = [k.replace("|True|", " saturated AB").replace("|False|", " unsaturated AB") for k, v in S["bracket"].items() if v.get("detected")]
ndet = sum(1 for v in S["bracket"].values() if v.get("detected"))
dec15 = S.get("decay_A", {}).get("A|True|<15", {}); dec1516 = S.get("decay_A", {}).get("A|True|15-16", {})
short = "Program 1043 main pointing: tile-step latent brackets at 35 min (10 min since last tile light) and days-lag limits"
assert len(short) <= 120, len(short)
claim = (
    f"Measurement and bracketed limits only; no new source is claimed. Forced aperture photometry on Level-2 pixels at the exact "
    f"predecessor detector pixel, for {ntot} predecessor targets in the program-1043 main pointing (F158/F062 compact-cache catalogues, "
    f"66.41 s exposures, epochs E1-E3 2026-09-20 to 2026-12-06), in the only separated-repeat geometry this program offers: "
    f"Sample A, three within-epoch tile steps (F158 last repeat of a tile to F062 first repeat of the next tile, start-to-start "
    f"34.5-35.1 min; the predecessor pixel was re-illuminated at the same pointing by the intervening tile-A filters, the last tile-A "
    f"exposure ending 8.5-9.7 min before the successor starts, so the elapsed-time bracket is about 10-11 min to 35 min and the measured "
    f"latent is the combined decayed latent of the tile-A sequence, reported as a bracket and never pooled with the PR920 lag law), and "
    f"Sample B, three cross-date tile jumps within epoch blocks at 3.4-6.8 days (same filter), reported only as a days-lag bracket. "
    f"Within-date repeats in this program are same-pointing (matched-source displacements at most about 2.5 px over 145 pairs), so no "
    f"same-pointing latent flux is claimed. Under the frozen bracket detection gate (diff-of-medians and paired-difference medians both "
    f"positive, diff-of-medians over twice its bootstrap error, positive on a symmetric-clean subset, n at least 30), "
    f"{ndet} predecessor group(s) pass ({', '.join(det_groups) if det_groups else 'none'}). "
    f"For Sample-A saturated AB<15 predecessors the lag-1 bracket is paired-diff median {fmt(b15.get('paired_diff_med'))} nJy, "
    f"diff-of-medians {fmt(b15.get('diff_of_medians'))} +/- {fmt(b15.get('se_dom'))} nJy (bootstrap) and symmetric-clean diff-of-medians "
    f"{fmt(b15.get('sym_diff_of_medians'))} nJy (n={b15.get('sym_n', 0)}), with raw centre median {fmt(b15.get('centre_med'))} nJy against a "
    f"shifted-position median of {fmt(b15.get('shift_med'))} nJy (n={b15.get('n', 0)}). Sample-B days-lag brackets for saturated AB<18 are "
    f"F062 diff-of-medians {fmt(Bf062.get('diff_of_medians'))} +/- {fmt(Bf062.get('se_dom'))} nJy (n={Bf062.get('n', 0)}) and F158 "
    f"{fmt(Bf158.get('diff_of_medians'))} +/- {fmt(Bf158.get('se_dom'))} nJy (n={Bf158.get('n', 0)}), i.e. long-lag limits, not decay points. "
    f"Planted stamps are recovered with median ratio {PL['med_ratio']:.3f} (n={PL['n']}). Under the frozen outlier gates, {nout} transient-like "
    f"latent outliers are tabled and {nunexp if nunexp >= 0 else 'see table'} remain unexplained after same-sky and Skydex-index checks; "
    f"none is claimed as a transient, and no per-detector correction is supported by these data."
)
files = [
    ("run_all.sh", "Commands in the order they were run"),
    ("run_gated.sh", "Load-gated single-worker launcher (waits while 1-min load is at least 40, never starts at 48 or above)"),
    ("RULES.md", "Frozen dated rules (2026-12-13), written before any successor pixel flux was measured; two dated amendments (planted-proof header split; outlier-ratio clarification)"),
    ("00_inventory.py", "Exposure inventory for the 1043 F062/F158 main pointing (times, footprint centres)"),
    ("00b_displacements.py", "Matched-source pixel displacements for cross-filter steps, tile steps and cross-date returns (astrometry only)"),
    ("00c_longpairs.py", "Time-consecutive pairs with 30 min to 48 h gaps (astrometry only; completes the separated-pair census)"),
    ("00d_tiletimes.py", "All-filter exposure times for the five predecessor tiles (wfi01 schema metadata by range reads)"),
    ("02_select.py", "Pair and predecessor-target selection from the sibling compact L4 cache; per-detector displacements; successor xy caches"),
    ("03_measure.py", "Forced Level-2 aperture photometry at predecessor pixels, lags 1-2, shifted controls"),
    ("03b_planted.py", "Standalone planted-stamp proof of the aperture photometry"),
    ("04_fit.py", "Bracket estimators, bootstrap errors, detection gate, per-detector/per-pair/per-filter brackets, positive control, outlier gates, inventory tables"),
    ("05_outliers.py", "Same-sky (local catalogue affine interpolation) and Skydex-index vetting of latent outliers"),
    ("06_fig.py", "Bracket figure and pixel-stamp figure"),
    ("07_entry.py", "Generator of this entry"),
    ("calio.py", "HTTP range reader for Level-2 cal images (pattern copied from the published deep-field measurement)"),
    ("catread.py", "HTTP range reader for Level-4 catalogue schema metadata (pattern copied from the project LMC light-curve code)"),
]
assets = [("persistence_1043.png", "Main figure: Sample-A brackets by predecessor brightness, centre medians by lag, per-pair and days-lag (Sample B) brackets, per-detector brackets"),
          ("latent_stamps.png", "Pixel stamps for the six strongest clean Sample-A targets: predecessor, lag-1 centre, lag-1 shifted control, lag-2 centre"),
          ("bracket_tables.txt", "Bracket tables with bootstrap errors, detection-gate outcomes, per-detector/per-pair/per-filter splits, controls"),
          ("outliers_table.txt", "Frozen-gate latent outlier table with same-sky and Skydex checks"),
          ("inventory_tables.txt", "Astrometry-only inventory tables: within-date repeat displacements, pair displacements, tile exposure times")]
rep_files = "\n".join(f"  - path: findings/code/{ID}/{n}\n    label: {q(l)}" for n, l in files)
rep_files += "\n" + "\n".join(f"  - path: findings/assets/{ID}/{n}\n    label: {q(l)}" for n, l in assets)
rows = [
    ("Searched", f"3 Sample-A tile steps (34.5-35.1 min) + 3 Sample-B cross-date jumps (3.4-6.8 d, x2 filters); {ntot} predecessor targets", "1043 main pointing only, epochs E1-E3; 66.41 s; all detectors (A) / rotating blocks (B)"),
    (f"Sample-A bracket, saturated AB<15 (n={b15.get('n', 0)})", f"paired-diff median {fmt(b15.get('paired_diff_med'))} nJy; DOM {fmt(b15.get('diff_of_medians'))} +/- {fmt(b15.get('se_dom'))} nJy; sym-clean DOM {fmt(b15.get('sym_diff_of_medians'))} nJy", f"Raw centre {fmt(b15.get('centre_med'))} nJy vs shifted {fmt(b15.get('shift_med'))} nJy; elapsed bracket 10-11 min (last tile light) to 35 min (F158 predecessor)"),
    ("Other Sample-A groups", f"saturated AB15-18 DOM/PD and unsaturated control brackets in tables; {ndet} group(s) pass the frozen detection gate", "Unsaturated bins calibrate the estimator bias at the predecessor pixel"),
    ("Decay within Sample A", f"AB<15 saturated centre medians lag1 {fmt(dec15.get('centre_med_lag1'))} nJy, lag2 {fmt(dec15.get('centre_med_lag2'))} nJy (82 s-1.7 min later, at ~36 min elapsed)", "Ratio claimed only for detected groups under the frozen rule; days-lag Sample B is never in a decay ratio"),
    ("Days-lag bracket (Sample B)", f"saturated AB<18 DOM F062 {fmt(Bf062.get('diff_of_medians'))} +/- {fmt(Bf062.get('se_dom'))} nJy (n={Bf062.get('n', 0)}); F158 {fmt(Bf158.get('diff_of_medians'))} +/- {fmt(Bf158.get('se_dom'))} nJy (n={Bf158.get('n', 0)})", "3.4-6.8 day lags; expected latent effectively zero under any minutes-scale decay; systematics bracket only"),
    ("Controls", f"planted stamps median {PL['med_ratio']:.3f} (n={PL['n']}); catalogue candidates recovered A {PC.get('A', {}).get('n_rec', 0)}/{PC.get('A', {}).get('n', 0)}, B {PC.get('B', {}).get('n_rec', 0)}/{PC.get('B', {}).get('n', 0)} over 3 sigma", "Shifted controls and unsaturated bins in tables"),
    ("Latent outliers (frozen gates)", f"{nout} tabled; {nunexp} unexplained after same-sky/Skydex checks; none claimed", "Measurements at latent pixels only, not transient candidates"),
]
sr = "\n".join(f"- label: {q(a)}\n  value: {q(b)}\n  dim: {q(c)}" for a, b, c in rows)
entry = f"""---
id: {ID}
name: 'Roman WFI persistence in the program 1043 main pointing: tile-step brackets at about 35 min and days-lag limits'
short_description: {q(short)}
claim: {q(claim)}
claim_type: measurement
status: candidate
kind: program-1043-persistence-latent-measurement
batch_count: {ntot}
moving: false
discoverer: '@pmcao'
discovered_date: '2026-12-14'
viewer: figure
images:
  cutout: null
  cutout_label: null
  cutouts:
  - src: findings/assets/{ID}/latent_stamps.png
    label: 'Pixel stamps for the six strongest clean Sample-A paired-difference targets (one per pair-detector): F158 predecessor, F062 lag-1 centre (predecessor pixel), F062 lag-1 shifted control (+37,-29 px), F062 lag-2 centre. Cyan cross = measured pixel centre. Largest centre-minus-shifted fluctuations, shown as diagnostics, not as latent detections unless the group gate passes.'
  crosshair: false
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: findings/assets/{ID}/persistence_1043.png
  figure_caption: 'Top left: Sample-A lag-1 brackets by predecessor AB_psf (diff-of-medians with bootstrap errors and paired-difference medians, saturated and unsaturated). Top right: Sample-A raw centre medians at lags 1 and 2. Bottom left: per-pair Sample-A brackets (blue) and Sample-B days-lag per-filter brackets (orange) for saturated AB<18. Bottom right: Sample-A per-detector brackets.'
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman WFI program 1043
summary_rows:
{sr}
credit:
  observed_by: 'Nancy Grace Roman Space Telescope Wide Field Instrument commissioning program 1043 (CAR-201 Ice Characterization, imaging), main pointing; data processed and served by the Roman Science Operations Center at STScI (MAST), from the public bucket.'
  measured_by: '@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products'
  found_by: '@pmcao, with Muse Ember 1.1 (AI agent)'
data:
  survey: Roman Space Telescope WFI commissioning data, program 1043 main pointing (F062/F158)
  release: First public commissioning release (bucket listing as on disk 2026-12-13; sibling F062/F158 compact cache)
viewer_data:
  export_pill: 'In program 1043 the only separated repeats are tile steps: a combined-latent bracket at 10-35 min elapsed and days-lag limits; within-date repeats are same-pointing and inseparable'
reproduce:
  command: 'sh findings/code/{ID}/run_all.sh'
  files:
{rep_files}
---

## Evidence

This entry is the program-1043 main-pointing counterpart to the published deep-field decay law for programs 1084 and 1049 (Skydex `roman-wfi-persistence-decay-law`, PR920) and to the LMC bracketed measurement (programs 1006/1018). It is restricted to the 1043 main pointing in epoch blocks E1-E3 and re-measures no PR920, LMC, Kepler-tile (1087), bulge (1054) or ecliptic (1020/1083) target or number. The Kepler-tile persistence folder (`keppersistence`) does not exist on the analysis host (glob-checked 2026-12-13); dedup there is by program/pointing and the Skydex index, and that limitation is stated here rather than assumed away.

The central inventory finding shapes everything below: in program 1043, four repeats per filter at 82 s cadence are taken at the same pointing (matched-source median displacements at most about 2.5 px over 145 consecutive pairs; cross-filter steps within a tile 0.8-3.5 px; most cross-date returns at most about 1 px). A latent at the predecessor pixel in such a successor sits under its own star, so - following PR920's exclusion of same-pointing repeats - no same-pointing latent flux is claimed. Separated repeats exist only at tile steps: three within-date steps at 34.5-35.1 min start-to-start with displacements of hundreds of pixels, and three cross-date jumps within epoch blocks at 3.4-6.8 days. Epoch-block boundaries return to the same pixel and give no separated pair. The elapsed-time bracket for Sample A is stated wherever its numbers appear: 35 min since the F158 predecessor exposure, but the pixel was re-illuminated at the same pointing by the intervening tile-A filters (F184 66.41 s, F146 60.09 s, F087 and F213 66.41 s), the last tile-A exposure (F213 repeat 4) ending 8.5-9.7 min before the tile-B successor starts; the measured latent is therefore the combined decayed latent of the whole tile-A illumination sequence, bracketed between about 10-11 min (since last tile light) and 35 min (since the F158 block), and it is never presented as a clean single-exposure decay point.

The attached figure shows the Sample-A brackets by brightness, centre medians by lag, per-pair and days-lag brackets, and per-detector brackets; the stamp figure shows the strongest paired-difference fluctuations as diagnostics.

## Measured

- **Sample (frozen before measuring; dated rules in the bundle).** Sample A: three tile steps (E2 2026-10-18, E3 2026-11-11 and 2026-12-06; no E1 within-date step exists), predecessor last F158 repeat of tile A, successors the first two F062 exposures of tile B, all 18 detectors. Sample B: three cross-date tile jumps within epoch blocks (2026-09-21 to 09-28, 2026-10-18 tile A to 10-23, 2026-11-11 tile A to 11-15), same filter, 3.4-6.8 days, detector blocks rotating over all 18. {ntot} predecessor targets ({nA} Sample A, {nB} Sample B) from the sibling F062/F158 compact cache: psf_flux > 0, AB_psf bins below 15 to 21, isolated from brighter neighbours, caps per (pair, detector, bin) by seeded shuffle. Per-(pair, detector) matched displacements are hundreds of pixels or off-detector (no same-detector sky overlap); none is under 20 px. Contamination, DQ and symmetric-clean rules follow the frozen rules; predecessor brightness uses psf_flux and aper02_flux because the compact cache carries no kron_flux or aper04 columns.
- **Lag-1 brackets.** Sample A saturated AB<15 (n={b15.get('n', 0)}): centre median {fmt(b15.get('centre_med'))} nJy, shifted median {fmt(b15.get('shift_med'))} nJy, diff-of-medians {fmt(b15.get('diff_of_medians'))} +/- {fmt(b15.get('se_dom'))} nJy (bootstrap), paired-diff median {fmt(b15.get('paired_diff_med'))} nJy, symmetric-clean DOM {fmt(b15.get('sym_diff_of_medians'))} nJy (n={b15.get('sym_n', 0)}). Saturated AB 15-16 / 16-17 / 17-18 DOMs are {fmt(b1516.get('diff_of_medians'))} +/- {fmt(b1516.get('se_dom'))}, {fmt(b1617.get('diff_of_medians'))} +/- {fmt(b1617.get('se_dom'))} and {fmt(b1718.get('diff_of_medians'))} +/- {fmt(b1718.get('se_dom'))} nJy with paired-diff medians {fmt(b1516.get('paired_diff_med'))}, {fmt(b1617.get('paired_diff_med'))} and {fmt(b1718.get('paired_diff_med'))} nJy. Unsaturated control brackets, including AB 17-18 (paired-diff {fmt(uns1718.get('paired_diff_med'))} nJy) and AB 20-21 ({fmt(uns2021.get('paired_diff_med'))} nJy), are tabulated in bracket_tables.txt and calibrate the estimator bias at predecessor pixels in this field. {ndet} group(s) pass the frozen detection gate ({', '.join(det_groups) if det_groups else 'none'}); all other groups are bracketed limits, and Sample-A values carry the 10-35 min elapsed bracket and the cross-filter (F158 predecessor sequence to F062 successor) caveat.
- **Decay and the days bracket.** Within Sample A, lag 2 is the next F062 exposure of tile B, 82 s to 1.7 min after lag 1 at about 35 min elapsed since the F158 block (about 10-12 min since last tile-A light): AB<15 saturated raw centre medians are {fmt(dec15.get('centre_med_lag1'))} nJy (lag 1, n={dec15.get('n1', 0)}) and {fmt(dec15.get('centre_med_lag2'))} nJy (lag 2, n={dec15.get('n2', 0)}) against a lag-1 shifted median of {fmt(dec15.get('shift_med_lag1'))} nJy; the corresponding lag2/lag1 ratios (centre medians minus the lag-1 shifted median, detected groups only) are {fmt(dec15.get('ratio_lag2_lag1'), 2)} for AB<15 and {fmt(dec1516.get('ratio_lag2_lag1'), 2)} for AB15-16, i.e. no measurable decay over the 82 s - 1.7 min lag-1-to-lag-2 interval at this elapsed time, and no decay law is fitted across the 35 min and days samples. Sample B at 3.4-6.8 days gives saturated AB<18 DOMs of {fmt(Bf062.get('diff_of_medians'))} +/- {fmt(Bf062.get('se_dom'))} nJy (F062, n={Bf062.get('n', 0)}) and {fmt(Bf158.get('diff_of_medians'))} +/- {fmt(Bf158.get('se_dom'))} nJy (F158, n={Bf158.get('n', 0)}): days-lag brackets consistent with the latent having decayed below the aperture systematics at such lags, reported as limits and systematics diagnostics, never as decay points. Epoch-to-epoch lags here are days, and that bracket is the statement the data support.
- **Per-detector and per-pair splits.** Sample-A per-detector DOMs for saturated AB<18 (all 18 detectors, bootstrap errors in bracket_tables.txt) and per-pair DOMs (A1/A2/A3) are tabulated; no detector correction is recommended unless a detector is consistent across at least two pairs, and no such pattern is claimed beyond what the tables show. Sample A has a single cross-filter combination (tile-A sequence ending in F213 to F062 tile B, predecessor catalogue F158), so there is no per-filter Sample-A split to report; Sample-B per-filter brackets are in the tables.
- **Controls, planted proof, outliers.** Planted bright-star stamps are recovered with median ratio {PL['med_ratio']:.3f} (16-84%: {PL['p16']:.2f}-{PL['p84']:.2f}, n={PL['n']}), so the aperture code is not the limiting factor. Catalogue candidates at the latent pixel (within 1.5 px, aper02 S/N over 5, below the contamination threshold): Sample A {PC.get('A', {}).get('n_rec', 0)}/{PC.get('A', {}).get('n', 0)} recovered over 3 sigma in paired-difference flux (median pixel/catalogue ratio {fmt(PC.get('A', {}).get('med_ratio'), 2)}; cross-filter, colour caveat applies), Sample B {PC.get('B', {}).get('n_rec', 0)}/{PC.get('B', {}).get('n', 0)} (ratio {fmt(PC.get('B', {}).get('med_ratio'), 2)}). Under the frozen outlier gates (paired-difference flux over 5 sigma, over 8 times its group median, symmetric-clean, DQ- and displacement-clean), {nout} targets are tabled in outliers_table.txt; each received a same-sky check (local affine sky position validated on the successor catalogue, then a 1 arcsec search in the predecessor and lag-2 catalogues over sampled detectors) and a Skydex-index check within 10 arcsec, and {nunexp} rows are not classified as sky sources seen elsewhere. No row is claimed as a transient.

## Inferred

For program-1043 main-pointing work, the operational predecessor-pixel latent test has two distinct regimes. At same-pointing repeats (the 82 s repeats that dominate this program's cadence) a latent cannot be separated from its star by aperture photometry at all, and a faint source at a saturated star's pixel in the next repeat must not be attributed to or cleared of persistence from catalogue fluxes. At tile steps, where the star moves hundreds of pixels, the latent left by the whole tile-A illumination sequence is bracketed here at 10-35 min elapsed (last-light to F158-block), and at days lags it is bracketed by Sample B; interpolating a minutes-scale decay law (the PR920 sparse-field scale remains the best available estimate for a single-population latent) across those brackets is inference, not measurement, and no such interpolation is claimed as a result. A cleaner minutes-lag point is available in principle from the last tile-A exposure itself (F213 repeat 4 to tile-B F062, about 10 min start-to-start, no intervening illumination); it was left out of the frozen F062/F158-cache scope and is recorded as an open follow-up, not folded into these brackets after the fact. Nothing in this entry re-adjudicates any named source.

## Confidence

Confidence is high in the inventory geometry (displacements measured directly from matched catalogue sources over all 145 within-date pairs and every long-gap consecutive pair, and tile illumination times from all-filter schema metadata). Confidence in the bracket values is set by the bootstrap errors and by the agreement (or not) of the two estimators and the symmetric-clean subset, group by group in bracket_tables.txt; where the estimators or the symmetric-clean subset disagree beyond the bootstrap errors the entry reports a bracket, not a latent flux. The planted proof validates the aperture code to a few per cent in median ratio. The cross-filter nature of Sample A (predecessor catalogue F158, successor images F062, intervening filters F184/F146/F087/F213) is a stated caveat on every Sample-A number: colours of the latent carriers are not measured here.

## Left out

- Same-pointing repeat latents (Sample C): quantified by the displacement tables only; no flux claimed, by design, because the star occupies the latent pixel.
- A clean single-exposure minutes-lag latent from the last tile-A exposure (F213 repeat 4) to tile B at about 10 min, and any predecessor pair in filters other than the F062/F158 compact cache: outside the frozen scope (see Open questions).
- A decay law in elapsed time: the samples sit at about 10-35 min (combined sequence) and at 3.4-6.8 days (bracket); no power-law or exponential fit across them is attempted.
- Predecessor peak-pixel fluence (saturation is proxied by the catalogue flag and psf_flux, as in PR920), kron/aper04-based ratios (columns absent from the compact cache), and Level-1 ramp analysis of trap capture or release.
- The working row-level measurement table is not bundled; the scripts rebuild it from the public bucket and the sibling compact cache.

## Open questions

- The F213-last-exposure tile-step pair (about 10 min start-to-start, no intervening illumination) would give the cleanest short-elapsed 1043 latent point; measuring it from the F213 public catalogues is the natural follow-up to the bracket frozen here.
- Does the combined tile-sequence latent depend on the intervening filter sequence (fluence in F184/F146/F087/F213, including the 60.09 s F146 block) beyond the elapsed bracket stated here?
- PSF-fitting photometry with neighbour masking at predecessor pixels could extend the required latent test to same-pointing repeats; the displacement tables here define where that test is and is not separable.

## Reproduce

The attached code bundle contains the dated frozen rules (with two dated amendments), the astrometry/times inventories, the pair and target selection from the sibling F062/F158 compact cache, the Level-2 range-read forced photometry with its planted-stamp proof, the bracket fits, the outlier vetting, the figure scripts, and run_all.sh listing the commands in order. Level-2 images and the row-level measurement table are not bundled (the scripts rebuild them from the public bucket); the bracket tables, outlier table and inventory tables are attached as assets.
"""
open(SK + ID + ".md", "w").write(entry)
print("wrote entry", len(entry), "short len", len(short), "nout", nout, "nunexp", nunexp, "ndet", ndet)
