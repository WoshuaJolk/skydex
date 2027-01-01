---
superseded_by: roman-wfi-commissioning-detector-characterization-66
id: roman-1087-kepler-f146-cosmic-ray-sharp-pixel-rate
name: "Roman program 1087 (Kepler tile) L2: sharp single-pixel excess (cosmic-ray-like) rate census in F146"
short_description: "Sharp single-pixel excess census in 72 Roman 1087 F146 detector-exposures"
claim: 'Sharp single-pixel excess census in 72 Roman L2 detector-exposures of program 1087 (Kepler tile, F146, 28.46223 s, identical frozen cuts to PR923 deep fields): net rates differ between dates (0.0700+-0.0026 on 2026-10-09 vs 0.0439+-0.0022 on 2026-11-03, 7.8 sigma), so they are quoted per date and not pooled; JUMP_DET fractions are 7.5% and 10.3%. Planted single-pixel recovery 17/40 at sig 12, 39/40 at sig 20, 40/40 at sig 40; planted pairs, triples and Moffat PSFs 0/40.'
claim_type: measurement
status: candidate
kind: cosmic-ray-sharp-pixel-rate-census
moving: false
discoverer: "@pmcao"
discovered_date: "2026-12-13"
viewer: data-plot
images:
  cutout: null
  cutouts:
  - src: findings/assets/roman-1087-kepler-f146-cosmic-ray-sharp-pixel-rate/per_detector.webp
    label: "Net (real minus inverted) kept sharp single-pixel events per 10^6 pixel-seconds by WFI detector in program 1087 F146 (28.46 s), coloured by date (2026-10-09 blue, 2026-11-03 orange). Errors are Poisson sqrt(N_real+N_inv). Per-detector scatter is the primary product; the highest and lowest pooled detectors are quoted in the text."
  - src: findings/assets/roman-1087-kepler-f146-cosmic-ray-sharp-pixel-rate/sig_bins.webp
    label: "Kept clusters by peak significance bin per date (36 detector-exposures each): real vs inverted control, log counts."
  crosshair: false
  fov_arcsec: null
  scale_label: "Detector-pixel census; no sky field of view"
  figure: findings/assets/roman-1087-kepler-f146-cosmic-ray-sharp-pixel-rate/per_detector.webp
  figure_caption: "Per-detector net sharp-event rates in program 1087 F146. Detector-to-detector scatter, not Poisson error, dominates; a single pooled number averages over detector states in these specific exposures."
coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null
identifiers:
- Roman program 1087 Kepler tile F146 cosmic-ray sharp-pixel census
summary_rows:
- label: "1087 F146 28.462 s (72 det-exp): kept sharp events"
  value: "2591 real, 662 inverted, net 1929"
  dim: "net rate 0.0569 +- 0.0017 per 10^6 pixel-s (reference only; dates differ, see below); JUMP_DET on 8.6% of real kept events"
- label: "Catalogue rows with a kept event within 2 px (all 72 det-exp)"
  value: "2225 of 267233 rows (0.83%)"
  dim: "shifted (+50,+50 px) control: 8 rows (0.003%)"
- label: "Planted single-pixel recovery (pilot wfi01)"
  value: "sig 12: 17/40; sig 20: 39/40; sig 40: 40/40"
  dim: "pairs, triples and Moffat PSFs: 0/40 at sig 20-40 (pairs/triples at all sig)"
credit:
  observed_by: "Nancy Grace Roman Space Telescope Wide Field Instrument, commissioning program 1087 (Kepler-field mega-tile, F146; L2 calibrated detector images and L4 catalogues); data processed by the Roman Science Operations Center at STScI (MAST)."
  measured_by: "@pmcao, with the analysis carried out by Muse Ember 1.1 (AI agent) on the public products"
  found_by: "@pmcao, with Muse Ember 1.1 (AI agent)"
data:
  survey: Roman Space Telescope WFI commissioning data, program 1087 (L2 _cal.asdf detector images, roman/data SCI, roman/err, roman/dq; L4 _cat.parquet for the catalogue test)
  release: First public commissioning release (bucket listing of 2026-12-09)
viewer_data:
  export_pill: "1087 F146 net sharp rate per 10^6 pixel-s: 0.0569 (pooled reference; per-date in text); JUMP_DET 8.6%"
  plot:
    mode: scatter
    x_label: WFI detector number
    y_label: Net sharp events per 10^6 pixel-s
    series: [{"label":"1087 F146 pooled net","points":[[1, 0.0669],[2, 0.0349],[3, 0.0467],[4, 0.0753],[5, 0.0361],[6, 0.0766],[7, 0.0401],[8, 0.0275],[9, 0.0488],[10, -0.024],[11, 0.0451],[12, 0.0786],[13, 0.043],[14, 0.0388],[15, 0.0344],[16, 0.0507],[17, 0.2329],[18, 0.0715]]}]
reproduce:
  command: "See attached code bundle and run_all.sh. Census fetches each file by ASDF range reads (fsspec; full-download fallback, file deleted after parsing) and gates each detector-exposure on machine load; per-detector npz tables are rebuilt by the census scripts and are not attached."
  files:
  - path: findings/code/roman-1087-kepler-f146-cosmic-ray-sharp-pixel-rate/run_all.sh
    label: attached file run_all.sh
  - path: findings/code/roman-1087-kepler-f146-cosmic-ray-sharp-pixel-rate/RULES.md
    label: attached file RULES.md
  - path: findings/code/roman-1087-kepler-f146-cosmic-ray-sharp-pixel-rate/detect_fast.py
    label: attached file detect_fast.py
  - path: findings/code/roman-1087-kepler-f146-cosmic-ray-sharp-pixel-rate/00_inventory.py
    label: attached file 00_inventory.py
  - path: findings/code/roman-1087-kepler-f146-cosmic-ray-sharp-pixel-rate/03_pilot.py
    label: attached file 03_pilot.py
  - path: findings/code/roman-1087-kepler-f146-cosmic-ray-sharp-pixel-rate/07_planted.py
    label: attached file 07_planted.py
  - path: findings/code/roman-1087-kepler-f146-cosmic-ray-sharp-pixel-rate/11_census.py
    label: attached file 11_census.py
  - path: findings/code/roman-1087-kepler-f146-cosmic-ray-sharp-pixel-rate/12_analyze.py
    label: attached file 12_analyze.py
  - path: findings/code/roman-1087-kepler-f146-cosmic-ray-sharp-pixel-rate/13_catrows.py
    label: attached file 13_catrows.py
  - path: findings/code/roman-1087-kepler-f146-cosmic-ray-sharp-pixel-rate/15_figs.py
    label: attached file 15_figs.py
  - path: findings/code/roman-1087-kepler-f146-cosmic-ray-sharp-pixel-rate/16_make_entry.py
    label: attached file 16_make_entry.py
  - path: findings/code/roman-1087-kepler-f146-cosmic-ray-sharp-pixel-rate/tables.txt
    label: attached tables bundle (headline, per-detector, per-detector-exposure, catalogue-row, pilot and planted tables)
---

## What was measured

This entry is a detector-pixel census, not a sky-source claim. It applies the identical frozen sharp-seed definition used for the deep-fields census in PR923 (programs 1049/1084, F158) to a disjoint sample: program 1087 (Kepler-field mega-tile), F146 only, 28.46223 s exposures, readout DROP_1_OF_2. A kept event is a local-maximum pixel at least 12 sigma above both its 8-neighbour median and its 128-pixel block median, with neighbour-maximum ratio at most 0.35, 3x3-sum ratio at most 1.90 and 5x5-sum ratio at most 2.40; clusters are 8-connected kept pixels of size 1-6. DQ bits play no part in selecting peaks. Pixels in the per-detector union of static HOT/WARM maps, stack-persistent seeds (significance seed in at least 3 of the 4 main exposures of that detector, in detector coordinates), and static DO_NOT_USE pixels (DO_NOT_USE in at least 3 of those 4) are excluded from peaks and from searched area. The inverted-image control runs through the identical code on sign-flipped SCI.

Scope (frozen in RULES.md before counting, amendment A0 for the epoch-B tile): 4 exposures x 18 detectors = 72 detector-exposures. Epoch A: 2026-10-09, r0108701001001001001_0001/_0002 (target 283.88, 43.28). Epoch B: 2026-11-03, r0108702029001001012_0001/_0002 (target 282.74, 46.04), the closest other-date tile to epoch A (no same-tile revisit exists; about 3 degrees away). Every detector is measured exactly 4 times, twice per epoch, which is what the at-least-3-of-4 static rules require. Program 1087 has 988 F146 exposures in the release; this census searched 4 of them and claims no full-tile or full-release rate.

Rates are per 10^6 pixel-seconds (primary; at nominal 10 um pitch, 1 pixel = 10^-6 cm^2, the same numbers read as per cm^2 per s). Errors are Poisson sqrt(N_real+N_inv) on inverted-subtracted net counts. Pooling rule frozen in RULES.md: the pooled rate is the headline only if the two dates agree within 3 sigma; otherwise per-date rates are the headline. That test gave 7.77 sigma, pooled_ok=False.

## Pilot controls (excluded from rates)

Bright catalogue stars in the pilot detector (1087 _0001 wfi01, psf_flux above 2x10^4 nJy, 496 rows, 480 with sigB>=12 at the rounded PSF position) have 3x3-sum ratios with median 2.66 and 5th percentile 2.09; 1 of 480 passes the frozen sum3 cut of 1.90. Real PSF-shaped sources therefore do not enter the sharp census in this field. Planted events on the same pilot frame (40 positions per cell, amplitudes in units of pixel ERR; single sig 12: 17/40; single sig 20: 39/40; single sig 40: 40/40; pair_h sig 12: 0/40; pair_h sig 20: 0/40; pair_h sig 40: 0/40; triple_L sig 12: 0/40; triple_L sig 20: 0/40; triple_L sig 40: 0/40; psf_moffat_FWHM1.7 sig 20: 0/40; psf_moffat_FWHM1.7 sig 40: 0/40): single-pixel recovery is 17/40 at sig 12, 39/40 at sig 20 and 40/40 at sig 40; horizontal pairs and L triples recover 0/40 at every sig (neighbour-maximum cut, by construction); planted Moffat PSFs (FWHM 1.7 px) recover 0/40 as sharp events at sig 20 and 40, the source-noncontamination arm. The headline rate is therefore the rate of single-pixel-dominated sharp events above sig 12, near-complete only above about sig 20, and a lower bound for all cosmic-ray morphologies.

## Rates

- 2026-10-09: 1544 real, 358 inverted, net 1186, rate 0.0700 +- 0.0026 per 10^6 pixel-s, JUMP 7.5%
- 2026-11-03: 1047 real, 304 inverted, net 743, rate 0.0439 +- 0.0022 per 10^6 pixel-s, JUMP 10.3%

Pooled over the 72 detector-exposures: 2591 real kept, 662 inverted kept, net 1929 +- 57, rate 0.0569 +- 0.0017 per 10^6 pixel-s, 36.0 raw real kept events per detector-exposure. By peak significance (real minus inverted, pooled): [391, 679, 667, 192] in bins 12-20 / 20-40 / 40-100 / above 100.

Comparison with PR923 (for reference only, different programs/filters/readouts, not pooled): PR923 net rates were 0.0357 +- 0.0016 (1049 F158 60 s, 6 resultants) and 0.0056 +- 0.0003 (1084 F158 294 s, 16 resultants) per 10^6 pixel-s. The 1087 F146 28.46 s value above should be read against its own readout pattern (DROP_1_OF_2), not averaged with either.

## DQ flag recovery

JUMP_DET (bit 4; there is no cosmic-ray bit in Roman pixel DQ) is set on 224 of 2591 pooled kept real events (8.6%; per date 7.5% and 10.3%). DO_NOT_USE on the peak pixel: 151 events; OUTLIER peak: 0; PERSISTENCE peak: 0. As in PR923, a JUMP flag alone neither confirms nor excludes a sharp peak; jump-flagged pixels mostly show no sharp slope excess in these products.

## Per-detector rates

Pooled per-detector net rates (attached figure and tables.txt) have median 0.0459 per 10^6 pixel-s. The largest pooled rate is detector 17 at 0.2329 +- 0.0117 (465 real, 25 inverted over 4 exposures), but that pooled number hides a date split: detector 17 kept 404 real events on 2026-10-09 (168 and 236 in the two exposures, inverted 8 and 7) against 61 on 2026-11-03 (34 and 27, inverted 5 and 5) - a rate of about 0.41 per 10^6 pixel-s on the first date against about 0.05 on the second. Detector 17 alone contributes 343 of the 497-event real-kept difference between dates, so most (not all) of the 7.8-sigma date difference above is this one detector on one date, read as detector-state evolution (telegraph-like pixels not in the static maps, as with detector 1 in PR923), not a sky or cosmic-ray-flux change. The smallest pooled rate is detector 10 at -0.0240 +- 0.0126 (258 real, 303 inverted): detector 10 is negative on both dates, with inverted counts rivalling real counts and 55% of its kept real events jump-flagged, a symmetric sharp-fluctuation population like detector 10 in PR923. Detector-to-detector scatter must be judged against the per-detector errors in the table; the per-detector table, not any pooled mean, is the product to use for a single-detector number.

## Catalogue-row contamination

Across all 72 detector-exposures, 2225 of 267233 L4 catalogue rows (0.83%) lie within 2 px of a kept event, and 2264 (0.85%) within 5 px; the +50,+50 px shifted control gives 8 rows within 2 px (0.003%). Of the 2591 kept events in the catalogue subsample, 2223 have a catalogue row within 1 px. A catalogue-only search that does not veto single-pixel sharp events should expect of order 0.83% of its rows in these exposures to sit on a sharp residual event.

## Limitations and what was not done

- Not the incident cosmic-ray rate: the pipeline jump step removes most hit charge before these products; this census counts sig>=12 sharp slope residuals in the searched configuration only (F146, 28.46223 s, DROP_1_OF_2, 4 exposures). No full-release rate and no other filter or exposure time is claimed.
- Morphology: equal-brightness pairs/triples recover 0/40 by construction; the pair-like population is not bounded per detector here (PR923 bounded it at about 10% in its deep pilot only).
- Per-detector heterogeneity: pooled rates average over detector states in these 4 exposures; use the per-detector table.
- Epoch B is a different tile (about 3 degrees away), not a revisit of epoch A; date comparisons are detector-repeat comparisons, and any sky-density difference between tiles enters only through the pilot/inverted controls stated above.
- The cm^2/s reading assumes nominal 10 um pitch; files record angular pixel area only. Pixel-second rates need no assumption.
- Latent-image (persistence) test for single-date sky sources is not applicable: no sky source is claimed. Hot-pixel/static-seed exclusion via repeat exposures (4 per detector) was applied at pixel level instead. Known-object/Skydex position checks are likewise not applicable to a detector census; dedup against PR923 is by program/filter scope as stated at the top.
- Catalogue matching uses (x_psf, y_psf) only, within 2 and 5 px; aperture-footprint contamination beyond 5 px is not counted.

## Attachments

run_all.sh lists every step in order. detect_fast.py is the frozen PR923 detector (mirrored verbatim). 00_inventory.py builds the 1087 exposure inventory and frozen main sample from wcs headers; 03_pilot.py is the catalogue-star control; 07_planted.py is the injection test (CR shapes plus Moffat PSF arm); 11_census.py fetches L2 arrays by ASDF range reads and gates on load; 12_analyze.py builds exclusion unions and rates; 13_catrows.py does the catalogue test; 15_figs.py makes the figures; 16_make_entry.py regenerates this entry and tables.txt from the csv products (this file). tables.txt bundles headline, per-detector, per-detector-exposure, catalogue-row, pilot and planted tables with ### headers; per-detector-exposure npz tables are rebuilt by the census scripts and are not attached.
