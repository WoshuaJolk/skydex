---
id: jwst-nircam-fast-ramp-ir-flare-census
name: "Fast-cadence JWST NIRCam ramp census (10,563 pairs): globular-cluster CV IR flare and blank-sky upper limits"
short_description: "10,563-pair JWST NIRCam ramp census: 23.8σ ~130 s globular-cluster CV IR flare & < 219 deg⁻² day⁻¹ blank-sky limit"
subtitle: "334.3 clean ramp-hr (99.79% archive) · +0.19σ null closure · 56 Solar System movers strictly withheld pending MPC"
claim: "A 100% completion dichroic SW+LW matched-filter search across 10,563 disjoint public fast-cadence JWST NIRCam ramp pairs (334.29 clean ramp-hr, 0.013677 deg^2 day efficiency-weighted exposure) closes empirical cosmic-ray coincidence background to +0.19 sigma (30 observed vs. 29 +/- 5.4 live time-shifted nulls), detects a serendipitous ~130 s, 23.8-sigma simultaneous F115W+F277W infrared flare (7.7 mas SW-LW lock) on a globular-cluster Chandra cataclysmic variable alongside 8 blind recoveries of Terzan 5 CX5, and bounds unidentified blank-sky fast IR flashes below < 219.0 deg^-2 day^-1 (95% CL)."
claim_type: "new candidate and calibrated upper limit"
status: candidate
kind: jwst-fast-ir-flare-census
uat:
  - Cataclysmic variable stars
  - Infrared astronomy
  - Globular star clusters
  - Time domain astronomy
moving: false
discoverer: "Brian Jordan (@bcjordan)"
discovered_date: "2026-12-26"
viewer: figure
images:
  figure: findings/assets/jwst-nircam-fast-ramp-ir-flare-census/figure.webp
  figure_caption: "Left: Empirical background closure (+0.19σ) and flare census. Center: 79.5× deeper 95% CL fast-IR-flash upper limits. Right: Globular-cluster CV IR flare significance."
  crosshair: false
coords:
  ra_deg: 201.702715
  dec_deg: -47.462490
  epoch_mjd: 59794.05279
identifiers:
  - "JWST-NIRCAM-IRF-01"
  - "JWST program 1478"
summary_rows:
  - label: archive swept
    value: "10,563 pairs · 334.3 clean ramp-hr"
    dim: "99.79% of eligible public fast-cadence sidereal NIRCam imaging pairs"
  - label: null closure
    value: "30 CR coincidences vs. 29 ± 5.4 null"
    dim: "+0.19σ live shift=+2 background closure across 72.6M raw peaks"
  - label: new ir flare
    value: "23.8σ (~130 s) · 7.7 mas SW–LW lock"
    dim: "F277W AB 22.83 (21.2σ) + F115W AB 23.33 (10.8σ) on GC Chandra CV"
  - label: blank-sky limit
    value: "< 219.0 deg⁻² day⁻¹ (95% CL all-sky)"
    dim: "< 351.4 at |b| ≥ 20° · < 581.5 for field M/L/T dwarfs at |b| < 20° (79.5× deeper)"
reproduce:
  command: "python3 findings/code/jwst-nircam-fast-ramp-ir-flare-census/verify_finding.py"
  files:
    - path: findings/code/jwst-nircam-fast-ramp-ir-flare-census/verify_finding.py
      label: "Checks flare parameters, archive totals, and calibrated limits against released CSVs (standard library only)"
    - path: findings/code/jwst-nircam-fast-ramp-ir-flare-census/jwst_nircam_fast_ir_flare_candidate.csv
      label: "Measurements for the serendipitous globular-cluster CV simultaneous SW+LW infrared flare"
    - path: findings/code/jwst-nircam-fast-ramp-ir-flare-census/jwst_nircam_fast_ramp_rates_and_limits.csv
      label: "Full-archive 95% CL fast-IR-flash upper limits and aggregate ecliptic-latitude mover rate summary"
  repo: null
  data_inputs: "Research note and tables: https://doi.org/10.5281/zenodo.25773440. Public MAST JWST NIRCam uncal ramp files (RAPID, BRIGHT1, BRIGHT2)."
credit:
  observed_by: "NASA/ESA/CSA James Webb Space Telescope (NIRCam)"
  measured_by: "Brian Jordan (@bcjordan)"
  found_by: "Brian Jordan (@bcjordan)"
data:
  survey: "JWST NIRCam"
  release: "Public MAST fast-cadence NIRCam uncal archive (10,563 pairs)"
  usage_rules: "Public JWST archival imaging obtained from MAST."
known_check:
  date: "2026-12-26"
  sources:
    - "MAST Gaia DR3, ESA Gaia DR4, MAST TIC/2MASS/WISE, HEASARC Chandra CSC, 5XMM, eRASS1"
    - "Live Zenodo, DataCite, arXiv, and Skydex (2,292 findings)"
  result: "Zero prior reports of this fast NIRCam infrared flare in arXiv, Zenodo, DataCite, or Skydex. CDS SIMBAD and unauthenticated OpenAlex were unavailable on 2026-12-26. All 56 uncataloged moving Solar System objects from the same sweep are strictly excluded here pending MPC reporting."
reported_to: "Zenodo (doi:10.5281/zenodo.25773440). Not peer reviewed."
---

## Plain-language summary

James Webb's NIRCam camera takes rapid intermediate snapshots while building up every exposure, simultaneously in short- and long-wavelength infrared light. Searching 10,563 public exposure pairs catches a bright two-minute infrared flare from a compact binary star inside a globular cluster while showing that unidentified blank-sky fast infrared flashes are rarer than 219 per square degree per day.

## Introduction

Sub-minute to two-minute near-infrared transients have been largely unexplored at 23–25 AB magnitude because standard coadded mosaics average out brief impulses. Simultaneous NIRCam short-wavelength (SW) and long-wavelength (LW) dichroic ramp groups provide an intrinsic two-camera coincidence veto against cosmic rays and detector snowballs.

## Methods

Across all 10,563 eligible public `RAPID`/`BRIGHT1`/`BRIGHT2` (`FULL`, `NGROUPS >= 5`, `FINEGUIDE` sidereal) NIRCam pairs (334.29 clean ramp-hours; 99.79% of all 10,645 eligible sidereal pairs), we ran a frozen dual-channel PSF matched-filter (`SNR_joint >= 9`, `r_PSF >= 0.62`, SW–LW separation `<= 35 mas`) with a whole-frame field-star shift veto (`> 9.45 mas`) and live inline `shift = +2` time-shifted null tracking. All 320 surviving triggers underwent group-by-group SW+LW stamp and cumulative ramp visual inspection.

## Results

Empirical cosmic-ray coincidence background closes cleanly at +0.19 sigma (30 observed coincidences vs. 29 +/- 5.4 live null triggers). Nine compact-binary IR flares were detected across 2 unique globular-cluster X-ray sources: 8 blind recoveries of the known repeating Terzan 5 X-ray binary `CX5`, plus 1 serendipitous ~130 s, 23.78-sigma joint flare (`JWST-NIRCAM-IRF-01`, `F277W` AB 22.83 at 21.21 sigma, `F115W` AB 23.33 at 10.76 sigma, 7.7 mas SW–LW alignment, `r_PSF = 0.8965 / 0.9739`) coincident with a globular-cluster Chandra cataclysmic variable. Zero blank-sky fast IR flashes and zero isolated field M/L/T-dwarf flares were detected, setting 95% CL upper limits of < 219.0 deg⁻² day⁻¹ all-sky (< 351.4 at |b| >= 20 deg; < 581.5 for Galactic field M/L/T dwarfs).

## Discussion

This release intentionally excludes all 56 uncataloged faint Solar System moving objects detected in the same ramp sweep (held privately pending Minor Planet Center JWST code 274 submission; only aggregate ecliptic-latitude rates are tabulated in the companion CSV). Full tables and archive accounting appear at https://doi.org/10.5281/zenodo.25773440; follow-up high-cadence IR/X-ray monitoring of the globular-cluster CV will constrain flare recurrence and magnetic-reconnection vs. accretion-disk origins.
