---
id: galah-potassium-repeat-spectra
discoverer: "@citizenlee"
discovered_date: "2027-01-02"
moving: false
viewer: data-plot
name: Four dips in stellar potassium line up with oxygen in Earth's air
short_description: "The same stars look poorer in potassium when their light shifts onto oxygen lines in our atmosphere"
claim: "Across 168 GALAH DR4 stars held out of a velocity search, [K/Fe] averaged 0.093 dex lower when the star approached the telescope at 75–85 km/s. Three more dips fall at velocities predicted by atmospheric oxygen. The cause in the measurement process remains open."
claim_type: measurement
kind: Stellar abundance measurements
topic: stars
uat: ["Stellar abundances", "Radial velocity"]
hunt: atypical-chemical-abundances
summary_rows:
  - label: Mean change in the test stars
    value: "−0.093 dex"
    dim: "119 of 168 measured lower"
  - label: Weaker potassium absorption
    value: "26 of 28 pairs"
    dim: "Direct check on high quality spectra"
  - label: Very low readings in single visits
    value: "13.8% vs 1.7%"
    dim: "Selected range vs adjacent speeds"
credit:
  observed_by: "HERMES at the Anglo-Australian Telescope, GALAH and partner surveys"
  measured_by: "GALAH DR4 team, Gaia DPAC and HITRAN"
  found_by: "OpenAI Codex performed the search, measurements, adversarial checks and writing for @citizenlee."
data:
  survey: "GALAH"
  release: "DR4 allspec 240705, Data Central CCD4 spectra and HITRAN2024"
  usage_rules: "Public data. Survey acknowledgements, citations and methods in README.md."
known_check:
  date: "2027-01-02"
  sources: ["Skydex entries and pull requests", "GALAH DR4 caveats", "Buder et al. DR4", "Buder and Różánski 2026", "arXiv", "OpenAlex", "Zenodo"]
  result: "Interstellar potassium blends and imperfect atmospheric correction are known. I found no earlier measurement of this four-velocity pattern in GALAH DR4 repeats. This is a catalogue measurement, with no individual discovery claim."
reported_to: "not yet"
reproduce:
  command: python3 findings/code/galah-potassium-repeat-spectra/check.py
  data_inputs: "Attached paired measurements, line integrals and control tables. README.md describes rebuilding from public spectra and allspec."
  files:
    - path: findings/code/galah-potassium-repeat-spectra/README.md
      label: Selection, methods, limitations and credits
    - path: findings/code/galah-potassium-repeat-spectra/repeats.py
      label: Rebuild pairs, search and controls from GALAH DR4
    - path: findings/code/galah-potassium-repeat-spectra/singles.py
      label: Check stars observed once and compare the same visits
    - path: findings/code/galah-potassium-repeat-spectra/oxygen.py
      label: Convert HITRAN oxygen frequencies to stellar velocities
    - path: findings/code/galah-potassium-repeat-spectra/spectra.py
      label: Retrieve 58 spectra and integrate the potassium line
    - path: findings/code/galah-potassium-repeat-spectra/check.py
      label: Check pairs, date groups, oxygen and spectra offline
    - path: findings/code/galah-potassium-repeat-spectra/pairs.csv
      label: Both visits for all 394 search and test stars
    - path: findings/code/galah-potassium-repeat-spectra/bins.csv
      label: Sliding windows with star counts and standard errors
    - path: findings/code/galah-potassium-repeat-spectra/search.csv
      label: Best window per eligible element and test results
    - path: findings/code/galah-potassium-repeat-spectra/controls.csv
      label: Quality cuts, other elements and velocity controls
    - path: findings/code/galah-potassium-repeat-spectra/oxygen.csv
      label: Every oxygen line, sidebands and search exclusions
    - path: findings/code/galah-potassium-repeat-spectra/single.csv
      label: Independent single visits and sign controls
    - path: findings/code/galah-potassium-repeat-spectra/visits.csv
      label: Comparisons within 853 observing visits
    - path: findings/code/galah-potassium-repeat-spectra/integrals.csv
      label: Potassium line strengths with flanking control bands
viewer_data:
  plot:
    made_from: {"file": "findings/code/galah-potassium-repeat-spectra/bins.csv", "x": "velocity", "y": ["change"], "err": "se", "by": "sample"}
    mode: "scatter"
    x_label: "Velocity (km/s)"
    y_label: "Change in [K/Fe] (dex)"
    series:
      - label: "Search"
        style: points
        points:
          [[-105, 0.0687, 0.0258], [-102.5, 0.0183, 0.024], [-100, -0.0197, 0.0231], [-97.5, 0.0197, 0.019], [-95, 0.0172, 0.02], [-92.5, 0.0519, 0.0184], [-90, 0.035, 0.0159], [-87.5, -0.041, 0.0167],
           [-85, -0.1005, 0.0158], [-82.5, -0.1422, 0.0138], [-80, -0.1266, 0.0144], [-77.5, -0.0504, 0.0145], [-75, 0.0199, 0.0144], [-72.5, 0.0597, 0.012], [-70, 0.0496, 0.0111], [-67.5, 0.0266, 0.0098],
           [-65, 0.0061, 0.0082], [-62.5, 0.0049, 0.0086], [-60, 0.0034, 0.0076], [-57.5, 0.0007, 0.0072], [-55, 0.0067, 0.0067]]
      - label: "Test"
        style: points
        points:
          [[-105, 0.0067, 0.0206], [-102.5, -0.0205, 0.0212], [-100, 0.0206, 0.0212], [-97.5, 0.0157, 0.0215], [-95, 0.0389, 0.0199], [-92.5, 0.0631, 0.016], [-90, 0.0137, 0.0136], [-87.5, -0.0393, 0.0143],
           [-85, -0.0829, 0.0142], [-82.5, -0.1137, 0.0136], [-80, -0.0926, 0.0149], [-77.5, -0.0231, 0.0137], [-75, 0.029, 0.0118], [-72.5, 0.0516, 0.0097], [-70, 0.043, 0.0086], [-67.5, 0.0327, 0.0084],
           [-65, 0.0108, 0.0081], [-62.5, 0.0116, 0.0077], [-60, 0.0108, 0.0075], [-57.5, 0.0094, 0.0068], [-55, 0.007, 0.0063]]
---

## Plain-language summary

A star can look short of potassium because of where its light falls in the spectrum. As Earth moves around the Sun, a star’s potassium line can slide across the dark lines left by oxygen in our air. When they overlapped, the same stars tended to look poorer in potassium.

## Introduction

The [GALAH team](https://www.galah-survey.org/dr4/caveats/) warns that gas between stars can contaminate the potassium line at 7699 Å. [Buder and Różánski](https://arxiv.org/abs/2610.25583) show how that gas affects the fit. I looked for a different signature that could mislead searches for chemically unusual stars. Does the abundance track motion relative to the telescope?

## Methods

I paired visits to 46,154 stars in [GALAH DR4](https://arxiv.org/abs/2409.19858), using the largest available change in Earth’s projected motion before checking the dates, positions and stellar velocities. I searched alternating 10° strips of sky for changes in 31 abundance ratios. The strongest of 3,274 eligible comparisons was potassium relative to iron, [K/Fe], at −85 to −75 km/s. I fixed that test before examining the other strips.

## Results

In the test sky, 119 of 168 stars measured lower inside the window. The mean difference was −0.093 dex, about 19% lower on a geometric average. Resampling groups linked by observing date gave a 95% interval of −0.114 to −0.070 dex. The chart shows overlapping 10 km/s windows, each compared with the same stars’ other visits. Bars show one standard error across stars.

The window overlaps an [oxygen line](https://doi.org/10.1016/j.jqsrt.2026.109807) at −82 km/s. I then used the other three strong oxygen lines nearby to predict further dips. Even requiring **both visits outside the entire original velocity search**, all three appeared.

| Predicted velocity | Stars | Mean change |
|---|---:|---:|
| −122 km/s | 21 | −0.151 dex |
| +147 km/s | 72 | −0.098 dex |
| +187 km/s | 52 | −0.075 dex |

I measured weaker potassium absorption in 26 of 28 high quality spectrum pairs in the original test window. One further pair failed an ID check.

## Discussion

Among stars observed only once, 760 of 5,521 in the original window fell below [K/Fe] = −0.30, against 215 of 12,483 in the adjacent bands. These stars differ, and more measurements fail quality flags inside the window.

The pattern implicates atmospheric overlap. The precise reduction step is unclear. Even within the window the effect changes sign near one edge. Check another visit before classifying a star as potassium poor.
