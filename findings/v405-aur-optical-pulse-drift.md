---
id: v405-aur-optical-pulse-drift
name: V405 Aur
short_description: "A magnetic white dwarf's 2022 flashes arrived 23 seconds early. Two telescopes trace the changing rhythm."
claim: "TESS times the double-peaked optical pulse of V405 Aur 23.18 ± 0.52 s early in sector 59 relative to a constant period connecting sectors 19 and 73. Independent ZTF photometry supports the same pulse count and positive period drift."
claim_type: confirmation
kind: Intermediate polar optical timing
uat: [407, 203, 1629]
moving: false
discoverer: "@uson1x"
discovered_date: "2026-12-26"
viewer: figure
images:
  cutout: null
  fov_arcsec: 54
  survey: ps1
  figure: findings/assets/v405-aur-optical-pulse-drift/pulse.webp
  figure_caption: "Top, pulse timing against a 272.72796768 s reference. Blue dashes extrapolate the three-sector interpolation. Orange points are independent ZTF seasonal fits. Below, ground-based brightness peaks near the TESS prediction at phase zero."
coords:
  ra_deg: 89.497055775
  dec_deg: 53.895812685
  epoch_mjd: null
identifiers:
  - V0405 Aur
  - TIC 53180626
  - RX J0558.0+5353
summary_rows:
  - label: Sector 59
    value: "23.18 ± 0.52 s early"
  - label: TESS equivalent drift
    value: "+0.260 ± 0.006 ms/yr"
    dim: "full cycle, internal"
  - label: ZTF equivalent drift
    value: "+0.202 ms/yr"
    dim: "95% interval +0.129 to +0.262"
  - label: ZTF lag
    value: "+1.5 ± 3.3 s"
    dim: "relative to TESS"
reproduce:
  command: "python3 findings/code/v405-aur-optical-pulse-drift/analyze.py"
  files:
    - path: findings/code/v405-aur-optical-pulse-drift/README.md
      label: Timing formula, controls, prior work and archive credits
    - path: findings/code/v405-aur-optical-pulse-drift/analyze.py
      label: Rebuild all tables and the figure
    - path: findings/code/v405-aur-optical-pulse-drift/timing.py
      label: Archive retrieval and TESS pulse timing
    - path: findings/code/v405-aur-optical-pulse-drift/ground.py
      label: ZTF period search, cycle counts and night bootstrap
    - path: findings/code/v405-aur-optical-pulse-drift/diagnostics.py
      label: Seasonal and folded pulse diagnostics
    - path: findings/code/v405-aur-optical-pulse-drift/exposures.csv
      label: ZTF exposure and object IDs
    - path: findings/code/v405-aur-optical-pulse-drift/tess.csv
      label: TESS pulse times and slopes
    - path: findings/code/v405-aur-optical-pulse-drift/checks.csv
      label: TESS alternative fits
    - path: findings/code/v405-aur-optical-pulse-drift/cadence.csv
      label: Short-cadence alias check
    - path: findings/code/v405-aur-optical-pulse-drift/models.csv
      label: ZTF comparison of published and fitted timing laws
    - path: findings/code/v405-aur-optical-pulse-drift/paths.csv
      label: All 625 cycle-count tests
    - path: findings/code/v405-aur-optical-pulse-drift/seasons.csv
      label: Independent ZTF seasonal phases
    - path: findings/code/v405-aur-optical-pulse-drift/summary.json
      label: Fit coefficients and bootstrap intervals
  data_inputs: "Public SPOC light curves for TIC 53180626, sectors 19/59/73 at 120 s and 59 at 20 s. Public IRSA ZTF light curves within 3.6 arcsec, 2018–2025."
credit:
  observed_by: "NASA TESS and the Zwicky Transient Facility at Palomar Observatory"
  measured_by: "@uson1x with OpenAI Codex for archive queries, analysis, verification and writing"
  found_by: "@uson1x with OpenAI Codex. Thomas Karlsson previously reported the increase."
data:
  survey: "TESS SPOC via MAST and ZTF via NASA/IPAC IRSA"
  release: "Sectors 19, 59 and 73 and 1,414 public ZTF observations through September 2025"
  usage_rules: "Public light curves. Data credits, archive DOIs and the ZTF acknowledgment reference are in the attached README."
known_check:
  date: "2026-12-26"
  sources:
    - "Skydex index, NASA intermediate-polar catalog, HEASARC AAVSOVSX, ExoFOP TIC 53180626"
    - "arXiv, OpenAlex and Zenodo using V405 Aur, RX J0558.0+5353, TIC and Gaia IDs and the coordinates"
    - "Breus et al. (2013), Breus (2023), Karlsson (2024), McCrone & Maitra (2026), Kepler et al. (2026)"
  result: "Known variable and previously reported period increase. We found no corresponding Skydex timing entry. This confirms the optical drift with a new three-sector timing measurement and independent ZTF test. SIMBAD and the direct VSX service failed. HEASARC recovered V0405 Aur."
reported_to: "not yet"
---

## Plain-language summary

V405 Aur contains a magnetic white dwarf that produces two bright flashes during each nine-minute turn. A clock set by the 2019 and 2023 measurements predicts the 2022 flashes 23 seconds too late, and a ground-based survey independently traces the changing rhythm.

## Introduction

[Breus et al.](https://arxiv.org/abs/1306.4665) proposed several explanations for earlier timing changes, and [Thomas Karlsson](https://mintaka.aavso.org/v405-aur) reported a period increase in 2024. We tested how well a timing curve measured entirely from TESS predicts the optical pulses recorded by the Zwicky Transient Facility (ZTF).

## Methods

We fitted four spin harmonics with local brightness trends to 120 s TESS aperture photometry and timed the strongest component, which repeats twice per rotation. We checked the 120 s cadence aliases against simultaneous 20 s observations, removed individual days to estimate uncertainties and tested 625 possible pulse counts across the two gaps. We independently searched 1,414 ZTF g and r exposures from 2018 to 2025 for a changing period, resampling whole nights for uncertainty estimates.

## Results

The middle TESS measurement lies 23.18 ± 0.52 s ahead of the straight line between the outer two, corresponding to a full-cycle period increase of 0.260 ± 0.006 ms per year under quadratic interpolation. ZTF alone gives +0.202 ms per year with a 95% bootstrap interval of +0.129 to +0.262, and its pulses lag the TESS prediction by only 1.5 ± 3.3 s. The preferred pulse count removes 9.90% of the ZTF variance after seasonal offsets, compared with at most 1.91% for any tested alternative.

| TESS sector | Mean BJD TDB | Pulse residual (s) |
|---|---:|---:|
| 19 | 2458828.639 | −29.52 ± 0.45 |
| 59 | 2459924.101 | −0.41 ± 0.37 |
| 73 | 2460299.509 | +40.69 ± 0.47 |

Residuals use a 272.72796768 s reference interval starting at BJD TDB 2459500.002.

## Discussion

Three TESS epochs determine a quadratic exactly, and the quoted TESS errors are internal. Fitting sector halves gives +0.250 to +0.269 ms per year, while changes in where the accreting gas shines could mimic a change in rotation. Simultaneous optical photometry, circular polarimetry and X-ray timing could test whether the same drift follows the magnetic poles.
