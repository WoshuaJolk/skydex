---
id: fg-gruis-white-dwarf
name: "FG Gruis: most likely a white dwarf, eclipsed every 10.6 hours"
short_description: "A star filed as a pulsating giant is a small orange star hiding a white dwarf every 10.6 hours"
claim: >-
  FG Gruis (Gaia DR4 6536023029951556480), listed as an RR Lyrae star, is a 0.70-solar-mass K dwarf 114 pc away.
  Its unseen partner is a white dwarf candidate of 0.95 (0.87 to 1.03, 90%) solar masses, eclipsed every 0.44253 days,
  from Gaia DR4 velocities and low-resolution spectra, TESS and GALEX. The light lost in eclipse is blue, and its red part faded
  from 3.3% in 2020 to 1.4% in 2026.
claim_type: characterization
kind: white-dwarf
uat:
  - Eclipsing binary stars
  - White dwarf stars
  - Compact binary stars
  - Ultraviolet photometry
moving: false

discoverer: "Swaroop (@ohrwas)"
discovered_date: "2027-01-01"

viewer: data-plot

images:
  cutout: null
  fov_arcsec: 60
  survey: auto

coords:
  ra_deg: 350.92750
  dec_deg: -41.95680

identifiers:
  - FG Gru
  - Gaia DR4 6536023029951556480
  - Gaia DR3 6536023029951556480
  - TIC 389752027
  - ASAS J232342-4157.4
  - 2MASS J23234254-4157241
  - GALEX J232342.5-415724
  - 1eRASS J232342.6-415721

summary_rows:
  - label: period
    value: "0.4425306 d (10.62 h)"
    dim: "from eclipses in eight TESS sectors, 2018 to 2026"
  - label: velocity swing
    value: "187 ± 5 km/s"
    dim: "40 Gaia visits; 192 to 194 km/s from the raw spectra"
  - label: partner mass
    value: "0.95 (0.87 to 1.03) solar masses"
    dim: "for a 0.70 ± 0.05 solar-mass star, tilt 79 deg"
  - label: light below 405 nm lost in eclipse
    value: "16 to 24%"
    dim: "relative to 540 nm, mean of three Gaia visits"
  - label: eclipse depth in TESS
    value: "3.3% (2020) to 1.4% (2026)"

reproduce:
  command: "sh run_all.sh"
  files:
    - path: findings/code/fg-gruis-white-dwarf/chart.csv
      label: The numbers in the chart
  repo: "https://github.com/ohrwas/fg-gruis/tree/1f86eae64046ff86d71fd71cbe30ae870325b6cd"
  data_inputs: "Gaia DR4 epoch velocities, RVS and BP spectra; TESS full-frame images, sectors 2, 28, 29, 68, 69, 96, 105 and 106; GALEX J232342.5-415724"

credit:
  observed_by: "ESA Gaia; NASA TESS; NASA GALEX; eROSITA"
  measured_by: "Gaia DPAC; TESSCut (Brasseur et al. 2019); GALEX GR6+7 (Bianchi et al. 2017); eRASS1 (Merloni et al. 2024); white dwarf models of Bergeron and collaborators, as shipped in WDPhotTools"
  found_by: "Swaroop. Claude (Anthropic) was responsible for the analysis."

data:
  survey: "Gaia, TESS, GALEX"
  release: "Gaia DR4; TESS full-frame images through sector 106; GALEX GR6+7"
  usage_rules: "Public archival data"

known_check:
  date: "2027-01-01"
  sources:
    - NASA ADS full text (by hand, three names)
    - VSX and ASAS
    - SIMBAD (mirror)
    - Gaia DR3 and DR4 variable and orbit tables
    - Green et al. 2023 (TESS ellipsoidal stars)
    - TESS eclipsing binary catalogs (Prsa et al. 2022, Kostov et al. 2025)
    - Gomel et al. 2023 (compact partners)
    - Parsons et al. 2016, Rebassa-Mansergas et al. 2025, Ranaivomanana et al. 2025 and Nayak 2026 (white dwarf binaries)
    - eRASS1 (Merloni et al. 2024, Freund et al. 2024)
    - Zenodo
    - Skydex
    - web searches
  result: >-
    No earlier claim of a white dwarf found. The close pair itself is not new: Green et al. (2023) list the star among 15,000
    likely ellipsoidal binaries at 0.442271 d, and Gaia DR4 gives the velocity period. Not checked: arXiv 2609.25216, which announces
    2,597 stars with extra ultraviolet light within 350 pc. Its table was not public, and this star may be in it. ADS full text misses
    names that appear only in data tables. SIMBAD, read on a mirror, calls it an RR Lyrae star. ExoFOP was not searched.

reported_to: "not yet"
viewer_data:
  plot:
    made_from: {"file": "findings/code/fg-gruis-white-dwarf/chart.csv", "x": "wavelength_nm", "y": ["missing_percent"], "line": ["white_dwarf_surface_percent"], "err": "error_percent"}
    mode: "scatter"
    x_label: "Wavelength (nm)"
    y_label: "Light lost in eclipse, relative to 540 nm (%)"
    series:
      - label: "Measured, mean of three eclipses"
        style: points
        points:
          [[337.5, 24.04, 6.1], [352.5, 21.47, 3.82], [367.5, 20.14, 3.57], [382.5, 19.04, 2.87], [397.5, 15.99, 2.56], [412.5, 11.43, 2.24], [427.5, 8.59, 1.9], [442.5, 5.82, 1.45],
           [465, 1.82, 1.18], [500, 1.24, 1.17], [580, 0.51, 1.23], [620, 0.47, 1.48], [660, -2.83, 2.23]]
      - label: "White dwarf surface alone, predicted"
        style: line
        points:
          [[337.5, 7.5], [352.5, 9.93], [367.5, 9.8], [382.5, 7.29], [397.5, 6.26], [412.5, 5.59], [427.5, 4.25], [442.5, 2.69],
           [465, 1.46], [500, 0.9], [580, -0.58], [620, -0.8], [660, -1.04]]
---

## Introduction

RR Lyrae stars are giants. FG Gruis is filed as one, but is about 400 times too faint for one. [An earlier Skydex entry](https://skydex.org/second-star-in-three-cepheids) had already noticed that it is too faint.

## Methods

We fitted an orbit to 40 Gaia DR4 velocities and measured them again from the raw spectra. We measured the eclipses in TESS pixels, with a fake 3% eclipse in the same light curves as a control. Before opening Gaia's low-resolution spectra, we forecast from GALEX that 10 to 50% of the light below 400 nm would vanish in eclipse.

## Results

The forecast held: the three visits in eclipse rank 2nd, 3rd and 4th in lost blue light among 71. The far-ultraviolet light fits a white dwarf of the orbit's mass, with 0.0085 solar radii and 17,200 K; its near-ultraviolet light then agrees within 0.2 mag. A normal star of this mass would outshine the whole system. The fake eclipse stays at 2.9 to 3.0% in every sector, so the fading is real.

## Discussion

The white dwarf's surface does not explain everything. The eclipse is about twice as deep below 400 nm as the surface alone predicts, and 3 to 7 times as deep in TESS. So a second, fading source sits close to it. Gas from the K dwarf falling onto a magnetic white dwarf could do that, but it is a guess: TESS shows no spin signal, and the X-rays (6e29 erg/s in 2020) are normal for an active K dwarf. The velocities scatter by 21 km/s around the orbit, more than Gaia's errors, probably because of starspots and filled-in calcium lines. The temperature is an upper limit if some of the ultraviolet light comes from the gas. An ultraviolet spectrum would confirm or refute the white dwarf.
