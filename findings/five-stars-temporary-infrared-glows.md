---
id: five-stars-temporary-infrared-glows
name: Five dwarf stars with temporary infrared excesses
batch_count: 5
short_description: "Five G and K dwarfs with infrared excesses lasting years and peak brightening of 15–39% at 4.6 µm"
claim: "NEOWISE recorded 4.6 µm flux increases of 15–39% lasting about three years or longer in five G and K dwarfs. The colours are consistent with dust near 1,000 K, although a background source could contribute to any of the five measurements."
claim_type: unconfirmed leads
kind: temporary-infrared-excess
uat:
  - Circumstellar dust
  - Infrared excess
  - Debris disks
moving: false
discoverer: "Tim Lehmann (@TiLe08)"
discovered_date: "2026-12-27"
viewer: data-plot
coords:
  ra_deg: 290.60982
  dec_deg: 33.15842
  epoch_mjd: null
identifiers:
  - "Gaia DR4 2046159670080086016"
  - "Gaia DR4 6068529068295228160"
  - "Gaia DR4 4221144405984977792"
  - "Gaia DR4 5808318474663998464"
  - "Gaia DR4 910290663094991872"
summary_rows:
  - label: stars searched
    value: "27.7 million"
    dim: "NEOWISE 2014 to 2024"
  - label: J1922 in 2010
    value: "6 times its own light at 12 micron"
    dim: "not detected at 22 micron"
  - label: strongest rise
    value: "+39 % at 4.6 micron"
    dim: "J1323, early 2022"
  - label: colour temperature
    value: "about 1,000 K"
    dim: "±150 K"
viewer_data:
  plot:
    made_from: {"file": "findings/code/five-stars-temporary-infrared-glows/visits.csv", "x": "year", "y": ["p2"], "err": "pe2", "by": "star"}
    mode: timeseries
    y_ref: 0
    x_label: "Year"
    y_label: "Change at 4.6 µm (%)"
    series:
      - label: "J1922"
        style: points
        points:
          [[2014.312, 2.71, 1.11], [2014.803, 5.1, 0.72], [2015.302, 10.36, 0.44], [2015.786, 13.34, 1.74], [2016.299, 14.92, 0.92], [2016.771, 10.66, 0.62], [2017.303, 8.24, 0.61], [2017.764, 8.84, 0.73],
           [2018.301, 3.09, 1.11], [2018.751, 1.48, 0.7], [2019.298, 1.34, 0.67], [2019.748, 0.79, 1], [2020.304, 0, 1.1], [2020.753, -0.92, 1.3], [2021.301, -0.37, 1.18], [2021.75, -0.46, 1.84],
           [2022.298, 4.91, 0.7], [2022.747, -1.1, 1.7], [2023.303, 0, 0.55], [2023.752, -1.73, 0.89], [2024.3, -4.32, 0.98]]
      - label: "J1323"
        style: points
        points:
          [[2014.092, 2.02, 0.75], [2014.579, 1.46, 0.93], [2015.084, 1.55, 1.21], [2015.569, -0.34, 3.26], [2016.083, 0.99, 1.42], [2016.552, 0.62, 1.41], [2017.085, 0.35, 0.76], [2017.539, -1.58, 7.81],
           [2018.083, 1.46, 1.03], [2018.525, -1.03, 1.01], [2019.087, -0.89, 0.91], [2019.53, -1.49, 0.74], [2020.085, -0.94, 0.98], [2020.527, -0.76, 1.66], [2021.082, 24.94, 1.26], [2021.525, 38.39, 1.1],
           [2022.086, 38.71, 1.14], [2022.529, 29.57, 6.46], [2023.084, 21.09, 1.28], [2023.526, 12.18, 3.72], [2024.082, -3.73, 6.83], [2024.524, -6.44, 2.24]]
      - label: "J2000"
        style: points
        points:
          [[2014.313, 0, 15.02], [2014.804, 0.09, 2.15], [2015.304, 0.28, 2.05], [2015.787, -2.19, 1.85], [2016.301, -1.42, 1.56], [2016.774, 16.57, 5.17], [2017.306, 11.69, 2.39], [2017.765, 12.72, 1.76],
           [2018.303, 14.18, 1.2], [2018.753, 16.09, 1.58], [2019.3, 8.64, 2.27], [2019.749, 7.5, 1.9], [2020.305, -0.09, 2.6], [2020.755, -4.9, 1.95], [2021.303, -3.93, 2.18], [2021.752, -5.81, 2.37],
           [2022.3, -1.55, 3.74], [2022.749, -3.93, 1.98], [2023.304, -5.9, 1.86], [2023.754, -5.55, 1.68], [2024.302, -2.73, 1.47]]
      - label: "J1648"
        style: points
        points:
          [[2014.197, 0.39, 0.77], [2014.695, 0.86, 0.51], [2015.188, 1.32, 0.83], [2015.678, 0.35, 0.44], [2016.193, 0.58, 0.75], [2016.661, -0.39, 0.47], [2017.19, 1.51, 0.53], [2017.648, -1.62, 0.63],
           [2018.195, 1.41, 0.42], [2018.643, -0.44, 0.51], [2019.192, -0.34, 1.1], [2019.64, -0.94, 0.72], [2020.189, -1.76, 1.12], [2020.637, -0.34, 0.86], [2021.194, 14.84, 1.07], [2021.642, 14.84, 0.81],
           [2022.191, 11.35, 1], [2022.639, 10.18, 0.51], [2023.188, 9.02, 0.66], [2023.636, 6.78, 0.57], [2024.193, 6.78, 0.47]]
      - label: "J0843"
        style: points
        points:
          [[2014.826, 0.14, 3.64], [2015.285, 1.44, 2.39], [2015.817, 1.06, 4.25], [2016.267, -0.14, 2.37], [2016.822, -6.89, 2.15], [2017.261, -5.94, 2.3], [2017.819, 2.09, 2.08], [2018.25, -3.31, 5.52],
           [2018.816, 11.53, 3.17], [2019.247, 23.48, 3.65], [2019.821, 15.13, 2.66], [2020.244, 16.73, 2.93], [2020.818, 18.52, 3.3], [2021.249, 11.53, 2.28], [2021.815, 12.56, 4.37], [2022.246, 8.69, 2.55],
           [2022.82, 2.47, 3.73], [2023.251, 5.24, 4.67], [2023.817, -2.81, 2.2], [2024.248, 0.05, 2.43]]
  export_pill: "Five infrared glows"
reproduce:
  command: "python3 findings/code/five-stars-temporary-infrared-glows/recompute.py"
  files:
    - path: findings/code/five-stars-temporary-infrared-glows/recompute.py
      label: Peak rises from the visit table
    - path: findings/code/five-stars-temporary-infrared-glows/leads.csv
      label: The five stars
    - path: findings/code/five-stars-temporary-infrared-glows/visits.csv
      label: Brightness per visit at 3.4 and 4.6 micron
    - path: findings/code/five-stars-temporary-infrared-glows/search.py
      label: Search program
    - path: findings/code/five-stars-temporary-infrared-glows/off_star_alarms.csv
      label: Alarms off the star, used for the chance estimate
    - path: findings/code/five-stars-temporary-infrared-glows/periods.csv
      label: Period search results per star
  repo: null
  data_inputs: "NEOWISE-R single-exposure source table and L1b images, AllWISE (IRSA, public Amazon copies); Gaia DR4"
credit:
  observed_by: "WISE/NEOWISE, Gaia, ZTF, ASAS-SN, SPHEREx"
  measured_by: "Tim Lehmann, with Claude (Anthropic)"
  found_by: "Tim Lehmann, with Claude (Anthropic). UPK 612 age and membership of J1648: Cantat-Gaudin et al. 2020, Dias et al. 2021 (age), Hunt & Reffert 2023 and 2024, Skydex gaia-dr4-galah-dr4-4clock-escaped-cluster-siblings. Similar searches: A. Canli (quantavane-astronomy-records), YourKey (gaia-dr4-anomalies)"
data:
  survey: "NEOWISE-R, AllWISE, Gaia"
  release: "NEOWISE-R 2024, Gaia DR4"
  usage_rules: "Public data"
known_check:
  date: "2026-12-27"
  sources: ["VarWISE", "VSX", "TNS", "SIMBAD", "Gaia DR4", "Skydex", "GitHub", "Zenodo", "ALeRCE", "Cotten & Song 2016", "Mizuki et al. 2024", "Moor et al. 2021 (text)", "Kennedy & Wyatt 2013 (text)"]
  result: "No earlier report of these infrared glows found. VarWISE lists J1323 and J2000 as variable, VSX lists J1922, J1648 and J0843 (all ROT), Gaia DR4 lists J1922, J2000 and J1648 as sun-like variables. TNS has nothing for any of the five. SIMBAD has nothing for J1323, J1922 and J2000 and could not be reached for J1648 and J0843. J1922 is in the ATLAS list of candidate variable stars (Heinze et al. 2018). J1922 and J0843 are not in the dusty-star lists checked; other papers may exist."
reported_to: "not yet"
---

## Plain-language summary

Five G and K dwarf stars brightened by 15–39% at a wavelength of 4.6 micrometres over several years. Warm dust could explain their infrared excesses, though an unrelated source could contribute light in the same images.

## Introduction

Collisions between rocky bodies could produce warm dust, as proposed for ASASSN-21qj. We looked for stars where the infrared excess grew and then faded.

## Methods

We searched 27.7 million stars with no 3.4 or 4.6 µm excess in 2010 for a rise over three NEOWISE visits between 2014 and 2024. Before visual inspection, the search recovered six of seven known events and 99.9% of 2,010 injected events at W2 brighter than 12.5 mag, but missed most rises starting in 2014–15. We continued beyond the planned pause at 40 sources when the two samples yielded 134 and 149, limiting the second to five after inspection.

## Results

A second measurement confirmed all five rises but left the position of J0843 uncertain. We excluded a sixth source for poor localisation and assigned the ratings after inspection.

| Star | Lead | Peak | 4.6 µm | 3.4 µm | Offset (arcsec) |
|---|---|---|---|---|---|
| J192226.35+330930.4 | strong | 2016.3 | +15 ± 1 % | +7 ± 1 % | 0.02 ± 0.13 |
| J132326.27-514533.7 | strong | 2022.1 | +39 ± 1 % | +18 ± 1 % | 0.22 ± 0.08 |
| J200034.28-051404.7 | good | 2016.8 | +17 ± 5 % | +7 ± 1 % | 0.28 ± 0.18 |
| J164851.44-692507.1 | good | 2021.2 | +15 ± 1 % | +8 ± 1 % | 0.10 ± 0.13 |
| J084321.09+371442.1 | possible | 2019.2 | +23 ± 4 % | +11 ± 1 % | 0.3 ± 0.4 |

One gradual brightening fitted each source better than periods of 1–400 days. This comparison required 2026 SPHEREx data for J1922 and a 6% lower final baseline for J2000. Longer cycles remain possible.

## Discussion

Only J2000 and J0843 met every selection criterion. J1323 has a companion 0.14 arcseconds away, J1648 belongs to the young group UPK 612, and J1922 has just one quiet visit before brightening and a pre-existing 12 µm excess.

J1648 retained an 11% excess at 4.6 µm after correction for its 3–4% optical rise. J2000 brightened by 1–5% in visible light while the other three stayed steady. We expect 0.05 chance alignments within 0.3 arcseconds and 0.6 within one arcsecond across the search.

J1922 emitted six times its expected photospheric flux at 12 µm in 2010 but remained undetected at 22 µm. A spectrum around 10 µm could test for silicate dust in J1922, while sharper infrared images could locate the other excesses.
