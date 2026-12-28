---
id: gaia-dr4-quasar-dipole-survey-calibration-null
name: "Blinded Gaia DR4 Quasar Dipole and a Same-Sky Survey Audit: No Excess over the Kinematic Dipole Once Survey-to-Survey Calibration Is Measured"
short_description: "Quasar and radio-source counts show no extra lopsidedness once the surveys' own disagreements are measured"
claim: "Null result: a blinded, pre-registered Gaia DR4 quasar dipole (R = 1.7 ± 1.7 times kinematic at |b| > 40°) and a joint fit of NVSS, RACS-low, LoTSS-DR2, CatWISE and Gaia DR4 show no excess over the CMB-kinematic dipole (p = 0.80) once survey-specific count dipoles of about 1.4 × 10^-2 per component, measured from survey pairs on identical sky, are included; without them the excess is 3.1σ."
claim_type: null-result
kind: cosmological-systematics
uat:
  - Cosmological principle
  - Cosmic anisotropy
  - Quasars
  - Extragalactic radio sources
moving: false

discoverer: "Harsha Adhikary (@Brukrish2006)"
discovered_date: "2026-12-24"

viewer: figure

images:
  cutout: null
  cutout_label: null
  fov_arcsec: null
  survey: auto
  blink_surveys: []
  scale_label: null
  figure: "findings/assets/gaia-dr4-quasar-dipole-survey-calibration-null/figure.webp"
  figure_caption: "(a) χ² of count-dipole differences of survey pairs on identical sky. (b) Joint-fit excess without (grey) and with (black) that scatter."

coords:
  ra_deg: null
  dec_deg: null
  epoch_mjd: null

identifiers:
  - Gaia DR4 QsoCandidates
  - Gaia-CRF4
  - Quaia (G < 20)
  - CatWISE2020 AGN (Secrest et al. 2021, 2022)
  - NVSS
  - RACS-low DR1, RACS-mid, RACS-high
  - LoTSS-DR2
  - DESI DR1 QSO LSS v1.5

summary_rows:
  - label: Gaia DR4 clean dipole (|b| > 40°)
    value: "(12.1 ± 6.5) × 10^-3"
    dim: "R = 1.7 ± 1.7 × kinematic"
  - label: Same-sky scatter, radio surveys
    value: "13.9 × 10^-3 per component"
    dim: "84th percentile 22.2 × 10^-3"
  - label: Joint fit, mock errors only
    value: "r = 0: p = 0.002"
    dim: "3.1σ"
  - label: Joint fit, measured scatter (pre-registered)
    value: "r = 0: p = 0.80"
    dim: "speed 998 ± 725 km/s"
  - label: RACS-mid minus NVSS, identical cells
    value: "25″: +4.2 ± 3.1 × 10^-3"
    dim: "native: +21.5 ± 4.3 × 10^-3"
  - label: Galaxy-like sources in DR4 CRF list
    value: "82,191"
    dim: "map correlation 9.8σ"

viewer_data: {}

reproduce:
  command: "python3 week12/w12_CD.py  # in the pinned repository, after weeks 1-11 (see its README)"
  files:
    - path: findings/code/gaia-dr4-quasar-dipole-survey-calibration-null/dipole_report.pdf
      label: Full 8-page report (methods, tables, figures, references)
    - path: findings/code/gaia-dr4-quasar-dipole-survey-calibration-null/final_joint_fit.json
      label: Same-sky pair differences, calibration widths and final joint fits
  repo: "https://github.com/Brukrish2006/Gaia-DR4-Quasar-Dipole/tree/8f08dedd4fe858ef926cbc926e9948d1d5a07aff"
  data_inputs: "Gaia ESA archive TAP (gaiadr4.qso_candidates, gaia_source, galaxy candidates); Quaia (Zenodo 10403370); CatWISE, NVSS and RACS-low samples (Zenodo 8303800, 6784602); CASDA TAP AS110.racs_mid_sources_v01, racs_high_sources_v01, racs_mid_25arcsec_sources_v01; LoTSS-DR2; SDSS DR16Q; DESI DR1 LSS v1.5"

credit:
  observed_by: "Gaia (ESA), WISE, VLA (NVSS), ASKAP (RACS), LOFAR (LoTSS), SDSS and DESI public data"
  measured_by: "Harsha Adhikary; analysis code written with help from an AI assistant (Claude, Anthropic)"
  found_by: "Harsha Adhikary (@Brukrish2006)"

data:
  survey: "Gaia DR4, Quaia, CatWISE2020, NVSS, RACS-low/mid/high, LoTSS-DR2, SDSS DR16Q, DESI DR1"
  release: "Gaia DR4 (December 2026)"
  usage_rules: "All inputs public; no images republished"

known_check:
  date: "2026-12-27"
  sources:
    - "Skydex findings (keyword search of all entries, 27 Dec 2026)"
    - "Web and arXiv literature search (23 Dec 2026)"
  result: "No earlier entry reports RACS-mid's resolution origin, same-sky count-dipole differences between surveys, or the DR4 galaxy-like contaminant group. Related: spherex-dr1-lotss-dr3-racs-cosmic-dipole-verdict (no violation above 5σ from other data) and gaia-crf4-m31-m33-massive-stars (a different CRF4 contaminant). Two earlier Gaia DR4 dipole entries were withdrawn on 17 Dec 2026."

reported_to: "not yet"
---

## Plain-language summary
Several surveys report that distant quasars and radio galaxies are more lopsided across the sky than our motion explains, which would be a crack in the standard cosmological model. Using Gaia DR4 quasars and five other surveys, we find that independent surveys of the same patch of sky disagree with each other by about as much as the claimed excess, and once that is counted the excess disappears.

## Introduction
Our motion relative to the CMB should give number counts a dipole of a few × 10^-3, but CatWISE and radio surveys report two to four times that. We asked whether Gaia DR4 confirms the excess, and whether the surveys' errors are shared or specific to each survey.

## Methods
We measured the dipole of 734,538 Gaia-CRF4 quasars with G < 20 matched to Quaia, with the direction blinded and every cut pre-registered (13 git tags in the repository), using a Poisson fit with B-spline cleaning templates and jackknife errors. Lognormal mocks give pull spreads of 0.94–1.13 for every survey. We then compared count dipoles of survey pairs on identical HEALPix cells, and fitted all surveys jointly with a K-scaled velocity, a shared additive dipole and a survey-specific calibration dipole whose width is measured from those pairs.

## Results
At |b| > 40° the Gaia DR4 dipole is (12.1 ± 6.5) × 10^-3, or R = 1.7 ± 1.7 times the kinematic value. Four of six same-sky pairs disagree at p < 0.004, giving a radio scatter of 13.9 × 10^-3 per component. Without it the joint fit shows a 3.1σ excess (p = 0.002); with it, as pre-registered, none (p = 0.80; K-scaled speed 998 ± 725 km/s). RACS-mid's large dipole comes from the varying resolution of its native catalogue: its 25″ catalogue agrees with NVSS. DR4's full CRF list also contains 82,191 galaxy-like sources outside Quaia whose map follows the DR4 galaxy map at 9.8σ; CatWISE shows no such leakage, while NVSS and RACS do (5–6σ).

## Discussion
This is a bounded null: an intrinsic matter dipole of about 1 × 10^-2 is neither claimed nor excluded, because survey calibration rather than statistics now limits the test. The calibration widths rest on five radio pairs and one CatWISE–Gaia pair treated as independent, and the pre-registered fit uses their 84th-percentile values; a fit at the maximum-likelihood widths has not been run. The decisive next check is why NVSS, RACS-low and RACS-high still disagree on identical cells. The attached report gives full methods and tables, and the pinned repository holds the code, pre-registrations and results.
