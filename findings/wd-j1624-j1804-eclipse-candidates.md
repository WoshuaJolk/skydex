---
id: wd-j1624-j1804-eclipse-candidates
name: WD J1624-5024
batch_count: 2
short_description: Possible eclipses every 197 minutes in J1624 and a tentative 119-minute signal in J1804
claim: WD J1624−5024 shows a candidate eclipse every 197.0025 minutes, with four faint VISTA exposures across two predicted events. A 118.7127-minute period for WD J1804−5534 is tentative because twice that period also fits the Gaia timing.
claim_type: candidate
kind: eclipsing-binary
uat:
- White dwarf stars
- Eclipsing binary stars
moving: false
discoverer: Erich Hixson (@gostorm21)
discovered_date: '2026-12-23'
viewer: figure
images:
  cutout: null
  fov_arcsec: 36
  survey: auto
  figure: findings/assets/wd-j1624-j1804-eclipse-candidates/eclipses.webp
  figure_caption: TESS measurements folded at the proposed periods and Gaia detector readings during one fade in J1624 and two recoveries in J1804.
coords:
  ra_deg: 246.12844574365866
  dec_deg: -50.41628581844194
  epoch_mjd: null
identifiers:
- Gaia DR4 5935323264658790144
- Gaia DR4 6652222545516948096
- WDJ162430.88-502458.31
- WDJ180420.87-553457.30
summary_rows:
- label: WD J1624−5024
  value: 197.0025 minutes
  dim: The blind search recovered the period. VISTA saw two predicted events.
- label: Additional TESS data
  value: Adjusted p of 0.0375 or 0.0670 for J1624
  dim: Daily shifts and one common phase shift give different results across the same seven tests.
- label: WD J1804−5534
  value: 118.7127 minutes or twice as long
  dim: The original TESS sectors favor the shorter period. The 100-second dip is shorter than a 200-second exposure.
- label: Companion to J1804
  value: Unclassified
  dim: Infrared measurements disagree near a brighter neighbor 3.76 arcseconds away.
- label: Original search
  value: Five independent recoveries
  dim: Earlier reports are credited below. The original search record retains all eight targets.
viewer_data: {}
reproduce:
  command: python3 findings/code/wd-j1624-j1804-eclipse-candidates/reproduce.py
  files:
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/catalog.csv
    label: The two candidate systems, coordinates, fitted periods, uncertainties and caveats
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/README.md
    label: Methods, checks, prior reports, data credits and instructions for repeating the analysis
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/reproduce.py
    label: Verify the two catalog entries and original controls or refit all seven periodic signals
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/plot.py
    label: Recreate the main figure from the attached measurements
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/plan.md
    label: Retrospective control protocol fixed before resampling
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/search_sample.csv
    label: All eight original selections with roles and links to earlier reports
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/prior_checks.csv
    label: Catalog checks, search dates, earlier reports and nearby sources
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/gaia_classifier.csv
    label: Gaia DR4 variability classifier frequencies in cycles per day
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/simbad_refs.csv
    label: References from the SIMBAD IDIA mirror on 24 December 2026
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/refresh.py
    label: Repeat a subset of the catalog and literature queries in a new directory
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/gaia_fetch.py
    label: Parent ADQL query, membership check and optional Gaia archive retrieval
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/groups.txt
    label: Historical delivery groups indexed by sorted source identifier
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/gaia_screen.py
    label: Rebuild the two first-pass counts and 999 shifted-color trials
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/gaia_counts.csv
    label: Number of parent stars and number with at least eight usable visits
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/gaia_null.csv
    label: Original overlapping Gaia batches and 999 control surveys
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/gaia_uniform.csv
    label: Sensitivity to using one time mask per star
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/gaia_union.csv
    label: Number of supported events among stars with a qualifying G dip
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/gaia_followup.csv
    label: Gaia selections among follow-up targets for the paired control
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/benchmark.csv
    label: Original selection labels for the 88 known eclipsing systems
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/gaia_visits.csv
    label: All 577 Gaia visits to the seven original eclipse targets
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/decam.csv
    label: Two J1424 exposures from NOIRLab Source Catalog DR2 that disagree with the fitted timing
  - path: findings/assets/wd-j1624-j1804-eclipse-candidates/figure-3.webp
    label: Supplementary Figure 3 shows J1624 above and archival recovery evidence for the previously reported J1353 below
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/archive_images.csv
    label: Ten ESO observations including the four Figure 3 panels, timing offsets and aperture measurements
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/blind.py
    label: Search the 1–24 hour period range in real and shifted TESS light curves
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/blind_manifest.csv
    label: Original TESS cutout centers, target coordinates, sectors and frame counts
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/blind_trials.csv
    label: Blind period search outcomes for 59 stars over 100 rounds
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/check_tess.py
    label: Repeat the fixed-time measurements using public MAST images
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/tess_checks.csv
    label: Aperture settings and checks for 23 original and 18 additional target–sector pairs
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/extra_test.py
    label: Run 9,999 randomized timing trials for the additional sectors
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/extra_tests.csv
    label: All seven timing tests, raw and adjusted tail fractions
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/phase_test.py
    label: Shift all additional sectors together for each of the seven original targets
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/phase_shifts.csv
    label: Common-phase test with 8,192 trial phases per target and seven-target Holm correction
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/J1804_egress.csv
    label: Detector measurements on two clean recoveries for J1804
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/aliases.py
    label: Rank cycle counts compatible with those two recoveries
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/refit.py
    label: Fit an exposure-averaged eclipse model and estimate uncertainty in two ways
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/refits.csv
    label: Recomputed fits and both sources of formal uncertainty
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/seeds.csv
    label: Initial conditions and model keys for the seven systems
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/exposures.csv
    label: TESS exposure lengths and scatter by sector for the joint fits
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/J2013.csv
    label: Photometry in the original J2013 fitting windows before outlier rejection
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/J1804.csv
    label: Photometry in the original J1804 fitting windows before outlier rejection
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/J1624.csv
    label: Photometry in the original J1624 fitting windows before outlier rejection
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/J1424.csv
    label: Photometry in the original J1424 fitting windows before outlier rejection
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/J0947.csv
    label: Photometry in the original J0947 fitting windows before outlier rejection
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/J1353.csv
    label: Photometry in the original J1353 fitting windows before outlier rejection
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/J1121.csv
    label: Photometry in the original J1121 fitting windows before outlier rejection
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/infrared.py
    label: Recalculate J and Ks excesses from both photometric reductions
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/infrared_inputs.csv
    label: Stellar parameters, photometry, normalization settings and errors
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/model_colors.csv
    label: Five columns from the Montréal DA model grid for the color calculation
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/vista_images.csv
    label: ESO product identifiers for 14 usable VISTA images
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/irpsf.py
    label: Measure J2013 by fitting the stellar profiles
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/ringphot.py
    label: Measure J1804 using background apertures around the neighbor
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/gaia_J1804.tsv
    label: Gaia DR3 reference stars for J1804
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/gaia_J2013.tsv
    label: Gaia DR3 reference stars for J2013
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/ref_J1804.tsv
    label: VHS DR5 photometric reference field for J1804
  - path: findings/code/wd-j1624-j1804-eclipse-candidates/ref_J2013.tsv
    label: VHS DR5 photometric reference field for J2013
  repo: null
  data_inputs: Gaia DR4 epoch and detector photometry, NASA TESS SPOC full-frame images via MAST TESScut, ATLAS cyan images, ESO VISTA and VST images, VHS DR5, NOIRLab Source Catalog DR2 and Montréal white dwarf models
credit:
  observed_by: ESA Gaia, NASA TESS, ATLAS, ESO VISTA and VST (179.A-2010, 179.B-2002, 198.B-2004, 177.D-3023) and the Dark Energy Camera
  measured_by: Gaia DPAC and the NOIRLab Source Catalog provided survey photometry. We measured TESS, ATLAS, VISTA and VST images and compared infrared photometry with VHS DR5.
  found_by: Erich Hixson (@gostorm21) used Claude (Anthropic) for the search and initial analysis and Codex (OpenAI) to remeasure signals, run controls and check the fits.
data:
  survey: Gaia, TESS, ATLAS, VISTA, VST, Dark Energy Camera
  release: Gaia DR4, TESS SPOC, VHS DR5, NOIRLab Source Catalog DR2
  usage_rules: Public data. This work has made use of data from the ESA mission Gaia, processed by the Gaia Data Processing and Analysis Consortium, with access via ESA and Gaia@AIP.
known_check:
  date: '2026-12-27'
  sources:
  - Skydex entries, follow-ups and pull requests
  - Gaia DR4 variability and orbit tables
  - TESS eclipsing binary catalog
  - NED and ALeRCE
  - NASA Exoplanet Archive and ExoFOP
  - OpenAlex, arXiv, Zenodo and DataCite
  - partial VizieR coverage
  - the 18 October 2026 VSX snapshot via Harvard VizieR
  - archived VSX and SIMBAD IDIA checks from 24 December
  result: We found no earlier eclipse-period report for J1624 or J1804 in the sources checked. J1804 appears in a pulsation sample. Five other periods have earlier public reports and are credited as independent recoveries. Live SIMBAD and VSX queries failed on 27 December. Harvard’s 18 October VSX snapshot returned no match within 30 arcseconds. Coverage remains incomplete.
reported_to: not yet
---

## Plain-language summary

WD J1624−5024 appears to fade for six minutes every three hours and 17 minutes. A second white dwarf, WD J1804−5534, may fade every two hours, but we are less sure how often the dip repeats.

## Introduction

We searched Gaia for brief dips that could occur when a companion passes in front of a white dwarf. Our search also independently recovered five periods already reported on Skydex for [J2013 by Wentao Li](https://skydex.org/white-dwarfs-eclipsed-by-likely-brown-dwarfs), [J1424, J0947 and J1121 by Li, Samir Mohammad and Mithil Salunkhe](https://skydex.org/white-dwarfs-gaia-caught-switching-off), and [J1353 by Danielius Stasiulis](https://skydex.org/sixteen-white-dwarfs-eclipsed-gaia-decam-tess).

## Methods

Two passes through 193,651 Gaia DR4 white dwarf candidates flagged 38 of 88 known eclipsing systems, regardless of period recovery. We fitted Gaia and TESS measurements, searched 59 TESS targets without supplying periods and tested all seven original predictions in 18 additional target–sector pairs. Both automated screens flagged 17 of 59 selected stars and 40 of 5,841 scrambled trials (0.685%), leaving overall contamination unknown because the trials omit manual selection and the second Gaia pass that identified J1624.

## Results

The blind search recovered J1624’s period, and four VISTA exposures show it faint at two predicted eclipses in 2011 and 2015. TESS sector 39 supports J1624’s predicted timing while sector 12 shows no deficit. For the previously reported J1353, the lower right panel of supplementary Figure 3 shows little light, and a VST exposure that began 5.48 minutes later measured 79% of the reference flux.

| Candidate | Gaia DR4 source ID | Period (days) | Mid-eclipse (BJD TDB) | Width (min) | Model depth |
|:--|:--|--:|--:|--:|--:|
| WD J1624−5024 | 5935323264658790144 | 0.1368073114(84) | 2460483.805167(92) | 6.30 ± 0.47 | 96% |
| WD J1804−5534 | 6652222545516948096 | 0.0824393893(29) | 2459067.896549(58) | 1.67 ± 0.14 | 38% |

*Parentheses give formal errors in the last digits for the chosen period, and widths are measured at half depth.*

## Discussion

With Holm correction across all seven periods, the extra TESS evidence for J1624 depends on whether we shift each day separately (p = 0.0375) or keep one phase shift across nights (p = 0.0670). For J1804 the blind search favored 0.83935 days, inconsistent with two Gaia recoveries whose spacing allows both 118.71 and 237.43 minutes. The additional TESS data are inconclusive (p = 0.285 and 0.218), so fast imaging that separates J1804 from its brighter neighbor over consecutive predicted dips could resolve the 100-second event and distinguish the periods.
