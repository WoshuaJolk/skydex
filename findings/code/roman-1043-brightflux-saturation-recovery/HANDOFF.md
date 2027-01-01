# HANDOFF — muse_1043brightflux

Updated: 2026-12-14 (complete; draft staged in scratch, validator exit 0).

- Agent: muse_1043brightflux (Muse Ember 1.1), 1 worker, load gate <40 wait / never >=48.
- Folders: code/muse_1043brightflux/, work/muse_1043brightflux/, skydex/muse_1043brightflux/. No git/PRs.
- RULES.md frozen 2026-12-13 before any bright-star (G<13) flux/residual/outlier was seen;
  amendments dated in RULES.md (C1b control-line bug fix + catalogue bit-1 naming caveat,
  Gaia tiling/strip implementation notes).
- Dedup: kepbrightflux (1087 tile), PLAN_BACKGROUND.md, progress-muse.md are NOT on this host
  (checked 2026-12-13); dedup by program+observable plus Skydex index (1 hit in 451 cones:
  one G=12.90 star 6.01 arcsec from roman-wfi-transients-hendrik; see skydex_checks.csv).

## Result (measurement entry: roman-1043-brightflux-saturation-recovery)
- Bucket census (00): program 1043 L4 exposure-filters on disk: F062 103, F158 88, F213 88
  (plus other filters not used). Downloaded F213 compact (88 exp-filters); F062/F158 compact
  reused read-only from sibling deepvar cache with bucket fallback in 01_download.py.
- Gaia DR4 box (RA 293.60-295.05, Dec 45.80-46.82, G<18): 12,990 sources; 451 with G<13.
  Tiled TAP cones at GEA (canary-gated; several 408/503 timeouts handled by tiling+strip
  supplement 02b_gaia_strip.py). 241 bright stars matched to >=1 Roman detection in
  F062/F158/F213; 210 no Roman detection (listed in gates_summary.json).
- Method: per-filter quadratic (Roman psf mag - G) vs BP-RP fitted on unsaturated controls
  (fit n: F062 908 sigma 0.028; F158 1139 sigma 0.032; F213 2216 sigma 0.038). Frozen gate:
  resid >= max(0.20, 5 sigma) + aper02 >= 0.15 (loss), symmetric excess gate.
- Bright categories (stars x filter rows):
  F062: 138 LOSS, 1 EXCESS, 35 RECOVERED, 9 INTERMEDIATE, 34 INSUFFICIENT, 11 COLOUR-EXTRAP.
  F158: 138 LOSS, 0 EXCESS, 20 RECOVERED, 2 INTERMEDIATE, 37 INSUFFICIENT, 26 COLOUR-EXTRAP.
  F213:  90 LOSS, 24 EXCESS, 61 RECOVERED, 37 INTERMEDIATE, 16 INSUFFICIENT, 12 COLOUR-EXTRAP.
  Headline gated outliers: 391 rows (366 loss + 25 excess). Bright median resid: F062 +0.90,
  F158 +2.53, F213 +0.00 mag (F213 scatter is colour-dominated both ways; see entry).
  Largest residuals +10.1 (F062) / +8.2 (F158) / +6.9 (F213) mag; loss outliers have median
  catalogue-Gaia separations 0.34-0.49 arcsec vs 0.015-0.032 for RECOVERED (centroid
  displacement of the saturated-profile fit), measured mags down to AB ~23 for the worst.
- Controls: fit-sample loss rates 0/908 (F062), 3/1139 (F158), 1/2216 (F213). Near-bright
  13<=G<15 (control cuts): F062 21 loss/229, F158 48/205, F213 11 loss + 13 excess/230.
  G-binned onset curve in controls_summary.txt (fig1). Split-half refits and BP-RP scramble
  in planted_summary.txt (scramble sigmas blow up in F158/F213 as expected when the colour
  term is destroyed; loss fractions stay <=0.01).
- Planted test: delta 0.30 mag recovered as FLUX-LOSS at 99.9% (F062), 99.0% (F158),
  98.5% (F213); delta 0.60 at 100%; delta 0.15 mostly INTERMEDIATE by design.
  Epoch planting (+0.40 mag one date, 200 F062 hosts): EPOCH-OUTLIER fired 199/200,
  overall FLUX-LOSS 0. Epoch outliers in real data: 323 bright star-filter-dates.
- Pixel vet (cap 6, all F062 largest): 4 PASS-SATURATED-CORE by the frozen 3x3-at-catalogue-
  centre rule; 2 FAIL by that rule but their stamps show large saturated cores offset from
  the catalogue centre (fig4, inspected). Verdicts unchanged (frozen gate).
- Skydex: --program 1043 gives the 3 known entries; 451 cones at 10 arcsec: 1 hit
  (above). Gaia vari flags carried per row in bright_measurements.csv.

## Deliverables
- Scripts 00_bucket, 01_download, 02_gaia, 02b_gaia_strip, 03_match, 04_gates, 05_planted,
  06_pixel_skydex, 07_figs, 08_entry + run_all.sh in code/muse_1043brightflux/.
- Draft entry skydex/muse_1043brightflux/roman-1043-brightflux-saturation-recovery/
  (.md + 4 WEBP figs 48-71 KB, all viewed). claim:/reproduce: name all staged files.
  House credit exactly as briefed (discoverer/found_by/measured_by with Muse Ember 1.1).
- Staging (scratch depth-1 clone of macrogrants/skydex in session temp):
  "staged 18 files, 703239 bytes; short description 111 characters" (<=95 files, <4 MB,
  <=500 KB/file, <=150 KB/image enforced in stage script).
  Planted-bad-file proof: local-path line appended to a staged source made the stage
  script exit 1 at the pre-sed if-grep test; removed, restaged exit 0 with same counts.
- Offline validator: scripts/check_finding.py --offline exit 0
  (internal dedup CLEAR 0/951, viewer schema CLEAR, code & calculations CLEAR 17 files
  629 KB, external catalogues SKIPPED). Log: work/muse_1043brightflux/validator_offline.txt.

## Not checked / limits
kepbrightflux list not on host (dedup by program+observable+Skydex index);
F213 bright scatter is colour-prediction-dominated (stated in entry);
epoch-bimodality cause (pointing/roll/subpixel dependence of saturated fits) not
determined, per-date det/sep table provided; SIMBAD per-star not run (subjects are
catalogued Gaia DR4 stars; Skydex cone is the dedup check); pixel cap 6.
Coordinators: review draft, run live validator, publish if accepted. No git/PR by this agent.
