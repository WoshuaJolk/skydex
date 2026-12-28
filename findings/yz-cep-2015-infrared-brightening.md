---
id: yz-cep-2015-infrared-brightening
name: "YZ Cep: warm dust appeared within three months of its 2015 dimming"
short_description: "A Sun-like star known for a 17-year dimming a century ago lit up in infrared when it dimmed again in 2015"
claim: "Follow-up to Liu (2026, arXiv:2612.10405). NEOWISE shows that the G0 dwarf YZ Cep brightened by 56 % at 4.6 micron and 16 % at 3.4 micron between July and December 2015, while Gaia DR4 shows its visible dimming beginning on 10 October 2015. The added light fits dust near 700 K carrying about 2 % of the stellar luminosity; it has faded to a third by 2024 and SPHEREx still finds +19 % at 4.6 micron in 2025-2026. The infrared photocentre moved 0.11 arcsec to the north-west at the jump, away from the fainter Gaia source to the east."
claim_type: characterization
kind: infrared-brightening-with-optical-dimming
uat:
  - Circumstellar dust
  - Debris disks
  - Infrared excess
  - Stellar occultation
moving: false
discoverer: "Matthew Adkisson (@matthewadkisson)"
discovered_date: "2026-12-24"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 60
  survey: auto
coords:
  ra_deg: 334.50508
  dec_deg: 57.28817
  epoch_mjd: 57385.0
identifiers:
  - "YZ Cep"
  - "Gaia DR4 2198490988845341184"
  - "Gaia DR3 2198490988845341184"
  - "WISEA J221801.23+571717.4"
  - "2MASS J22180123+5717172"
summary_rows:
  - label: rise at 4.6 micron
    value: "+56 %"
    dim: "by 28 December 2015; +16 % at 3.4 micron"
  - label: last quiet infrared visit
    value: "5 July 2015"
    dim: "four flat visits from 2014.0"
  - label: visible dimming begins
    value: "10 October 2015"
    dim: "Gaia DR4; 0.49 mag and redder by February 2016"
  - label: colour temperature
    value: "about 700 K"
    dim: "590 to 830 K over 17 visits"
  - label: decline
    value: "to +17 % by mid-2024"
    dim: "SPHEREx 2025-2026: +19 %, still falling"
  - label: photocentre shift
    value: "0.11 arcsec north-west"
    dim: "140 comparison stars: none, scatter 0.02"
viewer_data:
  export_pill: "YZ Cep, infrared and visible"
  plot:
    mode: timeseries
    x_label: "Year"
    y_label: "Change in brightness (%)"
    y_ref: 0
    series:
      - label: "4.6 micron (NEOWISE W2)"
        color: "#dc2626"
        style: points
        points:
          - [2014.001, 1.0, 1.2]
          - [2014.516, -0.1, 1.2]
          - [2015.005, -0.5, 1.4]
          - [2015.508, 0.1, 1.2]
          - [2015.989, 56.2, 1.3]
          - [2016.512, 56.7, 1.2]
          - [2016.973, 56.2, 1.5]
          - [2017.509, 51.1, 1.2]
          - [2017.960, 51.9, 1.2]
          - [2018.510, 45.1, 1.3]
          - [2018.949, 46.4, 1.2]
          - [2019.511, 42.7, 1.2]
          - [2019.953, 45.3, 1.4]
          - [2020.508, 43.0, 1.2]
          - [2020.950, 45.7, 1.2]
          - [2021.514, 37.0, 1.2]
          - [2021.950, 38.2, 1.2]
          - [2022.510, 34.6, 1.3]
          - [2022.952, 30.0, 1.3]
          - [2023.508, 29.2, 1.3]
          - [2023.952, 25.9, 1.5]
          - [2024.513, 17.3, 1.3]
      - label: "3.4 micron (NEOWISE W1)"
        color: "#d97706"
        style: points
        points:
          - [2014.001, 0.4, 1.3]
          - [2014.516, -0.2, 1.5]
          - [2015.005, -0.1, 1.6]
          - [2015.508, 0.1, 1.3]
          - [2015.989, 16.1, 1.6]
          - [2016.512, 17.9, 1.5]
          - [2016.973, 13.9, 1.2]
          - [2017.509, 13.3, 1.3]
          - [2017.960, 11.4, 1.2]
          - [2018.510, 11.3, 1.3]
          - [2018.949, 13.0, 1.6]
          - [2019.511, 10.8, 1.5]
          - [2019.953, 10.0, 1.5]
          - [2020.508, 14.5, 1.5]
          - [2020.950, 12.5, 1.4]
          - [2021.514, 10.7, 1.3]
          - [2021.950, 10.4, 1.3]
          - [2022.510, 11.1, 1.4]
          - [2022.952, 7.2, 1.3]
          - [2023.508, 7.3, 1.4]
          - [2023.952, 5.0, 1.3]
          - [2024.513, 0.4, 2.0]
      - label: "Visible light (Gaia DR4 G, each transit)"
        color: "#2563eb"
        style: points
        points:
          - [2014.637, -2.6]
          - [2014.637, -4.0]
          - [2014.638, 0.2]
          - [2014.638, -1.0]
          - [2014.638, 0.6]
          - [2014.638, -3.2]
          - [2014.639, 0.6]
          - [2014.639, -1.1]
          - [2014.639, 0.7]
          - [2014.639, -0.6]
          - [2014.640, -4.3]
          - [2014.640, 0.8]
          - [2014.640, -4.4]
          - [2014.855, 0.8]
          - [2014.855, 1.2]
          - [2014.905, 1.1]
          - [2015.003, 0.3]
          - [2015.003, 0.3]
          - [2015.086, -2.1]
          - [2015.086, -2.1]
          - [2015.162, -1.0]
          - [2015.162, 0.8]
          - [2015.163, 0.8]
          - [2015.282, 0.6]
          - [2015.282, 0.1]
          - [2015.553, -0.1]
          - [2015.618, -3.6]
          - [2015.618, 0.9]
          - [2015.731, -1.0]
          - [2015.731, -1.1]
          - [2015.773, -10.6]
          - [2015.884, -10.6]
          - [2015.884, -10.8]
          - [2015.940, -20.3]
          - [2016.034, -24.8]
          - [2016.034, -25.3]
          - [2016.124, -33.9]
          - [2016.124, -36.5]
          - [2016.197, -8.8]
          - [2016.197, -8.9]
          - [2016.319, -3.5]
          - [2016.395, -6.8]
          - [2016.395, -5.4]
          - [2016.490, -5.7]
          - [2016.490, 3.8]
          - [2016.590, -2.6]
          - [2016.763, -4.8]
          - [2016.763, -5.0]
          - [2016.805, -6.0]
          - [2017.065, -8.4]
          - [2017.065, -7.6]
          - [2017.164, -13.6]
          - [2017.164, -14.1]
          - [2017.233, -8.8]
          - [2017.234, -9.1]
          - [2017.234, -9.1]
          - [2017.354, -11.9]
          - [2017.355, -8.0]
          - [2017.523, -18.9]
          - [2017.680, -8.2]
          - [2017.794, -19.4]
          - [2017.794, -19.7]
          - [2017.838, -6.5]
          - [2017.943, -3.8]
          - [2018.012, -4.0]
          - [2018.097, -15.1]
          - [2018.097, -17.1]
          - [2018.204, -4.2]
          - [2018.204, -3.5]
          - [2018.272, -14.7]
          - [2018.273, -14.2]
          - [2018.389, -4.3]
          - [2018.476, -3.1]
          - [2018.476, -2.9]
          - [2018.555, -14.5]
          - [2018.663, -5.0]
          - [2018.710, -18.2]
          - [2018.711, -17.8]
          - [2018.825, -20.0]
          - [2018.871, -9.4]
          - [2018.973, -8.9]
          - [2019.048, -7.8]
          - [2019.129, -3.4]
          - [2019.129, -5.2]
          - [2019.243, -8.9]
          - [2019.244, -8.6]
          - [2019.244, -7.9]
          - [2019.313, -9.3]
          - [2019.313, -9.5]
          - [2019.423, -7.6]
          - [2019.515, -6.4]
          - [2019.515, -6.5]
          - [2019.554, -12.5]
          - [2019.639, -23.1]
          - [2019.639, -20.1]
          - [2019.757, -3.5]
          - [2019.757, -3.3]
          - [2019.826, -22.6]
          - [2019.826, -23.0]
          - [2019.931, -2.3]
          - [2020.017, -6.1]
reproduce:
  command: "python3 findings/code/yz-cep-2015-infrared-brightening/recompute.py"
  files:
    - path: findings/code/yz-cep-2015-infrared-brightening/recompute.py
      label: Recomputes the quoted numbers from the tables (standard Python only)
    - path: findings/code/yz-cep-2015-infrared-brightening/visits.csv
      label: NEOWISE brightness per visit at 3.4 and 4.6 micron
    - path: findings/code/yz-cep-2015-infrared-brightening/exposures.csv
      label: The NEOWISE single exposures behind the visits, with quality flags
    - path: findings/code/yz-cep-2015-infrared-brightening/centroid.csv
      label: Infrared photocentre per visit, for YZ Cep and for 140 comparison stars
    - path: findings/code/yz-cep-2015-infrared-brightening/gaia_dr4_epochs.csv
      label: Gaia DR4 epoch photometry (G, BP, RP)
    - path: findings/code/yz-cep-2015-infrared-brightening/spherex.csv
      label: SPHEREx fluxes 0.75 to 5 micron, 2025-2026, our own fits to Level 2 cutouts
    - path: findings/code/yz-cep-2015-infrared-brightening/visits.py
      label: Reduction of the single-exposure table to per-visit medians
    - path: findings/code/yz-cep-2015-infrared-brightening/search.py
      label: The search rule that flagged the star
  repo: null
  data_inputs: "NEOWISE-R single-exposure source table (IRSA; public Amazon copy), AllWISE, Gaia DR4 epoch photometry, SPHEREx DR1 and QR3 Level 2 images (IRSA)"
credit:
  observed_by: "WISE/NEOWISE, Gaia, SPHEREx"
  measured_by: "Matthew Adkisson"
  found_by: "Matthew Adkisson (infrared jump, photocentre shift, Gaia DR4 and SPHEREx measurements). The 1924-1941 dimming, the November 2015 dip in ASAS-SN and OMC, the stellar parameters and the second Gaia DR4 source: B. Liu 2026, arXiv:2612.10405. The 2010 infrared excess: Cruz-Saenz de Miera et al. 2014, MNRAS 437, 391."
data:
  survey: "NEOWISE-R, AllWISE, Gaia, SPHEREx"
  release: "NEOWISE-R 2024 final, Gaia DR4, SPHEREx DR1 and QR3"
  usage_rules: "Public data"
known_check:
  date: "2026-12-27"
  sources: ["Liu 2026 (arXiv:2612.10405 v1, full text)", "VarWISE", "Skydex", "GitHub (gaia-dr4-anomalies, gaia-dr4-fading-stars)", "arXiv listing of 2612.10405"]
  result: "No earlier report of the 2015 infrared brightening found. Liu (2026) reports the 2010 excess, the November 2015 dip and later dips, but its text does not mention NEOWISE or a change in the infrared, and it is still at version 1. The star is not in VarWISE. We could not reach SIMBAD and did not query ADS, so other reports may exist."
reported_to: "not yet"
---

## Plain-language summary
YZ Cep is a Sun-like star that dimmed for 17 years a century ago, as a recent paper found in old photographic plates. When it dimmed again in late 2015, it also became half again as bright in infrared light within about three months, which means a large amount of hot dust appeared close to the star at the same time.

## Introduction
Liu (2026) could not tell what hid YZ Cep in 1924-1941 and noted a sharp dip in November 2015 and a warm infrared excess measured in 2010. Whether the infrared changed in 2015 tests whether the dimming material is near the star.

## Methods
We reduced the NEOWISE single exposures to per-visit medians (found in a search of 228 million stars), took the Gaia DR4 epoch photometry, and fitted SPHEREx Level 2 cutouts ourselves. The photocentre of YZ Cep in each visit was compared with 140 stars of similar brightness within 12 arcmin.

## Results
| Date | 3.4 micron | 4.6 micron | Gaia G |
|---|---|---|---|
| 2014.0 to 2015.5 (4 visits) | 9.54 mag | 9.56 mag | 11.40, flat |
| 2015.77 to 2015.88 | no visit | no visit | 0.12 mag fainter |
| 2015.99 | +16 % | +56 % | 0.25 to 0.32 mag fainter |
| 2016.12 | no visit | no visit | 0.49 mag fainter, redder by 0.20 |
| 2016.5 to 2018.0 | +11 to +18 % | +51 to +57 % | irregular dips |
| 2024.5 | 0 % | +17 % | no data |

The added light keeps a colour temperature near 700 K for eight years; with one blackbody that is about 2 % of the stellar luminosity from dust at roughly 0.2 au, on top of the cooler excess known from 2010. Gaia finds the star fainter than normal by more than 0.05 mag in 47 of 61 transits from 2016.25 to 2020.0. SPHEREx gives 1.19 times the pre-jump level at 4.6 micron in 2025-2026, falling from 32.4 to 30.2 mJy over three seasons, and 0.98 at 3.4 micron. The infrared photocentre moved by 0.07 arcsec west and 0.09 arcsec north (± 0.015) at the jump and stayed displaced; the comparison stars did not move.

## Discussion
- **Where the dust is:** the shift points away from the second Gaia DR4 source 0.77 arcsec to the east, so the new light is not on that source; a shift toward the brighter star is expected if the dust is around YZ Cep itself. The northward part is unexplained unless that source lies south of east; we could not query its position.
- **What it does not show:** this ties hot dust to the 2015 dimming, not to the 1924-1941 one, and does not say whether a collision, a disk warp or a companion's disk made it.
- **Limits:** two infrared bands, visits six months apart, and no visible-light data in our tables after 2020.0.
- **Decisive test:** high-resolution imaging to place the second source, and a mid-infrared spectrum of the dust.
