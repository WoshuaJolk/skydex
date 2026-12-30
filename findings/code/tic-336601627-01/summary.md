---
id: tic-336601627-01
name: "TIC 336601627.01"
short_description: "A 1.79 R⊕ super-Earth candidate around a bright K dwarf every 1.4817 days, independently seen in Sector 109"
claim: "Likely Planet, NOT statistically validated (TRICERATOPS FPP 0.0455, NFPP 0.000; validation needs < 0.015 and high-resolution imaging). A 444 ppm dip on TIC 336601627 repeats in custom TESSCut Sector 109 at 462 ± 67 ppm (all 14 events; 363 ± 70 ppm / 5.2σ excluding discrepant Cycle 1966), with five-sector period 1.4817070 d."
claim_type: "new discovery"
status: candidate
kind: exoplanet-candidate
uat: ["Exoplanets", "Transit photometry", "K dwarf stars", "Super Earths"]
moving: false
discoverer: "Saurabh Prakash (@lightninGod100)"
discovered_date: "2026-12-29"
viewer: data-plot
images:
  cutout: null
  cutout_label: null
  fov_arcsec: 120
  survey: auto
  blink_surveys: ["dss2", "ps1"]
  scale_label: null
  figure: findings/assets/tic-336601627-01/transit.webp
  figure_caption: "All sectors folded in six-minute bins. Orange shows the cadence-integrated fit. Residuals are below."
coords:
  ra_deg: 50.04365057
  dec_deg: 6.19731976
  epoch_mjd: 57936.375
identifiers: ["TIC 336601627", "Gaia DR4 9404436485534848", "2MASS J03201055+0611507"]
summary_rows:
  - label: Period
    value: "1.4817070 ± 0.0000018 d"
    dim: "Midpoint BTJD 2893.57004 ± 0.00118"
  - label: Hunt
    value: "444 ppm"
    dim: "1.79 R⊕ if unblended"
  - label: Unseen Sector 109
    value: "462 ± 67 ppm (363 ± 70 excl. cyc 1966)"
    dim: "custom TESSCut (uncorrected for G=11.95 neighbor at 28.7″)"
  - label: Duration
    value: "1.60 h"
    dim: "Impact parameter 0.49 ± 0.06 (formal; 0.32–0.62 w/ ρ★)"
  - label: Status
    value: "Likely Planet, NOT statistically validated"
    dim: "FPP 0.0455 ± 0.0031"
viewer_data:
  export_pill: "TIC 336601627.01 · 1.4817 d · planet candidate"
  plot:
    mode: phase
    title: "TIC 336601627.01 · five TESS sectors"
    x_label: "Hours from mid-transit"
    y_label: "Relative flux (ppm)"
    x_min: -2.5
    x_max: 2.5
    y_min: -1000
    y_max: 500
    y_ref: 0
    legend_pos: bottom-left
    series:
      - label: "TESS in 6 min bins"
        color: "#017b84"
        style: points
        points:
          - [-2.45, -106.46, 119.98]
          - [-2.35, 82.04, 124.9]
          - [-2.25, 134.27, 127.22]
          - [-2.15, 67.61, 126.47]
          - [-2.05, 231.22, 121.17]
          - [-1.95, 26.21, 120.95]
          - [-1.85, 294.81, 130.08]
          - [-1.75, 86.14, 128.78]
          - [-1.65, 161.7, 127.04]
          - [-1.55, 159.53, 121.17]
          - [-1.45, -207.01, 120.95]
          - [-1.35, -23.15, 130.08]
          - [-1.25, 101.91, 128.38]
          - [-1.15, 41.24, 127.04]
          - [-1.05, -33.87, 121.17]
          - [-0.95, -118.81, 120.95]
          - [-0.85, -15.4, 125.37]
          - [-0.75, -288.53, 127.8]
          - [-0.65, -360.37, 125.91]
          - [-0.55, -470.5, 120.2]
          - [-0.45, -539.58, 120.46]
          - [-0.35, -457.65, 124.29]
          - [-0.25, -428.42, 127.22]
          - [-0.15, -571.8, 125.91]
          - [-0.05, -437.74, 120.2]
          - [0.05, -598.27, 120.46]
          - [0.15, -502.66, 124.29]
          - [0.25, -406.86, 127.22]
          - [0.35, -738.96, 125.91]
          - [0.45, -317.81, 120.75]
          - [0.55, -507.59, 120.46]
          - [0.65, -244.56, 125.52]
          - [0.75, -215.67, 127.22]
          - [0.85, -57.17, 125.91]
          - [0.95, 103.84, 120.2]
          - [1.05, -35.8, 121.01]
          - [1.15, 23.34, 124.29]
          - [1.25, -34.23, 127.22]
          - [1.35, -69.89, 125.91]
          - [1.45, 114.85, 120.2]
          - [1.55, 62.01, 120.46]
          - [1.65, -100.92, 124.29]
          - [1.75, -23.85, 127.22]
          - [1.85, -187.72, 125.91]
          - [1.95, -130.35, 120.2]
          - [2.05, -111.54, 120.46]
          - [2.15, -139.54, 124.29]
          - [2.25, 41.93, 127.87]
          - [2.35, -55.93, 125.91]
          - [2.45, -77.77, 120.2]
      - label: "Integrated model"
        color: "#bb4920"
        style: line
        points:
          - [-2.45, 0.0]
          - [-2.35, 0.0]
          - [-2.25, 0.0]
          - [-2.15, 0.0]
          - [-2.05, 0.0]
          - [-1.95, 0.0]
          - [-1.85, 0.0]
          - [-1.75, 0.0]
          - [-1.65, 0.0]
          - [-1.55, 0.0]
          - [-1.45, 0.0]
          - [-1.35, 0.0]
          - [-1.25, 0.0]
          - [-1.15, 0.0]
          - [-1.05, -1.05]
          - [-0.95, -10.44]
          - [-0.85, -38.41]
          - [-0.75, -247.27]
          - [-0.65, -389.21]
          - [-0.55, -440.95]
          - [-0.45, -471.97]
          - [-0.35, -490.85]
          - [-0.25, -503.5]
          - [-0.15, -511.6]
          - [-0.05, -515.11]
          - [0.05, -515.04]
          - [0.15, -511.33]
          - [0.25, -504.12]
          - [0.35, -491.13]
          - [0.45, -470.73]
          - [0.55, -438.44]
          - [0.65, -383.02]
          - [0.75, -256.16]
          - [0.85, -30.2]
          - [0.95, -8.72]
          - [1.05, -0.64]
          - [1.15, 0.0]
          - [1.25, 0.0]
          - [1.35, 0.0]
          - [1.45, 0.0]
          - [1.55, 0.0]
          - [1.65, 0.0]
          - [1.75, 0.0]
          - [1.85, 0.0]
          - [1.95, 0.0]
          - [2.05, 0.0]
          - [2.15, 0.0]
          - [2.25, 0.0]
          - [2.35, 0.0]
          - [2.45, 0.0]
reproduce:
  command: "python3 findings/code/tic-336601627-01/verify_336601627.py"
  files:
    - path: findings/code/tic-336601627-01/verify_336601627.py
      label: Offline verification
    - path: findings/code/tic-336601627-01/notes.md
      label: Methods and prior searches
    - path: findings/code/tic-336601627-01/forecast.csv
      label: All 2027 transit midpoints in BJD TDB
credit:
  observed_by: "NASA TESS Mission / ESA Gaia"
  measured_by: "Saurabh Prakash (@lightninGod100)"
  found_by: "Saurabh Prakash (@lightninGod100)"
data:
  survey: "TESS and Gaia"
  release: "TESS Sectors 4, 31, 70, 71, 109 and Gaia DR3/DR4"
  usage_rules: "Public MAST, ExoFOP and Gaia Archive products"
known_check:
  date: "2026-12-30"
  sources: ["Skydex (live GitHub)", "ExoFOP-TESS", "NASA Exoplanet Archive", "VizieR VSX (CfA mirror)", "Zenodo", "DataCite", "OpenAlex", "arXiv"]
  result: "No prior candidate match identified (Gaia ID appears once in Skydex as a comparison star; NED lists the target star and ZTF has a bright-star artifact 13″ away). SIMBAD (404) and ADS full text (401) unreachable."
reported_to: "not yet"
---

## Plain-language summary

Every 1.4817 days, the bright K dwarf TIC 336601627 dims by about 444 parts per million. A planet roughly 1.79 times Earth's radius could explain the dip. A star too close to resolve could also host it.

## Introduction

We found this signal in TESS-SPOC Sectors 4, 31, 70 and 71. We reserved a separate test for Sector 109, which the search never used. No SPOC light curve appeared for that sector in the MAST inventory, so we extracted custom TESSCut photometry.

## Methods

We fixed the timing from the hunt before measuring Sector 109. Only then did we fit a circular transit to all five sectors with finite exposure times, limb darkening and separate flux offsets. The TIC v8.2 stellar parameters and absence of unresolved dilution are assumptions.

## Results

![Five-sector folded transit and residuals](assets/tic-336601627-01/transit.webp)

In custom TESSCut photometry of unseen Sector 109 (no crowding correction for the G = 11.95 neighbor 28.7″ away, TIC contamination ratio 0.39), all 14 events give **462 ± 67 ppm** (6.8σ unrounded, 6.9σ rounded; sector-agreement χ² = 0.38). One discrepant event (Cycle 1966, BTJD 4324.90, 1752 ± 252 ppm) inflates that depth; excluding it leaves **363 ± 70 ppm (5.2σ across 13 events; χ² = 2.37)**. These are local box statistics.

Odd and even hunt depths are 473 ± 53 and 478 ± 54 ppm (combined fixed-ephemeris hunt depth 476 ± 38 ppm, versus 444 ppm from the initial BLS search and 499 ppm in the TRICERATOPS shape input). At exact phase 0.5 we measure 29 ± 39 ppm (66 ± 39 ppm, 1.7σ with the same local baseline used for primary transits); the strongest off-primary dip reaches 1.7σ.

![Depths and secondary scan](assets/tic-336601627-01/checks.webp)

The joint period is 1.4817070 ± 0.0000018 d, duration 1.60 h, and impact parameter 0.49 ± 0.06 (formal; 0.32–0.62 allowing for stellar density uncertainty). The joint radius is **1.81 ± 0.15 R⊕** (**1.77 R⊕** excluding S109 Cycle 1966).

Five difference images place the dip 0.4 ± 1.9″ east and -0.2 ± 1.7″ north of the target, ruling out the bright G = 11.95 Gaia DR4 neighbor 28.7″ away as the transit source.

![Five difference-image centroids and Gaia field](assets/tic-336601627-01/field.webp)

## Discussion

**Likely Planet, NOT statistically validated.** Without a contrast curve, TRICERATOPS gives FPP 0.0455 ± 0.0031 and NFPP 0.000. Validation requires FPP below 0.015 and NFPP below 0.001. High-resolution imaging could constrain the unresolved companion scenario. Follow-up observers should monitor both bright stars (TIC 336601627 and the G = 11.95 neighbor 28.7″ away) and obtain baseline on either side of the transit.

### Selected 2027 midpoints

| TDB date | Cycle | BJD TDB | Formal 1σ (min) |
|---|---:|---:|---:|
| 2027-01-02 | 1022 | 2461407.874603 | 2.5 |
| 2027-03-05 | 1064 | 2461470.106298 | 2.6 |
| 2027-05-06 | 1106 | 2461532.337992 | 2.6 |
| 2027-07-08 | 1148 | 2461594.569687 | 2.7 |
| 2027-09-08 | 1190 | 2461656.801381 | 2.8 |
| 2027-11-09 | 1232 | 2461719.033076 | 2.9 |

Convert to observatory UTC and check visibility before scheduling. The accompanying table includes all 246 predictions.

Saurabh Prakash · Independent Researcher · GitHub @lightninGod100
